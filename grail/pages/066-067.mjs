// Week 33: Saturday 17 to Friday 23 October 2026. Saturday a display cover printed with the fan
// off fits, and the rest of the faucet breaks around it. Sunday the countertop prototype pours a
// flavor once a backwards arrow is found. The pump dock is cut from thousands of edges to hundreds,
// and the magnets go from glued to printed in and back, twice. Six clear reservoirs print; only
// the sixth holds water. Thursday two rough millimetres add up to 2.15, and soft elbows print
// without strings. Friday a CO2 adapter chain turns monstrous. Derek's words are from that week's
// sessions.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { glass } from '../kit/cast.mjs'

const FLUID = '#4f7fb0',
  ICE = '#DCE6FF',
  AMBER = '#9a6230'

export default spread((d) => {
  // A drop of water, its point up, at (x, y).
  const drop = (x, y, s = 1) => d.shape([[x, y - 12 * s, 'c'], [x + 7 * s, y + 2 * s], [x, y + 9 * s], [x - 7 * s, y + 2 * s]], { w: 3.5, ink: FLUID })

  // ---------------------------------------------------------------- left page
  d.text('wk 33', 100, 215, 130)
  d.text('Oct 17 – 23', 104, 300, 54)
  d.text('“We really hobbled onto', 680, 175, 32, { caps: false })
  d.text('the finish line there.”', 680, 218, 32, { caps: false })
  d.text('– Sun 9:13 am, a flavor poured', 680, 258, 24, { caps: false, ink: PENCIL })

  // Saturday: the cover printed with the fan off holds; the faucet around it breaks.
  d.text('Sat: the cover held, the faucet broke', 100, 420, 40, { caps: false })
  d.oval(180, 560, 50, 50, { w: 5 })
  for (const a of [0, 120, 240]) d.at(180, 560, 1, a, () => d.oval(24, 0, 20, 9, { w: 4 }))
  d.poly([[136, 604], [224, 516]], { w: 5, ink: RED })
  d.text('fan off', 180, 650, 22, { align: 'center', caps: false, ink: PENCIL })
  d.oval(400, 560, 80, 80, { w: 6 })
  d.oval(400, 560, 54, 54, { w: 4 })
  d.line([[492, 522], [504, 538], [528, 506]], { w: 6 })
  d.text('the cover', 400, 680, 22, { align: 'center', caps: false, ink: PENCIL })
  d.box(590, 760, 110, 26, { w: 6, r: 6 })
  d.tube([[640, 760], [640, 624]], 40, { w: 6 })
  d.tube([[640, 600], [648, 562], [680, 538], [716, 532]], 40, { w: 6 })
  d.tube([[744, 534], [776, 548], [790, 584]], 40, { w: 6 })
  d.line([[616, 612], [628, 604], [640, 614], [652, 606], [666, 612]], { w: 4, ink: RED })
  d.line([[728, 510], [736, 524], [728, 538], [738, 554]], { w: 4, ink: RED })
  d.text('the rest of the faucet', 760, 830, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('“That new printed cover works great. In fact, it worked so well that the other', 100, 900, 24, { caps: false })
  d.text('parts of the faucet broke while I was trying to put that cover on…” – Sat 4:37 pm', 100, 934, 24, { caps: false })

  // Sunday: a flavor pours once a backwards arrow is found.
  d.text('Sun: a flavor pours, an arrow read backwards', 100, 1030, 40, { caps: false })
  d.box(160, 1170, 160, 70, { w: 6, r: 6 })
  d.box(200, 1100, 80, 70, { w: 6, r: 8 })
  d.tube([[110, 1205], [160, 1205]], 30, { w: 5 })
  d.tube([[320, 1205], [370, 1205]], 30, { w: 5 })
  d.arrow([[290, 1190], [190, 1190]], { w: 4, head: 12, ink: RED })
  d.poly([[196, 1180], [284, 1200]], { w: 3, ink: RED })
  d.arrow([[190, 1222], [290, 1222]], { w: 4, head: 12 })
  d.tube([[450, 1240], [520, 1240], [544, 1218], [548, 1150]], 30, { w: 5 })
  d.text('an elbow', 500, 1290, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('for a valve', 500, 1318, 22, { align: 'center', caps: false, ink: PENCIL })
  glass(d, 720, 1280, 160, { wash: AMBER, washOp: 0.55 })
  d.box(920, 1100, 130, 190, { w: 6, r: 14 })
  d.box(940, 1120, 90, 40, { w: 4, r: 3 })
  d.oval(985, 1220, 36, 36, { w: 5 })
  d.poly([[985, 1220], [1004, 1196]], { w: 4 })
  for (let k = 0; k < 7; k++) {
    const a = ((200 + k * 22) * Math.PI) / 180,
      x = 985 + 52 * Math.cos(a),
      y = 1220 + 52 * Math.sin(a)
    d.line([[x - 5, y + 3], [x - 1, y - 4], [x + 3, y + 3], [x + 6, y - 2]], { w: 2.5 })
  }
  d.text('“I had indeed read an arrow backwards” – Sun 1:04 pm', 100, 1380, 28, { caps: false })
  d.text('“it’s basically hieroglyphics to me as far this knob on this thing.” – the multimeter', 100, 1420, 22, { caps: false, ink: PENCIL })

  // Sunday night and Monday: the pump dock, weighed.
  d.text('Sun–Mon: the pump dock, made simple', 100, 1510, 40, { caps: false })
  d.poly([[356, 1740], [400, 1622], [444, 1740]], { w: 6 }, true)
  d.poly([[180, 1640], [620, 1600]], { w: 7 })
  d.poly([[180, 1640], [140, 1700]], { w: 3 })
  d.poly([[180, 1640], [220, 1700]], { w: 3 })
  d.arc(180, 1700, 60, 18, 0, 180, { w: 5 })
  d.poly([[620, 1600], [580, 1660]], { w: 3 })
  d.poly([[620, 1600], [660, 1660]], { w: 3 })
  d.arc(620, 1660, 60, 18, 0, 180, { w: 5 })
  const mess = []
  for (let s = 0; s < 50; s++) mess.push([180 + 44 * Math.sin(s * 0.71) + 12 * Math.sin(s * 2.7), 1690 - 22 - 16 * Math.cos(s * 1.13) - (s % 7)])
  d.line(mess, { w: 2.5 })
  d.box(600, 1626, 40, 30, { w: 5, r: 3 })
  d.text('20 pieces, 13,000 edges', 180, 1760, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('13 pieces, 1,340', 620, 1720, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('“***YOU*** will be', 800, 1620, 34, { caps: false })
  d.text('fixing this.”', 800, 1666, 34, { caps: false })
  d.text('– Sun 11:45 pm', 800, 1706, 24, { caps: false, ink: PENCIL })

  // Monday into Tuesday: the magnets, glued, then printed in, then glued, then printed in.
  ;[
    ['glued', '5:07 pm'],
    ['printed in', '8:44 pm'],
    ['glued', '10:01 pm'],
    ['printed in', '12:09 am'],
  ].forEach(([how, when], i) => {
    const x = 170 + i * 230,
      y = 1880
    if (how === 'glued') {
      d.poly([[x - 50, y - 40], [x + 20, y - 40], [x + 30, y - 30], [x + 20, y - 20], [x - 50, y - 20]], { w: 4.5 }, true)
      d.poly([[x + 30, y - 30], [x + 50, y - 30]], { w: 4 })
      d.oval(x + 60, y + 10, 18, 6, { w: 5 })
      d.wash([[x + 42, y + 10], [x + 78, y + 10], [x + 78, y + 16], [x + 42, y + 16]], '#2a2622', 0.6)
    } else {
      d.box(x - 40, y - 46, 10, 34, { w: 4 })
      d.box(x - 22, y - 46, 10, 34, { w: 4 })
      d.box(x + 10, y - 20, 70, 40, { w: 4 })
      d.oval(x + 45, y, 18, 6, { w: 5 })
    }
    d.text(`${how}, ${when}`, x + 10, 1950, 22, { align: 'center', caps: false, ink: PENCIL })
  })
  d.arrow([[260, 1880], [300, 1880]], { w: 3.5, head: 10 })
  d.arrow([[490, 1880], [530, 1880]], { w: 3.5, head: 10 })
  d.arrow([[720, 1880], [760, 1880]], { w: 3.5, head: 10 })
  d.text('“We bought magnets that are intended to be printed in - what epoxy are you', 100, 2006, 24, { caps: false })
  d.text('talking about?” – Mon 11:38 pm', 100, 2040, 24, { caps: false })

  // ---------------------------------------------------------------- right page
  // Wednesday to Friday: six clear reservoirs.
  d.text('Wed–Fri: six clear reservoirs', 1400, 215, 40, { caps: false })
  const fails = ['lifted', 'curled', 'drips', 'drips', 'drips', 'dry']
  fails.forEach((how, i) => {
    const x = 1430 + i * 176,
      y = 280,
      w = 140,
      h = 160
    d.wash([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], ICE, 0.45)
    if (how === 'curled') d.line([[x, y], [x + w, y], [x + w, y + h - 24], [x + w - 16, y + h - 4], [x, y + h]], { w: 5 })
    else d.box(x, y, w, h, { w: 5, r: 4 })
    if (how === 'lifted') d.line([[x + 10, y + h - 4], [x + 60, y + h - 4], [x + 80, y + h - 16], [x + 96, y + h - 34]], { w: 3.5, ink: RED })
    if (how === 'drips') {
      if (i === 3) d.poly([[x + 70, y + 6], [x + 70, y + h - 6]], { w: 2.5, op: 0.6 })
      for (const [dx, dy] of [[20, 26], [70, 34], [116, 22]]) drop(x + dx, y + h + dy, 1)
    }
    if (how === 'dry') {
      d.wash([[x + 6, y + 60], [x + w - 6, y + 60], [x + w - 6, y + h - 6], [x + 6, y + h - 6]], FLUID, 0.35)
      d.oval(x + w / 2, y + h + 50, 26, 26, { w: 4 })
      d.poly([[x + w / 2, y + h + 50], [x + w / 2, y + h + 32]], { w: 3.5 })
      d.poly([[x + w / 2, y + h + 50], [x + w / 2 + 14, y + h + 50]], { w: 3.5 })
    }
    d.text(how, x + w / 2, how === 'dry' ? 532 : 500, 22, { align: 'center', caps: false, ink: how === 'dry' ? undefined : PENCIL })
  })
  d.text('“It leaked many places.” – Wed 2:41 pm', 1400, 580, 26, { caps: false })
  d.text('“We’ve been holding water for an hour now” – Fri 2:03 am', 1400, 620, 26, { caps: false })
  d.text('what held: flow 1.05, 5 walls, 30 percent overlap, 265 and 270 degrees', 1400, 664, 22, { caps: false, ink: PENCIL })

  // Thursday: two rough faces never meet flat.
  d.text('Thu: 1 mm + 1 mm = 2.15', 1400, 790, 40, { caps: false })
  const A = [[1440, 860], [1760, 860]],
    B = [[1760, 990], [1440, 990]]
  for (let x = 1760; x >= 1440; x -= 20) A.push([x, ((x / 20) % 2 ? 912 : 922)])
  const top = []
  for (let x = 1450; x <= 1750; x += 20) top.push([x, ((x / 10) % 4 ? 936 : 926)])
  d.poly(A, { w: 5 }, true)
  d.hatch(A, { gap: 22, w: 2.5, op: 0.4 })
  d.poly([[1440, 990], [1440, 932], ...top, [1760, 932], [1760, 990], [1440, 990]], { w: 5 })
  for (const [y0, y1, label] of [[860, 917, '1'], [931, 990, '1']]) {
    d.poly([[1790, y0], [1790, y1]], { w: 3 })
    d.text(label, 1806, (y0 + y1) / 2 + 9, 24, { caps: false })
  }
  d.poly([[1850, 860], [1850, 990]], { w: 3, ink: RED })
  d.text('2.15', 1866, 934, 28, { caps: false, ink: RED })
  d.text('“Our clearance rules are not “we need more free space”, they are', 1400, 1070, 26, { caps: false })
  d.text('“this is the reality of what these surfaces are”” – Thu 2:15 am', 1400, 1106, 26, { caps: false })

  // Thursday night: soft elbows with no strings. Saturday: the harness, timed.
  d.text('Thu night: no strings', 1400, 1220, 36, { caps: false })
  for (const x of [1490, 1630]) d.tube([[x - 46, 1300], [x, 1344], [x + 46, 1300]], 30, { w: 5, ends: true })
  d.poly([[1420, 1366], [1700, 1366]], { w: 4 })
  d.text('“That worked very well. I see no strings,', 1400, 1430, 24, { caps: false })
  d.text('and seal seems as good as before.”', 1400, 1464, 24, { caps: false })
  d.text('Sat: the J2 harness', 1980, 1220, 36, { caps: false })
  d.oval(2060, 1316, 50, 50, { w: 6 })
  d.box(2050, 1254, 20, 12, { w: 4 })
  d.poly([[2060, 1316], [2084, 1290]], { w: 4 })
  d.text('45', 2150, 1310, 30, { caps: false, ink: PENCIL })
  d.poly([[2144, 1300], [2196, 1290]], { w: 4, ink: RED })
  d.text('10 min', 2220, 1310, 30, { caps: false })
  d.text('“I’m thinking more like 5 or 15', 1980, 1430, 24, { caps: false })
  d.text('minutes at *most* - certainly', 1980, 1464, 24, { caps: false })
  d.text('not 45.” – Sat 2:09 am', 1980, 1498, 24, { caps: false })

  // Friday: the CO2 adapters, end to end.
  d.text('Fri: the CO2 adapters, end to end', 1400, 1620, 40, { caps: false })
  const y = 1780
  d.poly([[1440, y - 40], [1470, y - 56], [1500, y - 40], [1500, y + 20], [1470, y + 36], [1440, y + 20]], { w: 6 }, true)
  d.oval(1462, y - 14, 6, 6, { w: 6 })
  d.oval(1482, y - 14, 6, 6, { w: 6 })
  d.line([[1450, y + 8], [1460, y + 16], [1470, y + 8], [1480, y + 16], [1490, y + 8]], { w: 3.5 })
  d.tube([[1500, y - 10], [1600, y - 10]], 40, { w: 5 })
  d.poly([[1600, y - 34], [1660, y - 22], [1660, y + 2], [1600, y + 14]], { w: 5 }, true)
  d.box(1660, y - 30, 60, 40, { w: 5, r: 4 })
  d.poly([[1720, y - 40], [1760, y - 40], [1780, y - 20], [1780, y], [1760, y + 20], [1720, y + 20]], { w: 6 }, true)
  d.tube([[1780, y - 10], [1900, y - 10]], 28, { w: 5 })
  d.poly([[1900, y - 26], [1940, y - 18], [1940, y - 2], [1900, y + 6]], { w: 5 }, true)
  d.tube([[1940, y - 10], [2060, y - 10]], 22, { w: 5 })
  for (const x of [1480, 1560, 1690, 1750, 1840, 2000]) d.poly([[x, y + 22], [x - 6, y + 50]], { w: 4 })
  d.text('“Oh my that CO2 adapter chain is a monster” – Fri 4:02 pm', 1400, 1910, 28, { caps: false })
  d.text('the black faucet started Fri 3:06 am: 5 parts, 1,245 layers, 6 h 48 min', 1400, 1966, 22, { caps: false, ink: PENCIL })
})
