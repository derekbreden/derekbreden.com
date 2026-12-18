// The pen. perfect-freehand turns a run of points with pressure into the outline of a stroke;
// this file decides where the hand strays and how hard it presses. Everything is seeded: the
// same marks and seed give the same page.
import { getStroke } from 'perfect-freehand'
import { r1 } from './geom.mjs'
import { letters, SHAPES } from './type.mjs'

export const PEN = {
  loose: 1, // how far the hand strays, times
  swell: 0.3, // how much a long stroke fattens through its middle
  bend: 0.3, // how much the line thins round a tight bend, where a hand slows
}

export function rng(seed) {
  let a = seed >>> 0
  return () => {
    a = (a + 0x6d2b79f5) >>> 0
    let t = Math.imul(a ^ (a >>> 15), 1 | a)
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296
  }
}
export const mix = (...n) => n.reduce((h, x) => Math.imul(h ^ Math.round(x * 1000), 0x9e3779b1) >>> 0, 0x811c9dc5)
// A slow drift along the line: three sines, each with its own pace.
function drift(r, amp) {
  const waves = [0, 1, 2].map((i) => ({ k: (2 * Math.PI) / (300 + r() * 700) / (i * 1.7 + 1), p: r() * 7, a: amp / (i + 1.2) }))
  return (s) => waves.reduce((v, w) => v + w.a * Math.sin(w.k * s + w.p), 0)
}

// Walk a line, giving each point a sideways stray and a pressure. A closed line starts
// somewhere along itself and runs a little past its start, or stops a little short.
function hand(poly, closed, r, o) {
  let pts = poly.slice(),
    loopEnd = Infinity
  const xs = pts.map((p) => p[0]),
    ys = pts.map((p) => p[1])
  const extent = Math.max(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys))
  const amp = Math.min(5, 0.03 * extent) * o.loose
  if (closed && pts.length > 4) {
    pts = pts.slice(0, -1)
    const n = pts.length,
      at0 = Math.floor(r() * n),
      over = Math.round(Math.min(n * 0.06, 3 + r() * 8) * (r() < 0.65 ? 1 : -1) * Math.min(1.5, o.loose))
    const ring = []
    for (let i = 0; i <= n + over; i++) ring.push(pts[(((at0 + i) % n) + n) % n])
    pts = ring
    loopEnd = n
  }
  const n = pts.length,
    len = [0]
  for (let i = 1; i < n; i++) len.push(len[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]))
  const total = len[n - 1] || 1
  const stray = drift(r, amp),
    lift = drift(r, 2),
    press = drift(r, 0.16),
    away = (r() < 0.5 ? -1 : 1) * (0.4 + r() * 0.5) * o.loose
  // How sharply the line turns near each point, over about a millimetre of line.
  const turn = pts.map((_, i) => {
    const a = pts[Math.max(0, i - 3)],
      b = pts[i],
      c = pts[Math.min(n - 1, i + 3)]
    let t = Math.atan2(c[1] - b[1], c[0] - b[0]) - Math.atan2(b[1] - a[1], b[0] - a[0])
    while (t > Math.PI) t -= 2 * Math.PI
    while (t < -Math.PI) t += 2 * Math.PI
    return Math.abs(t)
  })
  const out = []
  for (let i = 0; i < n; i++) {
    const a = pts[Math.max(0, i - 1)],
      b = pts[Math.min(n - 1, i + 1)]
    let nx = -(b[1] - a[1]),
      ny = b[0] - a[0]
    const l = Math.hypot(nx, ny) || 1
    nx /= l
    ny /= l
    const s = len[i]
    const d = stray(s) + (i > loopEnd ? (lift(s) + away * Math.min(i - loopEnd, 10)) * Math.min(1, (i - loopEnd) / 4) : 0)
    // Heavier through the middle of a long stroke, lighter round a tight bend.
    const long = Math.min(1, total / 300),
      belly = o.swell * long * (Math.sin((Math.PI * s) / total) - 0.55),
      slow = o.bend * Math.min(1, turn[i] / 1.1)
    out.push([pts[i][0] + nx * d, pts[i][1] + ny * d, Math.min(1, Math.max(0.12, 0.6 + belly - slow + press(s)))])
  }
  return out
}

function ink(points, weight, r, blunt = false) {
  if (points.length < 2) return ''
  const ease = (t) => t * (2 - t)
  const pts = getStroke(points, {
    size: weight,
    thinning: 0.62,
    smoothing: 0.6,
    streamline: 0.28,
    simulatePressure: false,
    last: true,
    start: blunt ? { cap: true, taper: 0 } : { taper: weight * (1.5 + r() * 3), easing: ease },
    end: blunt ? { cap: true, taper: 0 } : { taper: weight * (2.5 + r() * 4), easing: ease },
  })
  if (pts.length < 4) return ''
  // Whole tenths of a millimetre are finer than any screen shows a page.
  const q = Math.round
  let d = `M${q(pts[0][0])},${q(pts[0][1])}Q`
  for (let i = 0; i < pts.length; i++) {
    const [x0, y0] = pts[i],
      [x1, y1] = pts[(i + 1) % pts.length]
    d += `${q(x0)},${q(y0)} ${q((x0 + x1) / 2)},${q((y0 + y1) / 2)} `
  }
  return d.trimEnd() + 'Z'
}

// Cut a line into dashes: each a short stroke of its own, none the same length.
function dashes(points, [on, off], r) {
  const out = []
  let cur = [],
    left = on * (0.5 + r() * 0.5),
    drawing = true
  for (let i = 0; i < points.length; i++) {
    if (drawing) cur.push(points[i])
    if (i + 1 < points.length) left -= Math.hypot(points[i + 1][0] - points[i][0], points[i + 1][1] - points[i][1])
    if (left <= 0) {
      if (drawing && cur.length > 1) out.push(cur)
      cur = []
      drawing = !drawing
      left = (drawing ? on : off) * (0.85 + r() * 0.3)
    }
  }
  if (drawing && cur.length > 2) out.push(cur)
  return out
}
const polyPath = (pts, dx = 0, dy = 0) => 'M' + pts.map(([x, y]) => `${r1(x + dx)},${r1(y + dy)}`).join('L') + 'Z'

// Draw the marks of a spread: a list of filled paths, back to front, each with its bounds.
export function draw(marks, seed = 1, options = {}) {
  const o = { ...PEN, ...options },
    list = []
  marks.forEach((m, i) => {
    const r = rng(mix(seed, i, 17)),
      put = (d, fill, op = 1) => d && list.push({ d, fill, op, box: extent(d) })
    if (m.kind === 'text') {
      const placed = letters(m.text, m.x, m.y, m.size, m)
      if (placed.length) list.push({ letters: placed, fill: m.ink, op: m.op ?? 1, box: lettersBox(placed) })
      return
    }
    if (m.kind === 'wash') {
      const dx = (r() - 0.5) * 6,
        dy = (r() - 0.5) * 6
      put(polyPath(m.pts, dx, dy), m.fill, m.op)
      return
    }
    const mo = { ...o, loose: o.loose * (m.loose ?? 1) }
    const pts = m.still ? m.pts.map(([x, y]) => [x, y, 0.62]) : hand(m.pts, m.closed, r, mo)
    if (m.dash) for (const piece of dashes(pts, m.dash, r)) put(ink(piece.map(([x, y]) => [x, y, 0.52 + r() * 0.14]), m.w, r, true), m.ink, m.op)
    else put(ink(pts, m.w, r, m.blunt), m.ink, m.op)
  })
  return list
}
// The box placed letters lie in.
function lettersBox(placed) {
  let x0 = Infinity,
    y0 = Infinity,
    x1 = -Infinity,
    y1 = -Infinity
  for (const { shape, m } of placed) {
    const b = SHAPES.get(shape).box
    for (const [gx, gy] of [
      [b.minX, -b.minY],
      [b.maxX, -b.maxY],
      [b.minX, -b.maxY],
      [b.maxX, -b.minY],
    ]) {
      const x = m[0] * gx + m[2] * gy + m[4],
        y = m[1] * gx + m[3] * gy + m[5]
      x0 = Math.min(x0, x)
      x1 = Math.max(x1, x)
      y0 = Math.min(y0, y)
      y1 = Math.max(y1, y)
    }
  }
  return [x0, y0, x1, y1]
}
// The box a path's points lie in, read back from the path itself.
function extent(d) {
  const n = d.match(/-?\d*\.?\d+/g).map(Number)
  let x0 = Infinity,
    y0 = Infinity,
    x1 = -Infinity,
    y1 = -Infinity
  for (let i = 0; i + 1 < n.length; i += 2) {
    x0 = Math.min(x0, n[i])
    x1 = Math.max(x1, n[i])
    y0 = Math.min(y0, n[i + 1])
    y1 = Math.max(y1, n[i + 1])
  }
  return [x0, y0, x1, y1]
}
