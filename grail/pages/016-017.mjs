// Week 8: Saturday 25 April to Friday 1 May 2026. 266 commits, 127 of them between midnight and
// 5 am. An agent's three-floor cold core is deleted Saturday night and Derek starts it again on
// Sunday from one disc, a feature at a time. Monday he measures the Touch-Flo faucet body and
// writes "Add lever". Tuesday's misprints are bisected to the wedge ring; Thursday the exhaust
// fan goes on. The faucet shroud grows zone by zone into a gooseneck. Thursday is tapping and
// the first leak-free welded vessel; Friday the project folder is renamed homesodamachine.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { agent } from '../kit/cast.mjs'

const BRASS = '#c79a3c',
  STEEL = '#9aa3ab'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 8', 100, 215, 130)
  d.text('Apr 25 – May 1', 104, 300, 54)

  // A day's 24 hours: 127 of the week's 266 commits came between midnight and 5 am.
  const C = [940, 250],
    R = 150
  d.oval(C[0], C[1], R, R, { w: 7 })
  const sector = [[C[0], C[1]]]
  for (let h = 0; h <= 5; h += 0.25) {
    const a = ((h / 24) * 360 - 90) * (Math.PI / 180)
    sector.push([C[0] + (R - 8) * Math.cos(a), C[1] + (R - 8) * Math.sin(a)])
  }
  d.hatch(sector, { angle: 30, gap: 12, w: 3.5 })
  for (let h = 0; h < 24; h += 3) {
    const a = ((h / 24) * 360 - 90) * (Math.PI / 180)
    d.poly([[C[0] + R * Math.cos(a), C[1] + R * Math.sin(a)], [C[0] + (R - 16) * Math.cos(a), C[1] + (R - 16) * Math.sin(a)]], { w: 4 })
    d.text(h === 0 ? 'midnight' : `${h}`, C[0] + (R + 30) * Math.cos(a), C[1] + (R + 30) * Math.sin(a) + 10, 24, { align: 'center', caps: false })
  }
  d.text('127 of 266 commits:', 560, 440, 32, { caps: false })
  d.text('midnight to 5 am', 560, 480, 32, { caps: false })

  // Saturday night the agent's cold core goes; Sunday it starts again from one disc.
  d.text('Sun 11:01 am: the cold core, from one disc', 100, 610, 40, { caps: false })
  for (let k = 0; k < 3; k++) {
    d.box(140 + k * 8, 860 - k * 90, 200 - k * 16, 80, { w: 5, r: 6 })
    d.poly([[150 + k * 8, 840 - k * 90], [330 - k * 8, 860 - k * 90]], { w: 3, ink: PENCIL })
  }
  d.poly([[110, 660], [370, 960]], { w: 7, ink: RED })
  d.poly([[110, 960], [370, 660]], { w: 7, ink: RED })
  d.text('849 lines, Sat 11:49 pm', 110, 1010, 28, { caps: false, ink: PENCIL })
  d.arrow([[400, 830], [460, 830]], { w: 5, head: 20 })
  d.oval(560, 830, 90, 18, { w: 7 })
  d.text('141 × 1 mm', 560, 890, 28, { align: 'center', caps: false })
  d.arrow([[670, 830], [730, 830]], { w: 5, head: 20 })
  // What grew on it, one feature at a time.
  d.poly([[770, 700], [770, 900], [1170, 900], [1170, 700]], { w: 7 })
  d.poly([[830, 700], [830, 860], [1110, 860], [1110, 700]], { w: 5 })
  d.box(920, 760, 100, 100, { w: 5, r: 8 })
  d.text('tank', 970, 820, 24, { align: 'center', caps: false })
  d.hatch([[772, 860], [828, 860], [828, 898], [772, 898]], { angle: 45, gap: 10, w: 2.5 })
  d.box(760, 680, 420, 22, { w: 6, r: 4 })
  d.box(1070, 664, 36, 16, { w: 4 })
  d.text('cup, wedge ring, pockets, slit,', 780, 950, 28, { caps: false })
  d.text('foam gap, a lid, pins', 780, 986, 28, { caps: false })
  d.text('“Make a hole first, but we will be', 100, 1080, 34, { caps: false })
  d.text('making this a slit momentarily”', 100, 1124, 34, { caps: false })
  d.text('– Sun 11:06 pm', 100, 1168, 28, { caps: false, ink: PENCIL })

  // Tuesday: misprints bisected in fourteen minutes, down to the wedge ring.
  d.text('Tue 5:34–5:48 pm: bisection 1–7', 100, 1290, 40, { caps: false })
  for (let i = 0; i < 7; i++) {
    const x = 110 + i * 150
    d.box(x, 1340, 110, 110, { w: 5, r: 6 })
    d.text(String(i + 1), x + 55, 1418, 40, { align: 'center', op: i < 6 ? 0.5 : 1 })
  }
  d.oval(1040, 1380, 58, 58, { w: 7 })
  d.poly([[1080, 1424], [1130, 1480]], { w: 10 })
  d.text('the wedge ring', 860, 1510, 30, { caps: false, ink: RED })

  // Thursday 6:55 pm: the exhaust fan, and a wall that stays flat.
  d.text('Thu 6:55 pm: the exhaust fan on', 100, 1640, 40, { caps: false })
  d.line([[130, 1720], [180, 1760], [240, 1820], [270, 1900], [260, 1980]], { w: 7 })
  d.line([[190, 1720], [232, 1752], [290, 1812], [322, 1896], [314, 1980]], { w: 7 })
  d.text('warped', 160, 2030, 28, { caps: false, ink: RED })
  d.oval(520, 1850, 100, 100, { w: 7 })
  for (const a of [0, 120, 240]) d.at(520, 1850, 1, a, () => d.shape([[0, 0, 'c'], [30, -70], [70, -60], [16, 0, 'c']], { w: 5 }))
  d.oval(520, 1850, 14, 14, { w: 5 })
  d.text('M106 P2 S153', 420, 1998, 28, { caps: false })
  d.poly([[760, 1720], [760, 1980]], { w: 7 })
  d.poly([[820, 1720], [820, 1980]], { w: 7 })
  d.text('flat', 770, 2030, 28, { caps: false })

  // ---------------------------------------------------------------- right page
  // Monday 4:12 pm: the Touch-Flo faucet body, measured. 11:14 pm: "Add lever".
  d.text('Mon: the Touch-Flo, measured', 1400, 215, 44, { caps: false })
  const X = 1600
  d.box(X - 62, 330, 124, 150, { w: 8, r: 26 })
  d.wash([[X - 56, 340], [X + 56, 340], [X + 56, 470], [X - 56, 470]], '#2a2622', 0.85)
  d.box(X - 20, 316, 40, 18, { w: 5, r: 4 })
  d.wash([[X - 18, 318], [X + 18, 318], [X + 18, 332], [X - 18, 332]], BRASS, 0.8)
  d.line([[X - 50, 480], [X - 40, 520], [X - 90, 540], [X + 90, 540], [X + 40, 520], [X + 50, 480]], { w: 7 })
  d.box(X - 18, 540, 36, 260, { w: 6 })
  for (let y = 556; y < 800; y += 14) d.poly([[X - 18, y], [X + 18, y + 8]], { w: 2.5, ink: PENCIL })
  // The lever, and where it goes when pressed.
  d.line([[X + 60, 360], [X + 180, 340], [X + 300, 330]], { w: 10 })
  d.line([[X + 60, 370], [X + 176, 386], [X + 290, 420]], { w: 6, dash: [14, 10], ink: PENCIL })
  d.text('“Add lever”', X + 200, 300, 34, { caps: false })
  d.text('pressed –18°', X + 220, 470, 26, { caps: false, ink: PENCIL })
  // Caliper readings.
  const dim = (x0, y0, x1, y1, t, tx, ty) => {
    d.poly([[x0, y0], [x1, y1]], { w: 3.5 })
    d.text(t, tx, ty, 28, { align: 'center' })
  }
  dim(1480, 330, 1480, 800, '46', 1440, 580)
  d.poly([[1470, 330], [1490, 330]], { w: 3.5 })
  d.poly([[1470, 800], [1490, 800]], { w: 3.5 })
  dim(X - 90, 570, X + 90, 570, 'Ø31.50', X + 180, 580)
  dim(X - 62, 300, X + 62, 300, '17', X, 288)
  d.text('port Ø9.75', X - 20, 262, 26, { caps: false, ink: PENCIL })
  d.text('and 41, 39, 13', 1400, 860, 28, { caps: false, ink: PENCIL })

  // The faucet shroud, grown bottom-up into a gooseneck, zone by zone.
  d.text('Tue–Thu: zones 1 to 6', 2080, 560, 36, { caps: false })
  const neck = [[2140, 1040], [2140, 900], [2150, 800], [2190, 720], [2260, 680], [2340, 690], [2400, 740], [2420, 810]]
  d.tube(neck, 60, { w: 6, ends: true })
  ;[
    [2140, 1000],
    [2140, 900],
    [2160, 790],
    [2230, 700],
    [2330, 690],
    [2410, 780],
  ].forEach(([x, y], i) => d.text(String(i + 1), x, y + 12, 30, { align: 'center' }))
  d.text('tip 50° below level', 2300, 880, 26, { caps: false, ink: PENCIL })

  // Thursday: tapping, and the first test vessel welded leak-free.
  d.text('Thu 1:08 am:', 1400, 1010, 36, { caps: false })
  // Drill press holding the tap upright while a hand turns the wrench.
  d.box(1470, 1060, 220, 120, { w: 7, r: 14 })
  d.poly([[1520, 1180], [1520, 1520]], { w: 9 })
  d.box(1420, 1520, 330, 30, { w: 7 })
  d.poly([[1620, 1180], [1620, 1300]], { w: 7 })
  d.poly([[1610, 1300], [1610, 1380], [1630, 1380], [1630, 1300]], { w: 5 })
  for (let y = 1310; y < 1380; y += 12) d.poly([[1610, y], [1630, y + 6]], { w: 2.5 })
  d.poly([[1540, 1330], [1700, 1330]], { w: 8 })
  d.box(1560, 1420, 140, 40, { w: 5, r: 4 })
  d.text('“OHHH ... the tap wrench', 1780, 1080, 32, { caps: false })
  d.text('can be attached at the same', 1780, 1120, 32, { caps: false })
  d.text('time that drill press is', 1780, 1160, 32, { caps: false })
  d.text('“fingering” the tap.”', 1780, 1200, 32, { caps: false })
  // The test vessel's end, tacked in this order, then welded: leak-free on the third pass.
  const V = [2300, 1400]
  d.oval(V[0], V[1], 120, 120, { w: 7 })
  d.oval(V[0], V[1], 92, 92, { w: 4, ink: PENCIL })
  const order = [12, 6, 3, 9, 1.5, 7.5, 4.5, 10.5]
  order.forEach((h, i) => {
    const a = ((h / 12) * 360 - 90) * (Math.PI / 180)
    d.poly([[V[0] + 112 * Math.cos(a), V[1] + 112 * Math.sin(a)], [V[0] + 128 * Math.cos(a), V[1] + 128 * Math.sin(a)]], { w: 7, ink: RED })
    d.text(String(i + 1), V[0] + 160 * Math.cos(a), V[1] + 160 * Math.sin(a) + 10, 26, { align: 'center' })
  })
  d.text('8 tacks, then the weld:', 1780, 1290, 30, { caps: false })
  d.text('leak-free on pass three', 1780, 1330, 30, { caps: false })

  // Friday: the folder gets the project's name, and a friend is summoned.
  d.poly([[1420, 1700], [1420, 1660, 'c'], [1500, 1660, 'c'], [1520, 1680, 'c'], [1620, 1680, 'c'], [1620, 1800], [1420, 1800]], { w: 6 }, true)
  d.text('soda-flavor-injector', 1660, 1720, 30, { caps: false, op: 0.55 })
  d.poly([[1654, 1710], [1940, 1708]], { w: 5, ink: RED })
  d.text('homesodamachine', 1660, 1770, 34, { caps: false })
  d.text('Fri 3:30 am', 1660, 1810, 26, { caps: false, ink: PENCIL })
  agent(d, 2380, 1720, 0.85, 'happy', {
    arms: [
      [[-30, 54], [-48, 80], [-52, 106]],
      [[30, 54], [56, 60], [64, 40]],
    ],
  })
  d.box(2420, 1730, 26, 34, { w: 5, r: 4 })
  d.arc(2448, 1746, 10, 9, -80, 80, { w: 4 })
  d.text('“You are my hardware engineer friend.', 1420, 1910, 30, { caps: false })
  d.text('We used to work together at Apple decades', 1420, 1948, 30, { caps: false })
  d.text('ago. You’ve since worked for Tesla and', 1420, 1986, 30, { caps: false })
  d.text('Bambu.” – Fri 10:21 pm, to Codex', 1420, 2024, 30, { caps: false })
})
