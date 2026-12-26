# grail

A notebook at [derekbreden.com/grail](https://derekbreden.com/grail): one plain notebook, drawn
into one page after another. Derek, asking for it on 2026-12-18:

> I think I'd like to create something that has a specific format and expectations and limits,
> but really only precisely the same format/expectations/limits that the limits the moleskin
> does, with the exception that we're comfortable erasing as we necessarily iterate in all of
> our work, even early draft work.

The name comes from the video he had just watched, Perry Daniels' "Creativity isn't a gift, it's
a system": its Grail Method puts everything into one book, in the next blank space, and looks
through the book again and again.

## The notebook's limits

These are a large paper notebook's, and only those.

- A page is 130 by 210 mm, ivory and plain. Nothing goes past its edge. A drawing may run across
  the gutter onto the facing page, as it can on paper.
- There are 240 pages, bound in order ([`notebook.mjs`](notebook.mjs)). Pages are never added
  between others, moved or torn out. Page 1 came printed with a place for the owner's address.
- What comes next goes on the next blank page, skipping pages set aside for something that
  has not happened yet (below). The ribbon lies after the last page drawn.
- Everything on a page is drawn or lettered by hand with the one pen
  ([`kit/pen.mjs`](kit/pen.mjs)): black ink, a red pen, and a wash of color where a highlighter
  or a spill would put one. No photographs, screenshots, printed type or rendered CAD.
- A page holds still. Nothing on it links, moves, opens or scrolls, and it reads at its real size
  without a magnifier.
- Mostly drawings: doodles, characters, charts, models, scenarios. Words only where a drawing
  needs them.
- The paper is thin: each side of a leaf shows faintly through the other.

## The exception

Anything can be erased and drawn again: a mark, a drawing, a whole page, as often as the work
needs. Git keeps what was erased.

## What the pages hold

Pages 2 to 101 are the first 50 weeks of the [Home Soda Machine](https://homesodamachine.com), a
spread a week. Week 1 starts on Saturday 7 March 2026, the day its firmware started; week _w_
is pages 2_w_ and 2_w_ + 1. Each spread is drawn from what that week left behind: the commits
and their messages, the photographs and documents in the repository, and Derek's own words.
Someone's words are quoted only as they wrote them, with when. Derek's typed messages are
found with `jsonl2md search '<words>' --human-only --since <day> --until <day>`. Until late April
2026 a commit with no body and no Co-Authored-By trailer is his own; after that Codex and
scheduled routines write commits like that too, so a commit counts as his words only when a
transcript or its plain voice says so.

Pages 2 to 101 wait for weeks that have not happened yet. Anything else Derek asks to have drawn
takes the next blank spread after page 101, one subject to a spread, drawn the same way from its
repository and his own words.

## Drawing a page

- A file in [`pages/`](pages) holds one spread and is named for its pages: `004-005.mjs` is
  pages 4 and 5. It describes marks with [`kit/sheet.mjs`](kit/sheet.mjs), in tenths of a
  millimetre: the left page is x 0 to 1300, the right page 1300 to 2600, both y 0 to 2100.
  Figures drawn more than once (hands, glasses, boards, agents, the turtle) are in
  [`kit/cast.mjs`](kit/cast.mjs).
- Lettering is Shantell Sans, set as outlines. It has no ≈, →, ✓ or ₂: draw those. The build
  stops on a letter the font lacks.
- `npm install` once, then `node build.mjs` writes `site/grail/`: a page's SVG, the manifest in
  `index.html`, the words on every page in `words.txt` (for searching, and for an agent), and the
  paper, cover and stain textures. `node build.mjs --look <dir>` also
  writes each spread as a PNG to look at while drawing. The same marks always draw the same
  page. Nothing under `site/grail/pages/` or `site/grail/index.html` is edited by hand;
  `site/grail/grail.css` and `site/grail/grail.js` are.
- Push, and the page is on the site within a minute.
