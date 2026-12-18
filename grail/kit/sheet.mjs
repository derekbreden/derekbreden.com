// A spread is described by calling these the way one would draw it, back to front, in tenths
// of a millimetre: the left page is x 0 to 1300, the right page 1300 to 2600, both 2100 tall.
// Nothing is drawn here. What comes out is a list of marks; the pen draws them (pen.mjs).
import { flatten, through, round, arc as arcPts, dense, placed, mul, apply, clipLine, sides } from './geom.mjs'
import { measure, wrap } from './type.mjs'

export const W = 1300,
  H = 2100
export const INK = '#1d1814',
  RED = '#a33a2c',
  PENCIL = '#7a746c'

const hash = (s) => [...s].reduce((h, c) => Math.imul(h ^ c.charCodeAt(0), 16777619) >>> 0, 2166136261)

export function spread(fn) {
  const marks = [],
    stack = [[1, 0, 0, 1, 0, 0]]
  const M = () => stack[stack.length - 1]
  const S = () => Math.hypot(M()[0], M()[1])
  const T = (pts) => pts.map((p) => apply(M(), p))
  // A small drawing keeps most of the pen: a line does not thin as fast as the drawing shrinks.
  const pen = (o = {}) => ({
    w: (o.w ?? 8) * Math.pow(S(), 0.45),
    ink: o.ink ?? INK,
    op: o.op ?? 1,
    dash: o.dash && o.dash.map((v) => v * S()),
    loose: o.loose,
    still: o.still,
    blunt: o.blunt,
  })
  const add = (pts, closed, o) => pts.length > 1 && marks.push({ kind: 'line', pts: T(pts), closed, ...pen(o) })
  const d = {
    M,
    // A stroke along an SVG path.
    path(str, o) {
      for (const s of flatten(str)) add(s.pts, s.closed, o)
    },
    // A smooth stroke through hand-set points; a point written [x, y, 'c'] is a corner.
    line(pts, o) {
      add(through(pts, false), false, o)
    },
    shape(pts, o) {
      add(through(pts, true), true, o)
    },
    // Straight from point to point.
    poly(pts, o, closed = false) {
      add(dense(closed ? [...pts, pts[0]] : pts), closed, o)
    },
    box(x, y, w, h, o = {}) {
      const r = Math.min(o.r ?? 0, w / 2, h / 2)
      if (!r) return add(dense([[x, y], [x + w, y], [x + w, y + h], [x, y + h], [x, y]]), true, o)
      const pts = [...arcPts(x + w - r, y + r, r, r, -90, 0), ...arcPts(x + w - r, y + h - r, r, r, 0, 90), ...arcPts(x + r, y + h - r, r, r, 90, 180), ...arcPts(x + r, y + r, r, r, 180, 270)].concat([[x + w - r, y]])
      // Points along the straight sides too: the pen thins a stroke across a long gap between
      // points, and dashes are measured point to point.
      add(dense(pts), true, o)
    },
    oval(cx, cy, rx, ry = rx, o = {}) {
      add(round(cx, cy, rx, ry, o.turn ?? 0), true, o)
    },
    arc(cx, cy, rx, ry, a0, a1, o) {
      add(arcPts(cx, cy, rx, ry, a0, a1), false, o)
    },
    // A stroke with an arrowhead at its end.
    arrow(pts, o = {}) {
      const p = through(pts, false)
      add(p, false, o)
      const [bx, by] = p[p.length - 1],
        k = Math.max(1, Math.min(p.length - 1, Math.round((o.head ?? 34) / 4))),
        [ax, ay] = p[p.length - 1 - k],
        a = Math.atan2(by - ay, bx - ax),
        len = o.head ?? 34,
        spread = 0.48
      add(dense([[bx - len * Math.cos(a - spread), by - len * Math.sin(a - spread)], [bx, by], [bx - len * Math.cos(a + spread), by - len * Math.sin(a + spread)]]), false, { ...o, w: (o.w ?? 8) * 0.95 })
    },
    // Lettering. size is the em; caps are about 0.7 of it. A hand never letters quite level.
    text(str, x, y, size, o = {}) {
      // On a long line the tilt is smaller, so its far end strays no more than about a millimetre.
      const long = measure(str, size, { caps: o.caps ?? true, weight: o.weight }),
        most = Math.min(1.1, (Math.atan(9 / Math.max(1, long)) * 180) / Math.PI),
        tilt = o.rot ?? ((hash(str + x + y) % 1000) / 1000 - 0.5) * 2 * most,
        a = (tilt * Math.PI) / 180,
        c = Math.cos(a),
        n = Math.sin(a),
        R = [c, n, -n, c, x - c * x + n * y, y - n * x - c * y]
      marks.push({ kind: 'text', text: str, x, y, size: size, align: o.align ?? 'left', weight: o.weight, caps: o.caps ?? true, ink: o.ink ?? INK, op: o.op ?? 1, matrix: mul(M(), R) })
    },
    // Several lines of lettering, wrapped to width.
    note(str, x, y, size, width, o = {}) {
      const lines = wrap(str, width, size, o),
        lead = o.lead ?? size * 1.18
      lines.forEach((l, i) => d.text(l, x, y + i * lead, size, o))
      return y + (lines.length - 1) * lead
    },
    measure,
    // Parallel strokes inside a closed outline, as a hand shades.
    hatch(poly, o = {}) {
      const ang = ((o.angle ?? 45) * Math.PI) / 180,
        gap = o.gap ?? 22,
        dx = Math.cos(ang),
        dy = Math.sin(ang)
      const xs = poly.map((p) => p[0]),
        ys = poly.map((p) => p[1]),
        cx = (Math.min(...xs) + Math.max(...xs)) / 2,
        cy = (Math.min(...ys) + Math.max(...ys)) / 2,
        reach = Math.hypot(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys))
      for (let s = -reach / 2; s <= reach / 2; s += gap) {
        const ox = cx - dy * s,
          oy = cy + dx * s
        for (const [p, q] of clipLine(poly, [ox - dx * reach, oy - dy * reach], [ox + dx * reach, oy + dy * reach])) {
          const L = Math.hypot(q[0] - p[0], q[1] - p[1])
          if (L < gap * 0.6) continue
          const trim = Math.min(L * 0.12, o.trim ?? 6)
          add(dense([[p[0] + dx * trim, p[1] + dy * trim], [q[0] - dx * trim, q[1] - dy * trim]]), false, { w: o.w ?? 4.5, ink: o.ink, op: o.op, loose: 0.6 })
        }
      }
    },
    // A tube or a bent rod: both its sides, and its ends when asked. Returns its middle line.
    tube(mid, width, o = {}) {
      const { mid: c, left, right } = sides(mid, width, o.w1 ?? width)
      if (o.fill) marks.push({ kind: 'line', pts: T(c), closed: false, ...pen({ ...o, w: width * 0.82, ink: o.fill, op: o.fillOp ?? 1 }), blunt: true, loose: 0.3 })
      add(left, false, o)
      add(right, false, o)
      if (o.ends) {
        add(dense([left[0], right[0]]), false, o)
        add(dense([left[left.length - 1], right[right.length - 1]]), false, o)
      }
      return c
    },
    // A flat wash of color under the ink.
    wash(pts, fill, op = 1) {
      marks.push({ kind: 'wash', pts: T(pts), fill, op })
    },
    // Draw in a frame of its own: moved to (x, y), scaled by s, turned by rot degrees.
    at(x, y, s, rot, fn) {
      stack.push(mul(M(), placed(x, y, s, rot)))
      fn()
      stack.pop()
    },
    mirror(cx, fn) {
      stack.push(mul(M(), [-1, 0, 0, 1, 2 * cx, 0]))
      fn()
      stack.pop()
    },
    // A speech balloon whose tail points at (tx, ty).
    balloon(x, y, w, h, tx, ty, o = {}) {
      const cx = x + w / 2,
        cy = y + h / 2,
        a = Math.atan2(ty - cy, tx - cx),
        rx = w / 2,
        ry = h / 2,
        gap = 0.22
      const pts = []
      for (let i = 0; i <= 40; i++) {
        const t = a + gap + ((Math.PI * 2 - 2 * gap) * i) / 40
        pts.push([cx + rx * Math.cos(t), cy + ry * Math.sin(t)])
      }
      add(dense([...pts, [tx, ty], pts[0]]), false, o)
    },
    // A thought cloud: bumps around an oval.
    cloud(cx, cy, rx, ry, o = {}) {
      const n = o.bumps ?? 11,
        pts = []
      for (let i = 0; i < n; i++) {
        const a0 = (Math.PI * 2 * i) / n,
          a1 = (Math.PI * 2 * (i + 1)) / n
        for (let k = 0; k <= 8; k++) {
          const t = a0 + ((a1 - a0) * k) / 8,
            bump = Math.sin((Math.PI * k) / 8) * (o.bump ?? 0.16)
          pts.push([cx + rx * (1 + bump) * Math.cos(t), cy + ry * (1 + bump) * Math.sin(t)])
        }
      }
      add(dense([...pts, pts[0]]), true, o)
    },
  }
  fn(d)
  return marks
}
