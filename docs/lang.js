"use strict";
(() => {
  const button = document.querySelector("a.lang");
  const target = new URL(button.href);
  const graph = window.atelier;
  if (graph) {
    const match = /^#note-(\d+)$/.exec(location.hash);
    if (match && graph.N[Number(match[1])]) graph.selectionner(Number(match[1]), true);
    window.atlasFragment = () => graph.etat.sel === null ? "" : "#note-" + graph.etat.sel;
  }

  // Only share public identifiers. Search text stays in the current page.
  function sync() {
    target.hash = window.atlasFragment?.() ?? location.hash;
    button.href = target.href;
  }
  for (const event of ["pointerenter", "focus", "click", "contextmenu", "auxclick"]) {
    button.addEventListener(event, sync);
  }
  window.addEventListener("hashchange", sync);
  sync();
})();
