"""Look for faults nobody named in advance, on any character model.

Run with normal Python (needs Pillow and numpy); it starts Blender itself:
  python inspect_character.py MODEL.glb|.blend --out DIR [--blender PATH] [--poses poses.json]
         [--expected expected.json] [--sweep 25] [--source HIGH.blend] [--ref ref.json]

poses.json     {"wave": {"upperarm_L": [[0,-1,0,76]], "strap": "hang", "shape:elbow_L": 0.8}}
               axis x,y,z in Blender world space at rest, degrees; "hang" keeps a dangling bone upright
expected.json  [{"parts": ["eye*", "head"], "why": "eye sits in the socket", "poses": "*"}]
ref.json       {"image": "sheet.png", "views": [{"name":"front","box":[x0,y0,x1,y1],"azimuth":0}]}
               azimuth 0 = camera at -Y, 90 = camera at +X, 180 = camera at +Y

Writes report.json, report.md and the picture sheets. A finding is a question to answer, not a verdict,
and an empty report does not prove the model is good.
"""
import sys, os, json, math, argparse, fnmatch
try:
    import bpy
    IN = True
except ImportError:
    IN = False
import numpy as np


def args():
    a = argparse.ArgumentParser()
    a.add_argument('model'); a.add_argument('--out', required=True); a.add_argument('--blender', default='blender')
    a.add_argument('--poses'); a.add_argument('--expected'); a.add_argument('--source'); a.add_argument('--ref')
    a.add_argument('--sweep', type=float, default=0, help='also turn every bone by this many degrees, one at a time')
    a.add_argument('--tiles', type=int, default=48, help='pictures of open findings, worst first'); a.add_argument('--res', type=int, default=420)
    a.add_argument('--no-render', action='store_true')
    return a.parse_args(sys.argv[sys.argv.index('--') + 1:] if IN else None)


# ---------------------------------------------------------------- inside Blender
def blender_side(A):
    from mathutils import Vector, Quaternion
    from mathutils.bvhtree import BVHTree
    from bpy_extras.object_utils import world_to_camera_view
    J = lambda p: json.load(open(p, encoding='utf-8')) if p else None
    out = A.out; os.makedirs(out, exist_ok=True)

    def load(path):
        if path.lower().endswith('.blend'):
            bpy.ops.wm.open_mainfile(filepath=path)
        else:
            bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=path)
        return [o for o in bpy.context.scene.objects if o.type == 'MESH' and not o.hide_render and len(o.data.polygons)]

    meshes = load(A.model); sc = bpy.context.scene
    meshes = [o for o in meshes if not (o.name.startswith('Icosphere') and not o.data.materials)]  # importer bone shape
    arm = next((o for o in sc.objects if o.type == 'ARMATURE'), None)

    # ---- split into parts: stored "part" attribute, or loose pieces
    F = []; PF = []; names = []; R0 = []; off = 0; EDG = []
    for o in meshes:
        m = o.data; m.calc_loop_triangles(); n = len(m.vertices)
        co = np.empty(n * 3); m.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
        T = np.empty(len(m.loop_triangles) * 3, np.int64); m.loop_triangles.foreach_get('vertices', T); T = T.reshape(-1, 3)
        size = max(co.max(0) - co.min(0)); _, w = np.unique(np.round(co / size * 2e5), axis=0, return_inverse=True); w = w.ravel()
        if 'part' in m.attributes and 'part_names' in o:
            lab = np.empty(n, np.int32); m.attributes['part'].data.foreach_get('value', lab); nn = json.loads(o['part_names'])
        else:
            r = np.arange(w.max() + 1); e = np.concatenate([w[T[:, :2]], w[T[:, 1:]]])
            while True:                                        # label spreading until stable
                k = r.copy(); np.minimum.at(k, e[:, 0], r[e[:, 1]]); np.minimum.at(k, e[:, 1], r[e[:, 0]]); k = k[k]
                if (k == r).all(): break
                r = k
            u, lab = np.unique(r[w], return_inverse=True); lab = lab.ravel(); nn = []
            gn = {g.index: g.name for g in o.vertex_groups}
            for i in range(len(u)):
                vi = np.nonzero(lab == i)[0]; c = {}
                for v in vi[::max(1, len(vi) // 60)]:
                    for g in m.vertices[v].groups: c[gn.get(g.group, '?')] = c.get(gn.get(g.group, '?'), 0) + g.weight
                nn.append(f"{max(c, key=c.get) if c else o.name}#{len(names) + i}" if len(u) > 1 else o.name)
        F.append(T + off); PF.append(lab[T[:, 0]] + len(names)); names += nn; R0.append(w + (R0[-1].max() + 1 if R0 else 0)); off += n
    F = np.concatenate(F); PF = np.concatenate(PF); WELD = np.concatenate(R0); NP = len(names)

    def coords():
        dg = bpy.context.evaluated_depsgraph_get(); P = []
        for o in meshes:
            e = o.evaluated_get(dg); m = e.to_mesh()
            if len(m.vertices) != len(o.data.vertices): sys.exit(f'{o.name}: apply modifiers that change the point count first')
            a = np.empty(len(m.vertices) * 3); m.vertices.foreach_get('co', a); M = np.array(o.matrix_world); P.append(a.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]); e.to_mesh_clear()
        return np.concatenate(P)

    def pose(d):
        if not arm: return
        for b in arm.pose.bones: b.rotation_mode = 'QUATERNION'; b.rotation_quaternion = (1, 0, 0, 0)
        for o in meshes:                                      # "shape:NAME": 0..1 sets a shape key / morph target
            if o.data.shape_keys:
                for k in o.data.shape_keys.key_blocks[1:]: k.value = float((d or {}).get('shape:' + k.name, 0))
        MW = arm.matrix_world.to_quaternion(); hang = [n for n, L in (d or {}).items() if L == 'hang']
        for n, L in (d or {}).items():
            if n.startswith('shape:'): continue
            b = arm.pose.bones.get(n)
            if not b: sys.exit(f'pose names an unknown bone: {n}')
            if L == 'hang': continue
            q = Quaternion()
            for x, y, z, g in L: q = Quaternion((x, y, z), math.radians(g)) @ q
            r = MW @ b.bone.matrix_local.to_quaternion(); b.rotation_quaternion = r.inverted() @ q @ r
        bpy.context.view_layer.update()
        for n in hang:
            b = arm.pose.bones[n]; m = b.bone.matrix_local.copy(); m.translation = b.matrix.translation; b.matrix = m; bpy.context.view_layer.update()

    pose({}); P0 = coords(); lo, hi = P0.min(0), P0.max(0); H = float((hi - lo).max()); C = (lo + hi) / 2
    dirs = []
    for i in range(32):                                       # even directions, a little from below too
        z = 1 - 2 * (i + .5) / 32; a = i * 2.399963
        if z > -.55: dirs.append((math.cos(a) * math.sqrt(1 - z * z), math.sin(a) * math.sqrt(1 - z * z), z))
    fi = [np.nonzero(PF == i)[0] for i in range(NP)]
    E = np.unique(np.sort(np.concatenate([F[:, :2], F[:, 1:], F[:, ::2]]), 1), axis=0); L0 = np.linalg.norm(P0[E[:, 0]] - P0[E[:, 1]], axis=1)
    EP = np.zeros(len(P0), int); EP[F.ravel()] = np.repeat(PF, 3)

    def segs(Pa, Pb):
        """crossing segment of triangle pairs, arrays (k,3,3)"""
        pts = [[] for _ in range(len(Pa))]
        for U, V in ((Pa, Pb), (Pb, Pa)):
            v0, e1, e2 = V[:, 0], V[:, 1] - V[:, 0], V[:, 2] - V[:, 0]
            for i in range(3):
                o = U[:, i]; d = U[:, (i + 1) % 3] - o; h = np.cross(d, e2); a = (e1 * h).sum(1); ok = np.abs(a) > 1e-18; a = np.where(ok, a, 1)
                s = o - v0; u = (s * h).sum(1) / a; q = np.cross(s, e1); v = (d * q).sum(1) / a; t = (e2 * q).sum(1) / a
                for k in np.nonzero(ok & (u >= 0) & (v >= 0) & (u + v <= 1) & (t >= 0) & (t <= 1))[0]: pts[k].append(o[k] + t[k] * d[k])
        A_, B_, K = [], [], []
        for k, p in enumerate(pts):
            if len(p) >= 2:
                p = np.array(p); j = np.linalg.norm(p - p[0], axis=1).argmax(); A_.append(p[0]); B_.append(p[j]); K.append(k)
        return np.array(A_).reshape(-1, 3), np.array(B_).reshape(-1, 3), np.array(K, int)

    def study(P, full):
        """visible crossings, gaps, inside-out areas and stretching in one pose"""
        X = [];Vl = P.tolist()
        tr = [BVHTree.FromPolygons(Vl, F[f].tolist()) for f in fi]; allt = BVHTree.FromPolygons(Vl, F.tolist())
        N = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]); N /= np.linalg.norm(N, axis=1)[:, None].clip(1e-15)
        bb = [(P[F[f]].reshape(-1, 3).min(0), P[F[f]].reshape(-1, 3).max(0)) for f in fi]; touch = set()
        for i in range(NP):
            for j in range(i, NP):
                if (bb[i][0] > bb[j][1]).any() or (bb[j][0] > bb[i][1]).any(): continue
                ov = np.array(tr[i].overlap(tr[j]), int).reshape(-1, 2)
                if not len(ov): continue
                a, b = fi[i][ov[:, 0]], fi[j][ov[:, 1]]
                if i == j:
                    k = a < b; a, b = a[k], b[k]; k = ~(WELD[F[a]][:, :, None] == WELD[F[b]][:, None, :]).any((1, 2)); a, b = a[k], b[k]
                    if not len(a): continue
                else: touch.add(i); touch.add(j)
                A_, B_, K = segs(P[F[a]], P[F[b]])
                if not len(K): continue
                ln = np.linalg.norm(A_ - B_, axis=1); mid = (A_ + B_) / 2; nn = N[a[K]] + N[b[K]]; nn /= np.linalg.norm(nn, axis=1)[:, None].clip(1e-9)
                step = max(1, len(K) // 500); S = np.arange(0, len(K), step); vis = np.zeros(len(S)); best = np.zeros((len(S), 3))
                for q, k in enumerate(S):
                    o = Vector(mid[k] + nn[k] * H * .0012); free = [d for d in dirs if d[0] * nn[k][0] + d[1] * nn[k][1] + d[2] * nn[k][2] > .15 and allt.ray_cast(o, Vector(d))[0] is None]
                    vis[q] = len(free); best[q] = np.sum(free, 0) if free else 0
                see = vis >= 3
                if not see.any(): continue
                Q, l, bd = mid[S][see], ln[S][see] * step, best[see]; left = set(range(len(Q)))
                while left:                                    # near points form one line
                    s = [left.pop()]; g = list(s)
                    while s:
                        c = s.pop(); near = [k for k in left if np.abs(Q[k] - Q[c]).max() < H * .012]
                        for k in near: left.discard(k)
                        s += near; g += near
                    g = np.array(g); d = bd[g].sum(0); X.append(dict(a=i, b=j, len=float(l[g].sum() / H), at=Q[g].mean(0).tolist(), size=float((Q[g].max(0) - Q[g].min(0)).max()), dir=(d / max(np.linalg.norm(d), 1e-9)).tolist(), pts=Q[g][::max(1, len(g) // 40)].tolist()))
        gaps = []
        if NP > 1:
            for i in range(NP):
                if i in touch: continue
                vv = np.unique(F[fi[i]]); d = min(((tr[j].find_nearest(Vector(P[v]))[3] or 9e9), v) for v in vv[::max(1, len(vv) // 150)] for j in range(NP) if j != i)
                gaps.append((i, d[0] / H, P[d[1]].tolist()))
        L = np.linalg.norm(P[E[:, 0]] - P[E[:, 1]], axis=1); r = L / L0.clip(1e-9); bad = (L > H * .012) & (r > 2.2); st = {}
        for k in np.nonzero(bad)[0]: st.setdefault(int(EP[E[k, 0]]), []).append(k)
        stretch = [dict(a=p, n=len(k), worst=float(r[k].max()), at=P[E[k[int(r[k].argmax())], 0]].tolist()) for p, k in st.items()]
        back = {}; seen = np.zeros(NP)
        if full:
            for D in dirs:                                    # rays from outside: which side of the surface is hit?
                D = np.array(D); u = np.cross(D, (0, 0, 1)); u /= np.linalg.norm(u); w = np.cross(D, u)
                for s in np.linspace(-.62, .62, 46):
                    for t in np.linspace(-.62, .62, 46):
                        h = allt.ray_cast(Vector(C + (u * s + w * t + D * 2) * H), Vector(-D))
                        if h[0] is None: continue
                        p = PF[h[2]]; seen[p] += 1
                        if N[h[2]] @ D < -.05: back.setdefault(int(p), []).append((list(h[0]), D.tolist()))
        return X, gaps, stretch, back, seen

    poses = {'rest': {}}; poses.update(J(A.poses) or {}); keep = list(poses)
    if A.sweep and arm:
        for b in arm.data.bones:
            for ax in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
                for s in (1, -1): poses[f'sweep {b.name} {"xyz"[ax.index(1)]}{s * A.sweep:+.0f}'] = {b.name: [[*ax, s * A.sweep]]}
    exp = J(A.expected) or []

    def why(i, j, pn):
        for e in exp:
            a, b = e['parts']
            if any(fnmatch.fnmatch(names[x], a) and fnmatch.fnmatch(names[y], b) for x, y in ((i, j), (j, i))) and fnmatch.fnmatch(pn, e.get('poses', '*')): return e.get('why', 'expected')
    find = []; base = {}
    for pn, d in poses.items():
        pose(d); P = coords() if d else P0; X, gaps, st, back, seen = study(P, pn == 'rest'); tot = {}
        for x in X: tot.setdefault((x['a'], x['b']), []).append(x)
        if pn == 'rest': base = {k: sum(x['len'] for x in v) for k, v in tot.items()}; g0 = {g[0]: g[1] for g in gaps}
        for (i, j), v in tot.items():
            l = sum(x['len'] for x in v)
            if pn != 'rest' and l < base.get((i, j), 0) * 1.25 + .02: continue
            if i == j and l < .04: continue
            v.sort(key=lambda x: -x['len'])
            find.append(dict(kind='crossing' if i != j else 'self-crossing', pose=pn, a=names[i], b=names[j], amount=round(l, 3), spots=len(v), rest=round(base.get((i, j), 0), 3), expected=why(i, j, pn), at=v[0]['at'], dir=v[0]['dir'], size=v[0]['size'], pts=sum((x['pts'] for x in v), [])[:200], more=[dict(at=x['at'], dir=x['dir'], size=x['size'], pts=x['pts']) for x in v[1:4]]))
        for i, g, at in gaps:
            if g > .004 and (pn == 'rest' or g > g0.get(i, 0) + .01): find.append(dict(kind='gap', pose=pn, a=names[i], b='', amount=round(g, 3), spots=1, expected=why(i, i, pn), at=at, dir=(np.array(at) - C).tolist(), size=H * .05, pts=[at], more=[]))
        for s in st: find.append(dict(kind='stretch', pose=pn, a=names[s['a']], b='', amount=round(s['worst'], 2), spots=s['n'], expected=None, at=s['at'], dir=(np.array(s['at']) - C).tolist(), size=H * .08, pts=[s['at']], more=[]))
        for p, v in back.items():
            if len(v) >= 6: q = np.array([x[0] for x in v]); find.append(dict(kind='back of surface visible', pose=pn, a=names[p], b='', amount=len(v), spots=1, expected=why(p, p, pn), at=v[len(v) // 2][0], dir=v[len(v) // 2][1], size=float(min((q.max(0) - q.min(0)).max(), H * .25)), pts=q[:40].tolist(), more=[]))
        if pn == 'rest':
            for p in range(NP):
                if not seen[p]: find.append(dict(kind='never seen', pose=pn, a=names[p], b='', amount=len(fi[p]), spots=1, expected=why(p, p, pn), at=None))
    # one row per kind and pair: the worst pose, with the others named
    G = {}
    for f in find: G.setdefault((f['kind'], f['a'], f['b'], bool(f['expected'])), []).append(f)
    rows = []
    for v in G.values(): v.sort(key=lambda f: -f['amount']); f = v[0]; f['poses'] = [x['pose'] for x in v]; rows.append(f)
    order = {'crossing': 0, 'gap': 1, 'stretch': 2, 'back of surface visible': 3, 'self-crossing': 4, 'never seen': 5}
    rows.sort(key=lambda f: (bool(f['expected']), order[f['kind']], -f['amount'])); tiles = []
    if not A.no_render:
        sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in [e.identifier for e in type(sc.render).bl_rna.properties['engine'].enum_items] or bpy.app.version < (5, 0) else 'BLENDER_EEVEE'
        sc.eevee.taa_render_samples = 12; sc.render.resolution_x = sc.render.resolution_y = A.res; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'
        for o in list(sc.objects):
            if o.type in ('LIGHT', 'CAMERA'): bpy.data.objects.remove(o)
            elif o not in meshes: o.hide_render = True
        w = bpy.data.worlds.new('i'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value = (1, 1, 1, 1); bg.inputs[1].default_value = .55
        cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'; cam.data.clip_start = H * .001; cam.data.clip_end = H * 20
        sun = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); sun.data.energy = 2.4; sc.collection.objects.link(sun)  # light follows the camera: no side stays dark

        def shot(fn, target, d, width, pts=()):
            d = Vector(d).normalized(); t = Vector(target); cam.location = t + d * H * 3; cam.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); cam.data.ortho_scale = width
            sun.rotation_euler = (d + d.cross(Vector((0, 0, 1))) * -.45 + Vector((0, 0, .5))).to_track_quat('Z', 'Y').to_euler()
            sc.render.filepath = os.path.join(out, fn); bpy.ops.render.render(write_still=True); bpy.context.view_layer.update()
            return [[c.x, 1 - c.y] for c in (world_to_camera_view(sc, cam, Vector(p)) for p in pts)]
        az = lambda a, e=0: (math.sin(math.radians(a)) * math.cos(math.radians(e)), -math.cos(math.radians(a)) * math.cos(math.radians(e)), math.sin(math.radians(e)))
        cur = None; want = []
        for k, f in enumerate(rows):
            if f['expected'] or not f.get('at'): continue
            want.append((k, f, f)); want += [(k, f, m) for m in f['more']]
        want = sorted(want, key=lambda x: (x[2] is not x[1], x[0]))[:A.tiles]; skipped = max(0, sum(1 + len(f['more']) for f in rows if not f['expected'] and f.get('at')) - len(want))
        for t, (k, f, m) in enumerate(sorted(want, key=lambda x: x[1]['pose'])):
            if f['pose'] != cur: pose(poses[f['pose']]); cur = f['pose']
            d = np.array(m['dir'], float); d = d if np.linalg.norm(d) > 1e-6 else np.array([0, -1, 0.])
            px = shot(f'f{t:02}.png', m['at'], d, max(m['size'] * 1.7, H * .16), m['pts']); tiles.append(dict(sheet='faults', file=f'f{t:02}.png', label=f"{k + 1}. {f['kind']}: {f['a']} / {f['b']} [{f['pose']}]" if f['b'] else f"{k + 1}. {f['kind']}: {f['a']} [{f['pose']}]", px=px, order=k))
        for pn in keep:
            pose(poses[pn]); P = coords(); c = (P.min(0) + P.max(0)) / 2; s = float((P.max(0) - P.min(0)).max()) * 1.04; sl = 'rest' if pn == 'rest' else 'poses'
            views = [(a, 0) for a in range(0, 360, 45)] + [(0, 50), (120, 50), (240, 50), (30, -25)] if pn == 'rest' else [(-35, 5), (60, 5), (180, 25), (0, 50)]
            for a, e in views: fn = f'w_{keep.index(pn)}_{a}_{e}.png'; shot(fn, c, az(a, e), s); tiles.append(dict(sheet=sl, file=fn, label=f'{pn} {a}/{e}', px=[], order=0))
            if pn == 'rest':
                for b in range(3):
                    z = P[:, 2].max() - (b + .5) * (P[:, 2].max() - P[:, 2].min()) / 3
                    for a in (-40, 0, 40, 90, 180, 270): fn = f'c_{b}_{a}.png'; shot(fn, (c[0], c[1], z), az(a, 12), s * .46); tiles.append(dict(sheet=f'close{b + 1}', file=fn, label=f'band {b + 1} view {a}', px=[], order=0))
        pose({})
        if A.ref:
            for v in J(A.ref)['views']: sc.render.resolution_x = sc.render.resolution_y = 1000; shot(f"ref_{v['name']}.png", C, az(v['azimuth'], v.get('elevation', 0)), H * 1.5)
        sc.render.resolution_x = sc.render.resolution_y = A.res
        cmpv = [(a, 0) for a in (0, 90, 180, 270)]; near = [(-35, 12), (35, 12)]
        def pairset(tag):
            for a, e in cmpv: shot(f'{tag}_{a}.png', C, az(a, e), H * 1.1)
            for a, e in near: shot(f'{tag}_n{a}.png', (C[0], C[1], hi[2] - (hi[2] - lo[2]) * .2), az(a, e), H * .5)
        if A.source:
            pairset('lo')
            for o in meshes: o.hide_render = True
            before = set(sc.objects)
            with bpy.data.libraries.load(A.source) as (fr, to): to.objects = fr.objects
            for o in to.objects:
                if o and o.type == 'MESH': sc.collection.objects.link(o)
            bpy.context.view_layer.update(); pairset('hi')
    else: skipped = 0
    for f in rows: f.pop('pts', None); f.pop('more', None)
    json.dump(dict(parts=names, height=H, poses=len(poses), rows=rows, tiles=tiles, skipped=skipped), open(os.path.join(out, 'report.json'), 'w', encoding='utf-8'), indent=1)


# ---------------------------------------------------------------- normal Python: sheets and text
def python_side(A):
    import subprocess
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
    font = ImageFont.load_default()
    for n in ('arial.ttf', 'DejaVuSans.ttf', 'Arial.ttf'):
        try: font = ImageFont.truetype(n, 12); break
        except OSError: pass
    os.makedirs(A.out, exist_ok=True); p = lambda f: os.path.join(A.out, f); rp = p('report.json')
    if os.path.exists(rp): os.remove(rp)
    r = subprocess.run([A.blender, '-b', '--python-exit-code', '1', '--python', os.path.abspath(__file__), '--'] + sys.argv[1:], capture_output=True, text=True, encoding='utf-8', errors='replace')
    if not os.path.exists(rp): sys.exit((r.stdout[-1500:] + r.stderr[-2500:]))
    R = json.load(open(rp, encoding='utf-8')); BG = (196, 196, 200)
    def op(f):
        i = Image.open(f).convert('RGBA'); b = Image.new('RGBA', i.size, BG + (255,)); return Image.alpha_composite(b, i).convert('RGB')
    S = {}
    for t in R['tiles']: S.setdefault(t['sheet'], []).append(t)
    for s, L in S.items():
        L.sort(key=lambda t: t['order']); n = 6 if s != 'poses' else 4; w = A.res if s != 'faults' else 400
        if s.startswith('close'): n = 3
        im = Image.new('RGB', (n * w, math.ceil(len(L) / n) * (w + 18)), (30, 30, 34)); d = ImageDraw.Draw(im)
        for i, t in enumerate(L):
            q = op(p(t['file'])).resize((w, w)); x, y = i % n * w, i // n * (w + 18)
            if t['px']: e = ImageDraw.Draw(q); [e.ellipse((u * w - 2, v * w - 2, u * w + 2, v * w + 2), fill=(255, 0, 60)) for u, v in t['px']]
            im.paste(q, (x, y + 18)); d.text((x + 4, y + 3), t['label'][:int(w / 6.2)], fill=(255, 255, 255), font=font)
        im.save(p(f'sheet_{s}.jpg'), quality=90)
    if A.source:                                              # what did reducing and baking change?
        cols = []; sc = []
        for v in ('0', '90', '180', '270', 'n-35', 'n35'):
            a, b = op(p(f'hi_{v}.png')), op(p(f'lo_{v}.png')); g = lambda i: np.asarray(i.filter(ImageFilter.GaussianBlur(2)), float)
            d = np.abs(g(a) - g(b)).max(2); on = d[d > 1]; z = max(1, a.width // 24); m = d[:d.shape[0] // z * z, :d.shape[1] // z * z].reshape(d.shape[0] // z, z, -1, z).max((1, 3)); y, x = np.unravel_index(m.argmax(), m.shape)
            sc.append((v, f"overall {np.median(on) if len(on) else 0:.0f}, worst spot {m.max():.0f} at x{(x + .5) / m.shape[1]:.2f} y{(y + .5) / m.shape[0]:.2f}, {int((m > np.median(on) + 14).sum()) if len(on) else 0} local spots")); h = np.zeros(d.shape + (3,), np.uint8); h[..., 0] = np.clip(d * 5, 0, 255); h[..., 1] = np.clip(d * 5 - 200, 0, 255)
            c = Image.new('RGB', (a.width, a.height * 3)); [c.paste(q, (0, k * a.height)) for k, q in enumerate((a, b, Image.fromarray(h)))]; cols.append(c)
        im = Image.new('RGB', (sum(c.width for c in cols), cols[0].height)); x = 0
        for c in cols: im.paste(c, (x, 0)); x += c.width
        im.save(p('sheet_conversion.jpg'), quality=90); R['conversion'] = sc
    if A.ref:
        J = json.load(open(A.ref, encoding='utf-8')); ref = Image.open(J['image']).convert('RGB'); R['reference'] = []
        for v in J['views']:
            q = ref.crop(v['box']); a = np.asarray(q, float); bgc = np.median(np.concatenate([a[:6].reshape(-1, 3), a[:, :6].reshape(-1, 3), a[:, -6:].reshape(-1, 3)]), 0)
            ma = np.abs(np.asarray(q.filter(ImageFilter.MedianFilter(5)), float) - bgc).max(2) > 22
            m = Image.open(p(f"ref_{v['name']}.png")).convert('RGBA'); mb = np.asarray(m)[..., 3] > 128
            Z = 900; pad = 30
            def fit(img, k):
                ys, xs = np.nonzero(k); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; f = (Z - 2 * pad) / (y1 - y0); W = int(Z * 1.15); cx = (x0 + x1) / 2
                box = (cx - W / 2 / f, y0 - pad / f, cx + W / 2 / f, y1 + pad / f)
                return img.transform((W, Z), Image.EXTENT, box, Image.BICUBIC, fillcolor=tuple(int(c) for c in bgc)), np.asarray(Image.fromarray((k * 255).astype('uint8')).transform((W, Z), Image.EXTENT, box)) > 128
            qa, ka = fit(q, ma); b = Image.new('RGBA', m.size, tuple(int(c) for c in bgc) + (255,)); qb, kb = fit(Image.alpha_composite(b, m).convert('RGB'), mb)
            iou = (ka & kb).sum() / (ka | kb).sum(); W = qa.width; o = np.full((Z, W, 3), 235, np.uint8); o[ka & kb] = (150, 150, 150); o[ka & ~kb] = (220, 40, 40); o[kb & ~ka] = (40, 90, 230)
            im = Image.new('RGB', (W * 3, Z)); im.paste(qa, (0, 0)); im.paste(qb, (W, 0)); im.paste(Image.fromarray(o), (W * 2, 0)); im.save(p(f"sheet_reference_{v['name']}.jpg"), quality=91)
            det = lambda i: np.abs(np.asarray(i.convert('L').filter(ImageFilter.GaussianBlur(1)), float) - np.asarray(i.convert('L').filter(ImageFilter.GaussianBlur(5)), float))
            A1, B1, D1, D2 = np.asarray(qa, float), np.asarray(qb, float), det(qa), det(qb); cells = []
            for r in range(8):
                for c in range(6):
                    s = np.s_[r * Z // 8:(r + 1) * Z // 8, c * W // 6:(c + 1) * W // 6]; k = ka[s] & kb[s]
                    if k.mean() < .25: continue
                    cells.append(dict(row=r + 1, col=c + 1, colour=[int(x) for x in np.median(B1[s][k], 0) - np.median(A1[s][k], 0)], detail=round(float(D2[s][k].mean() / max(D1[s][k].mean(), .3)), 2)))
            cells.sort(key=lambda c: -max(map(abs, c['colour'])))
            R['reference'].append(dict(view=v['name'], outline_overlap=round(float(iou), 3), cells=cells))
    json.dump(R, open(rp, 'w', encoding='utf-8'), indent=1)
    open_ = [f for f in R['rows'] if not f['expected']]; T = [f"# Inspection\n{len(R['parts'])} parts, {R['poses']} poses. {len(open_)} open questions, {len(R['rows']) - len(open_)} expected. {R['skipped']} spots had no picture.\n", '| # | Kind | Parts | Worst pose | Amount | Spots | Also in |', '|---|---|---|---|---|---|---|']
    for i, f in enumerate(R['rows']):
        if not f['expected']: T.append(f"| {i + 1} | {f['kind']} | {f['a']} / {f['b']} | {f['pose']} | {f['amount']} | {f['spots']} | {len(f['poses']) - 1} more |")
    if 'conversion' in R: T.append('\nChanged by conversion (colour steps out of 255; a local spot matters more than an even shift):\n- ' + '\n- '.join(f'{a}: {b}' for a, b in R['conversion']))
    for v in R.get('reference', []):
        T.append(f"\nReference {v['view']}: outline overlap {v['outline_overlap']}. Largest colour differences (8 rows x 6 columns, model minus reference): " + '; '.join(f"r{c['row']}c{c['col']} {c['colour']}" for c in v['cells'][:6]) + f". Median detail against reference: {np.median([c['detail'] for c in v['cells']]):.2f}")
    open(p('report.md'), 'w', encoding='utf-8').write('\n'.join(T)); print('\n'.join(T))
    for f in os.listdir(A.out):
        if f.endswith('.png') and f.split('_')[0] in ('w', 'c', 'hi', 'lo', 'ref') or (f.startswith('f') and f.endswith('.png') and f[1:-4].isdigit()): os.remove(p(f))


if __name__ == '__main__':
    (blender_side if IN else python_side)(args())
