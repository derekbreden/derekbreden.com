// Week 39: Saturday 28 November to Friday 4 December 2026. Saturday a new agent, Neon, wins a
// four-way bake-off and does most of the week's work; a fast "349" types as "39". The water
// handling starts at the bottom, with a sloped basin and a sump. A lid that keeps lifting at one
// corner is held down by a snap-off brim, coupon 8 of 8. Mark1 grows a blob and goes out of
// commission. The weld rotator gets springs to keep its copper touching. Derek's words are from
// that week's sessions.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { agent, face, printer } from '../kit/cast.mjs'

const FLUID = '#4f7fb0',
  COPPER = '#b0602e',
  RIBBON = '#c0453a'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 39', 100, 215, 130)
  d.text('Nov 28 – Dec 4', 104, 300, 54)
  d.text('“We need to solve the problem,', 680, 170, 30, { caps: false })
  d.text('not just make the signal go away.”', 680, 210, 30, { caps: false })
  d.text('– Fri 11:44 am, a clumping alert', 680, 248, 22, { caps: false, ink: PENCIL })

  // Saturday: four agents race to build one view; Neon keeps the job.
  d.text('Sat: a bake-off, and Neon joins', 100, 420, 40, { caps: false })
  d.poly([[120, 640], [1100, 640]], { w: 4 })
  ;[
    ['Sol', 13],
    ['Neon', 19],
    ['Sonnet', 28],
    ['Inkling', 38],
  ].forEach(([name, min], i) => {
    const x = 200 + i * 240
    agent(d, x, 530, 0.55, i === 1 ? 'happy' : 'calm')
    d.text(name, x, 700, 24, { align: 'center', caps: false })
    d.text(`${min} min`, x, 732, 20, { align: 'center', caps: false, ink: PENCIL })
  })
  d.poly([[440, 460], [452, 500], [464, 460]], { w: 5, ink: RIBBON })
  d.oval(452, 450, 14, 14, { w: 5, ink: RIBBON })
  d.text('the week’s commits by trailer: Neon 183, Codex 19, Claude 8', 100, 800, 22, { caps: false, ink: PENCIL })
  // The keyboard on the screen: three taps, two digits.
  for (const [i, n] of ['3', '4', '9'].entries()) {
    d.box(140 + i * 90, 870, 70, 70, { w: 5, r: 8 })
    d.text(n, 175 + i * 90, 920, 34, { align: 'center', caps: false })
  }
  d.arrow([[430, 905], [490, 905]], { w: 4, head: 12 })
  d.box(510, 870, 150, 70, { w: 5, r: 8 })
  d.text('39', 585, 920, 34, { align: 'center', caps: false, ink: RED })
  d.text('“I tried typing 3 numbers “349” quickly and I got “39”. Please fix.”', 100, 1010, 24, { caps: false })
  d.text('– Sat 6:55 pm; beeps 30 ms apart smear, 75 ms apart are crisp', 100, 1044, 22, { caps: false, ink: PENCIL })

  // Saturday night and Sunday: water, from the bottom up.
  d.text('Sat night: start at the bottom', 100, 1150, 40, { caps: false })
  d.poly([[140, 1220], [420, 1330], [470, 1330], [470, 1380], [530, 1380], [530, 1330], [580, 1330], [860, 1220]], { w: 6 })
  for (const [x, y] of [[200, 1210], [320, 1240], [700, 1250], [800, 1222]]) {
    d.shape([[x, y - 12, 'c'], [x + 7, y + 2], [x, y + 9], [x - 7, y + 2]], { w: 3.5, ink: FLUID })
  }
  d.arrow([[260, 1262], [420, 1322]], { w: 3, head: 10, ink: FLUID })
  d.arrow([[740, 1262], [580, 1322]], { w: 3, head: 10, ink: FLUID })
  d.wash([[474, 1356], [526, 1356], [526, 1376], [474, 1376]], FLUID, 0.5)
  d.text('the sump', 500, 1420, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('20 of 20 drips', 900, 1290, 22, { caps: false, ink: PENCIL })
  d.text('reach it', 900, 1320, 22, { caps: false, ink: PENCIL })
  d.text('“I’d rather start at the bottom and work our way up.” – Sat 10:27 pm', 100, 1490, 26, { caps: false })

  // Sunday to Tuesday: the lid's corner, held down by a snap-off brim.
  d.text('Sun–Tue: the corner that kept lifting', 100, 1600, 40, { caps: false })
  d.poly([[160, 1780], [520, 1780], [520, 1690], [160, 1690]], { w: 6 }, true)
  for (const [x, y] of [[160, 1690], [520, 1690], [160, 1780], [520, 1780]]) d.oval(x, y, 9, 9, { w: 6 })
  d.line([[160, 1690], [230, 1660], [340, 1700], [450, 1662], [520, 1690]], { w: 3, ink: RED })
  d.text('rubber band, corners for anchors', 340, 1830, 20, { align: 'center', caps: false, ink: PENCIL })
  for (let i = 1; i <= 8; i++) {
    const x = 600 + (i - 1) * 68
    d.box(x, 1690, 54, 26, { w: 4, r: 3 })
    d.text(String(i), x + 27, 1750, 20, { align: 'center', caps: false, ink: i === 8 ? RIBBON : PENCIL })
  }
  d.oval(1103, 1703, 44, 30, { w: 4, ink: RIBBON })
  d.text('“…imagine the layer as consisting of something with properties not unlike', 100, 1890, 22, { caps: false })
  d.text('a rubber band, and you can imagine each corner as an anchor point…” – Sun 8:19 pm', 100, 1920, 22, { caps: false })
  d.text('“I haven’t liked brims - they seem to do so little in situations like this.” – Mon 10:49 am', 100, 1966, 22, { caps: false })
  d.text('“8 is the least risk of peeling the bottom layer.” – Mon 11:41 pm', 100, 2012, 22, { caps: false })

  // ---------------------------------------------------------------- right page
  // Tuesday: the brim comes off by hand; the snap test passes.
  d.text('Tue: off by hand, and a firm snap', 1400, 215, 40, { caps: false })
  d.box(1460, 300, 300, 120, { w: 6, r: 6 })
  for (let k = 0; k < 9; k++) d.poly([[1440 + k * 36, 430], [1460 + k * 36, 450]], { w: 3 })
  d.poly([[1440, 440], [1770, 440]], { w: 3, dash: [6, 5], ink: PENCIL })
  for (const [x, y, a] of [[1820, 420, 20], [1860, 440, -10], [1890, 412, 40]]) d.at(x, y, 1, a, () => d.box(-24, -4, 48, 8, { w: 3 }))
  d.text('the brim, snapped off', 1610, 490, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('“Turned out perfectly - worked perfectly -', 1960, 330, 26, { caps: false })
  d.text('snapped together tight and firm', 1960, 366, 26, { caps: false })
  d.text('all around…” – Tue 7:37 pm', 1960, 402, 26, { caps: false })
  d.text('the three-dot snap test, on Mark2', 1960, 446, 22, { caps: false, ink: PENCIL })

  // Tuesday to Wednesday: Mark1 grows a blob and goes out of commission.
  d.text('Tue–Wed: Mark1, out of commission', 1400, 600, 40, { caps: false })
  printer(d, 1600, 940, 0.62, { head: 0 })
  d.shape([[1580, 780], [1566, 808], [1584, 830], [1612, 832], [1628, 806], [1616, 780]], { w: 5 })
  d.hatch([[1584, 788], [1614, 788], [1622, 808], [1610, 826], [1586, 826], [1574, 808]], { gap: 10, w: 2.5, op: 0.5 })
  d.at(1600, 700, 1, -20, () => {
    d.box(-80, -14, 160, 28, { w: 4, r: 8 })
    d.poly([[-20, -14], [-20, 14]], { w: 2.5, op: 0.6 })
    d.poly([[20, -14], [20, 14]], { w: 2.5, op: 0.6 })
  })
  d.text('a 13-part plate lifted four times;', 1800, 760, 22, { caps: false, ink: PENCIL })
  d.text('on the fifth, a part curled onto', 1800, 790, 22, { caps: false, ink: PENCIL })
  d.text('the left nozzle and grew a blob', 1800, 820, 22, { caps: false, ink: PENCIL })
  d.text('“the end result is that Mark 1 is now out of commission”', 1800, 880, 26, { caps: false })
  d.text('– Wed 2:58 pm', 1800, 916, 22, { caps: false, ink: PENCIL })

  // Wednesday to Friday: keep the weld rotator's copper touching the tube.
  d.text('Wed–Fri: keep the copper touching', 1400, 1080, 40, { caps: false })
  d.box(1440, 1140, 480, 80, { w: 6, r: 40 })
  d.box(1600, 1240, 100, 40, { w: 5, r: 6, ink: COPPER })
  d.poly([[1610, 1226], [1690, 1226]], { w: 2.5, dash: [5, 5], ink: RED })
  d.text('a gap of 1 to 2 mm', 1720, 1268, 22, { caps: false, ink: RED })
  d.arrow([[1650, 1340], [1650, 1290]], { w: 4, head: 12 })
  d.line([[1620, 1400], [1632, 1380], [1608, 1370], [1632, 1360], [1608, 1350], [1620, 1300]], { w: 3.5 })
  d.line([[1680, 1400], [1692, 1380], [1668, 1370], [1692, 1360], [1668, 1350], [1680, 1300]], { w: 3.5 })
  d.box(1580, 1400, 140, 30, { w: 5, r: 4 })
  d.text('springs, 9 mm of preload', 1760, 1370, 22, { caps: false, ink: PENCIL })

  // Thursday: lift one thing to reach the tubes.
  d.text('Thu: “just one thing lifts and then tubes are exposed.”', 1400, 1530, 36, { caps: false })
  d.poly([[1440, 1820], [1440, 1720], [1800, 1720], [1800, 1820]], { w: 6 })
  d.at(1440, 1720, 1, -16, () => d.poly([[0, 0], [360, 0], [360, -30], [0, -30]], { w: 6 }, true))
  d.oval(1440, 1720, 8, 8, { w: 5 })
  for (const [x, c] of [[1520, FLUID], [1580, '#2a2622'], [1640, '#2a2622'], [1700, RED]]) d.tube([[x, 1820], [x, 1750], [x + 20, 1730]], 16, { w: 3.5, fill: c, fillOp: 0.5 })
  d.text('a hinged display wedge,', 1860, 1750, 22, { caps: false, ink: PENCIL })
  d.text('pitched for swapping tubes', 1860, 1780, 22, { caps: false, ink: PENCIL })
  d.text('– Thu 10:00 pm', 1860, 1830, 22, { caps: false, ink: PENCIL })
  d.text('and the Kamoer pump, taken apart on camera and drawn inside out', 1400, 1940, 22, { caps: false, ink: PENCIL })
})
