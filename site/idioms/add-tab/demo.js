const demo = document.querySelector("#add-tab .sketchbooks");

for (const book of demo.querySelectorAll("figure")) {
  const strip = book.querySelector(".sheets");
  const boat = strip.lastElementChild;
  const page = book.querySelector(".page");
  const note = book.querySelector('[role="status"]');

  let active = boat;
  function select(sheet) {
    active.setAttribute("aria-pressed", "false");
    active = sheet;
    active.setAttribute("aria-pressed", "true");
    const blank = sheet.querySelector("use").getAttribute("href") === "#sketch-blank";
    page.classList.toggle("blank", blank);
    page.replaceChildren(sheet.firstElementChild.cloneNode(true));
    note.textContent = strip.childElementCount + " tabs. " + sheet.getAttribute("aria-label") + " is open.";
    const offset = sheet.offsetLeft;
    if (offset < strip.scrollLeft) strip.scrollLeft = offset;
    else if (offset + sheet.offsetWidth > strip.scrollLeft + strip.clientWidth) {
      strip.scrollLeft = offset + sheet.offsetWidth - strip.clientWidth;
    }
  }

  strip.addEventListener("click", event => {
    const sheet = event.target.closest("button");
    if (sheet) select(sheet);
  });
  book.querySelector(".plus").addEventListener("click", () => {
    const sheet = boat.cloneNode(true);
    sheet.setAttribute("aria-label", "Blank page " + (strip.childElementCount - 1));
    sheet.querySelector("use").setAttribute("href", "#sketch-blank");
    strip.append(sheet);
    select(sheet);
  });
  demo.querySelector(".reset").addEventListener("click", () => {
    while (strip.lastElementChild !== boat) strip.lastElementChild.remove();
    select(boat);
  });
}
