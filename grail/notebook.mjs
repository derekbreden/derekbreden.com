// The notebook every page is drawn into: a large plain notebook, 13 by 21 cm, 240 pages.
export const NOTEBOOK = {
  pages: 240,
  width: 130,
  height: 210,
  // Where something was set down on a page: x and y of its middle and its width, all in
  // percent of the page. It soaks through to the other side of the leaf.
  stains: [{ page: 3, x: 97, y: 5, size: 54 }],
}
