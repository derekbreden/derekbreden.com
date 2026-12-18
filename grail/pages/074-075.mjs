// Week 37: Saturday 14 to Friday 20 November 2026. Saturday a faucet's base support comes off in
// one piece, and the faint oval on its back is traced to a wall printed slowly. The back top takes
// four starts on Mark1, its tiny support towers falling over. Sunday the screens get simpler.
// Tuesday night the funnel frame sits two layers proud until a relieved piece is just about
// perfect. Midweek Derek writes the rule: fewer edges beats thicker material. A pull-out faucet is
// studied, and a corbel is deleted from the rear corner. Derek's words are from that week's sessions.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { dot } from '../kit/cast.mjs'

const DARK = '#2a2622',
  LIGHT = '#ece6da',
  FLUID = '#4f7fb0',
  NOTE = '#e8d26a'

export default spread((d) => {
  // A support tree: a trunk, then branches up to a part.
  const tree = (x, y, h, w) => {
    d.poly([[x, y], [x, y - h * 0.6]], { w })
    d.poly([[x, y - h * 0.6], [x - 24, y - h]], { w: w * 0.8 })
    d.poly([[x, y - h * 0.6], [x + 24, y - h]], { w: w * 0.8 })
  }

  // ---------------------------------------------------------------- left page
  d.text('wk 37', 100, 215, 130)
  d.text('Nov 14 – 20', 104, 300, 54)
  d.text('“1. Fewer edges', 700, 150, 32, { caps: false })
  d.text('2. Thicker material', 700, 192, 32, { caps: false })
  d.text('(1) beats (2)”', 700, 234, 32, { caps: false })
  d.text('– Wed 4:33 pm', 700, 272, 22, { caps: false, ink: PENCIL })

  // Saturday: the faucet's base, its support whole, and an oval where the wall slowed down.
  d.text('Sat: the faucet base, and its oval', 100, 420, 40, { caps: false })
  d.box(140, 480, 260, 200, { w: 7, r: 24 })
  d.oval(270, 580, 44, 56, { w: 3, op: 0.5 })
  d.arc(560, 600, 80, 80, 180, 360, { w: 6 })
  for (const [v, a] of [[0, 180], [100, 270], [200, 360]]) {
    const t = (a * Math.PI) / 180
    d.poly([[560 + 68 * Math.cos(t), 600 + 68 * Math.sin(t)], [560 + 80 * Math.cos(t), 600 + 80 * Math.sin(t)]], { w: 4 })
  }
  d.arrow([[560, 600], [560 + 60 * Math.cos((194 * Math.PI) / 180), 600 + 60 * Math.sin((194 * Math.PI) / 180)]], { w: 5, head: 12, ink: RED })
  d.text('mm/s', 560, 640, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('15 here, up to 200 around it', 590, 676, 22, { align: 'center', caps: false, ink: PENCIL })
  tree(820, 690, 190, 9)
  d.poly([[770, 500], [870, 500]], { w: 5 })
  d.text('the support,', 940, 580, 22, { caps: false, ink: PENCIL })
  d.text('in one piece', 940, 610, 22, { caps: false, ink: PENCIL })
  d.text('“This circle on the back of the base of the sculpted faucet has been present', 100, 760, 24, { caps: false })
  d.text('since the earliest prints of it that we’ve done.” – Sat 12:37 pm', 100, 794, 24, { caps: false })
  d.text('“So on the faucet, the base support broke off beautifully.” – Sat 5:04 pm', 100, 846, 24, { caps: false })
  d.text('“I really do like the finish that we had before.” … “So seven layers total.” – 6:57 pm', 100, 898, 22, { caps: false, ink: PENCIL })

  // Saturday and Sunday: the back top, four starts on Mark1.
  d.text('Sat–Sun: the back top, four starts', 100, 1010, 40, { caps: false })
  ;['peeled', 'towers fell', 'cancelled', 'done'].forEach((how, i) => {
    const x = 120 + i * 260,
      y = 1080
    d.box(x, y, 220, 190, { w: 4, r: 6 })
    d.poly([[x + 16, y + 160], [x + 204, y + 160]], { w: 4 })
    if (how === 'peeled') d.line([[x + 30, y + 156], [x + 110, y + 156], [x + 150, y + 140], [x + 180, y + 110]], { w: 5 })
    if (how === 'towers fell') {
      for (const [dx, a] of [[40, 0], [80, 30], [120, -40], [160, 60]]) d.at(x + dx, y + 158, 1, a, () => d.poly([[0, 0], [0, -80]], { w: 2.5 }))
      d.line([[x + 30, y + 60], [x + 90, y + 70], [x + 150, y + 56], [x + 200, y + 66]], { w: 3, ink: '#c9b26a' })
    }
    if (how === 'cancelled') {
      d.poly([[x + 70, y + 60], [x + 150, y + 140]], { w: 6, ink: RED })
      d.poly([[x + 150, y + 60], [x + 70, y + 140]], { w: 6, ink: RED })
    }
    if (how === 'done') {
      d.box(x + 40, y + 70, 140, 88, { w: 6, r: 6 })
      for (const cx of [x + 60, x + 160]) d.poly([[cx - 16, y + 156], [cx, y + 120], [cx + 16, y + 156]], { w: 4 })
      d.line([[x + 150, y + 30], [x + 162, y + 44], [x + 188, y + 14]], { w: 6 })
    }
    d.text(how, x + 110, y + 230, 22, { align: 'center', caps: false, ink: PENCIL })
  })
  d.text('“We had a failure to adhere.” – Sat 8:47 pm', 100, 1380, 26, { caps: false })
  d.text('“we’ve got the impossibly tiny little circles building towers so tall.', 100, 1430, 26, { caps: false })
  d.text('It just doesn’t work.” – Sun 5:29 pm', 100, 1466, 26, { caps: false })
  d.text('the fix: no stem thinner than 2.5 mm rises more than about 2 mm; one shared trunk, 8 mm', 100, 1512, 20, { caps: false, ink: PENCIL })

  // Sunday: the screens show one thing at a time.
  d.text('Sun: one thing at a time', 100, 1620, 40, { caps: false })
  d.wash([[136, 1686], [424, 1686], [424, 1854], [136, 1854]], DARK, 0.88)
  d.box(130, 1680, 300, 180, { w: 6, r: 10 })
  d.text('On tap.', 280, 1782, 40, { align: 'center', caps: false, ink: LIGHT })
  dot(d, 620, 1770, 1.3, null)
  d.text('−', 596, 1792, 34, { align: 'center', caps: false })
  d.text('+', 644, 1792, 34, { align: 'center', caps: false })
  d.text('ratio', 620, 1752, 16, { align: 'center' })
  d.text('“the 3 part animation is too slow', 800, 1740, 26, { caps: false })
  d.text('on the real hardware”', 800, 1776, 26, { caps: false })
  d.text('– Sun 12:52 pm', 800, 1812, 22, { caps: false, ink: PENCIL })

  // ---------------------------------------------------------------- right page
  // Tuesday night: the funnel frame sits two layers proud, then just about perfect.
  d.text('Tue night: two layers proud', 1400, 215, 40, { caps: false })
  d.poly([[1440, 400], [1600, 400], [1600, 330], [1760, 330], [1760, 400], [1920, 400]], { w: 6 })
  d.box(1610, 300, 140, 40, { w: 5, r: 4 })
  d.poly([[1772, 330], [1772, 300]], { w: 3, ink: RED })
  d.text('two layers', 1790, 316, 20, { caps: false, ink: RED })
  d.arrow([[1960, 360], [2030, 360]], { w: 4, head: 12 })
  d.poly([[2060, 400], [2160, 400], [2160, 330], [2300, 330], [2300, 400], [2400, 400]], { w: 6 })
  d.box(2166, 330, 128, 40, { w: 5, r: 4 })
  d.line([[2330, 300], [2342, 314], [2368, 284]], { w: 6 })
  d.text('“I think it’s actually just about perfect.” – Tue 10:37 pm', 1400, 480, 26, { caps: false })
  d.text('and the alignment keys became flush triangle ribs, 3 mm tall to 1.5', 1400, 524, 22, { caps: false, ink: PENCIL })

  // Wednesday to Friday: a faucet head that pulls out, and a valve that keeps the fizz in.
  d.text('Wed–Fri: a faucet head that pulls out', 1400, 650, 40, { caps: false })
  d.tube([[1480, 960], [1480, 790], [1500, 744], [1550, 724], [1600, 736]], 40, { w: 6 })
  d.box(1440, 960, 90, 26, { w: 6, r: 6 })
  d.line([[1620, 740], [1680, 790], [1700, 860], [1760, 900]], { w: 5 })
  d.box(1760, 880, 120, 50, { w: 6, r: 14 })
  d.box(1800, 870, 30, 70, { w: 4, r: 4 })
  for (const [x, y, r] of [[1900, 930, 8], [1920, 970, 6], [1890, 1000, 9], [1930, 1020, 5], [1910, 1060, 7]]) d.oval(x, y, r, r, { w: 3, ink: FLUID })
  d.text('a valve in the head,', 1980, 880, 22, { caps: false, ink: PENCIL })
  d.text('one moving part', 1980, 910, 22, { caps: false, ink: PENCIL })
  d.text('“Fizzes and spurts out and goes flat, right?” – Wed 5:16 pm', 1400, 1100, 26, { caps: false })

  // Thursday and Friday: the rear corner, and a corbel nobody could explain.
  d.text('Thu–Fri: the rear corner', 1400, 1230, 40, { caps: false })
  d.poly([[1440, 1500], [1440, 1300], [1760, 1300], [1760, 1340], [1480, 1340], [1480, 1500]], { w: 6 }, true)
  d.poly([[1480, 1340], [1540, 1340], [1480, 1400]], { w: 5 }, true)
  d.poly([[1470, 1330], [1560, 1420]], { w: 5, ink: RED })
  d.poly([[1560, 1330], [1470, 1420]], { w: 5, ink: RED })
  for (const [x, y, a] of [[1600, 1380, -6], [1680, 1420, 8], [1560, 1460, -12]]) {
    d.at(x, y, 1, a, () => {
      d.wash([[0, 0], [70, 0], [70, 60], [0, 60]], NOTE, 0.8)
      d.box(0, 0, 70, 60, { w: 3 })
      for (let k = 0; k < 3; k++) d.poly([[10, 16 + k * 14], [60, 16 + k * 14]], { w: 2, op: 0.6 })
    })
  }
  d.text('“Delete that corbel - and then tell me why', 1820, 1340, 26, { caps: false })
  d.text('it was added - and then tell me why', 1820, 1376, 26, { caps: false })
  d.text('you kept it.” – Thu 9:38 pm', 1820, 1412, 26, { caps: false })
  d.text('“Fit is good.” – Fri 4:46 pm, the reprint', 1820, 1480, 26, { caps: false })
  d.text('the meter, the Pisco and the ASSE, in one corner', 1400, 1580, 22, { caps: false, ink: PENCIL })

  // The machine's first refrigerant charge, worked out.
  d.text('and on paper: the first R600a fill, 16.0 g', 1400, 1700, 30, { caps: false })
  d.box(1480, 1760, 70, 110, { w: 5, r: 18 })
  d.box(1500, 1736, 30, 24, { w: 4, r: 4 })
  d.poly([[1530, 1746], [1560, 1746]], { w: 4 })
  d.text('R600a', 1515, 1830, 16, { align: 'center', caps: false })
  d.line([[1560, 1746], [1640, 1760], [1700, 1800], [1720, 1800]], { w: 4 })
  d.box(1720, 1760, 140, 80, { w: 5, r: 8 })
  d.text('16.0 g', 1790, 1812, 26, { align: 'center', caps: false })
  d.text('17.0 g if needed', 1900, 1812, 22, { caps: false, ink: PENCIL })
})
