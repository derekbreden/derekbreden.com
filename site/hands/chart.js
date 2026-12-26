import { keys, compare, changes } from './keys.js';

const byId = id => document.getElementById(id);
const before = byId('before'), after = byId('after');
const examples = [
  ['tangent', 'target'],
  ['Get', 'Git', 'claude/34b381e9-5365-42b0-8147-1bba499ba381#turn-108'],
  ['shelly', 'shell', 'claude/f44c7a91-cf74-4933-9ac2-c9ee21d33ded#turn-184'],
  ['without', 'with', 'antigravity/3aa92b71-7d1b-46ff-b5a7-ccc7be3879c5#turn-699'],
];

function element(tag, parent, text = '') {
  const el = document.createElement(tag);
  el.textContent = text;
  parent.append(el);
  return el;
}
function drawBoard(edits) {
  const board = byId('board');
  board.replaceChildren();
  const add = (name, attrs, parent = board) => {
    const el = document.createElementNS(board.namespaceURI, name);
    for (const [key, value] of Object.entries(attrs)) el.setAttribute(key, value);
    parent.append(el);
    return el;
  };
  const xy = key => [25 + 50 * key.x, 26 + 52 * key.y];
  const active = new Set(edits.flatMap(edit => [edit.a, edit.b]));
  for (const [letter, key] of keys) {
    const [x,y] = xy(key);
    const side = 'var(--' + key.side + ')';
    const fill = key.side === 'left' ? 'var(--lt)' : 'var(--rt)';
    const marked = active.has(letter);
    add('rect', {x:x-22, y:y-22, width:44, height:44, rx:7, fill:marked ? side : fill});
    add('text', {x, y:y+7, fill:marked ? 'var(--paper)' : side}).textContent = letter.toUpperCase();
  }
  const marker = add('marker', {id:'point',viewBox:'0 0 10 10',refX:8,refY:5,markerWidth:4,markerHeight:4,orient:'auto'});
  add('path', {d:'M0,0 L10,5 L0,10 Z',fill:'var(--ink)'}, marker);
  for (const change of edits) {
    const [x,y] = xy(keys.get(change.a || change.b));
    if (change.distance === null) {
      add('circle',{cx:x+17,cy:y-15,r:10,fill:'var(--gold)'});
      add('text',{x:x+17,y:y-9,fill:'#191914'}).textContent = change.a ? '−' : '+';
    } else {
      const [u,v] = xy(keys.get(change.b));
      const d = Math.hypot(u-x, v-y);
      const ux = (u-x)/d, uy = (v-y)/d;
      const line = {x1:x+ux*14, y1:y+uy*14, x2:u-ux*15, y2:v-uy*15};
      add('line',{...line,stroke:'var(--paper)','stroke-width':7});
      add('line',{...line,stroke:'var(--ink)','stroke-width':3,'marker-end':'url(#point)'});
    }
  }
}
function update() {
  const pairs = compare(before.value, after.value);
  const edits = changes(pairs);
  drawBoard(edits);
  byId('spelling').replaceChildren();
  for (const [a,b] of pairs) {
    const part = element('span',byId('spelling'));
    if (a !== b) part.className = 'marked';
    for (const k of [a,b]) element('b',part,k || '·').className = keys.get(k)?.side || '';
  }
  byId('result').textContent = edits.length ? edits.map(e => e.description).join(' · ') :
    pairs.length ? 'Same letters in the same order.' : 'Enter letters to compare.';
  const measures = edits.filter(e => e.distance !== null);
  byId('distance').textContent = measures.length ? measures.map(e =>
    e.a.toUpperCase() + ' to ' + e.b.toUpperCase() + ' is ' + +e.distance.toFixed(1) +
    (e.distance === 1 ? ' key width.' : ' key widths.')).join(' ') :
    edits.length ? 'No letter changed into another.' : '';
  document.querySelectorAll('.example button').forEach((button,i) => {
    button.setAttribute('aria-pressed',before.value === examples[i][0] && after.value === examples[i][1]);
  });
}
function set(a,b) {
  before.value = a;
  after.value = b;
  update();
}
for (const [a,b,link] of examples) {
  const item = element('div',byId('examples'));
  item.className = 'example';
  const show = element('button',item);
  for (const text of [a,'→',b]) element('span',show,text);
  const edits = changes(compare(a,b));
  element('small',show,edits.map(e => e.description).join(' · '));
  show.onclick = () => {
    set(a,b);
    if (before.getBoundingClientRect().top < 12) before.parentElement.scrollIntoView({block:'start'});
  };
  if (link) element('a',item,'Source ↗').href = '../transcripts/s/' + link;
}
before.addEventListener('input',update);
after.addEventListener('input',update);
byId('swap').onclick = () => set(after.value,before.value);
update();
