// SPDX-License-Identifier: MIT
// Development only. Three.js r188. Use an import map or bundler providing "three".
const cliHelp=typeof process!=='undefined'&&process.argv?.includes('--help');
const T=cliHelp?null:await import('three');

export const help = `probeScene({renderer,scene,camera,poses,width,height,minPixels,grid,keepMaps})
Pause simulation first. Use a normal static mesh scene and unparented camera.
poses: [{position:[x,y,z],target:[x,y,z]}, ...] in three.js world coordinates.
Optional pose quaternion [x,y,z,w] replaces target. Drawing size defaults to the
game buffer. grid=[6,4], minPixels=16. keepMaps=true includes raw Uint8Array
layer counts and Uint32Array object IDs in top-left order. Synchronous readbacks
are slow. Results describe a separate WebGL snapshot, not postprocessing or GPU time.
Use a development copy for custom shaders. No game callbacks are run.
Example: const report = probeScene({renderer,scene,camera,poses}); console.table(report.poses);
Run node scene_probe.js --help with three installed, or import {help} in a browser.`;

const mats = m=>Array.isArray(m)?m:[m];
const tick = x=>Math.round(x*1e6)/1e6;
function fingerprint(scene,camera,r) {
  const objects=[];
  const record=o=>objects.push([o.uuid,o.visible,o.layers.mask,o.position.toArray(),
    o.quaternion.toArray(),o.scale.toArray(),o.matrix.toArray(),o.matrixWorld.toArray(),
    o.geometry?.uuid,o.material&&mats(o.material).map(m=>[m.uuid,m.version,m.visible]),
    o.isLOD?o.getCurrentLevel():null,o.isLight?o.intensity:null]);
  scene.traverse(record);record(camera);
  return JSON.stringify([objects,camera.projectionMatrix.toArray(),scene.background?.uuid,
    scene.background?.isColor?scene.background.getHex():null,scene.overrideMaterial?.uuid,
    r.getDrawingBufferSize(new T.Vector2()).toArray(),r.getViewport(new T.Vector4()).toArray(),
    r.getScissor(new T.Vector4()).toArray(),r.getScissorTest(),r.getRenderTarget()?.texture.uuid,
    r.getClearColor(new T.Color()).getHex(),r.getClearAlpha(),r.autoClear,r.toneMapping,
    r.toneMappingExposure,r.shadowMap.enabled,r.info.memory,r.info.render]);
}
function resources(objects) {
  const buffers=new Set(),textures=new Set(),unknown=[];
  let bytes=0,textureBytes=0;
  for(const o of objects){
    const g=o.geometry;
    for(const a of [g.index,...Object.values(g.attributes),o.instanceMatrix,o.instanceColor]){
      if(a?.array)buffers.add(a.array.buffer);
    }
    for(const m of mats(o.material))for(const t of Object.values(m)){
      if(!t?.isTexture||textures.has(t))continue;
      textures.add(t);
      const i=t.image;
      if(!i?.width||!i.height||t.format!==T.RGBAFormat||t.type!==T.UnsignedByteType||t.isCompressedTexture||t.isDataArrayTexture||t.isData3DTexture){
        unknown.push(t.name||t.uuid);continue;
      }
      let w=i.width,h=i.height;
      for(;;){
        textureBytes+=4*w*h;
        if(!t.generateMipmaps||(w===1&&h===1))break;
        w=Math.max(1,w>>1);h=Math.max(1,h>>1);
      }
    }
  }
  for(const b of buffers)bytes+=b.byteLength;
  return {geometryArrayBytes:bytes,estimatedRGBA8Bytes:textureBytes,estimatedTotalBytes:bytes+textureBytes,
          uniqueTextures:textures.size,unknownTextures:unknown};
}
function summarize(ids,layers,W,H,[cols,rows]){
  const bins=Array.from({length:cols*rows},(_,i)=>({cell:[i%cols,Math.floor(i/cols)],total:0,occupied:0,names:new Set()}));
  const hist={},counts=new Map();let max=0,sum=0;
  for(let i=0;i<ids.length;i++){
    const id=ids[i],l=layers[i];
    const b=bins[Math.floor(i/W*rows/H)*cols+Math.floor((i%W)*cols/W)];
    b.total++;
    if(id){b.occupied++;b.names.add(id);counts.set(id,(counts.get(id)||0)+1)}
    hist[l]=(hist[l]||0)+1;max=Math.max(max,l);sum+=l;
  }
  const cells=bins.map(b=>({cell:b.cell,fill:tick(b.occupied/b.total),objects:b.names.size}));
  return {counts,cells,empty:cells.filter(b=>b.fill<.05),crowded:cells.filter(b=>b.objects>=8),
    transparent:{histogram:hist,mean:tick(sum/ids.length),max}};
}
function flicker(a,b,W,H){
  // Ignore silhouettes: both 3x3 neighbourhoods must have a single, different ID.
  const changes={};let count=0;
  for(let y=1;y<H-1;y++)for(let x=1;x<W-1;x++){
    const p=y*W+x;
    if(!a[p]||!b[p]||a[p]===b[p])continue;
    const off=[-W-1,-W,-W+1,-1,1,W-1,W,W+1];
    if(off.some(j=>a[p+j]!==a[p]||b[p+j]!==b[p]))continue;
    const key=[a[p],b[p]].sort((a,b)=>a-b).join('/');
    changes[key]=(changes[key]||0)+1;count++;
  }
  return {interiorChanges:count,pairs:changes};
}
function diagnostic(m,id,layer,owned){
  const transparent=layer&&m.transparent;
  const d=new T.MeshBasicMaterial({side:m.side,visible:m.visible,alphaTest:m.transparent?Math.max(m.alphaTest,1/255):m.alphaTest,
    map:m.map||null,alphaMap:m.alphaMap||null,opacity:m.opacity,transparent,
    depthTest:true,depthWrite:!transparent,toneMapped:false,fog:false});
  // Replace output after normal cutout tests, bypassing maps and instance tints.
  const rgb=transparent?[1,0,0]:layer?[0,0,0]:[id&255,(id>>8)&255,id>>16];
  d.onBeforeCompile=s=>{
    s.uniforms.probeRGB={value:new T.Vector3(...rgb).multiplyScalar(1/255)};
    const end=s.fragmentShader.lastIndexOf('}');
    s.fragmentShader='uniform vec3 probeRGB;\n'+s.fragmentShader.slice(0,end)+
        '\n gl_FragColor=vec4(probeRGB,1.0);\n}';
  };
  if(transparent){
    d.blending=T.CustomBlending;d.blendSrc=T.OneFactor;d.blendDst=T.OneFactor;
    d.blendEquation=T.AddEquation;d.forceSinglePass=true;
  }
  owned.add(d);return d;
}
export function probeScene({renderer,scene,camera,poses,width,height,minPixels=16,grid=[6,4],
                            keepMaps=false,jitter=.002,instanceMin=4}={}){
  if(!renderer?.isWebGLRenderer||!scene||!camera||camera.parent||!poses?.length)throw Error(help);
  const size=renderer.getDrawingBufferSize(new T.Vector2());
  const W=width??size.x,H=height??size.y;
  if(![W,H,...grid].every(x=>Number.isInteger(x)&&x>0)||grid.length!==2||grid[0]>W||grid[1]>H)throw Error(help);
  const before=fingerprint(scene,camera,renderer);
  const result={width:W,height:H,poses:[],objects:{},warnings:[
    'Separate renderer and cloned scene. Game post, live callbacks and custom vertex deformation are not reproduced.',
    'IDs use nearest depth-writing proxy even for glass. Layer counts are transparent fragments in front of opaque depth, saturated at 255.',
    'Pops and flicker are candidates. Silhouette, tiny coverage and occlusion changes can hide or mimic a fault.',
    'Memory excludes driver copies, post buffers, shadows, environment maps and unknown texture formats.']};
  const owned=new Set(),copied=new Map(),rows=[];
  const copy=g=>{if(!copied.has(g)){const c=g.clone();copied.set(g,c);owned.add(c)}return copied.get(g)};
  let r,target;
  try{
    const s=scene.clone(true),cam=camera.clone(false);
    cam.matrixAutoUpdate=true;cam.matrixWorldAutoUpdate=true;
    r=new T.WebGLRenderer({antialias:false,alpha:false});
    r.setSize(W,H,false);
    r.toneMapping=renderer.toneMapping;r.toneMappingExposure=renderer.toneMappingExposure;
    r.shadowMap.enabled=renderer.shadowMap.enabled;r.shadowMap.type=renderer.shadowMap.type;
    target=new T.WebGLRenderTarget(W,H,{depthBuffer:true,samples:0});
    r.setRenderTarget(target);r.setClearColor(0,1);
    const original={bg:s.background,env:s.environment,over:s.overrideMaterial};
    let id=0;
    s.traverse(o=>{
      if(!o.isMesh){
        if(o.isLine||o.isPoints||o.isSprite){o.visible=false;result.warnings.push('Omitted '+o.type+' '+o.name)}
        return;
      }
      if(o.isSkinnedMesh)throw Error('Use a baked static mesh for skinned geometry.');
      if(o.isBatchedMesh)throw Error('Supply unbatched source meshes for the diagnostic clone.');
      const key=[o.geometry.uuid,...mats(o.material).map(m=>m.uuid)].join('/');
      const n=++id;
      if(n>0xffffff)throw Error('ID buffer full');
      const label=o.name||'mesh'+n;
      result.objects[n]=label;
      const transform=fn=>Array.isArray(o.material)?o.material.map(fn):fn(o.material);
      const ids=transform(m=>diagnostic(m,n,false,owned));
      const layers=transform(m=>diagnostic(m,n,true,owned));
      o.geometry=copy(o.geometry);
      const beauty=transform(m=>copy(m));
      const row={o,n,key,label,beauty,ids,layers,drawn:false};
      o.onBeforeRender=()=>{row.drawn=true};
      rows.push(row);
    });
    const buf=new Uint8Array(W*H*4);
    function draw(which){
      const beauty=which==='beauty';
      s.background=beauty?original.bg:null;s.environment=beauty?original.env:null;
      s.overrideMaterial=beauty?original.over:null;
      r.shadowMap.enabled=beauty&&renderer.shadowMap.enabled;
      for(const a of rows){a.o.material=a[which];a.drawn=false}
      r.render(s,cam);
      if(beauty)return;
      r.readRenderTargetPixels(target,0,0,W,H,buf);
      const out=which==='ids'?new Uint32Array(W*H):new Uint8Array(W*H);
      for(let p=0;p<out.length;p++){
        const i=4*((H-1-Math.floor(p/W))*W+p%W);
        out[p]=buf[i]+(buf[i+1]<<8)+(buf[i+2]<<16);
      }
      return out;
    }
    let last;
    for(const pose of poses){
      cam.position.fromArray(pose.position);
      if(pose.quaternion)cam.quaternion.fromArray(pose.quaternion);
      else cam.lookAt(...pose.target);
      if(cam.isPerspectiveCamera){cam.fov=pose.fov??camera.fov;cam.updateProjectionMatrix()}
      draw('beauty');
      const drawn=rows.filter(a=>a.drawn);
      const {calls,triangles}=r.info.render;
      const textures=r.info.memory.textures;
      const memory=resources(drawn.map(a=>a.o));
      const ids=draw('ids'),layers=draw('layers');
      cam.translateX(jitter);const shifted=draw('ids');cam.position.fromArray(pose.position);
      cam.translateZ(jitter);const deeper=draw('ids');cam.position.fromArray(pose.position);
      const sideways=flicker(ids,shifted,W,H),axial=flicker(ids,deeper,W,H);
      const {counts,...stats}=summarize(ids,layers,W,H,grid);
      const groups=new Map();
      for(const a of drawn){
        if(a.o.isInstancedMesh)continue;
        if(!groups.has(a.key))groups.set(a.key,[]);
        groups.get(a.key).push(a.n);
      }
      const shares=rows.map(a=>({id:a.n,name:a.label,pixels:counts.get(a.n)||0,
                                  fraction:tick((counts.get(a.n)||0)/(W*H))}));
      const drawnIds=new Set(drawn.map(a=>a.n));
      const pops=[];
      if(last)for(const a of shares){
        const old=last.get(a.id)||0;
        if(Math.max(old,a.pixels)>=minPixels&&Math.min(old,a.pixels)<.2*Math.max(old,a.pixels))
          pops.push({id:a.id,from:old,to:a.pixels});
      }
      last=counts;
      result.poses.push({pose,calls,triangles,textures,memory,...stats,shares,pops,
        tiny:shares.filter(a=>drawnIds.has(a.id)&&a.pixels<minPixels),
        instancing:[...groups.values()].filter(g=>g.length>=instanceMin),
        flicker:{sideways,axial,jitter},...(keepMaps?{ids,layers}:{})});
    }
  }finally{
    target?.dispose();
    for(const a of owned)a.dispose();
    r?.dispose();r?.forceContextLoss();
    result.restored=before===fingerprint(scene,camera,renderer);
    if(!result.restored)throw Error('Game state fingerprint changed during probe');
  }
  return result;
}
if(cliHelp)console.log(help);
