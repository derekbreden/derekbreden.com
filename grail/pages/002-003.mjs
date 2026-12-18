// Week 1 of the Home Soda Machine: Saturday 7 to Friday 13 March 2026.
// The prototype already pours. The firmware starts on the 7th; the valve story is Derek's own,
// from 2 May: "day 1 I noticed the problem, ordered a valve, and had it installed".
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { sides } from '../kit/geom.mjs'
import { pointing, glass } from '../kit/cast.mjs'

const SYRUP = '#d9a62e'

export default spread((d) => {
  // ---------------------------------------------------------------- left page: it pours
  d.text('wk 1', 100, 215, 130)
  d.text('Mar 7 – 13, 2026', 104, 300, 54)

  // The counter, seen from above the front edge, with the sink cut into it.
  d.line([[60, 905], [640, 902], [1240, 906]], { w: 5, ink: PENCIL })
  d.line([[40, 1150], [600, 1148], [1255, 1152]], { w: 8 })
  d.line([[40, 1205], [620, 1207], [1255, 1203]], { w: 7 })
  d.shape([[125, 945, 'c'], [600, 944, 'c'], [632, 1112, 'c'], [92, 1114, 'c']], { w: 7 })
  d.hatch([[132, 952], [594, 951], [600, 1002], [126, 1004]], { angle: 70, gap: 20, w: 4 })
  d.oval(362, 1068, 26, 9, { w: 5 })

  // The kitchen faucet, drawn lighter: it is not the one this is about.
  d.oval(360, 918, 36, 11, { w: 5 })
  d.tube([[360, 914], [360, 560]], 32, { w: 5 })
  d.tube([[360, 562], [355, 500], [318, 456], [258, 446], [206, 476], [189, 540]], 28, { w: 5 })
  d.tube([[189, 538], [187, 648]], 40, { w: 5, ends: true })
  d.line([[376, 712], [402, 676], [438, 640]], { w: 11 })

  // The soda faucet: a gooseneck, with both flavor lines zip-tied along its outside.
  d.oval(780, 924, 30, 10, { w: 6 })
  const neck = [[780, 920], [780, 700], [782, 640], [812, 596], [862, 586], [902, 616], [912, 676], [912, 724]]
  d.tube(neck, 26, { w: 6, ends: true, fill: '#1d1814' })
  for (const off of [21, 31]) {
    const { right } = sides(neck, off * 2)
    d.line(right.filter((_, i) => i % 6 === 0 || i === right.length - 1), { w: 4 })
  }
  const { mid, left: inner } = sides(neck, 22)
  const { right: far } = sides(neck, 84),
    { right: tail } = sides(neck, 120)
  for (const f of [0.14, 0.4, 0.62, 0.84]) {
    const i = Math.round(f * (mid.length - 1)),
      j = Math.min(mid.length - 1, i + 5)
    d.poly([inner[i], far[i], tail[j]], { w: 5 })
  }
  // The pour.
  d.line([[908, 732], [905, 790], [907, 846]], { w: 3.5 })
  d.line([[916, 736], [918, 800], [915, 842]], { w: 3 })
  glass(d, 910, 1046, 196, { wash: SYRUP, washOp: 0.45 })

  d.text('soda', 1010, 545, 66)
  d.arrow([[1040, 566], [1000, 600], [940, 616]], { w: 6, head: 26 })
  d.text('2 flavor lines,', 420, 772, 42, { caps: false })
  d.text('zip-tied on', 420, 824, 42, { caps: false })
  d.arrow([[666, 806], [712, 798], [744, 788]], { w: 5, head: 22 })

  // Under the counter's edge: the cabinet face, with the flavor screen and two air buttons.
  d.line([[50, 1250], [640, 1252], [1250, 1249]], { w: 5, ink: PENCIL })
  d.box(360, 1285, 820, 480, { w: 7, r: 16 })
  d.oval(540, 1430, 74, 74, { w: 8 })
  d.oval(540, 1430, 57, 57, { w: 5 })
  d.text('Dew', 540, 1446, 44, { align: 'center' })
  d.oval(760, 1430, 64, 64, { w: 8 })
  d.oval(760, 1430, 43, 43, { w: 6 })
  d.oval(760, 1620, 64, 64, { w: 8 })
  d.oval(760, 1620, 43, 43, { w: 6 })
  pointing(d, 792, 1424, 1, 0)
  for (const [x0, y0, x1, y1] of [
    [686, 1392, 652, 1380],
    [684, 1432, 646, 1434],
    [688, 1470, 654, 1486],
  ])
    d.poly([[x0, y0], [x1, y1]], { w: 5 })
  d.text('click!', 892, 1580, 46)
  d.text('flavor', 760, 1340, 42, { align: 'center' })
  d.text('disposal', 760, 1730, 42, { align: 'center' })

  // By Friday there is a knob screen to set each flavor, and an app.
  d.text('by Friday:', 110, 1925, 44, { caps: false })
  d.oval(540, 1905, 86, 86, { w: 7 })
  for (let i = 0; i < 28; i++) {
    const a = (i / 28) * Math.PI * 2
    d.poly([[540 + 86 * Math.cos(a), 1905 + 86 * Math.sin(a)], [540 + 97 * Math.cos(a), 1905 + 97 * Math.sin(a)]], { w: 3.5 })
  }
  d.oval(540, 1905, 62, 62, { w: 5 })
  d.oval(540, 1892, 26, 26, { w: 4.5 })
  d.oval(527, 1940, 5, 5, { w: 3.5 })
  d.oval(553, 1940, 5, 5, { w: 3.5 })
  d.text('Mar 12', 540, 2048, 36, { align: 'center', caps: false })
  for (const r of [40, 66, 92]) d.arc(806, 1905, r, r * 1.1, 150, 210, { w: 4.5 })
  d.box(806, 1815, 100, 186, { w: 7, r: 18 })
  d.oval(856, 1896, 26, 26, { w: 4.5 })
  d.poly([[840, 1976], [872, 1976]], { w: 4 })
  d.text('Mar 13', 856, 2048, 36, { align: 'center', caps: false })

  // ---------------------------------------------------------------- right page: under the sink
  d.text('under the sink', 1400, 215, 52)
  d.line([[1385, 255], [1960, 252], [2530, 256]], { w: 11 })
  d.line([[1392, 255], [1390, 600], [1393, 962]], { w: 6 })
  d.line([[2522, 255], [2524, 600], [2521, 962]], { w: 6 })
  d.line([[1385, 962], [1960, 964], [2530, 961]], { w: 8 })

  // CO2 tank with a two-gauge regulator.
  d.shape([[1450, 952, 'c'], [1450, 530], [1468, 488], [1512, 470], [1556, 488], [1576, 530], [1576, 952, 'c']], { w: 8 })
  d.box(1500, 436, 26, 34, { w: 6 })
  d.box(1486, 404, 54, 34, { w: 6, r: 6 })
  for (const gx of [1462, 1566]) {
    d.oval(gx, 384, 27, 27, { w: 6 })
    d.poly([[gx, 386], [gx + 12, 368]], { w: 4 })
  }
  d.poly([[1489, 396], [1478, 392]], { w: 5 })
  d.poly([[1537, 396], [1548, 392]], { w: 5 })
  d.text('CO2', 1513, 720, 54, { align: 'center' })
  d.hatch([[1556, 540], [1570, 540], [1570, 940], [1556, 940]], { angle: 90, gap: 12, w: 3.5 })

  // The carbonator, fed by the hose from the regulator.
  d.line([[1540, 420], [1600, 424], [1640, 470], [1668, 560]], { w: 6 })
  d.box(1650, 545, 212, 405, { w: 8, r: 18 })
  d.oval(1756, 612, 15, 15, { w: 5 })
  for (const y of [700, 730, 760]) d.poly([[1700, y], [1812, y]], { w: 4 })
  d.arrow([[1810, 540], [1812, 420], [1810, 286]], { w: 6, head: 24 })
  d.text('cold, fizzy', 1826, 380, 40, { caps: false })

  // A Platypus bag of flavor.
  const bag = [[1985, 548], [1948, 600], [1928, 700], [1932, 820], [1962, 898], [2010, 922], [2060, 900], [2086, 820], [2090, 700], [2072, 600], [2036, 548]]
  d.wash([[1934, 660], [2086, 660], [2088, 820], [2060, 896], [2010, 918], [1962, 896], [1932, 820]], SYRUP, 0.55)
  d.line(bag, { w: 8 })
  d.box(1988, 508, 46, 42, { w: 6, r: 5 })
  d.text('Dew', 2010, 790, 44, { align: 'center' })

  // The panel: two pumps, two valves, the controller, and its wiring.
  d.line([[2011, 508], [2014, 468], [2070, 446], [2150, 462], [2208, 500]], { w: 5 })
  d.box(2168, 380, 314, 556, { w: 7, r: 8 })
  for (const px of [2262, 2396]) {
    d.oval(px, 498, 52, 52, { w: 7 })
    for (const a of [0, 120, 240]) {
      const t = ((a + 30) * Math.PI) / 180
      d.oval(px + 27 * Math.cos(t), 498 + 27 * Math.sin(t), 10, 10, { w: 4 })
    }
    d.box(px - 26, 648, 52, 50, { w: 6 })
    d.poly([[px - 16, 660], [px + 14, 672], [px - 14, 682], [px + 16, 692]], { w: 4 })
  }
  d.box(2232, 768, 196, 96, { w: 7, r: 6 })
  for (let x = 2246; x < 2420; x += 22) {
    d.poly([[x, 768], [x, 752]], { w: 3.5 })
    d.poly([[x, 864], [x, 880]], { w: 3.5 })
  }
  d.line([[2262, 752], [2240, 720], [2262, 698]], { w: 3.5, ink: RED })
  d.line([[2396, 752], [2420, 724], [2396, 698]], { w: 3.5, ink: RED })
  d.line([[2300, 752], [2318, 640], [2300, 552]], { w: 3.5, ink: RED })
  d.line([[2350, 752], [2338, 640], [2360, 552]], { w: 3.5, ink: RED })
  d.arrow([[2330, 380], [2332, 330], [2330, 286]], { w: 6, head: 24 })
  d.text('flavor', 2346, 340, 40, { caps: false })

  d.text('carbonator', 1756, 900, 36, { align: 'center', caps: false })
  d.text('ESP32', 2330, 830, 34, { align: 'center' })
  d.text('flavor bag', 2010, 1022, 38, { align: 'center', caps: false })
  d.text('pumps · valves', 2326, 1022, 38, { align: 'center', caps: false })

  // Day 1 and day 3: the line drains back into the bag until a valve holds it full.
  const vignette = (x, day, held) => {
    d.text(day, x, 1140, 54)
    x += 70
    d.tube([[x + 230, 1150], [x + 230, 1196]], 24, { w: 7, ends: true, fill: '#1d1814' })
    const run = [[x + 230, 1200], [x + 230, 1290], [x + 246, 1366], [x + 290, 1420], [x + 356, 1440]]
    const c = d.tube(run, 18, { w: 5 })
    const bagAt = [[x + 352, 1418], [x + 400, 1396], [x + 440, 1412], [x + 452, 1460], [x + 430, 1500], [x + 380, 1506], [x + 350, 1470]]
    d.wash([[x + 356, 1440], [x + 448, 1440], [x + 446, 1470], [x + 428, 1500], [x + 380, 1504], [x + 352, 1470]], SYRUP, 0.6)
    d.shape(bagAt, { w: 6 })
    const from = held ? 0 : Math.round(c.length * 0.72)
    d.line(c.slice(from).filter((_, i, a) => i % 3 === 0 || i === a.length - 1), { w: 11, ink: SYRUP, blunt: true, loose: 0.2 })
    if (held) {
      d.box(x + 210, 1264, 40, 46, { w: 6 })
      d.poly([[x + 216, 1274], [x + 244, 1282], [x + 216, 1290], [x + 244, 1300]], { w: 3.5 })
      d.text('valve', x + 270, 1296, 40, { caps: false })
      d.oval(x + 231, 1214, 7, 9, { w: 3, ink: SYRUP })
    } else {
      d.arrow([[x + 196, 1236], [x + 200, 1316], [x + 236, 1390]], { w: 5, ink: RED, head: 20 })
      d.text('?', x + 262, 1186, 58)
    }
  }
  vignette(1400, 'day 1', false)
  vignette(1960, 'day 3', true)
  d.text('drains back:', 1404, 1240, 38, { caps: false })
  d.text('order a valve', 1404, 1288, 38, { caps: false })
  d.text('stays full', 1964, 1240, 38, { caps: false })

  // The pump is paced by the flow meter: short pushes for a slow pour, longer for a full one.
  d.text('pump, paced by the flow', 1400, 1612, 44, { caps: false })
  d.text('flow', 1400, 1700, 40, { caps: false })
  d.text('pump', 1400, 1826, 40, { caps: false })
  for (let x = 1520; x < 1830; x += 62) d.poly([[x, 1666], [x, 1702]], { w: 4.5 })
  for (let x = 1890; x < 2190; x += 17) d.poly([[x, 1666], [x, 1702]], { w: 4 })
  const wave = (x0, x1, on, off) => {
    const pts = [[x0, 1846]]
    for (let x = x0 + 12; x + on < x1; x += on + off) pts.push([x, 1846, 'c'], [x, 1778, 'c'], [x + on, 1778, 'c'], [x + on, 1846, 'c'])
    pts.push([x1, 1846])
    d.poly(pts, { w: 6 })
  }
  wave(1510, 1830, 18, 106)
  wave(1880, 2190, 62, 46)
  d.line([[1855, 1650], [1855, 1880]], { w: 4, dash: [18, 14], ink: PENCIL })
  d.text('slow ~8%', 1580, 1920, 40, { caps: false })
  d.text('full ~40%', 1950, 1920, 40, { caps: false })

  // Four recipe numbers became one knob.
  d.text('FLAVOR_RATIO', 2376, 1624, 36, { align: 'center' })
  d.oval(2376, 1768, 92, 92, { w: 8 })
  d.oval(2376, 1768, 64, 64, { w: 5 })
  for (let i = 0; i <= 10; i++) {
    const a = ((135 + i * 27) * Math.PI) / 180
    d.poly([[2376 + 104 * Math.cos(a), 1768 + 104 * Math.sin(a)], [2376 + (i % 5 ? 118 : 126) * Math.cos(a), 1768 + (i % 5 ? 118 : 126) * Math.sin(a)]], { w: 4 })
  }
  const aim = ((135 + 10 * 27) * Math.PI) / 180
  d.poly([[2376, 1768], [2376 + 58 * Math.cos(aim), 1768 + 58 * Math.sin(aim)]], { w: 9 })
  d.text('6', 2266, 1880, 40, { align: 'center' })
  d.text('20', 2490, 1880, 40, { align: 'center' })
  d.text('4 numbers', 2340, 1966, 34, { align: 'right', caps: false })
  d.arrow([[2350, 1954], [2402, 1954]], { w: 4.5, head: 16 })
  d.text('1 knob', 2412, 1966, 34, { caps: false })
})
