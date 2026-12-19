# Design idioms

Derek's definition

> A design idiom consists of:
>
> - an example of a user interface (e.g. circa 2000 Yahoo)
> - another example of a user interface (e.g. craigslist)
> - something they share or some way they contrast

Read the [glossary](https://derekbreden.com/idioms/) or search
[`site/idioms/glossary.json`](../site/idioms/glossary.json) for terms, keywords,
examples and observations. Each `url` opens the working comparison and `preview`
links to its thumbnail.

## Writing an entry

Give the reader a way to notice the relationship. In [Above the fold](https://derekbreden.com/idioms/#above-the-fold),
the reader looks for a sailing time on the same story in print and online. Changing
where the paper hangs or how much room the browser has makes the difference visible.
Choose the examples and the interaction to suit the term. A physical object can be
an interface. The same two interfaces can illustrate several different observations.

- Use one folder per term beside this file. Its lowercase hyphenated name is the permanent link fragment.
- Write the term, definition, two interfaces, observation, implication and search words
  in [`entry.json`](above-the-fold/entry.json). Make the comparison understandable from
  the text alone. Check the glossary for an existing entry before adding a term.
- Draw [`preview.svg`](above-the-fold/preview.svg) at 334 × 128, one example in each
  167 × 128 half. Phones stack the left half above the right, so keep the telling
  detail legible within each half. The SVG's `<title>` supplies the alt text.
- In [`demo.html`](above-the-fold/demo.html), `$first` and `$second` give the interface
  names. Both the demo and preview can include a shared drawing such as `ferry.svg`
  with `$ferry`. Use `$$` for a literal dollar sign.
  Keep IDs and form groups distinct across entries.
- Optional `demo.css` and `demo.js` live in `site/idioms/<term>/`. Scope the styles
  and interactions to that entry. The script loads when the reader opens the entry.
  All assets are local.

From the repository root run `python3 idioms/build.py`. It writes the alphabetized
`site/idioms/index.html`, `site/idioms/glossary.json` and each `site/idioms/<term>/preview.svg`.
Commit these with the source. The machines serve `site/` from main.
