const demo = document.querySelector("#above-the-fold .fold");
const viewport = demo.querySelector(".viewport");
const height = demo.querySelector('[name="height"]');
const grip = demo.querySelector(".grip");
const status = demo.querySelector('[role="status"]');
const adaptive = demo.querySelector('[value="adaptive"]');
const headline = demo.querySelector('[name="headline"]');
const lead = viewport.querySelector(".lead");

function firstLook() {
  viewport.scrollTop = 0;
  viewport.classList.remove("time-first");
  const bottom = viewport.getBoundingClientRect().bottom;
  if (adaptive.checked && !headline.checked && lead.getBoundingClientRect().bottom > bottom) {
    viewport.classList.add("time-first");
  }
  const time = viewport.querySelector(headline.checked ? ".headline mark" : ".lead mark");
  const visible = time.getBoundingClientRect().bottom <= bottom;
  const result = visible ? "7 a.m. is visible without scrolling." : "Scroll to see the sailing time.";
  if (status.textContent !== result) status.textContent = result;
}

function resize() {
  viewport.style.setProperty("--height", height.value + "cqw");
  firstLook();
}

demo.addEventListener("input", event => {
  if (event.target.name !== "delivery") resize();
});
new ResizeObserver(firstLook).observe(viewport);
resize();

grip.addEventListener("pointerdown", event => {
  grip.setPointerCapture(event.pointerId);
  const start = event.clientY;
  const initial = height.valueAsNumber;
  const unit = viewport.getBoundingClientRect().width / 100;
  grip.onpointermove = move => {
    height.value = initial + (move.clientY - start) / unit;
    resize();
  };
});
grip.addEventListener("lostpointercapture", () => { grip.onpointermove = null; });
