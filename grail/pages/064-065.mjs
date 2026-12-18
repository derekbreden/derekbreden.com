// Week 32: Saturday 10 to Friday 16 October 2026. Saturday Derek accepts the black faucet; by
// Wednesday it has been tagged three times. A press for pushing tubes in loses its lever to two
// screw clamps. Sunday a calibration piece called The Pour goes from 44 parts to one arch. All
// week soft pump elbows print: curled, sagging, perfect alone, stringy in pairs. Fins under the
// faucet base give the best underside yet. Thursday the screws at one seam change four times.
// Friday night a new faucet display wakes up. Derek's words are from that week's sessions.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { dot, logo } from '../kit/cast.mjs'

const DARK = '#2a2622',
  ICE = '#DCE6FF',
  COBALT = '#1749D1'

export default spread((d) => {
  // A luggage tag on a string, its hole at the left.
  const tag = (x, y, word, when) => {
    d.poly([[x + 16, y], [x + 170, y], [x + 170, y + 70], [x + 16, y + 70], [x, y + 50], [x, y + 20]], { w: 5 }, true)
    d.oval(x + 18, y + 35, 6, 6, { w: 3.5 })
    d.text(word, x + 94, y + 32, 22, { align: 'center', caps: false })
    d.text(when, x + 94, y + 60, 20, { align: 'center', caps: false, ink: PENCIL })
  }
  // A soft elbow, its two legs meeting at (x, y).
  const elbow = (x, y, o = {}) => d.tube([[x - 46, y - 44], [x, y], [x + 46, y - 44]], 30, { w: 5, ends: true, ...o })

  // ---------------------------------------------------------------- left page
  d.text('wk 32', 100, 215, 130)
  d.text('Oct 10 – 16', 104, 300, 54)
  d.text('“We care what the inside', 680, 175, 32, { caps: false })
  d.text('of our device looks like.”', 680, 218, 32, { caps: false })
  d.text('– Thu 4:07 pm', 680, 258, 24, { caps: false, ink: PENCIL })

  // Saturday to Wednesday: one black faucet, three tags.
  d.text('Sat–Wed: one faucet, three tags', 100, 420, 40, { caps: false })
  d.box(180, 800, 200, 60, { w: 7, r: 10 })
  d.wash([[186, 806], [374, 806], [374, 854], [186, 854]], DARK, 0.85)
  d.tube([[280, 800], [280, 560], [298, 510], [350, 488], [402, 510], [420, 560], [420, 600]], 56, { w: 7, fill: DARK, fillOp: 0.85 })
  d.poly([[396, 610], [444, 610]], { w: 5 })
  d.poly([[410, 520], [518, 475]], { w: 3 })
  d.poly([[416, 540], [578, 595]], { w: 3 })
  d.poly([[420, 560], [638, 715]], { w: 3 })
  tag(500, 440, 'shipping', 'Sat 6:25 pm')
  tag(560, 560, 'approved', 'Tue 5:27 pm')
  tag(620, 680, 'production', 'Wed 9:27 am')
  d.text('“Alright, the faucet looks good. Please commit it and git tag it.', 100, 920, 28, { caps: false })
  d.text('I am okay shipping this.” – Sat 6:19 pm', 100, 956, 28, { caps: false })

  // Saturday night: a press for pushing tubes in; its lever gives way to two screw clamps.
  d.text('Sat night: a press to push tubes in', 100, 1060, 40, { caps: false })
  d.box(140, 1290, 260, 40, { w: 4, dash: [10, 8], ink: PENCIL })
  d.box(160, 1150, 30, 140, { w: 4, dash: [10, 8], ink: PENCIL })
  d.poly([[175, 1160], [400, 1110]], { w: 6, dash: [10, 8], ink: PENCIL })
  d.line([[196, 1136], [208, 1152], [196, 1164], [212, 1180]], { w: 4, ink: RED })
  d.arrow([[430, 1220], [500, 1220]], { w: 5, head: 16 })
  for (const x of [540, 760]) {
    d.poly([[x, 1150], [x + 150, 1150], [x + 150, 1186], [x + 40, 1186], [x + 40, 1296], [x + 150, 1296], [x + 150, 1332], [x, 1332]], { w: 6 }, true)
    d.poly([[x + 120, 1110], [x + 120, 1250]], { w: 6 })
    d.poly([[x + 90, 1108], [x + 150, 1108]], { w: 7 })
    d.box(x + 106, 1250, 28, 12, { w: 4 })
    d.box(x + 96, 1262, 48, 30, { w: 4, r: 4 })
  }
  d.text('“I’m pretty sure that lever is going to snap, that is unless something else', 100, 1400, 24, { caps: false })
  d.text('breaks first.” – Sat 10:15 pm', 100, 1434, 24, { caps: false })
  d.text('“The tool works very well. Successful insertion, far easier than before.”', 100, 1484, 24, { caps: false })
  d.text('– Tue 5:51 pm', 100, 1518, 22, { caps: false, ink: PENCIL })

  // Sunday: The Pour, from 44 parts to one arch.
  d.text('Sun 2:13 am: a work of art', 100, 1620, 40, { caps: false })
  d.box(130, 1880, 380, 30, { w: 6, r: 4 })
  for (const [x, y] of [[150, 1800], [150, 1720], [150, 1640], [400, 1800], [400, 1720], [280, 1800]]) {
    d.box(x, y, 80, 80, { w: 4.5 })
    d.oval(x + 40, y + 40, 24, 24, { w: 3.5 })
  }
  d.arc(300, 1800, 40, 90, 180, 360, { w: 4 })
  d.arc(330, 1800, 40, 110, 180, 360, { w: 4 })
  d.text('44 parts', 320, 1950, 22, { align: 'center', caps: false, ink: PENCIL })
  d.arrow([[540, 1800], [610, 1800]], { w: 5, head: 16 })
  d.tube([[680, 1910], [680, 1760], [700, 1716], [750, 1696], [800, 1716], [820, 1760], [820, 1790]], 40, { w: 6 })
  d.box(640, 1910, 90, 20, { w: 5, r: 4 })
  d.oval(820, 1840, 12, 16, { w: 5 })
  d.text('one 60 mm arch', 750, 1980, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('“Some might call it a mishmash', 870, 1740, 24, { caps: false })
  d.text('of every print feature on the', 870, 1774, 24, { caps: false })
  d.text('device. I call it a work of art,', 870, 1808, 24, { caps: false })
  d.text('tailored to our project.”', 870, 1842, 24, { caps: false })

  // ---------------------------------------------------------------- right page
  // Tuesday to Friday: a soft elbow for the pump.
  d.text('Tue–Fri: a soft elbow for the pump', 1400, 215, 40, { caps: false })
  const strip = ['curls', 'sags', 'dried', 'perfect', 'two: strings']
  strip.forEach((k, i) => {
    const x = 1480 + i * 210,
      y = 420
    d.poly([[x - 80, y + 20], [x + 80, y + 20]], { w: 4 })
    if (k === 'curls') {
      elbow(x, y)
      d.line([[x + 46, y - 44], [x + 62, y - 62], [x + 66, y - 82]], { w: 4, ink: RED })
      d.box(x + 40, 300, 34, 24, { w: 4, r: 4 })
    } else if (k === 'sags') d.tube([[x - 46, y - 40], [x, y + 4], [x + 46, y - 40]], 30, { w: 5, ends: true })
    else if (k === 'dried') {
      d.box(x - 60, y - 90, 120, 100, { w: 5, r: 10 })
      d.oval(x, y - 40, 32, 32, { w: 4 })
      for (const dx of [-30, 0, 30]) d.line([[x + dx, y - 104], [x + dx + 8, y - 120], [x + dx, y - 136]], { w: 3, ink: RED })
    } else if (k === 'perfect') {
      d.wash([[x - 60, y - 50], [x, y + 6], [x + 60, y - 50], [x + 30, y - 58], [x, y - 28], [x - 30, y - 58]], ICE, 0.9)
      elbow(x, y)
      d.line([[x + 50, y - 96], [x + 60, y - 84], [x + 80, y - 110]], { w: 5 })
    } else {
      elbow(x - 30, y)
      elbow(x + 30, y)
      const t = []
      for (let s = 0; s < 30; s++) t.push([x + 30 * Math.sin(s * 1.3), y - 30 + 18 * Math.cos(s * 1.7)])
      d.line(t, { w: 2, op: 0.7 })
    }
    d.text(k, x, 480, 22, { align: 'center', caps: false })
  })
  d.text('“Turned out perfect. Try printing 2 now.” – Wed 1:38 am', 1400, 560, 26, { caps: false })
  d.text('“Well that didn’t work at all. What did we miss?” – Fri 3:23 am', 1400, 600, 26, { caps: false })
  d.text('the tube turns 4.27 mm past the barb, not 31.51, and stays inside the pump’s 95 mm', 1400, 646, 22, { caps: false, ink: PENCIL })

  // Wednesday and Thursday: fins under the faucet base.
  d.text('Wed–Thu: fins under the faucet base', 1400, 760, 40, { caps: false })
  d.line([[1440, 860], [1500, 826], [1560, 860]], { w: 5 })
  d.line([[1440, 860], [1500, 894], [1560, 860]], { w: 5 })
  d.oval(1500, 860, 16, 16, { w: 6 })
  const nest = []
  for (let s = 0; s < 46; s++) nest.push([1500 + 56 * Math.sin(s * 0.77) + 18 * Math.sin(s * 2.2), 990 + 20 * Math.cos(s * 0.9) - s * 0.4])
  d.line(nest, { w: 3 })
  d.text('stopped at layer 44', 1500, 1070, 22, { align: 'center', caps: false, ink: PENCIL })
  d.oval(1800, 960, 110, 110, { w: 7 })
  d.oval(1800, 960, 50, 50, { w: 5 })
  for (const a of [40, 160, 280]) d.oval(1800 + 80 * Math.cos((a * Math.PI) / 180), 960 + 80 * Math.sin((a * Math.PI) / 180), 8, 8, { w: 4 })
  for (const [x, y, a] of [[1960, 900, 20], [1990, 960, -30], [1956, 1030, 60]]) d.at(x, y, 1, a, () => d.arc(0, 0, 30, 18, 200, 340, { w: 5 }))
  d.text('arc fins, snapped off', 2050, 1092, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('“this is the best faucet underside I have ever seen from any of our prints.”', 1400, 1140, 24, { caps: false })
  d.text('– Thu 11:06 am', 1400, 1174, 22, { caps: false, ink: PENCIL })

  // Thursday: one seam, four screw plans.
  d.text('Thu: one seam, four screw plans', 1400, 1290, 40, { caps: false })
  const plans = ['disc springs', 'undone', 'four M5', 'M5 x 150, M5 x 60']
  plans.forEach((p, i) => {
    const x = 1480 + i * 240
    if (i === 0) {
      d.poly([[x, 1330], [x, 1450]], { w: 6 })
      d.box(x - 14, 1320, 28, 12, { w: 4 })
      for (let k = 0; k < 4; k++) d.poly([[x - 20, 1366 + k * 16], [x, 1358 + k * 16], [x + 20, 1366 + k * 16]], { w: 3.5 })
    } else if (i === 1) {
      d.arc(x, 1390, 46, 46, 200, 470, { w: 5 })
      d.poly([[x - 52, 1360], [x - 42, 1376], [x - 26, 1364]], { w: 5 })
    } else if (i === 2) {
      for (let k = 0; k < 4; k++) {
        d.poly([[x - 60 + k * 40, 1340], [x - 60 + k * 40, 1430]], { w: 5 })
        d.box(x - 72 + k * 40, 1330, 24, 10, { w: 4 })
      }
    } else {
      d.poly([[x - 40, 1324], [x - 40, 1470]], { w: 7 })
      d.box(x - 54, 1314, 28, 12, { w: 4 })
      d.poly([[x + 20, 1340], [x + 20, 1410]], { w: 7 })
      d.box(x + 6, 1330, 28, 12, { w: 4 })
    }
    d.text(p, x, 1510, 22, { align: 'center', caps: false })
  })
  d.text('5:32 am to 9:57 pm', 1400, 1550, 22, { caps: false, ink: PENCIL })
  d.text('“SEATING FACES ARE NOT EXEMPT FROM THE RULES!” – Thu 8:24 pm', 1400, 1606, 28, { caps: false, ink: RED })

  // Friday night: a new faucet display wakes up.
  d.text('Fri 11:15 pm: a new display wakes up', 1400, 1720, 40, { caps: false })
  const wake = ['blue', 'resolder', 'flavor 1', 'a tap: flavor 2']
  wake.forEach((w, i) => {
    const x = 1490 + i * 250,
      y = 1850
    dot(d, x, y, 1, null)
    if (i === 0) d.wash(Array.from({ length: 33 }, (_, k) => [x + 44 * Math.cos((k / 32) * Math.PI * 2), y + 44 * Math.sin((k / 32) * Math.PI * 2)]), COBALT, 0.75)
    if (i === 1) {
      d.poly([[x - 30, y + 30], [x + 26, y - 26]], { w: 8 })
      d.poly([[x + 26, y - 26], [x + 40, y - 40]], { w: 3 })
      d.line([[x + 44, y - 50], [x + 52, y - 66], [x + 46, y - 80]], { w: 2.5, op: 0.6 })
    }
    if (i === 2) logo(d, x, y, 1)
    if (i === 3) {
      logo(d, x, y, 1)
      d.text('2', x + 36, y + 40, 24, { caps: false })
    }
    d.text(w, x, 1950, 22, { align: 'center', caps: false })
  })
  d.text('the film: 64 s, then 18, 30 and 35.833. “Ship it.” – Wed 10:44 pm', 1400, 2030, 22, { caps: false, ink: PENCIL })
})
