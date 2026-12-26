// Draws every page in pages/ and writes the notebook into site/grail/.
//
//   node build.mjs                 pages, their words, paper and index.html
//   node build.mjs --look <dir>    also each spread as a PNG in <dir>, to look at while drawing
//
// A file in pages/ is named for the pages it holds: 002-003.mjs is the spread of pages 2 and
// 3, 001.mjs is page 1 alone. Its default export is the spread's marks (kit/sheet.mjs).
import { readdirSync, writeFileSync, readFileSync, mkdirSync, rmSync, existsSync } from 'node:fs'
import { createCanvas, Path2D } from '@napi-rs/canvas'
import { draw } from './kit/pen.mjs'
import { apply } from './kit/geom.mjs'
import { W, H } from './kit/sheet.mjs'
import { SHAPES } from './kit/type.mjs'
import { NOTEBOOK } from './notebook.mjs'

const here = new URL('.', import.meta.url).pathname
const site = new URL('../site/grail/', import.meta.url).pathname
const look = process.argv.includes('--look') ? process.argv[process.argv.indexOf('--look') + 1] : null

rmSync(site + 'pages', { recursive: true, force: true })
mkdirSync(site + 'pages', { recursive: true })
if (look) mkdirSync(look, { recursive: true })

// A page as SVG: the letter shapes it uses, defined once; then every mark, back to front.
const num = (n) => +n.toFixed(Math.abs(n) < 1 ? 5 : 1)
const svg = (list, x0) => {
  let body = ''
  const used = new Map()
  for (const it of list) {
    const [a, , c] = it.box
    if (c < x0 || a > x0 + W) continue
    const fill = `${it.fill !== '#1d1814' ? ` fill="${it.fill}"` : ''}${it.op < 1 ? ` fill-opacity="${it.op}"` : ''}`
    if (it.letters) {
      body += `<g${fill}>`
      for (const { shape, m } of it.letters) {
        if (!used.has(shape)) used.set(shape, `g${used.size}`)
        body += `<use href="#${used.get(shape)}" transform="matrix(${m.map(num).join(' ')})"/>`
      }
      body += '</g>'
    } else body += `<path d="${it.d}"${fill}/>`
  }
  if (!body) return null
  const defs = [...used].map(([shape, id]) => `<path id="${id}" d="${SHAPES.get(shape).d}"/>`).join('')
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${x0} 0 ${W} ${H}" width="${W / 10}mm" height="${H / 10}mm">${defs ? `<defs>${defs}</defs>` : ''}<g fill="#1d1814">${body}</g></svg>\n`
}

// The words lettered on a page, in the order they were drawn. The page itself holds only their
// outlines, which nothing can read or search.
const words = (marks, x0) =>
  marks
    .filter((m) => m.kind === 'text')
    .filter((m) => Math.floor(apply(m.matrix, [m.x, m.y])[0] / W) * W === x0)
    .map((m) => m.text.trim())
    .filter(Boolean)

const drawn = []
const lettered = []
const files = readdirSync(here + 'pages')
  .filter((f) => /^\d{3}(-\d{3})?\.mjs$/.test(f))
  .sort()
for (const f of files) {
  const nums = f.match(/\d{3}/g).map(Number),
    left = nums[0] % 2 === 0 ? nums[0] : nums[0] - 1
  const marks = (await import(here + 'pages/' + f)).default
  const list = draw(marks, left + 1)
  for (const [page, x0] of [
    [left, 0],
    [left + 1, W],
  ]) {
    if (!nums.includes(page)) continue
    const out = svg(list, x0)
    if (!out) continue
    writeFileSync(`${site}pages/${String(page).padStart(3, '0')}.svg`, out)
    drawn.push(page)
    lettered.push(`Page ${page}\n${words(marks, x0).join('\n')}\n`)
  }
  if (look) {
    const k = 0.5,
      cv = createCanvas(Math.round(2 * W * k), Math.round(H * k)),
      g = cv.getContext('2d')
    g.fillStyle = '#f1e7d2'
    g.fillRect(0, 0, cv.width, cv.height)
    g.fillStyle = 'rgba(0,0,0,0.18)'
    g.fillRect(W * k - 1, 0, 2, cv.height)
    g.setTransform(k, 0, 0, k, 0, 0)
    for (const it of list) {
      g.globalAlpha = it.op
      g.fillStyle = it.fill
      if (!it.letters) {
        g.fill(new Path2D(it.d))
        continue
      }
      for (const { shape, m } of it.letters) {
        g.setTransform(k * m[0], k * m[1], k * m[2], k * m[3], k * m[4], k * m[5])
        g.fill(new Path2D(SHAPES.get(shape).d))
      }
      g.setTransform(k, 0, 0, k, 0, 0)
    }
    writeFileSync(`${look}/${f.replace('.mjs', '.png')}`, cv.toBuffer('image/png'))
  }
}
drawn.sort((a, b) => a - b)

// The page the ribbon lies in: the first blank page after the last one drawn.
const last = drawn.length ? drawn[drawn.length - 1] : 0
const manifest = { ...NOTEBOOK, drawn, ribbon: last + 1 }

const template = readFileSync(here + 'index.html', 'utf8')
const flat = drawn.map((n) => `<img src="pages/${String(n).padStart(3, '0')}.svg" alt="Page ${n}">`).join('')
writeFileSync(
  site + 'words.txt',
  `The words on the pages of the notebook at https://derekbreden.com/grail/\nEvery page is a drawing. Its words are here in the order they were drawn.\n\n${lettered.join('\n')}`,
)
writeFileSync(site + 'index.html', template.replace('/*NOTEBOOK*/{}', JSON.stringify(manifest)).replace('<div class="flat"></div>', `<div class="flat">${flat}</div>`))

for (const [name, make] of [
  ['paper.webp', paper],
  ['cover.webp', cover],
  ['stain.webp', stain],
])
  if (!existsSync(site + name) || process.argv.includes('--paper')) writeFileSync(site + name, make())
console.log(`${drawn.length} pages drawn: ${drawn.join(' ')}; ribbon at ${manifest.ribbon}`)

// The grain of the paper: fine fibres over a faint, slow mottle, dark on clear, multiplied
// over the page color by the browser. Seeded, so it comes out the same every time.
function paper() {
  const N = 512,
    cv = createCanvas(N, N),
    g = cv.getContext('2d'),
    img = g.createImageData(N, N)
  let s = 7
  const r = () => (s = (Math.imul(s, 1103515245) + 12345) >>> 0) / 4294967296
  const layer = (cells) => ({ cells, v: Array.from({ length: cells * cells }, r) })
  const slow = [layer(3), layer(6), layer(12)],
    quick = [layer(64), layer(128), layer(256)]
  const smooth = (t) => t * t * (3 - 2 * t)
  const noise = ({ cells, v }, x, y) => {
    const fx = (x / N) * cells,
      fy = (y / N) * cells,
      i = Math.floor(fx),
      j = Math.floor(fy),
      u = smooth(fx - i),
      w = smooth(fy - j),
      at = (a, b) => v[(((b % cells) + cells) % cells) * cells + (((a % cells) + cells) % cells)]
    return at(i, j) * (1 - u) * (1 - w) + at(i + 1, j) * u * (1 - w) + at(i, j + 1) * (1 - u) * w + at(i + 1, j + 1) * u * w
  }
  const sum = (ls, x, y) => ls.reduce((t, L, k) => t + noise(L, x, y) / (k + 1), 0) / ls.reduce((t, _, k) => t + 1 / (k + 1), 0)
  const a = new Float32Array(N * N)
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) a[y * N + x] = 10 + (sum(slow, x, y) - 0.5) * 8 + (sum(quick, x, y) - 0.5) * 30 + r() * 8
  // Fibres: short faint strokes lying every which way.
  for (let f = 0; f < 900; f++) {
    let x = r() * N,
      y = r() * N
    const ang = r() * Math.PI,
      len = 4 + r() * 14,
      dark = 6 + r() * 10
    for (let t = 0; t < len; t++) {
      const px = ((Math.round(x + Math.cos(ang) * t) % N) + N) % N,
        py = ((Math.round(y + Math.sin(ang) * t) % N) + N) % N
      a[py * N + px] += dark
    }
  }
  for (let i = 0; i < N * N; i++) {
    img.data[i * 4] = 96
    img.data[i * 4 + 1] = 72
    img.data[i * 4 + 2] = 42
    img.data[i * 4 + 3] = Math.max(0, Math.min(255, a[i]))
  }
  g.putImageData(img, 0, 0)
  return cv.toBuffer('image/webp', 82)
}

// Seeded noise for the textures below.
function noiseField(seed) {
  let s = seed
  const r = () => (s = (Math.imul(s, 1103515245) + 12345) >>> 0) / 4294967296
  const grids = new Map()
  const smooth = (t) => t * t * (3 - 2 * t)
  const at = (cells, x, y) => {
    if (!grids.has(cells)) grids.set(cells, Array.from({ length: cells * cells }, r))
    const v = grids.get(cells),
      i = Math.floor(x * cells),
      j = Math.floor(y * cells),
      u = smooth(x * cells - i),
      w = smooth(y * cells - j),
      g = (a, b) => v[(((b % cells) + cells) % cells) * cells + (((a % cells) + cells) % cells)]
    return g(i, j) * (1 - u) * (1 - w) + g(i + 1, j) * u * (1 - w) + g(i, j + 1) * (1 - u) * w + g(i + 1, j + 1) * u * w
  }
  return { r, at }
}

// The outside of the front cover: a pebbled grain, edges and corners rubbed pale, scratches.
// 4 pixels to the millimetre over the cover's 134 by 216.
function cover() {
  const Wp = 536,
    Hp = 864,
    cv = createCanvas(Wp, Hp),
    g = cv.getContext('2d'),
    img = g.createImageData(Wp, Hp),
    { r, at } = noiseField(11)
  for (let y = 0; y < Hp; y++)
    for (let x = 0; x < Wp; x++) {
      const u = x / Wp,
        v = y / Hp
      const pebble = at(90, u, v * 1.6) * 0.6 + at(180, u, v * 1.6) * 0.4
      // Rubbed where hands hold it: the outer edge most, the corners more, the spine edge least.
      const edge = Math.min((Wp - x) / 1.0, y, Hp - y, x * 2.2)
      const corner = Math.min(Math.hypot(Wp - x, y), Math.hypot(Wp - x, Hp - y)) / 4
      const breakup = at(24, u, v) * 0.6 + at(60, u, v) * 0.4
      let wear = Math.max(0, 1 - edge / 22) * 0.75 + Math.max(0, 1 - corner / 22) * 0.9
      wear *= 0.45 + breakup
      const rub = Math.max(0, 1 - Math.hypot((u - 0.72) / 0.32, (v - 0.62) / 0.3)) * 0.12
      const a = Math.round(Math.min(255, pebble * 26 + wear * 150 + rub * 120) / 2) * 2
      const o = (y * Wp + x) * 4
      img.data[o] = 150
      img.data[o + 1] = 136
      img.data[o + 2] = 118
      img.data[o + 3] = a
    }
  g.putImageData(img, 0, 0)
  g.lineCap = 'round'
  for (let i = 0; i < 24; i++) {
    let x = r() * Wp,
      y = r() * Hp,
      a = r() * Math.PI * 2
    const len = 6 + r() * 70
    g.strokeStyle = `rgba(165, 150, 132, ${(0.07 + r() * 0.18).toFixed(2)})`
    g.lineWidth = 0.5 + r() * 0.9
    g.beginPath()
    g.moveTo(x, y)
    for (let t = 0; t < len; t += 4) {
      a += (r() - 0.5) * 0.12
      x += Math.cos(a) * 4
      y += Math.sin(a) * 4
      g.lineTo(x, y)
    }
    g.stroke()
  }
  return cv.toBuffer('image/webp', 70)
}

// A ring left by a cold glass of soda: a dark tide line round a paler middle, never quite round.
function stain() {
  const N = 400,
    cv = createCanvas(N, N),
    g = cv.getContext('2d'),
    img = g.createImageData(N, N),
    { r, at } = noiseField(23)
  const c = N / 2,
    R = 166
  for (let y = 0; y < N; y++)
    for (let x = 0; x < N; x++) {
      const dx = x - c,
        dy = y - c,
        ang = Math.atan2(dy, dx),
        u = (ang + Math.PI) / (2 * Math.PI)
      const wob = (at(7, u, 0.5) - 0.5) * 12 + (at(23, u, 0.3) - 0.5) * 4
      const d = Math.hypot(dx, dy) - (R + wob)
      const strength = 0.35 + at(5, u, 0.8) * 0.9
      const line = Math.exp(-((d + 1.5) ** 2) / 8) * strength
      const inside = d < 0 ? Math.max(0, 0.16 + (at(12, x / N, y / N) - 0.5) * 0.2) * Math.min(1, -d / 20) : 0
      const a = Math.round(Math.min(255, (line * 0.9 + inside * 0.35) * 255) / 3) * 3
      const o = (y * N + x) * 4
      img.data[o] = 128
      img.data[o + 1] = 80
      img.data[o + 2] = 34
      img.data[o + 3] = a
    }
  g.putImageData(img, 0, 0)
  return cv.toBuffer('image/webp', 82)
}
