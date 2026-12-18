// Week 4: Saturday 28 March to Friday 3 April 2026. The agent pipeline at its height: every part
// runs 4d, 4s, 4b, 5, 6g and passes its checks (release plate 44/44, Saturday 10:41 pm), while
// pump cartridges keep failing. Monday 5:04 and 5:28 pm are Derek's own commit messages. At
// 7:22 pm the pipeline comes out; from 9:47 pm Derek reads and edits the CadQuery himself:
// panels that can pass each other, a round motor bore become a diamond and then an octagon,
// a Logo-style turtle for its ledges (Wednesday), and a split-tip strut that fits (Friday).
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { agent, turtle, scissors } from '../kit/cast.mjs'

export default spread((d) => {
  // ---------------------------------------------------------------- left page: the pipeline
  d.text('wk 4', 100, 215, 130)
  d.text('Mar 28 – Apr 3', 104, 300, 54)
  d.text('Sat: every part', 640, 200, 42, { caps: false })
  d.text('through the pipeline', 640, 252, 42, { caps: false })

  const crew = [
    [200, 'Researcher'],
    [410, 'Chief of Staff'],
    [620, 'Eng. Manager'],
    [830, 'Investigator'],
    [1030, 'Haiku'],
  ]
  crew.forEach(([x, name], i) => d.text(name, x, i % 2 ? 470 : 520, 30, { align: 'center', caps: false }))
  agent(d, 200, 620, 0.95, 'calm', {
    arms: [
      [[-30, 54], [-36, 80], [-20, 92]],
      [[30, 54], [36, 80], [20, 92]],
    ],
  })
  for (let i = 0; i < 3; i++) d.box(160 + i * 3, 694 - i * 17, 80, 16, { w: 4.5 })
  agent(d, 410, 620, 0.95, 'calm', {
    arms: [
      [[-30, 54], [-48, 80], [-52, 106]],
      [[30, 54], [52, 64], [62, 48]],
    ],
  })
  d.box(456, 600, 54, 72, { w: 5, r: 4 })
  d.box(472, 594, 22, 12, { w: 4 })
  for (const y of [624, 640, 656]) d.poly([[466, y], [500, y]], { w: 3 })
  agent(d, 620, 620, 0.95, 'happy', {
    tie: true,
    arms: [
      [[-30, 54], [-48, 80], [-52, 106]],
      [[30, 54], [54, 60], [70, 40]],
    ],
  })
  d.box(668, 560, 52, 64, { w: 5 })
  for (const y of [580, 594, 608]) d.poly([[676, y], [712, y]], { w: 3 })
  agent(d, 830, 620, 0.95, 'worried', {
    arms: [
      [[-30, 54], [-48, 80], [-52, 106]],
      [[30, 54], [50, 50], [62, 30]],
    ],
  })
  d.oval(890, 588, 28, 28, { w: 6 })
  d.poly([[872, 608], [856, 628]], { w: 8 })
  agent(d, 1030, 660, 0.7, 'happy')

  // The belt, the boxes riding it, and what drops off the end.
  d.line([[90, 800], [600, 798], [1130, 801]], { w: 7 })
  d.line([[90, 842], [600, 844], [1130, 841]], { w: 7 })
  d.arc(90, 821, 21, 21, 90, 270, { w: 6 })
  d.arc(1130, 821, 21, 21, -90, 90, { w: 6 })
  for (let x = 140; x < 1100; x += 104) d.oval(x, 866, 16, 16, { w: 4.5 })
  d.poly([[150, 882], [140, 960]], { w: 6 })
  d.poly([[1070, 882], [1080, 960]], { w: 6 })
  ;['4d', '4s', '4b', '5', '6g'].forEach((t, i) => {
    const x = 104 + i * 210,
      y = 798
    d.poly([[x, y], [x, y - 46], [x + 56, y - 46], [x + 56, y]], { w: 5 })
    d.poly([[x, y - 46], [x + 14, y - 58], [x + 70, y - 58], [x + 70, y - 12], [x + 56, y]], { w: 5 })
    d.poly([[x + 56, y - 46], [x + 70, y - 58]], { w: 4 })
    d.text(t, x + 28, y - 12, 28, { align: 'center', caps: false })
  })
  d.at(1190, 900, 1, 24, () => {
    d.box(-50, -18, 100, 36, { w: 6 })
    d.poly([[-30, -18], [-36, -44], [-20, -38]], { w: 4.5 })
    d.poly([[10, -18], [26, -48], [34, -30]], { w: 4.5 })
    d.poly([[-40, 18], [-58, 40]], { w: 4.5 })
  })
  for (const [x0, y0] of [
    [1150, 840],
    [1170, 830],
  ])
    d.poly([[x0, y0], [x0 - 10, y0 - 30]], { w: 3.5 })
  d.poly([[1130, 960], [1150, 1060, 'c'], [1250, 1060, 'c'], [1268, 960]], { w: 6 })
  d.text('44/44 checks passed', 640, 1000, 38, { caps: false })
  d.line([[1056, 986], [1070, 1004], [1100, 960]], { w: 7 })
  d.text('Sat 10:41 pm', 640, 1050, 32, { caps: false, ink: PENCIL })

  // Pump cartridges, one after another.
  const heap = [
    [250, 1450, -8],
    [420, 1460, 6],
    [330, 1370, 18],
    [520, 1385, -14],
    [420, 1290, -4],
  ]
  heap.forEach(([x, y, a], i) =>
    d.at(x, y, 0.8, a, () => {
      d.box(-90, -50, 180, 100, { w: 7, r: 10 })
      d.box(-50, -20, 100, 30, { w: 4.5, r: 6 })
      for (const hx of [-60, -30, 30, 60]) d.oval(hx, 32, 6, 6, { w: 3.5 })
      if (i === heap.length - 1) {
        d.poly([[-70, -40], [70, 40]], { w: 6, ink: RED })
        d.poly([[-70, 40], [70, -40]], { w: 6, ink: RED })
      }
    }),
  )
  d.text('v1', 140, 1560, 32, { caps: false })
  d.text('v1.5', 480, 1564, 32, { caps: false })
  d.text('“v one point something”', 620, 1260, 36, { caps: false })
  d.text('“another failed pump', 690, 1380, 40, { caps: false })
  d.text('cartridge” ×2', 690, 1430, 40, { caps: false })
  d.text('Sun 3:17 pm', 690, 1482, 32, { caps: false, ink: PENCIL })

  // Monday afternoon, in the commit log.
  d.balloon(160, 1600, 780, 120, 40, 1690, { w: 6 })
  d.text('Why don’t they commit anything?!', 550, 1676, 42, { align: 'center', caps: false })
  d.balloon(170, 1740, 220, 96, 40, 1810, { w: 6 })
  d.text('Ugh', 280, 1804, 46, { align: 'center', caps: false })
  d.balloon(130, 1860, 960, 140, 40, 1960, { w: 7, ink: RED })
  d.text('WHY IS THIS SO HARD FOR THEM?', 610, 1948, 48, { align: 'center', ink: RED })
  d.text('Mon 5:04 pm', 960, 1600, 30, { caps: false, ink: PENCIL })
  d.text('5:04 pm', 420, 1800, 30, { caps: false, ink: PENCIL })
  d.text('5:28 pm', 1100, 2040, 30, { caps: false, ink: PENCIL })
  agent(d, 1150, 1740, 0.7, 'worried')
  d.shape([[1196, 1700], [1202, 1716], [1196, 1724], [1190, 1716]], { w: 3.5 })

  // ---------------------------------------------------------------- right page: the turn
  d.text('Mon 7:22 pm: the pipeline comes out', 1400, 215, 44, { caps: false })
  const strip = (x0, x1, y, tilt) => {
    d.at(x0, y, 1, tilt, () => {
      const w = x1 - x0
      d.line([[0, -40], [w * 0.3, -44], [w * 0.7, -38], [w, -42]], { w: 5 })
      d.line([[0, 40], [w * 0.4, 36], [w * 0.8, 42], [w, 38]], { w: 5 })
    })
  }
  strip(1400, 1960, 340, 0)
  d.poly([[1400, 300], [1400, 380]], { w: 5 })
  d.text('pipeline.md', 1440, 356, 40, { caps: false })
  for (let i = 0; i < 4; i++) d.box(1700 + i * 58, 318, 40, 40, { w: 4, r: 5 })
  d.line([[1960, 298], [1972, 320], [1958, 344], [1974, 366], [1962, 382]], { w: 4.5 })
  strip(2010, 2480, 372, 9)
  d.line([[2004, 330], [2016, 352], [2002, 376], [2018, 398], [2006, 414]], { w: 4.5 })
  for (let i = 0; i < 5; i++) d.box(2060 + i * 74, 350 + i * 12, 40, 40, { w: 4, r: 5, op: 0.6 })
  d.text('steps/', 2340, 500, 34, { caps: false })
  scissors(d, 1986, 470, 1, -88)

  // 9:47 pm onward: reading the CadQuery. A wall's rails stop short so the next panel can pass.
  d.text('9:47 pm: reading the CadQuery', 1400, 640, 44, { caps: false })
  const wx = 1440,
    wy = 760,
    ww = 560,
    wh = 380,
    g = 40
  d.box(wx, wy, ww, wh, { w: 7, r: 6 })
  for (const y of [wy + 30, wy + 50, wy + wh - 50, wy + wh - 30]) d.poly([[wx + g + 30, y], [wx + ww - g - 30, y]], { w: 4.5 })
  for (const x of [wx + 30, wx + 50, wx + ww - 50, wx + ww - 30]) d.poly([[x, wy + g + 30], [x, wy + wh - g - 30]], { w: 4.5 })
  d.oval(wx + 48, wy + 48, 34, 34, { w: 5, ink: RED })
  d.text('PASS_THRU_GAP', 2040, 830, 36)
  d.arrow([[2036, 816], [1720, 780], [1500, 808]], { w: 4, head: 20, ink: RED })
  d.box(wx + 34, 650, 14, 150, { w: 5 })
  d.arrow([[wx + 80, 660], [wx + 80, 740]], { w: 4.5, head: 18 })
  d.text('so a panel can slide', 2040, 940, 36, { caps: false })
  d.text('past the other rails', 2040, 986, 36, { caps: false })
  d.text('“the AI confused trying to', 2040, 1050, 30, { caps: false, ink: PENCIL })
  d.text('ambitiously implement more', 2040, 1088, 30, { caps: false, ink: PENCIL })
  d.text('rails it did not understand”', 2040, 1126, 30, { caps: false, ink: PENCIL })

  // The pump tray's motor bore: round, then a diamond, then an octagon walked by a turtle.
  d.text('Mon 11:50 pm, the motor bore:', 1400, 1262, 34, { caps: false })
  d.oval(1490, 1400, 66, 66, { w: 6 })
  d.arrow([[1574, 1400], [1624, 1400]], { w: 4.5, head: 18 })
  d.poly([[1720, 1310], [1810, 1400], [1720, 1490], [1630, 1400]], { w: 6 }, true)
  d.arrow([[1830, 1400], [1880, 1400]], { w: 4.5, head: 18 })
  d.text('round', 1490, 1530, 32, { align: 'center', caps: false })
  d.text('diamond, 43 mm', 1720, 1530, 32, { align: 'center', caps: false })
  const O = [2140, 1420],
    r = 170,
    pts = []
  for (let k = 0; k <= 8; k++) {
    const a = ((22.5 + 45 * k) * Math.PI) / 180
    pts.push([O[0] + r * Math.cos(a), O[1] + r * Math.sin(a)])
  }
  const walked = []
  for (let k = 0; k < 6; k++) {
    const [ax, ay] = pts[k],
      [bx, by] = pts[k + 1]
    walked.push([ax, ay])
    if (k % 2 === 0) {
      const mx = (ax + bx) / 2,
        my = (ay + by) / 2,
        nx = (O[0] - mx) / r,
        ny = (O[1] - my) / r,
        tx = (bx - ax) / Math.hypot(bx - ax, by - ay),
        ty = (by - ay) / Math.hypot(bx - ax, by - ay)
      walked.push([mx - tx * 24, my - ty * 24], [mx - tx * 24 + nx * 14, my - ty * 24 + ny * 14], [mx + tx * 24 + nx * 14, my + ty * 24 + ny * 14], [mx + tx * 24, my + ty * 24])
    }
  }
  walked.push(pts[6])
  d.poly(walked, { w: 6 })
  for (let k = 6; k < 8; k++) d.poly([pts[k], pts[k + 1]], { w: 3.5, dash: [14, 12], ink: PENCIL })
  const [tx6, ty6] = pts[6],
    [tx7, ty7] = pts[7]
  turtle(d, tx6 + 14, ty6 - 40, 1.25, (Math.atan2(ty7 - ty6, tx7 - tx6) * 180) / Math.PI)
  d.text('fd, lt 45°, fd, lt 45° …', 1990, 1660, 32, { caps: false })
  d.text('Wed 7:26 pm: a Logo turtle', 1990, 1704, 32, { caps: false })
  d.text('walks the octagon’s ledges', 1990, 1744, 32, { caps: false })

  // Thursday: three struts printed. Friday 12:41 am: the split tip, after test fitting.
  d.text('Thu: three struts, printed to test', 1400, 1800, 36, { caps: false })
  const strut = (y, tip, ok) => {
    const L = 1420,
      R = 1920
    if (tip === 'split') {
      d.poly([[L, y - 20], [R - 90, y - 20], [R - 70, y - 34], [R - 40, y - 34], [R - 10, y - 14], [R, y - 4], [R - 70, y - 4], [R - 70, y + 4], [R, y + 4], [R - 10, y + 14], [R - 40, y + 34], [R - 70, y + 34], [R - 90, y + 20], [L, y + 20]], { w: 6 }, true)
    } else d.box(L, y - 20, R - L, 40, { w: 6, r: 3 })
    if (tip === 'grooves') for (const x of [R - 80, R - 44]) d.poly([[x, y - 20], [x + 9, y - 6], [x + 18, y - 20]], { w: 4.5 })
    if (tip === 'bumps') for (const x of [R - 70, R - 30]) d.arc(x, y - 20, 14, 12, 180, 360, { w: 5 })
    if (ok) d.line([[R + 30, y - 4], [R + 48, y + 18], [R + 86, y - 34]], { w: 9 })
  }
  strut(1870, 'grooves')
  strut(1940, 'bumps')
  strut(2020, 'split', true)
  d.text('Fri 12:41 am: the split', 2040, 1950, 32, { caps: false })
  d.text('tip, after test fitting', 2040, 1990, 32, { caps: false })
})
