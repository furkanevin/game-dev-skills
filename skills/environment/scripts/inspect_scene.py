#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Inspect a static scene in Blender 4.5. All coordinates are Blender world XYZ, Z up, metres.
blender -b --factory-startup --disable-autoexec -t 3 --python-exit-code 1 -P inspect_scene.py -- room.glb --config room.json --out review
JSON keys (all optional, case-sensitive shell globs for selectors):
  ignore: ["Trim*"] removes meshes from ALL tests and images.
  assemblies: {"Stool*": ["StoolSeat*", "StoolLeg*"]} groups parts into one object.
  moving: ["Door*", "Drawer*"] marks parts whose contacts or crossings need priority review.
  ranges: {"Chair*": [[0.3, 0.8], [0.3, 0.8], [0.6, 1.2]]} local size after scale.
  relations: [["Cup*", "rests on", "Tray"], ["Hook", "fixed to", "Wall"], ["Roof", "overhangs", "Walls"]].
  Also hangs from, grows from, embedded, passes through, moves against. Use one receiver per declaration.
  Optional 4th item sets a per-relation tolerance in metres, e.g. ["Lining", "embedded", "Wall", 0.03].
  embed_tolerance: optional default tolerance in metres for "embedded" relations (defaults to --gap).
  feet: {"Chair": [[x, y, z], ...]} optional local support points. text: ["Sign*"].
  texels: {"Wall*": [width, height]} supplies UV texture resolution if unavailable.
  eyes: [[x, y, z], ...], targets: ["Door*"], min_visible: 0.5.
  walk: {"floors": ["Floor"], "walls": ["Wall*"], "bounds": [xmin, ymin, xmax, ymax],
         "start": [x, y], "doors": [["Gate", "LeftPost", "RightPost", 0]]}
  Door axis 0 is X, 1 is Y. Omit walls to use every nonfloor as a solid box.
Assemblies are inferred from config "assemblies", shared parent hierarchy, named object collections,
or touching unnamed parts (e.g. "", "Mesh.012", "Cube.004", "Detail.031").
Report groups findings into one row per pattern and ranks rows into three sections from evidence:
  "Look first", "Probably intended, confirm", and "Counts only" (no pictures for Counts only).
Every individual finding is kept in report.json. Does not save over the source. Output is overwritten.
"""
import argparse, sys, json, math, re, struct, zlib
from pathlib import Path
from collections import defaultdict, Counter, deque
from fnmatch import fnmatchcase

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument('scene', type=Path, help='GLB, glTF or trusted .blend file')
parser.add_argument('--out', type=Path, default=Path('inspection'), help='folder for reports and PNGs')
parser.add_argument('--config', type=Path, help='optional JSON as above')
for name, val, desc in [
    ('radius', .3, 'body radius'), ('height', 1.8, 'body height'),
    ('step', .22, 'maximum climb'), ('cell', .15, 'walk grid spacing'),
    ('gap', .005, 'hard contact tolerance'),
]:
    parser.add_argument('--' + name, type=float, default=val, help=f'{desc} in metres, default {val}')
args = parser.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])
if min(args.radius, args.height, args.cell, args.gap) <= 0 or args.step < 0:
    parser.error('Invalid physical limits')

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

src = args.scene.resolve()
out = args.out.resolve()
cfg = json.loads(args.config.read_text('utf-8-sig')) if args.config else {}
out.mkdir(exist_ok=True, parents=True)

if src.suffix.lower() == '.blend':
    bpy.ops.wm.open_mainfile(filepath=str(src), load_ui=False, use_scripts=False)
elif src.suffix.lower() in ('.glb', '.gltf'):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(src))
else:
    parser.error('Expected .blend, .glb or .gltf')

bpy.context.view_layer.update()
graph = bpy.context.evaluated_depsgraph_get()
gap = args.gap
findings = []
skips = [
    'Static frame only. No simulation, shader displacement, text recognition, material alpha or exact navigation.',
    'Diagnostics show included meshes only. Walk obstacles use world boxes. Visibility and screen size use surface samples, not rendered pixels.',
    'Ranking uses visibility from given eyes/walk path, estimated screen size, crossing depth relative to the smaller object, and moving/declared flags; unseen cameras or moving animations are not simulated.',
]

UNNAMED_BASES = {
    '', 'object', 'mesh', 'detail', 'cube', 'plane', 'cylinder', 'sphere',
    'icosphere', 'cone', 'torus', 'circle', 'grid', 'box', 'part', 'piece',
    'shape', 'node', 'primitive', 'untitled', 'unnamed', 'default', 'geom', 'solid',
}
GENERIC_COLS = {'collection', 'scene collection', 'master collection', 'default', 'scene', 'world', 'root'}
ROOT_NAMES = {'root', 'scene', 'world', 'rootnode', 'gltforoot', 'scene_root'}
SYMMETRIC_KINDS = {'contact', 'penetration', 'coplanar', 'duplicate', 'near duplicate'}
SECTION_ORDER = {'Look first': 0, 'Probably intended, confirm': 1, 'Counts only': 2}

def match(name, pats):
    return any(fnmatchcase(name, p) for p in pats)

def names(pats):
    return [n for n in meshes if match(n, pats)]

def family(n):
    s = n
    while True:
        t = re.sub(r'[._ -]*\d+$', '', s)
        if t == s:
            return s
        s = t

def vec(p):
    return Vector((float(p[0]), float(p[1]), float(p[2])))

def issue(kind, a, b='', detail='', level='review', meta=None):
    findings.append(dict(
        kind=kind, objects=[n for n in (a, b) if n], detail=str(detail),
        level=level, _meta=meta or {},
    ))

class Shape:
    def __init__(self, obj, m, name=None, world_mat=None):
        self.name = name or obj.name
        self.mat = (world_mat if world_mat is not None else obj.matrix_world).copy()
        self.det = self.mat.to_3x3().determinant()
        m.calc_loop_triangles()
        self.p = np.array([self.mat @ v.co for v in m.vertices], float)
        self.tri = np.array([t.vertices[:] for t in m.loop_triangles], int)
        self.faces = self.p[self.tri]
        self.mid = self.faces.mean(1)
        cross = np.cross(self.faces[:, 1] - self.faces[:, 0], self.faces[:, 2] - self.faces[:, 0])
        area = np.linalg.norm(cross, axis=1)
        self.tri_area = area * 0.5
        self.norm = cross / np.maximum(area[:, None], 1e-15)
        self.signed_vol = float(np.sum(np.einsum('ij,ij->i', self.faces[:, 0], cross)) / 6.0)
        self.lo = self.p.min(0)
        self.hi = self.p.max(0)
        self.c = (self.lo + self.hi) * 0.5
        self.span = self.hi - self.lo
        self.diag = float(np.linalg.norm(self.span))
        self.med_span = float(np.median(self.span))
        self.size = np.ptp(np.array([v.co for v in m.vertices]), axis=0) * np.abs(self.mat.to_scale())
        self.tree = BVHTree.FromPolygons(self.p.tolist(), self.tri.tolist(), all_triangles=True)
        mat = obj.active_material
        self.color = np.array(mat.diffuse_color[:3] if mat else [.45] * 3) ** (1 / 2.2) * 225
        # Weld split UV/normal vertices for topology only.
        ids = np.unique(np.round(self.p, 5), axis=0, return_inverse=True)[1].ravel()
        edges = Counter((a, b) for t in ids[self.tri] for a, b in zip(t, (t[1], t[2], t[0])) if a != b)
        self.open = sum(1 for a, b in edges if (b, a) not in edges)
        self.density = None
        res = next((d for p, d in cfg.get('texels', {}).items() if fnmatchcase(self.name, p)), None)
        if not res and mat and mat.use_nodes:
            res = next((tuple(n.image.size) for n in mat.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image), None)
        if res and m.uv_layers.active:
            uv = m.uv_layers.active.data
            tex = np.array([[uv[i].uv[:] for i in t.loops] for t in m.loop_triangles]) * res
            u = tex[:, 1] - tex[:, 0]
            v = tex[:, 2] - tex[:, 0]
            ratio = np.sqrt(np.abs(u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0]) / np.maximum(area, 1e-14))
            valid = area > 1e-10
            if valid.any():
                self.density = float(np.median(ratio[valid]))
                bad = set(np.where(valid & ((ratio < self.density * .45) | (ratio > self.density * 2.2)))[0])
                if bad:
                    bad_list = sorted(bad)
                    by_vertex = defaultdict(set)
                    for i in bad:
                        for j in ids[self.tri[i]]:
                            by_vertex[j].add(i)
                    counts = []
                    while bad:
                        stack = [bad.pop()]
                        k = 0
                        while stack:
                            k += 1
                            for j in ids[self.tri[stack.pop()]]:
                                nxt = bad & by_vertex[j]
                                bad -= nxt
                                stack.extend(nxt)
                        counts.append(k)
                    issue('uv patches', self.name,
                          detail='connected triangle counts ' + str(sorted(counts, reverse=True)[:12]),
                          meta=dict(bad_tris=bad_list))

    def feet(self):
        if self.name in cfg.get('feet', {}):
            return np.array([self.mat @ vec(p) for p in cfg['feet'][self.name]])
        low = self.p[self.p[:, 2] <= self.lo[2] + min(.003, gap)]
        if len(self.p) > 4:
            band = self.p[self.p[:, 2] <= self.lo[2] + min(.08, .15 * (self.hi[2] - self.lo[2]))]
            if len(band) > len(low):
                tiles = np.floor((band[:, :2] - self.lo[:2]) / np.maximum((self.hi - self.lo)[:2] * .35, .001))
                order = np.argsort(band[:, 2])
                extra = band[order[np.unique(tiles[order], axis=0, return_index=True)[1]]]
                low = np.vstack([low, extra])
        return np.unique(np.round(low, 5), axis=0)[::max(1, len(low) // 48)]

    def hit(self, x, y):
        p = self.tree.ray_cast((x, y, self.hi[2] + 1), (0, 0, -1))[0]
        return p.z if p is not None else None

    def inside(self, p, margin=None):
        tol = gap if margin is None else margin
        if self.open or np.any(p <= self.lo + tol) or np.any(p >= self.hi - tol):
            return False
        if self.tree.find_nearest(vec(p), tol)[3] is not None:
            return False
        d = Vector((.791, .243, .484)).normalized()
        q = vec(p)
        count = 0
        for _ in range(64):
            h = self.tree.ray_cast(q, d)[0]
            if h is None:
                return bool(count % 2)
            count += 1
            q = h + d * .00005
        return False

meshes = {}
ignored = []
obj_meta = {}  # mesh name -> dict(obj, parent, collections, instancer)

for obj in bpy.context.scene.objects:
    if obj.type not in ('MESH', 'FONT', 'CURVE', 'SURFACE'):
        continue
    if match(obj.name, cfg.get('ignore', [])) or obj.hide_render:
        ignored.append(obj.name)
        continue
    ev = obj.evaluated_get(graph)
    m = ev.to_mesh()
    if m and len(m.polygons):
        meshes[obj.name] = Shape(ev, m)
        obj_meta[obj.name] = dict(obj=obj, parent=obj.parent, collections=list(obj.users_collection), instancer=None)
    else:
        skips.append('No faces: ' + obj.name)
    ev.to_mesh_clear()

# Support Blender collection instances (e.g. instanced furniture in .blend files).
inst_counts = Counter()
for inst in graph.object_instances:
    if not inst.is_instance or not inst.parent:
        continue
    src_obj = inst.object
    if src_obj.type not in ('MESH', 'FONT', 'CURVE', 'SURFACE'):
        continue
    parent_empty = inst.parent.original
    if parent_empty.hide_render or src_obj.hide_render:
        continue
    base = f'{parent_empty.name}/{src_obj.name}'
    inst_counts[base] += 1
    uname = base if inst_counts[base] == 1 else f'{base}.{inst_counts[base]:03d}'
    if match(uname, cfg.get('ignore', [])) or match(parent_empty.name, cfg.get('ignore', [])) or match(src_obj.name, cfg.get('ignore', [])):
        ignored.append(uname)
        continue
    m = src_obj.to_mesh()
    if m and len(m.polygons):
        meshes[uname] = Shape(src_obj, m, name=uname, world_mat=inst.matrix_world)
        obj_meta[uname] = dict(obj=None, parent=parent_empty, collections=list(parent_empty.users_collection), instancer=parent_empty)
    src_obj.to_mesh_clear()

if not meshes:
    parser.error('No included mesh faces')

lo = np.min([m.lo for m in meshes.values()], axis=0)
hi = np.max([m.hi for m in meshes.values()], axis=0)
eyes = cfg.get('eyes', [])

# Build combined BVH once for visibility, back-face, and occlusion queries.
vertices, triangles, owners, tri_areas = [], [], [], []
for n, w in meshes.items():
    triangles.extend((w.tri + len(vertices)).tolist())
    vertices.extend(w.p.tolist())
    owners.extend([n] * len(w.tri))
    tri_areas.extend(w.tri_area.tolist())
tree = BVHTree.FromPolygons(vertices, triangles, all_triangles=True)

def first(eye, p):
    d = vec(p) - vec(eye)
    if d.length < 1e-6:
        return None
    return tree.ray_cast(vec(eye), d.normalized(), d.length + .0001)

# Parse declared relations and moving objects.
VALID_RELS = {'rests on', 'fixed to', 'hangs from', 'grows from', 'embedded', 'passes through', 'moves against', 'overhangs'}
relations = {}
relation_tols = {}
for item in cfg.get('relations', []):
    if len(item) == 3:
        pat, rel, b = item
        rtol = None
    elif len(item) == 4:
        pat, rel, b, rtol = item
        rtol = float(rtol)
        if rtol < 0:
            parser.error('Negative relation tolerance')
    else:
        parser.error('Relation must have 3 or 4 items: ' + str(item))
    if rel not in VALID_RELS:
        parser.error('Unknown relation ' + rel)
    if b not in meshes or not names([pat]):
        skips.append('Missing relation endpoint ' + pat + ' / ' + b)
        continue
    for a in names([pat]):
        relations[a, b] = rel
        if rtol is not None:
            relation_tols[a, b] = rtol

walk_spec = cfg.get('walk', {})
floor_names = set(names(walk_spec.get('floors', ['Floor*', 'Ground*'])))
moving_objs = set(names(cfg.get('moving', [])))
for (a, b), rel in relations.items():
    if rel == 'moves against':
        moving_objs.add(a)

explicit_named = set(floor_names) | moving_objs | {o for _, a, b, _ in walk_spec.get('doors', []) for o in (a, b) if o in meshes}
for (a, b) in relations:
    explicit_named.update((a, b))
for key in ('ranges', 'texels', 'feet'):
    for pat in cfg.get(key, {}):
        explicit_named.update(names([pat]))
for key in ('text', 'targets'):
    explicit_named.update(names(cfg.get(key, [])))
if 'walls' in walk_spec:
    explicit_named.update(names(walk_spec['walls']))

def surface_near(x, y, tol):
    # Only test points inside the partner's expanded AABB (necessary condition for distance <= tol).
    for u, w in ((x, y), (y, x)):
        m_v = np.all((u.p >= w.lo - tol) & (u.p <= w.hi + tol), axis=1)
        for p in u.p[m_v]:
            if w.tree.find_nearest(vec(p), tol)[0] is not None:
                return True
        m_m = np.all((u.mid >= w.lo - tol) & (u.mid <= w.hi + tol), axis=1)
        for p in u.mid[m_m][::max(1, int(m_m.sum()) // 120)]:
            if w.tree.find_nearest(vec(p), tol)[0] is not None:
                return True
    return False

# --- 1 & 2. ASSEMBLIES & UNNAMED PART CLUSTERING ---
mesh_asm = {}        # mesh name -> assembly id
asm_source = {}      # assembly id -> 'config' | 'parent' | 'collection' | 'unnamed'
asm_members = defaultdict(list)
asm_internal_joints = Counter()
pair_cache = {}      # (a, b) with a < b -> (overlaps_list, touches_bool)

def assign_asm(n, aid, source):
    if n in mesh_asm:
        return
    mesh_asm[n] = aid
    asm_source[aid] = source
    asm_members[aid].append(n)

# 1a. Config "assemblies": {"Stool*": ["StoolSeat*", "StoolLeg*"]}
for asm_pat, part_pats in cfg.get('assemblies', {}).items():
    pats = [asm_pat] + (part_pats if isinstance(part_pats, list) else [part_pats])
    aid = asm_pat.rstrip('*') or asm_pat
    for n in names(pats):
        assign_asm(n, aid, 'config')

# 1b. Same parent (empty or mesh) in hierarchy, skipping scene-wrapper roots.
empty_desc = defaultdict(set)
empty_branches = defaultdict(set)
for n, info in obj_meta.items():
    if n in mesh_asm:
        continue
    cur = info['parent']
    prev = info['obj'] or info['instancer']
    while cur is not None:
        if cur.type == 'EMPTY':
            empty_desc[cur].add(n)
            empty_branches[cur].add(prev)
        prev = cur
        cur = cur.parent

scene_roots = set()
for e, desc in empty_desc.items():
    branches = len(empty_branches[e])
    has_child_empty = any(c.type == 'EMPTY' and c in empty_desc for c in e.children)
    has_floor_mix = bool(desc & floor_names) and len(desc) > len(floor_names)
    if branches >= 2 and (e.name.lower() in ROOT_NAMES or has_floor_mix or (len(desc) == len(meshes) and has_child_empty)):
        scene_roots.add(e)

parent_groups = defaultdict(list)
for n, info in obj_meta.items():
    if n in mesh_asm:
        continue
    top = None
    cur = info['parent']
    while cur is not None:
        if cur not in scene_roots:
            top = cur
        cur = cur.parent
    if top is not None:
        parent_groups[top].append(n)

for root_obj, members in parent_groups.items():
    if root_obj.name in meshes and root_obj.name not in mesh_asm and root_obj.name not in members:
        members.append(root_obj.name)
    if len(members) >= 2 or root_obj.type == 'EMPTY':
        aid = root_obj.name
        for n in sorted(members):
            assign_asm(n, aid, 'parent')

# 1c. Same collection of a named object (leaf non-generic collection, not holding the whole room).
col_members = defaultdict(list)
for n, info in obj_meta.items():
    if n in mesh_asm:
        continue
    for col in info['collections']:
        if col == bpy.context.scene.collection or col.name.lower() in GENERIC_COLS or len(col.children) > 0:
            continue
        col_members[col].append(n)

valid_cols = {}
for col, mems in col_members.items():
    mset = set(mems)
    if len(mems) < 2:
        continue
    if (mset & floor_names) and len(mset) > len(floor_names):
        continue
    fams = {family(x) for x in mems}
    if len(mems) == len(meshes) and len(fams) >= 4:
        continue
    valid_cols[col] = mems

for n, info in obj_meta.items():
    if n in mesh_asm:
        continue
    cands = [col for col in info['collections'] if col in valid_cols]
    if cands:
        best_col = min(cands, key=lambda c: len(valid_cols[c]))
        assign_asm(n, best_col.name, 'collection')

# 2. Unnamed parts: cluster touching unnamed meshes into unnamed assemblies.
unnamed_set = {
    n for n in meshes
    if n not in mesh_asm and n not in explicit_named and family(n).lower() in UNNAMED_BASES
}
unnamed_adj = defaultdict(set)
u_ordered = sorted(unnamed_set, key=lambda n: meshes[n].lo[0])
for i, a in enumerate(u_ordered):
    x = meshes[a]
    for b in u_ordered[i + 1:]:
        y = meshes[b]
        if y.lo[0] > x.hi[0] + gap:
            break
        if (np.minimum(x.hi, y.hi) - np.maximum(x.lo, y.lo)).min() < -gap:
            continue
        ov = x.tree.overlap(y.tree)
        touch = bool(ov) or surface_near(x, y, gap)
        key = (a, b) if a < b else (b, a)
        pair_cache[key] = (ov, touch)
        if touch:
            unnamed_adj[a].add(b)
            unnamed_adj[b].add(a)

u_seen = set()
u_clusters = []
unnamed_singles = []
for u in sorted(unnamed_set):
    if u in u_seen:
        continue
    comp = []
    q = deque([u])
    u_seen.add(u)
    while q:
        cur = q.popleft()
        comp.append(cur)
        for nxt in unnamed_adj[cur]:
            if nxt not in u_seen:
                u_seen.add(nxt)
                q.append(nxt)
    if len(comp) >= 2:
        u_clusters.append(sorted(comp))
    else:
        unnamed_singles.append(u)

u_clusters.sort(key=lambda c: (-len(c), c[0]))
for idx, comp in enumerate(u_clusters, 1):
    aid = f'unnamed#{idx}'
    for n in comp:
        assign_asm(n, aid, 'unnamed')

unnamed_advice = ''
if unnamed_set:
    sample_fams = sorted({family(n) or '(blank)' for n in unnamed_set})[:5]
    unnamed_advice = (
        f'{len(unnamed_set)} unnamed meshes ({", ".join(sample_fams)}) were clustered by contact into '
        f'{len(u_clusters)} unnamed assemblies ({len(unnamed_singles)} isolated parts). '
        'Name or parent parts that belong together so joints inside an object are separated from crossings between distinct objects.'
    )
    skips.append(unnamed_advice)

def is_unnamed(n):
    return n in unnamed_set

def same_assembly(a, b):
    return a in mesh_asm and b in mesh_asm and mesh_asm[a] == mesh_asm[b]

def group_label(n):
    if n in mesh_asm:
        aid = mesh_asm[n]
        if asm_source[aid] == 'unnamed':
            f = family(n)
            return f'unnamed({f})' if f else 'unnamed'
        return family(aid) or aid
    if is_unnamed(n):
        f = family(n)
        return f'unnamed({f})' if f else 'unnamed'
    return family(n) or n

# --- WALKABILITY ---
walk_data = {}
def walking():
    spec = walk_spec
    floors = sorted(floor_names)
    if not floors:
        skips.append('Walk grid needs tagged floors')
        return {}, []
    walls = [meshes[n] for n in names(spec.get('walls', ['*'])) if n not in floors]
    for title, a, b, axis in spec.get('doors', []):
        if a not in meshes or b not in meshes:
            skips.append('Door missing ' + title)
            continue
        x, y = sorted((meshes[a], meshes[b]), key=lambda w: w.c[axis])
        width = y.lo[axis] - x.hi[axis]
        if width < 2 * args.radius:
            issue('narrow door', a, b, f'{title}: {width:.3f} m clear for {2 * args.radius:.3f} m body',
                  meta=dict(axis=axis))
    xmin, ymin, xmax, ymax = spec.get('bounds', [*lo[:2], *hi[:2]])
    c = args.cell
    if (xmax - xmin) * (ymax - ymin) / c ** 2 > 250000:
        parser.error('Walk grid too large. Set bounds or increase --cell')
    cells = {}
    for i, x in enumerate(np.arange(xmin + args.radius, xmax - args.radius, c)):
        for j, y in enumerate(np.arange(ymin + args.radius, ymax - args.radius, c)):
            z = max((h for n in floors if (h := meshes[n].hit(x, y)) is not None), default=None)
            if z is None:
                continue
            near = [w for w in walls if math.hypot(max(w.lo[0] - x, x - w.hi[0], 0), max(w.lo[1] - y, y - w.hi[1], 0)) < args.radius]
            z = max([z] + [w.hi[2] for w in near if z < w.hi[2] <= z + args.step])
            if any(w.lo[2] < z + args.height and w.hi[2] > z + gap for w in near):
                continue
            cells[i, j] = np.array([x, y, z])
    walk_data.update(bounds=(xmin, ymin, xmax, ymax), floors=floors, walls=[w.name for w in walls], cells=cells, reachable=set(), start=None)
    if not cells:
        issue('no walk cells', floors[0], detail='grid fully blocked')
        return {'cells': 0}, []
    start = np.array(spec.get('start', cells[next(iter(cells))][:2]))
    walk_data['start'] = start
    seed = min(cells, key=lambda k: np.linalg.norm(cells[k][:2] - start))
    if np.linalg.norm(cells[seed][:2] - start) > c:
        issue('blocked start', floors[0], detail='start moved to nearest free cell')
    parent = {seed: None}
    queue = deque([seed])
    while queue:
        p = queue.popleft()
        for d, e in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            q = p[0] + d, p[1] + e
            if q in cells and q not in parent and abs(cells[q][2] - cells[p][2]) <= args.step:
                parent[q] = p
                queue.append(q)
    walk_data['reachable'] = set(parent)
    if len(parent) < len(cells):
        q = next(k for k in cells if k not in parent)
        issue('unreachable', floors[0], detail=f'{len(cells) - len(parent)} disconnected cells, example {cells[q].round(2)}')
    q = next(reversed(parent))
    path = []
    while q is not None:
        path.append(cells[q] + [0, 0, args.height * .88])
        q = parent[q]
    return dict(cells=len(cells), reachable=len(parent), diameter=2 * args.radius, step=args.step, height=args.height, spacing=c), path[::-1]

grid, path = walking()
points = path[::max(1, len(path) // 4)][:4]
views = [np.array(e, float) for e in eyes] + [np.array(p, float) for p in points]

# --- SINGLE-PASS VISIBILITY, SCREEN SIZE & BACK-FACE SCAN ---
mesh_vis = {}  # name -> dict(visible, screen, back_hits, total_hits, back_share, back_screen, back_eye)
def scan_views():
    results = []
    targets = names(cfg.get('targets', []))
    if not targets or not eyes:
        skips.append('Target sight needs eyes and matching targets')
    def is_flush_attachment(blocker, target, hit_pos):
        if blocker == target or same_assembly(blocker, target):
            return True
        if relations.get((blocker, target)) in ('embedded', 'fixed to'):
            nearest = meshes[target].tree.find_nearest(hit_pos)
            if nearest[3] is not None and nearest[3] <= 0.15:
                return True
        return False
    for eye in eyes:
        for n in targets:
            w = meshes[n]
            pts = w.mid[::max(1, len(w.mid) // 90)]
            hit = Counter()
            ext_hit = Counter()
            vis_count = 0
            for p in pts:
                r = first(eye, p)
                if r and r[2] is not None:
                    h_name = owners[r[2]]
                    hit[h_name] += 1
                    if is_flush_attachment(h_name, n, r[0]):
                        vis_count += 1
                    else:
                        ext_hit[h_name] += 1
            share = vis_count / len(pts)
            results.append(dict(eye=eye, target=n, samples=len(pts), visible=round(share, 4), hits=dict(hit)))
            if share < cfg.get('min_visible', .5):
                blocker = ext_hit.most_common(1)[0][0] if ext_hit else ''
                issue('sight blocked', n, blocker, f'{share:.1%} from {eye}', meta=dict(eye=list(eye)))
    if not views:
        skips.append('No eyes or walk-side views for visibility and back-face checks')
        for n, w in meshes.items():
            mesh_vis[n] = dict(visible=None, screen=0.0, back_hits=0, total_hits=0, back_share=0.0, back_screen=0.0, back_eye=None)
        return results
    for n, w in meshes.items():
        pts = w.mid[::max(1, len(w.mid) // 48)]
        vis_hits = 0
        back_hits = 0
        back_screen = 0.0
        best_screen = 0.0
        best_back_eye = None
        best_back_pt = None
        for eye in views:
            d_c = max(0.1, float(np.linalg.norm(w.c - eye)))
            est_scr = min(1.0, (w.diag / d_c) * 0.866)
            for p in pts:
                r = first(eye, p)
                if r and r[2] is not None and owners[r[2]] == n:
                    vis_hits += 1
                    if est_scr > best_screen:
                        best_screen = est_scr
                    to_eye = vec(eye) - r[0]
                    dist = max(0.05, to_eye.length)
                    if r[1].dot(to_eye / dist) < -.01:
                        back_hits += 1
                        a_scr = tri_areas[r[2]] / (dist * dist)
                        if a_scr > back_screen:
                            back_screen = a_scr
                            best_back_eye = eye.tolist()
                            best_back_pt = np.array(r[0], float).tolist()
        if best_screen == 0.0:
            # Record potential screen size from closest view even when occluded.
            d_min = min(max(0.1, float(np.linalg.norm(w.c - eye))) for eye in views)
            pot_screen = min(1.0, (w.diag / d_min) * 0.866)
        else:
            pot_screen = best_screen
        back_share = back_hits / vis_hits if vis_hits else 0.0
        mesh_vis[n] = dict(
            visible=vis_hits > 0, screen=round(best_screen if vis_hits else pot_screen, 4),
            vis_screen=round(best_screen, 4), back_hits=back_hits, total_hits=vis_hits,
            back_share=round(back_share, 4), back_screen=round(back_screen, 6), back_eye=best_back_eye,
        )
        if back_hits > 0:
            issue('visible back face', n,
                  detail=f'{back_hits}/{vis_hits} visible samples ({back_share:.0%}) from {np.round(best_back_eye, 2)}',
                  meta=dict(eye=best_back_eye, pt=best_back_pt, back_share=back_share, back_screen=back_screen))
    return results

sights = scan_views()

def point_visible_from_views(pt, normal, allowed_owners):
    if not views:
        return True
    p_tgt = pt - normal * 0.002
    for eye in views:
        to_eye = eye - pt
        dist = float(np.linalg.norm(to_eye))
        if dist < 1e-4 or float(normal @ (to_eye / dist)) <= 0.02:
            continue
        r = first(eye, p_tgt)
        if r and r[2] is not None and owners[r[2]] in allowed_owners and (r[0] - vec(pt)).length < 0.02:
            return True
    return False

# --- CHECKS ---
contacts = defaultdict(set)

def check_relations():
    embed_default = float(cfg.get('embed_tolerance', gap))
    for (a, b), rel in relations.items():
        x, y = meshes[a], meshes[b]
        rtol = relation_tols.get((a, b))
        if rel in ('rests on', 'grows from'):
            ds = []
            hs = []
            missing = 0
            for X, Y, Z in x.feet():
                h = y.hit(X, Y)
                if h is None:
                    missing += 1
                else:
                    hs.append(h)
                    ds.append(Z - h)
            if missing:
                issue('missed receiver', a, b, f'{missing} samples have no surface below on declared receiver',
                      meta=dict(declared_broken=True))
            slope_span = (max(hs) - min(hs)) if hs else 0.0
            if slope_span <= gap:
                tol = rtol if rtol is not None else gap
                if ds and max(ds) > tol:
                    issue('floating', a, b, f'max gap {max(ds):.4f} m, {len(ds)} hits',
                          meta=dict(declared_broken=True, float_gap=float(max(ds))))
                if ds and min(ds) < -tol and rel == 'rests on':
                    issue('sunk', a, b, f'min gap {min(ds):.4f} m',
                          meta=dict(declared_broken=True, depth_m=float(-min(ds)), rel_depth=float(-min(ds)) / max(x.med_span, 1e-4)))
            else:
                # Sloped receiver: keep catching all-feet float or sink, allow rigid seating across modest terrain slope.
                if ds and min(ds) > gap:
                    issue('floating', a, b, f'max gap {max(ds):.4f} m (min {min(ds):.4f} m on slope), {len(ds)} hits',
                          meta=dict(declared_broken=True, float_gap=float(max(ds))))
                elif ds and max(ds) < -gap and rel == 'rests on':
                    issue('sunk', a, b, f'min gap {min(ds):.4f} m (max {max(ds):.4f} m on slope)',
                          meta=dict(declared_broken=True, depth_m=float(-min(ds)), rel_depth=float(-min(ds)) / max(x.med_span, 1e-4)))
                elif ds:
                    float_tol = rtol if rtol is not None else (gap + min(slope_span, 0.06))
                    sink_tol = rtol if rtol is not None else (gap + min(slope_span, 0.08))
                    if max(ds) > float_tol:
                        issue('floating', a, b, f'max gap {max(ds):.4f} m (slope {slope_span:.3f} m), {len(ds)} hits',
                              meta=dict(declared_broken=True, float_gap=float(max(ds))))
                    if min(ds) < -sink_tol and rel == 'rests on':
                        issue('sunk', a, b, f'min gap {min(ds):.4f} m (slope {slope_span:.3f} m)',
                              meta=dict(declared_broken=True, depth_m=float(-min(ds)), rel_depth=float(-min(ds)) / max(x.med_span, 1e-4)))
        elif rel == 'overhangs':
            tol = rtol if rtol is not None else gap
            ov = x.tree.overlap(y.tree)
            if not ov:
                pts_x = x.p[::max(1, len(x.p) // 256)]
                pts_xm = x.mid[::max(1, len(x.mid) // 256)]
                pts_y = y.p[::max(1, len(y.p) // 256)]
                pts_ym = y.mid[::max(1, len(y.mid) // 256)]
                dist = min(
                    min(y.tree.find_nearest(vec(p))[3] for p in pts_x),
                    min(y.tree.find_nearest(vec(p))[3] for p in pts_xm),
                    min(x.tree.find_nearest(vec(p))[3] for p in pts_y),
                    min(x.tree.find_nearest(vec(p))[3] for p in pts_ym),
                )
                if dist > tol:
                    kind = 'floating' if (x.lo[2] > y.hi[2] - tol or x.c[2] > y.c[2]) else 'detached'
                    issue(kind, a, b, f'overhangs, nearest distance {dist:.4f} m',
                          meta=dict(declared_broken=True, float_gap=float(dist)))
            elif x.hi[2] < y.lo[2] - tol:
                issue('sunk', a, b, 'overhangs, entirely below receiver', meta=dict(declared_broken=True))
        elif rel in ('fixed to', 'hangs from', 'embedded'):
            tol = rtol if rtol is not None else (embed_default if rel == 'embedded' else gap)
            dist = min(y.tree.find_nearest(vec(p))[3] for p in x.p)
            dist = min(dist, min(x.tree.find_nearest(vec(p))[3] for p in y.p))
            if dist > tol and not x.tree.overlap(y.tree) and not (rel == 'embedded' and y.inside(x.c)):
                issue('detached', a, b, f'{rel}, nearest sampled distance {dist:.4f} m',
                      meta=dict(declared_broken=True, float_gap=float(dist)))
        elif rel == 'moves against':
            ov = x.tree.overlap(y.tree)
            if ov:
                dm, rdep, pt = penetration_depth(x, y, ov)
                if dm > gap:
                    issue('penetration', a, b, f'moves against crossed by {dm:.4f} m ({rdep:.0%} of smaller)',
                          meta=dict(declared_broken=True, depth_m=dm, rel_depth=rdep, pt=pt))

def coplanar_info(x, y):
    # Sample triangle interiors near partner AABB; require nearly parallel same-facing planes.
    best = None
    vis_found = False
    for u, w in ((x, y), (y, x)):
        mask = np.all((u.mid >= w.lo - 0.001) & (u.mid <= w.hi + 0.001), axis=1)
        idxs = np.where(mask)[0]
        if not len(idxs):
            continue
        step = max(1, len(idxs) // 160)
        for idx in idxs[::step]:
            p = u.mid[idx]
            n = u.norm[idx]
            q, normal, _, d = w.tree.find_nearest(vec(p), .00035)
            if q is not None and float(n @ np.array(normal)) > .99998:
                vis = point_visible_from_views(p, n, {x.name, y.name})
                cand = (vis, float(u.tri_area[idx]), float(d), p.copy(), n.copy())
                if best is None or (cand[0], cand[1]) > (best[0], best[1]):
                    best = cand
                if vis:
                    vis_found = True
                    break
        if vis_found:
            break
    if best is None:
        return None
    vis, area, d, pt, n = best
    return dict(visible=vis, area=area, dist=d, pt=pt.tolist(), normal=n.tolist(),
                note=f'same facing within {d:.6f} m' + (' (visible)' if vis else ' (occluded/edge)'))

def penetration_depth(x, y, intersections):
    best_d = 0.0
    best_pt = None
    through_rel = 0.0
    for side, (u, w) in enumerate(((x, y), (y, x))):
        cand_pts = []
        if intersections:
            t_idx = sorted({pair[side] for pair in intersections[:80]})
            v_idx = np.unique(u.tri[t_idx])
            cand_pts.append(u.p[v_idx[:120]])
        mv = np.all((u.p >= w.lo) & (u.p <= w.hi), axis=1)
        if mv.any():
            pv = u.p[mv]
            cand_pts.append(pv[::max(1, len(pv) // 100)])
        mm = np.all((u.mid >= w.lo) & (u.mid <= w.hi), axis=1)
        if mm.any():
            pm = u.mid[mm]
            cand_pts.append(pm[::max(1, len(pm) // 100)])
        if cand_pts:
            pts = np.vstack(cand_pts)
            for p in pts:
                if w.inside(p, margin=gap):
                    d = float(w.tree.find_nearest(vec(p))[3])
                    if d > best_d:
                        best_d = d
                        best_pt = p.copy()
        # Edge-through-face / X-crossing probe when vertices lie outside a thin partner solid.
        if intersections and not w.open:
            edges_seen = set()
            for pair in intersections[:60]:
                t = u.tri[pair[side]]
                for i0, i1 in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
                    ek = (i0, i1) if i0 < i1 else (i1, i0)
                    if ek in edges_seen:
                        continue
                    edges_seen.add(ek)
                    p0, p1 = u.p[i0], u.p[i1]
                    seg = p1 - p0
                    slen = float(np.linalg.norm(seg))
                    if slen < 1e-4:
                        continue
                    sdir = vec(seg / slen)
                    h1 = w.tree.ray_cast(vec(p0), sdir, slen)[0]
                    if h1 is None:
                        continue
                    rem = slen - (h1 - vec(p0)).length - 0.0002
                    if rem <= gap:
                        continue
                    h2 = w.tree.ray_cast(h1 + sdir * 0.0002, sdir, rem)[0]
                    if h2 is None:
                        continue
                    chord = (h2 - h1).length
                    if chord <= gap:
                        continue
                    mid_p = np.array((h1 + h2) * 0.5, float)
                    if w.inside(mid_p, margin=gap):
                        d_in = float(w.tree.find_nearest(vec(mid_p))[3])
                        if d_in > best_d:
                            best_d = d_in
                            best_pt = mid_p
                        tail = min((h1 - vec(p0)).length, (vec(p1) - h2).length)
                        if (d_in > gap and tail > 2 * gap and
                                d_in >= 0.35 * min(float(w.span.min()), float(u.span.min())) and
                                not w.inside(p0, margin=0.0005) and not w.inside(p1, margin=0.0005)):
                            through_rel = max(through_rel, min(1.0, chord / max(float(w.span.min()), 1e-4)))
    if best_pt is None and intersections:
        pts = np.array([x.mid[i] for i, _ in intersections[:40]])
        best_pt = pts.mean(0)
    smaller = max(1e-4, min(x.med_span, y.med_span))
    rel = max(best_d / smaller, through_rel)
    return best_d, rel, (best_pt.tolist() if best_pt is not None else None)

def check_pairs():
    ordered = sorted(meshes, key=lambda n: meshes[n].lo[0])
    count = 0
    for i, a in enumerate(ordered):
        x = meshes[a]
        for b in ordered[i + 1:]:
            y = meshes[b]
            if y.lo[0] > x.hi[0] + gap:
                break
            if (a, b) in relations or (b, a) in relations:
                continue
            overlap = np.minimum(x.hi, y.hi) - np.maximum(x.lo, y.lo)
            if overlap.min() < -gap:
                continue
            count += 1
            in_same = same_assembly(a, b)
            # Duplicate / near duplicate: always check, even inside assemblies.
            if len(x.p) == len(y.p) and np.linalg.norm(x.c - y.c) < .01:
                def canon(m):
                    p = np.round(m.p - m.c, 5)
                    return p[np.lexsort(p.T)]
                if np.max(np.abs(canon(x) - canon(y))) < .0001:
                    kind = 'duplicate' if np.linalg.norm(x.c - y.c) < .00005 else 'near duplicate'
                    issue(kind, a, b, 'coincident vertex sets within 1 cm', 'question')
                    contacts[a].add(b)
                    contacts[b].add(a)
                    continue
            # Coplanar check: inside an assembly, report only flickering faces a viewer can see.
            cop = coplanar_info(x, y)
            if cop and (not in_same or cop['visible']):
                issue('coplanar', a, b, cop['note'], 'question',
                      meta=dict(pt=cop['pt'], normal=cop['normal'], cop_visible=cop['visible']))
            key = (a, b) if a < b else (b, a)
            if key in pair_cache:
                intersections, touches = pair_cache[key]
            else:
                intersections = x.tree.overlap(y.tree)
                touches = bool(intersections) or surface_near(x, y, gap)
            # Enclosed shell check: always report (hidden enclosed objects must never vanish).
            contained = False
            if not intersections:
                for u, w in ((x, y), (y, x)):
                    if np.all(u.lo >= w.lo - gap) and np.all(u.hi <= w.hi + gap) and w.inside(u.p[0]):
                        issue('enclosed', u.name, w.name, 'shell inside another solid', 'question')
                        contained = True
                        break
            if contained:
                continue
            if touches:
                contacts[a].add(b)
                contacts[b].add(a)
                if in_same:
                    asm_internal_joints[mesh_asm[a]] += 1
                    continue
                depth_m, rel_depth, pt = penetration_depth(x, y, intersections)
                if depth_m > gap:
                    detail = f'undeclared crossing, depth {depth_m:.4f} m ({rel_depth:.0%} of smaller object)'
                    issue('penetration', a, b, detail, 'question',
                          meta=dict(depth_m=depth_m, rel_depth=rel_depth, pt=pt))
                else:
                    issue('contact', a, b, 'undeclared, confirm intended joint', 'question',
                          meta=dict(pt=pt))
    return count

def check_objects():
    for a, x in meshes.items():
        if x.open:
            issue('open edges', a, detail=f'{x.open} unpaired directed edges')
        if x.det < 0:
            issue('negative scale', a, detail='negative world determinant')
            if match(a, cfg.get('text', ['*Text*', '*Sign*'])):
                issue('mirrored text', a, detail='odd reflection on labelled text, check pixels')
        elif x.open == 0 and x.signed_vol < -1e-7:
            issue('inside out', a, detail=f'closed shell has inward normals (signed volume {x.signed_vol:.4g} m^3)')
        for pat, ranges in cfg.get('ranges', {}).items():
            if fnmatchcase(a, pat) and any(not l <= d <= h for d, (l, h) in zip(x.size, ranges)):
                issue('size range', a, detail=f'{x.size.round(3)} m outside {ranges}')
        peers = [m for n, m in meshes.items() if family(n) == family(a) and n != a]
        if len(peers) >= 3 and family(a).lower() not in UNNAMED_BASES:
            mid = np.median([p.size for p in peers], axis=0)
            ratio = (x.size + .00001) / (mid + .00001)
            if np.any((ratio > 1.8) | (ratio < .55)):
                near_peer = min(peers, key=lambda p: float(np.linalg.norm(p.c - x.c)))
                issue('peer size', a, near_peer.name, 'ratio to median ' + str(ratio.round(2)))
        if x.density is not None:
            d_peers = [p for p in peers if p.density is not None]
            if d_peers:
                med_d = float(np.median([p.density for p in d_peers]))
                if not .5 * med_d <= x.density <= 2 * med_d:
                    near_dp = min(d_peers, key=lambda p: float(np.linalg.norm(p.c - x.c)))
                    ratio_d = max(x.density / max(med_d, 1e-6), med_d / max(x.density, 1e-6))
                    issue('texel density', a, near_dp.name, f'{x.density:.1f} vs median {med_d:.1f} texels/m',
                          meta=dict(texel_ratio=ratio_d))
        # Parts attached to nothing: unattached float OR disconnected member of a named assembly.
        in_named_asm = a in mesh_asm and asm_source[mesh_asm[a]] != 'unnamed' and len(asm_members[mesh_asm[a]]) >= 2
        asm_mates = (set(asm_members[mesh_asm[a]]) - {a}) if in_named_asm else set()
        if not any(a in pair for pair in relations) and x.lo[2] > lo[2] + gap and not contacts[a]:
            candidates = [w for w in meshes.values() if w != x and w.hi[2] <= x.lo[2] + gap and w.hit(*x.c[:2]) is not None]
            y = max(candidates, key=lambda w: w.hi[2], default=None)
            note = 'no declared support or touching neighbour'
            fgap = float(x.lo[2] - lo[2])
            if y:
                heights = [Z - h for X, Y, Z in x.feet() if (h := y.hit(X, Y)) is not None]
                if heights:
                    fgap = float(min(heights))
                    note += f', possible float over {y.name}: {min(heights):.4f} to {max(heights):.4f} m'
            if in_named_asm:
                note += f' (part of assembly {mesh_asm[a]} attached to nothing)'
            issue('support unknown', a, y.name if y else '', note, 'question', meta=dict(float_gap=fgap))
        elif in_named_asm and not (contacts[a] & asm_mates) and not any(a in pair for pair in relations):
            nearest = min(asm_mates, key=lambda m: float(np.linalg.norm(meshes[m].c - x.c)))
            dist = float(min(meshes[nearest].tree.find_nearest(vec(p))[3] for p in x.p[::max(1, len(x.p) // 64)]))
            issue('detached part', a, nearest,
                  f'part of assembly {mesh_asm[a]} touches no other part of it (nearest {nearest} at {dist:.4f} m)',
                  meta=dict(float_gap=dist))

def repeated():
    # Group at object/assembly level so parts inside one assembly do not look like repeated neighbours.
    groups = defaultdict(list)
    for a, x in meshes.items():
        named_a = not is_unnamed(a)
        close = sorted(
            (np.linalg.norm(x.c - y.c), n) for n, y in meshes.items()
            if n != a and not same_assembly(a, n) and (not named_a or not is_unnamed(n))
        )
        if len(close) < 2 or close[1][0] > 1.5:
            continue
        key = (group_label(a), tuple(sorted(
            (group_label(b), tuple(np.round(np.round(meshes[b].c - x.c, 4) / .04))) for _, b in close[:2]
        )))
        groups[key].append((a, [b for _, b in close[:2]]))
    for key, g in groups.items():
        if len(g) >= 3:
            members = [a for a, _ in g]
            all_ctx = sorted({x for a, ns in g for x in [a, *ns]})
            issue('repeated group', members[0], members[1],
                  'same two neighbours near ' + ', '.join(members), 'question',
                  meta=dict(context=all_ctx))

check_relations()
candidates = check_pairs()
check_objects()
repeated()

# --- 3 & 4 & 5. EVIDENCE, RANKING, SECTIONS, ONE ROW PER PATTERN ---
def build_evidence(f):
    ns = f['objects']
    kind = f['kind']
    meta = f['_meta']
    vis_list = [mesh_vis[n]['visible'] for n in ns]
    visible = None if any(v is None for v in vis_list) else any(vis_list)
    if kind == 'coplanar' and 'cop_visible' in meta:
        visible = bool(meta['cop_visible'])
    screen = max((mesh_vis[n]['vis_screen'] if mesh_vis[n]['visible'] else mesh_vis[n]['screen'] for n in ns), default=0.0)
    if kind in ('penetration', 'coplanar') and len(ns) == 2:
        # Screen size of the smaller participant better reflects visual prominence of a joint.
        screen = min(mesh_vis[n]['screen'] for n in ns)
    depth_m = float(meta.get('depth_m', 0.0))
    rel_depth = float(meta.get('rel_depth', 0.0))
    declared_broken = bool(meta.get('declared_broken', False))
    moving = any(n in moving_objs for n in ns)
    named_all = all(not is_unnamed(n) for n in ns)
    named_pair = len(ns) == 2 and named_all and not same_assembly(ns[0], ns[1])
    back_share = float(meta.get('back_share', 0.0))
    back_screen = float(meta.get('back_screen', 0.0))
    float_gap = float(meta.get('float_gap', 0.0))
    return dict(
        visible=visible, screen=round(screen, 4), depth_m=round(depth_m, 4),
        rel_depth=round(rel_depth, 4), declared_broken=declared_broken,
        moving=moving, named_pair=named_pair, named=named_all,
        back_share=round(back_share, 4), back_screen=round(back_screen, 6),
        float_gap=round(float_gap, 4),
    )

def rank_finding(f):
    kind = f['kind']
    ev = f['evidence']
    vis = ev['visible'] is not False
    scr = ev['screen']
    # Base priority score from measurable evidence (0..100).
    score = 20.0 * (1.0 if vis else 0.25) + 25.0 * min(1.0, scr * 3.0)
    if ev['declared_broken']:
        score += 45.0
    if ev['moving']:
        score += 20.0
    if ev['rel_depth'] > 0:
        score += 35.0 * min(1.0, ev['rel_depth'] / 0.25)
    if ev['float_gap'] > gap:
        score += 20.0 * min(1.0, ev['float_gap'] / 0.2)

    # Determine section strictly from evidence + Rule 5 non-demotion guarantees.
    if kind in ('floating', 'sunk', 'detached', 'missed receiver', 'detached part',
                'unreachable', 'narrow door', 'no walk cells', 'blocked start', 'sight blocked',
                'mirrored text', 'inside out', 'size range', 'duplicate', 'near duplicate'):
        section = 'Look first'
        score = max(score, 75.0)
    elif kind == 'negative scale':
        section = 'Look first' if ev['named'] else 'Probably intended, confirm'
        score = max(score, 72.0 if ev['named'] else 48.0)
    elif kind == 'enclosed':
        section = 'Look first' if ev['named'] else 'Probably intended, confirm'
        score = max(score, 75.0 if ev['named'] else 50.0)
    elif kind == 'visible back face':
        if ev['back_share'] >= 0.05 or ev['back_screen'] >= 0.005:
            section = 'Look first'
            score = max(score, 75.0)
        elif ev['named'] and ev['back_screen'] >= 0.001:
            section = 'Probably intended, confirm'
            score = max(score, 45.0)
        else:
            section = 'Counts only'
            score = min(score, 25.0)
    elif kind == 'open edges':
        if ev['named'] and (vis or scr >= 0.05):
            section = 'Look first' if mesh_vis[f['objects'][0]]['back_hits'] > 0 else 'Probably intended, confirm'
            score = max(score, 55.0)
        elif ev['named']:
            section = 'Probably intended, confirm'
            score = max(score, 42.0)
        else:
            section = 'Counts only'
            score = min(score, 25.0)
    elif kind == 'peer size':
        section = 'Look first' if (ev['named'] and (vis or scr >= 0.04)) else 'Probably intended, confirm'
        score = max(score, 70.0 if section == 'Look first' else 50.0)
    elif kind in ('texel density', 'uv patches'):
        ratio_d = f['_meta'].get('texel_ratio', 2.0)
        section = 'Look first' if (ratio_d >= 4.0 or (vis and scr >= 0.06)) else 'Probably intended, confirm'
        score = max(score, 68.0 if section == 'Look first' else 48.0)
    elif kind == 'support unknown':
        if ev['named'] and (ev['float_gap'] >= 0.02 or vis):
            section = 'Look first'
            score = max(score, 70.0)
        else:
            section = 'Probably intended, confirm'
            score = max(score, 45.0)
    elif kind == 'penetration':
        deep = ev['rel_depth'] >= 0.05 and ev['depth_m'] > gap
        if ev['named_pair'] and deep:
            section = 'Look first' if (vis or ev['rel_depth'] >= 0.12 or ev['moving']) else 'Probably intended, confirm'
            score = max(score, 74.0 if section == 'Look first' else 56.0)
        elif ev['moving'] and ev['depth_m'] > 2 * gap:
            section = 'Look first'
            score = max(score, 72.0)
        elif deep and ev['depth_m'] > 2 * gap:
            section = 'Probably intended, confirm'
            score = max(score, 46.0)
        elif ev['named_pair'] and vis and ev['rel_depth'] >= 0.025:
            section = 'Probably intended, confirm'
            score = max(score, 40.0)
        else:
            section = 'Counts only'
            score = min(score, 28.0)
    elif kind == 'coplanar':
        if ev['visible']:
            section = 'Look first' if (ev['named_pair'] or scr >= 0.15) else 'Probably intended, confirm'
            score = max(score, 70.0 if section == 'Look first' else 50.0)
        elif ev['named_pair']:
            section = 'Probably intended, confirm'
            score = max(score, 52.0)
        else:
            section = 'Counts only'
            score = min(score, 22.0)
    elif kind == 'repeated group':
        if ev['named']:
            section = 'Probably intended, confirm'
            score = max(score, 45.0)
        else:
            section = 'Counts only'
            score = min(score, 20.0)
    elif kind == 'contact':
        if ev['moving']:
            section = 'Probably intended, confirm'
            score = max(score, 42.0)
        else:
            section = 'Counts only'
            score = min(score, 18.0)
    else:
        section = 'Probably intended, confirm'
    return round(min(100.0, score), 1), section

# Compute evidence, pattern, priority, and section for every finding.
pattern_buckets = defaultdict(list)
for idx, f in enumerate(findings):
    ns = f['objects']
    labels = [group_label(n) for n in ns]
    if f['kind'] in SYMMETRIC_KINDS:
        labels = sorted(labels)
    pat_key = (f['kind'], tuple(labels))
    f['pattern'] = f"{f['kind']}: {' + '.join(labels)}"
    f['assemblies'] = [mesh_asm.get(n, '') for n in ns]
    f['evidence'] = build_evidence(f)
    f['priority'], f['section'] = rank_finding(f)
    f['image'] = ''
    pattern_buckets[pat_key].append(idx)

# Build one grouped row per pattern, picking the worst case for section, priority, and picture.
groups = []
for pat_key, idxs in pattern_buckets.items():
    worst_idx = min(idxs, key=lambda i: (SECTION_ORDER[findings[i]['section']], -findings[i]['priority'], i))
    wf = findings[worst_idx]
    members = [
        dict(findingIndex=i, objects=findings[i]['objects'], detail=findings[i]['detail'],
             priority=findings[i]['priority'], section=findings[i]['section'])
        for i in sorted(idxs, key=lambda i: (SECTION_ORDER[findings[i]['section']], -findings[i]['priority'], i))
    ]
    groups.append(dict(
        section=wf['section'], priority=wf['priority'], kind=wf['kind'],
        pattern=wf['pattern'], count=len(idxs), objects=wf['objects'],
        detail=wf['detail'], evidence=wf['evidence'], image='',
        worstIndex=worst_idx, members=members, _worst_meta=wf['_meta'], _idxs=idxs,
    ))

groups.sort(key=lambda g: (SECTION_ORDER[g['section']], -g['priority'], -g['count'], g['pattern']))

# --- RENDERER & DIAGNOSTIC PICTURES ---
def write_png(name, pixels):
    def chunk(t, d):
        return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    h, w = pixels.shape[:2]
    data = b''.join(b'\0' + row.tobytes() for row in pixels)
    (out / name).write_bytes(
        b'\x89PNG\r\n\x1a\n' +
        chunk(b'IHDR', struct.pack('>2I5B', w, h, 8, 2, 0, 0, 0)) +
        chunk(b'IDAT', zlib.compress(data, 3)) +
        chunk(b'IEND', b'')
    )

def picture(filename, eye, aim, focus=(), mode='shared', context=(), mark_tris=None):
    """Compact two-sided CPU depth rasterizer.
    Modes:
      'shared'   : real shared depth between objects so crossings/sinks/gaps show cleanly
      'xray'     : blue outer shell drawn translucent, orange inner object drawn through it (enclosed)
      'zfight'   : shared depth with magenta/orange stripe where surfaces coincide within 2mm (coplanar/duplicate)
      'backface' : highlights back-facing triangles in bright magenta (visible back face / inside out)
      'blocked'  : real depth from the viewer eye + x-ray inset showing hidden target behind blocker
    """
    W, H = 480, 300
    im = np.full((H, W, 3), [25, 33, 48], np.uint8)
    depth = np.full((H, W), np.inf)
    eye = np.array(eye, float)
    aim = np.array(aim, float)
    def unit(x):
        return x / max(1e-12, float(np.linalg.norm(x)))
    f = unit(aim - eye)
    r = unit(np.cross(f, [0, 1, 0] if abs(f[2]) > .999 else [0, 0, 1]))
    up = np.cross(r, f)
    basis = np.array([r, -up, f]).T

    light_dir = np.array([-.36, -.48, .8])

    def draw_mesh(name, col, dst_im, dst_depth, alpha=1.0, mark_back=False, ref_depth=None, hi_tris=None):
        w = meshes[name]
        coords = (w.p - eye) @ basis
        if coords[:, 2].max() < .03:
            return
        t_pts = coords[w.tri]
        z_tri = t_pts[:, :, 2]
        in_front = z_tri.max(1) >= .03
        if not in_front.any():
            return
        shades = .52 + .47 * np.abs(w.norm @ light_dir)
        base_col = np.array(col, float)
        back_col = np.array([240.0, 48.0, 150.0])
        is_back_all = (np.einsum('ij,ij->i', w.norm, eye - w.mid) < 0) if mark_back else None
        hi_set = set(hi_tris) if hi_tris else None

        # Fast vectorized culling for unclipped triangles (vast majority of scene triangles).
        unclipped = in_front & (z_tri.min(1) >= .03)
        u_idx = np.where(unclipped)[0]
        if len(u_idx):
            up = t_pts[u_idx]
            uz = up[:, :, 2]
            upix = up[:, :, :2] * (245.0 / uz[:, :, None]) + np.array([W * 0.5, H * 0.5])
            ux0 = np.maximum(0, np.floor(upix[:, :, 0].min(1)).astype(int))
            uy0 = np.maximum(0, np.floor(upix[:, :, 1].min(1)).astype(int))
            ux1 = np.minimum(W, np.ceil(upix[:, :, 0].max(1)).astype(int) + 1)
            uy1 = np.minimum(H, np.ceil(upix[:, :, 1].max(1)).astype(int) + 1)
            e1 = upix[:, 1] - upix[:, 0]
            e2 = upix[:, 2] - upix[:, 0]
            dets = e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0]
            min_det = 0.05 if not focus else 1e-6
            keep = (ux0 < ux1) & (uy0 < uy1) & (np.abs(dets) >= min_det)
            for k_i in np.where(keep)[0]:
                ti = u_idx[k_i]
                x0, y0, x1, y1 = int(ux0[k_i]), int(uy0[k_i]), int(ux1[k_i]), int(uy1[k_i])
                xy = upix[k_i]
                z = uz[k_i]
                ax, ay = float(e1[k_i, 0]), float(e1[k_i, 1])
                cx, cy = float(e2[k_i, 0]), float(e2[k_i, 1])
                det = float(dets[k_i])
                c_use = back_col if ((mark_back and is_back_all[ti]) or (hi_set and ti in hi_set)) else base_col
                paint = np.clip(c_use * shades[ti], 0, 255)
                X = np.arange(x0, x1) + .5 - xy[0, 0]
                Y = np.arange(y0, y1)[:, None] + .5 - xy[0, 1]
                u = (cy * X - cx * Y) / det
                v = (ax * Y - ay * X) / det
                inside_tri = (u >= 0) & (v >= 0) & (u + v <= 1)
                if not inside_tri.any():
                    continue
                dist = 1.0 / np.maximum((1.0 - u - v) / z[0] + u / z[1] + v / z[2], 1e-9)
                part = dst_depth[y0:y1, x0:x1]
                if ref_depth is not None:
                    rpart = ref_depth[y0:y1, x0:x1]
                    close_mask = inside_tri & (np.abs(dist - rpart) <= 0.008) & (dist <= part + 0.008)
                    front_mask = inside_tri & (dist < part) & (~close_mask)
                    if front_mask.any():
                        part[front_mask] = dist[front_mask]
                        dst_im[y0:y1, x0:x1][front_mask] = paint
                    if close_mask.any():
                        yy, xx = np.mgrid[y0:y1, x0:x1]
                        stripe = ((xx + yy) // 4) % 2 == 0
                        part[close_mask] = np.minimum(part[close_mask], dist[close_mask])
                        dst_im[y0:y1, x0:x1][close_mask & stripe] = [255, 65, 165]
                        dst_im[y0:y1, x0:x1][close_mask & (~stripe)] = paint
                else:
                    mask = inside_tri & (dist < part)
                    if mask.any():
                        part[mask] = dist[mask]
                        if alpha < 0.99:
                            dst_im[y0:y1, x0:x1][mask] = (alpha * paint + (1 - alpha) * dst_im[y0:y1, x0:x1][mask]).astype(np.uint8)
                        else:
                            dst_im[y0:y1, x0:x1][mask] = paint

        # Handle near-plane clipped triangles.
        for ti in np.where(in_front & (~unclipped))[0]:
            pts = t_pts[ti]
            clipped = []
            for a_p, b_p in zip(pts, pts[[1, 2, 0]]):
                if a_p[2] >= .03:
                    clipped.append(a_p)
                if (a_p[2] >= .03) != (b_p[2] >= .03):
                    clipped.append(a_p + (b_p - a_p) * ((.03 - a_p[2]) / (b_p[2] - a_p[2])))
            if len(clipped) < 3:
                continue
            pts = np.array(clipped)
            pix = pts[:, :2] * (245.0 / pts[:, 2:3]) + [W / 2, H / 2]
            c_use = back_col if ((mark_back and is_back_all[ti]) or (hi_set and ti in hi_set)) else base_col
            paint = np.clip(c_use * shades[ti], 0, 255)
            for k in range(1, len(pts) - 1):
                idx = [0, k, k + 1]
                xy = pix[idx]
                z = pts[idx, 2]
                x0, y0 = np.maximum(0, np.floor(xy.min(0))).astype(int)
                x1, y1 = np.minimum([W, H], np.ceil(xy.max(0)) + 1).astype(int)
                if x0 >= x1 or y0 >= y1:
                    continue
                ax, ay = xy[1] - xy[0]
                cx, cy = xy[2] - xy[0]
                det = ax * cy - ay * cx
                if abs(det) < 1e-7:
                    continue
                X = np.arange(x0, x1) + .5 - xy[0, 0]
                Y = np.arange(y0, y1)[:, None] + .5 - xy[0, 1]
                u = (cy * X - cx * Y) / det
                v = (ax * Y - ay * X) / det
                inside_tri = (u >= 0) & (v >= 0) & (u + v <= 1)
                if not inside_tri.any():
                    continue
                dist = 1.0 / np.maximum((1.0 - u - v) / z[0] + u / z[1] + v / z[2], 1e-9)
                part = dst_depth[y0:y1, x0:x1]
                mask = inside_tri & (dist < part)
                if mask.any():
                    part[mask] = dist[mask]
                    if alpha < 0.99:
                        dst_im[y0:y1, x0:x1][mask] = (alpha * paint + (1 - alpha) * dst_im[y0:y1, x0:x1][mask]).astype(np.uint8)
                    else:
                        dst_im[y0:y1, x0:x1][mask] = paint

    if not focus:
        for name in meshes:
            draw_mesh(name, meshes[name].color, im, depth)
        write_png(filename, im)
        return

    # Optional dimmed context meshes behind focus subjects.
    for name in context:
        if name not in focus and name in meshes:
            draw_mesh(name, [95, 108, 128], im, depth)

    inset = None
    if len(focus) > 1:
        b_im = np.full((H, W, 3), [25, 33, 48], np.uint8)
        b_depth = np.full((H, W), np.inf)
        draw_mesh(focus[1], [42, 196, 237], b_im, b_depth)
        if mode == 'blocked':
            # Inset shows orange target x-rayed through blue blocker from the same eye.
            x_depth = np.full((H, W), np.inf)
            draw_mesh(focus[0], [255, 137, 45], b_im, x_depth)
        inset = b_im

    if mode == 'xray' and len(focus) > 1:
        draw_mesh(focus[1], [42, 196, 237], im, depth, alpha=0.45)
        depth.fill(np.inf)
        draw_mesh(focus[0], [255, 137, 45], im, depth)
    elif mode == 'zfight' and len(focus) > 1:
        draw_mesh(focus[1], [42, 196, 237], im, depth)
        ref_d = depth.copy()
        draw_mesh(focus[0], [255, 137, 45], im, depth, ref_depth=ref_d)
    elif mode == 'backface':
        if len(focus) > 1:
            draw_mesh(focus[1], [42, 196, 237], im, depth)
        draw_mesh(focus[0], [255, 155, 55], im, depth, mark_back=True)
    else:
        if len(focus) > 1:
            draw_mesh(focus[1], [42, 196, 237], im, depth)
        draw_mesh(focus[0], [255, 137, 45], im, depth, hi_tris=mark_tris)

    if inset is not None:
        im[:100, -160:] = inset[::3, ::3]
        im[99:101, -160:] = [42, 196, 237]
        im[:100, -161:-159] = [42, 196, 237]
        im[-8:, :W // 2] = [255, 137, 45]
        im[-8:, W // 2:] = [42, 196, 237]
    elif mode == 'backface' or mark_tris:
        im[-8:, :W // 2] = [255, 155, 55]
        im[-8:, W // 2:] = [240, 48, 150]
    write_png(filename, im)

def picture_walk_map(filename):
    """Top-down walkability map: green=reachable, red=unreachable, blue=obstacles, yellow=start."""
    W, H = 480, 300
    im = np.full((H, W, 3), [25, 33, 48], np.uint8)
    if not walk_data:
        write_png(filename, im)
        return
    xmin, ymin, xmax, ymax = walk_data['bounds']
    pad = 0.08 * max(xmax - xmin, ymax - ymin, 0.5)
    x0, x1 = xmin - pad, xmax + pad
    y0, y1 = ymin - pad, ymax + pad
    scale = min((W - 24) / max(x1 - x0, 1e-4), (H - 24) / max(y1 - y0, 1e-4))
    ox = (W - (x1 - x0) * scale) * 0.5
    oy = (H - (y1 - y0) * scale) * 0.5
    def to_px(x, y):
        return int(round(ox + (x - x0) * scale)), int(round(H - 1 - (oy + (y - y0) * scale)))
    def fill_box(b_lo, b_hi, col):
        px0, py1 = to_px(b_lo[0], b_lo[1])
        px1, py0 = to_px(b_hi[0], b_hi[1])
        xa, xb = max(0, min(px0, px1)), min(W, max(px0, px1) + 1)
        ya, yb = max(0, min(py0, py1)), min(H, max(py0, py1) + 1)
        if xa < xb and ya < yb:
            im[ya:yb, xa:xb] = col
    for fn in walk_data['floors']:
        fill_box(meshes[fn].lo, meshes[fn].hi, [48, 60, 78])
    r_px = max(2, int(round(args.cell * scale * 0.45)))
    reach = walk_data['reachable']
    for k, pos in walk_data['cells'].items():
        px, py = to_px(pos[0], pos[1])
        col = [65, 205, 118] if k in reach else [238, 66, 66]
        im[max(0, py - r_px):min(H, py + r_px + 1), max(0, px - r_px):min(W, px + r_px + 1)] = col
    for wn in walk_data['walls']:
        fill_box(meshes[wn].lo, meshes[wn].hi, [55, 145, 200])
    if walk_data['start'] is not None:
        sx, sy = to_px(walk_data['start'][0], walk_data['start'][1])
        im[max(0, sy - 5):min(H, sy + 6), max(0, sx - 5):min(W, sx + 6)] = [255, 230, 60]
    # Legend bar: green=reachable, red=unreachable, blue=wall
    im[-8:, :W // 3] = [65, 205, 118]
    im[-8:, W // 3:2 * W // 3] = [238, 66, 66]
    im[-8:, 2 * W // 3:] = [55, 145, 200]
    write_png(filename, im)

def picture_side_by_side(filename, name_a, name_b):
    """Render two peers side-by-side at identical 1:1 camera scale so size differences jump out."""
    W, H = 480, 300
    im = np.full((H, W, 3), [25, 33, 48], np.uint8)
    a, b = meshes[name_a], meshes[name_b]
    radius = max(.10, a.diag, b.diag)
    offset = np.array([.65, -1.18, .28]) * (1.25 * radius)
    light_dir = np.array([-.36, -.48, .8])
    for side, (w, col) in enumerate(((a, [255, 137, 45]), (b, [42, 196, 237]))):
        hw = W // 2
        sub = np.full((H, hw, 3), [25, 33, 48], np.uint8)
        depth = np.full((H, hw), np.inf)
        eye = w.c + offset
        f = (w.c - eye) / max(1e-12, float(np.linalg.norm(w.c - eye)))
        r = np.cross(f, [0, 0, 1])
        r /= max(1e-12, float(np.linalg.norm(r)))
        up = np.cross(r, f)
        basis = np.array([r, -up, f]).T
        coords = (w.p - eye) @ basis
        shades = .52 + .47 * np.abs(w.norm @ light_dir)
        base_col = np.array(col, float)
        for ti, tri in enumerate(w.tri):
            pts = coords[tri]
            if pts[:, 2].min() < .03:
                continue
            xy = pts[:, :2] * (200.0 / pts[:, 2:3]) + [hw * 0.5, H * 0.5]
            z = pts[:, 2]
            x0, y0 = np.maximum(0, np.floor(xy.min(0))).astype(int)
            x1, y1 = np.minimum([hw, H], np.ceil(xy.max(0)) + 1).astype(int)
            if x0 >= x1 or y0 >= y1:
                continue
            ax, ay = xy[1] - xy[0]
            cx, cy = xy[2] - xy[0]
            det = ax * cy - ay * cx
            if abs(det) < 1e-6:
                continue
            X = np.arange(x0, x1) + .5 - xy[0, 0]
            Y = np.arange(y0, y1)[:, None] + .5 - xy[0, 1]
            u = (cy * X - cx * Y) / det
            v = (ax * Y - ay * X) / det
            inside_tri = (u >= 0) & (v >= 0) & (u + v <= 1)
            if not inside_tri.any():
                continue
            dist = 1.0 / np.maximum((1.0 - u - v) / z[0] + u / z[1] + v / z[2], 1e-9)
            part = depth[y0:y1, x0:x1]
            mask = inside_tri & (dist < part)
            if mask.any():
                part[mask] = dist[mask]
                sub[y0:y1, x0:x1][mask] = np.clip(base_col * shades[ti], 0, 255)
        im[:, side * hw:(side + 1) * hw] = sub
    im[:, W // 2 - 1:W // 2 + 1] = [80, 95, 118]
    im[-8:, :W // 2] = [255, 137, 45]
    im[-8:, W // 2:] = [42, 196, 237]
    write_png(filename, im)

def render_finding_picture(g, filename):
    kind = g['kind']
    ns = g['objects']
    meta = g['_worst_meta']
    if kind in ('unreachable', 'no walk cells', 'blocked start'):
        picture_walk_map(filename)
        return
    a = meshes[ns[0]]
    b = meshes[ns[1]] if len(ns) > 1 else None

    if kind == 'sight blocked' and b is not None and meta.get('eye'):
        eye = np.array(meta['eye'], float)
        picture(filename, eye, a.c, ns, mode='blocked')
        return

    if kind in ('visible back face', 'inside out'):
        radius = max(.12, a.diag)
        if meta.get('eye'):
            v_eye = np.array(meta['eye'], float)
            d = v_eye - a.c
            dist = float(np.linalg.norm(d))
            eye = a.c + (d / max(dist, 1e-4)) * min(dist, max(1.4 * radius, 0.35))
        else:
            eye = a.c + np.array([.65, -1.18, .45]) * radius
        picture(filename, eye, a.c, ns, mode='backface')
        return

    if kind == 'mirrored text':
        radius = max(.15, a.diag)
        if eyes:
            d = np.array(eyes[0], float) - a.c
            d[2] *= 0.2
            dn = d / max(float(np.linalg.norm(d)), 1e-4)
            eye = a.c + dn * (1.25 * radius)
        else:
            eye = a.c + np.array([0, -1.25, .15]) * radius
        picture(filename, eye, a.c, ns, mode='shared')
        return

    if kind == 'enclosed' and b is not None:
        radius = max(.22, 1.5 * a.diag, 0.72 * b.diag)
        eye = a.c + np.array([.65, -1.18, .55]) * radius
        # Keep camera outside the enclosing solid when possible.
        if np.all(eye >= b.lo - 0.1) and np.all(eye <= b.hi + 0.1):
            eye = b.c + np.array([.65, -1.18, .55]) * max(b.diag * 1.15, radius)
        picture(filename, eye, a.c, ns, mode='xray')
        return

    if kind in ('duplicate', 'near duplicate') and b is not None:
        radius = max(.12, 1.25 * a.diag)
        eye = a.c + np.array([.65, -1.18, .65]) * radius
        picture(filename, eye, a.c, ns, mode='zfight')
        return

    if kind == 'coplanar' and b is not None:
        # Put the smaller mesh first in orange and frame tightly on the coplanar face.
        small, big = (a, b) if a.diag <= b.diag else (b, a)
        focus = [small.name, big.name]
        pt = np.array(meta['pt'], float) if meta.get('pt') else small.c.copy()
        radius = max(.12, 1.15 * small.diag)
        if meta.get('normal'):
            n = np.array(meta['normal'], float)
            side = np.cross(n, [0, 0, 1]) if abs(n[2]) < .9 else np.array([.5, -.8, 0])
            sn = side / max(float(np.linalg.norm(side)), 1e-4)
            eye = pt + (n * 0.85 + sn * 0.55) * (1.25 * radius)
        else:
            eye = pt + np.array([.65, -1.18, .74]) * radius
        picture(filename, eye, pt, focus, mode='zfight')
        return

    if kind == 'penetration' and b is not None:
        pt = np.array(meta['pt'], float) if meta.get('pt') else (a.c + b.c) * 0.5
        small, big = (a, b) if a.diag <= b.diag else (b, a)
        radius = max(.12, 1.35 * small.diag)
        sep = small.c - big.c
        sep_xy = np.array([sep[0], sep[1], 0.0])
        if np.linalg.norm(sep_xy) > 1e-3:
            side = np.cross(sep_xy, [0, 0, 1])
            side /= float(np.linalg.norm(side))
            f_dir = sep_xy / float(np.linalg.norm(sep_xy))
            cands = [
                side * 0.9 + f_dir * 0.45 + np.array([0, 0, 0.42]),
                -side * 0.9 + f_dir * 0.45 + np.array([0, 0, 0.42]),
                f_dir * 1.1 + np.array([0, 0, 0.55]),
            ]
        else:
            cands = [np.array([.65, -1.18, .55]), np.array([-.65, -1.18, .55]), np.array([.8, .8, .55])]
        best_eye = pt + cands[0] * radius
        best_score = -1e9
        any_clear = False
        for cd in cands:
            ce = pt + (cd / float(np.linalg.norm(cd))) * (1.35 * radius)
            r_s = small.tree.ray_cast(vec(ce), (vec(small.c) - vec(ce)).normalized())
            r_b = big.tree.ray_cast(vec(ce), (vec(small.c) - vec(ce)).normalized())
            s_ok = 1.0 if (r_s[0] is not None and (r_b[0] is None or r_s[3] <= r_b[3] + 0.02)) else 0.0
            if s_ok > 0:
                any_clear = True
            sc = s_ok * 10.0 - 0.1 * ce[1]
            if sc > best_score:
                best_score = sc
                best_eye = ce
        if not any_clear:
            # Smaller object is mostly swallowed inside bigger object: use translucent xray view.
            picture(filename, best_eye, pt, [small.name, big.name], mode='xray')
        else:
            picture(filename, best_eye, pt, ns, mode='shared')
        return

    if kind in ('detached', 'detached part') and b is not None:
        qb = np.array(b.tree.find_nearest(vec(a.c))[0], float)
        qa = np.array(a.tree.find_nearest(vec(qb))[0], float)
        sep = qa - qb
        dist = float(np.linalg.norm(sep))
        target = (qa + qb) * 0.5
        if kind == 'detached part' and ns[0] in mesh_asm:
            ctx = asm_members[mesh_asm[ns[0]]]
            lo_c = np.min([meshes[n].lo for n in ctx], axis=0)
            hi_c = np.max([meshes[n].hi for n in ctx], axis=0)
            target = (lo_c + hi_c) * 0.5
            radius = max(.25, 0.85 * float(np.linalg.norm(hi_c - lo_c)))
            eye = target + np.array([.55, -1.15, .45]) * radius
            picture(filename, eye, target, ns, mode='shared', context=ctx)
            return
        side = np.cross(sep, [0, 0, 1])
        if np.linalg.norm(side) < 1e-3:
            side = np.array([.65, -1.0, 0.0])
        side = side / float(np.linalg.norm(side))
        elev = 0.06 if abs(sep[2]) > 0.7 * max(dist, 1e-4) else 0.30
        radius = max(.18, 1.45 * dist, 1.1 * a.diag)
        eye = target + (side * 1.15 + np.array([0, 0, elev])) * radius
        picture(filename, eye, target, ns, mode='shared')
        return

    if kind == 'uv patches':
        bad_tris = meta.get('bad_tris') or []
        radius = max(.12, 1.3 * a.diag)
        if bad_tris:
            n_avg = a.norm[bad_tris].mean(0)
            nn = float(np.linalg.norm(n_avg))
            if nn > 1e-3:
                n_avg /= nn
                side = np.cross(n_avg, [0, 0, 1]) if abs(n_avg[2]) < .9 else np.array([.5, -.8, 0])
                side /= max(float(np.linalg.norm(side)), 1e-4)
                eye = a.c + (n_avg * 0.9 + side * 0.5 + np.array([0, 0, 0.3])) * radius
            else:
                eye = a.c + np.array([.65, -1.18, .55]) * radius
        else:
            eye = a.c + np.array([.65, -1.18, .55]) * radius
        picture(filename, eye, a.c, ns, mode='shared', mark_tris=bad_tris)
        return

    if kind == 'peer size' and b is not None:
        picture_side_by_side(filename, ns[0], ns[1])
        return

    if kind == 'narrow door' and b is not None:
        axis = meta.get('axis', 0)
        x, y = sorted((a, b), key=lambda w: w.c[axis])
        gap_c = (x.hi[axis] + y.lo[axis]) * 0.5
        target = (x.c + y.c) * 0.5
        target[axis] = gap_c
        target[2] = min(x.hi[2], y.hi[2]) * 0.55
        view_dir = np.array([0.0, -1.0, 0.25]) if axis == 0 else np.array([-1.0, 0.0, 0.25])
        radius = max(.65, 1.0 * min(x.diag, y.diag), 2.5 * max(0.2, y.lo[axis] - x.hi[axis]))
        eye = target + view_dir * radius
        picture(filename, eye, target, ns, mode='shared')
        return

    if kind == 'repeated group' and meta.get('context'):
        ctx = meta['context']
        lo_c = np.min([meshes[n].lo for n in ctx], axis=0)
        hi_c = np.max([meshes[n].hi for n in ctx], axis=0)
        target = (lo_c + hi_c) * 0.5
        radius = max(.3, 0.85 * float(np.linalg.norm(hi_c - lo_c)))
        eye = target + np.array([.45, -1.1, .65]) * radius
        picture(filename, eye, target, ns, mode='shared', context=ctx)
        return

    # Default framing for floating, sunk, support unknown, size range, texel density, etc.
    target = a.c.copy()
    radius = max(.10, a.diag)
    elevation = .70
    ctx = ()
    if b is not None:
        q = np.array(b.tree.find_nearest(vec(target))[0], float)
        radius = max(radius, 1.3 * float(np.linalg.norm(q - target)))
        target = (target + q) * 0.5
        if kind in ('floating', 'sunk', 'support unknown'):
            target = a.c.copy()
            target[2] = (a.lo[2] + q[2]) * 0.5 if kind == 'support unknown' else a.lo[2]
            elevation = .04 if kind == 'floating' else .12
            if ns[0] in mesh_asm and asm_source[mesh_asm[ns[0]]] != 'unnamed':
                ctx = asm_members[mesh_asm[ns[0]]]
                radius = max(radius, 0.75 * float(np.linalg.norm(
                    np.max([meshes[n].hi for n in ctx], axis=0) - np.min([meshes[n].lo for n in ctx], axis=0))))
        elif kind == 'texel density':
            target = (a.c + b.c) * 0.5
            radius = max(radius, 0.9 * b.diag, 0.85 * float(np.linalg.norm(a.c - b.c)))
            elevation = .24
    picture(filename, target + np.array([.65, -1.18, elevation]) * radius, target, ns, mode='shared', context=ctx)

# Render tour shots.
tour = []
centre = (lo + hi) * 0.5
ground_candidates = sorted(floor_names) if floor_names else names(['Floor*', 'Ground*', 'Terrain*', 'Hill*'])

def ground_z(x, y):
    hits = [h for n in ground_candidates if (h := meshes[n].hit(x, y)) is not None]
    return max(hits) if hits else None

def camera_above_ground(ex, ey, z_init):
    gz = ground_z(ex, ey)
    if gz is not None:
        z = max(z_init, gz + args.height * .9)
    else:
        fb = [z_init] + [float(e[2]) for e in eyes]
        if ground_candidates:
            fb.append(max(float(meshes[n].hi[2]) for n in ground_candidates) + args.height * .9)
        z = max(fb)
    # Lift out from under any upward-facing terrain/hill surface (leaves downward-facing indoor ceilings alone).
    for _ in range(8):
        r = tree.ray_cast(Vector((ex, ey, z)), Vector((0.0, 0.0, 1.0)))
        if r[0] is not None and r[1].z > 0.2:
            z = float(r[0].z) + args.height * .9
        else:
            break
    return np.array([ex, ey, z], float)

def shot(name, eye, aim):
    if np.linalg.norm(np.array(eye) - aim) < .01:
        return
    picture(name + '.png', eye, aim)
    tour.append(dict(image=name + '.png', eye=np.array(eye).tolist(), aim=np.array(aim).tolist()))

if walk_spec.get('bounds'):
    tx0, ty0, tx1, ty1 = [float(v) for v in walk_spec['bounds']]
    cx, cy = (tx0 + tx1) * 0.5, (ty0 + ty1) * 0.5
    cgz = ground_z(cx, cy)
    tour_centre = np.array([cx, cy, (cgz + args.height * .8) if cgz is not None else centre[2]], float)
else:
    tx0, ty0, tx1, ty1 = float(lo[0]), float(lo[1]), float(hi[0]), float(hi[1])
    tour_centre = centre

if walk_spec.get('bounds') and (hi[0] - lo[0] > 2.5 * (tx1 - tx0) or hi[1] - lo[1] > 2.5 * (ty1 - ty0)):
    top_z = max(float(hi[2]) + 1.0, float(tour_centre[2]) + max((tx1 - tx0) * .65, (ty1 - ty0) * 1.0))
    shot('top', np.array([tour_centre[0], tour_centre[1], top_z]), tour_centre)
else:
    shot('top', centre + [0, 0, max((hi[0] - lo[0]) * .59, (hi[1] - lo[1]) * .93) + (hi[2] - lo[2]) * .5], centre)
for i, eye in enumerate(eyes):
    shot('eye' + str(i), eye, tour_centre)
for i, p in enumerate(points):
    k = min(i * max(1, len(path) // 4) + 3, len(path) - 1)
    d = path[k] - p if k < len(path) and np.linalg.norm(path[k] - p) > .01 else np.array([0, 1, 0])
    shot('walk' + str(i), p, p + d)
    shot('reverse' + str(i), p, p - d)
for i, (x, y) in enumerate([(0, 0), (0, 1), (1, 0), (1, 1)]):
    ex = tx0 + (.1 + .8 * x) * (tx1 - tx0)
    ey = ty0 + (.1 + .8 * y) * (ty1 - ty0)
    eye = camera_above_ground(ex, ey, float(lo[2]) + args.height * .9)
    shot('corner' + str(i), eye, tour_centre)

# Render ONE picture per grouped pattern row ONLY for the first two sections.
pic_count = 0
for g in groups:
    if g['section'] in ('Look first', 'Probably intended, confirm'):
        fname = f'item{pic_count:04d}.png'
        render_finding_picture(g, fname)
        g['image'] = fname
        for idx in g['_idxs']:
            findings[idx]['image'] = fname
        pic_count += 1

# Finalize skips / notes.
if not cfg.get('text'):
    skips.append('Text inferred only from names containing Text or Sign')
if not relations:
    skips.append('No declared receivers, contacts need review')
if not cfg.get('ranges'):
    skips.append('No absolute size ranges')
if not walk_spec.get('doors'):
    skips.append('No door pairs')
uv = {n: w.density for n, w in meshes.items() if w.density is not None}
skips.append(f'No texture dimensions or UVs on {len(meshes) - len(uv)} included meshes')
if ignored:
    skips.append(f'{len(ignored)} ignored or render-hidden objects. See JSON.')

# Clean internal keys before writing JSON.
clean_findings = [{k: v for k, v in f.items() if not k.startswith('_')} for f in findings]
clean_groups = [{k: v for k, v in g.items() if not k.startswith('_')} for g in groups]
asm_report = [
    dict(name=aid, source=asm_source[aid], count=len(mems), internalJoints=asm_internal_joints[aid], members=sorted(mems))
    for aid, mems in sorted(asm_members.items(), key=lambda kv: (asm_source[kv[0]] == 'unnamed', -len(kv[1]), kv[0]))
]
sec_counts = {s: sum(1 for g in clean_groups if g['section'] == s) for s in SECTION_ORDER}
checks = dict(
    meshes=len(meshes), candidatePairs=candidates, relations=len(relations),
    assemblies=len(asm_report), unnamedMeshes=len(unnamed_set), unnamedClusters=len(u_clusters),
    patternRows=len(clean_groups), sections=sec_counts,
    walk=grid, texelsPerMetre=uv, visibility=sights,
)
report = dict(
    file=src.name, blender=bpy.app.version_string, checked=checks,
    assemblies=asm_report, unnamedAdvice=unnamed_advice,
    groups=clean_groups, findings=clean_findings,
    unchecked=skips, ignored=ignored, tour=tour,
)
(out / 'report.json').write_text(json.dumps(report, indent=2), 'utf8')

# Write plain-English Markdown report with three ranked sections.
def ev_line(g):
    ev = g['evidence']
    bits = [f"priority {g['priority']}"]
    if ev['visible'] is True:
        bits.append(f"visible (screen ~{ev['screen']:.0%})")
    elif ev['visible'] is False:
        bits.append(f"not seen from given views (potential ~{ev['screen']:.0%})")
    if ev['depth_m'] > 0:
        bits.append(f"depth {ev['depth_m']:.3f} m ({ev['rel_depth']:.0%} of smaller)")
    if ev['float_gap'] > gap:
        bits.append(f"gap {ev['float_gap']:.3f} m")
    if ev['declared_broken']:
        bits.append('declared relation broken')
    if ev['moving']:
        bits.append('moving part')
    return ', '.join(bits)

summary = (
    f'{len(meshes)} meshes, {len(asm_report)} assemblies, {candidates} candidate pairs, '
    f'{len(relations)} declared relations, {len(clean_findings)} findings in {len(clean_groups)} pattern rows '
    f'({sec_counts["Look first"]} Look first, {sec_counts["Probably intended, confirm"]} Confirm, {sec_counts["Counts only"]} Counts only)'
)
lines = [
    '# Static inspection of ' + src.name,
    summary,
    'Orange marks the first object, blue marks the second, magenta highlights back faces or z-fighting. '
    'Walk maps show reachable cells in green, blocked cells in red, walls in blue, and start in yellow.',
]
if unnamed_advice:
    lines.extend(['## Unnamed parts', unnamed_advice])

for sec_name in ('Look first', 'Probably intended, confirm'):
    sec_rows = [g for g in clean_groups if g['section'] == sec_name]
    lines.append(f'## {sec_name} ({len(sec_rows)})')
    if not sec_rows:
        lines.append('None.')
    for g in sec_rows:
        cnt = f' (x{g["count"]})' if g['count'] > 1 else ''
        lines.append(f'### {g["pattern"]}{cnt} — worst: {" + ".join(g["objects"])}')
        lines.append(f'{g["detail"]} | {ev_line(g)}')
        if g['image']:
            lines.append(f'![]({g["image"]})')

cnt_rows = [g for g in clean_groups if g['section'] == 'Counts only']
lines.append(f'## Counts only ({len(cnt_rows)})')
if not cnt_rows:
    lines.append('None.')
else:
    table = ['| Pattern | Count | Worst case | Detail |', '|---|---:|---|---|']
    for g in cnt_rows:
        table.append(f'| {g["pattern"]} | {g["count"]} | {" + ".join(g["objects"])} | {g["detail"]} |')
    lines.append('\n'.join(table))

lines += ['## Checked', json.dumps(checks, indent=2)]
lines += ['## Tour'] + [f'![{p["image"]}]({p["image"]})' for p in tour]
lines += ['## Limits and not checked'] + ['- ' + s for s in skips]
(out / 'report.md').write_text('\n\n'.join(lines), 'utf8')
print('Checked', summary, 'Found', dict(Counter(r['kind'] for r in clean_findings)), 'Pictures', pic_count)
