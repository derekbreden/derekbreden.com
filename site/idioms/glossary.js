function followLink() {
  const article = document.getElementById(location.hash.slice(1));
  if (article?.matches("main > article")) article.querySelector("details").open = true;
}

for (const entry of document.querySelectorAll("article > details")) {
  const article = entry.parentElement;
  const summary = entry.querySelector("summary");
  let tileTop;
  summary.addEventListener("click", () => {
    if (!entry.open) tileTop = summary.getBoundingClientRect().top;
  });
  entry.addEventListener("toggle", () => {
    const inGrid = getComputedStyle(article.parentElement).display === "grid";
    if (entry.open) {
      if (entry.dataset.module) import(entry.dataset.module);
      if (inGrid) summary.scrollIntoView({ block: "start" });
      return;
    }
    if (location.hash === "#" + article.id) {
      history.replaceState(history.state, "", location.pathname + location.search);
    }
    if (inGrid && tileTop != null) {
      window.scrollBy(0, summary.getBoundingClientRect().top - tileTop);
    } else {
      summary.scrollIntoView({ block: "nearest" });
    }
    tileTop = undefined;
  });
  entry.querySelector(".entry-actions button").addEventListener("click", () => {
    entry.open = false;
    summary.focus({ preventScroll: true });
  });
}

window.addEventListener("hashchange", followLink);
followLink();
