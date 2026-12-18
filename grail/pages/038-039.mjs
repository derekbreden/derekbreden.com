// Week 19: Saturday 11 to Friday 17 July 2026. The first circuit board is readied for its first
// order: every pad gets its paste, gas in the cabinet cuts the compressor whatever the firmware
// does. Tuesday Derek can't look at the board any more and moves parts by hand to show the agents
// that parts can move. Wednesday 12:31 am the order is placed: ten boards. Thursday the box is cut
// into four pieces so each fits the printer; Friday the funnel goes through five shapes before a
// report card closes the week. Derek's words are from that week's sessions and his two commits.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { agent, pinch } from '../kit/cast.mjs'

const BOARD = '#3a3a3a',
  SOLDER = '#b9bcc0'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 19', 100, 215, 130)
  d.text('Jul 11 – 17', 104, 300, 54)

  // Tuesday: boxed in on all four sides, and a human hand moving parts.
  d.text('Tue: “boxed on all four sides”', 100, 430, 40, { caps: false })
  d.box(140, 500, 520, 380, { w: 7, r: 10 })
  for (const [x, y, w, h] of [
    [190, 540, 90, 60],
    [330, 540, 120, 80],
    [500, 560, 110, 60],
    [190, 700, 80, 120],
    [500, 700, 110, 120],
  ])
    d.box(x, y, w, h, { w: 5, r: 4 })
  d.box(320, 680, 140, 140, { w: 5, dash: [10, 8], ink: PENCIL })
  agent(d, 390, 715, 0.42, 'worried')
  pinch(d, 610, 760, 1, -20)
  d.arrow([[560, 690], [640, 650]], { w: 4, head: 16, ink: RED })
  d.text('“I can’t look at this board anymore.” – Tue 11:08 am', 100, 940, 30, { caps: false })
  d.text('“Human moving things to show agent so many', 100, 1000, 30, { caps: false })
  d.text('things can move” – his commit, Tue 12:52 pm', 100, 1038, 30, { caps: false })
  d.text('“No. Stop.” … “you just say “blocked by X”', 100, 1100, 30, { caps: false })
  d.text('instead of “how can X move”.” – 12:53 pm', 100, 1138, 30, { caps: false })

  // The paste: half the pads would have gone dry.
  d.text('Sun–Mon: paste on every pad', 100, 1280, 40, { caps: false })
  const chip = (x, wet) => {
    d.box(x, 1360, 200, 120, { w: 6, r: 6 })
    for (let i = 0; i < 6; i++)
      for (const y of [1340, 1500]) {
        const px = x + 20 + i * 32,
          dry = !wet && i % 2
        d.box(px, y - 10, 16, 20, { w: 3.5, ink: dry ? RED : undefined })
        if (!dry) d.wash([[px + 2, y - 8], [px + 14, y - 8], [px + 14, y + 8], [px + 2, y + 8]], SOLDER, 0.9)
      }
  }
  chip(130, false)
  d.arrow([[360, 1420], [430, 1420]], { w: 5, head: 18 })
  chip(470, true)
  d.text('148 of 330 dry', 140, 1580, 28, { caps: false, ink: RED })
  d.text('330 of 330', 490, 1580, 28, { caps: false })

  // Monday 6:15 am: gas in the cabinet stops the compressor, whatever the firmware says.
  d.text('Mon: two keys to run the compressor', 100, 1720, 40, { caps: false })
  d.line([[400, 1790], [480, 1790], [520, 1800], [550, 1840], [520, 1880], [480, 1890], [400, 1890], [400, 1790]], { w: 7 })
  d.poly([[300, 1815], [400, 1815]], { w: 5 })
  d.poly([[300, 1865], [400, 1865]], { w: 5 })
  d.poly([[550, 1840], [660, 1840]], { w: 5 })
  d.text('ESP32', 290, 1822, 28, { align: 'right' })
  d.text('no gas', 290, 1874, 28, { align: 'right', caps: false })
  d.text('compressor', 680, 1850, 28, { caps: false })
  d.text('Y = A · B', 420, 1950, 30, { caps: false })

  // ---------------------------------------------------------------- right page
  // Wednesday 12:31 am: ten boards ordered.
  d.text('Wed 12:31 am: ten boards ordered', 1400, 215, 42, { caps: false })
  for (let i = 0; i < 10; i++) {
    const x = 1470 + i * 7,
      y = 320 - i * 9
    d.box(x, y, 300, 220, { w: 4, r: 8, op: i < 9 ? 0.5 : 1 })
  }
  d.wash([[1536, 241], [1832, 241], [1832, 457], [1536, 457]], BOARD, 0.18)
  d.box(1560, 280, 70, 70, { w: 4 })
  d.box(1660, 280, 110, 50, { w: 4 })
  for (let k = 0; k < 5; k++) d.oval(1800, 290 + k * 30, 6, 6, { w: 4 })
  d.poly([[1534, 236], [1838, 236]], { w: 8, ink: PENCIL })
  d.poly([[1534, 462], [1838, 462]], { w: 8, ink: PENCIL })
  d.text('×10', 1862, 410, 52, { caps: false })
  d.text('4 layers, black, rails top and bottom', 1470, 600, 28, { caps: false, ink: PENCIL })
  d.text('“Alright, order has', 2010, 300, 30, { caps: false })
  d.text('been placed.”', 2010, 338, 30, { caps: false })
  d.text('“Board size is a concern,', 2010, 410, 26, { caps: false, ink: PENCIL })
  d.text('but it is much less of a', 2010, 442, 26, { caps: false, ink: PENCIL })
  d.text('concern than getting the', 2010, 474, 26, { caps: false, ink: PENCIL })
  d.text('board right on the first', 2010, 506, 26, { caps: false, ink: PENCIL })
  d.text('try” – Mon', 2010, 538, 26, { caps: false, ink: PENCIL })

  // Thursday night: the box, cut in four so each piece fits the printer.
  d.text('Thu 9:10 pm: the box, in four pieces', 1400, 680, 40, { caps: false })
  for (let i = 0; i < 4; i++) {
    const x = 1440 + i * 270
    d.box(x, 740, 230, 230, { w: 4, dash: [12, 9], ink: PENCIL })
    d.box(x + 30 + (i % 2) * 6, 770 + (i > 1 ? 30 : 0), 170 - (i % 2) * 20, 170 - (i > 1 ? 30 : 0), { w: 7, r: 6 })
  }
  d.text('390 tall would not fit: 352.1 now', 1440, 1030, 28, { caps: false })

  // Friday: five funnels against a 440 mL bottle.
  d.text('Fri: five funnels before 4 pm', 1400, 1180, 40, { caps: false })
  const sizes = [633, 707, 537, 576, 499]
  sizes.forEach((ml, i) => {
    const x = 1470 + i * 130,
      h = ml * 0.45
    d.box(x, 1560 - h, 80, h, { w: 5 })
    d.text(String(ml), x + 40, 1600, 26, { align: 'center' })
  })
  d.line([[1440, 1560 - 440 * 0.45], [2140, 1560 - 440 * 0.45]], { w: 4, dash: [14, 10], ink: RED })
  d.text('a 440 mL bottle', 2160, 1570 - 440 * 0.45, 26, { caps: false, ink: RED })
  d.line([[1440, 1562], [2140, 1562]], { w: 5 })
  d.text('“The funnel is horrible. I want a simple shape. I want it to', 1400, 1680, 28, { caps: false })
  d.text('hold a full 440ml sodastream flavoring bottle easily.” – 11:29 am', 1400, 1716, 28, { caps: false })
  d.text('“just get me my damn simple funnel back.” – 1:16 pm', 1400, 1772, 28, { caps: false })

  // Friday night's report card.
  d.text('Fri 11:10 pm:', 1400, 1880, 30, { caps: false })
  d.text('the report card', 1400, 1918, 30, { caps: false })
  const card = [
    ['gates', 100, '6/6'],
    ['shaped', 92],
    ['located', 64],
    ['held', 28],
    ['placed', 12],
    ['routed', 0],
  ]
  card.forEach(([t, p, label], i) => {
    const x = 1830 + (i % 3) * 230,
      y = 1880 + Math.floor(i / 3) * 70
    d.text(t, x, y, 24, { caps: false })
    d.box(x + 104, y - 20, 100, 22, { w: 3.5 })
    if (p) d.wash([[x + 106, y - 18], [x + 104 + p, y - 18], [x + 104 + p, y], [x + 106, y]], p > 60 ? '#7fae7a' : '#d9a62e', 0.7)
    d.text(label ?? `${p}%`, x + 104, y + 30, 20, { caps: false, ink: PENCIL })
  })
})
