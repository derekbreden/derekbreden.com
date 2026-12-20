# Design idioms

Derek's definition

> A design idiom consists of:
>
> - an example of a user interface (e.g. circa 2000 Yahoo)
> - another example of a user interface (e.g. craigslist)
> - something they share or some way they contrast

Read the [glossary](https://derekbreden.com/idioms/) or search
[`site/idioms/glossary.json`](../site/idioms/glossary.json) for terms, keywords,
examples and observations. Each `url` opens the working comparison. `preview`
links to its thumbnail and `preview_alt` describes it. For two-state examples, `initial` and `changed` link
to the illustrations shown when the entry is open.

The [Image placeholders map](https://derekbreden.com/idioms/previews/) and [Quiet availability map](https://derekbreden.com/idioms/quiet-availability/) group terms by
the questions they answer about one interface. In the JSON, `maps` holds these
groups. A term’s `connections` pairs each related name with the question
that takes you there. [Type icon](https://derekbreden.com/idioms/#type-icon)
and [Placeholder](https://derekbreden.com/idioms/#placeholder) can both
describe the same mark. Each says something different about it.

## Writing an entry

Use the familiar name for the idiom when one exists. Give the exercise
its own question. Choose examples that let the reader see the answer
with the words covered. In [Placeholder](https://derekbreden.com/idioms/#placeholder),
a missing wrench and a missing portrait each leave a recognizable shape.
When the subject is type, spacing or numbers, make the visual difference
apparent without requiring the reader to understand the sample copy.

Look at the collapsed row with the words covered. Can you point to the
idiom at that size? If it depends on a change, show enough of the change
to see it before opening the entry. [Add tab](https://derekbreden.com/idioms/#add-tab)
shows where a third tab lands and what happens to the plus.

Revise any example, including the first, as Derek refines the glossary.
In [Above the fold](https://derekbreden.com/idioms/#above-the-fold),
a yellow clock sits above the crease in print and below the browser window
online. Try the library rack or change the window height to see what the
publisher could anticipate and what the site can adjust as you read.
Choose the examples and the interaction to suit the term. A physical object can be
an interface. The same two interfaces can illustrate several different observations.

- Use one folder per term beside this file. Its lowercase hyphenated name is the permanent link fragment.
- Write the term, definition, question, two interfaces, observation, implication and search words
  in [`entry.json`](above-the-fold/entry.json). Make the comparison understandable from
  the text alone. Check the glossary for an existing entry before adding a term.
- Keep all assets local.

### When one choice changes both pictures

See [Thumbnail grid](https://derekbreden.com/idioms/#thumbnail-grid). Its
[`entry.json`](thumbnail-grid/entry.json) includes a question, two short state
labels, and captions for each side in each state. In [`draw.py`](thumbnail-grid/draw.py),
`draw(side, changed)` returns an SVG fragment in a 320 × 240 frame. Side 0 is on
the left. Give any SVG IDs distinct names across the pair.

The thumbnail defaults to the opening state. Set `"preview_state": "changed"`
in `entry.json` to show the second state. For a close-up or a before and after,
define `thumbnail()` in `draw.py`. Return a 640 × 240 SVG fragment and its alt
text. [`ink.py`](ink.py) provides drawing primitives, including `pair(left, right)`
for two 320 × 240 views.

### When the reader needs other controls

See [Above the fold](https://derekbreden.com/idioms/#above-the-fold). Draw both
interfaces together in [`preview.svg`](above-the-fold/preview.svg) at 334 × 128.
Its `<title>` supplies the alt text. In [`demo.html`](above-the-fold/demo.html),
`$first` and `$second` give the interface names and `$question` gives the prompt.
Both files can include a shared drawing such as `ferry.svg` with `$ferry`.
Include another HTML fragment such as `book.html` with `$book` in the demo.
Use `$$` for a literal dollar sign.
Keep IDs and form groups distinct across entries. Scope optional `demo.css` and
`demo.js` in `site/idioms/<term>/` to that entry. The script loads on expansion.

## Publishing

From the repository root run `python3 idioms/build.py`. It writes the alphabetized
`site/idioms/index.html`, `site/idioms/glossary.json` and each entry's illustrations
in `site/idioms/<term>/`. The concept maps and links between entries come from
[`previews.json`](previews.json), [`previews.html`](previews.html), [`quiet-availability.json`](quiet-availability.json) and [`quiet-availability.html`](quiet-availability.html).
Commit the generated pages and illustrations with the source. The machines serve `site/` from main.
