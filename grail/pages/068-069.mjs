// Week 34: Saturday 24 to Friday 30 October 2026. The black faucet, its display dropped 4.5 mm, is
// approved on Sunday, gap and all; its three tube openings look like a surprised face. Saturday
// night Derek asks why the pumps slide out at all, and they are fixed in the bay. The clear
// reservoirs hold water once the overlap goes to 50 percent. Monday 5.2 mm wins for every
// threaded pass-through. Tuesday the cold-core shell prints for 31 hours and keeps a seam. Thursday
// is scanning night. Friday the bottle need only tip past level. Derek's words are from that
// week's sessions.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { phone } from '../kit/cast.mjs'

const FLUID = '#4f7fb0',
  ICE = '#DCE6FF',
  DARK = '#2a2622',
  LIGHT = '#ece6da',
  PUTTY = '#bdb6aa'

const ring = (cx, cy, rx, ry, n = 36) => Array.from({ length: n + 1 }, (_, i) => [cx + rx * Math.cos((i / n) * Math.PI * 2), cy + ry * Math.sin((i / n) * Math.PI * 2)])

export default spread((d) => {
  // A bottle, its middle at (0, 0) in its own frame, neck up.
  const bottle = () => {
    d.poly([[-40, 80], [-40, -40], [-30, -60], [-12, -70], [-12, -100], [12, -100], [12, -70], [30, -60], [40, -40], [40, 80]], { w: 5 }, true)
    d.box(-15, -112, 30, 12, { w: 4, r: 3 })
  }

  // ---------------------------------------------------------------- left page
  d.text('wk 34', 100, 215, 130)
  d.text('Oct 24 – 30', 104, 300, 54)
  d.text('“So our goal is 10 years.', 680, 160, 32, { caps: false })
  d.text('And I take that pretty', 680, 202, 32, { caps: false })
  d.text('seriously.” – Wed 10:02 pm', 680, 244, 32, { caps: false })

  // Saturday and Sunday: the black faucet, approved; seen end-on it looks surprised.
  d.text('Sat–Sun: the black faucet, approved', 100, 420, 40, { caps: false })
  d.wash([[156, 516], [444, 516], [444, 774], [156, 774]], DARK, 0.88)
  d.box(150, 510, 300, 270, { w: 7, r: 22 })
  d.box(176, 488, 248, 30, { w: 5, r: 6 })
  d.oval(300, 660, 108, 104, { w: 4, ink: LIGHT, op: 0.6 })
  for (const [cx, cy, rx, ry] of [[262, 616, 24, 22], [338, 616, 24, 22], [300, 704, 40, 46]]) {
    d.wash(ring(cx, cy, rx, ry), LIGHT, 0.95)
    d.oval(cx, cy, rx * 0.55, ry * 0.55, { w: 4 })
  }
  d.arrow([[500, 470], [500, 520]], { w: 4, head: 12 })
  d.text('the display, 4.5 mm lower', 530, 506, 22, { caps: false, ink: PENCIL })
  d.text('three tubes, one face', 530, 690, 22, { caps: false, ink: PENCIL })
  d.text('“There’s still a gap ... It’s fine. It’s good enough.” – Sun 3:33 pm', 100, 860, 28, { caps: false })

  // Saturday night: the pumps stop sliding out.
  d.text('Sat 10:39 pm: why do the pumps slide out?', 100, 970, 40, { caps: false })
  d.poly([[140, 1140], [440, 1140]], { w: 4, dash: [10, 8], ink: PENCIL })
  d.poly([[140, 1170], [440, 1170]], { w: 4, dash: [10, 8], ink: PENCIL })
  d.box(240, 1030, 200, 120, { w: 4, r: 8, dash: [10, 8], ink: PENCIL })
  for (const cx of [292, 388]) d.oval(cx, 1090, 34, 34, { w: 3.5, dash: [8, 6], ink: PENCIL })
  d.arrow([[460, 1090], [530, 1090]], { w: 4, head: 12, ink: PENCIL })
  d.poly([[620, 1020], [620, 1170], [960, 1170], [960, 1020]], { w: 7 })
  for (const x0 of [650, 800]) {
    d.box(x0, 1060, 130, 106, { w: 6, r: 16 })
    d.oval(x0 + 65, 1113, 32, 32, { w: 4.5 })
    for (const [sx, sy] of [[x0 + 10, 1072], [x0 + 120, 1072]]) {
      d.poly([[sx - 6, sy - 6], [sx + 6, sy + 6]], { w: 3 })
      d.poly([[sx + 6, sy - 6], [sx - 6, sy + 6]], { w: 3 })
    }
  }
  d.text('fixed in the bay by 11:28 pm', 790, 1210, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('“So please convince me, why do we bother with a slide out pump cartridge?”', 100, 1270, 26, { caps: false })

  // Sunday and Monday: until the clear reservoirs hold water.
  d.text('Sun–Mon: until the reservoirs hold', 100, 1380, 40, { caps: false })
  d.arc(250, 1560, 110, 110, 180, 360, { w: 6 })
  for (const [v, a] of [[30, 200], [40, 270], [50, 340]]) {
    const t = (a * Math.PI) / 180
    d.poly([[250 + 96 * Math.cos(t), 1560 + 96 * Math.sin(t)], [250 + 110 * Math.cos(t), 1560 + 110 * Math.sin(t)]], { w: 4 })
    d.text(String(v), 250 + 136 * Math.cos(t), 1568 + 136 * Math.sin(t), 22, { align: 'center', caps: false })
  }
  d.arrow([[250, 1560], [250 + 84 * Math.cos((340 * Math.PI) / 180), 1560 + 84 * Math.sin((340 * Math.PI) / 180)]], { w: 5, head: 14, ink: RED })
  d.text('overlap, percent', 250, 1600, 22, { align: 'center', caps: false, ink: PENCIL })
  for (const [x, label] of [[520, 'the older sibling'], [720, 'the new one']]) {
    d.wash([[x, 1440], [x + 140, 1440], [x + 140, 1590], [x, 1590]], ICE, 0.45)
    d.wash([[x + 6, 1490], [x + 134, 1490], [x + 134, 1584], [x + 6, 1584]], FLUID, 0.35)
    d.box(x, 1440, 140, 150, { w: 5, r: 4 })
    d.text(label, x + 70, 1626, 22, { align: 'center', caps: false, ink: PENCIL })
  }
  d.text('“It is holding water along with its older sibling that is still holding water.”', 100, 1690, 24, { caps: false })
  d.text('– Sun 12:28 am; at 30 percent a drop showed after 2 hours, so 50', 100, 1724, 22, { caps: false, ink: PENCIL })

  // Monday: nine bores, one choice.
  d.text('Mon: nine bores for an M5', 100, 1820, 40, { caps: false })
  for (let i = 0; i < 9; i++) {
    const v = 4.8 + i * 0.1,
      x = 150 + i * 92
    d.oval(x, 1900, v * 5, v * 5, { w: 4.5 })
    if (i === 4) d.oval(x, 1900, 38, 38, { w: 4, ink: RED })
    if (i === 0 || i === 4 || i === 8) d.text(v.toFixed(1), x, 1964, 22, { align: 'center', caps: false, ink: i === 4 ? RED : PENCIL })
  }
  d.text('“5.2 is my choice for all threaded pass throughs. Make it so.” – Mon 9:59 pm', 100, 2030, 26, { caps: false })

  // ---------------------------------------------------------------- right page
  // Tuesday and Wednesday: the cold-core shell, one long print, one seam.
  d.text('Tue–Wed: the shell, and its seam', 1400, 215, 40, { caps: false })
  d.box(1440, 280, 450, 340, { w: 7, r: 30 })
  d.line([[1760, 290], [1766, 340], [1758, 400], [1766, 460], [1758, 520], [1764, 610]], { w: 4, ink: RED })
  d.arrow([[1830, 360], [1778, 380]], { w: 3.5, head: 10, ink: RED })
  for (const x of [1560, 1640]) d.oval(x, 570, 14, 14, { w: 4 })
  d.text('one print: 31 h 37 min, 1,449.9 g, 889 layers', 1440, 664, 22, { caps: false, ink: PENCIL })
  d.poly([[1960, 420], [2140, 420], [2140, 452], [2250, 452], [2250, 420], [2440, 420]], { w: 5 })
  for (let k = 0; k < 7; k++) d.oval(2160 + k * 14, 440, 3, 3, { w: 3, ink: RED })
  d.text('a groove for the seam,', 1960, 500, 22, { caps: false, ink: PENCIL })
  d.text('9.5 mm wide, 1.5 deep:', 1960, 530, 22, { caps: false, ink: PENCIL })
  d.text('888 of 889 layers start in it', 1960, 560, 22, { caps: false, ink: PENCIL })
  d.text('“This will work, but just make a note of the pretty obvious visual defect', 1400, 730, 24, { caps: false })
  d.text('we have there.” – Wed 11:58 am', 1400, 764, 24, { caps: false })
  d.text('“Your goal is simple, not complex. Less awkwardness. Overall beauty.', 1400, 820, 24, { caps: false })
  d.text('Individual beauty.” – Mon 11:38 pm', 1400, 854, 24, { caps: false })

  // Tuesday: hold the phone to the faucet, like at a card reader.
  d.text('Tue: tap to trust', 1400, 960, 40, { caps: false })
  d.wash([[1446, 1026], [1734, 1026], [1734, 1194], [1446, 1194]], DARK, 0.88)
  d.box(1440, 1020, 300, 180, { w: 7, r: 16 })
  d.box(1470, 1044, 240, 100, { w: 4, r: 6, ink: LIGHT })
  d.text('Trust this', 1590, 1086, 24, { align: 'center', caps: false, ink: LIGHT })
  d.text('iPhone?', 1590, 1120, 24, { align: 'center', caps: false, ink: LIGHT })
  for (const r of [30, 52]) d.arc(1820, 1110, r, r * 1.3, 150, 210, { w: 4 })
  phone(d, 1910, 1110, 0.6, 'happy')
  d.text('a study for the app', 2000, 1060, 22, { caps: false, ink: PENCIL })
  d.text('and How Carbonation Works,', 2000, 1130, 22, { caps: false, ink: PENCIL })
  d.text('102 s, on YouTube Tue', 2000, 1162, 22, { caps: false, ink: PENCIL })

  // Thursday: scanning night.
  d.text('Thu: scanning night', 1400, 1300, 40, { caps: false })
  d.wash([[1546, 1386], [1654, 1386], [1654, 1514], [1546, 1514]], PUTTY, 0.7)
  d.box(1540, 1380, 120, 140, { w: 6, r: 14 })
  d.box(1585, 1352, 30, 28, { w: 5, r: 4 })
  d.tube([[1494, 1440], [1540, 1440]], 30, { w: 5, ends: true })
  d.tube([[1660, 1440], [1706, 1440]], 30, { w: 5, ends: true })
  d.arc(1600, 1530, 150, 30, 0, 180, { w: 6 })
  d.arc(1600, 1530, 150, 30, 180, 236, { w: 6 })
  d.arc(1600, 1530, 150, 30, 304, 360, { w: 6 })
  d.arc(1600, 1560, 190, 44, 50, 130, { w: 4 })
  d.text('“...the ASSE which I have painted', 1790, 1390, 24, { caps: false })
  d.text('and puttied and framed and rotating', 1790, 1424, 24, { caps: false })
  d.text('and ready for you.” – Thu 5:58 pm', 1790, 1458, 24, { caps: false })
  d.text('686 frames for it, 1,191 for its chain', 1790, 1512, 22, { caps: false, ink: PENCIL })

  // Friday: the bottle in the guide only tips past level.
  d.text('Fri: tip the bottle, just past level', 1400, 1650, 40, { caps: false })
  d.at(1500, 1840, 1, 180, bottle)
  d.poly([[1430, 1730], [1570, 1960]], { w: 5, ink: RED })
  d.poly([[1570, 1730], [1430, 1960]], { w: 5, ink: RED })
  d.text('upside down: 233 mm', 1500, 2000, 22, { align: 'center', caps: false, ink: PENCIL })
  d.at(1760, 1850, 1, 110, bottle)
  d.line([[1856, 1880], [1868, 1896], [1894, 1862]], { w: 6 })
  d.text('tipped 20 past level', 1760, 2000, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('“who is going to', 1990, 1790, 30, { caps: false })
  d.text('actually turn the bottle', 1990, 1830, 30, { caps: false })
  d.text('completely vertical”', 1990, 1870, 30, { caps: false })
  d.text('– Fri 5:01 pm', 1990, 1910, 22, { caps: false, ink: PENCIL })
  d.text('a 10 in sink basin leaves about 141 mm', 1990, 1960, 22, { caps: false, ink: PENCIL })
})
