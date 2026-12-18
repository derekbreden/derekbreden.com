// Things drawn more than once: hands, glasses, little people. Each takes the spread's pen (d)
// and draws in a frame of its own, so it can be moved, turned and sized.

// A hand pointing left, its fingertip at (x, y); the arm comes in from the right.
export function pointing(d, x, y, s = 1, rot = 0, o = {}) {
  d.at(x, y, s, rot, () => {
    const w = o.w ?? 8
    // The index finger, then the back of the hand and the thumb over it.
    d.line([[120, -17], [60, -16], [12, -15], [-2, -8], [-4, 3], [6, 13], [40, 15], [112, 17]], { w })
    d.line([[118, -18], [150, -34], [200, -42], [262, -40], [300, -38]], { w })
    d.line([[150, -33], [118, -46], [88, -50], [76, -41], [92, -30], [138, -21]], { w })
    // Three fingers curled under, then the wrist.
    d.line([[110, 17], [104, 36], [120, 46], [140, 42]], { w: w * 0.9 })
    d.line([[138, 42], [136, 58], [154, 68], [176, 62]], { w: w * 0.9 })
    d.line([[174, 62], [176, 78], [198, 84], [218, 74], [232, 62], [262, 60], [300, 58]], { w: w * 0.9 })
    d.line([[300, -50], [304, 6], [300, 70]], { w: w * 0.9 })
    d.line([[300, -50], [380, -52]], { w: w * 0.9 })
    d.line([[300, 70], [380, 72]], { w: w * 0.9 })
  })
}

// A glass of soda: bubbles under a fill line. (x, y) is the middle of its base.
export function glass(d, x, y, h = 160, o = {}) {
  const top = h * 0.36,
    base = h * 0.29,
    fill = o.fill ?? 0.72
  d.line([[x - top, y - h], [x - base, y, 'c'], [x + base, y, 'c'], [x + top, y - h]], { w: o.w ?? 7 })
  d.oval(x, y - h, top, top * 0.13, { w: (o.w ?? 7) * 0.7 })
  const fy = y - h * fill,
    fw = base + (top - base) * fill
  d.line([[x - fw + 6, fy], [x, fy + 4], [x + fw - 6, fy]], { w: (o.w ?? 7) * 0.6 })
  if (o.wash) d.wash([[x - fw + 4, fy + 2], [x + fw - 4, fy + 2], [x + base - 4, y - 4], [x - base + 4, y - 4]], o.wash, o.washOp ?? 0.5)
  const bubbles = o.bubbles ?? [
    [-0.4, 0.25, 0.06],
    [0.15, 0.42, 0.05],
    [-0.1, 0.62, 0.045],
    [0.35, 0.7, 0.04],
    [-0.3, 0.85, 0.035],
    [0.12, 0.88, 0.03],
  ]
  for (const [bx, by, br] of bubbles) d.oval(x + bx * base * 1.6, y - h * by * fill, h * br, h * br, { w: 4.5 })
}

// Two eyes and a mouth, centred on (x, y). mood: happy, calm, worried, dizzy, shout, sleepy.
export function face(d, x, y, s = 1, mood = 'happy', o = {}) {
  const w = o.w ?? 7,
    gap = 20 * s,
    ey = y - 8 * s
  if (mood === 'dizzy')
    for (const ex of [x - gap, x + gap]) d.line([[ex + 6 * s, ey], [ex, ey - 7 * s], [ex - 7 * s, ey], [ex, ey + 8 * s], [ex + 9 * s, ey + 1 * s], [ex + 2 * s, ey - 10 * s]], { w: w * 0.6 })
  else if (mood === 'sleepy') for (const ex of [x - gap, x + gap]) d.arc(ex, ey - 2 * s, 8 * s, 6 * s, 20, 160, { w: w * 0.7 })
  else for (const ex of [x - gap, x + gap]) d.oval(ex, ey, 4.5 * s, 5.5 * s, { w: 9 * s, loose: 0.2 })
  if (mood === 'worried') {
    d.line([[x - gap - 10 * s, ey - 16 * s], [x - gap + 6 * s, ey - 20 * s]], { w: w * 0.6 })
    d.line([[x + gap - 6 * s, ey - 20 * s], [x + gap + 10 * s, ey - 16 * s]], { w: w * 0.6 })
  }
  const my = y + 14 * s
  if (mood === 'happy') d.arc(x, my - 8 * s, 16 * s, 12 * s, 20, 160, { w: w * 0.8 })
  else if (mood === 'calm') d.arc(x, my - 6 * s, 9 * s, 6 * s, 20, 160, { w: w * 0.7 })
  else if (mood === 'shout') d.oval(x, my + 2 * s, 8 * s, 10 * s, { w: w * 0.7 })
  else d.line([[x - 14 * s, my + 2 * s], [x - 5 * s, my - 3 * s], [x + 4 * s, my + 3 * s], [x + 14 * s, my - 2 * s]], { w: w * 0.7 })
}

// An arm from the shoulder through the elbow to a small round hand.
export function arm(d, pts, o = {}) {
  d.line(pts, { w: o.w ?? 6 })
  const [hx, hy] = pts[pts.length - 1]
  d.oval(hx, hy, o.hand ?? 9, o.hand ?? 9, { w: 5 })
}
// A leg ending in a foot that points the way the figure faces.
export function leg(d, pts, o = {}) {
  d.line(pts, { w: o.w ?? 6 })
  const [fx, fy] = pts[pts.length - 1],
    toe = o.toe ?? 16
  d.poly([[fx - Math.sign(toe) * 4, fy], [fx + toe, fy]], { w: (o.w ?? 6) * 1.1 })
}

// The phone. (x, y) is its middle.
export function phone(d, x, y, s = 1, mood = 'happy') {
  d.box(x - 62 * s, y - 112 * s, 124 * s, 224 * s, { w: 7, r: 20 * s })
  d.box(x - 50 * s, y - 92 * s, 100 * s, 172 * s, { w: 4, r: 8 * s })
  d.poly([[x - 12 * s, y + 96 * s], [x + 12 * s, y + 96 * s]], { w: 4 })
  if (mood) face(d, x, y - 10 * s, s, mood)
}
// The knob screen (the ESP32-S3 round display): a round face in a knurled ring.
export function knob(d, x, y, s = 1, mood = 'happy') {
  d.oval(x, y, 80 * s, 80 * s, { w: 7 })
  for (let i = 0; i < 30; i++) {
    const a = (i / 30) * Math.PI * 2
    d.poly([[x + 80 * s * Math.cos(a), y + 80 * s * Math.sin(a)], [x + 92 * s * Math.cos(a), y + 92 * s * Math.sin(a)]], { w: 3.5 })
  }
  d.oval(x, y, 60 * s, 60 * s, { w: 4.5 })
  if (mood) face(d, x, y, s, mood)
}
// The ESP32 board, walking on its pins. (x, y) is the middle of the board.
export function esp(d, x, y, s = 1, mood = 'happy', o = {}) {
  const w = 110 * s,
    h = 60 * s
  d.box(x - w, y - h, 2 * w, 2 * h, { w: 7, r: 6 * s })
  d.box(x - w * 0.55, y - h * 0.7, w * 0.9, h * 0.9, { w: 4, r: 4 * s })
  for (let i = 0; i < 9; i++) d.poly([[x - w + (i + 1) * (2 * w) / 10, y - h], [x - w + (i + 1) * (2 * w) / 10, y - h - 10 * s]], { w: 3 })
  if (mood) face(d, x + w * 0.45, y - 4 * s, s * 0.9, mood)
  const run = o.run ?? 0
  for (const [k, dx] of [
    [0, -0.55],
    [1, 0.55],
  ]) {
    const sw = (k ? 1 : -1) * run * 26 * s
    leg(d, [[x + dx * w, y + h], [x + dx * w + sw * 0.6, y + h + 28 * s], [x + dx * w + sw, y + h + 56 * s]], { toe: 16 * s })
  }
}
// The little round flavor screen (the RP2040 display).
export function dot(d, x, y, s = 1, mood = 'happy') {
  d.oval(x, y, 58 * s, 58 * s, { w: 7 })
  d.oval(x, y, 44 * s, 44 * s, { w: 4.5 })
  if (mood) face(d, x, y, s * 0.75, mood)
}
// A flavor's logo on a card: a swirl in a little frame.
export function logo(d, x, y, s = 1) {
  d.box(x - 24 * s, y - 24 * s, 48 * s, 48 * s, { w: 5, r: 4 * s })
  d.line([[x - 10 * s, y + 8 * s], [x - 12 * s, y - 6 * s], [x, y - 12 * s], [x + 11 * s, y - 4 * s], [x + 6 * s, y + 8 * s], [x - 4 * s, y + 4 * s]], { w: 4 })
}

// An agent: a boxy head with an antenna on a small body. (x, y) is the middle of the head.
// arms are two lists of points from the shoulders, in the figure's own units; props go in
// the hands afterwards.
export function agent(d, x, y, s = 1, mood = 'happy', o = {}) {
  d.at(x, y, s, o.rot ?? 0, () => {
    if (o.hat === 'mortarboard') {
      d.poly([[-52, -48], [0, -64], [52, -48], [0, -32]], { w: 6 }, true)
      d.poly([[-26, -40], [-26, -30]], { w: 5 })
      d.poly([[26, -40], [26, -30]], { w: 5 })
      d.line([[0, -48], [30, -44], [40, -20]], { w: 4 })
      d.oval(40, -14, 5, 7, { w: 4 })
    } else {
      d.line([[0, -32], [2, -48], [6, -58]], { w: 5 })
      d.oval(7, -64, 7, 7, { w: 5 })
    }
    d.box(-40, -32, 80, 66, { w: 7, r: 16 })
    face(d, 0, 2, 0.8, mood)
    d.poly([[0, 34], [0, 42]], { w: 5 })
    d.box(-30, 42, 60, 70, { w: 7, r: 12 })
    const [la, ra] = o.arms ?? [
      [[-30, 54], [-48, 80], [-52, 106]],
      [[30, 54], [48, 80], [52, 106]],
    ]
    arm(d, la, { hand: 8 })
    arm(d, ra, { hand: 8 })
    leg(d, [[-14, 112], [-16, 132], [-18, 152]], { toe: -16 })
    leg(d, [[14, 112], [16, 132], [18, 152]], { toe: 16 })
    if (o.tie) d.shape([[0, 44, 'c'], [-7, 58, 'c'], [0, 86, 'c'], [7, 58, 'c']], { w: 4 })
  })
}

// A Logo turtle facing right, its middle at (x, y): it draws where it walks.
export function turtle(d, x, y, s = 1, rot = 0) {
  d.at(x, y, s, rot, () => {
    d.line([[-54, 4, 'c'], [-46, -22], [-20, -42], [10, -44], [38, -28], [54, 4, 'c']], { w: 7 })
    d.poly([[-54, 4], [54, 4]], { w: 6 })
    d.shape([[-14, -30, 'c'], [14, -30, 'c'], [24, -14, 'c'], [14, 0, 'c'], [-14, 0, 'c'], [-24, -14, 'c']], { w: 4.5 })
    for (const [a, b] of [
      [[-14, -30], [-24, -40]],
      [[14, -30], [22, -40]],
      [[24, -14], [44, -18]],
      [[-24, -14], [-44, -16]],
    ])
      d.poly([a, b], { w: 4 })
    d.line([[52, -4], [62, -10], [70, -12]], { w: 6 })
    d.oval(80, -14, 15, 13, { w: 6 })
    d.oval(85, -18, 3, 3, { w: 5 })
    for (const lx of [-34, 30]) d.oval(lx, 14, 11, 8, { w: 5 })
    d.poly([[-54, 0], [-68, 6], [-54, 8]], { w: 4.5 })
  })
}
// Scissors, open, their pivot at (x, y), pointing along rot degrees.
export function scissors(d, x, y, s = 1, rot = 0) {
  d.at(x, y, s, rot, () => {
    d.shape([[0, 6, 'c'], [60, -6], [160, -44, 'c'], [70, -24], [0, -10, 'c']], { w: 6 })
    d.shape([[0, -6, 'c'], [60, 6], [160, 44, 'c'], [70, 24], [0, 10, 'c']], { w: 6 })
    d.oval(0, 0, 7, 7, { w: 5 })
    d.line([[-4, -8], [-30, -26], [-50, -40]], { w: 7 })
    d.line([[-4, 8], [-30, 26], [-50, 40]], { w: 7 })
    d.oval(-80, -54, 32, 22, { w: 7 })
    d.oval(-80, 54, 32, 22, { w: 7 })
  })
}

// An enclosed 3D printer with its filament box on top. (x, y) is the middle of its base.
// o.part draws what sits on the bed, given the bed's middle; o.face gives it a face.
export function printer(d, x, y, s = 1, o = {}) {
  d.at(x, y, s, 0, () => {
    d.box(-200, -400, 400, 400, { w: 8, r: 20 })
    d.box(-172, -366, 344, 290, { w: 5, r: 10 })
    for (const [a, b] of [
      [[-140, -330], [-100, -370]],
      [[-128, -300], [-70, -358]],
    ])
      d.poly([a, b], { w: 3, op: 0.6 })
    d.poly([[-160, -300], [160, -300]], { w: 5 })
    const hx = o.head ?? 10
    d.box(hx - 34, -322, 68, 56, { w: 6, r: 8 })
    d.poly([[hx - 8, -266], [hx, -250], [hx + 8, -266]], { w: 5 })
    d.line([[-150, -112], [0, -114], [150, -112]], { w: 9 })
    if (o.part) o.part(0, -118)
    d.poly([[-200, -66], [200, -66]], { w: 5 })
    d.box(104, -56, 70, 40, { w: 5, r: 5 })
    if (o.spools !== false) {
      d.box(-180, -476, 360, 76, { w: 7, r: 12 })
      for (let i = 0; i < 4; i++) d.oval(-126 + i * 84, -438, 26, 26, { w: 4.5 })
    }
    d.poly([[-170, 0], [-170, 14]], { w: 7 })
    d.poly([[170, 0], [170, 14]], { w: 7 })
  })
}

// A hand pinching something small between thumb and finger, the pinch at (x, y); the hand
// reaches in from the right. Turn it with rot.
export function pinch(d, x, y, s = 1, rot = 0) {
  d.at(x, y, s, rot, () => {
    // Index finger over the top, its tip rounding down onto the thing held.
    d.line([[104, -22], [80, -31], [42, -34], [12, -27], [3, -17], [12, -8], [44, -11], [74, -7], [94, 3]], { w: 7 })
    // Thumb under it, tip up.
    d.line([[92, 46], [68, 28], [40, 15], [14, 9], [4, 17], [10, 27], [38, 37], [66, 51], [86, 70]], { w: 7 })
    // The other fingers curled into the palm between them.
    d.line([[94, 3], [114, 7], [120, 22], [108, 31], [122, 40], [124, 55], [106, 62]], { w: 6 })
    // Back of the hand and the heel of the palm, to the wrist.
    d.line([[104, -22], [146, -8], [182, 20], [204, 56]], { w: 7 })
    d.line([[86, 70], [118, 92], [156, 102], [186, 106]], { w: 7 })
    d.line([[204, 56], [214, 84], [198, 110]], { w: 6 })
    d.line([[214, 84], [260, 98]], { w: 6 })
    d.line([[198, 110], [244, 128]], { w: 6 })
  })
}
