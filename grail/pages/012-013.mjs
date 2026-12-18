// Week 6: Saturday 11 to Friday 17 April 2026. A quiet weekend, then the welder arrives on
// Monday. Monday at 1:30 am the carbonator's end-cap ports are laid out five ways in 28 minutes.
// The foam-bag shell's corners take 15 patches before an agent finds the problem was operation
// order (Tuesday 9:06 pm). Wednesday night to Thursday the tank flips between building and
// buying. On Thursday Derek works with a Professor agent; his words are from that chat and from
// the Chief of Staff chat that night.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { agent } from '../kit/cast.mjs'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 6', 100, 215, 130)
  d.text('Apr 11 – 17', 104, 300, 54)

  d.text('commits a day', 650, 112, 34, { caps: false })
  const days = [0, 0, 33, 10, 34, 11, 14]
  days.forEach((n, i) => {
    const x = 650 + i * 74,
      h = (n / 34) * 128
    if (n) {
      d.box(x, 330 - h, 50, h, { w: 5 })
      d.hatch([[x, 330 - h], [x + 50, 330 - h], [x + 50, 330], [x, 330]], { angle: 60, gap: 14, w: 3 })
      d.text(String(n), x + 25, 316 - h, 28, { align: 'center' })
    }
    d.text('SSMTWTF'[i], x + 25, 384, 32, { align: 'center' })
  })
  d.line([[640, 332], [1180, 331]], { w: 5 })
  d.text('away', 664, 300, 32, { caps: false, ink: PENCIL })

  // Monday: the welder arrives in its crate; argon and a cart that afternoon and evening.
  d.text('Mon: the welder arrives', 100, 500, 46, { caps: false })
  d.at(300, 820, 1, 0, () => {
    d.poly([[-170, -200], [170, -200], [170, 120], [-170, 120]], { w: 8 }, true)
    for (const y of [-120, -40, 40]) d.line([[-170, y], [170, y + 2]], { w: 4 })
    d.poly([[-170, -200], [-110, -200], [-170, -140]], { w: 5 }, true)
    d.poly([[170, 120], [110, 120], [170, 60]], { w: 5 }, true)
    d.poly([[-170, 120], [-110, 120], [-170, 60]], { w: 5 }, true)
    d.poly([[170, -200], [110, -200], [170, -140]], { w: 5 }, true)
    d.poly([[-60, -100], [-30, -150], [0, -100]], { w: 5 })
    d.poly([[-30, -100], [-30, -60]], { w: 5 })
  })
  d.at(560, 780, 1, 8, () => {
    d.box(-60, -84, 120, 168, { w: 6, r: 6 })
    d.box(-20, -96, 40, 18, { w: 5, r: 3 })
    d.line([[-40, 30], [-20, 10], [-4, 34], [16, 4], [40, 28]], { w: 5 })
    d.poly([[-44, 56], [44, 56]], { w: 4 })
  })
  d.text('signed for', 490, 900, 30, { caps: false, ink: PENCIL })
  // The argon cylinder and the cart.
  d.shape([[760, 950, 'c'], [760, 640], [774, 606], [808, 592], [842, 606], [856, 640], [856, 950, 'c']], { w: 7 })
  d.box(796, 556, 24, 36, { w: 5 })
  d.oval(808, 540, 22, 22, { w: 5 })
  d.text('Ar', 808, 800, 46, { align: 'center', caps: false })
  d.box(920, 640, 240, 22, { w: 6, r: 4 })
  d.box(920, 780, 240, 22, { w: 6, r: 4 })
  d.box(920, 900, 240, 22, { w: 6, r: 4 })
  d.poly([[930, 662], [930, 922]], { w: 6 })
  d.poly([[1150, 662], [1150, 922]], { w: 6 })
  d.poly([[1150, 640], [1180, 600], [1186, 560]], { w: 6 })
  for (const x of [950, 1130]) d.oval(x, 950, 22, 22, { w: 6 })
  d.text('argon', 760, 1010, 32, { caps: false })
  d.text('a cart, Mon night', 920, 1010, 32, { caps: false })

  // Monday 1:30–1:58 am: the end caps' four ports, laid out five ways.
  d.text('Mon 1:30 am: the end-cap ports, five ways', 100, 1130, 40, { caps: false })
  const caps = [
    ['1:30', [[-40, -40], [40, -40], [-40, 40], [40, 40]], 'bung'],
    ['1:33', [[-50, -10], [-17, -10], [17, -10], [50, -10]], 'bung'],
    ['1:44', [[-50, -10], [-17, -10], [17, -10], [50, -10]], 'tap'],
    ['1:51', [[-50, -10], [-17, -10], [17, -10], [50, -10]], 'mixed'],
    ['1:58', [[-50, -10], [-17, -10], [17, -10], [50, -10]], 'bung'],
  ]
  caps.forEach(([t, holes, kind], i) => {
    const cx = 200 + i * 220,
      cy = 1290
    d.oval(cx, cy, 92, 92, { w: 7 })
    holes.forEach(([hx, hy], k) => {
      const tap = kind === 'tap' || (kind === 'mixed' && k < 3)
      d.oval(cx + hx, cy + hy, tap ? 9 : 15, tap ? 9 : 15, { w: 5 })
      if (tap) d.arc(cx + hx, cy + hy, 15, 15, 30, 300, { w: 3 })
    })
    d.text(t, cx, 1430, 32, { align: 'center', caps: false })
    if (i < 4) d.arrow([[cx + 98, 1290], [cx + 122, 1290]], { w: 4, head: 14 })
  })
  d.text('top cap', 420, 1178, 26, { align: 'center', caps: false, ink: PENCIL })
  d.text('tapped', 640, 1178, 26, { align: 'center', caps: false, ink: PENCIL })
  d.text('3 + 1', 860, 1178, 26, { align: 'center', caps: false, ink: PENCIL })
  d.text('weld bungs', 1080, 1178, 26, { align: 'center', caps: false, ink: PENCIL })
  d.text('Ø4.860" plates for a 5" tube', 100, 1494, 32, { caps: false, ink: PENCIL })

  // Every inch: the machine has to fit under a sink, between the trap and the disposal.
  d.line([[90, 1590], [700, 1588]], { w: 9 })
  d.line([[100, 1590], [100, 2010]], { w: 6 })
  d.line([[690, 1590], [690, 2010]], { w: 6 })
  d.line([[90, 2010], [700, 2012]], { w: 7 })
  d.tube([[230, 1590], [230, 1700], [240, 1740], [280, 1756], [320, 1740], [330, 1700], [330, 1660], [380, 1650], [520, 1650]], 34, { w: 5 })
  d.box(470, 1600, 120, 150, { w: 6, r: 14 })
  d.text('disposal', 530, 1690, 26, { align: 'center', caps: false })
  d.box(150, 1790, 470, 210, { w: 8, r: 10 })
  d.hatch([[150, 1790], [620, 1790], [620, 2000], [150, 2000]], { angle: 50, gap: 30, w: 3, op: 0.6 })
  d.arrow([[385, 1786], [160, 1774]], { w: 4.5, head: 18 })
  d.arrow([[385, 1786], [610, 1774]], { w: 4.5, head: 18 })
  d.arrow([[640, 1895], [640, 1800]], { w: 4.5, head: 18 })
  d.arrow([[640, 1895], [640, 1990]], { w: 4.5, head: 18 })
  d.text('“Every inch of width,', 740, 1700, 36, { caps: false })
  d.text('every inch of height,', 740, 1748, 36, { caps: false })
  d.text('that we add to this thing', 740, 1796, 36, { caps: false })
  d.text('is one fewer potential', 740, 1844, 36, { caps: false })
  d.text('customers”', 740, 1892, 36, { caps: false })
  d.text('– Thu, to the Professor', 740, 1946, 30, { caps: false, ink: PENCIL })

  // ---------------------------------------------------------------- right page
  // The shell's corners: fifteen patches, then one loop with mitred corners.
  d.text('Mon–Tue: the shell’s corners', 1400, 215, 44, { caps: false })
  const crossed = (x, y) => {
    d.poly([[x - 120, y - 30], [x + 120, y - 30]], { w: 6 })
    d.poly([[x - 120, y + 30], [x + 120, y + 30]], { w: 6 })
    d.poly([[x - 30, y - 120], [x - 30, y + 120]], { w: 6 })
    d.poly([[x + 30, y - 120], [x + 30, y + 120]], { w: 6 })
    for (const [px, py, a] of [
      [x - 30, y - 30, 20],
      [x + 26, y + 34, -14],
      [x + 30, y - 34, 40],
      [x - 34, y + 26, -30],
    ])
      d.at(px, py, 1, a, () => d.box(-16, -12, 32, 24, { w: 4, ink: RED }))
  }
  crossed(1560, 420)
  for (let g = 0; g < 3; g++) {
    for (let k = 0; k < 4; k++) d.poly([[1430 + g * 70 + k * 12, 590], [1430 + g * 70 + k * 12, 640]], { w: 4 })
    d.poly([[1424 + g * 70, 630], [1480 + g * 70, 598]], { w: 4 })
  }
  d.text('15 patches', 1650, 630, 32, { caps: false })
  d.arrow([[1720, 420], [1790, 420]], { w: 6, head: 24 })
  const mx = 1830,
    my = 300
  d.poly([[mx, my], [mx + 260, my], [mx + 260, my + 240], [mx, my + 240]], { w: 7 }, true)
  d.poly([[mx + 50, my + 50], [mx + 210, my + 50], [mx + 210, my + 190], [mx + 50, my + 190]], { w: 7 }, true)
  for (const [a, b] of [
    [[mx, my], [mx + 50, my + 50]],
    [[mx + 260, my], [mx + 210, my + 50]],
    [[mx + 260, my + 240], [mx + 210, my + 190]],
    [[mx, my + 240], [mx + 50, my + 190]],
  ])
    d.poly([a, b], { w: 5 })
  d.text('“the problem was operation', 2140, 360, 32, { caps: false })
  d.text('order, not geometry”', 2140, 400, 32, { caps: false })
  d.text('– an agent, Tue 9:06 pm', 2140, 446, 28, { caps: false, ink: PENCIL })

  // Wednesday night to Thursday evening: build the tank, buy one, build one differently.
  d.text('Wed–Thu: the tank flip-flop', 1400, 760, 44, { caps: false })
  const stops = [
    [1500, 960, 'Wed 9:22 pm', 'press dies'],
    [1800, 880, 'Thu 2:19 am', 'buy a tank'],
    [2100, 960, 'Thu 3:42 pm', 'roll a sheet'],
    [2400, 880, 'Thu 5:33 pm', 'build it'],
  ]
  d.line(stops.map(([x, y]) => [x, y - 40]), { w: 4, dash: [16, 12], ink: PENCIL })
  // Press dies: two blocks with a racetrack between them.
  d.box(1440, 900, 120, 36, { w: 6 })
  d.box(1440, 980, 120, 36, { w: 6 })
  d.shape([[1460, 958], [1500, 944], [1540, 958], [1500, 972]], { w: 4.5 })
  // A tank off the shelf, tag and all.
  d.shape([[1760, 940, 'c'], [1760, 830], [1780, 806], [1820, 806], [1840, 830], [1840, 940, 'c']], { w: 6 })
  d.poly([[1840, 850], [1872, 870], [1900, 852], [1900, 884], [1872, 900], [1840, 880]], { w: 4 })
  d.text('$56', 1878, 886, 22, { align: 'center' })
  // A rolled sheet with a dome for its end.
  d.line([[2060, 990], [2140, 990], [2150, 960], [2140, 930], [2070, 930], [2060, 958], [2070, 978], [2130, 978]], { w: 5 })
  d.arc(2100, 930, 44, 22, 180, 360, { w: 5 })
  // The tank to be built: a tube, its plate, a spark.
  d.box(2360, 790, 80, 130, { w: 6, r: 6 })
  d.oval(2400, 790, 40, 10, { w: 5 })
  for (const a of [0, 60, 120, 180, 240, 300]) {
    const t = (a * Math.PI) / 180
    d.poly([[2448 + 8 * Math.cos(t), 860 + 8 * Math.sin(t)], [2448 + 22 * Math.cos(t), 860 + 22 * Math.sin(t)]], { w: 3.5, ink: RED })
  }
  stops.forEach(([x, y, t, what], i) => {
    d.text(t, x, y + (i % 2 ? 110 : 120), 26, { align: 'center', caps: false, ink: PENCIL })
    d.text(what, x, y + (i % 2 ? 150 : 160), 30, { align: 'center', caps: false })
  })
  d.text('“The pressure tank flip flop was taking', 1400, 1200, 34, { caps: false })
  d.text('that same feeling of “missing something”', 1400, 1246, 34, { caps: false })
  d.text('and putting that energy elsewhere', 1400, 1292, 34, { caps: false })
  d.text('momentarily.” – Thu 10:43 pm', 1400, 1338, 34, { caps: false })

  // Thursday: the Professor.
  d.text('Thu: the Professor', 1400, 1470, 44, { caps: false })
  agent(d, 1600, 1680, 1.15, 'worried', {
    hat: 'mortarboard',
    arms: [
      [[-30, 54], [-48, 80], [-52, 106]],
      [[30, 54], [52, 40], [60, 14]],
    ],
  })
  d.balloon(1820, 1520, 560, 110, 2500, 1610, { w: 6 })
  d.text('Speak to me in fluid oz', 2100, 1590, 38, { align: 'center', caps: false })
  d.balloon(1780, 1700, 700, 230, 2540, 1860, { w: 6 })
  d.text('Oh dear lord – what makes', 2130, 1780, 36, { align: 'center', caps: false })
  d.text('you think there’s a faucet', 2130, 1826, 36, { align: 'center', caps: false })
  d.text('anywhere near the enclosure?', 2130, 1872, 36, { align: 'center', caps: false })
})
