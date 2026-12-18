// Week 17: Saturday 27 June to Friday 3 July 2026, the week of the circuit board. Saturday at
// 3:03 am the first board, still built of plug-in modules, is ordered, after Derek's last fix at
// 2:17. By Sunday the modules are bare chips and every part has a catalog number. Monday the
// layers go four, six, eight, six. Wednesday the router makes vias the fab can't drill, and Derek
// asks for it to be taught rather than patched. Thursday he counts vias by hand. Friday the back
// wall gets its seven ports. His words are from his commits and his "Hack vs Teach" session.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'

const BOARD = '#5f8f5a',
  COPPER = '#b0602e',
  SYRUP = '#d9a62e'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 17', 100, 215, 130)
  d.text('Jun 27 – Jul 3', 104, 300, 54)

  // Saturday 3:03 am: the first board, modules and all, with a soda-glass logo.
  d.text('Sat 3:03 am: the first board goes to fab', 100, 430, 38, { caps: false })
  d.box(130, 480, 520, 400, { w: 7, r: 10 })
  d.wash([[136, 486], [644, 486], [644, 874], [136, 874]], BOARD, 0.18)
  d.box(170, 520, 200, 140, { w: 5, r: 6 })
  d.text('ESP32', 270, 600, 30, { align: 'center' })
  d.box(400, 520, 210, 100, { w: 5, r: 6 })
  d.box(400, 640, 100, 80, { w: 5, r: 6 })
  d.box(520, 640, 90, 80, { w: 5, r: 6 })
  d.box(170, 690, 200, 70, { w: 5, r: 6 })
  // The glass logo above the nameplate.
  d.line([[420, 760], [426, 830, 'c'], [462, 830, 'c'], [468, 760]], { w: 4 })
  d.line([[424, 784], [444, 780], [466, 786]], { w: 3 })
  d.oval(440, 806, 5, 5, { w: 3 })
  d.oval(452, 796, 4, 4, { w: 3 })
  d.box(170, 840, 260, 26, { w: 3.5 })
  d.text('HOME SODA MACHINE', 300, 860, 18, { align: 'center' })
  d.text('+', 600, 860, 40, { align: 'center', ink: RED })
  d.oval(600, 848, 26, 26, { w: 4, ink: RED })
  d.text('“Remove dirty plus” – his commit, 2:17 am', 100, 940, 30, { caps: false })
  d.text('ten boards', 690, 560, 30, { caps: false })

  // Saturday to Sunday: plug-in modules become bare chips.
  d.text('Sat–Sun: modules out, bare chips in', 100, 1080, 38, { caps: false })
  d.box(130, 1130, 330, 240, { w: 6, r: 8 })
  d.box(150, 1150, 140, 100, { w: 5 })
  d.box(310, 1150, 130, 70, { w: 5 })
  d.box(150, 1270, 290, 80, { w: 5 })
  d.arrow([[490, 1250], [560, 1250]], { w: 6, head: 22 })
  d.box(600, 1130, 330, 240, { w: 6, r: 8 })
  for (const [x, y, w, h] of [
    [630, 1160, 70, 50],
    [740, 1170, 30, 30],
    [800, 1160, 40, 30],
    [870, 1180, 30, 40],
    [640, 1260, 40, 40],
    [720, 1280, 30, 20],
    [790, 1260, 50, 60],
  ])
    d.box(x, y, w, h, { w: 4.5 })
  d.text('Sun 10:44 pm: one board left', 600, 1420, 28, { caps: false, ink: PENCIL })

  // Every part gets a catalog number.
  d.text('every part gets a catalog number', 100, 1560, 38, { caps: false })
  const steps = [
    [9, 33],
    [16, 33],
    [27, 33],
    [34, 36],
    [37, 39],
    [44, 44],
    [77, 77],
  ]
  steps.forEach(([a, b], i) => {
    const x = 130 + i * 150,
      h = (a / b) * 280
    d.box(x, 1940 - 280, 90, 280, { w: 4, ink: PENCIL })
    d.box(x, 1940 - h, 90, h, { w: 5 })
    d.hatch([[x, 1940 - h], [x + 90, 1940 - h], [x + 90, 1940], [x, 1940]], { angle: 60, gap: 14, w: 3 })
    d.text(`${a}/${b}`, x + 45, 1990, 26, { align: 'center' })
  })
  d.text('Fri', 1075, 2030, 24, { align: 'center', caps: false, ink: PENCIL })

  // ---------------------------------------------------------------- right page
  // Monday: four layers, six, eight, six.
  d.text('Mon: layers 4, 6, 8, 6', 1400, 215, 42, { caps: false })
  ;[4, 6, 8, 6].forEach((n, i) => {
    const x = 1440 + i * 250
    for (let k = 0; k < n; k++) {
      d.box(x, 470 - k * 26, 180, 14, { w: 3.5 })
      d.wash([[x + 2, 472 - k * 26], [x + 178, 472 - k * 26], [x + 178, 482 - k * 26], [x + 2, 482 - k * 26]], COPPER, 0.4)
    }
    d.text(String(n), x + 90, 540, 34, { align: 'center' })
    if (i < 3) d.arrow([[x + 196, 420], [x + 236, 420]], { w: 4, head: 14 })
  })

  // Wednesday: a via must go all the way through.
  d.text('Wed: drill all the way through', 1400, 680, 40, { caps: false })
  for (const x0 of [1440, 1820]) for (let k = 0; k < 6; k++) d.box(x0, 740 + k * 40, 300, 16, { w: 3.5 })
  d.box(1570, 740, 30, 100, { w: 5, ink: RED })
  d.poly([[1530, 720], [1640, 880]], { w: 6, ink: RED })
  d.poly([[1530, 880], [1640, 720]], { w: 6, ink: RED })
  d.text('blind', 1590, 990, 28, { align: 'center', caps: false, ink: RED })
  d.box(1955, 740, 30, 216, { w: 5 })
  d.line([[2010, 860], [2030, 884], [2070, 830]], { w: 8 })
  d.text('through', 1970, 990, 28, { align: 'center', caps: false })
  d.text('“And I read “plumb the board layerCount”', 1400, 1080, 30, { caps: false })
  d.text('and I went “what?!?!?!!” …”', 1400, 1118, 30, { caps: false })
  d.text('“… it is only the code of tscircuit itself that can', 1400, 1170, 30, { caps: false })
  d.text('tell what the agent could have done.” – Wed night', 1400, 1208, 30, { caps: false })

  // Thursday: counting vias by hand against the fab's clearance floor.
  d.text('Thu: counting vias by hand', 1400, 1340, 40, { caps: false })
  const vias = [
    [112, ''],
    [164, 'USB-C'],
    [151, ''],
    [147, 'his'],
    [143, 'his'],
    [145, 'his'],
  ]
  const vx = (i) => 1470 + i * 150,
    vy = (n) => 1640 - (n - 100) * 3.2
  d.poly(vias.map(([n], i) => [vx(i), vy(n)]), { w: 5 })
  vias.forEach(([n, who], i) => {
    d.oval(vx(i), vy(n), who === 'his' ? 22 : 8, who === 'his' ? 22 : 8, { w: who === 'his' ? 5 : 6, ink: who === 'his' ? RED : undefined })
    d.text(String(n), vx(i), vy(n) - 34, 26, { align: 'center' })
    if (who === 'USB-C') d.text(who, vx(i), vy(n) - 66, 22, { align: 'center' })
  })
  d.text('“Micro adjustments to 147 vias but still unfortunately', 1400, 1740, 28, { caps: false })
  d.text('0.115 clearance floor” – Thu 3:10 pm', 1400, 1776, 28, { caps: false })

  // Friday: the back wall's seven ports, spaced to the real nuts.
  d.box(1440, 1850, 520, 170, { w: 6, r: 8 })
  for (let i = 0; i < 7; i++) d.oval(1500 + i * 68, 1935, 22, 22, { w: 5 })
  d.text('Fri: 7 ports, spaced to the', 2000, 1920, 28, { caps: false })
  d.text('real 22.86 mm nuts', 2000, 1958, 28, { caps: false })
  d.text('sessions he named: Failure to blame · Just keep going · Hack vs Teach · Forking correctly', 1400, 2068, 22, { caps: false, ink: PENCIL })
})
