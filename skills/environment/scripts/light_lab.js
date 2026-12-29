// SPDX-License-Identifier: MIT
export const help='capture({renderer,scene,cameras:{view:camera},subjects:{hero:mesh},groups:{key:[light]},render:camera=>{},closed:false}). Pause animation. Draw synchronously to canvas. Return a filename dictionary.'
const decode=v=>(v/=255)<=.04045?v/12.92:((v+.055)/1.055)**2.4
const encode=v=>255*(v<=.0031308?12.92*v:1.055*v**(1/2.4)-.055)
const entries=Object.entries
const cli=typeof window==='undefined' && typeof process!=='undefined' && process.argv?.includes('--help')
if(cli)console.log(help)
const T=cli?null:await import('three')
export function capture({renderer:r,scene:s,cameras,subjects={},groups={},closed=false,render=c=>r.render(s,c)}){
 const out={}, lights=[],meshes=[],materials=[],textures=[],issues=[]
 const auxiliary=[],savedShadow=r.shadowMap.needsUpdate
 const env=s.environment, bg=s.background, fog=s.fog, override=s.overrideMaterial
 const exposure=r.toneMappingExposure, target=r.getRenderTarget(), auto=r.info.autoReset
 const clear=r.getClearColor(new T.Color()),alpha=r.getClearAlpha()
 const canvas=document.createElement('canvas'), ctx=canvas.getContext('2d',{willReadFrequently:true})
 canvas.width=r.domElement.width;canvas.height=r.domElement.height
 const {width:w,height:h}=canvas
 const temp=[]
 s.traverse(o=>{
  if(o.isSprite||o.isPoints||o.isLine)auxiliary.push([o,o.visible])
  if(o.isLight)lights.push([o,o.visible])
  if(o.isMesh)meshes.push([o,o.material])
 })
 const seen=new Set()
 for(const [,ms] of meshes)for(const m of [].concat(ms)){
  if(seen.has(m))continue
  seen.add(m)
  materials.push({name:m.name,type:m.type,id:m.uuid,roughness:m.roughness,alphaTest:m.alphaTest})
  for(const [slot,t] of entries(m))if(t?.isTexture){
   const color=['map','emissiveMap','sheenColorMap','specularColorMap'].includes(slot)
   const suspect=color?!t.colorSpace&&t.type===T.UnsignedByteType:
    /normal|roughness|metalness|aoMap|alphaMap|bump|displacement/i.test(slot)&&t.colorSpace===T.SRGBColorSpace
   textures.push({material:m.uuid,slot,space:t.colorSpace,channel:t.channel,suspect})
   if(suspect)issues.push('Is the colour space of '+slot+' on '+(m.name||m.type)+' correct?')
  }
 }
 function restore(){
  for(const [o,m] of meshes)o.material=m
  for(const [o,v] of auxiliary)o.visible=v
  r.shadowMap.needsUpdate=savedShadow
  for(const [l,v] of lights)l.visible=v
  Object.assign(s,{environment:env,background:bg,fog,overrideMaterial:override})
  r.toneMappingExposure=exposure;r.setRenderTarget(target);r.setClearColor(clear,alpha)
  r.info.autoReset=auto
 }
 function diagnostic(subject){
  const ids=new Set()
  for(const [o] of auxiliary)o.visible=false
  subject?.traverse(o=>ids.add(o))
  s.overrideMaterial=null
  if(subject){s.background=new T.Color(0);s.fog=null}
  const cache=new Map()
  for(const [o,original] of meshes){
   function replace(m){
    const id=ids.has(o),key=m.uuid+id
    if(cache.has(key))return cache.get(key)
    const d=subject?new T.MeshBasicMaterial({color:id?0xffffff:0,toneMapped:false}):
     new T.MeshStandardMaterial({color:0x767676,roughness:1})
    for(const k of ['side','alphaTest','alphaMap','opacity','displacementMap','displacementScale','displacementBias'])
     if(m[k]!=null&&k in d)d[k]=m[k]
    if(m.alphaTest)d.map=m.map
    // Keep sampled alpha. Replace RGB before lighting, including instance tint.
    const rgb=subject?(id?'1.0':'0.0'):'0.18'
    d.onBeforeCompile=shader=>{
     const tag='#include <alphatest_fragment>'
     shader.fragmentShader=shader.fragmentShader.replace(tag,tag+'\n diffuseColor.rgb=vec3('+rgb+');')
    }
    d.customProgramCacheKey=()=>rgb
    cache.set(key,d);temp.push(d);return d
   }
   o.material=Array.isArray(original)?original.map(replace):replace(original)
  }
 }
 try{
  for(const [view,c] of entries(cameras)){
   const prefix=view+'/'
   function shot(name,raw=false){
    r.info.autoReset=false;r.info.reset()
    if(raw)r.render(s,c);else render(c)
    ctx.clearRect(0,0,w,h);ctx.drawImage(r.domElement,0,0)
    out[prefix+name+'.png']=canvas.toDataURL()
    return ctx.getImageData(0,0,w,h)
   }
   const start=shot('final')
   const info={render:{...r.info.render},memory:{...r.info.memory}}
   const meta={info,lights:[],materials,textures,issues:[...issues],closed,exposure,
    tone:Object.keys(T).find(k=>k.endsWith('ToneMapping')&&T[k]===r.toneMapping),
    space:r.outputColorSpace,shadowType:r.shadowMap.type,groups:{}}
   const grey=ctx.getImageData(0,0,w,h),p=grey.data
   for(let i=0;i<p.length;i+=4)p[i]=p[i+1]=p[i+2]=encode(.2126*decode(p[i])+.7152*decode(p[i+1])+.0722*decode(p[i+2]))
   ctx.putImageData(grey,0,0);out[prefix+'grey.png']=canvas.toDataURL()
   for(const [l,visible] of lights){
    const a=l.shadow,k=a?.camera
    const data={name:l.name,type:l.type,visible,intensity:l.intensity,color:l.color.getHexString(),cast:l.castShadow}
    if(a){
     const distance=l.getWorldPosition(new T.Vector3()).distanceTo(s.getWorldPosition(new T.Vector3()))
     const span=k.isOrthographicCamera?(k.right-k.left)/k.zoom:2*distance*Math.tan(k.fov*Math.PI/360)/k.zoom
     data.shadow={size:a.mapSize.toArray(),bias:a.bias,normal:a.normalBias,radius:a.radius,near:k.near,far:k.far,span,mm:1000*span/a.mapSize.x,distance}
     if(l.castShadow){
      if(a.bias>.0002)meta.issues.push('Could positive bias create acne?')
      if(a.bias<-.002||a.normalBias>.06)meta.issues.push('Does the shadow float from excess bias?')
      if(k.isOrthographicCamera){
       const fr=new T.Frustum().setFromProjectionMatrix(new T.Matrix4().multiplyMatrices(k.projectionMatrix,k.matrixWorldInverse))
       for(const obj of Object.values(subjects))if(!fr.intersectsBox(new T.Box3().setFromObject(obj)))meta.issues.push('Is a subject outside the shadow frustum?')
      }
     }
    }
    meta.lights.push(data)
   }
   const delta=image=>{let sum=0;for(let i=0;i<image.data.length;i+=4)for(let j=i;j<i+3;j++)sum+=Math.abs(start.data[j]-image.data[j]);return sum/(3*w*h)}
   for(const [name,list] of entries(groups)){
    for(const [l,v] of lights)l.visible=v&&list.includes(l)
    s.environment=null;shot('only-'+name);restore()
    for(const l of list)if(lights.some(([o])=>o===l))l.visible=false
    const change=delta(shot('minus-'+name))
    meta.groups[name]=change
    if(change<.01)meta.issues.push('Does '+name+' change any visible pixels?')
    restore()
   }
   for(const [i,[light,visible]] of lights.entries()){
    if(!visible)continue
    const single=entries(groups).find(([,ls])=>ls.length===1&&ls[0]===light)
    if(single)meta.lights[i].change=meta.groups[single[0]]
    else{
     light.visible=false
     const change=delta(shot('without-light-'+i))
     meta.lights[i].change=change
     if(change<.01)meta.issues.push('Does light '+i+' affect this view?')
     restore()
    }
   }
   if(env){
    s.environment=null;meta.envDelta=delta(shot('no-environment'))
    if(closed&&meta.envDelta>2)meta.issues.push('Is environment light leaking inside?')
    restore()
   }
   for(const [key,f] of [['half',.5],['double',2]]){r.toneMappingExposure=exposure*f;shot(key)}
   restore();diagnostic(null);shot('clay');restore()
   for(const [name,o] of entries(subjects)){diagnostic(o);shot('id-'+name,true);restore()}
   meta.repeatDelta=delta(shot('restored'))
   restore()
   meta.referencesRestored=meshes.every(([o,m])=>o.material===m)&&lights.every(([l,v])=>l.visible===v)&&s.environment===env&&s.background===bg&&s.fog===fog&&r.toneMappingExposure===exposure
   out[prefix+'meta.json']=meta
  }
  return out
 }finally{restore();temp.forEach(m=>m.dispose())}
}
