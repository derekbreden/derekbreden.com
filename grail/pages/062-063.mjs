// Week 31: Saturday 3 to Friday 9 October 2026. Saturday a float is paused at layer 79 for a ring
// magnet and printed shut over it; a reed switch reads it out to 20 mm. Sunday the ports' rings
// print with raised words, and a welding side quest runs from a 179-page book to a two-joint
// swivel and a welder that answers over a serial cable. Tuesday a print swallows the H2C's
// extruder and the printer is renamed Mark1. Thursday Derek deletes 49 gates. Friday four faucets
// at 0.08 mm fail and variable layers are accepted. Derek's words are from that week's sessions.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { pinch } from '../kit/cast.mjs'

const FLUID = '#4f7fb0',
  CO2 = '#c0453a',
  DARK = '#2a2622'

// A ring's band, as one outline: around the outside, across, back around the hole.
const band = (cx, cy, R, r, n = 40) => {
  const at = (rad, t) => [cx + rad * Math.cos(t), cy + rad * Math.sin(t)]
  const out = Array.from({ length: n + 1 }, (_, i) => at(R, (i / n) * Math.PI * 2))
  const hole = Array.from({ length: n + 1 }, (_, i) => at(r, -(i / n) * Math.PI * 2))
  return [...out, ...hole]
}

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 31', 100, 215, 130)
  d.text('Oct 3 – 9', 104, 300, 54)
  d.text('“Everyone can defend keeping it once it’s there.', 560, 130, 26, { caps: false })
  d.text('No one can defend keeping something out of it.', 560, 166, 26, { caps: false })
  d.text('I will defend keeping something out of it.”', 560, 202, 26, { caps: false })
  d.text('– Thu 8:32 pm', 560, 238, 22, { caps: false, ink: PENCIL })

  // Saturday: paused at layer 79, a ring magnet dropped in, printed shut over it.
  d.text('Sat: a magnet printed into the float', 100, 420, 40, { caps: false })
  d.poly([[150, 780], [560, 780]], { w: 7 })
  d.box(220, 500, 220, 280, { w: 3, r: 30, dash: [8, 7], ink: PENCIL })
  d.box(220, 624, 220, 156, { w: 6 })
  d.oval(330, 624, 58, 10, { w: 4 })
  d.oval(330, 540, 58, 10, { w: 5 })
  d.oval(330, 540, 20, 4, { w: 3 })
  d.arrow([[330, 562], [330, 608]], { w: 4, head: 12 })
  pinch(d, 392, 538, 0.8, 0)
  d.text('paused at layer 79 of 140', 330, 830, 22, { align: 'center', caps: false, ink: PENCIL })
  // The reed switch, how far away it still reads the magnet.
  const mm = (v) => 640 + v * 17
  d.poly([[mm(0), 700], [mm(30), 700]], { w: 5 })
  for (let v = 0; v <= 30; v += 5) {
    d.poly([[mm(v), 700], [mm(v), v % 10 ? 712 : 720]], { w: 3 })
    if (v % 10 === 0) d.text(String(v), mm(v), 752, 22, { align: 'center', caps: false })
  }
  d.line([[mm(20) - 12, 660], [mm(20) - 2, 672], [mm(20) + 14, 648]], { w: 5 })
  d.text('?', mm(22.5), 676, 30, { align: 'center', caps: false, ink: PENCIL })
  d.poly([[mm(25) - 10, 652], [mm(25) + 10, 672]], { w: 4, ink: RED })
  d.poly([[mm(25) + 10, 652], [mm(25) - 10, 672]], { w: 4, ink: RED })
  d.poly([[mm(18), 630], [mm(18), 716]], { w: 4, ink: RED })
  d.text('reed switch, mm away', mm(15), 600, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('limit 18', mm(18), 792, 22, { align: 'center', caps: false, ink: RED })
  d.text('“It worked. … the first layer on the magnet was a bit too tight,', 100, 900, 26, { caps: false })
  d.text('but the second layer went down beautifully.” – Sat 4:02 pm', 100, 936, 26, { caps: false })
  d.text('“the first layer on top of the magnet on front top turned out beautiful', 100, 986, 24, { caps: false })
  d.text('and perfect this time.” – Mon 9:40 am', 100, 1020, 24, { caps: false })

  // Sunday: every port's ring, its word raised in its own color.
  d.text('Sun: every port wears its word', 100, 1130, 40, { caps: false })
  ;[
    ['TAP', null],
    ['SODA', FLUID],
    ['CO2', CO2],
    ['FLAVOR', DARK],
    ['FLAVOR', DARK],
  ].forEach(([word, c], i) => {
    const cx = 190 + i * 210,
      cy = 1260
    if (c) d.wash(band(cx, cy, 80, 32), c, 0.8)
    d.oval(cx, cy, 80, 80, { w: 6 })
    d.oval(cx, cy, 32, 32, { w: 5 })
    d.text(word, cx, 1390, 28, { align: 'center' })
  })
  d.text('raised letters, two colors in one print', 100, 1440, 22, { caps: false, ink: PENCIL })

  // Sunday to Wednesday: the welding side quest.
  d.text('Sun–Wed: the welding side quest', 100, 1540, 40, { caps: false })
  d.poly([[120, 1760], [300, 1760], [300, 1740], [120, 1760]], { w: 6 }, true)
  d.shape([[150, 1736], [156, 1706], [190, 1694], [236, 1706], [282, 1716], [290, 1736]], { w: 6 })
  d.poly([[168, 1700], [174, 1620]], { w: 5 })
  d.poly([[200, 1696], [206, 1620]], { w: 5 })
  d.box(390, 1620, 90, 130, { w: 6, r: 4 })
  for (let k = 0; k < 6; k++) d.poly([[482, 1630 + k * 20], [494, 1636 + k * 20]], { w: 3 })
  d.text('179', 435, 1694, 28, { align: 'center', caps: false })
  d.text('pages', 435, 1790, 22, { align: 'center', caps: false, ink: PENCIL })
  d.arrow([[510, 1690], [560, 1690]], { w: 4, head: 14 })
  d.oval(600, 1730, 18, 18, { w: 5 })
  d.poly([[600, 1730], [650, 1660]], { w: 9 })
  d.oval(650, 1660, 16, 16, { w: 5 })
  d.poly([[650, 1660], [720, 1650]], { w: 9 })
  d.poly([[580, 1760], [620, 1760]], { w: 7 })
  d.text('two joints', 640, 1790, 22, { align: 'center', caps: false, ink: PENCIL })
  d.box(780, 1640, 130, 86, { w: 6, r: 6 })
  d.poly([[770, 1734], [920, 1734], [934, 1750], [756, 1750]], { w: 5 }, true)
  d.line([[920, 1690], [960, 1690], [1000, 1676], [1040, 1690]], { w: 4 })
  d.line([[920, 1704], [960, 1704], [1000, 1718], [1040, 1704]], { w: 4, ink: RED })
  d.text('2', 990, 1662, 20, { align: 'center', caps: false })
  d.text('3', 990, 1744, 20, { align: 'center', caps: false, ink: RED })
  d.box(1040, 1650, 130, 100, { w: 6, r: 8 })
  d.text('pins 2 and 3 swapped,', 975, 1790, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('and the welder answers', 975, 1820, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('“my foot is down on the pedal and I am pulling the trigger at the last frame', 100, 1880, 24, { caps: false })
  d.text('of this comic strip” – Sun 12:53 am', 100, 1914, 24, { caps: false })
  d.text('“I don’t care if this thing produces 1 complete carbonator a week,', 100, 1970, 24, { caps: false })
  d.text('we have a week to spend.” – Sun 2:20 pm', 100, 2004, 24, { caps: false })

  // ---------------------------------------------------------------- right page
  // Tuesday: the print came off the bed and wrapped the extruder.
  d.text('Tue: the blob, and a new name', 1400, 215, 40, { caps: false })
  d.poly([[1430, 290], [1760, 290]], { w: 6 })
  d.box(1500, 300, 160, 96, { w: 7, r: 12 })
  d.shape([[1520, 420], [1504, 470], [1530, 520], [1590, 540], [1650, 516], [1676, 462], [1650, 410], [1590, 396]], { w: 6 })
  d.hatch([[1530, 430], [1650, 420], [1664, 470], [1640, 510], [1590, 526], [1540, 506], [1520, 466]], { gap: 18, w: 3, op: 0.45 })
  d.line([[1560, 536], [1562, 566], [1556, 590]], { w: 4 })
  d.oval(1556, 604, 6, 9, { w: 4 })
  d.line([[1640, 520], [1646, 552]], { w: 4 })
  d.poly([[1660, 330], [1790, 380]], { w: 3 })
  d.poly([[1804, 340], [1930, 340], [1930, 420], [1804, 420], [1784, 396], [1784, 364]], { w: 5 }, true)
  d.oval(1800, 380, 6, 6, { w: 3.5 })
  d.text('Mark1', 1866, 392, 30, { align: 'center', caps: false })
  d.text('“the entire print had been swept up', 1990, 320, 24, { caps: false })
  d.text('onto the extruder and was just', 1990, 352, 24, { caps: false })
  d.text('blobbing around it.” – Tue 11:21 am', 1990, 384, 24, { caps: false })
  d.text('“Oh, I need to rename', 1990, 452, 28, { caps: false })
  d.text('this guy Mark1” – 11:25 am', 1990, 490, 28, { caps: false })

  // Tuesday: ironing on, ironing off.
  d.text('Tue: the reservoir, ironed or not', 1400, 690, 40, { caps: false })
  d.box(1440, 740, 140, 140, { w: 5, r: 6 })
  for (let k = 0; k < 7; k++) d.poly([[1450 + k * 20, 750], [1450 + k * 20 + 60, 870]].map(([x, y]) => [Math.min(x, 1572), y]), { w: 2.5, op: 0.6 })
  d.box(1640, 740, 140, 140, { w: 5, r: 6 })
  for (let k = 1; k < 7; k++) d.poly([[1646, 740 + k * 20], [1774, 740 + k * 20]], { w: 2, op: 0.5 })
  d.oval(1710, 810, 98, 98, { w: 5, ink: RED })
  d.text('ironed', 1510, 930, 22, { align: 'center', caps: false })
  d.text('OFF', 1710, 930, 22, { align: 'center' })
  d.text('“the “OFF” one is the best result', 1860, 790, 28, { caps: false })
  d.text('by a long shot, smoothest and', 1860, 828, 28, { caps: false })
  d.text('feels best.” – Tue 11:59 am', 1860, 866, 28, { caps: false })

  // Thursday: a broom through 49 gates.
  d.text('Thu 11:19 am: “Delete all 49. Commit.”', 1400, 1060, 40, { caps: false })
  for (const [x, y] of [[1460, 1200], [1520, 1180], [1580, 1210], [1500, 1240], [1640, 1186], [1560, 1260], [1700, 1220], [1620, 1250]]) {
    d.poly([[x, y], [x, y + 40]], { w: 4, ink: RED })
    d.poly([[x + 36, y], [x + 36, y + 40]], { w: 4, ink: RED })
    d.poly([[x, y + 12], [x + 36, y + 12]], { w: 3.5, ink: RED })
    d.poly([[x, y + 26], [x + 36, y + 26]], { w: 3.5, ink: RED })
  }
  d.poly([[1980, 1110], [1790, 1260]], { w: 8 })
  d.poly([[1790, 1260], [1750, 1240], [1720, 1300], [1800, 1320], [1830, 1286]], { w: 6 }, true)
  for (let k = 0; k < 5; k++) d.poly([[1740 + k * 16, 1262 + k * 6], [1728 + k * 16, 1300 + k * 4]], { w: 3 })
  d.poly([[2020, 1250], [2020, 1320], [2160, 1320], [2190, 1290]], { w: 6 })
  d.text('49 gates the agents had set up, and 319 hard stops', 1400, 1380, 22, { caps: false, ink: PENCIL })

  // Wednesday to Friday: a fourth tube, the vent that empties into the sink.
  d.text('Wed–Fri: a fourth tube in the faucet', 1400, 1480, 40, { caps: false })
  d.tube([[1480, 1700], [1480, 1590], [1500, 1556], [1540, 1544], [1580, 1562], [1592, 1600]], 34, { w: 5 })
  d.box(1440, 1700, 100, 26, { w: 6, r: 5 })
  d.oval(1600, 1632, 5, 7, { w: 4, ink: FLUID })
  d.arc(1640, 1700, 140, 60, 0, 180, { w: 6 })
  d.poly([[1500, 1700], [1780, 1700]], { w: 4 })
  d.text('the vent empties into the sink', 1840, 1600, 24, { caps: false })
  d.text('DRAIN', 1840, 1660, 26, { ink: PENCIL })
  d.poly([[1834, 1650], [1936, 1648]], { w: 4, ink: RED })
  d.text('OVER', 1970, 1660, 26)

  // Friday: four faucets at 0.08 mm all fail; variable layers are the compromise.
  d.text('Fri: four at 0.08 mm, all spaghetti', 1400, 1820, 40, { caps: false })
  for (let i = 0; i < 4; i++) {
    const cx = 1470 + i * 110,
      t = []
    for (let s = 0; s < 34; s++) t.push([cx + 34 * Math.sin(s * (0.8 + i * 0.07)) + 12 * Math.sin(s * 2.1), 1890 + 16 * Math.cos(s * 0.9) - s * 0.3])
    d.line(t, { w: 3 })
  }
  d.text('0.08 mm all the way: 13 h 28 min, 2,747 layers; fine layers only where needed: 6 h 13 min', 1400, 1960, 22, { caps: false, ink: PENCIL })
  d.text('“the variable layer height will be our compromise we are okay shipping.”', 1400, 2010, 24, { caps: false })
  d.text('– Fri 10:24 pm', 1400, 2044, 22, { caps: false, ink: PENCIL })
})
