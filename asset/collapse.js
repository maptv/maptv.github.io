// Partly collapsed tables: in a div with the .collapsible class, rows whose
// cells contain an element with the .more class stay hidden until the reader
// presses the toggle button added below the table. Without JavaScript (or in
// print) every row is shown, because only this script adds .collapsed.
// Any table partial can load this file; it skips tables it already set up.
(() => {
  const setup = () => {
    document.querySelectorAll(".collapsible").forEach((div) => {
      if (div.dataset.collapsibleReady) return;
      const table = div.querySelector("table");
      if (!table) return;
      const rows = [...table.querySelectorAll("tbody tr")];
      const extra = rows.filter((tr) => tr.querySelector(".more"));
      if (!extra.length) return;
      div.dataset.collapsibleReady = "1";
      extra.forEach((tr) => tr.classList.add("more-row"));
      div.classList.add("collapsed");
      const button = document.createElement("button");
      button.type = "button";
      button.className = "collapse-toggle";
      if (table.id) button.setAttribute("aria-controls", table.id);
      const update = () => {
        const open = !div.classList.contains("collapsed");
        button.textContent = open ? "Show fewer" : `Show all ${rows.length} rows`;
        button.setAttribute("aria-expanded", String(open));
      };
      button.addEventListener("click", () => {
        div.classList.toggle("collapsed");
        update();
      });
      update();
      table.after(button);
    });
  };
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", setup);
  } else {
    setup();
  }
})();
