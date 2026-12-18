// Week 5: Saturday 4 to Friday 10 April 2026. All of it happens Saturday to Tuesday (43, 30, 32
// and 12 commits; none Wednesday to Friday). The cartridge gives way to one snapped case per
// pump; snap test boxes are printed at three deflections; Sunday at 1 am the cartridge scripts,
// the archived agent files and "AI written non-specific FDM advice" go; Monday night one
// parameter is renamed three times; Tuesday plans how a case docks and a foam shell in which
// two bags wrap the cold core.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'

const BRASS = '#c79a3c'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 5', 100, 215, 130)
  d.text('Apr 4 – 10', 104, 300, 54)

  // Commits a day: four loud days, three quiet ones.
  d.text('commits a day', 650, 112, 34, { caps: false })
  const days = [43, 30, 32, 12, 0, 0, 0]
  days.forEach((n, i) => {
    const x = 650 + i * 74,
      h = (n / 43) * 128
    if (n) {
      d.box(x, 330 - h, 50, h, { w: 5 })
      d.hatch([[x, 330 - h], [x + 50, 330 - h], [x + 50, 330], [x, 330]], { angle: 60, gap: 14, w: 3 })
      d.text(String(n), x + 25, 316 - h, 28, { align: 'center' })
    }
    d.text('SSMTWTF'[i], x + 25, 384, 32, { align: 'center' })
  })
  d.line([[640, 332], [1180, 331]], { w: 5 })
  d.text('quiet', 1006, 300, 32, { caps: false, ink: PENCIL })

  // The cartridge goes; each pump gets a case of its own.
  d.at(260, 690, 1, -4, () => {
    d.box(-140, -90, 280, 180, { w: 7, r: 12 })
    for (let i = 0; i < 11; i++) d.box(-118 + (i % 6) * 40, -64 + Math.floor(i / 6) * 70, 28, 52, { w: 3.5, dash: [9, 7] })
    d.poly([[-150, -100], [150, 100]], { w: 7, ink: RED })
    d.poly([[-150, 100], [150, -100]], { w: 7, ink: RED })
  })
  d.text('11 cartridge parts', 140, 840, 34, { caps: false })
  d.text('Sun 1:14 am', 140, 884, 30, { caps: false, ink: PENCIL })
  d.arrow([[450, 690], [530, 690]], { w: 6, head: 26 })
  // One pump in its case, seen from the side: a 70 mm square body, a skirt flaring to 76, and a
  // lower part cut off along a step.
  const cx = 820
  d.poly([[cx - 26, 520], [cx - 26, 548, 'c'], [cx - 6, 548, 'c'], [cx - 6, 520]], { w: 5 })
  d.poly([[cx + 6, 520], [cx + 6, 548, 'c'], [cx + 26, 548, 'c'], [cx + 26, 520]], { w: 5 })
  d.line([[cx - 130, 534], [cx - 130, 520, 'c'], [cx - 26, 520]], { w: 7 })
  d.line([[cx + 26, 520], [cx + 130, 520, 'c'], [cx + 130, 534]], { w: 7 })
  d.line([[cx - 6, 520], [cx + 6, 520]], { w: 7 })
  d.poly([[cx - 130, 534], [cx - 130, 760], [cx - 146, 800], [cx + 146, 800], [cx + 130, 760], [cx + 130, 534]], { w: 7 })
  d.poly([[cx - 146, 812], [cx - 30, 812], [cx - 30, 830], [cx + 146, 830]], { w: 6 })
  d.poly([[cx - 146, 812], [cx - 146, 900], [cx + 146, 900], [cx + 146, 830]], { w: 7 })
  d.oval(cx, 650, 70, 70, { w: 4, dash: [14, 10], ink: PENCIL })
  d.line([[cx - 130, 488], [cx + 130, 488]], { w: 3.5 })
  d.poly([[cx - 130, 476], [cx - 130, 500]], { w: 3.5 })
  d.poly([[cx + 130, 476], [cx + 130, 500]], { w: 3.5 })
  d.text('70', cx, 470, 34, { align: 'center' })
  d.line([[cx - 146, 950], [cx + 146, 950]], { w: 3.5 })
  d.poly([[cx - 146, 938], [cx - 146, 962]], { w: 3.5 })
  d.poly([[cx + 146, 938], [cx + 146, 962]], { w: 3.5 })
  d.text('76', cx, 1000, 34, { align: 'center' })
  d.text('one case', 1000, 640, 36, { caps: false })
  d.text('for each pump', 1000, 684, 36, { caps: false })
  d.text('cut on a step', 1000, 860, 30, { caps: false, ink: PENCIL })
  d.arrow([[996, 848], [966, 834]], { w: 4, head: 16, ink: PENCIL })

  // Saturday night: snap test boxes at three deflections.
  d.text('Sat night: snap tests, printed', 100, 1140, 44, { caps: false })
  ;[
    ['0.5', 250],
    ['0.4', 560],
    ['0.3', 870],
  ].forEach(([t, x], i) => {
    d.poly([[x - 90, 1250], [x + 90, 1250], [x + 90, 1420], [x - 90, 1420]], { w: 7 }, true)
    d.poly([[x - 90, 1250], [x - 50, 1212], [x + 130, 1212], [x + 90, 1250]], { w: 6 })
    d.poly([[x + 130, 1212], [x + 130, 1382], [x + 90, 1420]], { w: 6 })
    const zig = []
    for (let k = 0; k <= 12; k++) zig.push([x - 90 + k * 15, 1336 + (k % 2 ? -10 : 10)])
    d.poly(zig, { w: 4.5 })
    d.text(t, x, 1480, 40, { align: 'center' })
    if (i === 0) d.poly([[x - 60, 1250], [x - 40, 1286], [x - 56, 1310], [x - 30, 1350], [x - 44, 1372]], { w: 5, ink: RED })
    if (i === 2) {
      d.oval(x + 110, 1196, 30, 30, { w: 6, ink: RED })
      d.oval(x + 110, 1196, 13, 13, { w: 4, ink: RED })
      d.poly([[x + 98, 1222], [x + 88, 1272], [x + 104, 1260], [x + 110, 1280]], { w: 5, ink: RED })
      d.poly([[x + 122, 1222], [x + 134, 1270], [x + 118, 1262], [x + 112, 1280]], { w: 5, ink: RED })
    }
  })
  d.text('cracked', 250, 1530, 32, { align: 'center', caps: false, ink: RED })
  d.text('won', 870, 1530, 32, { align: 'center', caps: false, ink: RED })
  d.text('“…from 2 deflection to 1.5 deflection', 110, 1590, 32, { caps: false })
  d.text('based on testing from case snaps” – Tue 1:15 am', 110, 1632, 32, { caps: false })

  // Monday night: one parameter, four names.
  d.text('Mon night: one name, four drafts', 100, 1730, 42, { caps: false })
  const names = [
    ['wall_base', ''],
    ['snap_base_in_wall', '9:10 pm'],
    ['lowest_possible_snap_base_in_wall', '9:17'],
    ['coordinate_lowest_possible_snap_base_in_wall', '9:57'],
  ]
  names.forEach(([n, t], i) => {
    const x = 130 + i * 40,
      y = 1800 + i * 64
    d.text(n, x, y, 32, { caps: false, rot: 0 })
    if (t) d.text(t, x + d.measure(n, 32, { caps: false }) + 18, y, 28, { caps: false, ink: PENCIL })
    if (i) d.arrow([[x - 44, y - 56], [x - 36, y - 26], [x - 10, y - 12]], { w: 3.5, head: 14 })
  })

  // ---------------------------------------------------------------- right page
  d.text('Sun 1 am: clearing out', 1400, 215, 46, { caps: false })
  // The bin, and what goes in it.
  d.poly([[1470, 400], [1700, 400], [1680, 640], [1490, 640]], { w: 7 }, true)
  d.oval(1585, 400, 116, 16, { w: 5 })
  for (const x of [1530, 1585, 1640]) d.poly([[x, 430], [x - 2, 610]], { w: 3.5, ink: PENCIL })
  const sheet = (x, y, a, label) =>
    d.at(x, y, 1, a, () => {
      d.poly([[-70, -46], [50, -46], [70, -26], [70, 46], [-70, 46]], { w: 5 }, true)
      d.poly([[50, -46], [50, -26], [70, -26]], { w: 4 })
      d.text(label, 0, 10, 28, { align: 'center', caps: false, rot: 0 })
    })
  sheet(1520, 300, -14, '11 scripts')
  sheet(1700, 270, 10, '36 files')
  d.at(1630, 352, 1, 0, () => {
    d.shape([[-30, -6], [-18, -26], [6, -30], [26, -14], [30, 8], [14, 26], [-12, 28], [-28, 12]], { w: 5 })
    d.line([[-16, -10], [4, 2], [-6, 16]], { w: 3.5 })
    d.line([[8, -18], [16, 0], [6, 12]], { w: 3.5 })
  })
  for (const [x0, y0, x1, y1] of [
    [1590, 300, 1600, 330],
    [1690, 330, 1670, 370],
  ])
    d.poly([[x0, y0], [x1, y1]], { w: 3.5 })
  d.text('“Hardware requirements are', 1790, 330, 36, { caps: false })
  d.text('clearer without this AI written', 1790, 378, 36, { caps: false })
  d.text('non-specific FDM advice”', 1790, 426, 36, { caps: false })
  d.text('– Sun 1:09 am', 1790, 474, 30, { caps: false, ink: PENCIL })
  d.text('and Tue 12:43 am:', 1790, 560, 32, { caps: false })
  d.text('“Clean out outdated vision”', 1790, 604, 32, { caps: false })

  // The market notes put odds on a rival shipping a machine like this within ten years.
  d.text('Mon 3:47 am: odds a rival ships', 1400, 740, 38, { caps: false })
  d.text('one within 10 years', 1400, 784, 38, { caps: false })
  const rivals = [
    ['Aarke', 1],
    ['Coca-Cola', 3],
    ['SodaStream', 5, 8],
    ['Ninja', 5],
    ['PepsiCo', 10, 12],
  ]
  rivals.forEach(([n, p, was], i) => {
    const y = 840 + i * 64,
      x0 = 1690,
      k = 52
    d.text(n, x0 - 20, y + 30, 32, { align: 'right', caps: false })
    if (was) {
      d.box(x0, y, was * k, 40, { w: 3.5, dash: [10, 8], ink: PENCIL })
      d.text(`was ${was}`, x0 + was * k + 14, y + 30, 26, { caps: false, ink: PENCIL })
    }
    d.box(x0, y, p * k, 40, { w: 5 })
    d.hatch([[x0, y], [x0 + p * k, y], [x0 + p * k, y + 40], [x0, y + 40]], { angle: 50, gap: 13, w: 3 })
    d.text(`${p}%`, x0 + p * k + (was ? -60 : 14), y + 30, 28, { caps: false, ink: was ? '#fbf3e0' : undefined, op: was ? 0 : 1 })
    if (was) d.text(`${p}%`, x0 + p * k - 4, y - 8, 26, { align: 'right', caps: false })
  })

  // Tuesday: how a case docks: two tubes, two brass pins, and a buckle.
  d.text('Tue: how a case docks', 1400, 1250, 44, { caps: false })
  d.box(1420, 1300, 270, 270, { w: 7, r: 22 })
  for (const x of [1500, 1610]) {
    d.oval(x, 1380, 26, 26, { w: 6 })
    d.oval(x, 1380, 12, 12, { w: 4 })
  }
  for (const x of [1510, 1600]) {
    d.oval(x, 1490, 14, 14, { w: 5 })
    d.wash([[x - 12, 1478], [x + 12, 1478], [x + 12, 1502], [x - 12, 1502]], BRASS, 0.7)
  }
  d.text('2 tubes', 1720, 1360, 32, { caps: false })
  d.arrow([[1716, 1350], [1650, 1372]], { w: 4, head: 16 })
  d.text('12 V + GND', 1720, 1500, 32, { caps: false })
  d.arrow([[1716, 1490], [1622, 1490]], { w: 4, head: 16 })
  // From the side: the case on its dock, a buckle arm hooked under the dock's lip.
  d.box(2040, 1300, 220, 190, { w: 7, r: 14 })
  d.poly([[1990, 1520], [2320, 1520], [2320, 1560], [2350, 1560]], { w: 7 })
  d.poly([[1990, 1520], [1990, 1586]], { w: 6 })
  d.oval(2280, 1404, 12, 12, { w: 5 })
  d.line([[2280, 1404], [2340, 1440], [2364, 1500], [2350, 1574], [2322, 1576]], { w: 8 })
  d.text('buckle', 2380, 1460, 32, { caps: false })
  for (const x of [2100, 2200]) d.poly([[x, 1490], [x, 1520]], { w: 6, ink: BRASS })

  // Tuesday night: a foam shell in which the two bags wrap the cold core.
  d.text('Tue 3:58 am: the bags', 1400, 1680, 40, { caps: false })
  d.text('wrap the cold core', 1400, 1726, 40, { caps: false })
  const O = [2160, 1820]
  d.oval(O[0], O[1], 52, 52, { w: 6 })
  d.text('tank', O[0], O[1] + 12, 26, { align: 'center', caps: false })
  const coil = []
  for (let a = 0; a <= 360; a += 6) {
    const r = 66 + 5 * Math.sin((a * 12 * Math.PI) / 180)
    coil.push([O[0] + r * Math.cos((a * Math.PI) / 180), O[1] + r * Math.sin((a * Math.PI) / 180)])
  }
  d.poly(coil, { w: 3.5, ink: '#b05a2a' })
  d.oval(O[0], O[1], 84, 84, { w: 5 })
  d.oval(O[0], O[1], 104, 104, { w: 5 })
  d.text('foam', O[0] + 150, O[1] - 140, 28, { caps: false })
  d.arrow([[O[0] + 146, O[1] - 136], [O[0] + 80, O[1] - 66]], { w: 3.5, head: 14 })
  d.oval(O[0], O[1], 196, 196, { w: 7 })
  for (const a of [-52, 52, 128, 232]) {
    const t = (a * Math.PI) / 180
    d.poly([[O[0] + 104 * Math.cos(t), O[1] + 104 * Math.sin(t)], [O[0] + 196 * Math.cos(t), O[1] + 196 * Math.sin(t)]], { w: 5 })
  }
  for (const side of [0, 180]) {
    const pts = []
    for (let a = -44; a <= 44; a += 8) {
      const t = ((side + a) * Math.PI) / 180
      pts.push([O[0] + 150 * Math.cos(t), O[1] + 150 * Math.sin(t)])
    }
    d.wash(
      [...pts.map(([x, y]) => [O[0] + (x - O[0]) * 1.22, O[1] + (y - O[1]) * 1.22]), ...pts.slice().reverse().map(([x, y]) => [O[0] + (x - O[0]) * 0.8, O[1] + (y - O[1]) * 0.8])],
      '#d9a62e',
      0.45,
    )
    d.line(pts, { w: 4, dash: [12, 9], ink: PENCIL })
  }
  d.text('bag', O[0] + 154, O[1] + 12, 28, { align: 'center', caps: false })
  d.text('bag', O[0] - 154, O[1] + 12, 28, { align: 'center', caps: false })
  d.text('~21 cm across', 1400, 1800, 34, { caps: false, ink: PENCIL })
})
