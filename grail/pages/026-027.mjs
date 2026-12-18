// Week 13: Saturday 30 May to Friday 5 June 2026. Saturday a printed reservoir holds water for
// hours inside the foam shell, gaskets and all, and the soft 85A seal seats in the faucet body for
// the first time. The foam shell's lifted corners are rounded off and the reprint succeeds on
// Sunday. Twelve valves go from a flat grid to four trays. The Lite edition, the flavor-only plan
// B, gets a clear box. A laser shop rejects the compressor shroud for want of bend relief, and the
// CO2 cylinder is set on a load cell. Derek's words are from his Saturday–Sunday session.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'

const WATER = '#9fb8c4',
  CO2 = '#c0453a',
  SYRUP = '#d9a62e'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 13', 100, 215, 130)
  d.text('May 30 – Jun 5', 104, 300, 54)

  // Saturday: the reservoir holds water inside the foam shell.
  d.text('Sat 10 pm: it holds water', 100, 430, 40, { caps: false })
  d.box(130, 480, 520, 420, { w: 8, r: 16 })
  d.hatch([[136, 486], [644, 486], [644, 894], [136, 894]], { angle: 40, gap: 26, w: 3, op: 0.55 })
  d.wash([[200, 600], [580, 600], [580, 850], [200, 850]], '#efe4cb', 1)
  d.wash([[204, 640], [576, 640], [576, 846], [204, 846]], WATER, 0.6)
  d.box(196, 540, 388, 316, { w: 7, r: 8 })
  d.line([[204, 640], [300, 634], [400, 644], [500, 636], [576, 640]], { w: 4, ink: '#4f7fb0' })
  for (const x of [270, 510]) {
    d.oval(x, 540, 34, 12, { w: 5 })
    d.oval(x, 540, 20, 7, { w: 4, ink: RED })
  }
  d.text('foam shell', 680, 520, 28, { caps: false, ink: PENCIL })
  d.text('gaskets in', 680, 560, 28, { caps: false, ink: RED })
  d.text('“It’s holding water for a few hours now.', 100, 960, 30, { caps: false })
  d.text('First successfully done so, and done so', 100, 998, 30, { caps: false })
  d.text('with gaskets and all.”', 100, 1036, 30, { caps: false })
  d.text('“I am feeling a bit of a stupid sunk cost fallacy', 100, 1110, 28, { caps: false, ink: PENCIL })
  d.text('at the moment, because I just spent 16 hours', 100, 1146, 28, { caps: false, ink: PENCIL })
  d.text('printing a new foam shell” – that morning, 7:37', 100, 1182, 28, { caps: false, ink: PENCIL })

  // The faucet seal: 95A jammed; 85A, with a thicker wall, seated.
  d.text('the faucet seal', 760, 700, 30, { caps: false })
  for (const [x, ok, t] of [
    [800, false, '95A'],
    [1000, true, '85A'],
  ]) {
    d.poly([[x - 50, 760], [x - 50, 900]], { w: 6 })
    d.poly([[x + 50, 760], [x + 50, 900]], { w: 6 })
    d.box(x - 30, ok ? 800 : 740, 60, 90, { w: 5, r: 8 })
    d.text(t, x, 950, 28, { align: 'center' })
    if (ok) d.line([[x + 66, 820], [x + 80, 840], [x + 108, 796]], { w: 7 })
    else {
      d.poly([[x + 60, 770], [x + 96, 806]], { w: 6, ink: RED })
      d.poly([[x + 60, 806], [x + 96, 770]], { w: 6, ink: RED })
    }
  }

  // Saturday night to Sunday: the shell's corners, rounded.
  d.text('Sat–Sun: the corners', 100, 1320, 40, { caps: false })
  d.poly([[140, 1600], [140, 1400, 'c'], [340, 1400]], { w: 7 })
  d.arrow([[130, 1440], [110, 1380]], { w: 4, head: 16, ink: RED })
  d.text('lifted', 150, 1650, 28, { caps: false, ink: RED })
  d.arrow([[380, 1500], [440, 1500]], { w: 5, head: 18 })
  d.line([[480, 1600], [480, 1460], [494, 1420], [530, 1404], [640, 1400]], { w: 7 })
  d.oval(530, 1450, 22, 22, { w: 5 })
  d.line([[530, 1472], [516, 1560], [560, 1480]], { w: 4 })
  d.text('a round boss, a teardrop', 480, 1650, 28, { caps: false })
  d.text('“The thing I don’t like about a brim is', 100, 1760, 30, { caps: false })
  d.text('having to cut it off afterwards.” – Sat 11:07 pm', 100, 1798, 30, { caps: false })
  d.text('“The print is almost finished, and we do', 100, 1880, 30, { caps: false })
  d.text('have success.” – Sun 4:47 pm', 100, 1918, 30, { caps: false })

  // ---------------------------------------------------------------- right page
  // Sunday: twelve valves, from a flat grid to four trays.
  d.text('Sun: twelve valves, four trays', 1400, 215, 42, { caps: false })
  const valve = (x, y, s = 1) => {
    d.box(x - 16 * s, y - 22 * s, 32 * s, 44 * s, { w: 4, r: 4 })
    d.box(x - 10 * s, y + 22 * s, 20 * s, 14 * s, { w: 3.5 })
  }
  for (let i = 0; i < 12; i++) valve(1450 + (i % 6) * 46, 320 + Math.floor(i / 6) * 76, 0.9)
  d.text('flat grid', 1560, 470, 26, { align: 'center', caps: false })
  d.arrow([[1720, 350], [1770, 350]], { w: 5, head: 16 })
  for (let t = 0; t < 3; t++) {
    d.box(1800, 260 + t * 70, 180, 50, { w: 5 })
    for (let k = 0; k < 4; k++) valve(1826 + k * 42, 285 + t * 70, 0.55)
  }
  d.poly([[1790, 250], [1990, 470]], { w: 6, ink: RED })
  d.text('stacked', 1890, 500, 26, { align: 'center', caps: false })
  d.arrow([[2010, 350], [2060, 350]], { w: 5, head: 16 })
  for (let t = 0; t < 4; t++) {
    const x = 2090 + (t % 2) * 200,
      y = 270 + Math.floor(t / 2) * 120
    d.box(x, y, 170, 90, { w: 6, r: 6 })
    for (let k = 0; k < 3; k++) valve(x + 34 + k * 52, y + 40, 0.6)
  }
  d.text('four trays, each valve facing its flow', 2090, 540, 26, { caps: false })

  // Saturday to Wednesday: the Lite edition gets a body.
  d.text('Sat–Wed: Lite gets a body', 1400, 680, 40, { caps: false })
  d.poly([[1440, 760], [1640, 760]], { w: 7 })
  for (const x of [1490, 1590]) {
    d.line([[x, 760], [x, 780]], { w: 4 })
    d.wash([[x - 34, 820], [x + 34, 820], [x + 30, 900], [x - 30, 900]], SYRUP, 0.45)
    d.shape([[x - 30, 784], [x + 30, 784], [x + 40, 860], [x + 26, 910], [x - 26, 910], [x - 40, 860]], { w: 5 })
  }
  d.text('bags on a rod', 1540, 960, 26, { align: 'center', caps: false })
  d.arrow([[1680, 840], [1740, 840]], { w: 5, head: 16 })
  d.box(1780, 740, 240, 220, { w: 5, r: 6, dash: [12, 8] })
  d.box(1800, 760, 200, 180, { w: 3.5, r: 4, ink: PENCIL })
  d.oval(1870, 880, 30, 30, { w: 4 })
  d.oval(1940, 880, 30, 30, { w: 4 })
  d.poly([[1830, 770], [1850, 820], [1890, 820], [1910, 770]], { w: 4 })
  d.text('a clear box', 1900, 1000, 26, { align: 'center', caps: false })
  d.text('311.5 × 235 × 295 mm', 1780, 1036, 24, { caps: false, ink: PENCIL })

  // The CO2 cylinder on a load cell: a jump of 2.3 kg means a new one.
  d.shape([[2260, 1000, 'c'], [2260, 780], [2280, 744], [2320, 730], [2360, 744], [2380, 780], [2380, 1000, 'c']], { w: 7, ink: CO2 })
  d.box(2306, 700, 28, 32, { w: 5 })
  d.box(2220, 1000, 200, 30, { w: 7, r: 4 })
  d.oval(2470, 900, 46, 46, { w: 5 })
  d.poly([[2470, 900], [2496, 874]], { w: 4 })
  d.text('kg', 2470, 980, 24, { align: 'center', caps: false })
  d.text('CO2 on a load cell:', 2160, 1090, 26, { caps: false })
  d.text('+2.3 kg = a new cylinder', 2160, 1126, 26, { caps: false })

  // The shroud's flat pattern, rejected for want of bend relief, then notched.
  d.text('Mon–Wed: rejected, then notched', 1400, 1260, 40, { caps: false })
  const cross = (x, y, notch) => {
    const a = 70,
      b = 140
    const pts = [[x - a, y - b], [x + a, y - b], [x + a, y - a], [x + b, y - a], [x + b, y + a], [x + a, y + a], [x + a, y + b], [x - a, y + b], [x - a, y + a], [x - b, y + a], [x - b, y - a], [x - a, y - a]]
    d.poly(pts, { w: 6 }, true)
    for (const [cx, cy] of [
      [x - a, y - a],
      [x + a, y - a],
      [x + a, y + a],
      [x - a, y + a],
    ])
      if (notch) d.oval(cx, cy, 10, 10, { w: 4.5 })
  }
  cross(1580, 1500, false)
  d.at(1580, 1500, 1, -14, () => {
    d.box(-120, -34, 240, 68, { w: 6, ink: RED })
    d.text('REJECTED', 0, 18, 42, { align: 'center', ink: RED, rot: 0 })
  })
  d.arrow([[1760, 1500], [1840, 1500]], { w: 5, head: 18 })
  cross(2030, 1500, true)
  d.text('no bend relief', 1500, 1700, 28, { caps: false, ink: RED })
  d.text('notches, 4.6 × 9.2 mm', 1940, 1700, 28, { caps: false })

  d.text('“Look, git history is for history” – Sun 7:18 pm', 1400, 1860, 34, { caps: false })
})
