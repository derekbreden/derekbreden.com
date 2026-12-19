function followLink() {
  const article = document.getElementById(location.hash.slice(1));
  if (article?.matches("main > article")) article.querySelector("details").open = true;
}

for (const entry of document.querySelectorAll("article > details")) {
  const article = entry.parentElement;
  const summary = entry.querySelector("summary");
  entry.addEventListener("toggle", () => {
    if (entry.open) {
      if (entry.dataset.module) import(entry.dataset.module);
      const { top, bottom } = summary.getBoundingClientRect();
      if (top > 0 && top < window.innerHeight && bottom + 240 > window.innerHeight) {
        summary.scrollIntoView({ block: "start" });
      }
    } else if (location.hash === "#" + article.id) {
      history.replaceState(history.state, "", location.pathname + location.search);
    }
  });
  entry.querySelector(".entry-actions button").addEventListener("click", () => {
    entry.open = false;
    summary.focus({ preventScroll: true });
    summary.scrollIntoView({ block: "nearest" });
  });
}

window.addEventListener("hashchange", followLink);
followLink();
