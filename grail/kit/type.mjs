// Lettering. Shantell Sans is a hand-lettering font whose letters come in three cuts that take
// turns, so no two neighbours repeat. Letters leave here as outlines: the page needs no font.
import * as fontkit from 'fontkit'
import { readFileSync } from 'node:fs'

const font = fontkit.create(readFileSync(new URL('./ShantellSans-Variable.ttf', import.meta.url)))
export const LETTER = { weight: 420, informal: 100, bounce: 55 }
export const CAP = font.capHeight / font.unitsPerEm
const cuts = new Map(),
  runs = new Map()
function cut(weight) {
  if (!cuts.has(weight)) cuts.set(weight, font.getVariation({ wght: weight, INFM: LETTER.informal, BNCE: LETTER.bounce, SPAC: 0 }))
  return cuts.get(weight)
}
const tidy = (text, caps) => (caps ? text.toUpperCase() : text).replace(/'/g, '’')
function laid(text, weight) {
  for (const ch of text) if (ch !== ' ' && !font.hasGlyphForCodePoint(ch.codePointAt(0))) throw new Error(`Shantell Sans has no ${ch} (in "${text}"): draw it instead`)
  const key = weight + '|' + text
  if (!runs.has(key)) runs.set(key, cut(weight).layout(text))
  return runs.get(key)
}
// How wide a line is at a given size (size is the em, in page units).
export const measure = (text, size, { weight = LETTER.weight, caps = true } = {}) => (laid(tidy(text, caps), weight).advanceWidth * size) / font.unitsPerEm

// Every letter shape used, once, in font units: a page defines each one and places it.
export const SHAPES = new Map()
function shape(weight, glyph) {
  const key = `${weight}-${glyph.id}`
  if (!SHAPES.has(key)) {
    let d = ''
    const q = Math.round
    for (const c of glyph.path.commands) {
      const a = c.args.map(q)
      if (c.command === 'moveTo') d += `M${a[0]},${-a[1]}`
      else if (c.command === 'lineTo') d += `L${a[0]},${-a[1]}`
      else if (c.command === 'quadraticCurveTo') d += `Q${a[0]},${-a[1]} ${a[2]},${-a[3]}`
      else if (c.command === 'bezierCurveTo') d += `C${a[0]},${-a[1]} ${a[2]},${-a[3]} ${a[4]},${-a[5]}`
      else d += 'Z'
    }
    SHAPES.set(key, { d, box: glyph.bbox })
  }
  return key
}

// A line of lettering as letters placed: each a shape and the matrix that sets it on the page.
// (x, y) is its baseline at the left, the centre or the right.
export function letters(text, x, y, size, { align = 'left', weight = LETTER.weight, caps = true, matrix = [1, 0, 0, 1, 0, 0] } = {}) {
  const run = laid(tidy(text, caps), weight),
    k = size / font.unitsPerEm
  let pen = x - (align === 'center' ? (run.advanceWidth * k) / 2 : align === 'right' ? run.advanceWidth * k : 0)
  const out = []
  run.glyphs.forEach((glyph, i) => {
    const p = run.positions[i]
    if (glyph.path.commands.length) {
      const [a, b, c, dd, e, f] = matrix,
        ox = pen + p.xOffset * k,
        oy = y - p.yOffset * k
      out.push({ shape: shape(weight, glyph), m: [a * k, b * k, c * k, dd * k, a * ox + c * oy + e, b * ox + dd * oy + f] })
    }
    pen += p.xAdvance * k
  })
  return out
}

// Break text into lines no wider than maxW.
export function wrap(text, maxW, size, o = {}) {
  const out = []
  for (const para of text.split('\n')) {
    let cur = ''
    for (const w of para.split(' ')) {
      const t = cur ? cur + ' ' + w : w
      if (measure(t, size, o) > maxW && cur) {
        out.push(cur)
        cur = w
      } else cur = t
    }
    out.push(cur)
  }
  return out
}
