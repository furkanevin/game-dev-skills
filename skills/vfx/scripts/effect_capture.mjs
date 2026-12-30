// SPDX-License-Identifier: MIT
/*
 * effect_capture.mjs - Deterministic multi-pass VFX frame capture via headless Chrome.
 *
 * Usage:
 *   node tools/effect_capture.mjs page.html 800x450 out [--fps 60] [--port N] [--view NAME] [--seed N]
 *
 * The target page must expose window.fxLab after loading:
 *   window.fxLab = {
 *     duration: 2.5,            // required: seconds to record
 *     warmup: 0,                // optional: seconds stepped before recording (for loops/weather)
 *     views: ['play'],          // optional: camera names; requires setView(name)
 *     layers: ['core','smoke'], // optional: layer names; requires setLayer(name, on)
 *     targets: ['player'],      // optional: regions that must stay clear; requires targetMask(name)
 *     danger: false,            // optional: true if gameplay hazard exists; requires drawDanger(t)
 *     loop: 2.0,                // optional: loop period in seconds
 *     reset(seed),              // required: reset simulation & seeded PRNG to t=0 (pause live rAF)
 *     step(dt),                 // required: advance deterministic simulation by dt seconds
 *     render(),                 // required: draw current state synchronously to canvas
 *     setEffect(on),            // required: show/hide whole effect at draw time only
 *   }
 *
 * Minimal Three.js adapter example:
 *   let simTime = 0, rng = () => 0.5;
 *   function mulberry32(s) { return () => { s |= 0; s = s + 0x6D2B79F5 | 0;
 *     let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
 *     return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
 *   window.fxLab = {
 *     duration: 2.0, warmup: 0.5, loop: 2.0,
 *     views: ['play'], layers: ['core', 'smoke'], targets: ['hero'], danger: false,
 *     setView(name) { activeCam = cameras[name]; },
 *     setEffect(on) { fxRoot.visible = on; },
 *     setLayer(name, on) { layerRoots[name].visible = on; },
 *     reset(seed) { autoPlay = false; simTime = 0; rng = mulberry32(seed); resetParticles(rng); },
 *     step(dt) { simTime += dt; updateParticles(dt, rng); },
 *     render() { renderer.render(scene, activeCam); },
 *     targetMask(name) { drawFlatWhiteSolo(targetMeshes[name], activeCam); },
 *   };
 */

import fs from 'node:fs'
import path from 'node:path'
import http from 'node:http'
import zlib from 'node:zlib'
import crypto from 'node:crypto'
import {spawn} from 'node:child_process'
import {setTimeout as wait} from 'node:timers/promises'
import {promisify} from 'node:util'

const deflateAsync = promisify(zlib.deflate)

const HELP = [
  'Usage: node effect_capture.mjs page.html 800x450 out [--fps 60] [--port N] [--view NAME] [--seed N]',
  'Serves the current working directory on 127.0.0.1 using a free port by default.',
  'The page must expose window.fxLab. Set CHROME to override the browser executable.'
].join('\n')

// --- CLI parsing ---
const rawArgs = process.argv.slice(2)
let port = 0
let fps = 60
let viewFilter = null
let seed = 1
const positional = []

function fail(msg) {
  console.error('Error:', msg)
  process.exit(1)
}

for (let i = 0; i < rawArgs.length; i++) {
  const a = rawArgs[i]
  if (a === '--help' || a === '-h') {
    console.log(HELP)
    process.exit(0)
  } else if (a === '--port' || a.startsWith('--port=')) {
    const val = a === '--port' ? rawArgs[++i] : a.slice(7)
    if (val === undefined || !/^\d+$/.test(val) || Number(val) > 65535)
      fail(`Invalid --port value (expected integer 0..65535): ${val}`)
    port = Number(val)
  } else if (a === '--fps' || a.startsWith('--fps=')) {
    const val = a === '--fps' ? rawArgs[++i] : a.slice(6)
    const n = Number(val)
    if (!Number.isFinite(n) || n <= 0 || n > 240)
      fail(`Invalid --fps value (expected positive number <= 240): ${val}`)
    fps = n
  } else if (a === '--view' || a.startsWith('--view=')) {
    const val = a === '--view' ? rawArgs[++i] : a.slice(7)
    if (!val || !/^[\w-]+$/.test(val))
      fail(`Invalid --view value (expected alphanumeric/dash/underscore): ${val}`)
    viewFilter = val
  } else if (a === '--seed' || a.startsWith('--seed=')) {
    const val = a === '--seed' ? rawArgs[++i] : a.slice(7)
    if (val === undefined || !/^-?\d+$/.test(val))
      fail(`Invalid --seed value (expected integer): ${val}`)
    seed = Number(val)
  } else if (a.startsWith('-')) {
    fail(`Unknown option: ${a}\n${HELP}`)
  } else {
    positional.push(a)
  }
}

if (positional.length < 1) fail(`Missing page argument.\n${HELP}`)
const [page, sizeArg = '800x450', dest = 'out'] = positional
if (!/^\d+x\d+$/.test(sizeArg)) fail(`Invalid size "${sizeArg}" (expected WIDTHxHEIGHT, e.g. 800x450)`)
const [width, height] = sizeArg.split('x').map(Number)
if (width < 16 || height < 16 || width > 4096 || height > 4096)
  fail(`Size out of supported range (16..4096): ${sizeArg}`)

const root = fs.realpathSync(process.cwd())
const host = '127.0.0.1'
const isInsideRoot = p => {
  const rel = path.relative(root, p)
  return rel === '' || (!rel.startsWith('..') && !path.isAbsolute(rel))
}

// Preflight: ensure target page exists inside served root.
const pagePath = page.split(/[?#]/)[0]
const pageCandidate = path.resolve(root, pagePath)
if (path.isAbsolute(pagePath) || !isInsideRoot(pageCandidate)) {
  fail(`"${page}" is outside the served folder (${root}). Run effect_capture.mjs from a folder that contains the page and everything it loads.`)
}
if (!fs.existsSync(pageCandidate)) {
  fail(`Page not found: "${pageCandidate}"`)
}
const pageReal = fs.realpathSync(pageCandidate)
if (!isInsideRoot(pageReal)) {
  fail(`"${page}" resolves to "${pageReal}", which is outside the served folder (${root}).`)
}

// --- Minimal spec-compliant PNG encoder / decoder (RGB & Grayscale, 8-bit) ---
const CRC_TABLE = new Uint32Array(256)
for (let n = 0; n < 256; n++) {
  let c = n
  for (let k = 0; k < 8; k++) c = (c & 1) ? (0xedb88320 ^ (c >>> 1)) : (c >>> 1)
  CRC_TABLE[n] = c >>> 0
}
function crc32(buf) {
  let c = 0xffffffff
  for (let i = 0; i < buf.length; i++) c = CRC_TABLE[(c ^ buf[i]) & 0xff] ^ (c >>> 8)
  return (c ^ 0xffffffff) >>> 0
}
function pngChunk(type, data) {
  const len = Buffer.alloc(4)
  len.writeUInt32BE(data.length, 0)
  const typeBuf = Buffer.from(type, 'ascii')
  const body = Buffer.concat([typeBuf, data])
  const crc = Buffer.alloc(4)
  crc.writeUInt32BE(crc32(body), 0)
  return Buffer.concat([len, body, crc])
}
const PNG_SIG = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10])
const PNG_IEND = pngChunk('IEND', Buffer.alloc(0))

async function encodePng(w, h, pixels, channels) {
  const rowBytes = w * channels
  const raw = Buffer.allocUnsafe((rowBytes + 1) * h)
  for (let y = 0; y < h; y++) {
    const dstOff = y * (rowBytes + 1)
    raw[dstOff] = 0 // Filter type 0 (None)
    pixels.copy(raw, dstOff + 1, y * rowBytes, (y + 1) * rowBytes)
  }
  const idat = await deflateAsync(raw, {level: 1})
  const ihdr = Buffer.alloc(13)
  ihdr.writeUInt32BE(w, 0)
  ihdr.writeUInt32BE(h, 4)
  ihdr[8] = 8 // 8-bit depth
  ihdr[9] = channels === 1 ? 0 : 2 // 0 = grayscale, 2 = RGB
  ihdr[10] = 0
  ihdr[11] = 0
  ihdr[12] = 0
  return Buffer.concat([PNG_SIG, pngChunk('IHDR', ihdr), pngChunk('IDAT', idat), PNG_IEND])
}

function decodeOwnPngPixels(pngBuf, w, h, channels) {
  // Extracts IDAT from our own filter-0 PNG for exact pixel diff on repeat mismatch.
  const idatParts = []
  let off = 8
  while (off + 8 <= pngBuf.length) {
    const len = pngBuf.readUInt32BE(off)
    const type = pngBuf.toString('ascii', off + 4, off + 8)
    if (type === 'IDAT') idatParts.push(pngBuf.subarray(off + 8, off + 8 + len))
    off += 12 + len
  }
  const raw = zlib.inflateSync(Buffer.concat(idatParts))
  const rowBytes = w * channels
  const out = Buffer.allocUnsafe(rowBytes * h)
  for (let y = 0; y < h; y++) {
    raw.copy(out, y * rowBytes, y * (rowBytes + 1) + 1, (y + 1) * (rowBytes + 1))
  }
  return out
}

// --- Chrome executable discovery ---
function findChrome() {
  if (process.env.CHROME) {
    if (!fs.existsSync(process.env.CHROME))
      fail(`CHROME environment variable points to missing file: ${process.env.CHROME}`)
    return process.env.CHROME
  }
  const candidates = process.platform === 'win32'
    ? [
        'C:/Program Files/Google/Chrome/Application/chrome.exe',
        'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',
        'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
        'C:/Program Files/Microsoft/Edge/Application/msedge.exe'
      ]
    : process.platform === 'darwin'
      ? ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Chromium.app/Contents/MacOS/Chromium']
      : ['/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser']
  for (const c of candidates) if (fs.existsSync(c)) return c
  fail('Could not find Chrome/Chromium. Set the CHROME environment variable to the browser executable.')
}

// --- Bounded async write queue (max 4 concurrent workers) ---
let activeWrites = 0
const writeWaiters = []
const inflight = new Set()
let writeError = null

function acquireWriteSlot() {
  if (activeWrites < 4) { activeWrites++; return Promise.resolve() }
  return new Promise(resolve => writeWaiters.push(resolve))
}
function releaseWriteSlot() {
  const next = writeWaiters.shift()
  if (next) next()
  else activeWrites--
}
async function flushWrites() {
  await Promise.all(Array.from(inflight))
  if (writeError) throw writeError
}

// Per-view tracking for repeat determinism check
const viewState = new Map()
function getViewState(view) {
  if (!viewState.has(view)) {
    viewState.set(view, {
      fullHashes: new Map(),
      repeat: {
        bitExact: true,
        identical: true,
        changedFrames: 0,
        nonTrivialFrames: 0,
        firstDiffFrame: null,
        maxRgbDiff: 0,
        meanRgbDiffSum: 0,
        changedPixelFracMax: 0,
        checkedFrames: 0
      }
    })
  }
  return viewState.get(view)
}

function readBody(req) {
  return new Promise((resolve, reject) => {
    const chunks = []
    req.on('data', c => chunks.push(c))
    req.on('end', () => resolve(Buffer.concat(chunks)))
    req.on('error', reject)
  })
}

const MIME = {
  '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css',
  '.json': 'application/json', '.wasm': 'application/wasm', '.svg': 'image/svg+xml',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp',
  '.glb': 'model/gltf-binary', '.gltf': 'model/gltf+json'
}

const safeSegment = s => /^[\w-]+$/.test(s)
const safeRelPath = p => p.split('/').every(safeSegment)

const server = http.createServer(async (req, res) => {
  try {
    const urlObj = new URL(req.url || '/', `http://${host}`)
    const rawPath = urlObj.pathname

    // Internal frame receiver endpoint (POST /__frame)
    if (req.method === 'POST' && rawPath === '/__frame') {
      const view = urlObj.searchParams.get('view') || ''
      const key = urlObj.searchParams.get('key') || ''
      const ch = Number(urlObj.searchParams.get('ch') || '3')
      if (!safeSegment(view) || !safeRelPath(key) || (ch !== 1 && ch !== 3)) {
        res.writeHead(400).end('Bad frame params')
        return
      }
      const pixels = await readBody(req)
      const expected = width * height * ch
      if (pixels.length !== expected) {
        res.writeHead(400).end(`Expected ${expected} bytes, got ${pixels.length}`)
        return
      }
      if (key.startsWith('full/')) {
        const idx = Number(key.slice(5))
        const hash = crypto.createHash('sha256').update(pixels).digest('hex')
        getViewState(view).fullHashes.set(idx, hash)
      }
      const file = path.join(dest, view, key + '.png')
      fs.mkdirSync(path.dirname(file), {recursive: true})
      await acquireWriteSlot()
      const task = (async () => {
        try {
          const png = await encodePng(width, height, pixels, ch)
          await fs.promises.writeFile(file, png)
        } catch (err) {
          writeError = err
        } finally {
          releaseWriteSlot()
        }
      })()
      inflight.add(task)
      task.finally(() => inflight.delete(task))
      res.writeHead(200).end('ok')
      return
    }

    // Internal repeat verification endpoint (POST /__repeat)
    if (req.method === 'POST' && rawPath === '/__repeat') {
      const view = urlObj.searchParams.get('view') || ''
      const frame = Number(urlObj.searchParams.get('frame') || '-1')
      if (!safeSegment(view) || !Number.isInteger(frame) || frame < 0) {
        res.writeHead(400).end('Bad repeat params')
        return
      }
      const pixels = await readBody(req)
      const expected = width * height * 3
      if (pixels.length !== expected) {
        res.writeHead(400).end(`Expected ${expected} bytes, got ${pixels.length}`)
        return
      }
      const st = getViewState(view)
      const rep = st.repeat
      rep.checkedFrames++
      const hash = crypto.createHash('sha256').update(pixels).digest('hex')
      const origHash = st.fullHashes.get(frame)
      if (hash !== origHash) {
        rep.bitExact = false
        rep.changedFrames++
        // Flush pending writes so original PNG is guaranteed on disk, then compute exact pixel diff
        await flushWrites()
        const origFile = path.join(dest, view, 'full', String(frame).padStart(4, '0') + '.png')
        const origPixels = decodeOwnPngPixels(fs.readFileSync(origFile), width, height, 3)
        let sum = 0
        let maxD = 0
        let changedPx = 0
        for (let i = 0; i < pixels.length; i += 3) {
          const d0 = Math.abs(pixels[i] - origPixels[i])
          const d1 = Math.abs(pixels[i + 1] - origPixels[i + 1])
          const d2 = Math.abs(pixels[i + 2] - origPixels[i + 2])
          sum += d0 + d1 + d2
          const pm = d0 > d1 ? (d0 > d2 ? d0 : d2) : (d1 > d2 ? d1 : d2)
          if (pm > maxD) maxD = pm
          if (pm > 2) changedPx++
        }
        const pxFrac = changedPx / (width * height)
        if (maxD > rep.maxRgbDiff) rep.maxRgbDiff = maxD
        if (pxFrac > rep.changedPixelFracMax) rep.changedPixelFracMax = pxFrac
        rep.meanRgbDiffSum += sum / pixels.length
        if (pxFrac > 0.0005 || (sum / pixels.length) > 0.02) {
          rep.nonTrivialFrames++
          if (rep.firstDiffFrame === null) rep.firstDiffFrame = frame
        }
      }
      res.writeHead(200).end('ok')
      return
    }

    // Static file serving within root
    const name = decodeURIComponent(rawPath)
    const candidate = path.resolve(root, '.' + name)
    if (!isInsideRoot(candidate)) {
      const msg = `Blocked: "${rawPath}" is outside the served folder (${root}). Run effect_capture.mjs from a parent folder that contains the page and everything it loads.`
      console.error(msg)
      res.writeHead(403, {'Content-Type': 'text/plain'}).end(msg)
      return
    }
    if (!fs.existsSync(candidate)) {
      const parentCand = path.resolve(root, '..', '.' + name)
      if (parentCand !== candidate && fs.existsSync(parentCand)) {
        const msg = `Missing "${rawPath}" in served folder (${root}), found in parent folder (${path.dirname(root)}). Run effect_capture.mjs from the folder that contains the page and everything it loads.`
        console.error(msg)
        res.writeHead(404, {'Content-Type': 'text/plain'}).end(msg)
        return
      }
      res.writeHead(404).end()
      return
    }
    const file = fs.realpathSync(candidate)
    if (!isInsideRoot(file)) {
      const msg = `Blocked: "${rawPath}" resolves outside the served folder (${root}).`
      console.error(msg)
      res.writeHead(403, {'Content-Type': 'text/plain'}).end(msg)
      return
    }
    const data = fs.readFileSync(file)
    res.setHeader('Content-Type', MIME[path.extname(file).toLowerCase()] || 'application/octet-stream')
    res.end(data)
  } catch (err) {
    console.error('Server error:', err.message)
    res.writeHead(500).end()
  }
})

await new Promise((resolve, reject) => {
  server.once('error', err => {
    if (err.code === 'EADDRINUSE')
      reject(Error(`Port ${port} is already in use on ${host}. Omit --port to pick a free port automatically.`))
    else reject(err)
  })
  server.listen(port, host, resolve)
})
const actualPort = server.address().port

const chromeBin = findChrome()
const profileDir = fs.mkdtempSync(path.join(root, 'chrome-fx-'))
const child = spawn(
  chromeBin,
  [
    '--headless',
    '--use-angle=default',
    '--disable-background-networking',
    '--no-first-run',
    '--no-default-browser-check',
    '--remote-debugging-port=0',
    '--user-data-dir=' + profileDir,
    'about:blank'
  ],
  {stdio: 'ignore', windowsHide: true}
)

let socket, send, done = false
child.on('error', e => { console.error('Chrome spawn error:', e); done = true })
child.on('exit', () => { done = true })
const timer = setTimeout(() => {
  console.error('Error: Capture timed out.')
  socket?.close()
  child.kill()
  server.close()
}, 240000)

const t0 = Date.now()
try {
  const portFile = path.join(profileDir, 'DevToolsActivePort')
  for (let i = 0; i < 150 && !done && !fs.existsSync(portFile); i++) await wait(100)
  if (!fs.existsSync(portFile)) throw Error('Chrome failed to start DevTools server.')
  const debugPort = Number(fs.readFileSync(portFile, 'utf8').split('\n')[0])
  const tabs = await (await fetch(`http://${host}:${debugPort}/json/list`)).json()
  const pageTab = tabs.find(t => t.type === 'page')
  if (!pageTab) throw Error('Chrome did not expose a page target.')
  socket = new WebSocket(pageTab.webSocketDebuggerUrl)
  await new Promise((ok, no) => { socket.onopen = ok; socket.onerror = no })

  let seq = 0
  const pending = new Map()
  socket.onmessage = e => {
    const {id, result, error, method, params} = JSON.parse(e.data)
    if (method === 'Runtime.exceptionThrown')
      console.error('Page exception:', params.exceptionDetails.exception?.description || params.exceptionDetails.text)
    if (method === 'Runtime.consoleAPICalled' && params.type === 'error')
      console.error('Page console.error:', params.args.map(a => a.value ?? a.description).join(' '))
    if (id) {
      pending.get(id)?.(result, error)
      pending.delete(id)
    }
  }
  socket.onclose = () => pending.forEach(fn => fn(null, 'Chrome closed'))
  send = (method, params = {}) => new Promise((ok, no) => {
    pending.set(++seq, (v, e) => e ? no(Error(typeof e === 'string' ? e : JSON.stringify(e))) : ok(v))
    socket.send(JSON.stringify({id: seq, method, params}))
  })

  await send('Runtime.enable')
  await send('Emulation.setDeviceMetricsOverride', {width, height, deviceScaleFactor: 1, mobile: false})
  const cleanPage = page.replace(/^\/+/, '')
  const navUrl = `http://${host}:${actualPort}/${cleanPage}${cleanPage.includes('?') ? '&' : '?'}labViewport=${width}x${height}`
  await send('Page.navigate', {url: navUrl})
  await wait(250)

  const captureScript = `(async () => {
    const W = ${width}, H = ${height}, FPS = ${fps}, SEED = ${seed};
    const VIEW_FILTER = ${JSON.stringify(viewFilter)};
    const BASE = 'http://${host}:${actualPort}';

    for (let i = 0; i < 200 && !window.fxLab; i++) await new Promise(r => setTimeout(r, 50));
    const fx = window.fxLab;
    if (!fx || typeof fx !== 'object') {
      throw new Error('Missing window.fxLab. Expose window.fxLab = { duration, reset(seed), step(dt), render(), setEffect(on), ... }.');
    }

    // Validate required interface with clear error messages
    if (typeof fx.duration !== 'number' || !Number.isFinite(fx.duration) || fx.duration <= 0) {
      throw new Error('window.fxLab.duration must be a positive number (seconds).');
    }
    for (const fn of ['reset', 'step', 'render', 'setEffect']) {
      if (typeof fx[fn] !== 'function') {
        throw new Error('window.fxLab.' + fn + '() is required and must be a function.');
      }
    }
    const warmup = fx.warmup ?? 0;
    if (typeof warmup !== 'number' || !Number.isFinite(warmup) || warmup < 0) {
      throw new Error('window.fxLab.warmup must be a non-negative number (seconds).');
    }
    const loop = fx.loop ?? null;
    if (loop !== null && (typeof loop !== 'number' || !Number.isFinite(loop) || loop <= 0)) {
      throw new Error('window.fxLab.loop must be a positive number (seconds) when provided.');
    }

    const safeName = s => typeof s === 'string' && /^[\\w-]+$/.test(s);
    let views = ['play'];
    if (fx.views !== undefined) {
      if (!Array.isArray(fx.views) || fx.views.length === 0 || !fx.views.every(safeName)) {
        throw new Error('window.fxLab.views must be a non-empty array of safe names (letters, digits, _, -).');
      }
      if (typeof fx.setView !== 'function') {
        throw new Error('window.fxLab.setView(name) is required when window.fxLab.views is provided.');
      }
      views = fx.views.slice();
    }
    if (VIEW_FILTER !== null) {
      if (fx.views !== undefined && !views.includes(VIEW_FILTER)) {
        throw new Error('Requested --view "' + VIEW_FILTER + '" is not in window.fxLab.views [' + views.join(', ') + '].');
      }
      if (fx.views === undefined && typeof fx.setView !== 'function') {
        throw new Error('Requested --view "' + VIEW_FILTER + '" requires window.fxLab.setView(name).');
      }
      views = [VIEW_FILTER];
    }

    const layers = fx.layers ? fx.layers.slice() : [];
    if (layers.length > 0) {
      if (!layers.every(safeName)) throw new Error('window.fxLab.layers entries must be safe names.');
      if (typeof fx.setLayer !== 'function') {
        throw new Error('window.fxLab.setLayer(name, on) is required when window.fxLab.layers is non-empty.');
      }
    }

    const targets = fx.targets ? fx.targets.slice() : [];
    if (targets.length > 0) {
      if (!targets.every(safeName)) throw new Error('window.fxLab.targets entries must be safe names.');
      if (typeof fx.targetMask !== 'function') {
        throw new Error('window.fxLab.targetMask(name) is required when window.fxLab.targets is non-empty.');
      }
    }

    const hasDanger = Boolean(fx.danger);
    if (hasDanger && typeof fx.drawDanger !== 'function') {
      throw new Error('window.fxLab.drawDanger(t) is required when window.fxLab.danger is true.');
    }

    const srcCanvas = fx.canvas || document.querySelector('canvas');
    if (!srcCanvas) throw new Error('No <canvas> element found on the page.');

    const copyCanvas = document.createElement('canvas');
    copyCanvas.width = W;
    copyCanvas.height = H;
    const ctx = copyCanvas.getContext('2d', {willReadFrequently: true});
    const rgbBuf = new Uint8Array(W * H * 3);
    const grayBuf = new Uint8Array(W * H);

    function grabPixels(channels) {
      ctx.clearRect(0, 0, W, H);
      ctx.drawImage(srcCanvas, 0, 0, W, H);
      const data = ctx.getImageData(0, 0, W, H).data;
      const n = W * H;
      if (channels === 1) {
        for (let p = 0, s = 0; p < n; p++, s += 4) grayBuf[p] = data[s];
        return grayBuf;
      }
      for (let p = 0, d = 0, s = 0; p < n; p++, d += 3, s += 4) {
        rgbBuf[d] = data[s];
        rgbBuf[d + 1] = data[s + 1];
        rgbBuf[d + 2] = data[s + 2];
      }
      return rgbBuf;
    }

    async function postFrame(view, key, channels, buf) {
      const r = await fetch(BASE + '/__frame?view=' + encodeURIComponent(view) + '&key=' + encodeURIComponent(key) + '&ch=' + channels, {
        method: 'POST',
        body: buf
      });
      if (!r.ok) throw new Error('Frame upload failed (' + key + '): ' + await r.text());
    }

    async function postRepeat(view, frameIdx, buf) {
      const r = await fetch(BASE + '/__repeat?view=' + encodeURIComponent(view) + '&frame=' + frameIdx, {
        method: 'POST',
        body: buf
      });
      if (!r.ok) throw new Error('Repeat upload failed (frame ' + frameIdx + '): ' + await r.text());
    }

    function pad4(n) { return String(n).padStart(4, '0'); }
    function enableAll() {
      fx.setEffect(true);
      for (const L of layers) fx.setLayer(L, true);
    }

    const dt = 1 / FPS;
    const warmupSteps = Math.round(warmup * FPS);
    const frameCount = Math.max(2, Math.round(fx.duration * FPS));
    const times = Array.from({length: frameCount}, (_, i) => Number((i * dt).toFixed(6)));
    const summaries = [];

    for (const view of views) {
      if (typeof fx.setView === 'function') fx.setView(view);

      // Pass 1: full, without, minus/layer, only/layer, target/name, danger
      fx.reset(SEED);
      enableAll();
      for (let w = 0; w < warmupSteps; w++) fx.step(dt);

      for (let i = 0; i < frameCount; i++) {
        if (i > 0) fx.step(dt);
        const t = i * dt;
        const tag = pad4(i);

        enableAll();
        fx.render();
        await postFrame(view, 'full/' + tag, 3, grabPixels(3));

        fx.setEffect(false);
        fx.render();
        await postFrame(view, 'without/' + tag, 3, grabPixels(3));

        for (const L of layers) {
          fx.setEffect(true);
          for (const K of layers) fx.setLayer(K, K !== L);
          fx.render();
          await postFrame(view, 'minus/' + L + '/' + tag, 3, grabPixels(3));

          for (const K of layers) fx.setLayer(K, K === L);
          fx.render();
          await postFrame(view, 'only/' + L + '/' + tag, 3, grabPixels(3));
        }

        enableAll();
        for (const T of targets) {
          fx.targetMask(T);
          await postFrame(view, 'target/' + T + '/' + tag, 1, grabPixels(1));
        }

        if (hasDanger) {
          fx.drawDanger(t);
          await postFrame(view, 'danger/' + tag, 1, grabPixels(1));
        }

        enableAll();
      }

      // Pass 2: repeat full run from identical reset(seed) to detect clock or Math.random leaks
      fx.reset(SEED);
      enableAll();
      for (let w = 0; w < warmupSteps; w++) fx.step(dt);

      for (let i = 0; i < frameCount; i++) {
        if (i > 0) fx.step(dt);
        enableAll();
        fx.render();
        await postRepeat(view, i, grabPixels(3));
      }

      summaries.push({
        view,
        width: W,
        height: H,
        canvasWidth: srcCanvas.width,
        canvasHeight: srcCanvas.height,
        fps: FPS,
        dt,
        duration: fx.duration,
        warmup,
        loop,
        seed: SEED,
        frameCount,
        times,
        layers,
        targets,
        hasDanger
      });
    }
    return summaries;
  })()`

  const evalRes = await send('Runtime.evaluate', {
    expression: captureScript,
    awaitPromise: true,
    returnByValue: true
  })
  if (evalRes.exceptionDetails) {
    const desc = evalRes.exceptionDetails.exception?.description || evalRes.exceptionDetails.text
    throw Error(desc)
  }

  await flushWrites()
  const elapsedSec = (Date.now() - t0) / 1000

  for (const s of evalRes.result.value) {
    const st = getViewState(s.view)
    const rep = st.repeat
    const meanRgbDiff = rep.checkedFrames > 0 ? rep.meanRgbDiffSum / rep.checkedFrames : 0
    // Allow tiny GPU MSAA resolve jitter (<=0.02/255 mean and <=0.05% of pixels); flag any real clock/random leak
    const identical = rep.bitExact || (meanRgbDiff <= 0.02 && rep.changedPixelFracMax <= 0.0005)
    const repeatMeta = {
      identical,
      bitExact: rep.bitExact,
      checkedFrames: rep.checkedFrames,
      changedFrames: rep.nonTrivialFrames,
      jitterFrames: rep.changedFrames - rep.nonTrivialFrames,
      firstDiffFrame: rep.firstDiffFrame,
      maxRgbDiff: rep.maxRgbDiff,
      meanRgbDiff: Number(meanRgbDiff.toFixed(4)),
      changedPixelFracMax: Number(rep.changedPixelFracMax.toFixed(6))
    }
    const meta = {
      tool: 'effect_capture',
      version: 1,
      page,
      ...s,
      repeat: repeatMeta
    }
    const metaPath = path.join(dest, s.view, 'meta.json')
    fs.mkdirSync(path.dirname(metaPath), {recursive: true})
    fs.writeFileSync(metaPath, JSON.stringify(meta, null, 2))
    const repStr = repeatMeta.identical
      ? 'repeat=IDENTICAL'
      : `repeat=DIFFERS (${repeatMeta.changedFrames}/${repeatMeta.checkedFrames} frames, first=#${repeatMeta.firstDiffFrame}, maxRGB=${repeatMeta.maxRgbDiff})`
    console.log(
      `Captured view="${s.view}" ${s.width}x${s.height} ${s.frameCount}f @ ${s.fps}fps ` +
      `(layers=${s.layers.length}, targets=${s.targets.length}, danger=${s.hasDanger}) ` +
      `${repStr} in ${elapsedSec.toFixed(1)}s -> ${path.join(dest, s.view)}`
    )
    if (!repeatMeta.identical) {
      console.warn(`WARNING: Repeat run for "${s.view}" was NOT identical! Check for wall-clock or Math.random() leaks.`)
    }
  }
} catch (err) {
  console.error('Capture failed:', err.message || err)
  process.exitCode = 1
} finally {
  if (socket?.readyState === 1) send('Browser.close').catch(() => {})
  for (let i = 0; i < 40 && !done; i++) await wait(100)
  if (!done) child.kill()
  socket?.close()
  server.close()
  clearTimeout(timer)
  if (done && path.dirname(profileDir) === root && path.basename(profileDir).startsWith('chrome-fx-')) {
    try { fs.rmSync(profileDir, {recursive: true, maxRetries: 3}) }
    catch { console.warn('Temporary Chrome profile retained:', profileDir) }
  }
}
