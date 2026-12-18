// Week 40: Saturday 5 to Friday 11 December 2026. Mark1 is out of service, so every print runs on
// Mark2. Saturday the collet press is printed again and again until a steeper fork, one over and
// two up, comes out clean. An agent invents a garage. Monday night Mark1 gets a new heater and
// loses its fan cable. The shell's final draft prints for a day and a half. Three passing camera
// checks miss a lifted corner, and the handhold moves off the seam. Thursday the board tool's
// forks are deleted. Derek's typed words are from that week's sessions; two lines he said on
// camera were written down by an agent.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { agent, printer, pointing } from '../kit/cast.mjs'

const BOG = '#7a6a48'

export default spread((d) => {
  // The press seen from the front: a plate, and a fork whose slot straddles the tube.
  const press = (x, y, o = {}) => {
    d.box(x - 70, y - 70, 140, 22, { w: 5, r: 3 })
    d.poly([[x - 46, y - 48], [x - 46, y + 40], [x - 16, y + 40], [x - 16, y - 6], [x + 16, y - 6], [x + 16, y + 40], [x + 46, y + 40], [x + 46, y - 48]], { w: 5 })
    if (o.bubbly) for (const [dx, dy] of [[-34, 20], [-28, 32], [30, 26], [36, 12]]) d.oval(x + dx, y + dy, 5, 5, { w: 3 })
    if (o.wisp) for (const dx of [-30, 30]) d.line([[x + dx, y + 40], [x + dx + 6, y + 54], [x + dx - 4, y + 66]], { w: 2.5 })
    if (o.strand) d.poly([[x - 16, y + 18], [x + 16, y + 24]], { w: 2.5 })
    if (o.lift) d.line([[x - 70, y - 48], [x - 80, y - 58]], { w: 4, ink: RED })
  }

  // ---------------------------------------------------------------- left page
  d.text('wk 40', 100, 215, 130)
  d.text('Dec 5 – 11', 104, 300, 54)
  d.text('“(mark 2 is the available printer,', 640, 170, 28, { caps: false })
  d.text('mark 1 is still out of service)”', 640, 208, 28, { caps: false })
  d.text('– Sat 1:18 pm', 640, 246, 22, { caps: false, ink: PENCIL })

  // Saturday: the collet press, printed until the fork comes out clean.
  d.text('Sat: forks for the collet press', 100, 420, 40, { caps: false })
  ;[
    ['lifted, 45', { lift: true, bubbly: true }],
    ['cooler, 45', { bubbly: true }],
    ['wispy, 45', { wisp: true }],
    ['a strand', { strand: true }],
    ['63.4, clean', {}],
  ].forEach(([label, o], i) => {
    const x = 170 + i * 170
    press(x, 580, o)
    d.text(label, x, 690, 22, { align: 'center', caps: false, ink: i === 4 ? undefined : PENCIL })
  })
  d.line([[860, 540], [872, 556], [898, 520]], { w: 6 })
  d.poly([[960, 760], [1040, 760], [1040, 600]], { w: 4 })
  d.poly([[960, 760], [1040, 600]], { w: 5 })
  d.text('1', 1000, 790, 22, { align: 'center', caps: false })
  d.text('2', 1062, 690, 22, { caps: false })
  d.text('one over,', 1080, 740, 22, { caps: false, ink: PENCIL })
  d.text('two up', 1080, 770, 22, { caps: false, ink: PENCIL })
  d.text('the first layers 265 and 270 degrees, not 280', 100, 770, 22, { caps: false, ink: PENCIL })
  d.text('“So that is the best we’ve seen for that, and I’m quite excited.”', 100, 840, 26, { caps: false })
  d.text('– Sat evening, said on camera', 100, 876, 22, { caps: false, ink: PENCIL })

  // Sunday: an agent imagines the printer in a garage.
  d.text('Sun 2:36 am: “..... what garage are you talking about?”', 100, 990, 36, { caps: false })
  agent(d, 200, 1150, 0.8, 'happy')
  d.cloud(380, 1080, 110, 64, { w: 4 })
  d.poly([[330, 1110], [330, 1070], [380, 1040], [430, 1070], [430, 1110]], { w: 4 })
  d.box(360, 1080, 40, 30, { w: 3 })
  d.oval(290, 1140, 10, 8, { w: 3.5 })
  d.oval(262, 1160, 6, 5, { w: 3 })
  d.box(620, 1040, 200, 150, { w: 5, r: 4 })
  d.poly([[720, 1040], [720, 1190]], { w: 3 })
  d.poly([[620, 1115], [820, 1115]], { w: 3 })
  printer(d, 920, 1290, 0.42)
  d.text('indoors, as always', 920, 1330, 22, { align: 'center', caps: false, ink: PENCIL })

  // Monday night: Mark1, fixed one thing, broke another.
  d.text('Mon night: Mark1, fixed one, broke one', 100, 1430, 40, { caps: false })
  d.box(160, 1490, 140, 110, { w: 6, r: 8 })
  d.box(176, 1600, 108, 44, { w: 6, r: 4 })
  d.poly([[214, 1644], [230, 1670], [246, 1644]], { w: 5 })
  for (const [x, y] of [[150, 1590], [310, 1600], [300, 1650]]) d.line([[x - 8, y], [x + 8, y], [x, y - 8], [x, y + 8]], { w: 3 })
  d.text('new heater', 230, 1712, 22, { align: 'center', caps: false, ink: PENCIL })
  d.oval(460, 1560, 56, 56, { w: 6 })
  for (const a of [0, 120, 240]) d.at(460, 1560, 1, a, () => d.oval(26, 0, 22, 10, { w: 4 }))
  d.line([[516, 1560], [560, 1570], [580, 1556], [594, 1574], [610, 1560]], { w: 4 })
  d.line([[618, 1550], [632, 1566], [620, 1576], [636, 1590]], { w: 4, ink: RED })
  d.text('fan cable, pinched', 520, 1660, 22, { align: 'center', caps: false, ink: PENCIL })
  d.box(760, 1500, 160, 110, { w: 6, r: 4 })
  d.poly([[760, 1530], [920, 1530]], { w: 3 })
  d.poly([[840, 1500], [840, 1530]], { w: 3 })
  d.text('a new fan,', 840, 1650, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('shipped Friday', 840, 1680, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('“Broke the part cooling fan cable so need a new part cooling fan, while', 100, 1790, 24, { caps: false })
  d.text('replacing left hotend heating assembly on mark 1” – Mon 10:31 pm', 100, 1824, 24, { caps: false })
  d.text('“(cable got pinched between things it should not have been when doing', 100, 1880, 24, { caps: false })
  d.text('final clamping)” – 10:32 pm', 100, 1914, 24, { caps: false })

  // ---------------------------------------------------------------- right page
  // Sunday to Monday: the shell's final draft.
  d.text('Sun–Mon: the shell, final draft', 1400, 215, 40, { caps: false })
  d.box(1440, 280, 380, 300, { w: 7, r: 28 })
  d.line([[1450, 572], [1520, 572], [1600, 566], [1640, 556]], { w: 3, ink: RED })
  d.poly([[1440, 580], [1820, 580]], { w: 4 })
  d.oval(1900, 360, 46, 46, { w: 5 })
  d.poly([[1900, 360], [1900, 330]], { w: 4 })
  d.poly([[1900, 360], [1924, 372]], { w: 4 })
  d.text('36 h 46 m', 1960, 370, 26, { caps: false })
  d.text('1,015 layers, 1,218 g', 1960, 410, 22, { caps: false, ink: PENCIL })
  d.text('the walls: great', 1880, 480, 24, { caps: false })
  d.text('layer 1 peeled off layer 2', 1880, 516, 24, { caps: false, ink: RED })
  d.text('so the cool start stays on small parts', 1880, 552, 22, { caps: false, ink: PENCIL })
  d.text('“a lot of it did turn out amazing for a 30-hour print” – Mon, said on camera', 1400, 640, 24, { caps: false })

  // Tuesday and Wednesday: three passes, and a corner the camera could not see.
  d.text('Tue–Wed: three passes and a lifted corner', 1400, 760, 40, { caps: false })
  for (let i = 0; i < 3; i++) {
    const x = 1480 + i * 140
    agent(d, x, 870, 0.6, 'happy', {
      arms: [
        [[-30, 54], [-50, 30], [-50, -20]],
        [[30, 54], [50, 30], [50, -20]],
      ],
    })
    d.box(x - 46, 778, 92, 36, { w: 4, r: 4 })
    d.text('PASS', x, 806, 20, { align: 'center' })
  }
  d.poly([[1890, 780], [1890, 990]], { w: 7 })
  d.hatch([[1880, 780], [1900, 780], [1900, 990], [1880, 990]], { gap: 10, w: 2.5, op: 0.5 })
  d.line([[1960, 980], [2100, 980], [2140, 972], [2170, 950]], { w: 6 })
  d.poly([[1960, 980], [1960, 930], [2170, 930], [2170, 950]], { w: 6 })
  const nest = []
  for (let s = 0; s < 30; s++) nest.push([2250 + 34 * Math.sin(s * 0.8) + 10 * Math.sin(s * 2.4), 966 + 12 * Math.cos(s * 1.1)])
  d.line(nest, { w: 2.5 })
  d.poly([[2220, 930], [2250, 900], [2280, 930]], { w: 4 })
  pointing(d, 2180, 948, 0.7, -10)
  d.text('a knife-edge, 14.65 mm', 2250, 1030, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('“But please do stop the print if you see lifting.” – Tue 2:49 am', 1400, 1080, 26, { caps: false })
  d.poly([[1440, 1180], [2040, 1180]], { w: 5 })
  d.poly([[1640, 1150], [1640, 1210]], { w: 4, ink: RED })
  d.text('seam', 1640, 1250, 20, { align: 'center', caps: false, ink: RED })
  d.box(1561, 1160, 160, 40, { w: 3, dash: [8, 6], ink: PENCIL })
  d.box(1673, 1160, 160, 40, { w: 6, r: 4 })
  d.arrow([[1600, 1140], [1700, 1140]], { w: 4, head: 12 })
  d.text('the handhold moves off the seam,', 2080, 1170, 22, { caps: false, ink: PENCIL })
  d.text('Y 174–254 to Y 230–310', 2080, 1202, 22, { caps: false, ink: PENCIL })

  // Thursday: the board tool's forks, sunk.
  d.text('Thu: “it just feels like a real mess of a quagmire”', 1400, 1340, 36, { caps: false })
  const bog = [[1440, 1520], [1500, 1490], [1600, 1500], [1700, 1484], [1820, 1496], [1900, 1520], [1880, 1580], [1760, 1600], [1600, 1596], [1480, 1584]]
  d.wash(bog, BOG, 0.35)
  d.shape(bog, { w: 5 })
  d.at(1600, 1470, 1, -14, () => {
    d.box(-70, -40, 140, 80, { w: 5, r: 4 })
    for (const [x, y] of [[-40, -14], [0, 10], [36, -20]]) d.oval(x, y, 7, 7, { w: 3 })
    d.line([[-40, -14], [0, 10], [36, -20]], { w: 2.5 })
  })
  for (let i = 0; i < 8; i++) {
    const x = 1720 + (i % 4) * 44,
      y = 1520 + Math.floor(i / 4) * 34
    d.oval(x, y - 14, 4, 4, { w: 3 })
    d.oval(x + 12, y - 14, 4, 4, { w: 3 })
    d.poly([[x, y - 10], [x + 6, y], [x + 12, y - 10]], { w: 2.5 })
  }
  d.text('eight forks of the board tool, deleted;', 1960, 1500, 22, { caps: false, ink: PENCIL })
  d.text('an update had moved 117 of 132 traces', 1960, 1532, 22, { caps: false, ink: PENCIL })
  d.text('board rev 2: 11 of 12 ground pads had no via', 1960, 1576, 22, { caps: false, ink: PENCIL })
  d.text('– Thu 7:11 pm', 1400, 1640, 22, { caps: false, ink: PENCIL })

  // All week: Mark2 did every job.
  d.text('Mon–Fri: Mark2, every job', 1400, 1750, 40, { caps: false })
  printer(d, 1520, 2010, 0.45)
  for (let i = 0; i < 8; i++) {
    const x = 1660 + i * 96
    d.poly([[x + 10, 1830], [x + 84, 1830], [x + 84, 1880], [x + 10, 1880], [x, 1866], [x, 1844]], { w: 4 }, true)
    d.oval(x + 12, 1855, 4, 4, { w: 3 })
  }
  d.text('36 min', 1702, 1918, 20, { align: 'center', caps: false, ink: PENCIL })
  d.text('36 h 46 m', 2034, 1918, 20, { align: 'center', caps: false, ink: PENCIL })
  d.text('“Alright, mark 2 bed is clear, let’s do front bottom', 1660, 1980, 24, { caps: false })
  d.text('on mark 2 next, thanks” – Fri 4:24 pm', 1660, 2014, 24, { caps: false })
})
