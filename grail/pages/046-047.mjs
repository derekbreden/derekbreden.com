// Week 23: Saturday 8 to Friday 14 August 2026. Everything in the box gets a printed mount, from
// 9 of 59 parts on Saturday to 57 of 57 on Friday: anchor points for zip ties, colored rings for
// the ports. Sunday a game-engine viewer comes and goes. Tuesday the build that was to take under a
// minute takes over four, and comes down to 47 seconds that night; Derek undoes an agent's rewrite
// of the instructions. Thursday he has the box tipped over and settled; it ends 215 mm wide.
// Derek's words are from that week's Claude sessions and his commit.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { agent, scissors } from '../kit/cast.mjs'

const FLUID = '#4f7fb0',
  CO2 = '#c0453a'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 23', 100, 215, 130)
  d.text('Aug 8 – 14', 104, 300, 54)
  d.text('“I can’t see arithmetic.', 640, 170, 34, { caps: false })
  d.text('I need you to commit things', 640, 214, 34, { caps: false })
  d.text('to show me things.” – Sat 4:17 pm', 640, 258, 34, { caps: false })

  // Nothing loose by Friday: parts with a mount, day by day.
  d.text('every part gets a mount', 100, 430, 40, { caps: false })
  const tube = [
    [9, 59, 'Sat'],
    [24, 77, 'Mon'],
    [39, 77, 'Tue'],
    [51, 57, 'Thu'],
    [57, 57, 'Fri'],
  ]
  tube.forEach(([a, b, t], i) => {
    const x = 140 + i * 200,
      h = (a / b) * 300
    d.box(x, 500, 90, 300, { w: 5, r: 20 })
    d.wash([[x + 4, 800 - h + 4], [x + 86, 800 - h + 4], [x + 86, 796], [x + 4, 796]], FLUID, 0.45)
    d.text(`${a}/${b}`, x + 45, 850, 28, { align: 'center' })
    d.text(t, x + 45, 890, 24, { align: 'center', caps: false, ink: PENCIL })
  })
  d.line([[1010, 520], [1026, 544], [1064, 486]], { w: 8 })

  // An anchor point: half a cradle off the wall, and a zip tie through it.
  d.text('Mon: “anchor points”', 100, 1030, 40, { caps: false })
  d.poly([[140, 1090], [140, 1400]], { w: 9 })
  d.line([[140, 1180], [190, 1180], [230, 1210], [240, 1250], [230, 1290], [190, 1320], [140, 1320]], { w: 7 })
  d.oval(300, 1250, 60, 60, { w: 6 })
  d.line([[180, 1196], [260, 1186], [340, 1200], [372, 1250], [340, 1300], [260, 1314], [180, 1304]], { w: 4, dash: [14, 8] })
  d.box(170, 1290, 26, 26, { w: 4 })
  d.text('a tube held, half', 420, 1210, 28, { caps: false })
  d.text('in a cradle, half by', 420, 1248, 28, { caps: false })
  d.text('a tie', 420, 1286, 28, { caps: false })
  d.text('“not having to do that zip in a place my hand', 100, 1460, 30, { caps: false })
  d.text('can’t reach” – Mon 6:06 pm', 100, 1498, 30, { caps: false })

  // Every port wears a color.
  d.text('every port wears a color', 100, 1640, 40, { caps: false })
  d.box(130, 1690, 900, 220, { w: 6, r: 8 })
  for (const [x, c, t] of [
    [230, FLUID, 'soda water'],
    [400, '#efe4cb', 'tap water'],
    [570, CO2, 'CO2'],
    [740, '#1d1814', 'flavor'],
    [910, '#1d1814', 'flavor'],
  ]) {
    d.oval(x, 1780, 50, 50, { w: 5 })
    if (c !== '#efe4cb') d.oval(x, 1780, 38, 38, { w: 20, ink: c, op: 0.75, loose: 0.3 })
    else d.oval(x, 1780, 38, 38, { w: 4 })
    d.oval(x, 1780, 24, 24, { w: 4 })
    d.text(t, x, 1874, 24, { align: 'center', caps: false })
  }

  // ---------------------------------------------------------------- right page
  // Tuesday: the build that was to take under a minute.
  d.text('Tue: the build-time revolt', 1400, 215, 42, { caps: false })
  for (const [x, t, frac, ink] of [
    [1500, '4¼ min', 0.9, RED],
    [1760, '47 s', 0.6, undefined],
    [2020, '1.8 s', 0.1, undefined],
  ]) {
    d.oval(x, 380, 90, 90, { w: 7, ink })
    d.box(x - 16, 270, 32, 20, { w: 5 })
    const a = (-90 + frac * 360) * (Math.PI / 180)
    d.poly([[x, 380], [x + 66 * Math.cos(a), 380 + 66 * Math.sin(a)]], { w: 7, ink })
    d.text(t, x, 520, 32, { align: 'center', caps: false, ink })
  }
  d.arrow([[1604, 380], [1656, 380]], { w: 5, head: 18 })
  d.arrow([[1864, 380], [1916, 380]], { w: 5, head: 18 })
  d.text('a comment-only edit, by Friday', 1910, 580, 24, { caps: false, ink: PENCIL })
  d.text('“I want sub-minute times for everything.”', 1400, 660, 34, { caps: false })
  d.text('– Tue 5:58 pm', 1400, 704, 26, { caps: false, ink: PENCIL })

  // Tuesday night: an agent's rewrite of the instructions, undone.
  d.box(1440, 800, 300, 360, { w: 6 })
  d.text('CLAUDE.md', 1590, 860, 32, { align: 'center', caps: false })
  for (let y = 900; y < 1130; y += 36) d.line([[1470, y], [1710, y]], { w: 3, ink: PENCIL })
  scissors(d, 1690, 1010, 0.8, 200)
  d.text('“Undo agents rewrite”', 1800, 900, 36, { caps: false })
  d.text('– his commit, Tue 11:21 pm', 1800, 944, 26, { caps: false, ink: PENCIL })
  d.text('“the change itself is a message.”', 1800, 1020, 30, { caps: false })
  d.text('“WHY DID YOU MOVE THE', 1800, 1110, 30, { caps: false, ink: RED })
  d.text('COMPRESSOR FORWARD?!” – 11:32 pm', 1800, 1148, 30, { caps: false, ink: RED })

  // Sunday: a game-engine viewer comes and goes.
  d.text('Sun: Godot came, three.js stayed', 1400, 1300, 38, { caps: false })
  agent(d, 1500, 1430, 0.7, 'happy', {
    arms: [
      [[-30, 54], [-48, 80], [-52, 106]],
      [[30, 54], [56, 34], [66, 6]],
    ],
  })
  d.text('“I’ve made my decision, I’d like to stick', 1640, 1420, 28, { caps: false })
  d.text('with the “9,719-line three.js viewer”.”', 1640, 1458, 28, { caps: false })
  d.text('– Sun 9:23 pm; the Godot work went at 9:34', 1640, 1496, 24, { caps: false, ink: PENCIL })

  // Thursday: tip the box over and let it settle.
  d.text('Thu 1:49 am: tip it over, let it settle', 1400, 1680, 38, { caps: false })
  d.at(1640, 1880, 1, 90, () => {
    d.box(-120, -170, 240, 340, { w: 7, r: 10 })
    d.box(-90, -130, 70, 90, { w: 4 })
    d.box(10, -130, 80, 60, { w: 4 })
    d.oval(-40, 60, 40, 40, { w: 4 })
  })
  for (const x of [1520, 1640, 1760]) d.arrow([[x, 1690], [x, 1736]], { w: 4, head: 14 })
  d.line([[1440, 2010], [1860, 2010]], { w: 6 })
  d.text('223 to 215 mm wide', 1900, 1880, 30, { caps: false })
  d.text('“rotate the enclosure-assembly onto its X+', 1900, 1940, 24, { caps: false, ink: PENCIL })
  d.text('face down, and apply gravity”', 1900, 1972, 24, { caps: false, ink: PENCIL })
})
