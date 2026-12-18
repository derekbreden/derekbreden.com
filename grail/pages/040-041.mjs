// Week 20: Saturday 18 to Friday 24 July 2026. Every part gets located ports, and Derek asks for
// the tubes to be routed the way the board's traces are, from port to port by waypoints. The
// routed share climbs to 41% with two dips; his session titles count the attempts to route 35.
// Sunday night an agent commits a clash because he asked to be shown it. Wednesday night he wants
// a part to land, and it does two minutes later. Thursday he puts a multimeter on the leak sensor.
// Friday the test coupon is cut down so all four pieces fit the printer bed. Derek's words are from
// that week's sessions.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { agent } from '../kit/cast.mjs'

const FLUID = '#4f7fb0',
  REFRIG = '#b0602e',
  WIRE = '#7a746c'

export default spread((d) => {
  // An omega, drawn: the lettering has none. (x, y) is its baseline at the left; s the em.
  const omega = (x, y, s, o = {}) => {
    d.line([[x + 0.2 * s, y, 'c'], [x + 0.08 * s, y - 0.18 * s], [x + 0.04 * s, y - 0.42 * s], [x + 0.32 * s, y - 0.72 * s], [x + 0.6 * s, y - 0.42 * s], [x + 0.56 * s, y - 0.18 * s], [x + 0.44 * s, y, 'c']], { w: 0.08 * s, ...o })
    d.poly([[x - 0.04 * s, y], [x + 0.22 * s, y]], { w: 0.09 * s, ...o })
    d.poly([[x + 0.42 * s, y], [x + 0.68 * s, y]], { w: 0.09 * s, ...o })
  }

  // ---------------------------------------------------------------- left page
  d.text('wk 20', 100, 215, 130)
  d.text('Jul 18 – 24', 104, 300, 54)

  // Saturday: tubes routed like traces, from port to port.
  d.text('Sat: tubes routed like traces', 100, 430, 40, { caps: false })
  const ports = [
    [180, 540, FLUID],
    [260, 540, FLUID],
    [180, 620, WIRE],
    [760, 760, FLUID],
    [840, 760, FLUID],
    [760, 840, REFRIG],
  ]
  for (const [x, y, c] of ports) {
    d.oval(x, y, 22, 22, { w: 5, ink: c })
    d.wash([[x - 14, y - 14], [x + 14, y - 14], [x + 14, y + 14], [x - 14, y + 14]], c, 0.35)
  }
  d.box(130, 490, 180, 170, { w: 5, r: 8 })
  d.box(710, 710, 180, 170, { w: 5, r: 8 })
  d.poly([[260, 540], [420, 540, 'c'], [420, 700, 'c'], [600, 700, 'c'], [600, 760, 'c'], [760, 760]], { w: 9, ink: FLUID })
  for (const [x, y] of [
    [420, 540],
    [420, 700],
    [600, 700],
  ])
    d.box(x - 10, y - 10, 20, 20, { w: 3.5 })
  d.text('waypoints', 450, 650, 26, { caps: false, ink: PENCIL })
  d.text('73 ports: 34 fluid, 6 refrigerant, 33 wires', 100, 950, 28, { caps: false })
  d.text('“I expect 100% of our tube paths in the enclosure', 100, 1020, 28, { caps: false })
  d.text('assembly to be “routes” with waypoints relative to', 100, 1056, 28, { caps: false })
  d.text('ports, precisely as we did … for the PCBA traces.”', 100, 1092, 28, { caps: false })
  d.text('– Sat 4:13 pm', 100, 1128, 24, { caps: false, ink: PENCIL })

  // The routed share, through the week, with its two steps back.
  d.text('routed, Sat to Fri: 0 to 41%', 100, 1260, 40, { caps: false })
  const routed = [0, 2, 7, 10, 17, 10, 20, 24, 27, 24, 31, 35, 41]
  const rx = (i) => 140 + i * 78,
    ry = (v) => 1660 - v * 7
  d.poly([[120, 1380], [120, 1660, 'c'], [1100, 1660]], { w: 5 })
  d.poly(routed.map((v, i) => [rx(i), ry(v)]), { w: 5 })
  routed.forEach((v, i) => d.oval(rx(i), ry(v), 6, 6, { w: 5, ink: i === 5 || i === 9 ? RED : undefined }))
  d.text('Sun: a revert', rx(5) - 30, ry(10) + 50, 22, { caps: false, ink: RED })
  d.text('Tue: dropped', rx(9) - 20, ry(24) + 50, 22, { caps: false, ink: RED })
  d.text('27 of 66', rx(12) - 40, ry(41) - 24, 24, { caps: false })
  // Sessions he named, one attempt after another.
  for (let i = 0; i < 35; i++) d.box(120 + (i % 18) * 58, 1760 + Math.floor(i / 18) * 60, 40, 40, { w: 3.5, r: 8 })
  d.text('1', 140, 1790, 20, { align: 'center' })
  d.text('35', 120 + 16 * 58 + 20, 1850, 20, { align: 'center' })
  d.text('“First LLDPE route” Sat 10:21 pm … “LLDPE route 35” Fri 4:54 pm', 100, 1930, 24, { caps: false, ink: PENCIL })

  // ---------------------------------------------------------------- right page
  // Sunday night: show me the problem; the clash, committed.
  d.text('Sun 10:29 pm:', 1400, 215, 40, { caps: false })
  d.text('“you have to show me your problem,', 1400, 275, 34, { caps: false })
  d.text('by committing it.”', 1400, 319, 34, { caps: false })
  d.oval(1560, 470, 70, 70, { w: 6 })
  d.oval(1650, 470, 70, 70, { w: 6 })
  d.hatch([[1600, 420], [1612, 420], [1620, 470], [1612, 520], [1600, 520], [1592, 470]], { angle: 45, gap: 8, w: 3, ink: RED })
  d.poly([[1760, 560], [1760, 380]], { w: 5 })
  d.poly([[1760, 380], [1860, 404], [1760, 428]], { w: 5 }, true)
  d.text('10:49 pm: “DOES NOT CLOSE', 1880, 460, 28, { caps: false })
  d.text('(committed to show the clash)”', 1880, 496, 28, { caps: false })
  d.text('– an agent', 1880, 532, 24, { caps: false, ink: PENCIL })

  // Wednesday night.
  d.text('“NO!!! I WANT IT TO LAND!”', 1400, 690, 48, { caps: false, ink: RED })
  d.text('Wed 9:13 pm. It landed at 9:15.', 1400, 744, 28, { caps: false, ink: PENCIL })

  // Thursday: the leak sensor on a multimeter.
  d.text('Thu 6:46 pm: the leak sensor', 1400, 880, 40, { caps: false })
  d.box(1440, 930, 200, 300, { w: 7, r: 18 })
  d.box(1470, 960, 140, 70, { w: 5, r: 6 })
  d.text('0.L', 1540, 1012, 46, { align: 'center', caps: false })
  d.oval(1540, 1130, 46, 46, { w: 6 })
  d.line([[1500, 1230], [1520, 1300], [1600, 1330], [1700, 1316]], { w: 4, ink: RED })
  d.line([[1580, 1230], [1610, 1280], [1700, 1290], [1760, 1286]], { w: 4 })
  d.box(1700, 1270, 170, 70, { w: 5, r: 4 })
  for (let x = 1716; x < 1860; x += 18) d.poly([[x, 1280], [x, 1330]], { w: 2.5, ink: PENCIL })
  d.shape([[1820, 1232], [1830, 1250], [1820, 1262], [1810, 1250]], { w: 4, ink: FLUID })
  d.text('“absolutely nothing when bone dry,', 1690, 960, 28, { caps: false })
  d.text('`0.L` my multimeter says” …', 1690, 996, 28, { caps: false })
  d.text('“It seems it is 4.3 - 5.5 M', 1690, 1070, 28, { caps: false })
  const after = 1690 + d.measure('“It seems it is 4.3 - 5.5 M', 28, { caps: false })
  omega(after + 6, 1070, 34)
  d.text('”', after + 32, 1070, 28, { caps: false })
  d.text('“What?! I thought we had a 100 psi pump ...”', 1400, 1430, 30, { caps: false })
  d.text('– Thu 8:17 pm', 1400, 1468, 24, { caps: false, ink: PENCIL })

  // Friday: the coupon, cut down so all four pieces fit one plate.
  d.text('Fri: four pieces, one plate', 1400, 1600, 40, { caps: false })
  d.box(1440, 1650, 325, 325, { w: 4, dash: [12, 9], ink: PENCIL })
  for (const [x, y] of [
    [1450, 1660],
    [1610, 1660],
    [1450, 1820],
    [1610, 1820],
  ])
    d.box(x, y, 145, 145, { w: 6, r: 6 })
  d.text('159 + 159 = 318 < 325', 1800, 1700, 28, { caps: false })
  d.text('“I can’t fit all 4 pieces on a single', 1800, 1780, 28, { caps: false })
  d.text('print plate as easily as I could last', 1800, 1816, 28, { caps: false })
  d.text('time.” – Fri 11:11 am', 1800, 1852, 28, { caps: false })
  d.text('Fri 9:28 pm: tap water reaches the cold core', 1800, 1940, 24, { caps: false, ink: PENCIL })
})
