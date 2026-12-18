// Week 9: Saturday 2 to Friday 8 May 2026. Saturday after 1 am Derek argues for hard printed
// reservoirs, and between 3:32 and 4:12 am opens five fresh Codex copies of his "hardware
// engineer friend". The faucet prints overnight (attempt 5). Monday the right hotend breaks; a
// second H2C is ordered at 9:55 pm; attempt 6 changes every setting at once; vessel testing moves
// from air to water. Friday the tapping starts: forty holes to cut. Derek's words are from his
// Codex sessions and the Taskmaster chat that week.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { agent, printer } from '../kit/cast.mjs'

const SYRUP = '#d9a62e',
  WATER = '#9fb8c4'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 9', 100, 215, 130)
  d.text('May 2 – 8', 104, 300, 54)

  // Saturday 3:32–4:12 am: five fresh copies of the same friend.
  d.text('Sat 3:32–4:12 am: five fresh friends', 100, 430, 40, { caps: false })
  for (let i = 0; i < 5; i++) agent(d, 170 + i * 180, 630, 0.62, i === 4 ? 'happy' : 'calm')
  d.text('3:32 am', 170, 790, 26, { align: 'center', caps: false, ink: PENCIL })
  d.text('4:12 am', 890, 790, 26, { align: 'center', caps: false, ink: PENCIL })
  d.balloon(800, 462, 420, 84, 905, 578, { w: 5 })
  d.text('The faucet is the product.', 1010, 516, 30, { align: 'center', caps: false })
  d.text('– the friend, 4:18 am', 950, 680, 24, { caps: false, ink: PENCIL })

  // Saturday 1:29 am: hard reservoirs instead of bags.
  d.text('Sat 1:29 am: hard reservoirs?', 100, 840, 40, { caps: false })
  d.wash([[170, 1000], [330, 990], [350, 1100], [320, 1160], [190, 1170], [150, 1080]], SYRUP, 0.4)
  d.shape([[170, 940], [260, 920], [330, 950], [350, 1060], [330, 1150], [250, 1180], [170, 1160], [140, 1060]], { w: 6 })
  d.box(230, 892, 40, 30, { w: 5, r: 5 })
  d.text('a bag', 250, 1230, 28, { align: 'center', caps: false })
  d.arrow([[400, 1060], [480, 1060]], { w: 6, head: 22 })
  d.wash([[540, 980], [780, 980], [780, 1170], [540, 1170]], SYRUP, 0.4)
  d.box(530, 900, 260, 280, { w: 8, r: 10 })
  d.line([[536, 980], [600, 974], [700, 986], [784, 978]], { w: 3.5, ink: PENCIL })
  d.oval(660, 1180, 10, 10, { w: 5 })
  d.box(636, 1190, 48, 24, { w: 4, r: 4 })
  for (let x = 642; x < 684; x += 8) d.poly([[x, 1192], [x, 1212]], { w: 2.5 })
  d.text('printed, 1.063 L', 660, 1250, 28, { align: 'center', caps: false })
  d.text('“With a small hole and a micro', 820, 940, 30, { caps: false })
  d.text('filter to allow fluid to be', 820, 978, 30, { caps: false })
  d.text('sucked out.”', 820, 1016, 30, { caps: false })
  d.text('“The traditional notion of', 820, 1080, 30, { caps: false })
  d.text('“FDM can’t do water tight” is', 820, 1118, 30, { caps: false })
  d.text('woefully out of sync with the', 820, 1156, 30, { caps: false })
  d.text('current reality”', 820, 1194, 30, { caps: false })

  // Saturday night to Sunday morning: attempt 5 of the faucet, overnight.
  d.text('Sat 11:45 pm: attempt 5, overnight', 100, 1360, 40, { caps: false })
  d.line([[120, 1460], [1180, 1462]], { w: 6 })
  for (const [x, t, note, ink] of [
    [120, '11:45 pm', 'start', undefined],
    [360, '', 'layer 33: clean', undefined],
    [720, '', 'layer 40: dryer on', undefined],
    [1180, '11:25 am', 'air gaps', RED],
  ]) {
    d.poly([[x, 1440], [x, 1482]], { w: 6 })
    if (t) d.text(t, x, 1430, 26, { align: x > 600 ? 'right' : 'left', caps: false, ink: PENCIL })
    d.text(note, x, 1530, 28, { align: x > 900 ? 'right' : x > 200 ? 'center' : 'left', caps: false, ink })
  }
  // The prime tower and the strings it pulled.
  d.box(200, 1640, 120, 360, { w: 7 })
  for (let y = 1660; y < 2000; y += 26) d.poly([[200, y], [320, y]], { w: 2.5, ink: PENCIL })
  d.tube([[640, 2000], [640, 1760], [660, 1700], [720, 1676], [780, 1700], [790, 1760]], 60, { w: 6 })
  for (const [y0, y1] of [
    [1700, 1730],
    [1760, 1740],
    [1820, 1850],
    [1880, 1870],
  ])
    d.line([[320, y0], [450, (y0 + y1) / 2 + 30], [610, y1]], { w: 2.5 })
  d.text('strings, above layer 10', 360, 2040, 28, { caps: false, ink: PENCIL })

  // ---------------------------------------------------------------- right page
  // Monday: a bad day, and a second printer.
  d.text('Mon: a bad day', 1400, 215, 44, { caps: false })
  printer(d, 1560, 640, 0.55, { head: 40 })
  d.poly([[1554, 470], [1604, 500]], { w: 9, ink: '#e8dcc0' })
  d.box(1560, 472, 48, 22, { w: 5, r: 6, ink: RED })
  d.line([[1566, 470], [1540, 520], [1556, 560], [1530, 600]], { w: 4, ink: RED })
  d.text('a pincer snapped', 1460, 700, 28, { caps: false, ink: RED })
  d.box(1780, 420, 240, 220, { w: 7 })
  for (const y of [470, 530, 590]) d.line([[1780, y], [2020, y + 2]], { w: 3.5, ink: PENCIL })
  d.text('#2', 1900, 560, 60, { align: 'center' })
  d.text('Mon 9:55 pm', 1780, 700, 28, { caps: false, ink: PENCIL })
  d.text('“We had a bad day, and', 2070, 420, 32, { caps: false })
  d.text('broke some parts on', 2070, 460, 32, { caps: false })
  d.text('the H2C” … “I’ve', 2070, 500, 32, { caps: false })
  d.text('ordered a second', 2070, 540, 32, { caps: false })
  d.text('H2C.”', 2070, 580, 32, { caps: false })

  // Monday: attempt 6, with every setting changed at once.
  d.text('Mon: attempt 6, every dial at once', 1400, 820, 40, { caps: false })
  const dials = ['280 °C', '0.12 mm', 'fan 0 %', '100 mm/s', '45°', 'dried 12 h']
  dials.forEach((t, i) => {
    const x = 1470 + i * 190,
      y = 940
    d.oval(x, y, 56, 56, { w: 6 })
    for (let k = 0; k <= 6; k++) {
      const a = ((135 + k * 45) * Math.PI) / 180
      d.poly([[x + 62 * Math.cos(a), y + 62 * Math.sin(a)], [x + 72 * Math.cos(a), y + 72 * Math.sin(a)]], { w: 3 })
    }
    const a = ((135 + ((i * 53) % 270)) * Math.PI) / 180
    d.poly([[x, y], [x + 46 * Math.cos(a), y + 46 * Math.sin(a)]], { w: 7 })
    d.text(t, x, y + 112, 26, { align: 'center', caps: false })
  })

  // Monday: test the vessels with water, not air. Same pressure, a fraction of the energy.
  d.text('Mon: test with water, not air', 1400, 1200, 40, { caps: false })
  for (const [x, label, j, fill] of [
    [1480, 'air', 200, null],
    [1820, 'water', 1, WATER],
  ]) {
    if (fill) d.wash([[x - 60, 1290], [x + 60, 1290], [x + 60, 1440], [x - 60, 1440]], fill, 0.5)
    d.box(x - 64, 1270, 128, 176, { w: 7, r: 18 })
    d.text(label, x, 1500, 30, { align: 'center', caps: false })
    d.box(x + 90, 1446 - (j / 200) * 170, 40, Math.max(4, (j / 200) * 170), { w: 5 })
    d.text(`${j} J`, x + 110, 1500, 28, { align: 'center' })
  }
  d.hatch([[1570, 1276], [1610, 1276], [1610, 1446], [1570, 1446]], { angle: 60, gap: 12, w: 3 })
  d.text('at 150 psi', 2010, 1300, 30, { caps: false, ink: PENCIL })
  d.text('“Oh, hydro is for safety', 2010, 1380, 32, { caps: false })
  d.text('for me as I am testing?”', 2010, 1420, 32, { caps: false })

  // Friday: one hole tapped, of forty.
  d.text('Fri: one hole of forty', 1400, 1600, 40, { caps: false })
  for (let r = 0; r < 4; r++)
    for (let c = 0; c < 10; c++) {
      const x = 1440 + c * 60,
        y = 1680 + r * 60
      d.oval(x, y, 18, 18, { w: 4.5, op: r + c ? 0.6 : 1 })
      if (!(r + c)) {
        d.arc(x, y, 26, 26, 20, 320, { w: 4 })
        d.line([[x + 34, y - 4], [x + 44, y + 10], [x + 64, y - 22]], { w: 6, ink: RED })
      }
    }
  d.text('2 ports × 2 plates', 2060, 1700, 30, { caps: false })
  d.text('× 10 vessels', 2060, 1740, 30, { caps: false })
  d.text('“play with the toys I’ve got before buying new', 1400, 1960, 30, { caps: false })
  d.text('toys” … “this makes me happy even if nobody', 1400, 1998, 30, { caps: false })
  d.text('ever buys one” – Mon 1:44 pm', 1400, 2036, 30, { caps: false })
})
