const experiment = document.querySelector('#experiment');
const left = document.querySelector('#left');
const right = document.querySelector('#right');
const result = document.querySelector('#result');
const count = document.querySelector('#count');
const reset = experiment.querySelector('button');
const original = document.querySelector('.sample').textContent;
const nameAlone = original.slice(left.options[0].value.length, -right.options[0].value.length);

function compare() {
  const line = left.value + nameAlone + right.value;
  const side = line.length / 2 - 1;
  const middle = document.createElement('mark');
  middle.textContent = line.slice(side, side + 2);
  result.replaceChildren(line.slice(0, side), middle, line.slice(side + 2));
  count.textContent = side + ' letters on either side of “' + middle.textContent + '”';
  reset.disabled = line === original;
}

left.addEventListener('change', compare);
right.addEventListener('change', compare);
reset.addEventListener('click', () => {
  left.selectedIndex = right.selectedIndex = 0;
  left.focus({ preventScroll: true });
  compare();
});
window.addEventListener('pageshow', compare);
compare();
experiment.hidden = false;
