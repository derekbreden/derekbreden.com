// Week 21: Saturday 25 to Friday 31 July 2026. Sunday night Derek sees a taller, narrower machine
// and forks the whole design to draw it; the sink cabinet is measured and width proves the only
// real constraint. Sunday a pump line that dipped and rose is laid flat. Thirteen printed tool
// cards review the build. Monday the Lite edition is deleted. Midweek the instructions file swings
// from 457 to 2,387 words. Thursday a dragged tee leaves its ports behind; Friday everything moves
// together. Derek's words are from that week's Claude sessions and his commit.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'

const CO2 = '#c0453a',
  FLUID = '#4f7fb0'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 21', 100, 215, 130)
  d.text('Jul 25 – 31', 104, 300, 54)

  // The sink cabinet, to scale: two machines, the disposal and the CO2 tank.
  d.text('Mon: what fits under a sink', 100, 430, 40, { caps: false })
  const k = 0.95
  d.line([[100, 480], [1200, 480]], { w: 9 })
  d.poly([[110, 480], [110, 1120]], { w: 6 })
  d.poly([[1190, 480], [1190, 1120]], { w: 6 })
  d.line([[100, 1120], [1200, 1120]], { w: 7 })
  // The disposal hanging from the drain.
  d.box(530, 480, 60, 40, { w: 5 })
  d.box(470, 520, 240 * k, 360 * k, { w: 6, r: 40 })
  d.text('disposal', 470 + 120 * k, 720, 24, { align: 'center', caps: false })
  // CO2 cylinder.
  d.shape([[1060, 1118, 'c'], [1060, 700], [1074, 670], [1124, 662], [1174, 670], [1180, 700], [1180, 1118, 'c']], { w: 6, ink: CO2 })
  d.text('CO2', 1120, 900, 26, { align: 'center' })
  // The kitchen machine, and the thin one drawn over it.
  d.box(140, 1118 - 337.7 * k, 317 * k, 337.7 * k, { w: 6, dash: [14, 10], ink: PENCIL })
  d.box(780, 1118 - 400 * k, 215 * k, 400 * k, { w: 8, r: 6 })
  d.text('kitchen, 317 wide', 140, 1170, 26, { caps: false, ink: PENCIL })
  d.text('thin, 215 wide', 780, 1170, 26, { caps: false })
  d.text('“I have a vision of a taller/narrower enclosure.”', 100, 1240, 30, { caps: false })
  d.text('… “We are designing here.” – Sun 9:18 pm', 100, 1278, 30, { caps: false })
  d.text('“width is the only real constraint.” – Mon 9:32 pm', 100, 1330, 30, { caps: false })

  // Sunday evening: a line that dipped and climbed, laid flat.
  d.text('Sun: lay it flat', 100, 1460, 40, { caps: false })
  d.tube([[140, 1540], [260, 1540], [280, 1560], [280, 1650], [300, 1670], [380, 1670], [400, 1650], [400, 1560], [420, 1540], [540, 1540]], 16, { w: 4 })
  d.text('115 down, 102 up', 200, 1720, 24, { caps: false, ink: RED })
  d.arrow([[580, 1600], [640, 1600]], { w: 5, head: 18 })
  d.tube([[680, 1600], [1000, 1600]], 16, { w: 4 })
  d.text('256.2 to 107.9 mm', 700, 1650, 24, { caps: false })
  d.text('“yes I want the whole damn thing horizontal, lol.”', 100, 1790, 30, { caps: false })
  d.text('– Sun 8:31 pm', 100, 1828, 24, { caps: false, ink: PENCIL })

  // Thirteen tool cards, one per machine.
  for (let i = 0; i < 13; i++) d.box(110 + i * 20, 1930 - i * 4, 110, 130, { w: 3.5, r: 4, op: i < 12 ? 0.55 : 1 })
  d.text('13 tool cards, one per machine:', 520, 1940, 26, { caps: false })
  d.text('“a great physical artifact for me to review', 520, 1976, 26, { caps: false })
  d.text('our entire device and our production plan.”', 520, 2012, 26, { caps: false })

  // ---------------------------------------------------------------- right page
  // Monday 5:59 pm: the Lite edition is deleted.
  d.shape([[1440, 520, 'c'], [1440, 330], [1460, 270], [1520, 250], [1580, 270], [1600, 330], [1600, 520, 'c']], { w: 7 })
  d.line([[1410, 520], [1630, 522]], { w: 6 })
  d.text('Lite', 1520, 380, 40, { align: 'center', caps: false })
  d.text('58 files', 1520, 440, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('“Let’s just get rid of lite', 1660, 330, 32, { caps: false })
  d.text('and simplify our lives', 1660, 372, 32, { caps: false })
  d.text('greatly.” – Mon 5:59 pm', 1660, 414, 32, { caps: false })

  // Wednesday: packing it by hand.
  d.text('“This is Tetris. A corridor can be made anywhere.”', 1400, 660, 32, { caps: false })
  for (const [x, y, w, h] of [
    [1440, 720, 120, 60],
    [1560, 720, 60, 120],
    [1620, 720, 180, 60],
    [1440, 780, 60, 120],
    [1500, 780, 60, 60],
    [1620, 780, 60, 120],
    [1680, 780, 120, 60],
    [1500, 840, 120, 60],
    [1680, 840, 120, 60],
  ])
    d.box(x, y, w, h, { w: 5 })
  d.line([[1440, 900], [1560, 900], [1560, 840]], { w: 4, ink: FLUID })
  d.text('– Wed 11:13 am', 1840, 800, 26, { caps: false, ink: PENCIL })

  // The instructions file, by word count, through the week.
  d.text('CLAUDE.md, in words', 1400, 1010, 38, { caps: false })
  const words = [1353, 2387, 606, 457, 774]
  const wx = (i) => 1510 + i * 165,
    wy = (n) => 1340 - n * 0.092
  d.poly([[1440, 1050], [1440, 1340, 'c'], [2200, 1340]], { w: 5 })
  d.poly(words.map((n, i) => [wx(i), wy(n)]), { w: 5 })
  words.forEach((n, i) => {
    d.oval(wx(i), wy(n), 7, 7, { w: 6 })
    d.text(n.toLocaleString('en-US'), wx(i), wy(n) - 24, 26, { align: 'center' })
  })
  d.text('“CLAUDE.md changes are sacred” – Wed 11:20 pm', 1400, 1410, 28, { caps: false })
  d.text('“Okay I fixed it.” – his commit, 11:39 pm', 1400, 1448, 28, { caps: false })

  // Thursday: a dragged tee leaves its ports behind. Friday: everything moves.
  d.text('Thu: the collets stayed behind', 1400, 1580, 38, { caps: false })
  for (const [x, y] of [
    [1480, 1700],
    [1560, 1650],
    [1560, 1750],
  ])
    d.oval(x, y, 20, 20, { w: 4, dash: [8, 6], ink: PENCIL })
  d.poly([[1480, 1700], [1560, 1700], [1560, 1650]], { w: 3, dash: [8, 6], ink: PENCIL })
  d.poly([[1560, 1700], [1560, 1750]], { w: 3, dash: [8, 6], ink: PENCIL })
  d.arrow([[1620, 1700], [1700, 1700]], { w: 5, head: 18 })
  d.tube([[1740, 1700], [1840, 1700]], 30, { w: 6, ends: true })
  d.tube([[1820, 1640], [1820, 1760]], 30, { w: 6, ends: true })
  d.text('“Why aren’t the collets part of the assembly', 1400, 1840, 28, { caps: false })
  d.text('I rotated?” – Thu 2:57 pm', 1400, 1876, 28, { caps: false })
  d.text('“EVERYTHING MOVES.” – Fri 8:24 pm', 1400, 1940, 34, { caps: false, ink: RED })
  d.text('“I know it when I see it.” … “This thing is going to be shipped.”', 1400, 1996, 26, { caps: false })
})
