// Week 3: Saturday 21 to Friday 27 March 2026. Saturday closes out the app (Derek's commit at
// 10:28 am: "This is probably the worst possible way to fix the stats not showing up in iOS but
// it worked and I'm too tired of that agent to allow it to actually commit this awful thing it
// did"). Monday at 7 pm the hardware starts: one box, a pump cartridge, bags on a tilt. By
// Thursday every bought part has been measured with calipers; Friday picks CadQuery, and at
// 10:33 pm the commit reads "Derek attempting to clean it all out".
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { glass, agent, knob, dot } from '../kit/cast.mjs'

const SYRUP = '#d9a62e',
  BLUE = '#5b86b0'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 3', 100, 215, 130)
  d.text('Mar 21 – 27', 104, 300, 54)

  // Saturday's splash screen: three frames of the bubbles rising.
  d.text('Sat: a splash screen,', 640, 196, 40, { caps: false })
  d.text('bubbles rising', 640, 248, 40, { caps: false })
  const frames = [
    [[-0.3, 0.2, 0.07], [0.25, 0.45, 0.06], [-0.05, 0.7, 0.05], [0.3, 0.88, 0.04]],
    [[-0.3, 0.42, 0.07], [0.25, 0.67, 0.06], [-0.05, 0.92, 0.05], [0.2, 0.14, 0.04]],
    [[-0.3, 0.64, 0.07], [0.25, 0.89, 0.06], [-0.1, 0.18, 0.05], [0.25, 0.38, 0.04]],
  ]
  frames.forEach((b, i) => {
    glass(d, 720 + i * 190, 470, 140, { bubbles: b, fill: 0.78, wash: SYRUP, washOp: 0.35 })
    if (i < 2) d.arrow([[790 + i * 190, 420], [840 + i * 190, 420]], { w: 4, head: 16 })
  })

  // The stats fix that worked.
  d.box(160, 600, 250, 430, { w: 8, r: 34 })
  d.box(178, 640, 214, 340, { w: 4, r: 10 })
  d.poly([[200, 940], [200, 700, 'c'], [200, 940, 'c'], [370, 940]], { w: 4 })
  ;[0.5, 0.3, 0.8, 0.6, 0.9].forEach((h, i) => d.box(214 + i * 30, 940 - h * 190, 20, h * 190, { w: 4, loose: 2.5 }))
  for (const [x0, y0, x1, y1] of [
    [128, 720, 446, 890],
    [134, 900, 440, 742],
  ]) {
    const a = Math.atan2(y1 - y0, x1 - x0),
      nx = -Math.sin(a) * 22,
      ny = Math.cos(a) * 22
    const strip = [[x0 + nx, y0 + ny], [x1 + nx, y1 + ny], [x1 - nx, y1 - ny], [x0 - nx, y0 - ny]]
    d.wash(strip, '#c9bfae', 0.7)
    d.poly(strip, { w: 4 }, true)
  }
  agent(d, 560, 790, 1, 'happy', {
    arms: [
      [[-30, 54], [-58, 40], [-70, 14]],
      [[30, 54], [56, 70], [62, 96]],
    ],
  })
  d.oval(486, 780, 46, 46, { w: 7 })
  d.oval(486, 780, 18, 18, { w: 5 })
  d.line([[504, 822], [470, 860], [440, 880]], { w: 5 })
  d.text('“probably the worst', 700, 700, 42, { caps: false })
  d.text('possible way to fix', 700, 754, 42, { caps: false })
  d.text('the stats … but it', 700, 808, 42, { caps: false })
  d.text('worked”', 700, 862, 42, { caps: false })
  d.text('– the commit, Sat 10:28 am', 700, 926, 34, { caps: false, ink: PENCIL })

  // Monday 7 pm: the hardware starts, as one box.
  d.text('Mon: the hardware begins', 100, 1150, 50, { caps: false })
  const F = [200, 1400],
    Wd = 560,
    Ht = 560,
    dx = 170,
    dy = -140
  d.poly([[F[0], F[1]], [F[0] + Wd, F[1]], [F[0] + Wd, F[1] + Ht], [F[0], F[1] + Ht]], { w: 8 }, true)
  d.poly([[F[0], F[1]], [F[0] + dx, F[1] + dy], [F[0] + Wd + dx, F[1] + dy], [F[0] + Wd, F[1]]], { w: 7 })
  d.poly([[F[0] + Wd + dx, F[1] + dy], [F[0] + Wd + dx, F[1] + Ht + dy], [F[0] + Wd, F[1] + Ht]], { w: 7 })
  d.hatch([[F[0] + Wd, F[1]], [F[0] + Wd + dx, F[1] + dy], [F[0] + Wd + dx, F[1] + Ht + dy], [F[0] + Wd, F[1] + Ht]], { angle: 75, gap: 26, w: 3.5 })
  // Inside, seen through the front: two bags lying on a tilt, the valves behind the cartridge.
  for (const y0 of [1480, 1580]) d.line([[250, y0 + 70], [420, y0 + 10], [640, y0 - 60], [690, y0 - 40], [660, y0 + 10], [440, y0 + 80], [270, y0 + 110]], { w: 4.5, dash: [18, 12] })
  for (let i = 0; i < 10; i++) d.box(248 + i * 47, 1700, 30, 36, { w: 3.5, dash: [10, 8] })
  // Its front: the two round screens and the air button, and the cartridge sliding out below.
  knob(d, 300, 1470, 0.42, null)
  dot(d, 300, 1580, 0.5, null)
  d.oval(300, 1650, 18, 18, { w: 5 })
  d.box(250, 1800, 460, 130, { w: 6, r: 6 })
  d.poly([[250, 1800], [180, 1858], [180, 1988], [640, 1988], [710, 1930]], { w: 7 })
  d.poly([[180, 1988], [250, 1930]], { w: 4 })
  d.box(360, 1900, 90, 40, { w: 5, r: 8 })
  d.arrow([[760, 1970], [720, 2004], [660, 2030]], { w: 5, head: 22 })
  // A funnel on top for pouring flavor in.
  d.poly([[380, 1356], [400, 1300], [470, 1300], [490, 1356]], { w: 6 })
  d.oval(435, 1296, 38, 9, { w: 5 })
  d.text('funnel', 530, 1236, 36, { caps: false })
  d.text('bags,', 980, 1450, 36, { caps: false })
  d.text('tilted ~20°', 980, 1496, 36, { caps: false })
  d.arrow([[970, 1470], [880, 1490], [700, 1520]], { w: 4.5, head: 20 })
  d.text('10 valves', 980, 1720, 36, { caps: false })
  d.arrow([[970, 1712], [880, 1716], [740, 1718]], { w: 4.5, head: 20 })
  d.text('pump', 980, 1890, 36, { caps: false })
  d.text('cartridge', 980, 1936, 36, { caps: false })
  d.text('screens', 70, 1360, 34, { caps: false })
  d.arrow([[130, 1372], [176, 1420], [244, 1452]], { w: 4.5, head: 18 })

  // ---------------------------------------------------------------- right page
  d.text('Wed night: the calipers come out', 1400, 215, 46, { caps: false })
  // Calipers across the pump, end to end.
  const y0 = 330
  d.box(1420, y0, 1080, 56, { w: 7, r: 6 })
  for (let x = 1520; x < 2460; x += 20) d.poly([[x, y0 + 56], [x, y0 + 56 - (x % 100 === 20 ? 24 : 14)]], { w: 3 })
  d.poly([[1440, y0], [1440, y0 - 60], [1470, y0 - 60], [1480, y0]], { w: 6 })
  d.poly([[1440, y0 + 56], [1440, 640], [1484, 640, 'c'], [1494, y0 + 56]], { w: 7 })
  const J = 2196
  d.box(J - 170, y0 - 40, 300, 150, { w: 7, r: 14 })
  d.box(J - 140, y0 - 16, 190, 70, { w: 5, r: 6 })
  d.text('115.48', J - 45, y0 + 38, 50, { align: 'center' })
  d.text('mm', J + 66, y0 + 38, 28, { caps: false })
  d.oval(J + 90, y0 + 82, 16, 16, { w: 5 })
  d.poly([[J - 30, y0 + 110], [J - 20, 640, 'c'], [J + 20, 640, 'c'], [J + 10, y0 + 110]], { w: 7 })
  // The pump: its head with three rollers, its motor.
  d.box(1494, 430, 230, 196, { w: 7, r: 20 })
  d.oval(1610, 528, 62, 62, { w: 5 })
  for (const a of [90, 210, 330]) {
    const t = (a * Math.PI) / 180
    d.oval(1610 + 34 * Math.cos(t), 528 + 34 * Math.sin(t), 11, 11, { w: 4 })
  }
  d.box(1724, 466, 420, 124, { w: 7, r: 22 })
  d.hatch([[1730, 560], [2138, 560], [2138, 584], [1730, 584]], { angle: 90, gap: 14, w: 3.2 })
  d.box(2144, 500, 30, 56, { w: 5, r: 4 })
  d.text('the pump, end to end', 1494, 700, 38, { caps: false })

  // Everything else too: the quick-connect union and the valve.
  d.tube([[1460, 860], [1640, 860]], 62, { w: 6, ends: true })
  for (const x of [1460, 1640]) {
    d.wash([[x - 18, 832], [x + 18, 832], [x + 18, 888], [x - 18, 888]], BLUE, 0.55)
    d.box(x - 18, 832, 36, 56, { w: 5, r: 4 })
  }
  d.line([[1440, 960], [1660, 960]], { w: 4 })
  d.poly([[1440, 945], [1440, 975]], { w: 4 })
  d.poly([[1660, 945], [1660, 975]], { w: 4 })
  d.text('41.80', 1550, 1010, 38, { align: 'center' })
  d.box(1830, 780, 150, 110, { w: 6, r: 8 })
  d.box(1856, 890, 98, 72, { w: 6 })
  for (let y = 900; y < 960; y += 14) d.poly([[1862, y], [1948, y + 6]], { w: 3 })
  d.tube([[1780, 926], [1856, 926]], 30, { w: 5 })
  d.tube([[1954, 926], [2030, 926]], 30, { w: 5 })
  d.line([[2060, 780], [2060, 962]], { w: 4 })
  d.poly([[2045, 780], [2075, 780]], { w: 4 })
  d.poly([[2045, 962], [2075, 962]], { w: 4 })
  d.text('56.00', 2082, 886, 38, { caps: false })
  d.text('every part', 2250, 840, 36, { caps: false })
  d.text('photographed,', 2250, 884, 36, { caps: false })
  d.text('measured', 2250, 928, 36, { caps: false })

  // An engineering drawing whose labels land on one another.
  d.box(1460, 1150, 260, 190, { w: 6 })
  for (const [x, y] of [
    [1520, 1210],
    [1660, 1210],
    [1520, 1290],
    [1660, 1290],
  ])
    d.oval(x, y, 18, 18, { w: 4.5 })
  d.box(1790, 1150, 50, 190, { w: 6 })
  d.box(1460, 1090, 260, 40, { w: 6 })
  d.line([[1460, 1380], [1720, 1380]], { w: 3.5 })
  d.text('55', 1590, 1420, 34, { align: 'center' })
  d.text('Ø6.75', 1560, 1262, 30, { caps: false })
  d.text('28', 1590, 1258, 34)
  d.text('43', 1600, 1270, 34)
  d.text('R2', 1578, 1246, 30)
  d.oval(1610, 1256, 86, 52, { w: 6, ink: RED })
  d.text('18 label collisions', 1880, 1230, 42, { caps: false, ink: RED })
  d.text('Thu 2:40 am:', 1880, 1300, 38, { caps: false })
  d.text('a checker for that', 1880, 1350, 38, { caps: false })

  // Friday morning: one CAD library.
  d.box(1460, 1500, 280, 110, { w: 6, r: 10 })
  d.text('build123d', 1600, 1572, 42, { align: 'center', caps: false })
  d.poly([[1470, 1600], [1730, 1510]], { w: 5, ink: RED })
  d.box(1820, 1500, 280, 110, { w: 6, r: 10 })
  d.text('CadQuery', 1960, 1572, 42, { align: 'center', caps: false })
  d.line([[2130, 1550], [2152, 1580], [2210, 1490]], { w: 9 })
  d.text('Fri 9 am', 2240, 1566, 36, { caps: false })

  // Friday night: a pipeline of steps, and an eraser.
  const steps = ['0', '1', '2a', '2b', '3', '4a', '4b', '5', '6']
  steps.forEach((t, i) => {
    const x = 1450 + i * 92,
      y = 1880 - i * 26
    d.box(x, y - 50, 74, 62, { w: 5, r: 8, op: i > 5 ? 0.35 : 1 })
    d.text(t, x + 37, y - 6, 34, { align: 'center', op: i > 5 ? 0.35 : 1 })
  })
  d.at(2280, 1660, 1, -24, () => {
    d.box(-90, -40, 180, 80, { w: 7, r: 12 })
    d.wash([[-88, -38], [-20, -38], [-20, 38], [-88, 38]], '#c96f62', 0.5)
    d.poly([[-20, -40], [-20, 40]], { w: 5 })
  })
  for (const [x, y] of [
    [2120, 1790],
    [2150, 1800],
    [2100, 1812],
    [2170, 1820],
  ])
    d.oval(x, y, 5, 4, { w: 4 })
  d.text('“Derek attempting to', 1460, 1960, 40, { caps: false })
  d.text('clean it all out”', 1460, 2012, 40, { caps: false })
  d.text('– the commit, Fri 10:33 pm', 1790, 2012, 34, { caps: false, ink: PENCIL })
})
