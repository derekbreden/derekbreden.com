// Software philosophy — drawn from Derek's Apple Note of December 22, 2026 (12:14 AM):
// starting with one user's needs, overlapping with others into an art of compromise,
// drawing a line around what this platform serves (leaving narrower/taller and
// broader/shallower shapes to others), making room for all shapes and overlap, and
// occasionally building a new tower on a broad base or a catwalk between two towers
// for an interesting user. "It is all about user needs."
import { spread, INK, RED, PENCIL } from '../kit/sheet.mjs'

const AMBER = '#d9a62e'
const BLUE = '#9fb8c4'
const SAGE = '#94ad8c'
const CLAY = '#c97b68'

export default spread((d) => {
  // Simple notebook stick figure whose feet rest on y.
  // pose: 'stand' | 'reach' | 'wave' | 'wide'
  const person = (x, y, s = 1, o = {}) => {
    const ink = o.ink ?? INK
    const w = (o.w ?? 6.2) * Math.pow(s, 0.35)
    const headR = 17 * s
    const headY = y - 92 * s
    const neckY = headY + headR
    const hipY = y - 38 * s
    const shY = neckY + 13 * s

    d.oval(x, headY, headR, headR * 1.04, { w, ink, loose: 0.5 })
    d.line([[x, neckY], [x + (o.lean ?? 0) * 5 * s, (neckY + hipY) / 2], [x, hipY]], { w, ink })
    // Legs
    d.line([[x, hipY], [x - 12 * s, y - 16 * s], [x - 16 * s, y]], { w, ink })
    d.line([[x, hipY], [x + 12 * s, y - 16 * s], [x + 16 * s, y]], { w, ink })
    // Arms
    if (o.pose === 'reach') {
      d.line([[x, shY], [x - 18 * s, shY - 12 * s], [x - 24 * s, headY - 18 * s]], { w: w * 0.9, ink })
      d.line([[x, shY], [x + 18 * s, shY - 12 * s], [x + 24 * s, headY - 18 * s]], { w: w * 0.9, ink })
    } else if (o.pose === 'wave') {
      d.line([[x, shY], [x - 20 * s, shY + 14 * s], [x - 24 * s, hipY]], { w: w * 0.9, ink })
      d.line([[x, shY], [x + 22 * s, shY - 8 * s], [x + 30 * s, headY - 12 * s]], { w: w * 0.9, ink })
    } else if (o.pose === 'wide') {
      d.line([[x, shY], [x - 26 * s, shY - 4 * s], [x - 46 * s, shY - 10 * s]], { w: w * 0.9, ink })
      d.line([[x, shY], [x + 26 * s, shY - 4 * s], [x + 46 * s, shY - 10 * s]], { w: w * 0.9, ink })
    } else {
      d.line([[x, shY], [x - 18 * s, shY + 14 * s], [x - 22 * s, hipY + 2 * s]], { w: w * 0.9, ink })
      d.line([[x, shY], [x + 18 * s, shY + 14 * s], [x + 22 * s, hipY + 2 * s]], { w: w * 0.9, ink })
    }
  }

  // Small starburst ticks around an "interesting user" or highlighted need.
  const spark = (x, y, r0, r1, ink = RED) => {
    for (const deg of [-148, -112, -68, -32, 18, 162]) {
      const a = (deg * Math.PI) / 180
      d.poly(
        [
          [x + r0 * Math.cos(a), y + r0 * Math.sin(a)],
          [x + r1 * Math.cos(a), y + r1 * Math.sin(a)],
        ],
        { w: 4.5, ink },
      )
    }
  }

  // Conflict mark: two short opposing red arrows inside an overlap.
  const clash = (x, y, span = 38) => {
    d.arrow([[x - 4, y], [x - span, y]], { w: 5, head: 15, ink: RED })
    d.arrow([[x + 4, y], [x + span, y]], { w: 5, head: 15, ink: RED })
  }

  // Light hand-drawn window dashes on tall towers so they read as structures at a glance.
  const windows = (x0, y0, x1, y1, cols, rows, o = {}) => {
    const padX = (x1 - x0) * 0.24
    const padY = 40
    const usableW = x1 - x0 - padX * 2
    const usableH = y1 - y0 - padY * 2
    if (usableW <= 0 || usableH <= 0) return
    for (let r = 0; r < rows; r++) {
      const wy = y0 + padY + (rows === 1 ? usableH / 2 : (r * usableH) / (rows - 1))
      for (let c = 0; c < cols; c++) {
        const wx = x0 + padX + (cols === 1 ? usableW / 2 : (c * usableW) / (cols - 1))
        d.poly([[wx - 8, wy], [wx + 8, wy]], { w: o.w ?? 3.5, ink: o.ink ?? INK, op: o.op ?? 0.5 })
      }
    }
  }

  // =========================================================================
  // LEFT PAGE (102): One user -> Overlap & compromise -> Drawing the line
  // =========================================================================

  // Title & date
  d.text('SOFTWARE PHILOSOPHY', 96, 188, 74)
  d.text('Dec 22, 2026', 100, 254, 38, { caps: false, ink: PENCIL })

  // ------------------------------------------------------- Beat 1: Start & grow
  // Step A: one user, one need, one snug shape
  const g1 = 688
  d.line([[110, g1], [270, g1 + 2], [435, g1 - 1]], { w: 5, ink: PENCIL })
  const dome1 = [
    [168, g1],
    [166, 505],
    [194, 424],
    [272, 400],
    [350, 424],
    [378, 505],
    [376, g1],
  ]
  d.wash(dome1, AMBER, 0.3)
  d.line([[168, g1, 'c'], [166, 505], [194, 424], [272, 400], [350, 424], [378, 505], [376, g1, 'c']], { w: 7 })
  // User's need bubble floating clearly above head
  d.oval(272, 492, 56, 36, { w: 4, dash: [14, 11], ink: PENCIL })
  person(272, g1 - 2, 0.88, { pose: 'stand' })
  d.text('start with a user', 272, 748, 34, { align: 'center', caps: false })
  d.text('& their needs', 272, 790, 32, { align: 'center', caps: false, ink: PENCIL })

  // Progression arrow
  d.arrow([[420, 562], [476, 554], [526, 560]], { w: 6, head: 24 })

  // Step B: others with overlap -> conflicts -> art of compromise
  d.line([[555, g1], [890, g1 - 2], [1220, g1 + 1]], { w: 5, ink: PENCIL })

  const plat2 = [
    [586, g1],
    [584, 480],
    [658, 452],
    [740, 452],
    [784, 386],
    [986, 386],
    [1028, 462],
    [1176, 474],
    [1186, g1],
  ]
  d.wash(plat2, AMBER, 0.3)
  // Expanded compromise outline
  d.line(
    [
      [586, g1, 'c'],
      [584, 484, 'c'],
      [660, 456],
      [740, 456, 'c'],
      [784, 388, 'c'],
      [988, 388, 'c'],
      [1030, 464, 'c'],
      [1176, 476, 'c'],
      [1186, g1, 'c'],
    ],
    { w: 7.5 },
  )

  // Overlapping need ovals cleanly above the 4 users' heads
  d.oval(692, 514, 66, 38, { w: 3.8, dash: [12, 10], ink: PENCIL })
  d.oval(822, 464, 74, 48, { w: 3.8, dash: [12, 10], ink: PENCIL })
  d.oval(948, 462, 72, 46, { w: 3.8, dash: [12, 10], ink: PENCIL })
  d.oval(1086, 524, 64, 36, { w: 3.8, dash: [12, 10], ink: PENCIL })

  // Conflicts inside the central overlap
  clash(886, 464, 38)
  d.text('conflicts', 886, 342, 32, { align: 'center', caps: false, ink: RED })
  d.arrow([[886, 356], [886, 420]], { w: 4.5, head: 16, ink: RED })

  // 4 users standing inside (feet on g1, tops ~600, safely below need ovals)
  person(692, g1 - 2, 0.78)
  person(822, g1 - 2, 0.78)
  person(954, g1 - 2, 0.78)
  person(1086, g1 - 2, 0.78)

  d.text('others with overlap', 888, 748, 34, { align: 'center', caps: false })
  d.text('art of compromise', 888, 792, 34, { align: 'center', caps: false, ink: PENCIL })

  // Light section separator across page 102
  d.line([[96, 868], [650, 865], [1204, 869]], { w: 3.5, ink: PENCIL, op: 0.45 })

  // ------------------------------------------------------- Beat 2: Draw a line
  d.text('draw a line', 98, 954, 48, { caps: false, ink: RED })
  d.text('excluding some needs', 410, 954, 36, { caps: false, ink: PENCIL })

  // Ground line for the height-vs-distance landscape
  const g2 = 1790
  d.line([[148, g2], [685, g2 + 2], [1222, g2 - 1]], { w: 6, ink: INK })

  // Quiet pencil axis hints: vertical = height of need, horizontal = distance from us
  d.arrow([[148, g2 - 22], [148, 1410], [148, 1034]], { w: 4, head: 18, ink: PENCIL, op: 0.8 })
  d.text('height', 166, 1058, 28, { caps: false, ink: PENCIL })
  d.text('of need', 166, 1092, 28, { caps: false, ink: PENCIL })

  d.arrow([[166, 1928], [685, 1928], [1196, 1928]], { w: 4, head: 18, ink: PENCIL, op: 0.8 })
  d.text('distance from us', 680, 1982, 30, { align: 'center', caps: false, ink: PENCIL })

  // 1) Tall/narrow platform rising past our roof to reach a high excluded need
  const tallL = 304,
    tallR = 464,
    tallTop = 1046
  d.wash([[tallL, tallTop], [tallR, tallTop], [tallR, g2], [tallL, g2]], BLUE, 0.32)
  d.poly([[tallL, g2], [tallL, tallTop], [tallR, tallTop], [tallR, g2]], { w: 6.5 })
  windows(tallL, tallTop + 120, tallR, 1425, 2, 3, { op: 0.38 })
  // High excluded need at the top of the narrow tower, tethered to reaching user below
  d.line([[384, g2 - 102], [384, 1170]], { w: 3.8, dash: [10, 10], ink: PENCIL })
  d.oval(384, 1126, 44, 34, { w: 5, dash: [10, 8], ink: INK })
  person(384, g2 - 2, 0.78, { pose: 'reach' })

  // Label for narrower / taller
  d.text('narrower /', 532, 1110, 38, { caps: false })
  d.text('taller', 532, 1154, 38, { caps: false })
  d.text('to reach the height', 532, 1198, 28, { caps: false, ink: PENCIL })
  d.text('of their need', 532, 1232, 28, { caps: false, ink: PENCIL })
  d.arrow([[520, 1134], [476, 1134]], { w: 4.5, head: 16 })

  // 2) Broad / shallow platform stretching far to the right
  const broadL = 648,
    broadR = 1198,
    broadTop = 1592
  d.wash([[broadL, broadTop], [broadR, broadTop], [broadR, g2], [broadL, g2]], SAGE, 0.34)
  d.poly([[broadL, g2], [broadL, broadTop], [broadR, broadTop], [broadR, g2]], { w: 6.5 })
  // Distant users standing past our red line inside the broad/shallow zone
  d.oval(948, 1656, 42, 24, { w: 3.5, dash: [10, 8], ink: PENCIL })
  d.oval(1100, 1656, 42, 24, { w: 3.5, dash: [10, 8], ink: PENCIL })
  person(948, g2 - 2, 0.76)
  person(1100, g2 - 2, 0.76)

  // Label for broader / shallower (shifted cleanly right of red callout)
  d.text('broader / shallower', 1026, 1438, 36, { align: 'center', caps: false })
  d.text('to reach their distance', 1026, 1480, 28, { align: 'center', caps: false, ink: PENCIL })
  d.text('from us', 1026, 1514, 28, { align: 'center', caps: false, ink: PENCIL })
  d.arrow([[1026, 1530], [1026, 1578]], { w: 4.5, head: 16 })

  // 3) OUR PLATFORM sitting solidly in the middle-left
  const usPoly = [
    [232, g2],
    [232, 1520],
    [326, 1464],
    [672, 1464],
    [768, 1520],
    [768, g2],
  ]
  d.wash(usPoly, AMBER, 0.34)
  d.line(
    [
      [232, g2, 'c'],
      [232, 1520, 'c'],
      [326, 1464, 'c'],
      [672, 1464, 'c'],
      [768, 1520, 'c'],
      [768, g2, 'c'],
    ],
    { w: 8 },
  )
  // Users inside our platform (one near our left, one center, one in the right overlap)
  person(532, g2 - 2, 0.78)
  person(622, g2 - 2, 0.78)
  person(714, g2 - 2, 0.76)
  d.text('us', 610, 1544, 40, { align: 'center', caps: false })

  // 4) THE DRAWN RED LINE clearly cutting our boundary against excluded height & distance
  d.line(
    [
      [202, g2 - 8],
      [202, 1488],
      [310, 1428],
      [690, 1428],
      [802, 1496],
      [802, g2 - 8],
    ],
    { w: 7, dash: [24, 16], ink: RED },
  )
  // Red callout tucked cleanly above our roof with generous whitespace before "broader / shallower"
  d.text('our line', 762, 1332, 34, { align: 'center', caps: false, ink: RED })
  d.arrow([[734, 1348], [696, 1412]], { w: 5, head: 18, ink: RED })

  // Caption beneath the ground
  d.text('other platforms meet the needs past our line', 682, 1858, 30, { align: 'center', caps: false, ink: PENCIL })

  // =========================================================================
  // RIGHT PAGE (103): All shapes & overlap -> Building in a new direction
  // =========================================================================

  // ------------------------------------------------------- Beat 3: Skyline of all shapes
  d.text('room for all shapes & overlap', 1396, 186, 46, { caps: false })

  const g3 = 684
  d.line([[1396, g3], [1950, g3 - 1], [2508, g3 + 2]], { w: 6, ink: INK })

  // Six distinct overlapping platform silhouettes sharing one world:
  // 1. Wide shallow base spanning left-center
  d.wash([[1426, 566], [1970, 566], [1970, g3], [1426, g3]], SAGE, 0.3)
  d.poly([[1426, g3], [1426, 566], [1970, 566], [1970, g3]], { w: 6 })

  // 2. Very narrow tall spire rising up through it
  d.wash([[1514, 258], [1608, 258], [1608, g3], [1514, g3]], BLUE, 0.32)
  d.poly([[1514, g3], [1514, 258], [1608, 258], [1608, g3]], { w: 6.5 })
  windows(1514, 286, 1608, 536, 1, 5, { op: 0.45 })

  // 3. Sturdy medium stepped platform overlapping right half of the base
  const mid3 = [
    [1728, g3],
    [1728, 444],
    [1812, 396],
    [2006, 396],
    [2064, 450],
    [2064, g3],
  ]
  d.wash(mid3, AMBER, 0.3)
  d.line([[1728, g3, 'c'], [1728, 444, 'c'], [1812, 396, 'c'], [2006, 396, 'c'], [2064, 450, 'c'], [2064, g3, 'c']], { w: 6.5 })

  // 4. Rounded dome overlapping between middle & right
  const dome3 = [
    [1946, g3],
    [1948, 540],
    [2018, 468],
    [2134, 456],
    [2248, 488],
    [2282, 566],
    [2284, g3],
  ]
  d.wash(dome3, CLAY, 0.25)
  d.line([[1946, g3, 'c'], [1948, 540], [2018, 468], [2134, 456], [2248, 488], [2282, 566], [2284, g3, 'c']], { w: 6 })

  // 5. Taller narrowish tower on the right
  d.wash([[2198, 286], [2336, 286], [2336, g3], [2198, g3]], BLUE, 0.3)
  d.poly([[2198, g3], [2198, 286], [2336, 286], [2336, g3]], { w: 6.5 })
  windows(2198, 316, 2336, 536, 2, 4, { op: 0.42 })

  // 6. Small cozy cottage/niche shape tucked at the far right
  d.wash([[2306, 558], [2482, 558], [2482, g3], [2306, g3]], AMBER, 0.3)
  d.poly([[2306, g3], [2306, 558], [2482, 558], [2482, g3]], { w: 6 })

  // Scattered small people standing across the ground (including inside overlaps!)
  for (const px of [1468, 1562, 1666, 1782, 1894, 1994, 2128, 2246, 2398]) {
    person(px, g3 - 2, 0.6)
  }

  // Quiet annotation pointing into clear spaces inside two overlap zones (between people)
  d.text('overlap', 1938, 748, 30, { align: 'center', caps: false, ink: PENCIL })
  d.arrow([[1896, 718], [1860, 672], [1840, 626]], { w: 4, head: 14, ink: PENCIL })
  d.arrow([[1982, 718], [2024, 672], [2048, 616]], { w: 4, head: 14, ink: PENCIL })

  // Light section separator across page 103
  d.line([[1396, 804], [1950, 806], [2504, 802]], { w: 3.5, ink: PENCIL, op: 0.45 })

  // ------------------------------------------------------- Beat 4: Interesting user -> new direction
  d.text('sometimes we find a user so interesting', 1396, 892, 39, { caps: false })
  d.text('we build in a new direction for them:', 1396, 944, 39, { caps: false, ink: PENCIL })

  const g4 = 1608

  // ---- Left Vignette: A NEW TOWER ON A BROAD BASE (x = 1396 .. 1916)
  d.line([[1396, g4], [1655, g4 + 2], [1918, g4 - 1]], { w: 5.5, ink: INK })

  // Broad base + connected new tower rising straight out of it
  const bL = 1412,
    bR = 1900,
    bTop = 1448
  const ntL = 1620,
    ntR = 1768,
    ntTop = 1084

  d.wash([[bL, bTop], [bR, bTop], [bR, g4], [bL, g4]], SAGE, 0.34)
  d.wash([[ntL, ntTop], [ntR, ntTop], [ntR, bTop], [ntL, bTop]], AMBER, 0.36)
  d.hatch([[ntL + 10, ntTop + 10], [ntR - 10, ntTop + 10], [ntR - 10, bTop - 10], [ntL + 10, bTop - 10]], {
    angle: 45,
    gap: 34,
    w: 2.5,
    ink: AMBER,
    op: 0.42,
  })
  // One unified continuous outer silhouette: broad base opening upward into the new tower!
  d.poly(
    [
      [bL, g4],
      [bL, bTop],
      [ntL, bTop],
      [ntL, ntTop],
      [ntR, ntTop],
      [ntR, bTop],
      [bR, bTop],
      [bR, g4],
    ],
    { w: 7.5 },
  )
  // Faint dashed line where the broad base's old roof used to be before we built upward
  d.line([[ntL + 8, bTop], [ntR - 8, bTop]], { w: 3.5, dash: [12, 10], ink: PENCIL, op: 0.75 })

  // Upward red build arrows flanking the new tower
  d.arrow([[1590, 1400], [1590, 1182]], { w: 4.5, head: 18, ink: RED })
  d.arrow([[1798, 1400], [1798, 1182]], { w: 4.5, head: 18, ink: RED })

  // Calm existing users inside the broad base
  person(1476, g4 - 2, 0.7)
  person(1556, g4 - 2, 0.7)
  person(1830, g4 - 2, 0.7)

  // The interesting user standing in the base with their need soaring up into the new tower
  d.line([[1694, g4 - 92], [1694, 1212]], { w: 4, dash: [10, 9], ink: RED })
  d.oval(1694, 1156, 38, 30, { w: 4.8, dash: [10, 7], ink: RED })
  spark(1694, 1156, 46, 60, RED)
  person(1694, g4 - 2, 0.76, { ink: RED, pose: 'reach' })

  d.text('a new tower', 1656, 1684, 36, { align: 'center', caps: false })
  d.text('on a broad base', 1656, 1728, 36, { align: 'center', caps: false, ink: PENCIL })

  // Small "or" tucked cleanly between the two vignettes
  d.text('or', 1954, 1364, 36, { align: 'center', caps: false, ink: PENCIL })

  // ---- Right Vignette: A CATWALK BETWEEN TWO EXISTING TOWERS (x = 1994 .. 2514)
  d.line([[1992, g4], [2255, g4 - 1], [2516, g4 + 1]], { w: 5.5, ink: INK })

  // Existing Tower A (left)
  const t1L = 2002,
    t1R = 2148,
    t1Top = 1094
  d.wash([[t1L, t1Top], [t1R, t1Top], [t1R, g4], [t1L, g4]], BLUE, 0.34)
  d.poly([[t1L, g4], [t1L, t1Top], [t1R, t1Top], [t1R, g4]], { w: 7 })
  windows(t1L, t1Top + 34, t1R, g4 - 150, 2, 4, { op: 0.45 })
  person(2075, g4 - 2, 0.7)

  // Existing Tower B (right)
  const t2L = 2362,
    t2R = 2508,
    t2Top = 1138
  d.wash([[t2L, t2Top], [t2R, t2Top], [t2R, g4], [t2L, g4]], AMBER, 0.34)
  d.poly([[t2L, g4], [t2L, t2Top], [t2R, t2Top], [t2R, g4]], { w: 7 })
  windows(t2L, t2Top + 34, t2R, g4 - 150, 2, 4, { op: 0.45 })
  person(2435, g4 - 2, 0.7)

  // The CATWALK spanning cleanly between Tower A and Tower B!
  const cwY = 1328 // walkway floor
  const railY = 1286 // waist-high handrail
  const trussY = 1360 // bottom chord of truss
  const midX = (t1R + t2L) / 2
  // Subtle warm wash along the catwalk truss & walkway
  d.wash([[t1R, railY], [t2L, railY], [t2L, trussY], [t1R, trussY]], AMBER, 0.25)
  // Small doorways on each tower opening onto the catwalk
  d.box(t1R - 22, cwY - 56, 22, 56, { w: 4.5 })
  d.box(t2L, cwY - 56, 22, 56, { w: 4.5 })
  // Main walkway deck, bottom chord, and X-truss bracing under the deck
  d.poly([[t1R, cwY], [t2L, cwY]], { w: 8, ink: INK })
  d.poly([[t1R, trussY], [t2L, trussY]], { w: 5, ink: INK })
  const bays = 4
  const bayW = (t2L - t1R) / bays
  for (let i = 0; i <= bays; i++) {
    const px = t1R + i * bayW
    d.poly([[px, cwY], [px, trussY]], { w: 4, ink: INK })
    if (i < bays) {
      const nx = t1R + (i + 1) * bayW
      d.poly([[px, cwY], [nx, trussY]], { w: 3.5, ink: INK })
      d.poly([[nx, cwY], [px, trussY]], { w: 3.5, ink: INK })
    }
  }
  // Light handrail posts behind/beside the user (skip center post right behind them)
  d.poly([[t1R, railY], [t2L, railY]], { w: 4.2, ink: RED, op: 0.85 })
  for (let i = 0; i <= bays; i++) {
    if (i === 2) continue
    const px = t1R + i * bayW
    d.poly([[px, railY], [px, cwY]], { w: 3.8, ink: i === 0 || i === bays ? INK : RED, op: 0.85 })
  }

  // The interesting user standing right on the catwalk bridging both towers!
  person(midX, cwY - 2, 0.78, { ink: RED, pose: 'wide' })
  spark(midX, cwY - 72, 28, 42, RED)

  d.text('a catwalk between', 2254, 1684, 36, { align: 'center', caps: false })
  d.text('two existing towers', 2254, 1728, 36, { align: 'center', caps: false, ink: PENCIL })

  // ------------------------------------------------------- Closing anchor
  // Warm marker swipe behind Derek's final line
  d.wash(
    [
      [1584, 1894],
      [2326, 1888],
      [2332, 1948],
      [1578, 1954],
    ],
    AMBER,
    0.34,
  )
  d.text('It is all about user needs.', 1954, 1936, 50, { align: 'center', caps: false, weight: 550 })
})
