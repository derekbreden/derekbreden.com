// Lines as points. Everything on a page ends up as a list of [x, y] a few tenths of a
// millimetre apart, in tenths of a millimetre.
export const r1 = (n) => Math.round(n * 10) / 10

// Matrices are [a, b, c, d, e, f], as in SVG.
export const mul = (m, n) => [
  m[0] * n[0] + m[2] * n[1],
  m[1] * n[0] + m[3] * n[1],
  m[0] * n[2] + m[2] * n[3],
  m[1] * n[2] + m[3] * n[3],
  m[0] * n[4] + m[2] * n[5] + m[4],
  m[1] * n[4] + m[3] * n[5] + m[5],
]
export const apply = (m, [x, y]) => [m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]]
// Move to (x, y), scale by s, turn by rot degrees, mirror when flip is -1.
export function placed(x, y, s = 1, rot = 0, flip = 1) {
  const a = (rot * Math.PI) / 180,
    c = Math.cos(a),
    n = Math.sin(a)
  return [c * s * flip, n * s * flip, -n * s, c * s, x, y]
}

// The same line with no two points more than gap apart; every point given is kept.
export function dense(pts, gap = 4) {
  const out = [pts[0]]
  for (let i = 1; i < pts.length; i++) {
    const [ax, ay] = pts[i - 1],
      [bx, by] = pts[i],
      n = Math.max(1, Math.round(Math.hypot(bx - ax, by - ay) / gap))
    for (let k = 1; k <= n; k++) out.push([ax + ((bx - ax) * k) / n, ay + ((by - ay) * k) / n])
  }
  return out
}

// An SVG path (M L H V C Q Z, absolute or relative) as lists of points, one per subpath.
const CMD = /([MLHVCQZmlhvcqz])([^MLHVCQZmlhvcqz]*)/g,
  NUM = /-?\d*\.?\d+(?:e-?\d+)?/g
export function flatten(d) {
  const subs = []
  let cur = null,
    x = 0,
    y = 0,
    sx = 0,
    sy = 0
  const put = (px, py) => {
    cur.pts.push([px, py])
    x = px
    y = py
  }
  for (const m of d.matchAll(CMD)) {
    const a = (m[2].match(NUM) || []).map(Number),
      c = m[1],
      rel = c === c.toLowerCase(),
      C = c.toUpperCase(),
      ox = () => (rel ? x : 0),
      oy = () => (rel ? y : 0)
    if (C === 'M') {
      cur = { pts: [], closed: false }
      subs.push(cur)
      put(a[0] + ox(), a[1] + oy())
      sx = x
      sy = y
      for (let i = 2; i + 1 < a.length; i += 2) put(a[i] + ox(), a[i + 1] + oy())
    } else if (C === 'L') for (let i = 0; i + 1 < a.length; i += 2) put(a[i] + ox(), a[i + 1] + oy())
    else if (C === 'H') for (const v of a) put(v + ox(), y)
    else if (C === 'V') for (const v of a) put(x, v + oy())
    else if (C === 'Q')
      for (let i = 0; i + 3 < a.length; i += 4) {
        const x0 = x,
          y0 = y,
          qx = a[i] + ox(),
          qy = a[i + 1] + oy(),
          ex = a[i + 2] + ox(),
          ey = a[i + 3] + oy()
        for (let k = 1; k <= 16; k++) {
          const t = k / 16,
            u = 1 - t
          put(u * u * x0 + 2 * u * t * qx + t * t * ex, u * u * y0 + 2 * u * t * qy + t * t * ey)
        }
      }
    else if (C === 'C')
      for (let i = 0; i + 5 < a.length; i += 6) {
        const x0 = x,
          y0 = y,
          c1x = a[i] + ox(),
          c1y = a[i + 1] + oy(),
          c2x = a[i + 2] + ox(),
          c2y = a[i + 3] + oy(),
          ex = a[i + 4] + ox(),
          ey = a[i + 5] + oy()
        for (let k = 1; k <= 20; k++) {
          const t = k / 20,
            u = 1 - t
          put(
            u * u * u * x0 + 3 * u * u * t * c1x + 3 * u * t * t * c2x + t * t * t * ex,
            u * u * u * y0 + 3 * u * u * t * c1y + 3 * u * t * t * c2y + t * t * t * ey,
          )
        }
      }
    else if (C === 'Z' && cur) {
      cur.closed = true
      if (Math.hypot(x - sx, y - sy) > 0.01) put(sx, sy)
      x = sx
      y = sy
    }
  }
  return subs.filter((s) => s.pts.length > 1).map((s) => ({ ...s, pts: dense(s.pts) }))
}

// A smooth line through hand-set points (Catmull-Rom). A point written [x, y, 'c'] is a corner.
function run(pts, wrap) {
  const n = pts.length,
    at = (i) => (wrap ? pts[((i % n) + n) % n] : pts[Math.max(0, Math.min(n - 1, i))]),
    out = []
  for (let i = 0; i < (wrap ? n : n - 1); i++) {
    const [p0, p1, p2, p3] = [at(i - 1), at(i), at(i + 1), at(i + 2)]
    const steps = Math.max(2, Math.ceil(Math.hypot(p2[0] - p1[0], p2[1] - p1[1]) / 3))
    for (let k = 0; k < steps; k++) {
      const t = k / steps,
        t2 = t * t,
        t3 = t2 * t
      out.push([0, 1].map((c) => 0.5 * (2 * p1[c] + (p2[c] - p0[c]) * t + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * t2 + (3 * p1[c] - p0[c] - 3 * p2[c] + p3[c]) * t3)))
    }
  }
  out.push(wrap ? [pts[0][0], pts[0][1]] : [pts[n - 1][0], pts[n - 1][1]])
  return out
}
export function through(pts, closed = false) {
  const corner = (p) => p[2] === 'c'
  if (pts.length < 3) return dense(pts.map(([x, y]) => [x, y]))
  if (closed && !pts.some(corner)) return dense(run(pts, true))
  let list = pts
  if (closed) {
    const first = pts.findIndex(corner)
    list = [...pts.slice(first), ...pts.slice(0, first), pts[first]]
  }
  const out = []
  let from = 0
  for (let i = 1; i < list.length; i++)
    if (corner(list[i]) || i === list.length - 1) {
      const piece = dense(run(list.slice(from, i + 1), false))
      out.push(...(out.length ? piece.slice(1) : piece))
      from = i
    }
  return out
}

// A round thing as a hand sets it down: points a little off the true curve, closed.
const LOP = [1, 0.97, 1.025, 0.99, 1.03, 0.975, 1.015, 0.985, 1.02]
export function round(cx, cy, rx, ry = rx, turn = 0) {
  const pts = LOP.map((k, i) => {
    const a = turn + (Math.PI * 2 * i) / LOP.length
    return [cx + rx * k * Math.cos(a), cy + ry * k * Math.sin(a)]
  })
  return through(pts, true)
}
// An arc of the ellipse from a0 to a1 degrees (0 is +x, 90 is +y, down the page).
export function arc(cx, cy, rx, ry, a0, a1) {
  const n = Math.max(8, Math.ceil((Math.abs(a1 - a0) / 360) * 48)),
    out = []
  for (let i = 0; i <= n; i++) {
    const a = ((a0 + ((a1 - a0) * i) / n) * Math.PI) / 180
    out.push([cx + rx * Math.cos(a), cy + ry * Math.sin(a)])
  }
  return dense(out)
}

// Where a horizontal-ish scan line crosses a closed polygon: used to hatch inside a shape.
export function clipLine(poly, [ax, ay], [bx, by]) {
  const ts = []
  for (let i = 0; i < poly.length; i++) {
    const [px, py] = poly[i],
      [qx, qy] = poly[(i + 1) % poly.length]
    const dx = bx - ax,
      dy = by - ay,
      ex = qx - px,
      ey = qy - py,
      den = dx * ey - dy * ex
    if (Math.abs(den) < 1e-9) continue
    const t = ((px - ax) * ey - (py - ay) * ex) / den,
      u = ((px - ax) * dy - (py - ay) * dx) / den
    if (u >= 0 && u < 1 && t >= 0 && t <= 1) ts.push(t)
  }
  ts.sort((p, q) => p - q)
  const out = []
  for (let i = 0; i + 1 < ts.length; i += 2) out.push([ts[i], ts[i + 1]])
  return out.map(([t0, t1]) => [
    [ax + (bx - ax) * t0, ay + (by - ay) * t0],
    [ax + (bx - ax) * t1, ay + (by - ay) * t1],
  ])
}

// The two sides of a sleeve whose middle runs through the points, w0 wide at the start, w1 at the end.
export function sides(mid, w0, w1 = w0) {
  const c = through(mid, false),
    left = [],
    right = []
  c.forEach(([x, y], i) => {
    const [ax, ay] = c[Math.max(0, i - 1)],
      [bx, by] = c[Math.min(c.length - 1, i + 1)],
      l = Math.hypot(bx - ax, by - ay) || 1,
      nx = -(by - ay) / l,
      ny = (bx - ax) / l,
      w = (w0 + ((w1 - w0) * i) / (c.length - 1)) / 2
    left.push([x + nx * w, y + ny * w])
    right.push([x - nx * w, y - ny * w])
  })
  return { mid: c, left, right }
}
