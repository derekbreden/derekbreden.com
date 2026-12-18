// Week 28: Saturday 12 to Friday 18 September 2026. Just after midnight Saturday a capacitor is
// found where a resistor belongs, and the welding turntable turns. Sunday to Tuesday the agents
// get to start print jobs themselves, and a plate of sixteen roofs settles the support gap. The
// machine gets a faucet-and-drop mark, and the guide's glass goes from yellow to cola with ice.
// All week the funnel mold fails to print. Friday only two of six faucet covers snap on, and unit
// 0001 gets an address. Derek's words are from that week's sessions.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { agent, printer, glass } from '../kit/cast.mjs'

const COBALT = '#1749D1',
  NAVY = '#10319C',
  ICE = '#DCE6FF',
  ORANGE = '#FF9152',
  COLA = '#5b2c17',
  LIGHT = '#ece6da'

// Points around an ellipse, for washes.
const ring = (cx, cy, rx, ry, a0 = 0, a1 = 360, n = 36) =>
  Array.from({ length: n + 1 }, (_, i) => {
    const t = ((a0 + ((a1 - a0) * i) / n) * Math.PI) / 180
    return [cx + rx * Math.cos(t), cy + ry * Math.sin(t)]
  })

// The faucet mark: an arch on a foot, its spout over a drop. (cx, cy) is the arch's middle.
const mark = (cx, cy, s) => [
  ...ring(cx, cy, 130 * s, 130 * s, 180, 360),
  [cx + 130 * s, cy + 50 * s],
  [cx + 70 * s, cy + 50 * s],
  ...ring(cx, cy, 70 * s, 70 * s, 360, 180),
  [cx - 70 * s, cy + 180 * s],
  [cx - 40 * s, cy + 180 * s],
  [cx - 40 * s, cy + 220 * s],
  [cx - 160 * s, cy + 220 * s],
  [cx - 160 * s, cy + 180 * s],
  [cx - 130 * s, cy + 180 * s],
]

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 28', 100, 215, 130)
  d.text('Sep 12 – 18', 104, 300, 54)

  // Saturday 12:53 am: the pedal's pull-up resistor was a capacitor.
  d.text('Sat 12:53 am: a cap where a resistor goes', 100, 420, 40, { caps: false })
  d.box(150, 500, 90, 150, { w: 6, r: 12 })
  d.wash([[214, 504], [236, 504], [236, 646], [214, 646]], '#1d1814', 0.35)
  d.text('4.7', 190, 548, 28, { align: 'center', caps: false })
  d.poly([[175, 650], [175, 712]], { w: 4 })
  d.poly([[215, 650], [215, 700]], { w: 4 })
  d.poly([[120, 480], [270, 730]], { w: 6, ink: RED })
  d.poly([[270, 480], [120, 730]], { w: 6, ink: RED })
  d.arrow([[300, 600], [380, 600]], { w: 5, head: 16 })
  d.poly([[400, 600], [460, 600]], { w: 4 })
  for (const [x, c] of [
    [490, '#e07a2e'],
    [520, '#e07a2e'],
    [550, RED],
    [596, '#b8962e'],
  ])
    d.wash([[x, 578], [x + 14, 578], [x + 14, 622], [x, 622]], c, 0.85)
  d.box(460, 576, 170, 48, { w: 6, r: 22 })
  d.poly([[630, 600], [690, 600]], { w: 4 })
  d.text('3.3', 545, 670, 28, { align: 'center', caps: false })
  d.oval(840, 600, 72, 72, { w: 7 })
  d.oval(840, 600, 16, 16, { w: 5 })
  d.arc(840, 600, 100, 100, 200, 250, { w: 4 })
  d.arc(840, 600, 100, 100, 20, 70, { w: 4 })
  d.text('the motor moves', 840, 730, 24, { align: 'center', caps: false, ink: PENCIL })
  d.text('“I had a cap instead of a resistor. … I found a 3.3 resistor.', 100, 820, 28, { caps: false })
  d.text('Motor moves on pedal press now.” – Sat 12:53 am', 100, 856, 28, { caps: false })
  d.text('“It works a treat.” – Tue 10:47 pm', 100, 912, 28, { caps: false })
  d.text('1.235 rpm, 48.6 s a turn, 8.0 mm/s at the weld', 100, 960, 24, { caps: false, ink: PENCIL })

  // Sunday to Tuesday: the agents start their own prints.
  d.text('Sun–Tue: the agents get the printers', 100, 1060, 40, { caps: false })
  printer(d, 290, 1400, 0.55)
  printer(d, 560, 1400, 0.55)
  d.text('H2C', 290, 1446, 24, { align: 'center' })
  d.text('Mark2', 560, 1446, 24, { align: 'center', caps: false })
  agent(d, 830, 1250, 0.8, 'happy', {
    arms: [
      [[-30, 54], [-110, 100], [-200, 160]],
      [[30, 54], [48, 80], [52, 106]],
    ],
  })
  // Sixteen roofs: half at each support gap.
  for (const [y, ok] of [
    [1540, false],
    [1630, true],
  ]) {
    d.text(ok ? '0.48 mm gap' : '0.24 mm gap', 100, y + 4, 24, { caps: false })
    for (let i = 0; i < 8; i++) {
      const x = 300 + i * 60
      d.poly([[x - 22, y], [x, y - 28], [x + 22, y]], { w: 5 })
      for (const sx of [-12, 0, 12]) d.poly([[x + sx, y + 4], [x + sx, y + 22]], { w: 2.5, op: 0.6 })
      if (ok) d.line([[x - 10, y + 36], [x - 2, y + 46], [x + 14, y + 28]], { w: 5 })
      else {
        d.poly([[x - 10, y + 28], [x + 10, y + 46]], { w: 4, ink: RED })
        d.poly([[x + 10, y + 28], [x - 10, y + 46]], { w: 4, ink: RED })
      }
    }
  }
  d.text('0 of 8 came off clean', 800, 1560, 24, { caps: false })
  d.text('8 of 8', 800, 1650, 24, { caps: false })

  // All week: the funnel mold, four tries.
  d.text('Mon–Fri: the funnel mold, again', 100, 1770, 40, { caps: false })
  ;[
    ['supports fell', 0.25],
    ['stopped at 374', 0.55],
    ['stopped at 375', 0.55],
    ['flow 0.88, printing', 0.7],
  ].forEach(([label, f], i) => {
    const x = 120 + i * 240,
      top = 1810,
      h = 110
    d.box(x, top, 180, h, { w: 3, dash: [8, 7], ink: PENCIL })
    d.box(x, top + h * (1 - f), 180, h * f, { w: 5 })
    if (i === 0)
      for (const [a, b] of [
        [[x + 120, top + h], [x + 150, top + h - 46]],
        [[x + 140, top + h], [x + 182, top + h - 30]],
        [[x + 60, top + h], [x + 30, top + h - 40]],
      ])
        d.poly([a, b], { w: 4 })
    if (i === 1 || i === 2) d.line([[x - 6, top + h * 0.45], [x + 60, top + h * 0.43], [x + 186, top + h * 0.46]], { w: 6, ink: RED })
    if (i === 3) d.text('?', x + 90, top + 20, 36, { align: 'center', caps: false })
    d.text(label, x + 90, 1960, 22, { align: 'center', caps: false })
  })
  d.text('“Oh my goodness, we’re using high flow? Maybe that is the problem ...”', 100, 2016, 24, { caps: false })
  d.text('– Thu 12:02 am', 100, 2050, 22, { caps: false, ink: PENCIL })

  // ---------------------------------------------------------------- right page
  // Tuesday: a faucet and a drop, in four colors.
  d.text('Tue: a faucet and a drop', 1400, 215, 40, { caps: false })
  const arch = mark(1600, 420, 1)
  d.wash(arch, COBALT, 0.85)
  d.poly(arch, { w: 4, ink: NAVY }, true)
  d.wash(ring(1700, 530, 34, 34), ORANGE, 0.9)
  d.oval(1700, 530, 34, 34, { w: 4, ink: ORANGE })
  d.oval(1700, 610, 16, 16, { w: 3.5, ink: ORANGE, op: 0.5 })
  d.oval(1700, 660, 9, 9, { w: 3, ink: ORANGE, op: 0.3 })
  d.text('falls in 1.6 s, 16 frames', 1740, 650, 22, { caps: false, ink: PENCIL })
  ;[
    ['cobalt', COBALT],
    ['navy', NAVY],
    ['ice', ICE],
    ['orange', ORANGE],
  ].forEach(([name, c], i) => {
    const x = 1900 + i * 140
    d.wash([[x, 300], [x + 100, 300], [x + 100, 380], [x, 380]], c, 0.9)
    d.box(x, 300, 100, 80, { w: 4, r: 6 })
    d.text(name, x + 50, 420, 24, { align: 'center', caps: false })
    d.text(c, x + 50, 454, 20, { align: 'center', caps: false, ink: PENCIL })
  })
  d.text('“Falling drop looks good.” – Tue 12:28 pm', 1900, 560, 28, { caps: false })

  // Saturday to Tuesday: the glass in the install guide.
  d.text('Sat to Tue: the glass in the guide', 1400, 770, 40, { caps: false })
  glass(d, 1520, 1050, 190, { wash: '#e8d78c', washOp: 0.8 })
  d.arrow([[1620, 970], [1690, 970]], { w: 5, head: 16 })
  glass(d, 1800, 1050, 190, { wash: COLA, washOp: 0.8 })
  d.arrow([[1900, 970], [1970, 970]], { w: 5, head: 16 })
  glass(d, 2080, 1050, 190, { wash: COLA, washOp: 0.8, bubbles: [] })
  for (const [x, y, r] of [
    [2058, 924, 18],
    [2100, 944, -12],
    [2070, 976, 30],
  ])
    d.at(x, y, 1, r, () => {
      d.wash([[-17, -17], [17, -17], [17, 17], [-17, 17]], ICE, 0.95)
      d.box(-17, -17, 34, 34, { w: 4, r: 5 })
    })
  d.text('“It looks like yellow milk. Maybe try a cola color?” – Sat 10:52 pm', 1400, 1120, 24, { caps: false })
  d.text('“We need some ice in that glass.” – Tue 9:04 pm', 1400, 1160, 24, { caps: false })

  // Friday: six trial covers for the faucet's screen; two snap on.
  d.text('Fri: six covers, two snap on', 1400, 1270, 40, { caps: false })
  'ABCDEF'.split('').forEach((c, i) => {
    const x = 1420 + i * 170
    d.box(x, 1310, 100, 76, { w: 5, r: 26 })
    d.text(c, x + 50, 1362, 32, { align: 'center' })
    if (i < 2) d.line([[x + 32, 1420], [x + 44, 1436], [x + 70, 1404]], { w: 6 })
    else {
      d.poly([[x + 36, 1404], [x + 64, 1434]], { w: 5, ink: RED })
      d.poly([[x + 64, 1404], [x + 36, 1434]], { w: 5, ink: RED })
    }
  })
  d.text('“Alright, only A/B were able to be snapped into place at all.” – Fri 12:29 pm', 1400, 1500, 26, { caps: false })
  d.text('the white faucet: “Came out great” – Fri 9:12 pm', 1400, 1546, 26, { caps: false })

  // Friday night: the nameplate's code points at a page for unit 0001.
  d.text('Fri: unit 0001 gets an address', 1400, 1670, 40, { caps: false })
  const px = 1440,
    py = 1716,
    pw = 470,
    ph = 171
  d.wash([[px, py], [px + pw, py], [px + pw, py + ph], [px, py + ph]], '#2a2622', 0.92)
  d.box(px, py, pw, ph, { w: 6, r: 14 })
  const small = mark(px + 84, py + 66, 0.4)
  d.wash(small, LIGHT, 0.95)
  d.poly(small, { w: 3, ink: LIGHT }, true)
  d.wash(ring(px + 124, py + 110, 13, 13), LIGHT, 0.95)
  d.oval(px + 124, py + 110, 13, 13, { w: 3, ink: LIGHT })
  for (const [k, word] of ['HOME', 'SODA', 'MACHINE'].entries()) d.text(word, px + 160, py + 52 + k * 42, 30, { ink: LIGHT })
  const qx = px + 326,
    qy = py + 22,
    m = 6
  let seed = 7
  for (let r = 0; r < 21; r++)
    for (let c = 0; c < 21; c++) {
      const finder = (r < 8 && c < 8) || (r < 8 && c > 12) || (r > 12 && c < 8)
      if (finder) continue
      seed = (seed * 1103515245 + 12345) % 2147483648
      if (seed % 100 < 46) d.wash([[qx + c * m, qy + r * m], [qx + c * m + m, qy + r * m], [qx + c * m + m, qy + r * m + m], [qx + c * m, qy + r * m + m]], LIGHT, 0.95)
    }
  for (const [fx, fy] of [
    [qx, qy],
    [qx + 14 * m, qy],
    [qx, qy + 14 * m],
  ]) {
    d.box(fx, fy, 7 * m, 7 * m, { w: 5, ink: LIGHT })
    d.wash([[fx + 2 * m, fy + 2 * m], [fx + 5 * m, fy + 2 * m], [fx + 5 * m, fy + 5 * m], [fx + 2 * m, fy + 5 * m]], LIGHT, 0.95)
  }
  d.text('“Perfect. Make it so.”', 1950, 1770, 32, { caps: false })
  d.text('– Fri 11:44 pm', 1950, 1810, 24, { caps: false, ink: PENCIL })
  d.text('HTTPS://HOSM.US/0001', 1950, 1866, 24)
  d.text('and the sparge stone is out: a water jet, a 1/16 in hole in a 2 mm cap', 1400, 1966, 24, { caps: false, ink: PENCIL })
})
