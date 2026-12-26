// Keep the text and individual folds usable without JavaScript.
const bar = document.querySelector('.reader');
const folds = [...document.querySelectorAll('details')];
const buttons = [...bar.querySelectorAll('button[data-depth]')];
bar.hidden = false;

function levelOf(fold) {
  return fold.classList.contains('chapter') ? 1 : 2;
}

function indicateDepth() {
  for (const button of buttons) {
    const level = Number(button.dataset.depth);
    const match = folds.every(fold => fold.open === (levelOf(fold) <= level));
    button.setAttribute('aria-pressed', String(match));
  }
}

function goTo(fold) {
  fold.querySelector('summary').focus({ preventScroll: true });
  fold.scrollIntoView({ block: 'start' });
}

for (const fold of folds) {
  fold.addEventListener('toggle', indicateDepth);
  const close = document.createElement('button');
  close.type = 'button';
  close.className = 'up';
  close.textContent = levelOf(fold) === 1 ? '↑ Back to outline' : '↑ Fold this passage';
  close.addEventListener('click', () => {
    fold.open = false;
    goTo(fold);
  });
  (fold.querySelector(':scope > .text') || fold).append(close);
}

// Anchor a change in reading depth to the chapter currently under the bar.
for (const button of buttons) {
  button.addEventListener('click', () => {
    const level = Number(button.dataset.depth);
    const edge = bar.getBoundingClientRect().bottom;
    const current = document.querySelector('article');
    const anchor = current.getBoundingClientRect().top < edge - 1
      ? [...document.querySelectorAll('.chapter, aside')].find(el => el.getBoundingClientRect().bottom > edge)
      : null;
    for (const fold of folds) fold.open = levelOf(fold) <= level;
    if (anchor) anchor.scrollIntoView({ block: 'start' });
    indicateDepth();
  });
}

function revealLink() {
  const anchor = document.getElementById(location.hash.slice(1));
  const target = anchor?.closest('details');
  if (!target) return;
  // A story can continue in a second chapter. Open both passages in place.
  const next = anchor.dataset.alsoOpen && document.getElementById(anchor.dataset.alsoOpen);
  for (const fold of folds) {
    if (fold.contains(target) || (next && fold.contains(next))) fold.open = true;
  }
  goTo(target);
}
window.addEventListener('hashchange', revealLink);
window.addEventListener('load', revealLink, { once: true });
document.addEventListener('click', event => {
  const link = event.target.closest('a[href^="#"]');
  if (link && link.hash === location.hash) revealLink();
});
indicateDepth();

let beforePrint;
window.addEventListener('beforeprint', () => {
  beforePrint = folds.filter(fold => fold.open);
  for (const fold of folds) fold.open = true;
});
window.addEventListener('afterprint', () => {
  if (beforePrint) for (const fold of folds) fold.open = beforePrint.includes(fold);
  beforePrint = undefined;
});
