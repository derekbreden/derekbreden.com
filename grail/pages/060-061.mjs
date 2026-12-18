// Week 30: Saturday 26 September to Friday 2 October 2026. Sunday night Derek asks for a way to
// hold the welding gun the same way every time. Monday the screen's cover is shaken apart, then
// holds at 0.75 mm. Tuesday the raised ink prints face up, the best yet. Midweek snap covers hide
// the handholds' rough ceilings and the bottom halves print. Friday a cradle for a funnel you lift
// out takes four tries, the phone jack gives way to four pogo pins, and a float is stopped.
// Derek's words are from that week's sessions.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { phone } from '../kit/cast.mjs'

const DARK = '#2a2622',
  LIGHT = '#ece6da'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 30', 100, 215, 130)
  d.text('Sep 26 – Oct 2', 104, 300, 54)
  d.text('“What I’m really seeking', 680, 175, 32, { caps: false })
  d.text('here is repeatability.”', 680, 218, 32, { caps: false })
  d.text('– Sun 10:38 pm', 680, 258, 24, { caps: false, ink: PENCIL })

  // Sunday to Tuesday: the welding gun, hung so it is held the same way every time.
  d.text('Sun–Tue: holding the welding gun steady', 100, 420, 40, { caps: false })
  d.box(140, 460, 460, 300, { w: 6, r: 4 })
  for (let i = 0; i < 10; i++) for (let j = 0; j < 6; j++) d.oval(166 + i * 46, 486 + j * 50, 4, 4, { w: 3, op: 0.5 })
  for (const hx of [262, 446]) {
    d.line([[hx, 520], [hx, 548], [hx + 14, 560]], { w: 5 })
    d.line([[hx + 6, 556], [hx + 10, 600], [hx + 2, 640], [hx + 12, 664]], { w: 4, ink: RED })
  }
  d.box(250, 664, 230, 64, { w: 7, r: 24 })
  d.poly([[300, 728], [290, 800], [332, 800], [344, 728]], { w: 6 }, true)
  d.tube([[480, 696], [600, 760]], 24, { w: 5, ends: true })
  d.line([[250, 696], [200, 720], [170, 790], [160, 860]], { w: 6 })
  d.box(640, 760, 230, 84, { w: 6, r: 6 })
  d.oval(640, 802, 14, 42, { w: 6 })
  for (const a of [150, 190, 230, 270]) d.poly([[614, 772], [614 + 26 * Math.cos((a * Math.PI) / 180), 772 + 26 * Math.sin((a * Math.PI) / 180)]], { w: 3, ink: RED })
  d.text('the gun at 45, 30 and -15 degrees', 680, 890, 22, { caps: false, ink: PENCIL })
  d.text('“If I learn the skill on my own, how to hold the gun, how to release,', 100, 960, 26, { caps: false })
  d.text('then I become the bottleneck.” – Sun 10:38 pm', 100, 996, 26, { caps: false })
  d.text('“…only requiring my intervention when it knocks something over.” – Tue 9:42 pm', 100, 1046, 24, { caps: false })

  // Monday: shake it.
  d.text('Mon: the shake test', 100, 1130, 40, { caps: false })
  d.box(180, 1260, 280, 190, { w: 7, r: 10 })
  d.box(220, 1300, 200, 110, { w: 4, r: 4 })
  d.at(260, 1240, 1, -12, () => d.box(-100, -50, 200, 110, { w: 5, r: 10 }))
  d.poly([[140, 1214], [112, 1200]], { w: 3.5, op: 0.6 })
  d.poly([[156, 1190], [134, 1170]], { w: 3.5, op: 0.6 })
  d.arc(470, 1356, 30, 60, -50, 50, { w: 4 })
  d.arc(470, 1356, 52, 86, -40, 40, { w: 4 })
  d.arc(170, 1356, 30, 60, 130, 230, { w: 4 })
  d.arc(170, 1356, 52, 86, 140, 220, { w: 4 })
  d.text('0.5 mm reach: “workable”, 1:27 am', 600, 1250, 26, { caps: false })
  d.text('then it fell apart, 1:36 am', 600, 1290, 26, { caps: false, ink: RED })
  d.text('0.75 mm: it holds, 2:39 pm', 600, 1350, 26, { caps: false })
  d.text('“Okay, changed my mind, I shook it a bit and it fell apart.” – Mon 1:36 am', 100, 1520, 26, { caps: false })
  d.text('“Snaps clean, no noticeable bow, and shake test passes.” – Mon 2:39 pm', 100, 1560, 26, { caps: false })
  d.text('both printers on one circuit: start them 3 minutes apart', 100, 1606, 22, { caps: false, ink: PENCIL })

  // Tuesday: the white ink lined up, then the nameplate face up.
  d.text('Tue: raised ink, face up', 100, 1700, 40, { caps: false })
  for (let i = 0; i < 15; i++) {
    const x = 110 + i * 64,
      y = 1740,
      dx = ((i % 5) - 2) * 4,
      dy = (Math.floor(i / 5) - 1) * 4
    d.wash([[x, y], [x + 48, y], [x + 48, y + 48], [x, y + 48]], DARK, 0.85)
    d.wash([[x + 14 + dx, y + 14 + dy], [x + 34 + dx, y + 14 + dy], [x + 34 + dx, y + 34 + dy], [x + 14 + dx, y + 34 + dy]], LIGHT, 0.95)
    if (i === 7 || i === 11) {
      d.oval(x + 24, y + 24, 38, 38, { w: 4, ink: RED })
      d.text(String(i + 1), x + 24, y + 96, 22, { align: 'center', caps: false, ink: RED })
    }
  }
  d.text('the white moved -0.50 mm in X and +0.70 mm in Y', 100, 1880, 22, { caps: false, ink: PENCIL })
  d.text('“The lettering/ink looks incredible btw, like the best I’ve seen any', 100, 1960, 26, { caps: false })
  d.text('“ink” in 0.4 mm PET-GF so far.” – Tue 7:08 pm', 100, 1996, 26, { caps: false })
  d.text('“(should really rename that guy Mark1 shouldn’t I?)” – Tue 5:13 pm', 100, 2040, 22, { caps: false, ink: PENCIL })

  // ---------------------------------------------------------------- right page
  // Wednesday and Thursday: snap covers over rough handhold ceilings; the bottom halves print.
  d.text('Wed–Thu: covers for the rough ceilings', 1400, 215, 40, { caps: false })
  d.box(1440, 290, 360, 230, { w: 6 })
  d.box(1500, 360, 240, 100, { w: 5, r: 30 })
  const rough = []
  for (let k = 0; k <= 22; k++) rough.push([1512 + k * 10, 372 + (k % 2) * 12])
  d.poly(rough, { w: 3 })
  d.box(1512, 412, 216, 22, { w: 5, r: 8 })
  d.arrow([[1620, 480], [1620, 440]], { w: 4, head: 12 })
  d.text('front-bottom: about 18.7 h, 599.8 g', 1860, 320, 24, { caps: false })
  d.box(1860, 336, 18.7 * 30, 30, { w: 4.5, r: 3 })
  d.text('back-bottom: about 20.9 h', 1860, 430, 24, { caps: false })
  d.box(1860, 446, 20.9 * 30, 30, { w: 4.5, r: 3 })

  // Thursday: a foot from the faucet, out of range.
  d.text('Thu: out of range, a foot away', 1400, 640, 40, { caps: false })
  d.box(1440, 900, 110, 30, { w: 6, r: 6 })
  d.tube([[1480, 900], [1480, 790], [1500, 756], [1540, 744], [1580, 762], [1592, 800]], 30, { w: 5 })
  phone(d, 1820, 820, 0.6, 'worried')
  d.poly([[1610, 960], [1770, 960]], { w: 3 })
  d.poly([[1610, 948], [1610, 972]], { w: 3 })
  d.poly([[1770, 948], [1770, 972]], { w: 3 })
  d.text('1 ft', 1690, 1000, 24, { align: 'center', caps: false })
  d.balloon(1900, 690, 260, 80, 1860, 760, { w: 4 })
  d.text('out of range', 2030, 742, 26, { align: 'center', caps: false })
  d.text('fixed by Thursday morning', 1940, 860, 22, { caps: false, ink: PENCIL })

  // Friday: a cradle for the lift-out funnel, in four tries.
  d.text('Fri: a cradle for the funnel, four tries', 1400, 1100, 40, { caps: false })
  const tries = [
    ['11.24 mm', ['“It inserted', 'pretty easily.”'], '4:46 pm'],
    ['9.24 mm', ['“This one', 'snapped.”'], '5:57 pm'],
    ['12.24 mm', ['“Very good.”'], '7:24 pm'],
    ['12.49 mm', ['“Alright, I think', 'we’re good here.”'], '8:36 pm'],
  ]
  tries.forEach(([wing, words, when], i) => {
    const cx = 1530 + i * 260
    d.poly([[cx - 84, 1160], [cx - 62, 1172], [cx - 62, 1270], [cx + 62, 1270], [cx + 62, 1172], [cx + 84, 1160]], { w: 6 })
    d.oval(cx, 1226, 30, 30, { w: 5 })
    if (i === 1) d.line([[cx - 64, 1190], [cx - 52, 1204], [cx - 66, 1218], [cx - 54, 1232]], { w: 4, ink: RED })
    d.text(wing, cx, 1310, 22, { align: 'center', caps: false, ink: PENCIL })
    words.forEach((w, k) => d.text(w, cx, 1352 + k * 30, 22, { align: 'center', caps: false }))
    d.text(when, cx, 1352 + words.length * 30, 20, { align: 'center', caps: false, ink: PENCIL })
  })

  // Wednesday to Friday: the funnel lifts off its stub; no clamp.
  d.text('Wed–Fri: a funnel you lift out', 1400, 1520, 40, { caps: false })
  d.oval(1500, 1650, 50, 50, { w: 6 })
  d.box(1542, 1628, 40, 44, { w: 5, r: 4 })
  for (const a of [200, 240, 280, 320]) d.poly([[1500 + 40 * Math.cos((a * Math.PI) / 180), 1650 + 40 * Math.sin((a * Math.PI) / 180)], [1500 + 50 * Math.cos((a * Math.PI) / 180), 1650 + 50 * Math.sin((a * Math.PI) / 180)]], { w: 3 })
  d.poly([[1430, 1580], [1600, 1720]], { w: 6, ink: RED })
  d.poly([[1430, 1720], [1600, 1580]], { w: 6, ink: RED })
  d.poly([[1680, 1570], [1880, 1570], [1800, 1680], [1800, 1716], [1760, 1716], [1760, 1680]], { w: 6 }, true)
  d.box(1766, 1740, 28, 50, { w: 5 })
  d.arrow([[1920, 1720], [1920, 1590]], { w: 5, head: 16 })
  d.text('300, 600, 300, then 456 mL', 1980, 1640, 26, { caps: false })
  d.text('“I like no moving parts.” – Wed 11:36 pm', 1980, 1700, 26, { caps: false })

  // Friday night: four pogo pins for the phone jack; a float that will not stick.
  d.box(1450, 1870, 90, 60, { w: 5, r: 4 })
  d.box(1420, 1884, 30, 32, { w: 4 })
  d.poly([[1430, 1850], [1560, 1950]], { w: 5, ink: RED })
  d.poly([[1430, 1950], [1560, 1850]], { w: 5, ink: RED })
  d.arrow([[1580, 1900], [1630, 1900]], { w: 4, head: 14 })
  d.box(1650, 1860, 60, 80, { w: 5, r: 4 })
  d.box(1726, 1860, 60, 80, { w: 5, r: 4 })
  for (let k = 0; k < 4; k++) {
    const y = 1872 + k * 18
    d.poly([[1710, y], [1724, y]], { w: 3.5 })
    d.oval(1724, y, 3, 3, { w: 3 })
  }
  d.text('four pogo pins', 1718, 1984, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('“I stopped it.” – Fri 10:45 pm', 1860, 1900, 30, { caps: false })
  d.text('a float whose first lines would not stick', 1860, 1946, 22, { caps: false, ink: PENCIL })
})
