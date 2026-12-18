// Week 7: Saturday 18 to Friday 24 April 2026, plastic to steel. Saturday at 12:38 am an ice
// maker is opened for its refrigeration loop. A printed 1.5 L sphere tank is tried Monday to
// Wednesday and its printed thread weeps. Derek's first welds come midweek; his words are from
// the Chief of Staff chat that week. Five tanks are designed; Friday 8:09 pm plan A is locked:
// a plain 5" stainless tube between 1/4" plates, a sparge stone, a float on a rod and reed
// switches outside. At 10:15 pm Derek moves the rest to plan B.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'

const COPPER = '#b0602e',
  WATER = '#9fb8c4',
  STRAW = '#d9b45a',
  BLUE = '#6f86b8'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 7', 100, 215, 130)
  d.text('Apr 18 – 24', 104, 300, 54)
  d.text('plastic', 650, 210, 50, { caps: false })
  d.arrow([[830, 194], [920, 194]], { w: 6, head: 24 })
  d.text('steel', 944, 210, 50, { caps: false })

  // Saturday 12:38 am: an ice maker's refrigeration loop, traced.
  d.text('Sat 12:38 am: an ice maker, opened', 100, 420, 40, { caps: false })
  // Compressor.
  d.shape([[180, 860, 'c'], [180, 720], [210, 680], [260, 668], [310, 680], [340, 720], [340, 860, 'c']], { w: 7 })
  d.poly([[180, 860], [340, 860]], { w: 7 })
  d.text('compressor', 260, 910, 28, { align: 'center', caps: false })
  // Condenser: a serpentine with fins.
  const serp = []
  for (let i = 0; i <= 8; i++) serp.push([200 + i * 40, i % 2 ? 560 : 500])
  d.poly(serp, { w: 6, ink: COPPER })
  for (let x = 196; x <= 528; x += 12) d.poly([[x, 486], [x, 574]], { w: 2.5, ink: PENCIL })
  d.text('condenser', 360, 470, 28, { align: 'center', caps: false })
  // Drier, capillary, evaporator fingers.
  d.box(620, 516, 70, 30, { w: 6, r: 14 })
  d.text('drier', 655, 590, 28, { align: 'center', caps: false })
  const cap = []
  for (let a = 0; a <= 360 * 4; a += 12) {
    const t = (a * Math.PI) / 180
    cap.push([800 + a / 22 + 26 * Math.cos(t), 540 + 26 * Math.sin(t)])
  }
  d.poly(cap, { w: 2.5, ink: COPPER })
  d.text('capillary,', 790, 610, 28, { caps: false })
  d.text('hair-thin', 790, 646, 28, { caps: false })
  for (let i = 0; i < 4; i++) d.poly([[900 + i * 52, 740], [900 + i * 52, 820, 'c'], [926 + i * 52, 820, 'c'], [926 + i * 52, 740]], { w: 6, ink: COPPER })
  d.poly([[890, 740], [1102, 740]], { w: 6, ink: COPPER })
  d.text('evaporator:', 900, 880, 28, { caps: false })
  d.text('8 cubes / 6 min', 900, 916, 28, { caps: false })
  // The loop.
  d.arrow([[260, 664], [256, 600], [210, 576]], { w: 5, head: 18 })
  d.arrow([[540, 530], [610, 530]], { w: 5, head: 18 })
  d.arrow([[692, 530], [770, 532]], { w: 5, head: 18 })
  d.arrow([[900, 590], [970, 650], [1000, 722]], { w: 5, head: 18 })
  d.arrow([[880, 780], [600, 790], [350, 780]], { w: 5, head: 18 })
  // The hot-gas bypass valve: to be deleted.
  d.poly([[560, 700], [620, 740], [620, 700], [560, 740]], { w: 5 }, true)
  d.poly([[540, 680], [640, 760]], { w: 6, ink: RED })
  d.poly([[540, 760], [640, 680]], { w: 6, ink: RED })
  d.text('bypass valve: delete', 380, 660, 28, { caps: false, ink: RED })

  // Monday to Wednesday: a printed tank, and spheres to test it.
  d.text('Mon–Wed: a printed tank, 1.5 L', 100, 1040, 40, { caps: false })
  const spheres = [
    [170, 40],
    [290, 50],
    [430, 60],
    [610, 80],
  ]
  for (const [x, dia] of spheres) {
    d.oval(x, 1400 - dia, dia, dia, { w: 6 })
    d.arc(x, 1400 - dia, dia * 0.9, dia * 0.28, 0, 180, { w: 3, ink: PENCIL })
    d.text(`Ø${dia}`, x, 1450, 28, { align: 'center' })
  }
  d.oval(920, 1248, 152, 152, { w: 8 })
  d.arc(920, 1248, 140, 42, 0, 180, { w: 3.5, ink: PENCIL })
  d.box(902, 1066, 36, 34, { w: 5 })
  for (const y of [1072, 1080, 1088]) d.poly([[902, y], [938, y + 4]], { w: 3 })
  d.shape([[952, 1104], [960, 1124], [952, 1134], [944, 1124]], { w: 4, ink: BLUE })
  d.shape([[966, 1150], [972, 1166], [966, 1174], [960, 1166]], { w: 4, ink: BLUE })
  d.text('Ø152', 920, 1450, 28, { align: 'center' })
  d.text('its printed thread', 1010, 1030, 30, { caps: false })
  d.text('wept by 5 psi', 1010, 1068, 30, { caps: false, ink: RED })

  // Midweek: the first welds.
  d.text('Wed: the first welds', 100, 1560, 40, { caps: false })
  const strip = [[140, 1830], [300, 1800], [460, 1760], [620, 1770], [760, 1810]]
  d.wash([[300, 1776], [460, 1736], [620, 1746], [620, 1790], [460, 1782], [300, 1822]], STRAW, 0.45)
  d.wash([[380, 1756], [540, 1742], [540, 1768], [380, 1784]], BLUE, 0.35)
  d.line(strip, { w: 7 })
  d.line(strip.map(([x, y]) => [x, y + 60]), { w: 7 })
  d.poly([[140, 1830], [140, 1890]], { w: 6 })
  d.poly([[760, 1810], [760, 1870]], { w: 6 })
  for (let x = 220; x < 700; x += 22) d.arc(x, 1800 - (x > 300 && x < 640 ? 34 : 14), 12, 9, 200, 340, { w: 3.5 })
  // The handheld torch.
  d.at(700, 1640, 1, 20, () => {
    d.box(-110, -26, 170, 52, { w: 7, r: 12 })
    d.poly([[60, -10], [110, -6], [110, 6], [60, 10]], { w: 6 }, true)
    d.line([[-110, 0], [-160, 20], [-210, 70]], { w: 6 })
    d.poly([[-40, 26], [-30, 60], [-10, 60], [-10, 26]], { w: 5 })
  })
  for (const a of [200, 230, 260, 290, 320]) {
    const t = (a * Math.PI) / 180
    d.poly([[810 + 18 * Math.cos(t), 1716 + 18 * Math.sin(t)], [810 + 46 * Math.cos(t), 1716 + 46 * Math.sin(t)]], { w: 3.5, ink: RED })
  }
  d.text('“the thin 304 stainless', 830, 1880, 34, { caps: false })
  d.text('warps aggressively', 830, 1924, 34, { caps: false })
  d.text('under heat”', 830, 1968, 34, { caps: false })

  // ---------------------------------------------------------------- right page
  d.text('Mon–Fri: five tanks, one plan A', 1400, 215, 44, { caps: false })
  const tanks = [
    ['sphere', 1460],
    ['pressed', 1680],
    ['squashed', 1900],
    ['milled', 2120],
    ['plain tube', 2360],
  ]
  tanks.forEach(([name, x], i) => {
    const y = 380
    if (i === 0) {
      d.oval(x, y, 70, 70, { w: 6 })
      d.box(x - 12, y - 88, 24, 20, { w: 4 })
    }
    if (i === 1) {
      d.line([[x - 8, y - 80], [x - 60, y - 70], [x - 76, y], [x - 60, y + 70], [x - 8, y + 80]], { w: 6 })
      d.poly([[x - 8, y - 80], [x - 8, y + 80]], { w: 6 })
      d.line([[x + 8, y - 80], [x + 60, y - 70], [x + 76, y], [x + 60, y + 70], [x + 8, y + 80]], { w: 6 })
      d.poly([[x + 8, y - 80], [x + 8, y + 80]], { w: 6 })
    }
    if (i === 2) {
      d.box(x - 80, y - 70, 160, 140, { w: 6, r: 50 })
      d.oval(x, y - 70, 80, 16, { w: 4 })
    }
    if (i === 3) {
      d.poly([[x - 66, y - 20], [x - 66, y + 76], [x + 66, y + 76], [x + 66, y - 20]], { w: 6 })
      d.arc(x, y - 20, 66, 56, 180, 360, { w: 6 })
      d.poly([[x - 74, y - 20], [x + 74, y - 20]], { w: 5 })
    }
    if (i === 4) {
      d.box(x - 60, y - 70, 120, 150, { w: 6 })
      d.box(x - 72, y - 84, 144, 16, { w: 5 })
      d.box(x - 72, y + 80, 144, 16, { w: 5 })
      d.line([[x + 92, y - 6], [x + 110, y + 18], [x + 150, y - 40]], { w: 9 })
    } else {
      d.poly([[x - 70, y - 70], [x + 70, y + 70]], { w: 5, ink: RED, op: 0.85 })
      d.poly([[x - 70, y + 70], [x + 70, y - 70]], { w: 5, ink: RED, op: 0.85 })
    }
    d.text(name, x, 530, 28, { align: 'center', caps: false })
  })

  // Plan A, cut open.
  d.text('Fri 8:09 pm: plan A, locked', 1400, 660, 42, { caps: false })
  const L = 1500,
    R = 1830,
    T = 780,
    B = 1200
  d.wash([[L + 8, 880], [R - 8, 880], [R - 8, B - 8], [L + 8, B - 8]], WATER, 0.4)
  d.poly([[L, T], [L, B]], { w: 8 })
  d.poly([[R, T], [R, B]], { w: 8 })
  d.box(L - 24, T - 26, R - L + 48, 26, { w: 7 })
  d.box(L - 24, B, R - L + 48, 26, { w: 7 })
  d.line([[L + 10, 880], [1580, 872], [1660, 886], [1740, 874], [R - 10, 882]], { w: 4, ink: BLUE })
  // Rod and donut float.
  d.poly([[1590, B], [1590, T]], { w: 5 })
  d.box(1556, 868, 68, 24, { w: 6, r: 12 })
  // Reed switches outside the wall.
  for (const y of [900, 990, 1080, 1160]) {
    d.box(L - 54, y - 14, 30, 28, { w: 4.5, r: 10 })
  }
  // Sparge stone and its bubbles.
  d.box(1690, 1160, 90, 30, { w: 5, r: 12 })
  for (const [x, y, r] of [
    [1704, 1130, 8],
    [1740, 1100, 9],
    [1716, 1060, 7],
    [1760, 1020, 10],
    [1730, 970, 8],
    [1752, 924, 7],
  ])
    d.oval(x, y, r, r, { w: 3.5 })
  // Water sprays in from the top; soda leaves from the bottom.
  d.tube([[1720, 680], [1720, 754]], 20, { w: 5 })
  d.arrow([[1720, 700], [1720, 744]], { w: 4, head: 14 })
  for (const dx of [-24, 0, 24]) d.poly([[1720, 800], [1720 + dx, 840]], { w: 3, ink: BLUE })
  d.tube([[1560, 1226], [1560, 1290]], 20, { w: 5 })
  d.arrow([[1560, 1240], [1560, 1300]], { w: 4, head: 14 })
  d.tube([[1736, 1226], [1736, 1290]], 20, { w: 5 })
  d.arrow([[1736, 1300], [1736, 1236]], { w: 4, head: 14 })
  d.poly([[1630, 754], [1630, 720], [1660, 704], [1660, 690]], { w: 5 })
  // Labels.
  d.text('water in, from the top', 1880, 760, 30, { caps: false })
  d.text('a float on a rod', 1880, 880, 30, { caps: false })
  d.arrow([[1874, 870], [1630, 878]], { w: 3.5, head: 14 })
  d.text('reed switches, outside:', 1880, 960, 30, { caps: false })
  d.text('no wires through steel', 1880, 998, 30, { caps: false })
  d.arrow([[1874, 1010], [1490, 1080]], { w: 3.5, head: 14 })
  d.text('sparge stone', 1880, 1120, 30, { caps: false })
  d.arrow([[1874, 1110], [1786, 1170]], { w: 3.5, head: 14 })
  d.text('soda out', 1460, 1340, 28, { caps: false })
  d.text('CO2 in', 1700, 1340, 28, { caps: false })
  d.text('5" stainless tube, 6" tall, 1/4" plates', 1400, 1410, 32, { caps: false, ink: PENCIL })

  // Derek, midweek, and Friday night.
  d.text('“(stainless steel welding and', 1880, 1210, 32, { caps: false })
  d.text('external copper coil and all)', 1880, 1250, 32, { caps: false })
  d.text('All in all, feeling pretty good', 1880, 1290, 32, { caps: false })
  d.text('about things and the direction.”', 1880, 1330, 32, { caps: false })
  d.text('– Wed night', 1880, 1370, 28, { caps: false, ink: PENCIL })

  // Friday 10:15 pm: the rest goes in a box marked plan B.
  d.poly([[1520, 1700], [1520, 1980], [1960, 1980], [1960, 1700]], { w: 7 })
  d.poly([[1520, 1700], [1440, 1630]], { w: 6 })
  d.poly([[1960, 1700], [2040, 1640]], { w: 6 })
  d.poly([[1520, 1700], [1960, 1700]], { w: 5 })
  d.text('plan-b/', 1740, 1880, 46, { align: 'center', caps: false })
  d.oval(1620, 1650, 56, 56, { w: 6 })
  d.box(1700, 1600, 90, 70, { w: 6 })
  d.box(1820, 1620, 70, 50, { w: 6, r: 8 })
  d.text('“Move some items', 2090, 1790, 38, { caps: false })
  d.text('to plan B”', 2090, 1838, 38, { caps: false })
  d.text('– Fri 10:15 pm', 2090, 1886, 30, { caps: false, ink: PENCIL })
})
