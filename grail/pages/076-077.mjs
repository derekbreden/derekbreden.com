// Week 38: Saturday 21 to Friday 27 November 2026. Saturday split clips guide the tube bends and
// the rear corner holds its three fittings. Overnight a kitchen-sink lab pours 72 blind servings
// of syrup. Sunday to Tuesday a rocking cover is settled by raised wing tips, and an open-sided
// coupon shows the snap in section until three dots win. The faucet is timed at 12 oz in 8.1 s.
// Friday each WAGO pocket gets one support tree. Derek's words are from that week's sessions.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { glass } from '../kit/cast.mjs'

const COLA = '#5b2c17',
  DARK = '#2a2622',
  LIGHT = '#ece6da'

export default spread((d) => {
  // A cover seen end-on, with n diamonds along its top.
  const cover = (x, y, n) => {
    d.arc(x, y, 80, 50, 180, 360, { w: 6 })
    d.poly([[x - 80, y], [x + 80, y]], { w: 5 })
    for (let k = 0; k < n; k++) {
      const cx = x + (k - (n - 1) / 2) * 34
      d.poly([[cx, y - 66], [cx + 10, y - 56], [cx, y - 46], [cx - 10, y - 56]], { w: 3.5 }, true)
    }
    d.arc(x, y + 6, 100, 30, 20, 70, { w: 3, op: 0.5 })
    d.arc(x, y + 6, 100, 30, 110, 160, { w: 3, op: 0.5 })
  }

  // ---------------------------------------------------------------- left page
  d.text('wk 38', 100, 215, 130)
  d.text('Nov 21 – 27', 104, 300, 54)
  d.text('“a final draft ready to ship to customers attempt', 560, 160, 26, { caps: false })
  d.text('- not a rough draft prototype try things attempt.”', 560, 196, 26, { caps: false })
  d.text('– Thu 11:07 pm', 560, 232, 22, { caps: false, ink: PENCIL })

  // Saturday: clips that guide the bends; the rear corner holds its fittings.
  d.text('Sat: clips for the bends', 100, 420, 40, { caps: false })
  d.tube([[150, 640], [300, 640], [340, 620], [360, 580], [360, 480]], 30, { w: 5 })
  d.box(290, 590, 90, 70, { w: 5, r: 10 })
  d.poly([[335, 590], [335, 660]], { w: 3 })
  d.text('a split clip,', 420, 560, 22, { caps: false, ink: PENCIL })
  d.text('a quarter turn', 420, 590, 22, { caps: false, ink: PENCIL })
  d.poly([[660, 700], [660, 480], [1000, 480]], { w: 7 })
  for (const [x, y, w, h] of [[690, 520, 70, 90], [800, 510, 80, 70], [910, 520, 60, 110]]) {
    d.box(x, y, w, h, { w: 5, r: 10 })
    d.tube([[x + w / 2, y + h], [x + w / 2, y + h + 50]], 18, { w: 4 })
  }
  d.text('the meter, the Pisco, the ASSE', 830, 730, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('“It worked. I have a full video for you on the desktop as loose.mp4”', 100, 810, 26, { caps: false })
  d.text('– Sat 9:52 pm, the rear corner', 100, 846, 22, { caps: false, ink: PENCIL })

  // Saturday night to Sunday: a kitchen-sink lab, 72 blind servings.
  d.text('Sat night–Sun: 72 blind pours', 100, 950, 40, { caps: false })
  d.poly([[160, 1060], [176, 1230], [300, 1230], [316, 1060]], { w: 6 })
  d.wash([[166, 1120], [310, 1120], [300, 1226], [176, 1226]], COLA, 0.7)
  for (let k = 0; k < 4; k++) d.poly([[290, 1090 + k * 34], [312, 1090 + k * 34]], { w: 3, ink: RED })
  d.box(150, 1236, 180, 24, { w: 5, r: 4 })
  d.box(380, 1050, 60, 44, { w: 5, r: 8 })
  d.oval(380, 1072, 14, 14, { w: 4 })
  d.poly([[410, 1094], [440, 1230]], { w: 4 })
  d.poly([[366, 1072], [320, 1100]], { w: 3, dash: [6, 6], ink: PENCIL })
  for (const [x, label, dir] of [[560, 'A: out', -1], [720, 'B: back', 1]]) {
    d.oval(x, 1150, 50, 50, { w: 6 })
    d.oval(x, 1150, 20, 20, { w: 4 })
    d.text(label, x, 1240, 22, { align: 'center', caps: false })
    d.arrow(dir < 0 ? [[x - 60, 1110], [x - 180, 1090]] : [[x - 180, 1180], [x - 60, 1170]], { w: 3.5, head: 10 })
  }
  d.text('mean error', 880, 1080, 22, { caps: false, ink: PENCIL })
  d.box(880, 1100, 0.65 * 100, 30, { w: 5 })
  d.text('0.65 mL', 880 + 65 + 12, 1124, 22, { caps: false })
  d.box(880, 1150, 2.35 * 100, 30, { w: 3, ink: PENCIL })
  d.text('2.35, the old way', 880, 1210, 22, { caps: false, ink: PENCIL })
  d.text('11 of 12 kinds of pour passed', 880, 1250, 22, { caps: false })
  d.text('“Please turn off the beeps.” – Sun 3:23 am', 100, 1380, 28, { caps: false })

  // Sunday to Tuesday: the cover that rocked.
  d.text('Sun–Tue: the cover that rocked', 100, 1490, 40, { caps: false })
  cover(220, 1650, 1)
  cover(440, 1650, 2)
  cover(660, 1650, 3)
  d.oval(440, 1600, 110, 90, { w: 4, ink: RED })
  d.text('“If you made me pick one of these,', 820, 1580, 26, { caps: false })
  d.text('I would pick two-diamond.”', 820, 1616, 26, { caps: false })
  d.text('– Sun 6:08 pm', 820, 1652, 22, { caps: false, ink: PENCIL })
  d.text('then raised flat wing tips, 0.90 mm across, +0.20 or +0.40 mm:', 100, 1760, 22, { caps: false, ink: PENCIL })
  d.text('“The +0.20 mm cover is great. Works very well, more than just good enough.”', 100, 1810, 24, { caps: false })
  d.text('– Mon 11:12 pm', 100, 1844, 22, { caps: false, ink: PENCIL })

  // ---------------------------------------------------------------- right page
  // Tuesday to Thursday: an open-sided coupon shows the snap; three dots win.
  d.text('Tue–Thu: the snap, seen from the side', 1400, 215, 40, { caps: false })
  for (let i = 0; i < 3; i++) {
    const x = 1470 + i * 200
    d.poly([[x - 60, 460], [x - 60, 300], [x - 30, 300], [x - 30, 420], [x + 30, 420], [x + 30, 300], [x + 60, 300], [x + 60, 460]], { w: 5 })
    d.poly([[x + 30, 330], [x + 44, 340], [x + 30, 352]], { w: 4 })
    for (let k = 0; k <= i; k++) d.oval(x - 20 + k * 20, 480, 5, 5, { w: 6 })
    if (i === 2) d.line([[x + 70, 300], [x + 82, 316], [x + 106, 284]], { w: 6 })
  }
  d.oval(2120, 360, 80, 80, { w: 6 })
  d.poly([[2176, 416], [2240, 480]], { w: 9 })
  d.text('“This fit is firm and holds well. But it is not perfect.” – Tue 7:43 pm', 1400, 570, 24, { caps: false })
  for (let i = 0; i < 5; i++) {
    const x = 1480 + i * 130
    d.arc(x, 680, 50, 32, 180, 360, { w: 5 })
    d.poly([[x - 50, 680], [x + 50, 680]], { w: 4 })
    d.line([[x - 14, 704], [x - 4, 716], [x + 16, 694]], { w: 5 })
  }
  d.text('the three-dot snap, in all five mounts', 2130, 690, 22, { caps: false, ink: PENCIL })
  d.text('“The water regulator fit very well.” – Thu 11:07 pm', 1400, 790, 26, { caps: false })

  // Wednesday: the faucet, timed.
  d.text('Wed: 12 oz in 8.1 s', 1400, 900, 40, { caps: false })
  glass(d, 1500, 1160, 190, { wash: '#d9d2c0', washOp: 0.5 })
  d.oval(1680, 1070, 56, 56, { w: 6 })
  d.box(1668, 1000, 24, 14, { w: 4, r: 3 })
  d.poly([[1680, 1070], [1712, 1042]], { w: 4 })
  d.text('8.1 s', 1680, 1170, 24, { align: 'center', caps: false })
  d.box(1800, 1010, 220, 110, { w: 5, r: 8 })
  d.text('F=23*Q', 1910, 1076, 30, { align: 'center' })
  d.text('about 44 mL a second; the meter says 1,380 pulses a liter,', 1800, 1170, 22, { caps: false, ink: PENCIL })
  d.text('where the pump test had assumed 2,280', 1800, 1200, 22, { caps: false, ink: PENCIL })

  // Wednesday night: the screen, with fewer words.
  d.text('Wed night: the screen, fewer words', 1400, 1320, 40, { caps: false })
  d.wash([[1446, 1386], [1774, 1386], [1774, 1574], [1446, 1574]], DARK, 0.88)
  d.box(1440, 1380, 340, 200, { w: 7, r: 12 })
  d.text('62°F', 1540, 1500, 44, { align: 'center', caps: false, ink: LIGHT })
  d.text('2:05', 1690, 1500, 44, { align: 'center', caps: false, ink: LIGHT })
  for (const a of [0, 60, 120]) d.at(1610, 1430, 1, a, () => d.poly([[-16, 0], [16, 0]], { w: 3, ink: LIGHT }))
  d.text('“I like the 62°F and 2:05, but I’d like to do without', 1820, 1420, 24, { caps: false })
  d.text('“Settings” and “Tank” and “Cooling starts in”.”', 1820, 1454, 24, { caps: false })
  d.text('– Wed 11:46 pm', 1820, 1488, 22, { caps: false, ink: PENCIL })

  // Friday: one support tree per WAGO pocket.
  d.text('Fri: one tree per pocket', 1400, 1680, 40, { caps: false })
  for (let i = 0; i < 4; i++) {
    const x = 1460 + i * 150
    d.poly([[x, 1760], [x, 1880], [x + 110, 1880], [x + 110, 1760]], { w: 5 })
    d.poly([[x + 55, 1880], [x + 55, 1830]], { w: 5 })
    d.poly([[x + 55, 1830], [x + 25, 1790]], { w: 3.5 })
    d.poly([[x + 55, 1830], [x + 85, 1790]], { w: 3.5 })
    d.poly([[x + 10, 1786], [x + 100, 1786]], { w: 3, ink: PENCIL })
  }
  d.text('“Oh! Well they’re missing supports then!” – Fri 3:00 am', 1400, 1950, 26, { caps: false })
  d.text('“Regarding the 5 way fit of the last print, it is good enough.” – Fri 11:20 pm', 1400, 1994, 24, { caps: false })
})
