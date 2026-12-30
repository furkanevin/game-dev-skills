# SPDX-License-Identifier: MIT
"""Review captured light, colour, contrast and motion. All questions require inspection."""
import argparse, json, math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

DEFAULT_REPEAT_TOL = 0.05

def rgb(p):
    return np.asarray(Image.open(p).convert('RGB'))

def linear(a):
    u=a.astype('f')/255
    return np.where(u<=.04045,u/12.92,((u+.055)/1.055)**2.4)

def lum(a):
    return linear(a) @ np.array([.2126,.7152,.0722],'f')

def image(a):
    return Image.fromarray(np.clip(a,0,255).astype('uint8'))

def gray(y):
    return image(255*np.where(y<=.0031308,12.92*y,1.055*np.maximum(y,0)**(1/2.4)-.055))

def sheet(items,path,cols=3):
    if not items:return
    dst=Image.new('RGB',(cols*320,206*math.ceil(len(items)/cols)),'#171921')
    draw=ImageDraw.Draw(dst)
    for i,(name,pic) in enumerate(items):
        im=pic.copy() if isinstance(pic,Image.Image) else Image.open(pic)
        im.thumbnail((316,180))
        x,y=i%cols*320,i//cols*206
        dst.paste(im,(x,y+21))
        draw.text((x+4,y+3),name,fill='white')
    dst.save(path)

def expand(mask,r):
    return np.asarray(image(mask*255).filter(ImageFilter.MaxFilter(2*r+1)))>0

def stats(a,y,m):
    if not m.any():return {'pixels':0}
    v=a[m]
    return dict(pixels=int(m.sum()),medianY=float(np.median(y[m])),
                clipped=float((v.min(1)>=254).mean()),channel=float((v.max(1)>=254).mean()),
                crushed=float((v.max(1)<=2).mean()),
                histogram=np.bincount(np.asarray(gray(y[m][None,:])).ravel(),minlength=256).tolist())

def blob(y,m,exclude=None):
    # Score four-connected extreme components by integrated deviation, ignoring background (e.g. sky).
    valid=~exclude if exclude is not None else np.ones_like(y,bool)
    if not valid.any():return {}
    base=float(np.median(y[valid]))
    h,w=y.shape
    extreme=np.abs(y-base)
    thresh=max(.01,float(np.quantile(extreme[valid],.7)))
    scores=[]
    for sign in [1,-1]:
        mask=valid&((y-base)*sign>thresh)
        for i,j in zip(*mask.nonzero()):
            if not mask[i,j]:continue
            pending=[(i,j)];mask[i,j]=False
            score=0;hits=0;points=[]
            while pending:
                x,z=pending.pop();points.append((x,z))
                score+=extreme[x,z];hits+=int(m[x,z])
                for a,b in ((x+1,z),(x-1,z),(x,z+1),(x,z-1)):
                    if 0<=a<h and 0<=b<w and mask[a,b]:
                        mask[a,b]=False;pending.append((a,b))
            scores.append((float(score),hits,sign,points))
    if not scores:return {}
    score,hits,sign,points=max(scores,key=lambda v:v[0])
    rows,cols=zip(*points)
    return dict(kind='bright' if sign==1 else 'dark',score=score,subjectOverlap=hits,
                box=[int(min(cols)),int(min(rows)),int(max(cols)),int(max(rows))])

def bands(a):
    # Consecutive narrow code steps separated by flat runs.
    count=0
    for row in a[::3]:
        boundaries=np.r_[0,np.where(np.diff(row)!=0)[0]+1,len(row)]
        values=row[boundaries[:-1]].astype(int)
        widths=np.diff(boundaries)
        ok=(widths[:-1]>=8)&(widths[1:]>=8)&(abs(np.diff(values))<=4)
        if len(ok)>=3:count+=int((ok[2:]&ok[1:-1]&ok[:-2]).any())
    return count

def review(p,baseline,reference,repeat_tol=DEFAULT_REPEAT_TOL):
    meta=json.loads((p/'meta.json').read_text())
    a=rgb(p/'final.png');y=lum(a);h,w=y.shape
    flags=list(dict.fromkeys(meta['issues']))
    rep=float(meta.get('repeatDelta',0.0))
    restored=bool(meta.get('referencesRestored',True))
    results={'questions':flags,'regions':{},'repeat':rep,'repeatTolerance':repeat_tol,'referencesRestored':restored}
    if rep>repeat_tol or not restored:
        note=f'mean RGB diff {rep:.4f}/255, tolerance {repeat_tol:.2f}/255'
        if not restored:note+='; scene references not restored'
        flags.append(f'Did state or history change during capture? ({note})')
    sky_file=p/'sky.png'
    sky=(rgb(sky_file)[:,:,0]>127) if sky_file.exists() else np.zeros_like(y,bool)
    results['sky']=dict(pixels=int(sky.sum()),fraction=float(sky.mean()),
                        medianY=float(np.median(y[sky])) if sky.any() else None)
    cam_subs=meta.get('cameraSubjects')
    sub_meta=meta.get('subjects') or {}
    masks={'frame':np.ones_like(y,bool)}
    if cam_subs is not None:
        for name in cam_subs:
            f=p/f'id-{name}.png'
            masks[name]=(rgb(f)[:,:,0]>127) if f.exists() else np.zeros_like(y,bool)
    else:
        for f in sorted(p.glob('id-*.png')):masks[f.stem[3:]]=rgb(f)[:,:,0]>127
    comparisons={}
    for label,src in [('before',baseline),('reference',reference)]:
        if not src:continue
        file=src if src.is_file() else src/p.name/'final.png'
        if not file.exists():raise FileNotFoundError(file)
        b=rgb(file)
        if b.shape!=a.shape:raise ValueError('Register and match image sizes first')
        comparisons[label]=lum(b)
        diff=y-lum(b)
        signed=np.stack([np.maximum(diff,0),np.zeros_like(y),np.maximum(-diff,0)],2)
        sheet([(label,file),('current',image(a)),('brighter red / darker blue x4',image(1020*signed))],p/(label+'.png'))
    palette=np.array([[10,8,31],[43,60,123],[104,188,157],[250,200,80],[251,62,80]])
    zone=np.digitize(y,.18*2.**np.array([-5,-2,0,2]))
    results['zones']=np.bincount(zone.ravel(),minlength=5).tolist()
    results['bandRows']=bands(np.asarray(gray(y)))
    results['channelCodes']=len(np.unique(a))
    if (results['bandRows']>h*.12 and results['channelCodes']<80) or results['channelCodes']<32:flags.append('Are steps or a restricted palette causing bands?')
    blur=Image.fromarray(y).resize((160,max(1,round(160*h/w))),Image.Resampling.BILINEAR)
    small=np.asarray(blur)
    blurred=np.asarray(image(small*255).filter(ImageFilter.GaussianBlur(max(1,h*.01*160/w))))/255
    sky_small=(np.asarray(image(sky*255).resize(blur.size,Image.Resampling.BOX))>127) if sky.any() else None
    thumb=gray(blurred).convert('RGB')
    edges=a.copy()
    for name,m in masks.items():
        data=results['regions'][name]=stats(a,y,m)
        if not m.any():
            info=sub_meta.get(name)
            if cam_subs is None and info is not None and not info.get('inFrame',True):
                data['outOfFrame']=True
                continue
            flags.append(f'Is {name} hidden?');continue
        for label,b in comparisons.items():
            data[label]=dict(medianY=float(np.median(b[m])),mae=float(abs(y[m]-b[m]).mean()),
                             delta=float((y[m]-b[m]).mean()))
        if data['clipped']>.01:flags.append(f'Is {name} losing highlight detail?')
        else:
            ch_mask=m&~sky if (name=='frame' and sky.any()) else m
            if ch_mask.any() and float((a[ch_mask].max(1)>=254).mean())>.05:
                flags.append(f'Is {name} losing highlight detail?')
        if data['crushed']>.05:flags.append(f'Is {name} crushed?')
        if name=='frame':continue
        r=max(1,round(h/240))
        ring=expand(m,4*r)&~expand(m,r)
        if ring.any():data['ringY']=float(np.median(y[ring]))
        # Nearest outward axis at each boundary, clamp image edges.
        contour=m&expand(~m,1)
        weak=np.zeros_like(m);tested=np.zeros_like(m)
        sky_weak=np.zeros_like(m);sky_tested=np.zeros_like(m)
        for dy,dx in [(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)]:
            i,j=np.where(contour&~tested)
            def offset(k):
                return (i+k*dy).clip(0,h-1),(j+k*dx).clip(0,w-1)
            valid=~m[offset(1)]&~m[offset(2*r)]
            inside=np.where(m[offset(-r)],y[offset(-r)],y[i,j])
            outside=y[offset(2*r)]
            ratios=(np.maximum(inside,outside)+.05)/(np.minimum(inside,outside)+.05)
            weak[i,j]=valid&(ratios<1.5)
            tested[i,j]=valid
            if sky.any():
                out_sky=sky[offset(1)]|sky[offset(2*r)]
                sky_tested[i,j]=valid&out_sky
                sky_weak[i,j]=valid&out_sky&(ratios<1.5)
        data['weak']=float(weak.sum()/max(1,tested.sum()))
        edges[tested]=[0,220,140];edges[weak]=[255,0,80]
        if data['weak']>1/3:flags.append(f'Does {name} disappear along its contour?')
        if sky.any():
            sb=int(sky_tested.sum())
            data['skyBorder']=sb
            data['skyWeak']=float(sky_weak.sum()/max(1,sb))
            if sb>=max(8,0.10*tested.sum()) and data['skyWeak']>1/3:
                flags.append(f'Can {name} be told apart from the sky? ({data["skyWeak"]:.0%} of sky border below 1.5 contrast)')
        reduced=np.asarray(image(m*255).resize(blur.size,Image.Resampling.BOX))>30
        win=data['winner']=blob(blurred,reduced,exclude=sky_small)
        if win and not win['subjectOverlap']:
            ImageDraw.Draw(thumb).rectangle(win['box'],outline='red')
            flags.append(f"Does a {win['kind']} mass outrank {name}?")
    # Shaded half check by day: use clay.png (uniform 18% grey) on non-sky surfaces so dark paint is not confused with missing fill.
    surf=~sky
    clay_file=p/'clay.png'
    if surf.mean()>=0.15 and clay_file.exists():
        cy=lum(rgb(clay_file))
        c_med=float(np.median(cy[surf]))
        shaded=surf&(cy<=c_med)
        lit=surf&(cy>c_med)
        if shaded.any() and lit.any():
            s_clay=float(np.median(cy[shaded]));l_clay=float(np.median(cy[lit]))
            s_fin=float(np.median(y[shaded]));l_fin=float(np.median(y[lit]))
            s_dark=float((a[shaded].max(1)<=12).mean())
            sky_frac=results['sky']['fraction']
            sky_y=results['sky']['medianY']
            is_day=(not meta.get('closed',False)) and (
                (sky_frac>=0.01 and sky_y is not None and sky_y>=0.12) or
                (sky_frac<0.01 and l_clay>=0.08 and l_fin>=0.12)
            )
            results['shade']=dict(isDay=bool(is_day),shadedFinalY=round(s_fin,5),litFinalY=round(l_fin,5),
                                  shadedClayY=round(s_clay,5),litClayY=round(l_clay,5),shadedNearBlack=round(s_dark,4))
            if is_day and l_clay>=0.03 and ((s_clay<0.012 and s_fin<0.008) or s_dark>0.30):
                flags.append(f'Is the shaded half of the picture nearly black by day? (shaded median Y={s_fin:.4f}, clay shaded Y={s_clay:.4f} vs lit {l_clay:.4f}, {s_dark:.0%} near-black)')
    g=meta['groups']
    if g.get('fill',0)>8*max(g.get('key',1),.1):flags.append('Is fill flattening the key?')
    if meta['closed'] and np.median(y)>.25 and g.get('key',0)>10:flags.append('Is glow washing across the whole interior?')
    if 'before' in comparisons:
        shift=float((y-comparisons['before']).mean())
        if shift>.16:flags.append('Is a broad veil or excess glow washing out the image?')
        old=comparisons['before']
        dark=(old>.003)&(old<.08)
        if dark.sum()>y.size*.05 and np.median(y[dark]-old[dark])>.035 and np.median(y[dark])<.18:
            flags.append('Were dark tones lifted by a second display transform?')
        if abs(shift)>.03:flags.append('Did exposure or the output transform change?')
    sunlight=image(255*(.04+.7*linear(a))**(1/2.2))
    crush=image(np.where(a<12,0,a))
    sheet([('final',image(a)),('display zones',image(palette[zone])),('weak edges red',image(edges)),
           ('blur and competing mass',thumb),('sun stress',sunlight),('black floor',crush),
           ('clay',p/'clay.png'),('half',p/'half.png'),('double',p/'double.png')],p/'review.png')
    sheet([(f.stem,f) for pattern in ['final.png','only-*.png','minus-*.png','no-environment.png'] for f in sorted(p.glob(pattern))],p/'groups.png')
    return results

def sequence(folder,fps,out):
    files=sorted(folder.glob('*.png'))
    if len(files)<2 or fps<=0:raise ValueError('Supply two or more ordered PNGs and positive fps')
    log=[];queue=[];peak=0;prev=None
    for i,file in enumerate(files):
        a=rgb(file);y=lum(a);v=linear(a)
        red=v[:,:,0]>=.8*np.maximum(v.sum(2),1e-6)
        if prev is None:
            low=y.copy();high=y.copy()
            direction=np.zeros_like(y);count=np.zeros_like(y)
        else:
            if y.shape!=prev.shape:raise ValueError('Frame size changed')
            low=np.minimum(low,y);high=np.maximum(high,y)
            up=(y-low>=.1)&(low<.8)&(direction<=0)
            down=(high-y>=.1)&(y<.8)&(direction>=0)
            transition=up|down
            direction[up]=1;direction[down]=-1
            low[transition]=y[transition];high[transition]=y[transition]
            count+=transition;queue.append(transition)
            if len(queue)>math.ceil(fps):count-=queue.pop(0)
            peak=max(peak,int(count.max()))
            colour=(red|wasred)&(abs(v-old).max(2)>.03)
            log.append(dict(index=i,area=float(transition.mean()),red=float(colour.mean()),
                            delta=float(abs(y-prev).mean()),risk=float((count>=8).mean())))
        prev=y;wasred=red;old=v
    flags=[]
    if peak>=8:flags.append('Could opposing changes exceed three flashes in one second?')
    if sum(t['red']>0 for t in log)>2:flags.append('Do repeated red changes need specialist review?')
    if sum(t['delta']>.03 for t in log)>=3:flags.append('Is there flicker or large screen motion?')
    plot=Image.new('RGB',(640,180),'#171921')
    draw=ImageDraw.Draw(plot)
    for j,t in enumerate(log):
        x=640*j/len(log)
        draw.line((x,175,x,175-160*t['area']),fill='orange',width=3)
        draw.point((x+3,175-160*t['delta']),fill='white')
    plot.save(out/'timeline.png')
    return {'questions':flags,'fps':fps,'peakTransitions':peak,'frames':log}

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('folder',type=Path,nargs='?',help='Camera folder or parent containing meta.json files')
    cli.add_argument('--before',type=Path,help='Aligned PNG or root containing VIEW/final.png')
    cli.add_argument('--reference',type=Path,help='Same layout as --before. Current masks define regions')
    cli.add_argument('--frames',type=Path,help='Screen lexically sorted PNGs offline instead of camera folders')
    cli.add_argument('--fps',type=float,help='Constant sequence rate, required with --frames')
    cli.add_argument('--repeat-tol',type=float,default=DEFAULT_REPEAT_TOL,help=f'Mean RGB diff (0..255) allowed between initial and restored shots, default {DEFAULT_REPEAT_TOL}')
    args=cli.parse_args()
    root=args.frames or args.folder
    if not root:cli.error('Supply a folder or --frames')
    md=['# Review questions','']
    if args.frames:
        if not args.fps:cli.error('Supply --fps')
        root=root/'screen';root.mkdir(exist_ok=True)
        results=sequence(args.frames,args.fps,root)
        md+=['![Transition area over time](timeline.png)','']+['- '+q for q in results['questions']]
    else:
        results={}
        for meta in sorted(root.rglob('meta.json')):
            p=meta.parent;key=p.relative_to(root).as_posix()
            data=results[key]=review(p,args.before,args.reference,repeat_tol=args.repeat_tol)
            md+=['## '+p.name,'']+['- '+q for q in data['questions']]
            for pic in ['review','groups','before','reference']:
                if (p/(pic+'.png')).exists():md+=['',f'![{pic}]({key}/{pic}.png)','']
        if not results:cli.error('No meta.json files found')
    (root/'report.md').write_text('\n'.join(md),encoding='utf8')
    (root/'report.json').write_text(json.dumps(results,indent=2),encoding='utf8')

if __name__=='__main__':main()
