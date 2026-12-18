// Week 15: Saturday 13 to Friday 19 June 2026. Faucet attempt 20 goes together, and attempt 21
// slows and cools the top of the middle piece where it drooped (layer 340). Sunday at 12:34 am the
// round knob screen on its cord gives way to a fixed 4.3" touchscreen. The level float has to hug
// the wall: a puck with a ring magnet dropped in mid-print. Tuesday before dawn the new screen
// boots, its animation goes from choppy to smooth, and three decisions are undone within the hour.
// Wednesday to Thursday the box is cut in two so each half fits the printer; Friday it is
// squeezed from 377 to 342 mm deep. Derek's words this week survive in the faucet print log,
// as agents wrote them down, and on video.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { knob, glass, pointing } from '../kit/cast.mjs'

const SCREEN = '#5b86b0',
  MAGNET = '#8a8f96',
  SYRUP = '#d9a62e'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 15', 100, 215, 130)
  d.text('Jun 13 – 19', 104, 300, 54)

  // Saturday night: attempt 20 goes together. Sunday: the middle piece's top, slowed and cooled.
  d.text('Sat–Sun: the faucet fits', 640, 200, 40, { caps: false })
  d.tube([[700, 600], [700, 430], [716, 380], [760, 356], [820, 360], [850, 396], [856, 440]], 46, { w: 6, fill: '#1d1814' })
  d.box(650, 600, 100, 24, { w: 6, r: 6 })
  d.line([[880, 300], [894, 320], [930, 270]], { w: 8 })
  d.text('attempt 20', 900, 440, 28, { caps: false })
  d.text('“Most recent (faucet) print turned out well,', 100, 720, 30, { caps: false })
  d.text('things fit as well as I need them to for now.”', 100, 758, 30, { caps: false })
  // The middle piece, printed upright, its top dragged by the head's motion.
  d.box(160, 840, 70, 260, { w: 6 })
  d.line([[160, 840], [150, 820], [168, 800], [200, 796], [240, 812]], { w: 5 })
  d.line([[200, 840], [214, 818], [250, 806], [280, 812]], { w: 4, ink: PENCIL })
  d.poly([[120, 870], [260, 870]], { w: 3, dash: [10, 8], ink: RED })
  d.text('layer 340', 280, 880, 26, { caps: false, ink: RED })
  // A speed dial turned down.
  d.oval(520, 960, 70, 70, { w: 6 })
  for (let k = 0; k <= 10; k++) {
    const a = ((135 + k * 27) * Math.PI) / 180
    d.poly([[520 + 76 * Math.cos(a), 960 + 76 * Math.sin(a)], [520 + 88 * Math.cos(a), 960 + 88 * Math.sin(a)]], { w: 3 })
  }
  const aim = ((135 + 4 * 27) * Math.PI) / 180
  d.poly([[520, 960], [520 + 56 * Math.cos(aim), 960 + 56 * Math.sin(aim)]], { w: 8 })
  d.text('40%', 520, 1080, 30, { align: 'center' })
  d.text('“So my thought is ‘less velocity’ =>', 660, 920, 30, { caps: false })
  d.text('‘less force’.” – Sun, in the print log', 660, 958, 30, { caps: false })
  d.text('speed 40%, accel 20%, fan 70%', 660, 1030, 26, { caps: false, ink: PENCIL })

  // Sunday 12:34 am: the knob screen on its cord retires; a fixed screen, angled up, takes over.
  d.text('Sun 12:34 am: the knob screen retires', 100, 1220, 40, { caps: false })
  knob(d, 220, 1380, 0.8, null)
  d.line([[220, 1460], [240, 1520], [300, 1540], [340, 1500], [380, 1520], [420, 1560]], { w: 4 })
  d.poly([[120, 1280], [320, 1480]], { w: 6, ink: RED })
  d.poly([[120, 1480], [320, 1280]], { w: 6, ink: RED })
  d.text('1.28" on a 1 m cord', 130, 1610, 26, { caps: false })
  d.arrow([[480, 1400], [560, 1400]], { w: 6, head: 22 })
  d.poly([[620, 1520], [900, 1520], [960, 1460], [960, 1300]], { w: 7 })
  d.at(800, 1400, 1, -30, () => {
    d.box(-140, -70, 280, 140, { w: 7, r: 10 })
    d.box(-124, -56, 248, 112, { w: 4, r: 6, ink: SCREEN })
    glass(d, 0, 40, 80, { wash: SYRUP, washOp: 0.4, w: 5 })
  })
  d.text('4.3", in a 45° corner', 640, 1610, 26, { caps: false })

  // Tuesday 3:28–4:49 am: the new screen wakes, its glass goes from choppy to smooth.
  d.text('Tue 3:45 am: choppy. 4:32 am: smooth.', 100, 1760, 36, { caps: false })
  for (let i = 0; i < 4; i++) {
    const x = 180 + i * 200,
      y = 1940
    d.box(x - 80, y - 140, 160, 160, { w: 5, r: 8 })
    if (i === 0) {
      d.at(x, y, 1, 0, () => {
        glass(d, -10, 0, 110, { w: 5, fill: 0.7 })
      })
      d.poly([[x - 70, y - 70], [x + 70, y - 56]], { w: 3, ink: RED })
    } else glass(d, x, y, 110, { w: 5, fill: 0.7, bubbles: [[-0.3, 0.2 + i * 0.15, 0.06], [0.2, 0.5 + i * 0.1, 0.05], [0, 0.8 - i * 0.12, 0.04]] })
  }
  d.text('60 s idle: dark; a touch wakes it', 110, 2050, 26, { caps: false, ink: PENCIL })

  // ---------------------------------------------------------------- right page
  // Sunday evening: the float must hug the wall, so it becomes a puck with a magnet inside.
  d.text('Sun: hug the wall, or go blind', 1400, 215, 40, { caps: false })
  d.poly([[1500, 280], [1500, 700]], { w: 8 })
  d.box(1470, 380, 24, 70, { w: 5, r: 10 })
  d.box(1470, 520, 24, 70, { w: 5, r: 10 })
  d.box(1510, 440, 150, 70, { w: 7, r: 30 })
  d.box(1550, 460, 70, 30, { w: 5, r: 12, ink: MAGNET })
  d.text('reed', 1400, 420, 26, { caps: false })
  d.text('2 mm: click', 1700, 430, 28, { caps: false })
  d.text('3 mm: silence', 1700, 470, 28, { caps: false, ink: RED })
  d.text('the ring goes in at 5.18 mm up,', 1700, 560, 28, { caps: false })
  d.text('the print paused', 1700, 598, 28, { caps: false })
  d.text('measured 27.75 mm where the doc', 1500, 760, 26, { caps: false, ink: PENCIL })
  d.text('had assumed about 8', 1500, 794, 26, { caps: false, ink: PENCIL })

  // Wednesday to Thursday: the box, too big for the printer, cut in two; a corner printed first.
  d.text('Wed–Thu: too big? cut it in two', 1400, 930, 40, { caps: false })
  d.box(1430, 990, 300, 300, { w: 4, dash: [14, 10], ink: PENCIL })
  d.box(1450, 1030, 260, 230, { w: 7 })
  d.text('179', 1580, 1160, 30, { align: 'center' })
  d.box(1780, 990, 300, 300, { w: 4, dash: [14, 10], ink: PENCIL })
  d.poly([[1800, 1030], [2000, 1030], [2060, 1090], [2060, 1260], [1800, 1260]], { w: 7 }, true)
  d.text('216', 1930, 1160, 30, { align: 'center' })
  d.text('each half inside the printer’s 325 × 320', 1430, 1340, 26, { caps: false, ink: PENCIL })
  d.box(2150, 1050, 140, 120, { w: 6, r: 6 })
  d.box(2166, 1066, 108, 70, { w: 3.5, ink: SCREEN })
  d.text('a corner first:', 2140, 1220, 26, { caps: false })
  d.text('2 h, not 16', 2140, 1256, 26, { caps: false })
  d.text('+1 mm left, +2 mm up', 2140, 1292, 26, { caps: false, ink: RED })

  // Tuesday and Friday: three things undone within the hour.
  d.text('erased within the hour', 1400, 1480, 40, { caps: false })
  for (const [y, what, mins] of [
    [1560, '“Do not recess”', '17 min'],
    [1640, 'a dim screen, made dark', '7 min'],
    [1720, 'an agent’s commit, reverted', '2 min'],
  ]) {
    d.oval(1440, y - 12, 22, 22, { w: 4.5 })
    d.poly([[1440, y - 12], [1440, y - 26]], { w: 3.5 })
    d.poly([[1440, y - 12], [1452, y - 6]], { w: 3.5 })
    d.text(what, 1490, y, 30, { caps: false })
    d.text(mins, 2200, y, 30, { caps: false, ink: RED })
  }
  d.poly([[1486, 1550], [1730, 1540]], { w: 4, ink: RED })

  // Friday: 377 mm deep becomes 342, and one valve tray has nowhere to go.
  d.text('Fri: 377 to 342 mm deep', 1400, 1860, 36, { caps: false })
  d.box(1420, 1900, 377 * 0.9, 90, { w: 4, dash: [12, 9], ink: PENCIL })
  d.box(1420, 1900, 342 * 0.9, 90, { w: 7 })
  d.box(1780, 1920, 70, 50, { w: 5, ink: RED })
  d.text('one tray, homeless', 1880, 1960, 26, { caps: false, ink: RED })
  d.text('“Okay, I missed two, but damn, that’s good.” – on video, Fri', 1400, 2050, 26, { caps: false, ink: PENCIL })
})
