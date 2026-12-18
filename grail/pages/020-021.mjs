// Week 10: Saturday 9 to Friday 15 May 2026. The PET-CF faucet shell comes right on attempt 9
// (Sunday), after attempt 8's support tower fell into the spout. An agent that called the
// mandrel's helical groove impossible commits "Derek was right" (Sunday 12:57 pm). The new
// printer's chamber fan lifts a print's corners (Monday). Tuesday evening Derek naps and leaves
// an agent managing; that night the copper plugs go from space invader to X-wing to I-beam.
// Thursday the reservoir's level reading drops from ten reed switches to four; Friday the viewer
// gains rulers. Derek's words are from that week's chats.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { agent, pointing } from '../kit/cast.mjs'

const COPPER = '#b0602e',
  SYRUP = '#d9a62e'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 10', 100, 215, 130)
  d.text('May 9 – 15', 104, 300, 54)

  // The faucet shell: attempt 8's tower fell into the spout; attempt 9 stood on wide feet.
  d.text('Sat–Sun: the faucet, attempts 7, 8, 9', 100, 430, 40, { caps: false })
  const shell = (x, k) => {
    d.tube([[x, 900], [x, 700], [x + 10, 620], [x + 50, 580], [x + 110, 584], [x + 150, 626], [x + 160, 690]], 46, { w: 6, ends: true, fill: k ? '#1d1814' : undefined })
    d.box(x - 50, 900, 100, 26, { w: 6, r: 6 })
  }
  shell(160, 0)
  d.at(400, 900, 1, -24, () => {
    d.box(-24, -300, 48, 300, { w: 6 })
    for (let y = -280; y < 0; y += 28) d.poly([[-24, y], [24, y]], { w: 2.5, ink: PENCIL })
  })
  d.text('8: the tower fell in', 200, 990, 28, { caps: false, ink: RED })
  shell(720, 1)
  d.box(830, 700, 40, 200, { w: 5, dash: [12, 9], ink: PENCIL })
  d.poly([[800, 900], [900, 900]], { w: 8 })
  d.text('9: on 20 mm feet', 700, 990, 28, { caps: false })
  d.line([[1000, 700], [1018, 724], [1060, 660]], { w: 9 })
  d.text('“I’ve got a printer down, and getting it back up', 100, 1080, 30, { caps: false })
  d.text('would be a major boost to my learning curve here.”', 100, 1118, 30, { caps: false })
  d.text('– Sat night', 100, 1156, 26, { caps: false, ink: PENCIL })

  // Sunday: the mandrel's helical groove, and an agent's commit.
  d.text('Sun: the coil mandrel', 100, 1290, 40, { caps: false })
  const mandrel = (x, y, kind) => {
    d.poly([[x - 50, y - 90], [x - 50, y + 90]], { w: 6 })
    d.poly([[x + 50, y - 90], [x + 50, y + 90]], { w: 6 })
    d.oval(x, y - 90, 50, 12, { w: 5 })
    d.arc(x, y + 90, 50, 12, 0, 180, { w: 5 })
    if (kind === 'rings') for (let k = -60; k <= 60; k += 30) d.arc(x, y + k, 50, 10, 0, 180, { w: 4 })
    if (kind === 'helix') for (let k = -70; k <= 70; k += 24) d.line([[x - 50, y + k + 10], [x, y + k + 2], [x + 50, y + k - 8]], { w: 4, ink: COPPER })
  }
  mandrel(170, 1460, 'rings')
  mandrel(350, 1460, 'plain')
  for (const x of [170, 350]) {
    d.poly([[x - 70, 1360], [x + 70, 1560]], { w: 5, ink: RED })
    d.poly([[x - 70, 1560], [x + 70, 1360]], { w: 5, ink: RED })
  }
  d.arrow([[440, 1460], [500, 1460]], { w: 5, head: 20 })
  mandrel(590, 1460, 'helix')
  d.text('rings', 170, 1610, 26, { align: 'center', caps: false })
  d.text('plain tube', 350, 1610, 26, { align: 'center', caps: false })
  d.text('a helix', 590, 1610, 26, { align: 'center', caps: false })
  d.text('“Derek was right”', 720, 1440, 40, { caps: false })
  d.text('– an agent’s commit,', 720, 1486, 28, { caps: false, ink: PENCIL })
  d.text('Sun 12:57 pm', 720, 1522, 28, { caps: false, ink: PENCIL })

  // Monday evening: the new printer's chamber fan starts, and the corners lift.
  d.text('Mon: the corners lift', 100, 1720, 40, { caps: false })
  d.line([[130, 1800], [160, 1840], [190, 1860], [440, 1862], [470, 1842], [500, 1800]], { w: 7 })
  d.line([[190, 1860], [190, 1920], [440, 1920], [440, 1862]], { w: 6 })
  d.line([[100, 1940], [540, 1940]], { w: 7 })
  d.arrow([[140, 1900], [140, 1830]], { w: 4, head: 16, ink: RED })
  d.arrow([[492, 1900], [492, 1830]], { w: 4, head: 16, ink: RED })
  d.text('“Haha, well fan did fire at layer 16 …', 580, 1820, 30, { caps: false })
  d.text('but within a layer or so it had', 580, 1858, 30, { caps: false })
  d.text('lifted up at the corners.”', 580, 1896, 30, { caps: false })

  // ---------------------------------------------------------------- right page
  // Tuesday evening: a nap, and an agent managing four others, one after another.
  d.text('Tue 6:50 pm: a nap', 1400, 215, 44, { caps: false })
  d.shape([[1420, 420], [1440, 370], [1560, 360], [1600, 400], [1590, 450], [1450, 458]], { w: 6 })
  d.text('z', 1615, 400, 36, { caps: false })
  d.text('z', 1655, 362, 44, { caps: false })
  d.text('Z', 1702, 322, 54, { caps: false })
  d.text('“I am going to be taking a nap. I want you', 1780, 300, 30, { caps: false })
  d.text('to be the manager, to do what I’ve been doing.”', 1780, 338, 30, { caps: false })
  agent(d, 1800, 500, 0.7, 'happy', { tie: true })
  for (let i = 0; i < 4; i++) {
    agent(d, 1980 + i * 140, 530, 0.55, 'calm')
    d.box(1950 + i * 140, 600, 30, 24, { w: 4 })
    d.text(String(i + 1), 1965 + i * 140, 618, 20, { align: 'center' })
  }
  d.text('4 commits, 6:57–7:18 pm, in his order', 1960, 690, 28, { caps: false, ink: PENCIL })

  // Tuesday night: the copper plugs, three cross-sections.
  d.text('Tue night: the copper plugs', 1400, 820, 40, { caps: false })
  // Space invader.
  d.at(1520, 980, 1, 0, () => {
    d.poly([[-60, -60], [-40, -60], [-40, -40], [40, -40], [40, -60], [60, -60], [60, -20], [80, -20], [80, 40], [60, 40], [60, 60], [20, 60], [20, 40], [-20, 40], [-20, 60], [-60, 60], [-60, 40], [-80, 40], [-80, -20], [-60, -20]], { w: 6, ink: COPPER }, true)
    d.box(-34, -14, 16, 16, { w: 5 })
    d.box(18, -14, 16, 16, { w: 5 })
  })
  d.arrow([[1620, 980], [1680, 980]], { w: 5, head: 18 })
  d.at(1790, 980, 1, 0, () => {
    d.poly([[-80, -60], [-50, -60], [0, -16], [50, -60], [80, -60], [24, 0], [80, 60], [50, 60], [0, 16], [-50, 60], [-80, 60], [-24, 0]], { w: 6, ink: COPPER }, true)
  })
  d.arrow([[1890, 980], [1950, 980]], { w: 5, head: 18 })
  d.at(2060, 980, 1, 0, () => {
    d.poly([[-70, -60], [70, -60], [70, -36], [16, -36], [16, 36], [70, 36], [70, 60], [-70, 60], [-70, 36], [-16, 36], [-16, -36], [-70, -36]], { w: 6, ink: COPPER }, true)
  })
  d.text('space invader', 1520, 1090, 26, { align: 'center', caps: false })
  d.text('X-wing', 1790, 1090, 26, { align: 'center', caps: false })
  d.text('I-beam', 2060, 1090, 26, { align: 'center', caps: false })
  d.text('“It is a space invader.” …', 1400, 1160, 32, { caps: false })
  d.text('“I just don’t understand how you can', 1400, 1204, 32, { caps: false, rot: 0.4 })
  d.text('understand so much and understand', 1400, 1248, 32, { caps: false, rot: -0.3 })
  d.text('so little at the same time.” – Tue night', 1400, 1292, 32, { caps: false, rot: 0.2 })

  // Thursday: the reservoir's level, read by four reed switches instead of ten.
  d.text('Thu: ten reeds became four', 1400, 1380, 40, { caps: false })
  d.wash([[1430, 1560], [1650, 1560], [1650, 1720], [1430, 1720]], SYRUP, 0.45)
  d.box(1420, 1440, 240, 290, { w: 7, r: 10 })
  d.poly([[1540, 1450], [1540, 1720]], { w: 5 })
  d.box(1506, 1550, 68, 22, { w: 5, r: 10 })
  for (let i = 0; i < 4; i++) {
    const y = 1480 + i * 66
    d.box(1680, y, 34, 26, { w: 4.5, r: 10 })
    d.text(['full', '¾', '½', '¼'][i], 1730, y + 22, 26, { caps: false })
  }
  d.text('5 states,', 1820, 1560, 30, { caps: false })
  d.text('about 13 servings a step', 1820, 1600, 30, { caps: false })

  // Tuesday's "which edge?", and Friday's rulers.
  d.text('“I don’t know how you don’t know', 1400, 1830, 32, { caps: false })
  d.text('which inner edge I mean.” – Tue 1 am', 1400, 1870, 32, { caps: false })
  d.box(2060, 1760, 220, 160, { w: 6 })
  d.line([[2030, 1950], [2300, 1950]], { w: 4 })
  for (let x = 2030; x <= 2300; x += 27) d.poly([[x, 1950], [x, 1936]], { w: 3 })
  d.line([[2030, 1950], [2030, 1740]], { w: 4 })
  for (let y = 1950; y >= 1740; y -= 21) d.poly([[2030, y], [2044, y]], { w: 3 })
  pointing(d, 2290, 1830, 0.6, 0)
  d.text('Fri: rulers', 1400, 1960, 32, { caps: false })
  d.text('in the viewer', 1400, 2000, 32, { caps: false })
})
