// A plain link still opens just the story without JavaScript or clipboard access.
for (const link of document.querySelectorAll(".share")) {
  if (!navigator.share && !navigator.clipboard) continue;
  const label = navigator.share ? "Share story" : "Copy story link";
  link.textContent = label;
  link.setAttribute("aria-live", "polite");
  link.addEventListener("click", async event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    const url = link.href;
    try {
      if (navigator.share) {
        const title = link.closest("article").querySelector("h1, h2").textContent;
        await navigator.share({title, url});
      } else {
        await navigator.clipboard.writeText(url);
        link.textContent = "Link copied";
        setTimeout(() => link.textContent = label, 2400);
      }
    } catch (error) {
      if (error.name !== "AbortError") window.location.assign(url);
    }
  });
}
