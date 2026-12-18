// Week 18: Saturday 4 to Friday 10 July 2026. The controller board shrinks five times, from
// 104.75 × 77.65 mm to 85.05 × 72.85, partly by Derek moving parts himself. The cold core loses
// its foam caps for one thin lid. Monday a phone-powered demo is built and shelved over 3 µm.
// Tuesday an agent decides hand routing is the obstacle at 1:25 pm, and at 5:35 pm Derek commits
// the hardest corner hand-routed with no vias. From Wednesday night the board's routing score
// climbs from 32 to 100 and it drops to four layers. Derek's words are his commits that week.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { agent, phone } from '../kit/cast.mjs'

const COPPER = '#b0602e'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 18', 100, 215, 130)
  d.text('Jul 4 – 10', 104, 300, 54)

  // Five outlines, one inside the next, all from the same corner.
  d.text('the board, five sizes', 640, 200, 40, { caps: false })
  const k = 7.4
  const sizes = [
    [104.75, 77.65, 'Sat'],
    [98, 76, 'Sun 3:47 am'],
    [95, 76, 'Sun 4:14 pm'],
    [85.05, 76, ''],
    [85.05, 72.85, 'Fri night'],
  ]
  sizes.forEach(([w, h, t], i) => {
    d.box(140, 960 - h * k, w * k, h * k, { w: i === 4 ? 8 : 4, ink: i === 4 ? undefined : PENCIL })

  })
  sizes.forEach(([w, h, t], i) => d.text(`${t || 'then'}: ${w} × ${h}`, 960, 500 + i * 46, 24, { caps: false, ink: i === 4 ? undefined : PENCIL }))
  d.text('mm, all from one corner', 960, 740, 24, { caps: false, ink: PENCIL })
  d.text('“Human adjusting but left it at a broken point', 100, 1100, 30, { caps: false })
  d.text('for agent to fix” – Sun 1:27 pm', 100, 1138, 30, { caps: false })
  d.text('“Commiting point in time with degenerate trace', 100, 1196, 30, { caps: false })
  d.text('that shows no error” – Sun 11:18 pm', 100, 1234, 30, { caps: false })

  // Saturday night: the cold core's caps off, one thin lid on.
  d.text('Sat: caps off, lid on', 100, 1380, 40, { caps: false })
  const core = (x, caps) => {
    d.box(x, 1500, 240, 300, { w: 6, r: 10 })
    d.hatch([[x, 1500], [x + 240, 1500], [x + 240, 1800], [x, 1800]], { angle: 40, gap: 30, w: 3, op: 0.5 })
    if (caps) {
      d.box(x - 10, 1440, 260, 56, { w: 6, r: 6 })
      d.box(x - 10, 1804, 260, 56, { w: 6, r: 6 })
    } else d.box(x - 6, 1484, 252, 14, { w: 6, r: 4 })
  }
  core(140, true)
  d.arrow([[440, 1650], [520, 1650]], { w: 6, head: 22 })
  core(580, false)
  d.text('two 20 mm caps', 130, 1910, 26, { caps: false })
  d.text('one 3 mm lid: 40 mm shorter', 560, 1910, 26, { caps: false })

  // ---------------------------------------------------------------- right page
  // Tuesday: the hardest corner, and two answers to it in one afternoon.
  d.text('Tue: the USB-C corner', 1400, 215, 42, { caps: false })
  d.box(1440, 290, 140, 230, { w: 7, r: 30 })
  for (let i = 0; i < 6; i++) d.box(1600, 300 + i * 34, 30, 18, { w: 4 })
  d.line([[1630, 310], [1720, 310], [1760, 340], [1840, 340]], { w: 5, ink: COPPER })
  d.line([[1630, 344], [1700, 344], [1720, 380], [1700, 414], [1630, 412]], { w: 5, ink: COPPER })
  d.line([[1630, 378], [1680, 378], [1740, 420], [1840, 420]], { w: 5, ink: COPPER })
  d.line([[1630, 446], [1760, 446], [1800, 480], [1840, 480]], { w: 5, ink: COPPER })
  d.line([[1630, 480], [1700, 500], [1840, 520]], { w: 5, ink: COPPER })
  d.text('no vias', 1860, 430, 30, { caps: false })
  d.text('1:25 pm, an agent: “the hand-routing was the obstacle.”', 1400, 600, 28, { caps: false, ink: PENCIL })
  d.text('5:35 pm, Derek: “This is what manual traces with', 1400, 656, 30, { caps: false })
  d.text('no vias through the hardest problem on the board', 1400, 694, 30, { caps: false })
  d.text('looks like”', 1400, 732, 30, { caps: false })

  // Wednesday night to Friday afternoon: an honest count, then the climb.
  d.text('Wed–Fri: the climb', 1400, 860, 42, { caps: false })
  d.balloon(1420, 900, 200, 110, 1520, 1060, { w: 5 })
  d.text('90%', 1520, 974, 44, { align: 'center', caps: false })
  d.poly([[1430, 920], [1610, 1000]], { w: 5, ink: RED })
  d.text('really 54%', 1430, 1100, 28, { caps: false, ink: RED })
  const scores = [
    [32, 'Wed 11pm'],
    [43, 'Thu 5am'],
    [54, 'Fri 10am'],
    [72, '12:14'],
    [81, '12:27'],
    [100, '2:44pm'],
  ]
  const sx = (i) => 1720 + i * 140,
    sy = (v) => 1260 - v * 3.4
  d.poly(scores.map(([v], i) => [sx(i), sy(v)]), { w: 5 })
  scores.forEach(([v, t], i) => {
    d.oval(sx(i), sy(v), 8, 8, { w: 6 })
    d.text(String(v), sx(i), sy(v) - 26, 26, { align: 'center' })
    d.text(t, sx(i), 1310, 20, { align: 'center', caps: false, ink: PENCIL })
  })
  d.text('Fri: six layers to four', 1720, 1370, 28, { caps: false })

  // Monday: a phone to power the board, and watchers watching it.
  d.text('Mon: “Phone power watcher watcher”', 1400, 1500, 38, { caps: false })
  phone(d, 1500, 1720, 0.8, 'calm')
  agent(d, 1720, 1680, 0.6, 'calm')
  agent(d, 1940, 1680, 0.6, 'calm')
  agent(d, 2160, 1680, 0.6, 'worried')
  for (const [x0, x1] of [
    [1680, 1560],
    [1900, 1770],
    [2120, 1990],
  ])
    d.arrow([[x0, 1660], [x1, 1660]], { w: 3.5, head: 14, dash: [10, 8] })
  d.text('shelved Tue 12:41 am over 3 µm of clearance', 1400, 1900, 26, { caps: false, ink: PENCIL })
  d.text('“Comments are a code smell (human Derek', 1400, 1980, 28, { caps: false })
  d.text('committed this just now)” – Wed 11:05 pm', 1400, 2016, 28, { caps: false })
})
