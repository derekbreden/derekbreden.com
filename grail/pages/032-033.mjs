// Week 16: Saturday 20 to Friday 26 June 2026. Saturday evening the silicone funnel changes shape
// five times in 66 minutes; an agent's long spout is reverted and Derek changes two numbers himself
// (7:35 pm). Monday a two-piece mold for casting the funnel, slimmed overnight from 2052 to 502 g;
// the pump cartridge is dropped for pumps off the shelf; the first circuit board is drawn in code.
// Tuesday the mold's first print fails when its supports topple. From Monday the board takes over
// the week: parts found missing Thursday, an antenna added Friday at 3 am, zero vias by 9:05 pm.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { pointing } from '../kit/cast.mjs'

const SILICONE = '#7fae7a',
  BOARD = '#5f8f5a',
  COPPER = '#b0602e'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 16', 100, 215, 130)
  d.text('Jun 20 – 26', 104, 300, 54)

  // Saturday 6:57–8:03 pm: five funnels in 66 minutes.
  d.text('Sat 6:57–8:03 pm: five funnels', 100, 430, 40, { caps: false })
  const funnel = (x, top, neck, drop, o = {}) => {
    d.poly([[x - top, 500], [x - neck, 600], [x - neck, 600 + drop]], o)
    d.poly([[x + top, 500], [x + neck, 600], [x + neck, 600 + drop]], o)
    d.oval(x, 500, top, 12, o)
  }
  funnel(170, 80, 14, 120, { w: 5 })
  funnel(370, 80, 18, 300, { w: 5 })
  d.poly([[300, 520], [440, 920]], { w: 6, ink: RED })
  d.text('to the shroud', 370, 960, 24, { align: 'center', caps: false, ink: RED })
  funnel(570, 80, 22, 140, { w: 5 })
  funnel(770, 80, 6, 100, { w: 7 })
  funnel(970, 80, 15, 140, { w: 5 })
  d.at(842, 610, 0.7, 200, () => {
    d.box(-14, -150, 28, 150, { w: 5, r: 4 })
    d.poly([[-14, 0], [0, 34], [14, 0]], { w: 5 }, true)
  })
  d.text('reverted 7:27', 370, 996, 24, { align: 'center', caps: false, ink: PENCIL })
  d.text('his edit, 7:35', 770, 760, 24, { align: 'center', caps: false })
  d.text('“Dereks attempt to do what he was trying', 100, 1080, 30, { caps: false })
  d.text('to tell the agents to do” – Sat 7:35 pm', 100, 1118, 30, { caps: false })

  // Monday: a mold to cast the funnel in silicone, slimmed overnight.
  d.text('Mon: a mold for the funnel', 100, 1250, 40, { caps: false })
  d.box(130, 1300, 220, 90, { w: 6, r: 8 })
  d.poly([[240, 1390], [240, 1470]], { w: 6 })
  d.text('core', 380, 1350, 26, { caps: false })
  d.wash([[180, 1500], [300, 1500], [270, 1600], [210, 1600]], SILICONE, 0.6)
  d.poly([[180, 1500], [300, 1500], [270, 1600], [210, 1600]], { w: 5 }, true)
  d.text('silicone, Shore A 40', 330, 1560, 26, { caps: false })
  d.poly([[130, 1640], [130, 1760], [350, 1760], [350, 1640]], { w: 6 })
  d.poly([[170, 1640], [210, 1720], [270, 1720], [310, 1640]], { w: 5 })
  d.text('cavity', 380, 1720, 26, { caps: false })
  for (const [x, g, s] of [
    [700, 2052, 1],
    [880, 954, 0.68],
    [1030, 502, 0.5],
  ]) {
    d.box(x - 70 * s, 1560 - 120 * s, 140 * s, 120 * s, { w: 6 })
    d.text(`${g} g`, x, 1610, 28, { align: 'center', caps: false })
  }
  d.text('one night’s diet', 700, 1380, 28, { caps: false, ink: PENCIL })

  // Tuesday: the first mold print's supports topple.
  d.text('Tue: the supports toppled', 100, 1850, 40, { caps: false })
  for (const [x, a] of [
    [160, 70],
    [240, 60],
    [320, 78],
  ])
    d.at(x, 1990, 1, a, () => {
      d.poly([[0, 0], [0, -110]], { w: 5 })
      d.poly([[0, -70], [-20, -100]], { w: 4 })
      d.poly([[0, -50], [20, -80]], { w: 4 })
    })
  d.line([[120, 1994], [480, 1996]], { w: 6 })
  d.arrow([[520, 1940], [580, 1940]], { w: 5, head: 18 })
  for (const x of [660, 760, 860]) {
    d.poly([[x, 1990], [x, 1880]], { w: 5 })
    d.poly([[x, 1920], [x - 24, 1890]], { w: 4 })
    d.poly([[x, 1940], [x + 24, 1910]], { w: 4 })
    d.poly([[x - 34, 1990], [x + 34, 1990]], { w: 9 })
  }
  d.line([[620, 1994], [920, 1996]], { w: 6 })
  d.text('on 20 mm feet', 960, 1960, 26, { caps: false })

  // ---------------------------------------------------------------- right page
  // The board eats the week: commits a day, and how many touched the circuit board.
  d.text('the board ate the week', 1400, 215, 42, { caps: false })
  const days = [
    [28, 0],
    [21, 0],
    [69, 9],
    [77, 35],
    [27, 26],
    [51, 42],
    [57, 51],
  ]
  days.forEach(([n, pcb], i) => {
    const x = 1440 + i * 84,
      k = 3.2,
      base = 600
    d.box(x, base - n * k, 54, n * k, { w: 5 })
    if (pcb) {
      d.wash([[x + 2, base - pcb * k], [x + 52, base - pcb * k], [x + 52, base - 2], [x + 2, base - 2]], BOARD, 0.55)
      d.hatch([[x, base - pcb * k], [x + 54, base - pcb * k], [x + 54, base], [x, base]], { angle: 60, gap: 12, w: 3 })
    }
    d.text('SSMTWTF'[i], x + 27, 650, 28, { align: 'center' })
  })
  d.line([[1420, 602], [2040, 601]], { w: 5 })
  d.wash([[2080, 300], [2120, 300], [2120, 330], [2080, 330]], BOARD, 0.55)
  d.text('circuit board', 2136, 326, 28, { caps: false })
  d.text('everything else', 2136, 376, 28, { caps: false })
  d.box(2080, 350, 40, 30, { w: 4 })

  // Thursday's tangle beside Friday's board with no vias.
  d.text('vias: 114, 52, 25, 0', 1400, 790, 40, { caps: false })
  d.box(1430, 840, 400, 300, { w: 6, r: 10 })
  for (let i = 0; i < 9; i++)
    d.line([[1460 + i * 40, 860 + ((i * 53) % 60)], [1500 + ((i * 97) % 280), 960 + ((i * 41) % 90)], [1470 + ((i * 61) % 330), 1090 - ((i * 37) % 70)]], { w: 3.5, ink: COPPER })
  for (let i = 0; i < 14; i++) d.oval(1460 + ((i * 89) % 340), 880 + ((i * 47) % 230), 8, 8, { w: 3.5 })
  d.text('Thu', 1630, 1190, 28, { align: 'center', caps: false })
  d.box(1900, 840, 400, 300, { w: 6, r: 10 })
  for (let i = 0; i < 6; i++) d.poly([[1940, 880 + i * 34], [2100, 880 + i * 34], [2140, 920 + i * 34], [2260, 920 + i * 34]], { w: 3.5, ink: COPPER })
  d.box(1940, 1080, 220, 40, { w: 3.5, r: 4 })
  d.text('HOME SODA MACHINE', 2050, 1108, 16, { align: 'center' })
  d.text('Fri 9:05 pm: none', 2100, 1190, 28, { align: 'center', caps: false })

  // Thursday: parts in the bill of materials but not on the board. Friday 3 am: the antenna.
  d.text('Thu: in the BOM, not on the board', 1400, 1340, 38, { caps: false })
  d.oval(1480, 1450, 46, 46, { w: 6 })
  d.oval(1480, 1450, 14, 14, { w: 4 })
  d.text('piezo', 1480, 1530, 26, { align: 'center', caps: false })
  d.box(1600, 1410, 90, 80, { w: 6, r: 8 })
  for (let x = 1612; x < 1680; x += 16) d.poly([[x, 1420], [x, 1480]], { w: 2.5, ink: PENCIL })
  d.text('gas sensor', 1645, 1530, 26, { align: 'center', caps: false })
  d.text('a script now fails if the', 1780, 1430, 28, { caps: false })
  d.text('BOM, pinout and board disagree', 1780, 1468, 28, { caps: false })
  d.box(1440, 1620, 220, 120, { w: 6, r: 6 })
  d.box(1660, 1640, 60, 80, { w: 5 })
  d.line([[1670, 1660], [1690, 1660], [1690, 1700], [1710, 1700]], { w: 3.5, ink: COPPER })
  d.text('ESP32', 1550, 1690, 30, { align: 'center' })
  pointing(d, 1730, 1680, 0.5, 0)
  d.text('“Add antenna that was missing', 1440, 1810, 32, { caps: false })
  d.text('on ESP32” – Fri 3:01 am', 1440, 1850, 32, { caps: false })

  // Monday night: the pump cartridge is dropped; the pumps come off the shelf.
  d.at(2240, 1700, 0.7, -8, () => {
    d.box(-90, -50, 180, 100, { w: 7, r: 10 })
    d.box(-50, -20, 100, 30, { w: 4.5, r: 6 })
    d.poly([[-100, -60], [100, 60]], { w: 7, ink: RED })
    d.poly([[-100, 60], [100, -60]], { w: 7, ink: RED })
  })
  d.text('Mon: the cartridge', 2140, 1820, 26, { caps: false })
  d.text('goes, at last', 2140, 1856, 26, { caps: false })
})
