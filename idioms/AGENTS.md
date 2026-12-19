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
links to its thumbnail. When present, `changed` shows the second state.

The [Image placeholders map](https://derekbreden.com/idioms/previews/) groups terms by
the questions they answer about one picture. In the JSON, `maps` holds these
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

Give the reader a way to notice the relationship. In [Above the fold](https://derekbreden.com/idioms/#above-the-fold),
the reader looks for a sailing time on the same story in print and online. Changing
where the paper hangs or how much room the browser has makes the difference visible.
Choose the examples and the interaction to suit the term. A physical object can be
an interface. The same two interfaces can illustrate several different observations.

- Use one folder per term beside this file. Its lowercase hyphenated name is the permanent link fragment.
- Write the term, definition, two interfaces, observation, implication and search words
  in [`entry.json`](above-the-fold/entry.json). Make the comparison understandable from
  the text alone. Check the glossary for an existing entry before adding a term.
- Keep the telling detail legible at thumbnail size. All assets are local.

### When one choice changes both pictures

See [Thumbnail grid](https://derekbreden.com/idioms/#thumbnail-grid). Its
[`entry.json`](thumbnail-grid/entry.json) includes a question, two short state
labels, and captions for each side in each state. In [`draw.py`](thumbnail-grid/draw.py),
`draw(side, changed)` returns an SVG fragment in a 320 × 240 frame. Side 0 is on
the left. The two initial drawings form the preview. Give any SVG IDs distinct
names across the pair. [`ink.py`](ink.py) provides drawing primitives.

### When the reader needs other controls

See [Above the fold](https://derekbreden.com/idioms/#above-the-fold). Draw both
interfaces together in [`preview.svg`](above-the-fold/preview.svg) at 334 × 128.
Its `<title>` supplies the alt text. In [`demo.html`](above-the-fold/demo.html),
`$first` and `$second` give the interface names. Both files can include a shared
drawing such as `ferry.svg` with `$ferry`. Use `$$` for a literal dollar sign.
Keep IDs and form groups distinct across entries. Scope optional `demo.css` and
`demo.js` in `site/idioms/<term>/` to that entry. The script loads on expansion.

## Publishing

From the repository root run `python3 idioms/build.py`. It writes the alphabetized
`site/idioms/index.html`, `site/idioms/glossary.json` and each entry's illustrations
in `site/idioms/<term>/`. The preview map and links between entries come from
[`previews.json`](previews.json) and [`previews.html`](previews.html).
Commit the generated pages and illustrations with the source. The machines serve `site/` from main.
