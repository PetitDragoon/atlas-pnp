"use strict";
/* Contrôle géométrique de la carte des cycles.
   Rejoue carte.js avec un DOM factice, puis vérifie sur les tracés calculés :
   - qu’aucun tronçon horizontal ou vertical n’en recouvre un autre, sauf les troncs communs
     d’un cycle très repris (même origine ou même arrivée) ;
   - qu’aucun trait ne passe sur un point qui n’est pas l’une de ses extrémités ;
   - que deux points restent séparés d’au moins 26 unités ;
   - qu’aucune déclaration globale de carte.js ne heurte une propriété de window (top, name…).
   Usage : node controle_geometrie.js [donnees.js | --synthetique N GRAINE]
   Sortie : une ligne JSON. Code de retour 1 si un défaut est trouvé. */
const fs = require("fs"), path = require("path"), vm = require("vm");

const ICI = __dirname;
const source = fs.readFileSync(path.join(ICI, "carte.js"), "utf8");
const [, , argument = path.join(ICI, "donnees.js"), taille = "300", graine = "7"] = process.argv;

// Propriétés de window qu’une déclaration let, const ou class de premier niveau ne peut pas reprendre.
const RESERVES = new Set(["top", "parent", "self", "window", "frames", "length", "name", "status",
  "origin", "opener", "closed", "location", "history", "document", "navigator", "screen", "event",
  "external", "crypto", "performance", "localStorage", "sessionStorage", "customElements"]);
const globales = [...source.matchAll(/^(?:let|const|class)\s+([^=;]+?)\s*(?:=|;|\{)/gm)]
  .flatMap(m => m[1].split(",").map(s => s.trim().split(/[\s=]/)[0].replace(/[{}[\]]/g, "")))
  .filter(Boolean);
const collisions = globales.filter(nom => RESERVES.has(nom));

function factice() {
  return new Proxy(function () {}, {
    get(cible, cle) {
      if (cle === Symbol.toPrimitive) return () => "";
      if (cle === "clientWidth" || cle === "offsetWidth") return 1000;
      if (!(cle in cible)) cible[cle] = factice();
      return cible[cle];
    },
    set(cible, cle, valeur) { cible[cle] = valeur; return true; },
    apply() { return factice(); },
  });
}
const contexte = {
  window: { location: { hash: "" }, matchMedia: () => ({ matches: false }), addEventListener() {}, scrollTo() {} },
  document: { querySelector: () => factice() },
  Intl, console,
};
vm.createContext(contexte);

function synthetique(n, germe) {
  const themes = ["sat", "circuits", "glace", "lampes", "socle"];
  let s = germe;
  const hasard = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const cycles = [];
  for (let id = 1; id <= n; id++) {
    const axe = themes[Math.floor(hasard() ** 1.3 * 5)];
    const parents = [], liens = {};
    const memes = cycles.filter(c => c.axe === axe);
    if (memes.length && hasard() < .85) {
      const p = memes[memes.length - 1 - Math.floor(hasard() ** 2 * Math.min(memes.length, 12))];
      parents.push(p.id); liens[p.id] = { type: "suite" };
    }
    for (let k = 0; k < 3; k++) if (cycles.length && hasard() < .3) {
      const p = cycles[Math.floor(hasard() * cycles.length)];
      if (!parents.includes(p.id)) { parents.push(p.id); liens[p.id] = { type: hasard() < .6 ? "methode" : "suite" }; }
    }
    cycles.push({ id, axe, parents, liens, titre: "Cycle " + id, clos: true, question: "", resultat: "",
      depots: [], direction: "transversal", phase: 8 });
  }
  return { cycles, actualise: "2026-01-01" };
}

if (argument === "--synthetique") contexte.window.CARTE = synthetique(Number(taille), Number(graine));
else vm.runInContext(fs.readFileSync(argument, "utf8"), contexte);
vm.runInContext(source + "\n;globalThis.__carte = {point, edgePath, cycles, W, H};", contexte);
const { point, edgePath, cycles, W, H } = contexte.__carte;

// Les coins arrondis sont remplacés par leur corde : seuls les tronçons droits comptent.
function troncons(d) {
  const jetons = d.match(/[MLQ]|-?\d+(?:\.\d+)?/g), points = [];
  for (let i = 0; i < jetons.length;) {
    if (jetons[i++] === "Q") i += 2;
    points.push([+jetons[i++], +jetons[i++]]);
  }
  return points.slice(1).map((p, i) => [points[i], p]);
}
const liens = cycles.flatMap(c => c.parents.map(p => ({ de: p, vers: c.id, cle: p + "-" + c.id,
  troncons: troncons(edgePath.get(p + "-" + c.id)) })));
const defauts = [], categories = {superposition: 0, traversee: 0, proches: 0, globale: 0};
const signaler = (categorie, texte) => {categories[categorie]++; defauts.push(texte);};
let troncsCommuns = 0;

const sens = ([a, b]) => Math.abs(a[0] - b[0]) < .6 ? "v" : Math.abs(a[1] - b[1]) < .6 ? "h" : null;
const droits = liens.flatMap(l => l.troncons.map(t => ({ l, t, o: sens(t) }))).filter(x => x.o);
for (let i = 0; i < droits.length; i++) for (let j = i + 1; j < droits.length; j++) {
  const A = droits[i], B = droits[j];
  if (A.l === B.l || A.o !== B.o) continue;
  const [fixe, long] = A.o === "h" ? [1, 0] : [0, 1];
  if (Math.abs(A.t[0][fixe] - B.t[0][fixe]) > 1.5) continue;
  const [a1, a2] = [A.t[0][long], A.t[1][long]].sort((x, y) => x - y);
  const [b1, b2] = [B.t[0][long], B.t[1][long]].sort((x, y) => x - y);
  const commun = Math.min(a2, b2) - Math.max(a1, b1);
  if (commun <= 2) continue;
  // Deux traits issus du même point se rejoignent sous son disque.
  const extremites = [A.l.de, A.l.vers].filter(id => id === B.l.de || id === B.l.vers);
  const milieu = [(A.t[0][0] + A.t[1][0]) / 2, (A.t[0][1] + A.t[1][1]) / 2];
  if (extremites.length && commun < 12 && extremites.some(id =>
    Math.hypot(point.get(id).x - milieu[0], point.get(id).y - milieu[1]) < 12 + commun)) continue;
  if (A.o === "v" && (A.l.de === B.l.de || A.l.vers === B.l.vers)) { troncsCommuns++; continue; }
  signaler("superposition", `superposition ${A.l.cle} / ${B.l.cle} sur ${commun.toFixed(1)}`);
}
for (const l of liens) for (const c of cycles) {
  if (c.id === l.de || c.id === l.vers) continue;
  const p = point.get(c.id);
  if (l.troncons.some(([a, b]) => {
    const dx = b[0] - a[0], dy = b[1] - a[1], carre = dx * dx + dy * dy || 1;
    const t = Math.max(0, Math.min(1, ((p.x - a[0]) * dx + (p.y - a[1]) * dy) / carre));
    return Math.hypot(a[0] + t * dx - p.x, a[1] + t * dy - p.y) < 12;
  })) signaler("traversee", `le lien ${l.cle} passe sur le point ${c.id}`);
}
const positions = cycles.map(c => [c.id, point.get(c.id)]);
for (let i = 0; i < positions.length; i++) for (let j = i + 1; j < positions.length; j++) {
  const [u, p] = positions[i], [v, q] = positions[j];
  if (Math.hypot(p.x - q.x, p.y - q.y) < 26) signaler("proches", `points ${u} et ${v} trop proches`);
}
for (const nom of collisions) signaler("globale", `la déclaration globale « ${nom} » heurte window.${nom}`);

console.log(JSON.stringify({ cycles: cycles.length, liens: liens.length, largeur: W, hauteur: H,
  troncsCommuns, defauts: defauts.length, categories, exemples: defauts.slice(0, 10) }));
process.exitCode = defauts.length ? 1 : 0;
