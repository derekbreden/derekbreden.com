// Week 24: Saturday 15 to Friday 21 August 2026. Saturday evening the first enclosure piece
// prints in glass-filled PET. Sunday to Monday every port on the back wall gets a word, the
// nameplate gets serial 0001, and the tube collars are refit. Monday the second batch of boards
// arrives and its bus answers. Midweek the machine learns a welcome chime, its pumps become a
// cartridge that slides out on rails, and its corner columns turn lens-shaped. Thursday a fluted
// surface wins. All week the builds are too slow. Derek's words are from that week's sessions.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { printer } from '../kit/cast.mjs'

const FLUID = '#4f7fb0',
  CO2 = '#c0453a',
  BOARD = '#5f8f5a'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 24', 100, 215, 130)
  d.text('Aug 15 – 21', 104, 300, 54)
  d.text('“It’s all me through instances of you,', 620, 180, 30, { caps: false })
  d.text('so all of you own everything.”', 620, 220, 30, { caps: false })
  d.text('– Tue 9:20 am', 620, 260, 24, { caps: false, ink: PENCIL })

  // Saturday: the first piece in glass-filled PET.
  d.text('Sat: the first piece in PET-GF', 100, 430, 40, { caps: false })
  printer(d, 360, 980, 1.1, {
    part: (x, y) => {
      d.poly([[x - 130, y], [x - 130, y - 100], [x + 90, y - 100], [x + 130, y - 60], [x + 130, y]], { w: 6 })
      for (let k = -110; k < 120; k += 18) d.poly([[x + k, y - 96], [x + k, y - 6]], { w: 2.5, ink: PENCIL })
    },
  })
  d.text('“very beautiful wall', 640, 700, 32, { caps: false })
  d.text('surface so far”', 640, 740, 32, { caps: false })
  d.text('– Sat 9:12 pm', 640, 780, 24, { caps: false, ink: PENCIL })
  d.text('16 h, 1.751 kg', 640, 860, 28, { caps: false })

  // The back wall gets words, and a nameplate.
  d.text('Sun–Mon: a word at every port', 100, 1100, 40, { caps: false })
  d.box(120, 1150, 1000, 260, { w: 6, r: 8 })
  for (const [x, word, fill, ink] of [
    [210, 'TAP', '#f4ecd8', undefined],
    [360, 'SODA', FLUID, '#f4ecd8'],
    [510, 'CO2', CO2, '#f4ecd8'],
    [660, 'FLAVOR', '#2a2622', '#f4ecd8'],
    [810, 'FLAVOR', '#2a2622', '#f4ecd8'],
  ]) {
    d.wash([[x - 60, 1200], [x + 60, 1200], [x + 60, 1250], [x - 60, 1250]], fill, 0.85)
    d.box(x - 60, 1200, 120, 50, { w: 4, r: 6 })
    d.text(word, x, 1238, 26, { align: 'center', ink })
    d.oval(x, 1310, 30, 30, { w: 5 })
  }
  d.box(900, 1190, 190, 120, { w: 5, r: 6 })
  d.text('SERIAL', 995, 1240, 22, { align: 'center' })
  d.text('0001', 995, 1286, 36, { align: 'center' })
  d.text('“I think 0001 is wildly optimistic enough.” – Mon 12:20 am', 100, 1470, 28, { caps: false })
  d.text('“for the red background on CO2, the white works', 100, 1520, 28, { caps: false })
  d.text('*so* much better.” – Mon 1:25 am', 100, 1556, 28, { caps: false })

  // Monday: the collars, too tight, then right.
  d.text('Mon: the collars', 100, 1680, 40, { caps: false })
  d.oval(200, 1840, 60, 60, { w: 6 })
  d.oval(200, 1840, 31, 31, { w: 5, ink: RED })
  d.oval(200, 1840, 33, 33, { w: 3, ink: FLUID })
  d.text('6.2 on 6.5', 200, 1940, 26, { align: 'center', caps: false, ink: RED })
  d.arrow([[290, 1840], [350, 1840]], { w: 5, head: 18 })
  d.oval(440, 1840, 60, 60, { w: 6 })
  d.oval(440, 1840, 36, 36, { w: 5 })
  d.oval(440, 1840, 33, 33, { w: 3, ink: FLUID })
  d.line([[520, 1820], [536, 1842], [572, 1794]], { w: 7 })
  d.text('“I measure 6.5 mm for the tube and 6.2 mm for', 620, 1800, 24, { caps: false })
  d.text('our inner diameter on the collar” – 2:18 pm', 620, 1834, 24, { caps: false })
  d.text('“Printed your new design and it works', 620, 1890, 24, { caps: false })
  d.text('beautifully” – 6:14 pm', 620, 1924, 24, { caps: false })

  // ---------------------------------------------------------------- right page
  // Monday: the second batch of boards; the bus answers.
  d.text('Mon 10:48 am: “New PCBA boards arrived!”', 1400, 215, 38, { caps: false })
  d.box(1440, 270, 300, 200, { w: 7, r: 10 })
  d.wash([[1446, 276], [1734, 276], [1734, 464], [1446, 464]], BOARD, 0.18)
  for (const [i, addr] of ['0x20', '0x21', '0x68'].entries()) {
    d.box(1470 + i * 88, 330, 70, 50, { w: 4 })
    d.text(addr, 1505 + i * 88, 420, 22, { align: 'center', caps: false })
  }
  d.text('the bus finds 3 (the first batch found 0)', 1780, 320, 26, { caps: false })
  d.text('“Display works and hold to prime', 1780, 380, 28, { caps: false })
  d.text('triggers the pump. All good.” – 1:55 pm', 1780, 418, 28, { caps: false })

  // Wednesday: a welcome chime, climbing to the buzzer's own resonance.
  d.text('Wed: “One of those appley things.”', 1400, 590, 36, { caps: false })
  for (let k = 0; k < 5; k++) d.line([[1440, 660 + k * 22], [2100, 660 + k * 22]], { w: 2.5, ink: PENCIL })
  for (const [i, f, y] of [
    [0, 2093, 752],
    [1, 2637, 730],
    [2, 3136, 708],
    [3, 4186, 674],
  ]) {
    const x = 1540 + i * 150
    d.oval(x, y, 15, 11, { w: 14 })
    d.poly([[x + 14, y], [x + 14, y - 54]], { w: 4 })
    d.text(`${f}`, x, 820, 22, { align: 'center' })
  }
  d.text('Hz: C7 E7 G7 C8', 2140, 740, 24, { caps: false, ink: PENCIL })

  // Tuesday night: the pumps slide out on rails; a thick steel plate frees the tubes.
  d.text('Tue 9:03 pm: the pumps slide out', 1400, 950, 38, { caps: false })
  d.poly([[1440, 1160], [1760, 1160]], { w: 6 })
  d.poly([[1440, 1200], [1760, 1200]], { w: 6 })
  d.box(1600, 1040, 260, 150, { w: 7, r: 8 })
  for (const x of [1660, 1790]) d.oval(x, 1110, 36, 36, { w: 5 })
  d.arrow([[1880, 1110], [1960, 1110]], { w: 6, head: 22 })
  d.box(1520, 1030, 22, 170, { w: 6 })
  d.text('a steel plate', 1460, 1240, 24, { caps: false, ink: PENCIL })
  d.text('“The pumps are going to slide out, on rails.”', 1400, 1300, 28, { caps: false })
  d.text('“A stainless steel plate. A very thick plate.”', 1400, 1338, 28, { caps: false })

  // The corner columns: the shape he asked for was the overlap, not the rest.
  d.oval(2180, 1110, 70, 70, { w: 4, ink: PENCIL })
  d.oval(2250, 1110, 70, 70, { w: 4, ink: PENCIL })
  d.line([[2215, 1050], [2240, 1110], [2215, 1170], [2190, 1110], [2215, 1050]], { w: 7 })
  d.text('lens', 2215, 1220, 26, { align: 'center', caps: false })
  d.text('“I would like the columns', 2120, 990, 24, { caps: false })
  d.text('to be lens shaped.” Mon', 2120, 1022, 24, { caps: false })

  // Thursday: seven textures, and the flute wins.
  d.text('Thu: the flute wins', 1400, 1470, 38, { caps: false })
  const tiles = ['dots', 'grid', 'wave', 'flute', 'knurl', 'hex', 'plain']
  tiles.forEach((t, i) => {
    const x = 1440 + i * 120
    d.box(x, 1520, 96, 96, { w: 4.5, r: 4 })
    if (t === 'flute') {
      for (let k = 0; k < 6; k++) d.poly([[x + 10 + k * 15, 1530], [x + 10 + k * 15, 1606]], { w: 4 })
      d.oval(x + 48, 1568, 68, 68, { w: 5, ink: RED })
    } else if (t === 'dots') for (let k = 0; k < 9; k++) d.oval(x + 22 + (k % 3) * 26, 1544 + Math.floor(k / 3) * 26, 4, 4, { w: 4 })
    else if (t === 'grid') for (let k = 1; k < 4; k++) {
      d.poly([[x + k * 24, 1524], [x + k * 24, 1612]], { w: 3 })
      d.poly([[x + 4, 1520 + k * 24], [x + 92, 1520 + k * 24]], { w: 3 })
    }
    else if (t === 'wave') for (let k = 0; k < 4; k++) d.line([[x + 6, 1540 + k * 20], [x + 30, 1532 + k * 20], [x + 54, 1546 + k * 20], [x + 90, 1536 + k * 20]], { w: 3 })
    else if (t === 'knurl') for (let k = 0; k < 6; k++) d.poly([[x + 6 + k * 16, 1524], [x + 30 + k * 16, 1612]], { w: 3 })
    else if (t === 'hex') for (let k = 0; k < 4; k++) d.oval(x + 26 + (k % 2) * 44, 1546 + Math.floor(k / 2) * 44, 14, 14, { w: 3 })
  })
  d.text('“the most beautiful thing I’ve seen yet for an entirely', 1400, 1680, 26, { caps: false })
  d.text('flat surface from our printer.” – Thu 7:31 pm', 1400, 1714, 26, { caps: false })

  // All week: slow builds.
  d.text('“Why does anything take 22 minutes?” – Tue 9:55 am', 1400, 1830, 30, { caps: false })
  d.text('“53 minutes now” – 11:04 am', 1400, 1880, 30, { caps: false, ink: RED })
  d.text('“I’m asking you to “fix slow”.” – Fri 4:38 pm', 1400, 1940, 30, { caps: false })
})
