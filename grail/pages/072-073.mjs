// Week 36: Saturday 7 to Friday 13 November 2026. Saturday morning Derek asks for a full rewrite,
// and by Friday night 12 Python files are left beside 675 in Rust. A relay is puttied and spun
// for the scanner while his dictation mishears it. The white filament keeps stopping until it is
// dried. A fourth kind of support comes out whole. Wednesday a camera shows the faucet tip moved
// before its supports gave way. Friday a faucet with a sloped underside fits best of anything yet.
// Derek's words are from that week's sessions.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'

const COPPER = '#b0602e',
  PUTTY = '#bdb6aa',
  FLUID = '#4f7fb0',
  CO2 = '#c0453a',
  DARK = '#2a2622',
  BLUE = '#3d7bff',
  LIGHT = '#ece6da'

const ring = (cx, cy, rx, ry, n = 36) => Array.from({ length: n + 1 }, (_, i) => [cx + rx * Math.cos((i / n) * Math.PI * 2), cy + ry * Math.sin((i / n) * Math.PI * 2)])

export default spread((d) => {
  // A small roof on its supports, its peak at (x, y).
  const roof = (x, y) => d.poly([[x - 40, y + 40], [x, y], [x + 40, y + 40]], { w: 5 })
  // A support comb lying on its side, or standing under a roof.
  const comb = (x, y, standing) => {
    d.poly([[x - 36, y], [x + 36, y]], { w: 4 })
    for (let k = -2; k <= 2; k++) d.poly(standing ? [[x + k * 14, y], [x + k * 14, y - 30]] : [[x + k * 14, y], [x + k * 14 + 8, y - 12]], { w: 3 })
  }

  // ---------------------------------------------------------------- left page
  d.text('wk 36', 100, 215, 130)
  d.text('Nov 7 – 13', 104, 300, 54)
  d.text('“I putty and spray and frame the shots, and you', 560, 160, 26, { caps: false })
  d.text('operate the machine and create the digital model”', 560, 196, 26, { caps: false })
  d.text('– Thu 7:01 pm', 560, 232, 22, { caps: false, ink: PENCIL })

  // Saturday: "Full rewrite now". Files in the repository each Friday night.
  d.text('Sat 10:29 am: “Full rewrite now”', 100, 420, 40, { caps: false })
  const fridays = [
    ['Oct 30', 1121, 0],
    ['Nov 6', 944, 583],
    ['Nov 13', 12, 675],
  ]
  const base = 790,
    k = 0.26
  d.poly([[120, base], [860, base]], { w: 5 })
  fridays.forEach(([day, py, rs], i) => {
    const gx = 230 + i * 250
    d.box(gx - 78, base - py * k, 70, py * k, { w: 5 })
    d.text(py.toLocaleString('en-US'), gx - 43, base - py * k - 12, 22, { align: 'center', caps: false })
    if (rs) {
      d.wash([[gx + 8, base - rs * k], [gx + 78, base - rs * k], [gx + 78, base], [gx + 8, base]], COPPER, 0.55)
      d.box(gx + 8, base - rs * k, 70, rs * k, { w: 5, ink: COPPER })
    }
    d.text(String(rs), gx + 43, base - rs * k - 12, 22, { align: 'center', caps: false, ink: COPPER })
    d.text(day, gx, base + 40, 22, { align: 'center', caps: false, ink: PENCIL })
  })
  d.text('Python', 920, 560, 26, { caps: false })
  d.text('Rust', 920, 600, 26, { caps: false, ink: COPPER })
  d.text('files, each', 920, 660, 22, { caps: false, ink: PENCIL })
  d.text('Friday night', 920, 690, 22, { caps: false, ink: PENCIL })
  d.text('the manifold stayed C++: 84.3 s against 121.5 in Rust', 100, 880, 22, { caps: false, ink: PENCIL })

  // Sunday: a relay puttied and spun for the scanner; the dictation mishears its name.
  d.text('Sun 12:34 pm: a relay for the scanner', 100, 990, 40, { caps: false })
  d.arc(300, 1230, 160, 32, 0, 180, { w: 6 })
  d.arc(300, 1230, 160, 32, 180, 244, { w: 6 })
  d.arc(300, 1230, 160, 32, 296, 360, { w: 6 })
  d.poly([[140, 1230], [140, 1258]], { w: 6 })
  d.poly([[460, 1230], [460, 1258]], { w: 6 })
  d.arc(300, 1258, 160, 32, 0, 180, { w: 6 })
  d.wash([[232, 1162], [368, 1162], [368, 1228], [232, 1228]], PUTTY, 0.7)
  d.box(230, 1160, 140, 70, { w: 5, r: 4 })
  d.wash([[252, 1092], [318, 1092], [318, 1158], [252, 1158]], PUTTY, 0.8)
  d.box(250, 1090, 70, 70, { w: 5, r: 4 })
  d.box(330, 1176, 32, 40, { w: 4 })
  d.arc(300, 1270, 200, 46, 50, 130, { w: 4 })
  d.text('a Teyleten relay', 560, 1110, 26, { caps: false })
  d.text('putty, spray, turntable', 560, 1146, 22, { caps: false, ink: PENCIL })
  d.text('“All right, the tailored tennis is putty, and spray, and foam, and rotating…”', 100, 1340, 24, { caps: false })
  d.text('– dictated, 12:34 pm', 100, 1374, 22, { caps: false, ink: PENCIL })
  d.text('“Your transcription of my voice was not great.” – 12:37 pm', 100, 1420, 26, { caps: false })

  // Saturday to Monday: the white filament keeps stopping in the same place.
  d.text('Sat–Mon: the white keeps stopping', 100, 1530, 40, { caps: false })
  d.oval(200, 1680, 76, 76, { w: 6 })
  d.oval(200, 1680, 26, 26, { w: 5 })
  d.line([[276, 1670], [340, 1650], [400, 1660]], { w: 3 })
  d.box(430, 1610, 150, 110, { w: 6, r: 10 })
  d.text('24', 470, 1680, 32, { align: 'center', caps: false, ink: PENCIL })
  d.poly([[448, 1668], [492, 1656]], { w: 4, ink: RED })
  d.text('12', 540, 1680, 32, { align: 'center', caps: false })
  d.text('humidity, percent', 505, 1756, 20, { align: 'center', caps: false, ink: PENCIL })
  for (const [i, word, fill, ink] of [
    [0, 'TAP', null, undefined],
    [1, 'CO2', CO2, LIGHT],
    [2, 'SODA', FLUID, LIGHT],
    [3, 'FLAVOR', DARK, LIGHT],
  ]) {
    const x = 640 + i * 140
    if (fill) d.wash([[x, 1640], [x + 120, 1640], [x + 120, 1700], [x, 1700]], fill, 0.85)
    d.box(x, 1640, 120, 60, { w: 4.5, r: 8 })
    d.text(word, x + 60, 1680, 24, { align: 'center', ink })
  }
  d.text('the chips came out Monday', 880, 1756, 20, { align: 'center', caps: false, ink: PENCIL })
  d.text('it stopped at the same spot three times; the spools were dried again', 100, 1850, 22, { caps: false, ink: PENCIL })
  d.text('and the right nozzle raised 0.05 mm', 100, 1882, 22, { caps: false, ink: PENCIL })

  // ---------------------------------------------------------------- right page
  // Monday: three supports fall off on their own; the fourth comes out whole.
  d.text('Mon: supports A, B, C, and D', 1400, 215, 40, { caps: false })
  ;['A', 'B', 'C'].forEach((c, i) => {
    const x = 1480 + i * 150
    roof(x, 300)
    comb(x + 10, 420, false)
    d.text(c, x, 470, 24, { align: 'center' })
  })
  roof(2000, 300)
  comb(2000, 372, true)
  d.arrow([[2060, 330], [2060, 410]], { w: 4, head: 12 })
  d.text('D', 2000, 470, 24, { align: 'center' })
  d.text('fell off on their own', 1630, 516, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('came out whole', 2000, 516, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('gaps: D 0.24, E 0.12, F 0.06 mm', 2140, 380, 22, { caps: false, ink: PENCIL })
  d.text('“Color me shocked. Those all came off clean.” – Mon 9:42 pm', 1400, 590, 28, { caps: false })

  // Wednesday: frame by frame, the tip moved before the supports lifted.
  d.text('Wed: the tip moved first', 1400, 700, 40, { caps: false })
  ;[
    ['181.2 s', 6, 0, false],
    ['182.6 s', 20, 10, false],
    ['188.2 s', 0, 0, true],
  ].forEach(([t, tilt, lift, down], i) => {
    const x = 1440 + i * 350,
      y = 760
    d.box(x, y, 300, 250, { w: 4, r: 6 })
    d.poly([[x + 20, y + 220], [x + 280, y + 220]], { w: 5 })
    if (!down) {
      d.at(x + 150, y + 220 - lift, 1, tilt, () => {
        d.poly([[0, 0], [0, -60]], { w: 4 })
        d.poly([[0, -40], [-24, -70]], { w: 3.5 })
        d.poly([[0, -40], [24, -70]], { w: 3.5 })
        d.tube([[0, -70], [0, -150], [14, -180]], 30, { w: 5 })
      })
    } else {
      d.poly([[x + 70, y + 216], [x + 120, y + 190]], { w: 4 })
      d.tube([[x + 130, y + 204], [x + 220, y + 204], [x + 248, y + 192]], 30, { w: 5 })
    }
    d.text(t, x + 150, y + 290, 22, { align: 'center', caps: false, ink: PENCIL })
  })
  d.text('“Nope I was wrong, the print moves first” – Wed 11:24 pm', 1400, 1130, 28, { caps: false })
  d.text('filmed at 1 frame a second, played back 30 times as fast', 1400, 1170, 22, { caps: false, ink: PENCIL })

  // Monday: the status light, lit.
  d.box(1440, 1260, 220, 130, { w: 6, r: 10 })
  d.wash(ring(1510, 1325, 18, 18), BLUE, 0.9)
  d.oval(1510, 1325, 18, 18, { w: 4 })
  for (let n = 0; n < 10; n++) {
    const a = (n / 10) * Math.PI * 2
    d.poly([[1510 + 26 * Math.cos(a), 1325 + 26 * Math.sin(a)], [1510 + 44 * Math.cos(a), 1325 + 44 * Math.sin(a)]], { w: 3, ink: BLUE, op: 0.7 })
  }
  d.text('ON', 1600, 1340, 36, { align: 'center' })
  d.text('“LED lights it well. Photos', 1700, 1310, 28, { caps: false })
  d.text('don’t do it justice.” – Mon 8:19 pm', 1700, 1348, 28, { caps: false })

  // Friday: a sloped underside, and the best fit yet.
  d.text('Fri: the best fit yet', 1400, 1500, 40, { caps: false })
  d.box(1440, 1840, 130, 30, { w: 6, r: 6 })
  d.tube([[1500, 1840], [1500, 1660], [1520, 1612], [1570, 1590], [1620, 1600]], 46, { w: 6 })
  d.poly([[1610, 1560], [1780, 1560], [1780, 1610], [1700, 1650], [1610, 1650]], { w: 7 }, true)
  d.box(1640, 1570, 110, 34, { w: 4, r: 6 })
  d.shape([[1840, 1640, 'c'], [1812, 1608], [1816, 1584], [1832, 1578], [1840, 1592, 'c'], [1848, 1578], [1864, 1584], [1868, 1608]], { w: 5, ink: RED })
  d.text('a sloped underside', 1700, 1700, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('“that is the best fit that we’ve', 1920, 1590, 26, { caps: false })
  d.text('had of anything ever. It’s', 1920, 1626, 26, { caps: false })
  d.text('amazing. I love it.” – Fri 10:14 pm', 1920, 1662, 26, { caps: false })
  for (let n = 0; n < 6; n++) d.oval(2000 + (n % 3) * 40, 1780 + Math.floor(n / 3) * 40, 10, 10, { w: 4 })
  d.box(1972, 1752, 136, 96, { w: 5, r: 8 })
  d.text('the WAGO pockets, Fri 2:52 am:', 2140, 1780, 22, { caps: false, ink: PENCIL })
  d.text('“We got a melty blob.” …', 2140, 1814, 24, { caps: false })
  d.text('“call it fitted close enough', 2140, 1848, 24, { caps: false })
  d.text('and good enough.”', 2140, 1882, 24, { caps: false })
})
