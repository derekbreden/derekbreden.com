// Week 2: Saturday 14 to Friday 20 March 2026. Three boards and a phone learn to talk: a logo
// goes from the phone over Bluetooth to the knob screen, down a wire to the ESP32, and on to the
// round screen. The link under them is rebuilt again and again; on Friday at 11:09 pm five
// commits are reverted at once, and at 11:55 pm the TinyProto move starts over.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { phone, knob, esp, dot, logo, arm, leg, face, glass } from '../kit/cast.mjs'

const SYRUP = '#d9a62e'

export default spread((d) => {
  // ---------------------------------------------------------------- left page: the relay
  d.text('wk 2', 100, 215, 130)
  d.text('Mar 14 – 20', 104, 300, 54)

  phone(d, 190, 720, 1, 'happy')
  arm(d, [[250, 700], [286, 676], [302, 640]])
  logo(d, 304, 598, 0.95)
  for (const r of [52, 76, 100]) d.arc(318, 700, r, r * 1.15, -32, 32, { w: 4.5 })

  knob(d, 528, 690, 1, 'happy')
  leg(d, [[506, 778], [502, 806], [498, 836]])
  leg(d, [[550, 778], [554, 806], [558, 836]])
  arm(d, [[606, 700], [640, 672], [664, 690]])

  d.line([[620, 760], [660, 790], [700, 770], [730, 752]], { w: 5 })
  esp(d, 850, 740, 1, 'happy')
  d.line([[960, 724], [996, 694], [1036, 712], [1066, 700]], { w: 5 })

  dot(d, 1130, 692, 1, null)
  d.line([[1104, 704], [1102, 688], [1114, 678], [1128, 680], [1124, 696], [1114, 694]], { w: 5 })
  d.line([[1140, 670], [1156, 690], [1146, 708]], { w: 5 })
  arm(d, [[1078, 712], [1050, 668], [1046, 626]])
  arm(d, [[1182, 712], [1208, 668], [1212, 626]])
  leg(d, [[1112, 748], [1108, 776], [1104, 806]])
  leg(d, [[1148, 748], [1152, 776], [1156, 806]])

  d.line([[330, 556], [560, 476], [860, 480], [1092, 588]], { w: 5, dash: [26, 18] })
  d.arrow([[1078, 578], [1100, 594]], { w: 5, head: 26 })

  d.text('phone', 190, 900, 36, { align: 'center', caps: false })
  d.text('Bluetooth', 372, 800, 30, { align: 'center', caps: false })
  d.text('knob screen', 528, 900, 36, { align: 'center', caps: false })
  d.text('ESP32', 850, 900, 36, { align: 'center' })
  d.text('round screen', 1130, 900, 36, { align: 'center', caps: false })
  d.text('a flavor’s logo, squeezed to 64 colors:', 110, 1010, 40, { caps: false })
  d.text('100 KB down to 7–18 KB', 110, 1066, 40, { caps: false })

  // Round and round: the link between the boards, rebuilt all week.
  const cx = 600,
    cy = 1600,
    R = 290
  // The stand is behind the wheel: only where it leaves the rim is it seen.
  d.line([[cx - 127, cy + 261], [cx - 190, 1986]], { w: 7 })
  d.line([[cx + 127, cy + 261], [cx + 190, 1986]], { w: 7 })
  d.line([[200, 1988], [650, 1990], [930, 1987]], { w: 5 })
  d.oval(cx, cy, R, R, { w: 8 })
  d.oval(cx, cy, R - 22, R - 22, { w: 5 })
  for (let i = 0; i < 10; i++) {
    const a = (i / 10) * Math.PI * 2 + 0.2
    d.poly([[cx + 22 * Math.cos(a), cy + 22 * Math.sin(a)], [cx + (R - 22) * Math.cos(a), cy + (R - 22) * Math.sin(a)]], { w: 3.5, ink: PENCIL })
  }
  d.oval(cx, cy, 22, 22, { w: 7 })
  esp(d, cx + 10, cy + R - 22 - 116, 0.9, 'worried', { run: 1 })
  for (const [y, x0] of [
    [1730, 380],
    [1770, 366],
    [1810, 384],
  ])
    d.poly([[x0, y], [x0 + 56, y]], { w: 4 })
  d.shape([[658, 1690], [664, 1710], [658, 1720], [652, 1710]], { w: 4 })
  d.shape([[690, 1676], [695, 1692], [690, 1700], [685, 1692]], { w: 4 })

  const stops = [
    ['SerialTransfer', 205, 'right'],
    ['L2CAP', 240, 'right'],
    ['UartLink', 272, 'center'],
    ['GATT again', 305, 'left'],
    ['TinyProto', 340, 'left'],
  ]
  for (const [name, a, align] of stops) {
    const t = (a * Math.PI) / 180,
      at = (r) => [cx + r * Math.cos(t), cy + r * Math.sin(t)]
    d.poly([at(R - 6), at(R + 16)], { w: 5 })
    const [x, y] = at(R + 34)
    d.text(name, x, y + (a === 272 ? -4 : 14), 36, { align, caps: false })
  }
  const turn = []
  for (let a = 128; a <= 166; a += 3) turn.push([cx + (R + 34) * Math.cos((a * Math.PI) / 180), cy + (R + 34) * Math.sin((a * Math.PI) / 180)])
  d.arrow(turn, { w: 5, head: 26 })

  d.text('Fri 11:09 pm', 960, 1660, 38, { caps: false })
  d.text('revert ×5', 960, 1730, 52, { caps: false, ink: RED })
  d.text('11:55 pm', 960, 1830, 38, { caps: false })
  d.text('again.', 960, 1890, 52, { caps: false })

  // ---------------------------------------------------------------- right page: what it keeps
  // The app's usage screen: a pie per flavor, servings by the hour, the last 30 days.
  d.box(1400, 160, 330, 650, { w: 8, r: 46 })
  d.poly([[1532, 196], [1598, 196]], { w: 6 })
  d.box(1422, 222, 286, 548, { w: 4, r: 16 })
  d.oval(1565, 340, 72, 72, { w: 6 })
  d.poly([[1565, 268], [1565, 340], [1622, 384]], { w: 5 })
  d.hatch([[1565, 272], [1600, 280], [1626, 300], [1636, 330], [1630, 372], [1565, 340]], { angle: 30, gap: 14, w: 3.5 })
  d.poly([[1450, 470], [1450, 650, 'c'], [1690, 650]], { w: 5 })
  const bars = [0.2, 0.15, 0.35, 0.8, 0.55, 0.3, 0.6, 0.95, 0.4]
  bars.forEach((h, i) => d.box(1464 + i * 24, 650 - h * 160, 16, h * 160, { w: 4 }))
  for (let i = 0; i < 18; i++) d.poly([[1452 + i * 13, 742], [1452 + i * 13, 742 - (8 + ((i * 37) % 23) * 1.4)]], { w: 4 })

  d.text('serving size', 1830, 240, 44, { caps: false })
  for (const [x, h, oz] of [
    [1890, 150, '12'],
    [2110, 175, '16'],
    [2360, 200, '20 oz'],
  ]) {
    glass(d, x, 560, h, { wash: SYRUP, washOp: 0.4 })
    d.text(oz, x, 632, 38, { align: 'center', caps: false })
  }
  d.text('the app counts servings,', 1790, 760, 40, { caps: false })
  d.text('by the hour', 1790, 812, 40, { caps: false })
  d.arrow([[1786, 786], [1740, 690], [1700, 640]], { w: 5, head: 24 })

  // After a reboot the ESP32 has lost the hour; from Wednesday a clock module keeps it.
  esp(d, 1660, 1236, 0.95, 'dizzy')
  for (const [x, y] of [
    [1590, 1112],
    [1720, 1104],
  ]) {
    d.poly([[x - 10, y], [x + 10, y]], { w: 4 })
    d.poly([[x, y - 10], [x, y + 10]], { w: 4 })
  }
  d.balloon(1420, 940, 470, 120, 1640, 1120, { w: 5 })
  d.text('what hour is it?', 1655, 1012, 42, { align: 'center', caps: false })

  d.box(2090, 1150, 270, 150, { w: 7, r: 10 })
  d.oval(2266, 1225, 56, 56, { w: 6 })
  d.text('+', 2266, 1244, 46, { align: 'center' })
  face(d, 2160, 1222, 0.9, 'calm')
  leg(d, [[2150, 1300], [2146, 1330], [2142, 1360]])
  leg(d, [[2300, 1300], [2304, 1330], [2308, 1360]])
  arm(d, [[2360, 1190], [2400, 1150], [2412, 1110]])
  d.oval(2412, 1064, 42, 42, { w: 6 })
  d.poly([[2412, 1064], [2412, 1036]], { w: 4.5 })
  d.poly([[2412, 1064], [2432, 1072]], { w: 4.5 })
  d.balloon(2000, 950, 330, 110, 2150, 1140, { w: 5 })
  d.text('I kept count.', 2165, 1018, 42, { align: 'center', caps: false })
  d.text('Wed: a clock module, so the', 1420, 1440, 38, { caps: false })
  d.text('hour survives a reboot', 1420, 1492, 38, { caps: false })

  // The clean cycle: fill the bag with tap water, flush it out the faucet, round after round.
  d.text('clean cycle', 1400, 1582, 50)
  d.tube([[1400, 1700], [1470, 1700], [1490, 1710], [1498, 1736]], 24, { w: 6, ends: true })
  d.poly([[1452, 1688], [1452, 1660]], { w: 7 })
  d.poly([[1426, 1656], [1478, 1656]], { w: 8 })
  for (const y of [1760, 1790]) d.shape([[1498, y - 10], [1504, y + 4], [1498, y + 9], [1492, y + 4]], { w: 3.5 })
  d.text('tap', 1404, 1640, 34, { caps: false })
  d.arrow([[1540, 1770], [1590, 1786], [1640, 1790]], { w: 5, head: 22 })
  d.text('fill', 1560, 1752, 36, { caps: false })
  const bag = [[1690, 1720], [1660, 1756], [1654, 1810], [1676, 1856], [1720, 1866], [1764, 1852], [1782, 1806], [1772, 1752], [1744, 1720]]
  d.wash([[1662, 1790], [1778, 1790], [1770, 1850], [1720, 1862], [1676, 1850]], '#9fb8c4', 0.45)
  d.line(bag, { w: 6 })
  d.box(1700, 1690, 36, 30, { w: 5, r: 4 })
  d.arrow([[1800, 1800], [1850, 1800]], { w: 5, head: 20 })
  d.oval(1930, 1800, 56, 56, { w: 6 })
  for (const a of [30, 150, 270]) {
    const t = (a * Math.PI) / 180
    d.oval(1930 + 30 * Math.cos(t), 1800 + 30 * Math.sin(t), 10, 10, { w: 4 })
  }
  d.arrow([[2000, 1790], [2070, 1770], [2160, 1780]], { w: 5, head: 22 })
  d.text('flush', 2020, 1740, 36, { caps: false })
  d.tube([[2180, 1800], [2180, 1700], [2190, 1664], [2218, 1650], [2244, 1666], [2252, 1700], [2252, 1740]], 22, { w: 5, ends: true, fill: '#1d1814' })
  for (const [x, y] of [
    [2252, 1780],
    [2248, 1826],
    [2256, 1868],
  ])
    d.shape([[x, y - 12], [x + 7, y + 4], [x, y + 10], [x - 7, y + 4]], { w: 4 })
  const back = []
  for (let a = 20; a <= 160; a += 6) back.push([1840 + 420 * Math.cos((a * Math.PI) / 180), 1900 + 60 * Math.sin((a * Math.PI) / 180)])
  d.arrow(back, { w: 4.5, head: 22, dash: [22, 16] })
  d.text('round after round', 1700, 2030, 38, { caps: false })
})
