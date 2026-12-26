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

// The zip is made again every few hours, so its date and size come from the one there is now.
fetch("/derekbreden.zip.json").then(answer => answer.json()).then(zip => {
  const day = new Date(`${zip.as_of}T12:00`).toLocaleDateString("en-US", {month: "short", day: "numeric", year: "numeric"});
  document.querySelector(".zip small").textContent = `as of ${day} · ${Math.round(zip.bytes / 1e6)}\u00a0MB`;
}).catch(() => {});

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
if (typeof HTMLDialogElement !== "undefined") makeDialog(story);

function makeDialog(story) {
  const dialog = document.createElement("dialog");
  dialog.setAttribute("aria-labelledby", "studio-title");
  dialog.append(story);
  document.body.append(dialog);

  story.querySelector(".exit").addEventListener("click", closeStory);
  dialog.addEventListener("cancel", event => {
    event.preventDefault();
    closeStory();
  });
  dialog.addEventListener("click", event => {
    if (event.target === dialog) closeStory();
  });
  const tour = document.querySelector(".tour");
  tour.setAttribute("aria-haspopup", "dialog");
  tour.addEventListener("click", event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    history.pushState({story: true}, "", "#studio");
    dialog.showModal();
  });
  function closeStory() {
    dialog.close();
    if (location.hash !== "#studio") return;
    if (history.state?.story) history.back();
    else history.replaceState(null, "", location.pathname + location.search);
  }
  window.addEventListener("popstate", () => {
    if (location.hash === "#studio") {
      if (!dialog.open) dialog.showModal();
    } else if (dialog.open) closeStory();
  });
  if (location.hash === "#studio") dialog.showModal();
}
