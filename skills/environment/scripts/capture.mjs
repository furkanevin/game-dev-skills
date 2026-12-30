// SPDX-License-Identifier: MIT
import fs from 'node:fs'
import path from 'node:path'
import http from 'node:http'
import {spawn} from 'node:child_process'
import {setTimeout as wait} from 'node:timers/promises'

const rawArgs=process.argv.slice(2)
let port=0
const positional=[]
for(let i=0;i<rawArgs.length;i++){
 const a=rawArgs[i]
 if(a==='--help'||a==='-h'){
  console.log('From a trusted local web root: node ../tools/capture.mjs [--port N] page.html 640x360,800x600 out\nUses a free port by default (--port 0 or omitted). Expose window.lightLabOptions or async window.runLab(). Use CHROME for a custom executable. Output files of the same name are replaced.')
  process.exit()
 }
 if(a==='--port'||a.startsWith('--port=')){
  const val=a==='--port'?rawArgs[++i]:a.slice(7)
  if(val===undefined||!/^\d+$/.test(val)||Number(val)>65535){
   console.error('Invalid --port value (expected integer 0..65535):',val)
   process.exit(1)
  }
  port=Number(val)
 }else positional.push(a)
}
const [page='index.html',sizes='640x360',dest='out']=positional
const root=fs.realpathSync(process.cwd()), host='127.0.0.1'
const isInsideRoot=p=>{
 const rel=path.relative(root,p)
 return rel===''||(!rel.startsWith('..')&&!path.isAbsolute(rel))
}

// Preflight check: fail clearly when the requested page lies outside the served folder.
const pagePath=page.split(/[?#]/)[0]
const pageCandidate=path.resolve(root,pagePath)
if(path.isAbsolute(pagePath)||!isInsideRoot(pageCandidate)){
 console.error(`Error: "${page}" is outside the served folder (${root}). Run capture.mjs from a parent folder that contains the page and everything it loads.`)
 process.exit(1)
}
if(fs.existsSync(pageCandidate)){
 const pageReal=fs.realpathSync(pageCandidate)
 if(!isInsideRoot(pageReal)){
  console.error(`Error: "${page}" resolves to "${pageReal}", which is outside the served folder (${root}). Run capture.mjs from a parent folder that contains the page and everything it loads.`)
  process.exit(1)
 }
}

const MIME={
 '.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.css':'text/css',
 '.json':'application/json','.wasm':'application/wasm','.svg':'image/svg+xml',
 '.png':'image/png','.jpg':'image/jpeg','.jpeg':'image/jpeg','.webp':'image/webp',
 '.glb':'model/gltf-binary','.gltf':'model/gltf+json'
}
const server=http.createServer((req,res)=>{
 try{
  const rawPath=(req.url||'/').split(/[?#]/)[0]
  const name=decodeURIComponent(rawPath)
  if(name==='/light_lab.js'){
   const file=fs.realpathSync(new URL('./light_lab.js',import.meta.url))
   res.setHeader('Content-Type','text/javascript')
   res.end(fs.readFileSync(file))
   return
  }
  const candidate=path.resolve(root,'.'+name)
  if(!isInsideRoot(candidate)){
   const msg=`Blocked: "${rawPath}" is outside the served folder (${root}). Run capture.mjs from a parent folder that contains the page and everything it loads.`
   console.error(msg)
   res.writeHead(403,{'Content-Type':'text/plain'}).end(msg)
   return
  }
  if(!fs.existsSync(candidate)){
   const parentCand=path.resolve(root,'..','.'+name)
   if(parentCand!==candidate&&fs.existsSync(parentCand)){
    const msg=`Missing "${rawPath}" in served folder (${root}), found in parent folder (${path.dirname(root)}). Run capture.mjs from the folder that contains the page and everything it loads.`
    console.error(msg)
    res.writeHead(404,{'Content-Type':'text/plain'}).end(msg)
    return
   }
   res.writeHead(404).end();return
  }
  const file=fs.realpathSync(candidate)
  if(!isInsideRoot(file)){
   const msg=`Blocked: "${rawPath}" resolves outside the served folder (${root}). Run capture.mjs from a parent folder that contains the page and everything it loads.`
   console.error(msg)
   res.writeHead(403,{'Content-Type':'text/plain'}).end(msg)
   return
  }
  const data=fs.readFileSync(file)
  res.setHeader('Content-Type',MIME[path.extname(file).toLowerCase()]||'application/octet-stream')
  res.end(data)
 }catch{res.writeHead(404).end()}
})
await new Promise((resolve,reject)=>{
 server.once('error',err=>{
  if(err.code==='EADDRINUSE')reject(Error(`Port ${port} is already in use on ${host}. Omit --port to pick a free port automatically.`))
  else reject(err)
 })
 server.listen(port,host,resolve)
})
const actualPort=server.address().port
const dir=fs.mkdtempSync(path.join(root,'chrome-'))
const child=spawn(process.env.CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe',
 ['--headless','--use-angle=default','--disable-background-networking','--no-first-run','--no-default-browser-check','--remote-debugging-port=0','--user-data-dir='+dir,'about:blank'],{stdio:'ignore',windowsHide:true})
let socket,send,done=false
child.on('error',e=>{console.error(e);done=true})
child.on('exit',()=>done=true)
const timer=setTimeout(()=>{socket?.close();child.kill();server.close()},100000)
try{
 const f=path.join(dir,'DevToolsActivePort')
 for(let i=0;i<150&&!done&&!fs.existsSync(f);i++)await wait(100)
 const debug=Number(fs.readFileSync(f,'utf8').split('\n')[0])
 const tabs=await (await fetch('http://'+host+':'+debug+'/json/list')).json()
 socket=new WebSocket(tabs.find(t=>t.type==='page').webSocketDebuggerUrl)
 await new Promise((ok,no)=>{socket.onopen=ok;socket.onerror=no})
 let seq=0
 const pending=new Map()
 socket.onmessage=e=>{
  const {id,result,error,method,params}=JSON.parse(e.data)
  if(method==='Runtime.exceptionThrown')console.error(params.exceptionDetails.exception?.description)
  if(method==='Runtime.consoleAPICalled'&&params.type==='error')console.error(params.args.map(a=>a.value))
  if(id){pending.get(id)?.(result,error);pending.delete(id)}
 }
 socket.onclose=()=>pending.forEach(fn=>fn(null,'Chrome closed'))
 send=(method,params={})=>new Promise((ok,no)=>{
  pending.set(++seq,(v,e)=>e?no(Error(JSON.stringify(e))):ok(v))
  socket.send(JSON.stringify({id:seq,method,params}))
 })
 await send('Runtime.enable')
 for(const size of sizes.split(',')){
  if(!/^\d+x\d+$/.test(size))throw Error('Expected WIDTHxHEIGHT')
  const [width,height]=size.split('x').map(Number)
  await send('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false})
  const url='http://'+host+':'+actualPort+'/'+page.replace(/^\/+/,'')+(page.includes('?')?'&':'?')+'labViewport='+size
  await send('Page.navigate',{url})
  await wait(350)
  const r=await send('Runtime.evaluate',{expression:`(async()=>{
   for(let i=0;i<200&&!window.runLab&&!window.lightLabOptions;i++)await new Promise(r=>setTimeout(r,50))
   if(window.runLab)return await window.runLab()
   if(!window.lightLabOptions)throw Error('Missing lightLabOptions')
   return (await import('/light_lab.js')).capture(window.lightLabOptions)
  })()`,awaitPromise:true,returnByValue:true})
  if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description)
  for(const [name,value] of Object.entries(r.result.value)){
   if(!name.split('/').every(s=>/^[\w-]+(?:\.(png|json))?$/.test(s)))throw Error(name)
   const file=path.join(dest,size,name)
   fs.mkdirSync(path.dirname(file),{recursive:true})
   fs.writeFileSync(file,name.endsWith('.png')?Buffer.from(value.split(',')[1],'base64'):JSON.stringify(value,null,2))
  }
  console.log(size,Object.keys(r.result.value).length,'files')
 }
}finally{
 if(socket?.readyState===1)send('Browser.close').catch(()=>{})
 for(let i=0;i<40&&!done;i++)await wait(100)
 if(!done)child.kill()
 socket?.close();server.close();clearTimeout(timer)
 // The profile is private to this process. Never remove a supplied path.
 if(done&&path.dirname(dir)===root&&path.basename(dir).startsWith('chrome-')){
  try{fs.rmSync(dir,{recursive:true,maxRetries:2})}catch{console.warn('Profile retained',dir)}
 }
}
