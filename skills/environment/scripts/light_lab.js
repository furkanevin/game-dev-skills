// SPDX-License-Identifier: MIT
export const help='capture({renderer,scene,cameras:{view:camera},subjects:{hero:mesh},cameraSubjects:{view:["hero"]},groups:{key:[light]},sky:[skyMesh],render:camera=>{},closed:false}). Pause animation. Draw synchronously to canvas. Return a filename dictionary.'
const decode=v=>(v/=255)<=.04045?v/12.92:((v+.055)/1.055)**2.4
const encode=v=>255*(v<=.0031308?12.92*v:1.055*v**(1/2.4)-.055)
const entries=Object.entries
const cli=typeof window==='undefined' && typeof process!=='undefined' && process.argv?.includes('--help')
if(cli)console.log(help)
const T=cli?null:await import('three')
const SKY_NAME=/^(sky|cloud)|[_\-\s](sky|skydome|skybox|clouds?)\b/i

export function capture({renderer:r,scene:s,cameras,subjects={},cameraSubjects=null,groups={},sky=null,closed=false,render=c=>r.render(s,c)}){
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
  if(o.isMesh)meshes.push([o,o.material,o.visible])
 })
 // Collect declared sky meshes (from sky option or non-light objects in groups.sky) plus automatic sky domes/clouds outdoors.
 const skyMeshes=new Set()
 const addSkyObj=obj=>{obj?.traverse?.(o=>{if(o.isMesh)skyMeshes.add(o)})}
 if(sky)for(const obj of [].concat(sky))addSkyObj(obj)
 const lightGroups={}
 for(const [gname,list] of entries(groups)){
  const arr=[].concat(list||[])
  const llist=arr.filter(o=>o?.isLight)
  if(gname==='sky'){
   for(const o of arr)if(!o?.isLight)addSkyObj(o)
   if(llist.length)lightGroups[gname]=llist
  }else lightGroups[gname]=llist
 }
 const skyDeclared=skyMeshes.size>0
 if(!closed){
  for(const [o,ms] of meshes){
   if(skyMeshes.has(o))continue
   let cur=o, namedSky=false
   while(cur){if(SKY_NAME.test(cur.name||'')){namedSky=true;break}cur=cur.parent}
   if(namedSky){skyMeshes.add(o);continue}
   const m0=Array.isArray(ms)?ms[0]:ms
   if(m0&&m0.side===T.BackSide&&m0.depthWrite===false){
    o.geometry?.computeBoundingSphere?.()
    const rad=(o.geometry?.boundingSphere?.radius||0)*Math.max(o.scale.x,o.scale.y,o.scale.z)
    if(rad>40)skyMeshes.add(o)
   }
  }
 }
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
  for(const [o,m,v] of meshes){o.material=m;o.visible=v}
  for(const [o,v] of auxiliary)o.visible=v
  r.shadowMap.needsUpdate=savedShadow
  for(const [l,v] of lights)l.visible=v
  Object.assign(s,{environment:env,background:bg,fog,overrideMaterial:override})
  r.toneMappingExposure=exposure;r.setRenderTarget(target);r.setClearColor(clear,alpha)
  r.info.autoReset=auto
 }
 function makeMaskMat(m,rgb,cache){
  const key=m.uuid+'|'+rgb
  if(cache.has(key))return cache.get(key)
  const isClay=rgb==='clay'
  const d=isClay?new T.MeshStandardMaterial({color:0x767676,roughness:1}):
   new T.MeshBasicMaterial({color:rgb==='1.0'?0xffffff:0,toneMapped:false})
  for(const k of ['side','alphaTest','alphaMap','opacity','displacementMap','displacementScale','displacementBias'])
   if(m[k]!=null&&k in d)d[k]=m[k]
  if(m.alphaTest)d.map=m.map
  if(!isClay&&m.depthWrite===false&&rgb==='1.0')d.depthWrite=false
  const val=isClay?'0.18':rgb
  d.onBeforeCompile=shader=>{
   const tag='#include <alphatest_fragment>'
   shader.fragmentShader=shader.fragmentShader.replace(tag,tag+'\n diffuseColor.rgb=vec3('+val+');')
  }
  d.customProgramCacheKey=()=>'lab_'+rgb
  cache.set(key,d);temp.push(d);return d
 }
 function diagnostic(subject,solo=false){
  const ids=new Set()
  for(const [o] of auxiliary)o.visible=false
  subject?.traverse(o=>ids.add(o))
  s.overrideMaterial=null
  if(subject){s.background=new T.Color(0);s.fog=null}
  const cache=new Map()
  for(const [o,original,vis] of meshes){
   if(solo&&!ids.has(o)){o.visible=false;continue}
   const rgb=subject?(ids.has(o)?'1.0':'0.0'):'clay'
   o.material=Array.isArray(original)?original.map(m=>makeMaskMat(m,rgb,cache)):makeMaskMat(original,rgb,cache)
   if(!vis)o.visible=false
  }
 }
 function diagnosticSky(){
  for(const [o] of auxiliary)o.visible=false
  s.overrideMaterial=null
  s.fog=null
  s.background=new T.Color(closed?0x000000:0xffffff)
  const cache=new Map()
  for(const [o,original,vis] of meshes){
   if(!vis)continue
   if(skyMeshes.has(o)){
    o.material=Array.isArray(original)?original.map(m=>makeMaskMat(m,'1.0',cache)):makeMaskMat(original,'1.0',cache)
    continue
   }
   // Skip purely additive / non-depth-writing transparent volumes so beams don't mask sky as solid geometry.
   const mats=[].concat(original)
   if(mats.every(m=>m&&m.transparent&&m.depthWrite===false&&(m.blending===T.AdditiveBlending||m.opacity<0.5))){
    o.visible=false;continue
   }
   o.material=Array.isArray(original)?original.map(m=>makeMaskMat(m,'0.0',cache)):makeMaskMat(original,'0.0',cache)
  }
 }
 function isHierarchyVisible(obj){
  let cur=obj
  while(cur){if(!cur.visible)return false;cur=cur.parent}
  let anyMesh=false, anyVis=false
  obj.traverse(o=>{if(o.isMesh){anyMesh=true;if(o.visible)anyVis=true}})
  return !anyMesh||anyVis
 }
 function subjectInFrustum(obj,frustum){
  let anyMesh=false
  const box=new T.Box3()
  let hit=false
  obj.traverse(o=>{
   if(!o.isMesh)return
   anyMesh=true
   if(hit)return
   box.setFromObject(o)
   if(!box.isEmpty()&&frustum.intersectsBox(box))hit=true
  })
  if(!anyMesh)return frustum.containsPoint(obj.getWorldPosition(new T.Vector3()))
  return hit
 }
 function countWhite(img){
  let n=0
  for(let i=0;i<img.data.length;i+=4)if(img.data[i]>127)n++
  return n
 }
 try{
  s.updateMatrixWorld(true)
  for(const [view,camEntry] of entries(cameras)){
   const c=camEntry?.isCamera?camEntry:camEntry.camera
   const declaredForView=(cameraSubjects&&Object.prototype.hasOwnProperty.call(cameraSubjects,view))
    ?cameraSubjects[view]
    :(Array.isArray(camEntry?.subjects)?camEntry.subjects:null)
   const viewSubjectNames=declaredForView!==null
    ?declaredForView.filter(n=>n in subjects)
    :Object.keys(subjects)
   c.updateMatrixWorld(true)
   c.matrixWorldInverse.copy(c.matrixWorld).invert()
   const camFrustum=new T.Frustum().setFromProjectionMatrix(new T.Matrix4().multiplyMatrices(c.projectionMatrix,c.matrixWorldInverse))
   const prefix=view+'/'
   function shot(name,raw=false,save=true){
    r.info.autoReset=false;r.info.reset()
    if(raw)r.render(s,c);else render(c)
    ctx.clearRect(0,0,w,h);ctx.drawImage(r.domElement,0,0)
    if(save)out[prefix+name+'.png']=canvas.toDataURL()
    return ctx.getImageData(0,0,w,h)
   }
   const start=shot('final')
   const info={render:{...r.info.render},memory:{...r.info.memory}}
   const meta={info,lights:[],materials,textures,issues:[...issues],closed,exposure,
    tone:Object.keys(T).find(k=>k.endsWith('ToneMapping')&&T[k]===r.toneMapping),
    space:r.outputColorSpace,shadowType:r.shadowMap.type,groups:{},
    cameraSubjects:declaredForView,subjects:{},skyDeclared,hasSkyMask:!closed||skyDeclared}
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
   const diffStats=image=>{
    let sum=0,maxDiff=0,changed=0
    for(let i=0;i<image.data.length;i+=4){
     let pm=0
     for(let j=i;j<i+3;j++){const d=Math.abs(start.data[j]-image.data[j]);sum+=d;if(d>pm)pm=d}
     if(pm>maxDiff)maxDiff=pm
     if(pm>1)changed++
    }
    return {mean:sum/(3*w*h),max:maxDiff,changedFrac:changed/(w*h)}
   }
   const delta=image=>diffStats(image).mean
   for(const [name,list] of entries(lightGroups)){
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
    const single=entries(lightGroups).find(([,ls])=>ls.length===1&&ls[0]===light)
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
   if(meta.hasSkyMask){diagnosticSky();shot('sky',true);restore()}
   const minFramePx=Math.max(16,Math.round(0.0001*w*h))
   for(const name of viewSubjectNames){
    const o=subjects[name]
    diagnostic(o);const idImg=shot('id-'+name,true);restore()
    const visiblePixels=countWhite(idImg)
    const inFrustum=subjectInFrustum(o,camFrustum)
    const hierarchyVisible=isHierarchyVisible(o)
    let unoccludedPixels=visiblePixels, inFrame=visiblePixels>0
    if(visiblePixels===0){
     if(inFrustum&&hierarchyVisible){
      diagnostic(o,true);unoccludedPixels=countWhite(shot('solo-'+name,true,false));restore()
      inFrame=unoccludedPixels>=minFramePx
     }else if(inFrustum&&!hierarchyVisible){
      unoccludedPixels=null;inFrame=true
     }else{
      unoccludedPixels=0;inFrame=false
     }
    }
    meta.subjects[name]={declared:declaredForView!==null,inFrustum,inFrame,visiblePixels,unoccludedPixels,hierarchyVisible}
   }
   const rep=diffStats(shot('restored'))
   meta.repeatDelta=rep.mean
   meta.repeatMax=rep.max
   meta.repeatChangedFrac=rep.changedFrac
   restore()
   meta.referencesRestored=meshes.every(([o,m,v])=>o.material===m&&o.visible===v)&&lights.every(([l,v])=>l.visible===v)&&s.environment===env&&s.background===bg&&s.fog===fog&&r.toneMappingExposure===exposure
   out[prefix+'meta.json']=meta
  }
  return out
 }finally{restore();temp.forEach(m=>m.dispose())}
}
