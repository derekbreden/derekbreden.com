// Week 12: Saturday 23 to Friday 29 May 2026. Saturday at 3 am "should" is swept out of the
// docs, and the working prototype's document goes into a git tag. Sunday Derek lays the machine
// out in four zones; the two screens become one knob screen, then the front gains a spout and a
// button. Press-fit pegs snap and are removed; a printed thimble fits each of its two parts but
// not both at once. Tuesday to Wednesday the drawings change pens four times. Friday at 4:18 am
// a 4 oz printed cup holds water. Derek's words are from that week's chats and sessions.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { knob, dot } from '../kit/cast.mjs'

const WATER = '#9fb8c4',
  CO2 = '#c0453a',
  INLET = '#4f7fb0'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 12', 100, 215, 130)
  d.text('May 23 – 29', 104, 300, 54)

  // Saturday 3 am: no "should".
  d.text('should', 690, 200, 64, { caps: false })
  d.poly([[680, 182], [910, 162]], { w: 8, ink: RED })
  d.text('could', 700, 290, 46, { caps: false })
  d.text('would', 880, 290, 46, { caps: false })
  d.text('“There is only “could” and “would”. There is no', 100, 420, 30, { caps: false })
  d.text('“should”. Should is for priests and pastors, not us.”', 100, 458, 30, { caps: false })
  d.text('– Sat, before 3:12 am', 100, 500, 26, { caps: false, ink: PENCIL })

  // The prototype works in the kitchen; its document retires to a tag.
  d.shape([[140, 640, 'c'], [380, 640, 'c'], [430, 690, 'c'], [380, 740, 'c'], [140, 740, 'c']], { w: 6 })
  d.oval(390, 690, 12, 12, { w: 4 })
  d.line([[402, 690], [460, 660], [500, 700], [540, 650]], { w: 3.5 })
  d.text('prototype', 260, 704, 36, { align: 'center', caps: false })
  d.text('it works in the kitchen: its doc', 560, 680, 28, { caps: false })
  d.text('and 8 photos go into a git tag', 560, 716, 28, { caps: false })

  // Sunday 4:16 pm: four zones.
  d.text('Sun 4:16 pm: four zones', 100, 880, 40, { caps: false })
  const Z = [180, 1050],
    w = 520,
    h = 440,
    ox = 150,
    oy = -110
  d.poly([[Z[0], Z[1] + 0], [Z[0] + w, Z[1]], [Z[0] + w, Z[1] + h], [Z[0], Z[1] + h]], { w: 7 }, true)
  d.poly([[Z[0], Z[1]], [Z[0] + ox, Z[1] + oy], [Z[0] + w + ox, Z[1] + oy], [Z[0] + w, Z[1]]], { w: 6 })
  d.poly([[Z[0] + w + ox, Z[1] + oy], [Z[0] + w + ox, Z[1] + h + oy], [Z[0] + w, Z[1] + h]], { w: 6 })
  d.poly([[Z[0] + w / 2, Z[1]], [Z[0] + w / 2, Z[1] + h]], { w: 4, dash: [14, 10] })
  d.poly([[Z[0], Z[1] + h / 2], [Z[0] + w, Z[1] + h / 2]], { w: 4, dash: [14, 10] })
  ;[
    ['A', 'foam shell', 0, 0],
    ['B', 'electronics', 1, 0],
    ['C', 'hopper, pumps', 0, 1],
    ['D', 'compressor', 1, 1],
  ].forEach(([k, t, cx, cy]) => {
    const x = Z[0] + w / 4 + (cx * w) / 2,
      y = Z[1] + h / 4 + (cy * h) / 2
    d.text(k, x, y + 4, 60, { align: 'center' })
    d.text(t, x, y + 54, 26, { align: 'center', caps: false })
  })
  d.text('269 × 280 × 280 mm, the first box', 180, 1550, 28, { caps: false, ink: PENCIL })

  // The front: two round screens and an air button become one knob screen, a spout, a button.
  d.text('Sun–Mon: the front', 100, 1620, 40, { caps: false })
  d.box(130, 1680, 300, 330, { w: 7, r: 12 })
  knob(d, 220, 1790, 0.5, null)
  dot(d, 340, 1790, 0.55, null)
  d.oval(280, 1900, 24, 24, { w: 5 })
  d.arrow([[470, 1840], [540, 1840]], { w: 6, head: 22 })
  d.box(580, 1680, 300, 330, { w: 7, r: 12 })
  knob(d, 730, 1790, 0.62, null)
  d.tube([[730, 1900], [742, 1934], [760, 1960]], 26, { w: 6, ends: true, fill: '#1d1814' })
  d.oval(830, 1960, 20, 20, { w: 5 })
  d.text('one knob screen,', 920, 1780, 28, { caps: false })
  d.text('a spout at 40°,', 920, 1818, 28, { caps: false })
  d.text('a button', 920, 1856, 28, { caps: false })
  d.box(886, 1740, 18, 60, { w: 4, ink: CO2 })
  d.text('CO2', 920, 1930, 26, { caps: false, ink: CO2 })

  // ---------------------------------------------------------------- right page
  // Saturday evening to Sunday night: pegs that snapped, and a thimble that fits one or the other.
  d.text('Sat–Sun: pegs, and a thimble', 1400, 215, 40, { caps: false })
  for (const [x, dia, broke] of [
    [1460, 4.0, true],
    [1580, 3.9, true],
    [1700, 0, false],
  ]) {
    d.box(x - 50, 400, 100, 40, { w: 6 })
    if (dia) {
      d.box(x - 12, 300, 24, 100, { w: 5 })
      for (let y = 310; y < 400; y += 14) d.poly([[x - 12, y], [x + 12, y]], { w: 2.5, ink: PENCIL })
      if (broke) d.poly([[x - 20, 350], [x - 4, 342], [x + 6, 354], [x + 20, 346]], { w: 5, ink: RED })
      d.text(`Ø${dia.toFixed(1)}`, x, 490, 26, { align: 'center' })
    } else d.text('none', x, 490, 26, { align: 'center', caps: false })
  }
  d.text('“The dowels snapped off easily as I', 1400, 570, 30, { caps: false })
  d.text('tried inserting the mounting plate', 1400, 608, 30, { caps: false })
  d.text('into the faucet shell bottom.”', 1400, 646, 30, { caps: false })
  // The thimble: on the tube, yes; in the bore, yes; both together, no.
  const thimble = (x, tube, bore, ok) => {
    if (bore) {
      d.poly([[x - 60, 300], [x - 60, 470]], { w: 6 })
      d.poly([[x + 60, 300], [x + 60, 470]], { w: 6 })
    }
    if (tube) d.box(x - 14, 260, 28, 230, { w: 4.5, ink: INLET })
    d.box(x - 30, 330, 60, 100, { w: 5, r: 8 })
    d.text(ok ? '' : '', x, 520, 26)
    if (ok) d.line([[x - 16, 530], [x - 4, 546], [x + 22, 510]], { w: 7 })
    else {
      d.poly([[x - 20, 510], [x + 20, 550]], { w: 6, ink: RED })
      d.poly([[x - 20, 550], [x + 20, 510]], { w: 6, ink: RED })
    }
  }
  thimble(2000, true, false, true)
  thimble(2170, false, true, true)
  thimble(2360, true, true, false)
  d.text('“but attempting both at the same', 1990, 610, 30, { caps: false })
  d.text('time? Nah, not happening.”', 1990, 648, 30, { caps: false })

  // Tuesday to Wednesday: the same box, drawn with four pens.
  d.text('Tue–Wed: one box, four pens', 1400, 800, 40, { caps: false })
  const cube = (x, y, o = {}) => {
    const s = 100,
      k = 46
    d.poly([[x, y], [x + s, y], [x + s, y + s], [x, y + s]], { w: 6, ...o }, true)
    d.poly([[x, y], [x + k, y - k], [x + s + k, y - k], [x + s, y]], { w: 6, ...o })
    d.poly([[x + s + k, y - k], [x + s + k, y + s - k], [x + s, y + s]], { w: 6, ...o })
  }
  cube(1440, 920)
  d.text('line art', 1500, 1090, 26, { align: 'center', caps: false })
  cube(1700, 920)
  d.poly([[1700, 1020], [1746, 974], [1846, 974]], { w: 3.5, dash: [10, 8], ink: PENCIL })
  d.poly([[1746, 974], [1746, 874]], { w: 3.5, dash: [10, 8], ink: PENCIL })
  d.text('hidden-line', 1760, 1090, 26, { align: 'center', caps: false })
  const stair = (x0, y0, x1, y1, n) => {
    const pts = []
    for (let i = 0; i <= n; i++) {
      const x = x0 + ((x1 - x0) * i) / n,
        y = y0 + ((y1 - y0) * i) / n
      pts.push([x, y], [x + (x1 - x0) / n, y])
    }
    d.poly(pts, { w: 5 })
  }
  d.box(1960, 920, 100, 100, { w: 5 })
  stair(1960, 920, 2006, 874, 5)
  stair(2060, 920, 2106, 874, 5)
  d.poly([[2006, 874], [2106, 874]], { w: 5 })
  d.poly([[2106, 874], [2106, 974], [2060, 1020]], { w: 5 })
  d.poly([[1940, 860], [2130, 1050]], { w: 6, ink: RED })
  d.text('three.js', 2030, 1090, 26, { align: 'center', caps: false })
  cube(2230, 920, { w: 8 })
  d.text('Blender', 2300, 1090, 26, { align: 'center', caps: false })

  // Monday night: what "residue" means to Derek.
  d.line([[1420, 1330], [2480, 1326]], { w: 6 })
  d.line([[1420, 1440], [2480, 1444]], { w: 6 })
  for (let x = 1470; x < 2460; x += 90) d.poly([[x, 1384], [x + 40, 1386]], { w: 5, ink: PENCIL })
  for (let i = 0; i < 9; i++) {
    const x = 1960 + i * 30
    d.poly([[x, 1414], [x + 12, 1392], [x + 24, 1414]], { w: 4.5 })
  }
  d.line([[1950, 1418], [2240, 1418]], { w: 5 })
  d.oval(2340, 1404, 36, 22, { w: 6 })
  d.oval(2340, 1404, 12, 8, { w: 4 })
  d.text('“Residue? That’s a backwards facing spike strip', 1400, 1520, 30, { caps: false })
  d.text('that stops us in our tracks. It deflates our', 1400, 1558, 30, { caps: false })
  d.text('tires entirely.” – Tue, about 3:30 am', 1400, 1596, 30, { caps: false })

  // Friday: the printed cup holds water.
  d.wash([[1490, 1800], [1630, 1800], [1620, 1950], [1500, 1950]], WATER, 0.55)
  d.line([[1480, 1720], [1500, 1960, 'c'], [1620, 1960, 'c'], [1640, 1720]], { w: 7 })
  d.oval(1560, 1720, 80, 14, { w: 5 })
  d.line([[1494, 1800], [1560, 1806], [1626, 1800]], { w: 4, ink: INLET })
  d.text('4 oz', 1560, 2010, 26, { align: 'center', caps: false })
  d.text('“Search far. Search wide. Spawn agents.”', 1720, 1760, 32, { caps: false })
  d.text('– Fri 12:47 am', 1720, 1800, 26, { caps: false, ink: PENCIL })
  d.text('“1st print is holding water.”', 1720, 1880, 40, { caps: false })
  d.text('– Fri 4:18 am', 1720, 1924, 26, { caps: false, ink: PENCIL })
})
