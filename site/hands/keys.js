const layout = ['qwertyuiop', 'asdfghjkl', 'zxcvbnm'];
export const keys = new Map();
layout.forEach((row, y) => Array.from(row, (key, x) => keys.set(key, {
  x: x + [0, .5, 1.5][y], y, side: x < 5 ? 'left' : 'right'
})));

export function compare(before, after) {
  const letters = word => word.toLowerCase().replace(/[^a-z]/g, '');
  const a = letters(before), b = letters(after);
  const costs = Array.from({ length: a.length + 1 }, () => []);
  for (let i = a.length; i >= 0; --i) {
    for (let j = b.length; j >= 0; --j) {
      if (i === a.length) costs[i][j] = b.length - j;
      else if (j === b.length) costs[i][j] = a.length - i;
      else costs[i][j] = Math.min(costs[i + 1][j + 1] + (a[i] === b[j] ? 0 : 1),
        costs[i + 1][j] + 1, costs[i][j + 1] + 1);
    }
  }
  let i = 0, j = 0;
  const pairs = [];
  while (i < a.length || j < b.length) {
    if (i < a.length && j < b.length && costs[i][j] === costs[i + 1][j + 1] + (a[i] === b[j] ? 0 : 1))
      pairs.push([a[i++], b[j++]]);
    else if (i < a.length && costs[i][j] === 1 + costs[i + 1][j]) pairs.push([a[i++], '']);
    else pairs.push(['', b[j++]]);
  }
  return pairs;
}

export function changes(pairs) {
  return pairs.filter(([a,b]) => a !== b).map(([a,b]) => {
    const start = keys.get(a), end = keys.get(b);
    const description = !a ? 'added ' + b + ' (' + end.side + ')' :
      !b ? 'lost ' + a + ' (' + start.side + ')' :
      a + ' → ' + b + ' (' + (start.side === end.side ? 'both ' + start.side : start.side + ' → ' + end.side) + ')';
    return { a, b, description, distance: a && b ? Math.hypot(start.x - end.x, start.y - end.y) : null };
  });
}
