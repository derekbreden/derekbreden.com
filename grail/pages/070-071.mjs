// Week 35: Saturday 31 October to Friday 6 November 2026. The pump's rubber feet come off so the
// power supply fits. The cold core becomes three pieces held by long screws. From Sunday to
// Tuesday Derek tests seven rounds of snap samples by hand. Wednesday OVER goes back to DRAIN and
// the nameplate gets four screws. The first full enclosure parts print for a day and more each.
// Friday the machine gets one light that says it is on, and a print lifts right off the plate.
// Derek's words are from that week's sessions.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { face, printer } from '../kit/cast.mjs'

const BLUE = '#3d7bff'

const ring = (cx, cy, rx, ry, n = 36) => Array.from({ length: n + 1 }, (_, i) => [cx + rx * Math.cos((i / n) * Math.PI * 2), cy + ry * Math.sin((i / n) * Math.PI * 2)])

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 35', 100, 215, 130)
  d.text('Oct 31 – Nov 6', 104, 300, 54)
  d.text('“I don’t want trials. I want', 680, 170, 30, { caps: false })
  d.text('“best attempt at finished results””', 680, 210, 30, { caps: false })
  d.text('– Mon 10:48 pm', 680, 250, 24, { caps: false, ink: PENCIL })

  // Saturday: the pump steps out of its rubber feet so the power supply fits.
  d.text('Sat: feet off, the power supply fits', 100, 420, 40, { caps: false })
  d.box(200, 500, 260, 130, { w: 6, r: 16 })
  d.oval(280, 565, 40, 40, { w: 4.5 })
  d.box(460, 525, 120, 80, { w: 6, r: 20 })
  for (const x of [220, 300, 380, 440]) {
    d.poly([[x - 16, 700], [x + 16, 700], [x + 12, 720], [x - 12, 720]], { w: 4 }, true)
    d.poly([[x, 690], [x, 650]], { w: 3, op: 0.5 })
  }
  d.box(680, 520, 260, 110, { w: 6, r: 6 })
  for (let k = 0; k < 8; k++) d.poly([[700 + k * 18, 540], [700 + k * 18, 580]], { w: 3 })
  d.text('PSU', 870, 590, 30, { align: 'center' })
  d.arrow([[810, 680], [810, 642]], { w: 4, head: 12 })
  d.text('“We can remove the rubber feet on the pump to make room for the PSU”', 100, 790, 26, { caps: false })
  d.text('– Sat 8:52 pm', 100, 826, 22, { caps: false, ink: PENCIL })

  // Sunday: the cold core in three pieces.
  d.text('Sun: the cold core in three pieces', 100, 930, 40, { caps: false })
  d.box(200, 980, 360, 40, { w: 6, r: 8 })
  d.box(200, 1050, 360, 180, { w: 6, r: 10 })
  d.poly([[200, 1290], [560, 1290], [600, 1330], [240, 1330]], { w: 6 }, true)
  for (const [x, y] of [[290, 1306], [370, 1306], [450, 1306], [530, 1306]]) d.oval(x, y + 6, 14, 6, { w: 4 })
  for (const x of [222, 538]) d.poly([[x, 960], [x, 1300]], { w: 3, dash: [10, 8], ink: PENCIL })
  d.text('lid', 640, 1008, 24, { caps: false })
  d.text('a taller shell', 640, 1146, 24, { caps: false })
  d.text('a bottom cap, four pour holes', 640, 1316, 24, { caps: false })
  d.text('ten M5 x 100 screws to each closure', 640, 1200, 22, { caps: false, ink: PENCIL })

  // Sunday to Tuesday: seven rounds of snaps, tested by hand.
  d.text('Sun–Tue: seven rounds of snaps', 100, 1420, 40, { caps: false })
  const rounds = [
    ['0 hold', 'worried'],
    ['wings snap', 'dizzy'],
    ['too stiff', 'worried'],
    ['2.0, round root', 'happy'],
    ['approved', 'happy'],
    ['pointed tips', 'happy'],
    ['screw holes: no', 'worried'],
  ]
  rounds.forEach(([label, mood], i) => {
    const x = 160 + i * 150,
      y = 1560
    d.poly([[x - 44, y], [x + 44, y], [x + 44, y - 18], [x + 8, y - 18], [x + 8, y - 84], [x + 24, y - 96], [x + 24, y - 108], [x - 8, y - 108], [x - 8, y - 18], [x - 44, y - 18]], { w: 4 }, true)
    if (i === 1) d.line([[x - 14, y - 50], [x - 2, y - 58], [x - 12, y - 66]], { w: 3.5, ink: RED })
    face(d, x, 1610, 0.7, mood)
    d.text(label, x, 1672, 20, { align: 'center', caps: false, ink: PENCIL })
  })
  d.text('the wing: 1.3 mm snapped, 2.6 too stiff, 2.0 with a rounded root', 100, 1724, 22, { caps: false, ink: PENCIL })
  d.text('“Okay, even without the pump inserted, this has basically 0 hold.” – Sun 3:46 pm', 100, 1790, 24, { caps: false })
  d.text('“That type of screw hole release does not work. The one that we’ve got on the', 100, 1840, 24, { caps: false })
  d.text('pumps is the right idea.” – Tue 10:41 pm', 100, 1874, 24, { caps: false })
  d.text('“The things I care about are: (1) what I can see on the website and', 100, 1950, 24, { caps: false })
  d.text('(2) what I can print” – Wed 10:57 pm', 100, 1984, 24, { caps: false })

  // ---------------------------------------------------------------- right page
  // Wednesday: back to DRAIN; the nameplate gets four screws.
  d.text('Wed 9:54 am: “Let’s rename “OVER” to “DRAIN””', 1400, 215, 38, { caps: false })
  for (const [x, word, gone] of [[1440, 'OVER', true], [1700, 'DRAIN', false]]) {
    d.box(x, 280, 126, 114, { w: 6, r: 8 })
    d.oval(x + 63, 360, 18, 18, { w: 4 })
    d.text(word, x + 63, 322, 26, { align: 'center', ink: gone ? PENCIL : undefined })
    if (gone) d.poly([[x + 16, 312], [x + 110, 310]], { w: 4, ink: RED })
  }
  d.arrow([[1590, 337], [1676, 337]], { w: 5, head: 16 })
  d.text('DRAIN again: it had been OVER since Oct 9', 1880, 340, 22, { caps: false, ink: PENCIL })

  d.text('Wed: the nameplate, four screws', 1400, 500, 38, { caps: false })
  d.box(1450, 550, 110, 125, { w: 4, r: 8, ink: PENCIL })
  d.poly([[1430, 540], [1580, 690]], { w: 5, ink: RED })
  d.poly([[1580, 540], [1430, 690]], { w: 5, ink: RED })
  d.text('snap', 1505, 720, 22, { align: 'center', caps: false, ink: PENCIL })
  d.arrow([[1600, 610], [1660, 610]], { w: 4, head: 14 })
  d.box(1690, 540, 176, 200, { w: 6, r: 10 })
  for (const [x, y] of [[1712, 562], [1844, 562], [1712, 718], [1844, 718]]) {
    d.oval(x, y, 9, 9, { w: 4 })
    d.poly([[x - 5, y], [x + 5, y]], { w: 2.5 })
  }
  for (let k = 0; k < 3; k++) d.poly([[1730, 600 + k * 30], [1826, 600 + k * 30]], { w: 3, op: 0.6 })
  d.box(1748, 680, 60, 30, { w: 3.5 })
  d.text('88 by 100 mm', 1778, 776, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('“I need to see it in', 1920, 590, 28, { caps: false })
  d.text('full context. Let’s go', 1920, 628, 28, { caps: false })
  d.text('with 4 screws.”', 1920, 666, 28, { caps: false })
  d.text('– Wed 10:15 pm', 1920, 704, 22, { caps: false, ink: PENCIL })

  // Tuesday to Friday: the first full enclosure parts.
  d.text('Tue–Fri: the first full enclosure parts', 1400, 880, 38, { caps: false })
  printer(d, 1560, 1180, 0.5)
  printer(d, 1880, 1180, 0.5)
  d.text('front top, Mark1', 1560, 1222, 22, { align: 'center', caps: false })
  d.text('36 h 30 min', 1560, 1254, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('back top, Mark2', 1880, 1222, 22, { align: 'center', caps: false })
  d.text('27 h 13 min', 1880, 1254, 22, { align: 'center', caps: false, ink: PENCIL })
  d.oval(2110, 1020, 28, 28, { w: 5 })
  d.poly([[2080, 990], [2140, 1050]], { w: 4, ink: RED })
  d.shape([[2240, 980, 'c'], [2272, 1022], [2240, 1054], [2208, 1022]], { w: 5 })
  d.text('bores: teardrops,', 2080, 1110, 22, { caps: false, ink: PENCIL })
  d.text('and the supports', 2080, 1140, 22, { caps: false, ink: PENCIL })
  d.text('that would not come out', 2080, 1170, 22, { caps: false, ink: PENCIL })
  d.text('“Looks good. Let’s start a print.” – Thu 7:45 am', 1400, 1320, 26, { caps: false })

  // Friday: one light that says the machine is on.
  d.text('Fri: one job', 1400, 1450, 40, { caps: false })
  d.box(1440, 1520, 260, 150, { w: 6, r: 10 })
  d.wash(ring(1520, 1595, 18, 18), BLUE, 0.9)
  d.oval(1520, 1595, 18, 18, { w: 4 })
  for (let k = 0; k < 8; k++) {
    const a = (k / 8) * Math.PI * 2
    d.poly([[1520 + 28 * Math.cos(a), 1595 + 28 * Math.sin(a)], [1520 + 40 * Math.cos(a), 1595 + 40 * Math.sin(a)]], { w: 3, ink: BLUE, op: 0.7 })
  }
  d.text('ON', 1620, 1610, 40, { align: 'center' })
  d.text('“The machine has one job,', 1740, 1550, 28, { caps: false })
  d.text('and it is to be on. Always.', 1740, 1588, 28, { caps: false })
  d.text('And the light lets you know', 1740, 1626, 28, { caps: false })
  d.text('it’s doing it.” – Fri 1:32 am', 1740, 1664, 28, { caps: false })

  // Friday night: a print lifts right off the plate.
  d.text('Fri night: it lifted', 1400, 1800, 40, { caps: false })
  d.poly([[1440, 1950], [1760, 1950]], { w: 6 })
  d.line([[1460, 1946], [1560, 1946], [1620, 1932], [1680, 1900], [1720, 1870]], { w: 6 })
  d.line([[1460, 1928], [1560, 1928], [1612, 1914], [1668, 1884], [1708, 1856]], { w: 4 })
  d.arrow([[1740, 1920], [1752, 1860]], { w: 3.5, head: 10, ink: RED })
  d.text('“lol, okay, print stopped,', 1800, 1880, 30, { caps: false })
  d.text('it lifted right off.”', 1800, 1920, 30, { caps: false })
  d.text('– Fri 9:57 pm', 1800, 1960, 22, { caps: false, ink: PENCIL })
})
