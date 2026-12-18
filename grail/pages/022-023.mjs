// Week 11: Saturday 16 to Friday 22 May 2026. A printable ceiling for the reed-switch channel
// defeats nine agent sessions; Saturday 8:55 pm Derek writes it himself. Overnight into Sunday
// fourteen agents apply his way of doing it across 25 CAD files (222 commits that day). The
// flavor reservoir is printed and sized to two SodaStream bottles. The faucet is split into three
// printed pieces whose joints close to 0.05 mm by Thursday. Welds go from one in three to ten in a
// row. Monday night Derek writes "Lessons learned" and wants agents that write memory to get an
// error from him; an hourly agent runs Monday to Wednesday and its folder is deleted.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { agent, face } from '../kit/cast.mjs'

const SYRUP = '#d9a62e'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 11', 100, 215, 130)
  d.text('May 16 – 22', 104, 300, 54)

  // Saturday: one corner of the reed channel, a pile of crashed agents, and Derek's own two cuts.
  d.text('Sat: one corner, many crashes', 100, 430, 40, { caps: false })
  d.poly([[440, 760], [440, 560], [640, 560], [640, 620], [520, 620], [520, 760]], { w: 8 }, true)
  d.poly([[440, 560], [490, 520], [690, 520], [640, 560]], { w: 6 })
  d.poly([[690, 520], [690, 580], [640, 620]], { w: 6 })
  for (const [x, y, a] of [
    [190, 720, -70],
    [300, 760, 80],
    [740, 750, -90],
    [860, 720, 100],
    [250, 640, -40],
  ])
    agent(d, x, y, 0.5, 'dizzy', { rot: a })
  d.text('“Dozens of agents of have been', 100, 900, 30, { caps: false })
  d.text('spawned. All have crashed.', 100, 938, 30, { caps: false })
  d.text('So now there is you.” – Sat 12:17 pm', 100, 976, 30, { caps: false })
  // The two cuts Derek wrote: one wall prism, one cylinder.
  d.arrow([[700, 900], [760, 900]], { w: 5, head: 18 })
  d.poly([[800, 880], [900, 880], [930, 840], [830, 840]], { w: 5 }, true)
  d.poly([[800, 880], [800, 960], [900, 960], [900, 880]], { w: 5 })
  d.poly([[900, 960], [930, 920], [930, 840]], { w: 5 })
  d.text('+', 980, 920, 50, { align: 'center' })
  d.oval(1080, 860, 50, 14, { w: 5 })
  d.poly([[1030, 860], [1030, 950]], { w: 5 })
  d.poly([[1130, 860], [1130, 950]], { w: 5 })
  d.arc(1080, 950, 50, 14, 0, 180, { w: 5 })
  d.text('“I could not for the life of me get agents', 100, 1060, 30, { caps: false })
  d.text('to do this - dozens of crashes later,', 100, 1098, 30, { caps: false })
  d.text('here I did this” – Sat 8:55 pm', 100, 1136, 30, { caps: false })

  // Sunday: fourteen agents carry it into 25 CAD files.
  d.text('then 14 agents carried it to 25 files', 100, 1250, 40, { caps: false })
  const days = [43, 222, 56, 45, 29, 8, 35]
  days.forEach((n, i) => {
    const x = 140 + i * 90,
      h = (n / 222) * 300
    d.box(x, 1640 - h, 60, h, { w: 5 })
    if (i === 1) d.hatch([[x, 1640 - h], [x + 60, 1640 - h], [x + 60, 1640], [x, 1640]], { angle: 60, gap: 14, w: 3 })
    d.text(String(n), x + 30, 1626 - h, 28, { align: 'center' })
    d.text('SSMTWTF'[i], x + 30, 1690, 30, { align: 'center' })
  })
  d.line([[120, 1642], [780, 1641]], { w: 5 })
  d.text('59 in the', 330, 1380, 26, { caps: false, ink: PENCIL })
  d.text('5 a.m. hour', 330, 1414, 26, { caps: false, ink: PENCIL })

  // Saturday: the reservoir holds two SodaStream bottles; a steel rod in place of a printed strut.
  d.wash([[870, 1560], [1130, 1560], [1130, 1680], [870, 1680]], SYRUP, 0.45)
  d.box(860, 1440, 280, 250, { w: 7, r: 10 })
  d.poly([[1060, 1450], [1060, 1690]], { w: 5 })
  d.box(1030, 1550, 60, 20, { w: 5, r: 9 })
  d.text('steel rod', 1150, 1480, 26, { caps: false, ink: PENCIL })
  for (const [x, a] of [
    [900, 30],
    [1010, 24],
  ])
    d.at(x, 1380, 0.8, a, () => {
      d.shape([[-24, 60, 'c'], [-24, -40], [-12, -64], [12, -64], [24, -40], [24, 60, 'c']], { w: 6 })
      d.box(-10, -84, 20, 20, { w: 5 })
    })
  d.text('0.88 L: two SodaStream', 860, 1760, 28, { caps: false })
  d.text('bottles of flavor', 860, 1798, 28, { caps: false })

  // ---------------------------------------------------------------- right page
  // The faucet in three printed pieces, and how its two slip joints closed.
  d.text('Sun–Thu: the faucet, in three pieces', 1400, 215, 40, { caps: false })
  d.box(1430, 560, 90, 200, { w: 7, r: 10 })
  d.tube([[1475, 540], [1475, 440]], 70, { w: 7 })
  d.tube([[1475, 420], [1475, 360], [1500, 310], [1560, 290], [1620, 310], [1640, 360], [1640, 400]], 70, { w: 7, ends: true })
  for (const y of [550, 430]) d.poly([[1430, y], [1520, y]], { w: 4, dash: [10, 8], ink: PENCIL })
  d.text('A', 1380, 560, 30, { caps: false })
  d.text('B', 1380, 440, 30, { caps: false })
  // Radial clearance per attempt, 10 to 15, in mm.
  const A = [0, 0.5, 0.1, 0.05, 0.05, 0.05],
    B = [0, 1.0, 0.2, 0.1, 0.05, 0.08]
  const gx = (i) => 1760 + i * 140,
    gy = (v) => 740 - v * 360
  d.poly([[1740, 360], [1740, 740, 'c'], [2480, 740]], { w: 5 })
  for (const [vals, ink] of [
    [A, '#1d1814'],
    [B, RED],
  ]) {
    d.poly(vals.map((v, i) => [gx(i), gy(v)]), { w: 5, ink })
    vals.forEach((v, i) => d.oval(gx(i), gy(v), 7, 7, { w: 5, ink }))
  }
  A.forEach((_, i) => d.text(String(10 + i), gx(i), 790, 26, { align: 'center' }))
  d.text('1.0 mm', 1752, 350, 24, { caps: false })
  d.text('0', 1730, 750, 24, { align: 'right' })
  d.text('attempts', 2110, 840, 26, { align: 'center', caps: false, ink: PENCIL })
  d.text('joint B', 1930, 360, 26, { caps: false, ink: RED })
  d.text('joint A', 1960, 520, 26, { caps: false })
  d.text('0.05', 2440, 710, 26, { caps: false })
  d.text('“Print finished. Pretty good. Or good enough', 1400, 930, 32, { caps: false })
  d.text('at least for now.” – Thu 2 am', 1400, 972, 32, { caps: false })

  // Welding: one in three stuck, then ten in a row.
  d.text('Mon–Tue: the welds', 1400, 1100, 40, { caps: false })
  for (let i = 0; i < 3; i++) d.oval(1440 + i * 44, 1180, 16, 16, { w: 5, ink: i ? RED : undefined })
  d.text('1 of 3', 1440, 1250, 28, { caps: false })
  d.arrow([[1600, 1180], [1660, 1180]], { w: 5, head: 18 })
  for (let i = 0; i < 10; i++) d.oval(1700 + i * 44, 1180, 16, 16, { w: 5 })
  d.text('10 in a row', 1700, 1250, 28, { caps: false })
  d.text('“today, I had like 10 “no sticks” in a row,', 1400, 1330, 30, { caps: false })
  d.text('where my last video was “1 out of 3', 1400, 1368, 30, { caps: false })
  d.text('didn’t stick, yay!”.” – Tue 1 am', 1400, 1406, 30, { caps: false })

  // Monday night: lessons, and an error for agents that write memory.
  d.text('Mon night: lessons', 1400, 1530, 40, { caps: false })
  agent(d, 1500, 1680, 0.75, 'worried', {
    arms: [
      [[-30, 54], [-48, 80], [-52, 106]],
      [[30, 54], [60, 40], [80, 20]],
    ],
  })
  d.box(1600, 1620, 130, 90, { w: 5, r: 6 })
  d.text('MEMORY.md', 1665, 1676, 20, { align: 'center', caps: false })
  d.box(1600, 1560, 150, 50, { w: 6, ink: RED })
  d.text('error', 1675, 1596, 34, { align: 'center', caps: false, ink: RED })
  d.text('“I want a canned response to an', 1800, 1620, 30, { caps: false })
  d.text('agent that does that, I want them', 1800, 1658, 30, { caps: false })
  d.text('to get an error FROM ME.”', 1800, 1696, 30, { caps: false })
  d.text('“You are an hourly task. I do not trust you', 1400, 1880, 30, { caps: false })
  d.text('to make changes to the repo on your own.”', 1400, 1918, 30, { caps: false })
  d.text('– to the hourly agent, Mon; its folder went Wed', 1400, 1962, 26, { caps: false, ink: PENCIL })
})
