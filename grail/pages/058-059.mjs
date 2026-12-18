// Week 29: Saturday 19 to Friday 25 September 2026. Saturday Derek sprays parts orange and agents
// scan them on a turntable; Sunday a lever rebuilt from its scan works. A fake countertop takes
// six sends to get a first layer down. Tuesday the tee carrier, all tiny protrusions, is deleted
// and comes back as one plate on four springs; Thursday six walls keep it from exploding. Friday
// Derek trips over the printers' power cord. Derek's words are from that week's sessions.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { agent, printer } from '../kit/cast.mjs'

const ORANGE = '#e0782e'

// A rounded edge built from layers of height R / n, as a printer stacks it.
const steps = (cx, cy, R, n) => {
  const h = R / n,
    pts = [[cx + R, cy]]
  for (let k = 1; k <= n; k++) {
    const y = cy - k * h,
      x = cx + Math.sqrt(Math.max(0, R * R - (k * h) ** 2))
    pts.push([pts[pts.length - 1][0], y], [x, y])
  }
  return pts
}

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 29', 100, 215, 130)
  d.text('Sep 19 – 25', 104, 300, 54)

  // Saturday: spray it orange, spin it, scan it.
  d.text('Sat: spray it orange, then scan it', 100, 420, 40, { caps: false })
  d.box(150, 560, 60, 130, { w: 6, r: 10 })
  d.box(164, 536, 32, 24, { w: 5, r: 4 })
  for (const [x, y] of [[236, 540], [258, 556], [250, 576], [282, 548], [276, 590], [300, 570], [312, 606], [296, 622]]) d.oval(x, y, 4, 4, { w: 4, ink: ORANGE })
  const tee = [[340, 640], [500, 640], [500, 690], [440, 690], [440, 750], [400, 750], [400, 690], [340, 690]]
  d.wash(tee, ORANGE, 0.8)
  d.poly(tee, { w: 6 }, true)
  d.arc(420, 760, 150, 30, 0, 180, { w: 6 })
  d.arc(420, 760, 150, 30, 180, 236, { w: 6 })
  d.arc(420, 760, 150, 30, 304, 360, { w: 6 })
  d.poly([[270, 760], [270, 788]], { w: 6 })
  d.poly([[570, 760], [570, 788]], { w: 6 })
  d.arc(420, 788, 150, 30, 0, 180, { w: 6 })
  d.arc(420, 800, 190, 40, 60, 120, { w: 4 })
  d.box(690, 560, 120, 70, { w: 6, r: 10 })
  d.oval(690, 595, 18, 18, { w: 5 })
  d.poly([[750, 630], [716, 780]], { w: 5 })
  d.poly([[750, 630], [784, 780]], { w: 5 })
  d.poly([[750, 630], [750, 780]], { w: 5 })
  d.poly([[672, 595], [506, 645]], { w: 3, dash: [8, 8], ink: PENCIL })
  d.poly([[672, 595], [506, 740]], { w: 3, dash: [8, 8], ink: PENCIL })
  // What waits its turn.
  d.line([[880, 690], [960, 672], [1000, 668]], { w: 9 })
  d.oval(876, 692, 12, 12, { w: 5 })
  d.box(1030, 640, 50, 70, { w: 5, r: 4 })
  for (let k = 0; k < 4; k++) d.poly([[1034, 654 + k * 14], [1076, 654 + k * 14]], { w: 2.5 })
  d.oval(1140, 674, 34, 34, { w: 5 })
  d.poly([[1140, 674], [1158, 656]], { w: 3.5 })
  d.text('next: the lever, a valve, the meter,', 860, 760, 22, { caps: false, ink: PENCIL })
  d.text('the pumps, the tube ends', 860, 792, 22, { caps: false, ink: PENCIL })
  d.text('“We have a ton of objects to scan … and this is just the first.” – Sat 7:55 pm', 100, 890, 26, { caps: false })

  // Sunday: a lever rebuilt from its scan, and a code that reads from 2 feet.
  d.text('Sun: a lever drawn from its scan', 100, 1000, 40, { caps: false })
  const lever = [[150, 1080], [180, 1062], [360, 1068], [376, 1086], [360, 1104], [180, 1110]]
  d.poly(lever, { w: 5 }, true)
  d.poly([[190, 1066], [214, 1106], [238, 1066], [262, 1108], [286, 1067], [310, 1106], [334, 1068], [356, 1102]], { w: 2.5, op: 0.6 })
  d.oval(176, 1086, 16, 16, { w: 4 })
  d.arrow([[410, 1086], [480, 1086]], { w: 5, head: 16 })
  d.poly(lever.map(([x, y]) => [x + 370, y]), { w: 6 }, true)
  d.oval(546, 1086, 16, 16, { w: 5 })
  d.line([[770, 1090], [784, 1106], [812, 1070]], { w: 6 })
  d.text('“Yes. It works entirely. It functions.” – Sun 1:12 pm', 100, 1180, 28, { caps: false })
  d.text('“The QR code scans clean from 2 feet away, but gets spotty at 3 feet,', 100, 1236, 26, { caps: false })
  d.text('which is stellar performance” – Sun 8:50 pm', 100, 1272, 26, { caps: false })

  // Sunday night: a fake countertop, and six sends to get its first layer to stick.
  d.text('Sun night: six sends for one first layer', 100, 1380, 40, { caps: false })
  const kinds = ['clump', 'clump', 'new hotend', 'peels', 'brim', 'seasoning', 'it sticks']
  kinds.forEach((k, i) => {
    const cx = 190 + i * 150,
      bed = 1550
    d.poly([[cx - 62, bed], [cx + 62, bed]], { w: 5 })
    if (k === 'clump') {
      d.box(cx - 16, 1440, 32, 26, { w: 5, r: 4 })
      d.shape([[cx - 26, bed - 2], [cx - 22, 1508], [cx, 1478], [cx + 24, 1506], [cx + 28, bed - 2]], { w: 5 })
    } else if (k === 'new hotend') {
      d.box(cx - 18, 1446, 36, 44, { w: 5, r: 6 })
      d.box(cx - 26, 1490, 52, 22, { w: 5, r: 3 })
      d.poly([[cx - 8, 1512], [cx, 1528], [cx + 8, 1512]], { w: 4 })
    } else if (k === 'peels') d.line([[cx - 50, bed - 4], [cx + 16, bed - 4], [cx + 38, bed - 14], [cx + 50, bed - 36]], { w: 5 })
    else if (k === 'brim') {
      d.box(cx - 30, 1500, 60, 40, { w: 5 })
      d.box(cx - 46, 1486, 92, 62, { w: 3, dash: [6, 6], ink: PENCIL })
    } else if (k === 'seasoning') {
      d.poly([[cx - 50, bed - 4], [cx + 10, bed - 4]], { w: 5 })
      d.box(cx - 14, 1470, 10, 36, { w: 4 })
      d.box(cx + 4, 1470, 10, 36, { w: 4 })
    } else {
      d.poly([[cx - 52, bed - 5], [cx + 52, bed - 5]], { w: 7 })
      d.line([[cx - 16, 1500], [cx - 4, 1514], [cx + 20, 1480]], { w: 6 })
    }
    d.text(k, cx, 1600, 22, { align: 'center', caps: false })
  })
  d.text('“I wouldn’t believe it if I hadn’t seen it all myself. The seasoning worked.”', 100, 1670, 26, { caps: false })
  d.text('– Mon 2:47 am', 100, 1706, 22, { caps: false, ink: PENCIL })
  d.text('the countertop: 320 by 310 mm and 12 mm thick; it bowed, so the next one is 30', 100, 1752, 22, { caps: false, ink: PENCIL })

  // Tuesday: fine layers on the curves.
  d.text('Tue 5:51 pm: thinner layers on the curves', 100, 1840, 40, { caps: false })
  d.poly([[150, 2010], [330, 2010]], { w: 4 })
  d.poly(steps(160, 2010, 150, 6), { w: 5 })
  d.poly([[550, 2010], [730, 2010]], { w: 4 })
  d.poly(steps(560, 2010, 150, 18), { w: 4.5 })
  d.text('0.24 mm', 240, 2050, 22, { align: 'center', caps: false })
  d.text('0.08 mm', 640, 2050, 22, { align: 'center', caps: false })
  d.text('a third as tall; the first try', 800, 1930, 22, { caps: false, ink: PENCIL })
  d.text('had them only in the top 2.6 mm', 800, 1962, 22, { caps: false, ink: PENCIL })
  d.text('of the curve, so it was stopped', 800, 1994, 22, { caps: false, ink: PENCIL })

  // ---------------------------------------------------------------- right page
  // Tuesday: the tee carrier, all tiny protrusions, becomes one plate.
  d.text('Tue: the tee carrier, deleted', 1400, 215, 40, { caps: false })
  d.box(1440, 320, 290, 120, { w: 6 })
  for (let k = 0; k < 11; k++) d.box(1450 + k * 25, 300 + (k % 3) * 4, 9, 20 - (k % 3) * 4, { w: 3 })
  for (const [x, y] of [[1470, 350], [1530, 380], [1600, 352], [1660, 390], [1500, 410], [1640, 340]]) {
    d.box(x, y, 30, 22, { w: 3 })
    d.box(x + 8, y + 6, 12, 10, { w: 2.5 })
  }
  d.poly([[1420, 290], [1750, 460]], { w: 6, ink: RED })
  d.poly([[1420, 460], [1750, 290]], { w: 6, ink: RED })
  d.arrow([[1772, 380], [1832, 380]], { w: 5, head: 16 })
  d.box(1860, 360, 560, 76, { w: 7, r: 6 })
  for (const x of [1930, 2070, 2210, 2350]) {
    d.poly([[x - 30, 380], [x + 30, 380], [x + 30, 400], [x + 8, 400], [x + 8, 426], [x - 8, 426], [x - 8, 400], [x - 30, 400]], { w: 4 }, true)
    d.line([[x - 60, 360], [x - 70, 346], [x - 50, 334], [x - 70, 322], [x - 50, 310], [x - 60, 298]], { w: 3.5 })
  }
  d.text('one plate: 215 mm, 4 tees, 4 springs, 2 mm of travel', 2140, 486, 22, { align: 'center', caps: false, ink: PENCIL })
  d.text('“… unreachable cavities nested within unreachable cavities.” – Tue 6:23 pm', 1400, 560, 26, { caps: false })
  d.text('“No, it’s not next. We have serious problems.” – 7:39 pm', 1400, 600, 26, { caps: false })
  d.text('“It is CHEAPER to make large solid blocks than it is to do this', 1400, 656, 26, { caps: false })
  d.text('idiotic tiny geometry stuff anyways.” – Tue 2:27 pm', 1400, 692, 26, { caps: false })

  // Tuesday night: an agent's invention.
  agent(d, 1520, 840, 0.85, 'happy', {
    arms: [
      [[-30, 54], [-48, 80], [-52, 106]],
      [[30, 54], [64, 70], [90, 60]],
    ],
  })
  d.at(1520, 840, 0.85, 12, () => {
    d.box(96, -10, 96, 120, { w: 5, r: 6 })
    d.box(126, -18, 36, 14, { w: 4, r: 3 })
    d.text('QUEUE', 144, 20, 20, { align: 'center', rot: 0 })
    for (let k = 0; k < 4; k++) d.poly([[110, 44 + k * 18], [178, 44 + k * 18]], { w: 2.5 })
  })
  d.text('“There is no queue.', 1800, 830, 34, { caps: false })
  d.text('That is some agent’s', 1800, 876, 34, { caps: false })
  d.text('invention.” – Tue 8:40 pm', 1800, 922, 34, { caps: false })

  // Wednesday and Thursday: printing the plate.
  d.text('Wed–Thu: printing the plate', 1400, 1110, 40, { caps: false })
  const plates = [
    ['curled', 'curled'],
    ['fan off', 'exploded'],
    ['six walls', 'ok'],
  ]
  plates.forEach(([label, how], i) => {
    const x = 1430 + i * 360,
      y = 1200
    if (how === 'curled') {
      d.poly([[x, y], [x + 280, y], [x + 280, y + 46]], { w: 6 })
      d.line([[x, y], [x, y + 50], [x + 200, y + 52], [x + 250, y + 44], [x + 280, y + 46]], { w: 6 })
      d.arrow([[x + 262, y + 82], [x + 262, y + 56]], { w: 3.5, head: 10, ink: RED })
    } else {
      d.box(x, y, 280, 52, { w: 6, r: 4 })
      if (how === 'exploded') {
        const t = []
        for (let s = 0; s < 40; s++) t.push([x + 250 + 40 * Math.sin(s * 0.9) + 14 * Math.sin(s * 2.3), y + 10 + 30 * Math.cos(s * 0.7) - s * 0.6])
        d.line(t, { w: 3 })
      } else {
        for (let k = 1; k < 6; k++) d.poly([[x + 8, y + k * 8], [x + 272, y + k * 8]], { w: 2, op: 0.6 })
        d.line([[x + 300, y + 20], [x + 312, y + 34], [x + 336, y + 4]], { w: 6 })
      }
    }
    d.text(label, x + 140, 1310, 24, { align: 'center', caps: false })
  })
  d.text('“That turned out worse. Exploded basically.” – Thu 10:59 am', 1400, 1384, 26, { caps: false })
  d.text('“Well, I can see it worked. We have no spaghetti explosion.” – Thu 2:51 pm', 1400, 1424, 26, { caps: false })
  d.text('“Oh ... oh ... you didn’t put any holes in the enclosure front top', 1400, 1480, 26, { caps: false })
  d.text('for the springs?!” – Wed 1:24 am', 1400, 1516, 26, { caps: false })

  // Friday: a foot, a cord, two printers.
  d.text('Fri: the cord', 1400, 1640, 40, { caps: false })
  d.box(1430, 1760, 50, 74, { w: 5, r: 6 })
  d.poly([[1446, 1784], [1446, 1802]], { w: 4 })
  d.poly([[1464, 1784], [1464, 1802]], { w: 4 })
  // A foot mid-step, the cord caught over its toe.
  d.poly([[1600, 1726], [1596, 1812]], { w: 5 })
  d.poly([[1640, 1726], [1638, 1806]], { w: 5 })
  d.line([[1590, 1812, 'c'], [1592, 1840], [1600, 1852, 'c'], [1716, 1852, 'c'], [1724, 1840], [1700, 1826], [1660, 1818], [1640, 1806, 'c']], { w: 6 })
  d.poly([[1594, 1854], [1722, 1854]], { w: 8 })
  for (const x of [1656, 1676]) d.poly([[x, 1818], [x + 8, 1830]], { w: 3 })
  d.line([[1480, 1796], [1530, 1846], [1610, 1868], [1700, 1866], [1736, 1846], [1748, 1866], [1790, 1888]], { w: 5 })
  d.poly([[1572, 1756], [1540, 1750]], { w: 3, op: 0.6 })
  d.poly([[1568, 1784], [1534, 1782]], { w: 3, op: 0.6 })
  printer(d, 1880, 1900, 0.36)
  printer(d, 2060, 1900, 0.36)
  d.line([[1770, 1880], [1880, 1904], [2060, 1904]], { w: 4 })
  d.text('H2C picked up again', 2150, 1760, 22, { caps: false, ink: PENCIL })
  d.text('at layer 1170 of 1502', 2150, 1792, 22, { caps: false, ink: PENCIL })
  d.text('“What happened was I tripped on the power cord to both printers', 1400, 1980, 26, { caps: false })
  d.text('and unplugged both.” – Fri 1:25 pm', 1400, 2016, 26, { caps: false })
})
