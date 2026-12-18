// Week 14: Saturday 6 to Friday 12 June 2026. Thirteen seals print on one plate (Saturday night),
// and nine on the next (Thursday). Sunday night the machine is packed so its printed shell is
// exactly as deep as the printer's bed, and at 11:53 pm Derek commits "ARGH" with one line added
// to CLAUDE.md. Monday the faucet gets three feet. Tuesday evening a new model's first commit;
// overnight the little screen on the spout is measured, runs its firmware, switches flavor on a
// tap and dims when idle, and a cradle is drawn for it. Thursday the fits are loosened rung by rung.
import { spread, RED, PENCIL } from '../kit/sheet.mjs'
import { agent, pointing } from '../kit/cast.mjs'

const GLOW = '#e0903a',
  SCREEN = '#5b86b0'

export default spread((d) => {
  // ---------------------------------------------------------------- left page
  d.text('wk 14', 100, 215, 130)
  d.text('Jun 6 – 12', 104, 300, 54)

  // Sunday 10:52 pm: the box is the bed.
  const iso = (x, y, w, h, dep, o) => {
    const dx = dep * 0.55,
      dy = -dep * 0.4
    d.poly([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], o, true)
    d.poly([[x, y], [x + dx, y + dy], [x + w + dx, y + dy], [x + w, y]], o)
    d.poly([[x + w + dx, y + dy], [x + w + dx, y + h + dy], [x + w, y + h]], o)
  }
  iso(690, 210, 300, 300, 300, { w: 4, dash: [14, 10], ink: PENCIL })
  iso(694, 236, 296, 274, 296, { w: 7 })
  d.text('printer bed 325 × 320 × 320', 640, 590, 26, { caps: false, ink: PENCIL })
  d.text('machine 323.3 × 320.0 × 295.4', 640, 626, 26, { caps: false })
  d.text('320 = 320', 1000, 560, 40, { caps: false, ink: RED })

  // Sunday 11:53 pm: "ARGH", and one line added to CLAUDE.md.
  d.text('Sun 11:53 pm:', 100, 760, 40, { caps: false })
  d.text('“ARGH the new claude', 100, 820, 34, { caps: false })
  d.text('system instructions have', 100, 864, 34, { caps: false })
  d.text('forced my hand again”', 100, 908, 34, { caps: false })
  d.poly([[620, 720], [1100, 720], [1100, 1060], [620, 1060]], { w: 6 }, true)
  d.text('CLAUDE.md', 860, 780, 34, { align: 'center', caps: false })
  for (const y of [830, 870, 910]) d.line([[660, y], [1060, y]], { w: 3, ink: PENCIL })
  d.text('Always commit and push to main.', 650, 978, 26, { caps: false })
  d.text('Don’t ask. Just do it.', 650, 1014, 26, { caps: false })
  d.at(1030, 1050, 1, 40, () => {
    d.box(-14, -150, 28, 150, { w: 5, r: 4 })
    d.poly([[-14, 0], [0, 34], [14, 0]], { w: 5 }, true)
    d.box(-14, -170, 28, 20, { w: 4, r: 4, ink: RED })
  })

  // Saturday night: every seal on one plate; Thursday, nine on the next.
  d.text('Sat 11:15 pm: 13 seals, one plate', 100, 1200, 40, { caps: false })
  d.box(130, 1250, 400, 400, { w: 7, r: 8 })
  for (let i = 0; i < 13; i++) {
    const x = 190 + (i % 4) * 92,
      y = 1310 + Math.floor(i / 4) * 92
    d.oval(x, y, 30, 30, { w: 5 })
    d.oval(x, y, 14, 14, { w: 3.5 })
  }
  d.arrow([[560, 1450], [620, 1450]], { w: 5, head: 18 })
  d.box(650, 1300, 300, 300, { w: 7, r: 8 })
  for (let i = 0; i < 9; i++) {
    const x = 710 + (i % 3) * 92,
      y = 1360 + Math.floor(i / 3) * 92
    d.oval(x, y, 30, 30, { w: 5 })
    d.oval(x, y, 14, 14, { w: 3.5 })
  }
  d.text('Thu: nine', 980, 1460, 30, { caps: false })

  // Monday: the faucet stands on three feet, seen from below.
  d.text('Mon: the faucet’s feet, from below', 100, 1760, 40, { caps: false })
  d.oval(400, 1900, 170, 110, { w: 6 })
  const tear = (x, y, a) =>
    d.at(x, y, 1, a, () => {
      d.shape([[0, -34], [26, -6], [24, 20], [0, 34], [-24, 20], [-26, -6]], { w: 6 })
      d.oval(0, 6, 10, 10, { w: 4 })
    })
  tear(320, 1860, -30)
  tear(480, 1860, 30)
  d.line([[364, 1960, 'c'], [436, 1960, 'c'], [436, 1990], [400, 2004], [364, 1990, 'c']], { w: 6 })
  d.oval(400, 1978, 10, 10, { w: 4 })
  d.text('two teardrops and a D,', 620, 1880, 30, { caps: false })
  d.text('an M3 screw in each', 620, 1920, 30, { caps: false })

  // ---------------------------------------------------------------- right page
  // Tuesday 6:10 pm: a new model's first commit; overnight it works by lamplight.
  d.text('Tue 6:10 pm: a new hand', 1400, 215, 44, { caps: false })
  agent(d, 1560, 420, 0.9, 'happy', {
    arms: [
      [[-30, 54], [-50, 70], [-40, 96]],
      [[30, 54], [56, 74], [70, 92]],
    ],
  })
  d.line([[1420, 560], [1780, 560]], { w: 7 })
  d.line([[1720, 560], [1700, 470], [1760, 420]], { w: 5 })
  d.poly([[1730, 410], [1800, 400], [1790, 440]], { w: 5 }, true)
  d.wash([[1770, 440], [1840, 540], [1720, 540]], GLOW, 0.3)
  d.arc(1880, 300, 34, 34, 100, 300, { w: 5 })
  d.arc(1894, 292, 28, 30, 110, 290, { w: 4, op: 0 })
  d.text('Fable 5', 1560, 640, 30, { align: 'center', caps: false })
  d.text('Wed: 37 of the', 1960, 420, 30, { caps: false })
  d.text('day’s 49 commits,', 1960, 458, 30, { caps: false })
  d.text('most of them', 1960, 496, 30, { caps: false })
  d.text('between midnight', 1960, 534, 30, { caps: false })
  d.text('and 4:36 am', 1960, 572, 30, { caps: false })

  // The little screen on the spout: measured, tapped, dimmed.
  d.text('Tue–Wed night: a screen on the spout', 1400, 760, 40, { caps: false })
  d.tube([[1520, 1300], [1520, 1060], [1540, 980], [1600, 930], [1680, 920], [1740, 950], [1780, 1010], [1790, 1060]], 50, { w: 6, fill: '#1d1814' })
  d.at(1800, 1110, 1, -18, () => {
    d.box(-38, -70, 76, 140, { w: 7, r: 10 })
    d.box(-30, -60, 60, 120, { w: 4, r: 6, ink: SCREEN })
    d.text('1', 0, 12, 40, { align: 'center' })
  })
  pointing(d, 1856, 1140, 0.55, 20)
  d.text('a tap: the other flavor', 1900, 1310, 28, { caps: false })
  d.text('60 s idle: an ember', 1900, 1350, 28, { caps: false, ink: GLOW })
  d.text('4 wires down the neck', 1560, 1410, 28, { caps: false, ink: PENCIL })
  // The depth, by caliper.
  d.text('depth: 10.6', 1960, 900, 32, { caps: false })
  d.poly([[2050, 888], [2120, 880]], { w: 5, ink: RED })
  d.text('10.35', 2140, 900, 32, { caps: false })
  d.text('by caliper, not the listing', 1960, 944, 26, { caps: false, ink: PENCIL })
  d.text('172 × 320 pixels,', 1960, 1010, 28, { caps: false })
  d.text('24.50 × 44.50 mm', 1960, 1048, 28, { caps: false })

  // Thursday: loosen, print, loosen again.
  d.text('Thu: loosen until it fits', 1400, 1500, 40, { caps: false })
  d.poly([[1460, 1560], [1460, 2000]], { w: 7 })
  d.poly([[1660, 1560], [1660, 2000]], { w: 7 })
  for (const y of [1640, 1760, 1880]) d.poly([[1460, y], [1660, y]], { w: 6 })
  d.text('boss slip 0.10 to 0.40', 1700, 1650, 30, { caps: false })
  d.text('joint slips 0.25 and 0.30', 1700, 1770, 30, { caps: false })
  d.text('counterbore Ø5.55 to 6.15', 1700, 1890, 30, { caps: false })
})
