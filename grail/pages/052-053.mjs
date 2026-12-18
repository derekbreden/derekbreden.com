// Week 26: Saturday 29 August to Friday 4 September 2026. Saturday the pump cartridge is turned
// inside out, and a turntable for welding is drawn. Sunday a new screen that wakes 40 px off is
// fixed with its maker's own timing, and the first layers are traced to one build plate. Monday 73
// checks are deleted for speed. Tuesday a camera watches the screen. Thursday the Quick Start loses
// its words and the screws get counterbores. Friday a printed tool fits the hand. Derek's words
// are from that week's sessions.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'

const BANDS = ['#c0453a', '#e0a03a', '#e8d84a', '#5f8f5a', '#4f7fb0', '#7a5aa0']

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 26', 100, 215, 130)
  d.text('Aug 29 – Sep 4', 104, 300, 54)
  d.text('“I’d like us to throw away all the', 640, 175, 30, { caps: false })
  d.text('words, and keep only the scenes.”', 640, 215, 30, { caps: false })
  d.text('– Thu 8:56 pm, of the Quick Start', 640, 255, 24, { caps: false, ink: PENCIL })

  // Saturday: the pumps drop into a full-width cradle, a small clamp on top.
  d.text('Sat: the pump cartridge, inside out', 100, 420, 40, { caps: false })
  d.poly([[140, 560], [140, 770], [760, 770], [760, 560]], { w: 7 })
  d.poly([[170, 560], [170, 740], [730, 740], [730, 560]], { w: 4 })
  for (const cx of [310, 590]) {
    d.box(cx - 90, 590, 180, 150, { w: 6, r: 26 })
    d.oval(cx, 665, 46, 46, { w: 4.5 })
    for (const a of [0, 120, 240]) d.oval(cx + 28 * Math.cos((a * Math.PI) / 180), 665 + 28 * Math.sin((a * Math.PI) / 180), 8, 8, { w: 3.5 })
    d.arrow([[cx, 470], [cx, 530]], { w: 5, head: 16 })
  }
  d.box(250, 556, 400, 26, { w: 5, r: 4 })
  for (const x of [280, 620]) d.poly([[x, 540], [x, 600]], { w: 5 })
  d.poly([[220, 806], [400, 806]], { w: 3 })
  d.poly([[220, 794], [220, 818]], { w: 3 })
  d.poly([[400, 794], [400, 818]], { w: 3 })
  d.text('69.25', 310, 850, 26, { align: 'center', caps: false })
  d.text('clearance', 800, 630, 26, { caps: false })
  d.text('0.15 to 0.5 mm', 800, 666, 26, { caps: false })
  d.text('“Basically the inverse of what we have now.” – Sat 8:38 pm', 100, 920, 28, { caps: false })
  d.text('“And it is 69.25 mm, and it always has been,', 100, 970, 28, { caps: false })
  d.text('and it did fit in an old case” – 10:45 pm', 100, 1006, 28, { caps: false })

  // Saturday night: a turntable to turn the vessel under the welder.
  d.text('Sat night: a turntable for welding', 100, 1100, 40, { caps: false })
  d.box(250, 1150, 100, 150, { w: 6, r: 10 })
  d.poly([[250, 1182], [350, 1182]], { w: 4, dash: [8, 6], ink: RED })
  d.arc(300, 1300, 160, 34, 0, 180, { w: 6 })
  d.arc(300, 1300, 160, 34, 180, 252, { w: 6 })
  d.arc(300, 1300, 160, 34, 288, 360, { w: 6 })
  d.arc(300, 1300, 136, 26, 0, 180, { w: 3, dash: [5, 9] })
  d.poly([[140, 1300], [140, 1336]], { w: 6 })
  d.poly([[460, 1300], [460, 1336]], { w: 6 })
  d.arc(300, 1336, 160, 34, 0, 180, { w: 6 })
  d.box(560, 1250, 100, 100, { w: 6, r: 8 })
  d.text('motor', 610, 1380, 22, { align: 'center', caps: false, ink: PENCIL })
  d.oval(610, 1276, 16, 16, { w: 4, dash: [6, 6], ink: RED })
  d.line([[596, 1262], [452, 1290]], { w: 4 })
  d.line([[596, 1290], [444, 1316]], { w: 4 })
  d.box(720, 1374, 150, 18, { w: 5, r: 4 })
  d.poly([[724, 1372], [866, 1330]], { w: 7 })
  d.line([[870, 1384], [910, 1360], [900, 1320], [660, 1306]], { w: 3.5 })
  d.text('pedal', 795, 1430, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('36 balls on a 165 mm race, a 90 to 20 belt, a foot pedal', 100, 1470, 26, { caps: false })
  d.text('no pulley yet, so it cannot turn', 100, 1506, 26, { caps: false, ink: RED })

  // Sunday: the new screen wakes shifted; the maker's own timing puts it back.
  d.text('Sun: the new screen wakes 40 px off', 100, 1590, 40, { caps: false })
  d.box(130, 1630, 300, 170, { w: 6, r: 6 })
  d.wash([[136, 1636], [176, 1636], [176, 1794], [136, 1794]], '#1d1814', 0.85)
  BANDS.forEach((c, i) => d.wash([[180 + i * 41, 1642], [218 + i * 41, 1642], [218 + i * 41, 1672], [180 + i * 41, 1672]], c, 0.75))
  for (let k = 0; k <= 10; k++) d.poly([[180 + k * 24, 1794], [180 + k * 24, k % 4 ? 1784 : 1776]], { w: 2.5 })
  d.arrow([[460, 1715], [540, 1715]], { w: 5, head: 16 })
  d.box(570, 1630, 300, 170, { w: 6, r: 6 })
  BANDS.forEach((c, i) => d.wash([[576 + i * 48, 1642], [620 + i * 48, 1642], [620 + i * 48, 1672], [576 + i * 48, 1672]], c, 0.75))
  for (let k = 0; k <= 12; k++) d.poly([[576 + k * 24, 1794], [576 + k * 24, k % 4 ? 1784 : 1776]], { w: 2.5 })
  for (let k = 0; k <= 6; k++) d.poly([[576, 1636 + k * 26], [k % 2 ? 586 : 594, 1636 + k * 26]], { w: 2.5 })
  for (let k = 0; k <= 6; k++) d.poly([[864, 1636 + k * 26], [k % 2 ? 854 : 846, 1636 + k * 26]], { w: 2.5 })
  d.text('“5 out of 7 wakes”', 280, 1840, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('the maker’s own timing', 720, 1840, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('“The ruler is flush to all four edges.” – Sun 7:19 pm', 100, 1896, 28, { caps: false })

  // Sunday: twenty first-layer swatches and a fat one; the plate was what changed.
  for (let i = 1; i <= 20; i++) d.box(100 + i * 44, 1938, 34, 34, { w: 3.5, r: 3, op: i >= 16 ? 1 : 0.6 })
  d.box(1040, 1932, 46, 46, { w: 6, r: 3 })
  d.text('z-trim .01 to .20 and a .30: one plate turned out to be the variable', 100, 2014, 24, { caps: false })
  d.text('settled at +0.04 on one printer, +0.18 on the other', 100, 2048, 24, { caps: false, ink: PENCIL })

  // ---------------------------------------------------------------- right page
  // Monday: checks deleted so changes show up sooner.
  d.text('Mon: 73 checks deleted', 1400, 215, 40, { caps: false })
  d.shape([[1440, 560, 'c'], [1440, 360], [1460, 300], [1520, 282], [1580, 300], [1600, 360], [1600, 560, 'c']], { w: 7 })
  d.line([[1410, 560], [1630, 562]], { w: 6 })
  d.text('73', 1520, 420, 50, { align: 'center' })
  d.text('checks', 1520, 470, 24, { align: 'center', caps: false, ink: PENCIL })
  d.text('from asking to seeing it:', 1680, 320, 26, { caps: false })
  d.box(1680, 350, 33 * 22, 34, { w: 5, r: 3 })
  d.text('33 min', 1680 + 33 * 22 + 14, 376, 24, { caps: false })
  d.box(1680, 410, 8.95 * 22, 34, { w: 5, r: 3 })
  d.text('8 min 57 s, by Thursday', 1680 + 8.95 * 22 + 14, 436, 24, { caps: false })
  d.text('“309 seconds” an iteration – Mon 5:03 pm', 1680, 510, 24, { caps: false, ink: PENCIL })
  d.text('“… something that takes ***MINUTES*** instead of ***SECONDS***?”', 1400, 630, 28, { caps: false })
  d.text('– Mon 5:43 pm', 1400, 666, 24, { caps: false, ink: PENCIL })

  // Tuesday: a camera on a jointed arm reads the screen pixel for pixel.
  d.text('Tue: a camera to see the screen', 1400, 770, 40, { caps: false })
  d.box(1440, 840, 380, 230, { w: 7, r: 8 })
  for (const [x, y] of [
    [1452, 852],
    [1784, 852],
    [1452, 1034],
    [1784, 1034],
  ]) {
    d.wash([[x, y], [x + 24, y], [x + 24, y + 24], [x, y + 24]], '#1d1814', 0.8)
    d.box(x, y, 24, 24, { w: 3.5 })
  }
  BANDS.forEach((c, i) => d.wash([[1500 + i * 46, 896], [1544 + i * 46, 896], [1544 + i * 46, 950], [1500 + i * 46, 950]], c, 0.7))
  for (let i = 0; i < 6; i++) d.wash([[1500 + i * 46, 980], [1544 + i * 46, 980], [1544 + i * 46, 1010], [1500 + i * 46, 1010]], '#1d1814', 0.12 + i * 0.14)
  d.poly([[1630, 860], [1630, 1050]], { w: 2.5 })
  d.poly([[1460, 965], [1800, 965]], { w: 2.5 })
  d.box(2150, 1076, 100, 30, { w: 6, r: 4 })
  d.tube([[2200, 1076], [2236, 990]], 18, { w: 5 })
  d.oval(2238, 984, 14, 14, { w: 5 })
  d.tube([[2238, 984], [2110, 930]], 18, { w: 5 })
  d.oval(2104, 926, 14, 14, { w: 5 })
  d.box(1990, 888, 104, 76, { w: 6, r: 12 })
  d.oval(1990, 926, 24, 24, { w: 5 })
  d.poly([[1966, 926], [1824, 862]], { w: 3, dash: [8, 8], ink: PENCIL })
  d.poly([[1966, 926], [1824, 1050]], { w: 3, dash: [8, 8], ink: PENCIL })
  d.text('3.6 camera pixels for every pixel on the screen', 1400, 1130, 24, { caps: false, ink: PENCIL })
  d.text('“This camera has 0 purpose aside from this task” – Tue 5:46 pm', 1400, 1190, 26, { caps: false })
  d.text('“This looks like what I see.” – 8:34 pm', 1400, 1230, 26, { caps: false })

  // Thursday just after midnight: screws.
  d.poly([[1450, 1340], [1550, 1340], [1508, 1384], [1492, 1384]], { w: 6 }, true)
  d.box(1490, 1384, 20, 120, { w: 5 })
  for (let k = 0; k < 6; k++) d.poly([[1488, 1400 + k * 18], [1512, 1410 + k * 18]], { w: 3 })
  d.poly([[1436, 1330], [1566, 1510]], { w: 6, ink: RED })
  d.poly([[1436, 1510], [1566, 1330]], { w: 6, ink: RED })
  d.box(1640, 1336, 90, 50, { w: 6, r: 4 })
  d.box(1670, 1346, 30, 18, { w: 3.5 })
  d.box(1675, 1386, 20, 120, { w: 5 })
  for (let k = 0; k < 6; k++) d.poly([[1673, 1402 + k * 18], [1697, 1412 + k * 18]], { w: 3 })
  d.shape([[1786, 1404, 'c'], [1760, 1376], [1764, 1354], [1778, 1348], [1786, 1360, 'c'], [1794, 1348], [1808, 1354], [1812, 1376]], { w: 5, ink: RED })
  d.text('“I hate countersunk (triangle head)', 1850, 1380, 28, { caps: false })
  d.text('screws. I love counterbored', 1850, 1418, 28, { caps: false })
  d.text('square heads.” – Thu 12:18 am', 1850, 1456, 28, { caps: false })

  // Friday: a printed tool presses a collet; it fits the hand.
  d.text('Fri: a tool that fits the hand', 1400, 1620, 40, { caps: false })
  d.tube([[1440, 1760], [1760, 1760]], 26, { w: 5 })
  d.box(1760, 1728, 22, 64, { w: 5 })
  d.box(1782, 1716, 180, 88, { w: 6, r: 14 })
  d.tube([[1962, 1760], [2060, 1760]], 26, { w: 5 })
  d.box(1730, 1680, 26, 130, { w: 6, r: 4 })
  d.tube([[1743, 1810], [1640, 1913]], 44, { w: 6, ends: true })
  d.text('6.55 mm slot, a handle at 45 degrees', 1800, 1880, 24, { caps: false, ink: PENCIL })
  d.text('“the “feel” I am going for is “fits in my hand”.” – Fri 2:44 am', 1400, 1980, 26, { caps: false })
  d.text('“The push connect tool we just printed worked so well that I’ve reconsidered …” – 9:39 pm', 1400, 2030, 24, { caps: false })
})
