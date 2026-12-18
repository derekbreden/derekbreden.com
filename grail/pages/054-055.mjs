// Week 27: Saturday 5 to Friday 11 September 2026. Derek calipers how far a collet travels and
// asks for a plug that works like a phone's. Saturday night more material wins and the agents'
// thin ramps go. Monday the tee carrier the agents drew would take four hands. Tuesday he asks for
// pottery, not paper mache. Wednesday to Friday the funnel mold fails twice and is drawn again from
// scratch. Thursday night the machine pours. Derek's words are from that week's sessions.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { agent, arm, glass } from '../kit/cast.mjs'

const FLUID = '#4f7fb0',
  COPPER = '#b0602e'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 27', 100, 215, 130)
  d.text('Sep 5 – 11', 104, 300, 54)
  d.text('“Material is not a cost - more', 640, 175, 30, { caps: false })
  d.text('material is always a positive.”', 640, 215, 30, { caps: false })
  d.text('– Sat 7:06 pm', 640, 255, 24, { caps: false, ink: PENCIL })

  // Saturday 2 am: calipers across a tee, its collets out.
  d.text('Sat 2 am: calipers on the tee', 100, 420, 40, { caps: false })
  d.box(200, 470, 760, 34, { w: 6, r: 4 })
  for (let x = 300; x < 940; x += 26) if (x < 676 || x > 804) d.poly([[x, 470], [x, (x - 300) % 130 ? 482 : 492]], { w: 2.5 })
  d.poly([[216, 504], [276, 504], [276, 690], [216, 650]], { w: 6 }, true)
  d.box(684, 450, 112, 74, { w: 6, r: 6 })
  d.text('42.5', 740, 500, 28, { align: 'center', caps: false })
  d.poly([[684, 524], [740, 524], [740, 650], [684, 690]], { w: 6 }, true)
  d.poly([[320, 590], [640, 590], [640, 670], [520, 670], [520, 790], [440, 790], [440, 670], [320, 670]], { w: 7 }, true)
  d.box(290, 604, 30, 52, { w: 5 })
  d.box(276, 594, 14, 72, { w: 5 })
  d.box(640, 604, 30, 52, { w: 5 })
  d.box(670, 594, 14, 72, { w: 5 })
  d.box(454, 790, 52, 30, { w: 5 })
  d.box(444, 820, 72, 14, { w: 5 })
  d.text('pressed in: 39.2', 820, 640, 26, { caps: false, ink: PENCIL })
  d.text('“my current measurement is (42.5-39.2)/2 = 1.65 mm', 100, 900, 28, { caps: false })
  d.text('of travel” – Sat 2:02 am', 100, 936, 28, { caps: false })

  // Saturday afternoon: the Micro-Fit plug gives way to a phone jack.
  d.text('Sat 4:47 pm: the phone jack', 100, 1040, 40, { caps: false })
  d.box(130, 1110, 150, 100, { w: 6, r: 6 })
  for (const [i, j] of [
    [0, 0],
    [1, 0],
    [0, 1],
    [1, 1],
  ])
    d.box(152 + i * 66, 1128 + j * 42, 40, 30, { w: 4 })
  d.box(180, 1090, 50, 20, { w: 4.5, r: 3 })
  for (let k = 0; k < 4; k++) d.line([[130, 1132 + k * 20], [100, 1130 + k * 24], [70, 1136 + k * 28]], { w: 4 })
  d.poly([[80, 1080], [320, 1240]], { w: 6, ink: RED })
  d.poly([[80, 1240], [320, 1080]], { w: 6, ink: RED })
  d.text('Micro-Fit', 205, 1290, 24, { align: 'center', caps: false, ink: PENCIL })
  d.arrow([[360, 1150], [440, 1150]], { w: 5, head: 18 })
  d.poly([[490, 1110], [630, 1110], [660, 1135], [660, 1185], [630, 1210], [490, 1210]], { w: 6 }, true)
  for (let k = 0; k < 4; k++) d.poly([[606 + k * 12, 1114], [606 + k * 12, 1138]], { w: 4 })
  d.line([[520, 1110], [580, 1080], [640, 1072]], { w: 5 })
  d.line([[490, 1185], [470, 1200], [458, 1240], [456, 1280]], { w: 7 })
  d.box(730, 1070, 190, 190, { w: 7, r: 12 })
  d.box(770, 1124, 100, 78, { w: 5, r: 3 })
  for (let k = 0; k < 4; k++) d.poly([[800 + k * 12, 1130], [800 + k * 12, 1146]], { w: 3 })
  d.text('RJ11', 825, 1300, 24, { align: 'center', caps: false, ink: PENCIL })
  d.text('“The micro-fit is not really the “phone jack experience”', 100, 1366, 28, { caps: false })
  d.text('I was hoping for.” – Sat 4:47 pm', 100, 1402, 28, { caps: false })

  // Sunday: thin ramps in the bin, one thick slab instead.
  d.text('Sun 3:22 pm: “3 mm thick or delete it.”', 100, 1500, 36, { caps: false })
  d.poly([[150, 1580], [330, 1580], [305, 1720], [175, 1720]], { w: 6 }, true)
  d.poly([[138, 1580], [342, 1580]], { w: 8 })
  for (let k = 0; k < 4; k++) d.poly([[190 + k * 34, 1596], [196 + k * 30, 1708]], { w: 3, op: 0.6 })
  d.poly([[190, 1578], [214, 1528], [222, 1578]], { w: 3.5 }, true)
  d.poly([[236, 1578], [276, 1536], [282, 1578]], { w: 3.5 }, true)
  d.poly([[286, 1578], [300, 1524], [310, 1578]], { w: 3.5 }, true)
  d.poly([[372, 1540], [440, 1520], [444, 1532], [376, 1552]], { w: 3.5 }, true)
  d.poly([[458, 1516], [492, 1508]], { w: 3, op: 0.5 })
  d.poly([[460, 1534], [496, 1528]], { w: 3, op: 0.5 })
  d.box(560, 1590, 560, 90, { w: 7, r: 4 })
  d.hatch([[566, 1596], [1114, 1596], [1114, 1674], [566, 1674]], { gap: 26, w: 3, op: 0.5 })
  d.text('one 12 mm slab', 840, 1730, 26, { align: 'center', caps: false })

  // Monday: the carrier the agents drew needs a hand at every corner.
  agent(d, 250, 1900, 0.85, 'happy', {
    arms: [
      [[-30, 54], [-70, 24], [-96, -30]],
      [[30, 54], [70, 24], [96, -30]],
    ],
  })
  d.at(250, 1900, 0.85, 0, () => {
    arm(d, [[-30, 66], [-74, 72], [-108, 58]], { hand: 8 })
    arm(d, [[30, 66], [74, 72], [108, 58]], { hand: 8 })
  })
  // A spring in one raised hand, the collet plate in the other, a grip in each lower one.
  d.line([[168, 1866], [154, 1858], [182, 1848], [154, 1838], [182, 1828], [154, 1818], [168, 1810]], { w: 4 })
  d.box(306, 1830, 52, 34, { w: 5, r: 3 })
  d.oval(320, 1847, 6, 6, { w: 3.5 })
  d.oval(344, 1847, 6, 6, { w: 3.5 })
  d.box(112, 1926, 30, 46, { w: 5 })
  d.box(358, 1926, 30, 46, { w: 5 })
  d.text('“Hands don’t work that way.', 520, 1830, 34, { caps: false })
  d.text('Unless you have 4 of them.', 520, 1876, 34, { caps: false })
  d.text('Humans have 2 hands.”', 520, 1922, 34, { caps: false })
  d.text('– Mon 4:21 pm', 520, 1966, 24, { caps: false, ink: PENCIL })

  // ---------------------------------------------------------------- right page
  // Tuesday: built up in layers, or thrown on a wheel.
  d.text('Tue: pottery, not paper mache', 1400, 215, 40, { caps: false })
  d.shape([[1480, 470], [1470, 400], [1500, 330], [1570, 300], [1640, 320], [1680, 380], [1670, 450], [1610, 480]], { w: 6 })
  d.poly([[1500, 380], [1560, 350], [1576, 392], [1516, 420]], { w: 3.5 }, true)
  d.poly([[1580, 330], [1640, 350], [1630, 396], [1574, 380]], { w: 3.5 }, true)
  d.poly([[1530, 420], [1600, 410], [1610, 460], [1540, 466]], { w: 3.5 }, true)
  d.poly([[1610, 400], [1666, 410], [1660, 450], [1606, 446]], { w: 3.5 }, true)
  d.poly([[1490, 430], [1530, 440], [1520, 470], [1484, 460]], { w: 3.5 }, true)
  d.poly([[1450, 290], [1710, 500]], { w: 6, ink: RED })
  d.poly([[1450, 500], [1710, 290]], { w: 6, ink: RED })
  const vase = [[2010, 470], [1984, 440], [1978, 400], [1994, 362], [2024, 332], [2034, 306], [2026, 286]]
  d.line(vase, { w: 6 })
  d.line(vase.map(([x, y]) => [4120 - x, y]), { w: 6 })
  d.oval(2060, 286, 34, 7, { w: 4 })
  d.arc(2060, 400, 76, 10, 20, 160, { w: 3, op: 0.6 })
  d.arc(2060, 432, 66, 9, 20, 160, { w: 3, op: 0.6 })
  d.oval(2060, 480, 150, 20, { w: 6 })
  d.poly([[2060, 500], [2060, 546]], { w: 8 })
  d.oval(2060, 552, 96, 14, { w: 5 })
  d.text('“no paper mache (every change layered on),', 1400, 640, 30, { caps: false })
  d.text('just beautiful pottery” – Tue 7:45 pm', 1400, 680, 30, { caps: false })

  // Wednesday to Friday: the funnel mold.
  d.text('Wed–Fri: the funnel mold', 1400, 790, 40, { caps: false })
  // The braced cavity: its brim lifts off the bed.
  d.poly([[1430, 1094], [1720, 1094]], { w: 5 })
  d.poly([[1470, 1066], [1492, 1090], [1690, 1092], [1690, 950], [1470, 950]], { w: 6 }, true)
  for (let k = 0; k < 4; k++) d.poly([[1520 + k * 44, 962], [1520 + k * 44, 1082]], { w: 3, op: 0.6 })
  d.arrow([[1452, 1094], [1452, 1052]], { w: 4, head: 12, ink: RED })
  d.text('the brim lifts', 1575, 1146, 24, { align: 'center', caps: false })
  // The reprint in the vacuum chamber, 6.6 mm to spare.
  const plus = [
    [-38, -107], [38, -107], [38, -74], [74, -74], [74, -38], [107, -38], [107, 38], [74, 38], [74, 74], [38, 74],
    [38, 107], [-38, 107], [-38, 74], [-74, 74], [-74, 38], [-107, 38], [-107, -38], [-74, -38], [-74, -74], [-38, -74],
  ].map(([x, y]) => [1930 + x, 1000 + y])
  d.wash(plus, FLUID, 0.22)
  d.poly(plus, { w: 5 }, true)
  d.oval(1930, 1000, 120, 120, { w: 6, ink: COPPER })
  d.text('6.6 mm to spare', 1930, 1150, 24, { align: 'center', caps: false })
  // Stopped: spaghetti under the nozzle.
  d.box(2280, 880, 70, 50, { w: 6, r: 8 })
  d.poly([[2300, 930], [2315, 952], [2330, 930]], { w: 5 })
  const tangle = []
  for (let t = 0; t < 70; t++) tangle.push([2315 + 100 * Math.sin(t * 0.61) + 34 * Math.sin(t * 1.9), 1040 + 34 * Math.cos(t * 0.83) + 18 * Math.sin(t * 2.6)])
  d.line([[2315, 952], [2310, 990], [2320, 1010], ...tangle], { w: 3.5 })
  d.text('stopped', 2315, 1146, 26, { align: 'center', caps: false, ink: RED })
  d.text('“Haha, wow, that is a tight fit” – Wed 11:16 am', 1400, 1210, 26, { caps: false })
  d.text('“I stopped the print, it was going pretty horribly, likely to', 1400, 1250, 26, { caps: false })
  d.text('explode at some point.” – Wed 11:40 pm', 1400, 1286, 26, { caps: false })
  // Started again: a cavity and its core, two plain solids.
  const cavity = [[1440, 1350], [1500, 1350], [1546, 1450], [1546, 1496], [1574, 1496], [1574, 1450], [1620, 1350], [1680, 1350], [1680, 1520], [1440, 1520]]
  d.hatch(cavity, { gap: 24, w: 3, op: 0.45 })
  d.poly(cavity, { w: 6 }, true)
  d.poly([[1720, 1350], [1840, 1350], [1794, 1450], [1794, 1496], [1766, 1496], [1766, 1450]], { w: 6 }, true)
  d.text('cavity', 1560, 1566, 24, { align: 'center', caps: false })
  d.text('core', 1780, 1566, 24, { align: 'center', caps: false })
  d.text('“There’s a shape you need for', 1900, 1390, 28, { caps: false })
  d.text('the funnel itself, right?”', 1900, 1428, 28, { caps: false })
  d.text('– Thu 12:02 am', 1900, 1466, 24, { caps: false, ink: PENCIL })
  d.text('2.65 kg, 40 h 11 min, for 135 mL', 1900, 1530, 26, { caps: false })
  d.text('a corner defect, kept', 1900, 1568, 24, { caps: false, ink: PENCIL })

  // Thursday night: it pours.
  d.text('Thu night: it pours', 1400, 1660, 36, { caps: false })
  glass(d, 1490, 1890, 180, { wash: FLUID, washOp: 0.25 })
  d.oval(1680, 1800, 62, 62, { w: 6 })
  d.box(1668, 1722, 24, 16, { w: 5, r: 3 })
  d.poly([[1680, 1800], [1712, 1772]], { w: 5 })
  d.text('4 s', 1680, 1840, 26, { align: 'center', caps: false })
  d.text('“I can measure about 8 oz', 1790, 1770, 30, { caps: false })
  d.text('of soda in about 4 seconds.”', 1790, 1810, 30, { caps: false })
  d.text('– Thu 8:35 pm', 1790, 1850, 24, { caps: false, ink: PENCIL })

  d.text('“publish fast, fix slow.” – Wed 12:13 am', 1400, 1966, 28, { caps: false })
  d.text('“I WANT TO SEE THINGS BROKEN.” – Fri 9:09 pm', 1400, 2024, 32, { caps: false, ink: RED })
})
