// Week 25: Saturday 22 to Friday 28 August 2026. Saturday one agent works the repository alone,
// and early Sunday Derek calls the experiment a failure. Sunday every part gets one name. Monday
// the faucet's gooseneck melts in its last 25 mm. Tuesday the agents' barbed lips are reverted and
// ten screws become four. Wednesday the fluting. Thursday a radio carries pictures faster than the
// wire, so each screen can show faces of your own. Friday, a ball on a floor. Derek's words are
// from that week's sessions.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { agent, face, phone, dot, logo } from '../kit/cast.mjs'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 25', 100, 215, 130)
  d.text('Aug 22 – 28', 104, 300, 54)

  // Saturday: one agent alone, and a laptop that crashed.
  d.text('Sat: one agent, alone', 100, 420, 40, { caps: false })
  agent(d, 220, 560, 0.85, 'worried')
  for (let k = 0; k < 11; k++) d.box(340 + (k % 2) * 8, 690 - k * 15, 150, 13, { w: 3.5 })
  d.text('131 commits', 415, 730, 24, { align: 'center', caps: false })
  d.box(620, 540, 220, 140, { w: 6, r: 8 })
  d.poly([[600, 690], [860, 690], [880, 712], [580, 712]], { w: 6 }, true)
  face(d, 730, 610, 1.1, 'dizzy')
  d.text('crashed, 1:24 pm', 730, 760, 24, { align: 'center', caps: false, ink: PENCIL })
  d.text('“an experiment in this repo, to see if you can compete with the other', 100, 840, 26, { caps: false })
  d.text('agents that preceded you. At this point, it seems like a total failure …”', 100, 876, 26, { caps: false })
  d.text('– to Codex, Sun 1:49 am', 100, 912, 24, { caps: false, ink: PENCIL })

  // Sunday: one thing, one name.
  d.text('Sun: one thing, one name', 100, 1010, 40, { caps: false })
  d.box(120, 1050, 500, 230, { w: 6, r: 6 })
  d.text('glossary', 370, 1094, 26, { align: 'center' })
  d.poly([[140, 1110], [600, 1110]], { w: 3 })
  for (const [i, old, now, strike] of [
    [0, 'tank', 'carbonator', 60],
    [1, 'hopper', 'funnel', 86],
  ]) {
    const y = 1166 + i * 52
    d.text(old, 150, y, 28, { caps: false, ink: PENCIL })
    d.poly([[144, y - 9], [158 + strike, y - 11]], { w: 4, ink: RED })
    d.arrow([[260, y - 10], [320, y - 10]], { w: 3.5, head: 10 })
    d.text(now, 340, y, 28, { caps: false })
  }
  d.text('11 names on Sunday, 51 by Friday', 150, 1262, 22, { caps: false, ink: PENCIL })
  d.text('“the hopper is the funnel.', 680, 1130, 32, { caps: false })
  d.text('The funnel is the hopper.”', 680, 1172, 32, { caps: false })
  d.text('– Sun 6:07 pm', 680, 1212, 24, { caps: false, ink: PENCIL })

  // Monday night: four pieces print to Z 99, then the gooseneck climbs alone and slumps.
  d.text('Mon: the gooseneck melts', 100, 1370, 40, { caps: false })
  d.poly([[130, 1700], [780, 1700]], { w: 7 })
  d.poly([[130, 1512], [780, 1512]], { w: 3, dash: [12, 9], ink: PENCIL })
  d.text('99 mm', 790, 1520, 24, { caps: false, ink: PENCIL })
  d.box(160, 1580, 90, 120, { w: 6, r: 6 })
  d.box(280, 1512, 110, 188, { w: 6, r: 10 })
  d.box(420, 1560, 100, 140, { w: 6, r: 20 })
  d.tube([[600, 1700], [600, 1540]], 44, { w: 6 })
  d.shape([[578, 1542], [572, 1500], [584, 1466], [612, 1454], [640, 1470], [646, 1506], [624, 1542]], { w: 6 })
  d.line([[640, 1490], [656, 1520], [650, 1560]], { w: 4 })
  d.oval(651, 1580, 7, 10, { w: 5 })
  d.text('the last 25 mm', 670, 1462, 22, { caps: false, ink: RED })
  d.text('four pieces to 99 mm,', 830, 1580, 26, { caps: false })
  d.text('then the gooseneck alone', 830, 1616, 26, { caps: false })
  d.text('layers 22 s to 10 s', 830, 1666, 26, { caps: false })
  d.text('fan 0, all 994 layers', 830, 1702, 26, { caps: false, ink: RED })
  d.text('“Just all melty and saggy. I mean, the layer lines are gone, lol,', 100, 1780, 28, { caps: false })
  d.text('but so is the shape.” – Mon 11:37 pm', 100, 1816, 28, { caps: false })

  // Tuesday: the barbed lips go; ten screws become four.
  for (let i = 0; i < 10; i++) {
    const x = 150 + i * 56
    d.box(x - 14, 1900, 28, 12, { w: 4, r: 3 })
    d.poly([[x, 1912], [x, 1960]], { w: 5 })
    for (const ty of [1926, 1942]) d.poly([[x - 6, ty], [x + 6, ty + 6]], { w: 2.5 })
    if (i >= 4) d.poly([[x - 18, 1894], [x + 18, 1966]], { w: 4, ink: RED })
  }
  d.text('10 screws became 4', 136, 2010, 26, { caps: false })
  d.text('“I hate what they did,', 760, 1910, 30, { caps: false })
  d.text('I want it reverted”', 760, 1950, 30, { caps: false })
  d.text('– Tue 6:28 pm, of the barbed lips', 760, 1990, 22, { caps: false, ink: PENCIL })

  // ---------------------------------------------------------------- right page
  // Wednesday: flat walls show every flaw; fluting hides them.
  d.text('Wed: “the fluting buys insurance”', 1400, 215, 40, { caps: false })
  d.text('– 7:48 pm', 2100, 215, 24, { caps: false, ink: PENCIL })
  d.box(1440, 290, 300, 220, { w: 6, r: 4 })
  for (let k = 1; k < 11; k++) d.poly([[1446, 290 + k * 20], [1734, 290 + k * 20]], { w: 2, op: 0.45 })
  d.line([[1584, 404], [1598, 394], [1614, 404]], { w: 3.5, ink: RED })
  d.oval(1599, 400, 30, 22, { w: 3.5, ink: RED })
  d.box(1800, 290, 300, 220, { w: 6, r: 4 })
  for (let k = 1; k < 15; k++) d.poly([[1800 + k * 20, 296], [1800 + k * 20, 504]], { w: 3.5 })
  d.text('flat', 1590, 556, 26, { align: 'center', caps: false })
  d.text('fluted: 182 grooves, 4.986 mm apart', 1950, 556, 26, { align: 'center', caps: false })

  // Thursday: how fast a picture moves, in kilobytes a second.
  d.text('Thu: the radio beats the wire', 1400, 660, 40, { caps: false })
  const rates = [
    ['update over J3', 9.2, 9.2],
    ['update over J9', 11.2, 11.2],
    ['J3, raw', 71, 74],
    ['WiFi and BLE', 99, 135],
    ['WiFi alone', 299, 349],
  ]
  rates.forEach(([name, lo, hi], i) => {
    const y = 710 + i * 62
    d.text(name, 1400, y + 26, 26, { caps: false })
    d.box(1720, y, lo * 1.8, 34, { w: 4.5, r: 2 })
    if (hi > lo) {
      const x0 = 1720 + lo * 1.8,
        x1 = 1720 + hi * 1.8
      d.box(x0, y, x1 - x0, 34, { w: 3, ink: PENCIL })
      d.hatch([[x0, y], [x1, y], [x1, y + 34], [x0, y + 34]], { gap: 12, w: 2.5, ink: PENCIL, op: 0.7 })
    }
    d.text(lo === hi ? String(lo) : `${lo}–${hi}`, 1720 + hi * 1.8 + 16, y + 26, 24, { caps: false })
  })
  d.text('KB a second', 1720, 1036, 22, { caps: false, ink: PENCIL })
  d.text('“46 seconds ***at least*** before I see my two custom images?', 1400, 1100, 26, { caps: false })
  d.text('Are you insane?” – Thu 4:36 pm', 1400, 1136, 26, { caps: false })

  // Thursday to Friday: a picture from the phone to the faucet and the box; four faces of your own.
  d.text('Thu–Fri: a picture of your own', 1400, 1240, 40, { caps: false })
  phone(d, 1480, 1400, 0.72, null)
  d.poly([[1450, 1440], [1470, 1404], [1484, 1422], [1496, 1408], [1510, 1440]], { w: 3.5 })
  d.oval(1462, 1370, 8, 8, { w: 3.5 })
  d.arrow([[1545, 1400], [1625, 1400]], { w: 5, head: 16 })
  dot(d, 1700, 1400, 1, null)
  d.poly([[1672, 1420], [1690, 1390], [1702, 1406], [1712, 1394], [1728, 1420]], { w: 3.5 })
  d.oval(1682, 1374, 6, 6, { w: 3.5 })
  d.arrow([[1775, 1400], [1855, 1400]], { w: 5, head: 16 })
  d.box(1870, 1340, 200, 120, { w: 6, r: 8 })
  d.poly([[1900, 1440], [1940, 1384], [1966, 1414], [1986, 1394], [2040, 1440]], { w: 4 })
  d.oval(1906, 1366, 9, 9, { w: 4 })
  for (let i = 0; i < 4; i++) {
    logo(d, 2164 + i * 76, 1366, 1)
    const x = 2140 + i * 76
    d.box(x, 1416, 48, 48, { w: 5, r: 4 })
    d.poly([[x + 4, 1458], [x + 16, 1436], [x + 24, 1448], [x + 32, 1440], [x + 44, 1458]], { w: 3 })
  }
  d.text('4 faces from us, 4 of yours', 2278, 1510, 22, { align: 'center', caps: false })
  d.text('a picture by radio: 169,632 bytes in 919 ms (by wire, about 15 s)', 1400, 1566, 24, { caps: false, ink: PENCIL })
  d.text('“… the user is truly in complete control of the software/hardware', 1400, 1630, 28, { caps: false })
  d.text('we sold them …” – Thu 9:03 pm', 1400, 1666, 28, { caps: false })
  d.text('“Everything worked … flawlessly across all devices.” – Fri 7:41 pm', 1400, 1722, 26, { caps: false })

  // Friday, just after midnight: a question about a ball on a floor.
  d.poly([[1440, 1990], [1700, 1990]], { w: 6 })
  d.hatch([[1440, 1994], [1700, 1994], [1700, 2030], [1440, 2030]], { gap: 20, w: 3, op: 0.5 })
  d.oval(1570, 1921, 68, 68, { w: 6 })
  d.oval(1570, 1988, 24, 12, { w: 3.5, ink: RED })
  d.text('?', 1612, 1974, 34, { caps: false, ink: RED })
  d.text('“If you put a round thing (say, a ball)', 1740, 1890, 28, { caps: false })
  d.text('on top of a flat thing (say, a floor),', 1740, 1928, 28, { caps: false })
  d.text('is there a gap …” – Fri 12:17 am', 1740, 1966, 28, { caps: false })
})
