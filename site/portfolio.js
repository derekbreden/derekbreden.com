const clock = document.querySelector(".location time");
const local = new Intl.DateTimeFormat("en-US", {
  timeZone: "America/Chicago", hour: "numeric", minute: "2-digit"
});
function showTime() {
  const now = new Date();
  clock.dateTime = now.toISOString();
  clock.textContent = local.format(now);
  clock.hidden = false;
  setTimeout(showTime, 60000 - now.getTime() % 60000);
}
showTime();

const gallery = document.querySelector(".gallery");
const entries = Array.from(gallery.querySelectorAll("[data-shelves]"));
const total = gallery.querySelector("sup");
const statusLine = gallery.querySelector('[role="status"]');

function options(attribute, choose) {
  const buttons = gallery.querySelectorAll(`[data-${attribute}]`);
  for (const button of buttons) {
    button.addEventListener("click", () => {
      for (const other of buttons) other.setAttribute("aria-pressed", other === button);
      choose(button.dataset[attribute]);
    });
  }
}

options("layout", layout => gallery.classList.toggle("list", layout === "list"));
options("filter", name => {
  let count = 0;
  for (const item of entries) {
    item.hidden = name !== "all" && !item.dataset.shelves.split(" ").includes(name);
    if (!item.hidden) count++;
  }
  total.textContent = count;
  statusLine.textContent = `${count} ${name === "all" ? "" : name} project${count === 1 ? "" : "s"}`;
});

document.documentElement.classList.add("js");

const story = document.getElementById("studio");
if (typeof HTMLDialogElement !== "undefined") makePlayer(story);

function makePlayer(story) {
  const dialog = document.createElement("dialog");
  dialog.setAttribute("aria-labelledby", "studio-title");
  dialog.append(story);
  document.body.append(dialog);

  const toggle = story.querySelector(".toggle");
  const back = story.querySelector(".back");
  const forward = story.querySelector(".forward");
  const counter = story.querySelector(".counter");
  const track = story.querySelector(".track");
  const scenes = [...story.querySelectorAll(".story > li")];
  const motion = matchMedia("(prefers-reduced-motion: reduce)");
  const steps = scenes.map((scene, index) => {
    const room = document.querySelector(`.studio-${scene.dataset.room}`);
    scene.querySelector(".actor").append(room.cloneNode(true));
    const step = document.createElement("button");
    step.setAttribute("aria-label", `${index + 1}. ${scene.getAttribute("aria-label")}`);
    step.addEventListener("click", () => seek(index));
    step.append(document.createElement("span"));
    track.append(step);
    return step;
  });
  const last = scenes.length - 1;
  let current = 0;
  let progress = 0;
  let frame;
  let then;

  function paintProgress() {
    steps[current].firstChild.style.transform = `scaleX(${progress})`;
  }

  function show(index, still = false) {
    story.classList.toggle("still", still);
    current = index;
    progress = 0;
    scenes.forEach((scene, i) => {
      scene.hidden = i !== index;
      steps[i].setAttribute("aria-current", i === index ? "step" : "false");
      steps[i].firstChild.style.transform = i < index ? "scaleX(1)" : "scaleX(0)";
    });
    counter.textContent = `${index + 1} / ${scenes.length}`;
    back.disabled = index === 0;
    forward.disabled = index === last;
    dialog.scrollTop = 0;
  }

  function tick(now) {
    progress += (now - then) / (Number(scenes[current].dataset.time) * 1000);
    then = now;
    if (progress >= 1) {
      if (current < last) show(current + 1);
      else {
        progress = 1;
        paintProgress();
        play(false);
        return;
      }
    }
    paintProgress();
    frame = requestAnimationFrame(tick);
  }

  function play(running) {
    cancelAnimationFrame(frame);
    if (running) {
      if (progress === 1) show(0);
      story.classList.remove("still");
      then = performance.now();
      frame = requestAnimationFrame(tick);
    }
    story.classList.toggle("is-paused", !running);
    toggle.setAttribute("aria-label", running ? "Pause story" : progress === 1 ? "Replay story" : "Play story");
    toggle.querySelector("use").setAttribute("href", running ? "#pause" : "#play");
  }

  function seek(index) {
    if (index < 0 || index > last) return;
    show(index, true);
    play(false);
  }

  function switchPlayback() {
    play(story.classList.contains("is-paused"));
  }

  story.querySelector(".story").setAttribute("aria-live", "polite");
  toggle.addEventListener("click", switchPlayback);
  back.addEventListener("click", () => seek(current - 1));
  forward.addEventListener("click", () => seek(current + 1));
  story.querySelector(".exit").addEventListener("click", closeStory);
  dialog.addEventListener("cancel", event => {
    event.preventDefault();
    closeStory();
  });
  dialog.addEventListener("click", event => {
    if (event.target === dialog) closeStory();
  });
  dialog.addEventListener("keydown", event => {
    if (event.altKey || event.metaKey || event.ctrlKey) return;
    if (event.key === "ArrowLeft") seek(current - 1);
    else if (event.key === "ArrowRight") seek(current + 1);
    else if (event.key === " " && event.target === dialog) switchPlayback();
    else return;
    event.preventDefault();
  });
  document.addEventListener("visibilitychange", () => {
    if (document.hidden && dialog.open) play(false);
  });
  motion.addEventListener("change", () => {
    if (motion.matches && dialog.open) play(false);
  });

  function openStory() {
    show(0, motion.matches);
    dialog.showModal();
    play(!motion.matches);
  }
  for (const link of document.querySelectorAll('a[href="#studio"]')) {
    link.setAttribute("aria-haspopup", "dialog");
    link.addEventListener("click", event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      history.pushState({story: true}, "", "#studio");
      openStory();
    });
  }
  function closeStory() {
    play(false);
    dialog.close();
    if (location.hash !== "#studio") return;
    if (history.state?.story) history.back();
    else history.replaceState(null, "", location.pathname + location.search);
  }
  window.addEventListener("popstate", () => {
    if (location.hash === "#studio") {
      if (!dialog.open) openStory();
    } else if (dialog.open) closeStory();
  });
  if (location.hash === "#studio") openStory();
}
