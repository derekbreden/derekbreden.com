// Week 22: Saturday 1 to Friday 7 August 2026. Monday at 2:22 pm the first assembled controller
// boards arrive; their I²C bus is dead because 17 vias were never drilled. Derek asks for a beep to
// tell him each test connected, retires the counter-top edition for the thin one, and at 8:41 pm a
// pump turns. Tuesday the touchscreen runs the pump through the board. Thursday he tests the tubing
// and halves its bend radius; the valves fold into two decks. Friday the machine is rebuilt part by
// part, comes down to 358 mm tall and loses its compressor shroud. Derek's words are from that
// week's sessions; some were also copied into the bench log.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { pinch } from '../kit/cast.mjs'

const BOARD = '#5f8f5a',
  GREEN = '#57a05a',
  BLUE = '#5b86b0',
  COPPER = '#b0602e'

export default spread((d) => {
  // A note, drawn: the lettering has none.
  const note = (x, y, s = 1) => {
    d.oval(x, y, 10 * s, 7 * s, { w: 9 * s })
    d.poly([[x + 9 * s, y], [x + 9 * s, y - 40 * s], [x + 24 * s, y - 30 * s]], { w: 4 * s })
  }

  // ---------------------------------------------------------------- left page
  d.text('wk 22', 100, 215, 130)
  d.text('Aug 1 – 7', 104, 300, 54)
  d.text('“Our PCBAs from JLCPCB have arrived!”', 560, 190, 34, { caps: false })
  d.text('– Mon 2:22 pm', 560, 234, 26, { caps: false, ink: PENCIL })

  // The board on the bench: two green lights, a faint red, a faint blue.
  d.box(130, 420, 420, 300, { w: 7, r: 10 })
  d.wash([[136, 426], [544, 426], [544, 714], [136, 714]], BOARD, 0.18)
  ;[GREEN, GREEN, RED, BLUE].forEach((c, i) => {
    d.oval(480, 470 + i * 50, 12, 12, { w: 12, ink: c, op: c === GREEN ? 0.85 : 0.3 })
    d.oval(480, 470 + i * 50, 18, 18, { w: 3.5 })
  })
  d.box(170, 460, 160, 100, { w: 5 })
  d.box(170, 600, 90, 70, { w: 5 })
  d.box(290, 600, 90, 70, { w: 5 })
  // A via pad with no hole.
  d.oval(700, 520, 46, 46, { w: 7 })
  d.oval(700, 520, 14, 14, { w: 4, dash: [6, 6], ink: RED })
  d.text('no hole', 760, 530, 28, { caps: false, ink: RED })
  d.text('135 drilled for 152 vias:', 640, 620, 28, { caps: false })
  d.text('I²C finds 0 of 3', 640, 658, 28, { caps: false })

  // Monday afternoon: test it by ear.
  d.text('Mon 4:10 pm: make it beep', 100, 850, 40, { caps: false })
  pinch(d, 220, 1000, 1.1, -10)
  d.line([[220, 1000], [300, 960], [380, 1000], [440, 980]], { w: 4, ink: RED })
  note(520, 950)
  note(580, 930)
  note(640, 960)
  d.text('2.7 kHz', 700, 960, 28, { caps: false })
  d.text('“if you want *me* to test something, then you need', 100, 1140, 28, { caps: false })
  d.text('to program it to beep when I have successfully connected.”', 100, 1176, 28, { caps: false })
  d.text('“The three that should stay silent did stay silent,', 100, 1232, 28, { caps: false })
  d.text('the others beeped.” – 4:50 pm', 100, 1268, 28, { caps: false })

  // Monday 4:23 pm: the counter-top edition goes.
  d.box(140, 1400, 320, 300, { w: 6, r: 8 })
  d.poly([[120, 1380], [480, 1720]], { w: 7, ink: RED })
  d.poly([[120, 1720], [480, 1380]], { w: 7, ink: RED })
  d.box(560, 1330, 220, 400, { w: 8, r: 8 })
  d.text('“Kill kitchen.', 820, 1480, 36, { caps: false })
  d.text('Thin is the', 820, 1526, 36, { caps: false })
  d.text('new kitchen.”', 820, 1572, 36, { caps: false })
  d.text('– Mon 4:23 pm', 820, 1616, 26, { caps: false, ink: PENCIL })

  // Monday 8:41 pm: the pump runs, stepped up and back down.
  d.text('Mon 8:41 pm: the motor ran', 100, 1830, 36, { caps: false })
  const duty = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 100, 75, 50, 25]
  d.poly(duty.flatMap((v, i) => [[120 + i * 44, 2040 - v * 1.6, 'c'], [164 + i * 44, 2040 - v * 1.6, 'c']]), { w: 5 })
  d.line([[110, 2042], [760, 2042]], { w: 4 })
  d.text('“It worked beautifully!', 790, 1930, 32, { caps: false })
  d.text('The motor ran!”', 790, 1972, 32, { caps: false })

  // ---------------------------------------------------------------- right page
  // Tuesday: the screen runs the pump through the board.
  d.text('Tue: tap the screen, the pump runs', 1400, 215, 40, { caps: false })
  d.box(1440, 280, 400, 240, { w: 7, r: 10 })
  d.box(1456, 296, 368, 208, { w: 3.5, r: 6, ink: BLUE })
  const tabs = ['HOME', 'FLAVOR', 'SERVICE', 'STATUS', 'SETUP']
  tabs.forEach((t, i) => d.text(t, 1476, 336 + i * 36, 18, { caps: false }))
  d.box(1620, 340, 180, 110, { w: 4.5, r: 12 })
  d.text('hold to prime', 1710, 404, 20, { align: 'center', caps: false })
  d.box(1620, 466, 180, 16, { w: 3.5 })
  d.wash([[1622, 468], [1720, 468], [1720, 480], [1622, 480]], BLUE, 0.6)
  d.line([[1840, 400], [1900, 420], [1960, 400], [2000, 410]], { w: 5 })
  d.box(2000, 360, 150, 110, { w: 6, r: 6 })
  d.wash([[2004, 364], [2146, 364], [2146, 466], [2004, 466]], BOARD, 0.2)
  d.line([[2150, 410], [2210, 410]], { w: 5 })
  d.oval(2270, 410, 56, 56, { w: 6 })
  for (const a of [30, 150, 270]) d.oval(2270 + 28 * Math.cos((a * Math.PI) / 180), 410 + 28 * Math.sin((a * Math.PI) / 180), 9, 9, { w: 4 })
  d.balloon(1980, 520, 400, 90, 2060, 470, { w: 5 })
  d.text('7E 16 01 8F DF 7E', 2180, 576, 28, { align: 'center' })
  d.text('“1:20 is our default ratio” – Tue 7:37 pm', 1400, 690, 30, { caps: false })
  d.text('dark at 90 s, 2 min, 10 min', 1400, 740, 26, { caps: false, ink: PENCIL })

  // Thursday: the tubing bends tighter than the book said.
  d.text('Thu 6:51 pm: bend it tighter', 1400, 880, 40, { caps: false })
  d.arc(1560, 1060, 120, 120, 180, 360, { w: 5, dash: [12, 9], ink: PENCIL })
  d.arc(1560, 1060, 66, 66, 180, 360, { w: 8, ink: BLUE })
  d.text('25.4', 1700, 1000, 28, { caps: false, ink: PENCIL })
  d.poly([[1690, 990], [1770, 976]], { w: 4, ink: RED })
  d.text('14.0 mm', 1600, 1110, 30, { caps: false })
  d.text('“Alright, I’ve done some tests, let’s drop', 1820, 1000, 28, { caps: false })
  d.text('it to 14.0 mm minimum bend radius', 1820, 1036, 28, { caps: false })
  d.text('for LLDPE”', 1820, 1072, 28, { caps: false })
  // The valves fold into two decks.
  d.box(1440, 1180, 420, 70, { w: 5 })
  for (let i = 0; i < 8; i++) d.box(1456 + i * 50, 1194, 34, 42, { w: 3.5 })
  d.arrow([[1890, 1215], [1950, 1215]], { w: 5, head: 18 })
  d.box(1990, 1160, 250, 50, { w: 5 })
  d.box(1990, 1230, 250, 50, { w: 5 })
  d.arc(2240, 1220, 24, 36, -90, 90, { w: 5, ink: BLUE })
  d.text('297 to 175 mm long', 1990, 1330, 26, { caps: false })

  // Friday: rebuilt part by part, lower, and the shroud goes.
  d.text('Fri: rebuilt, lower, no shroud', 1400, 1470, 40, { caps: false })
  const heights = [400, 370, 362, 358]
  heights.forEach((h, i) => {
    d.box(1440 + i * 120, 1960 - h * 1.1, 90, h * 1.1, { w: i === 3 ? 7 : 4, ink: i === 3 ? undefined : PENCIL })
    d.text(String(h), 1485 + i * 120, 2010, 26, { align: 'center' })
  })
  d.box(1960, 1700, 200, 140, { w: 6, r: 50 })
  d.text('compressor', 2060, 1880, 24, { align: 'center', caps: false })
  d.box(1940, 1660, 240, 200, { w: 4, dash: [12, 9], ink: RED })
  d.poly([[1940, 1660], [2180, 1860]], { w: 5, ink: RED })
  d.text('“We’re going to be removing the compressor', 1940, 1930, 24, { caps: false })
  d.text('shroud entirely. It is not necessary.” – 8:39 pm', 1940, 1962, 24, { caps: false })
  d.text('1:05 pm: “the machine dispenses”', 1940, 2010, 24, { caps: false, ink: PENCIL })
})
