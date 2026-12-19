// Atelier 3D du second cerveau — rendu Three.js à positions précalculées (aucune simulation de forces).
import * as THREE from 'three';
import { OrbitControls } from './vendor/OrbitControls.js';

const A = window.ATELIER;
const N = A.notes, G = A.groupes, n = N.length;
const $ = (s) => document.querySelector(s);
const norm = (s) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
const fmt = (x) => x.toLocaleString('fr-FR');

// ——— palette des groupes : 10 teintes tirées d'Okabe-Ito et de Paul Tol (lisibles par les daltoniens), éclaircies pour
// le fond sombre ; attribuées de proche en proche pour que deux groupes voisins dans l'espace n'aient jamais la même
// teinte, en prenant à chaque fois la moins utilisée
const TEINTES = ['#56B4E9', '#E69F00', '#F0E442', '#2BC48F', '#CC79A7', '#E5734A', '#9DA7F5', '#BBCC33', '#E8E8E8', '#FFAABB'];
const usage = Object.fromEntries(TEINTES.map((t) => [t, 0]));
{
  const c = G.map((g) => new THREE.Vector3(...g.centre3));
  const ordre = G.map((_, i) => i).sort((a, b) => G[b].taille - G[a].taille);
  for (const i of ordre) {
    const proches = G.map((_, j) => j).filter((j) => j !== i).sort((a, b) => c[i].distanceTo(c[a]) - c[i].distanceTo(c[b])).slice(0, 6);
    const prises = new Set(proches.map((j) => G[j].teinte).filter(Boolean));
    const libres = TEINTES.filter((t) => !prises.has(t));
    G[i].teinte = (libres.length ? libres : TEINTES).reduce((m, t) => (usage[t] < usage[m] ? t : m));
    usage[G[i].teinte]++;
  }
}
const GRIS_HUB = new THREE.Color('#5d6574');

// ——— structures
const explicite = Array.from({ length: n }, () => new Set());
for (const [a, b] of A.explicites) { explicite[a].add(b); explicite[b].add(a); }
const semantique = Array.from({ length: n }, () => new Map());
for (const [a, b, s] of A.semantiques) { semantique[a].set(b, s); semantique[b].set(a, s); }
const base = (r) => r.split('/').pop().replace(/\.md$/, '');
const parent = (x) => x.s || (x.r.includes('/') ? x.r.split('/').slice(-2, -1)[0] : 'racine du coffre');
const compteNoms = {}; N.forEach((x) => { const b = base(x.r); compteNoms[b] = (compteNoms[b] || 0) + 1; });
N.forEach((x, i) => { x.i = i; x.nom = compteNoms[base(x.r)] > 1 ? `${parent(x)} › ${x.t}` : x.t; x.cle = norm(`${x.t} ${x.r}`); });

const REG = A.reglages || { titre: 'Atelier du second cerveau', surtitre: '', nom_obsidian: 'Second cerveau' };
$('h1').textContent = REG.titre; $('.sur').textContent = REG.surtitre; $('.sur').hidden = !REG.surtitre;
document.title = REG.surtitre ? `${REG.titre} — ${REG.surtitre}` : REG.titre;
$('#chiffres').innerHTML = `<b>${fmt(n)}</b> notes · <b>${fmt(A.explicites.length)}</b> liens éditoriaux · <b>${fmt(A.semantiques.length)}</b> proximités · <b>${fmt(A.ponts.length)}</b> ponts présentés · <b>${G.length}</b> groupes`;

// ——— scène
const canvas = $('#scene');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
const scene = new THREE.Scene();
scene.fog = new THREE.FogExp2(0x090c12, 0.0021);
const camera = new THREE.PerspectiveCamera(50, 1, 0.5, 2000);
camera.position.set(0, 40, 300);
const controls = new OrbitControls(camera, canvas);
controls.enableDamping = true; controls.dampingFactor = 0.08; controls.rotateSpeed = 0.55; controls.zoomSpeed = 0.8;
controls.minDistance = 8; controls.maxDistance = 650;
controls.autoRotate = !matchMedia('(prefers-reduced-motion: reduce)').matches; controls.autoRotateSpeed = 0.35;
canvas.addEventListener('pointerdown', () => { controls.autoRotate = false; });

const P = N.map((x) => new THREE.Vector3(...x.x));

// halos des groupes (régions)
function texturePoint(doux) {
  const c = document.createElement('canvas'); c.width = c.height = 128;
  const g = c.getContext('2d'), d = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  if (doux) { d.addColorStop(0, 'rgba(255,255,255,1)'); d.addColorStop(0.35, 'rgba(255,255,255,.35)'); d.addColorStop(1, 'rgba(255,255,255,0)'); }
  else { d.addColorStop(0, 'rgba(255,255,255,1)'); d.addColorStop(0.2, 'rgba(255,255,255,.9)'); d.addColorStop(0.5, 'rgba(255,255,255,.15)'); d.addColorStop(1, 'rgba(255,255,255,0)'); }
  g.fillStyle = d; g.fillRect(0, 0, 128, 128);
  return new THREE.CanvasTexture(c);
}
const texHalo = texturePoint(true), texEclat = texturePoint(false);
G.forEach((g) => {
  const m = N.filter((x) => x.g === g.id), c = new THREE.Vector3(...g.centre3);
  const r = Math.sqrt(m.reduce((s, x) => s + P[x.i].distanceToSquared(c), 0) / m.length);
  g.rayon = r;
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: texHalo, color: g.teinte, transparent: true, opacity: 0.075,
    depthWrite: false, blending: THREE.AdditiveBlending }));
  s.position.copy(c); s.scale.setScalar(r * 3.2); scene.add(s); g.halo = s;
});

// nœuds (maillage instancié)
const geo = new THREE.IcosahedronGeometry(1, 2);
const mat = new THREE.MeshBasicMaterial({ color: 0xffffff });
const noeuds = new THREE.InstancedMesh(geo, mat, n);
noeuds.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
const couleurBase = N.map((x) => x.h ? GRIS_HUB.clone() : new THREE.Color(G[x.g].teinte).multiplyScalar(x.b ? 0.72 : 1));
const taille = N.map((x) => x.h ? 0.6 : 0.7 + Math.min(1.3, Math.log1p(x.deg) * 0.28));
scene.add(noeuds);
// éclat additif sous chaque nœud : donne la profondeur lumineuse sans post-traitement
const eclatGeo = new THREE.BufferGeometry();
eclatGeo.setAttribute('position', new THREE.Float32BufferAttribute(P.flatMap((p) => [p.x, p.y, p.z]), 3));
eclatGeo.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(n * 3), 3));
const eclats = new THREE.Points(eclatGeo, new THREE.PointsMaterial({ map: texEclat, size: 7, vertexColors: true, transparent: true,
  opacity: 0.55, depthWrite: false, blending: THREE.AdditiveBlending, sizeAttenuation: true }));
scene.add(eclats);

// arêtes : segments groupés par nature
function segments(paires, couleur, opacite) {
  const g = new THREE.BufferGeometry();
  const m = new THREE.LineBasicMaterial({ color: couleur, transparent: true, opacity: opacite, depthWrite: false, blending: THREE.AdditiveBlending });
  const l = new THREE.LineSegments(g, m); l.userData.paires = paires; l.frustumCulled = false; scene.add(l); return l;
}
function remplir(ligne, filtre) {
  const pos = [];
  for (const p of ligne.userData.paires) if (filtre(p)) { const a = P[p[0]], b = P[p[1]]; pos.push(a.x, a.y, a.z, b.x, b.y, b.z); }
  ligne.geometry.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  ligne.geometry.computeBoundingSphere();
}
const lMoi = segments(A.explicites, 0x9fb4d6, 0.11);
const lMachine = segments(A.semantiques, 0x6fd3c1, 0.10);
const lPonts = segments(A.ponts.map((p) => [p.a, p.b]), 0xf0c46c, 0.22);
// Top 20 en arcs
const arcs = new THREE.Group(); scene.add(arcs);
const TOP = A.ponts.filter((p) => p.top).sort((a, b) => a.top - b.top);
function arc(a, b, couleur, opacite) {
  const pa = P[a], pb = P[b], mil = pa.clone().add(pb).multiplyScalar(0.5);
  const haut = mil.clone().normalize().multiplyScalar(pa.distanceTo(pb) * 0.28 + 6);
  const c = new THREE.QuadraticBezierCurve3(pa, mil.add(haut), pb);
  const l = new THREE.Line(new THREE.BufferGeometry().setFromPoints(c.getPoints(40)),
    new THREE.LineBasicMaterial({ color: couleur, transparent: true, opacity: opacite, depthWrite: false, blending: THREE.AdditiveBlending }));
  l.frustumCulled = false; return l;
}
TOP.forEach((p) => { const l = arc(p.a, p.b, 0xf0c46c, 0.75); l.userData.top = p.top; arcs.add(l); });

// surbrillance (sélection, chemin)
const lFocusMoi = segments([], 0xc9d6ee, 0.75), lFocusMachine = segments([], 0x8ff0dd, 0.8);
const chemin = new THREE.Group(); scene.add(chemin);

// ——— état
const etat = { vue: 'tous', familles: new Set(N.map((x) => x.f)), hubs: true, sel: null, groupe: null, cheminNoeuds: null, pontActif: null, sens: null };
const visible = (i) => etat.familles.has(N[i].f) && (etat.hubs || !N[i].h);

const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), sc = new THREE.Vector3(), col = new THREE.Color();
function majNoeuds() {
  const accent = etat.cheminNoeuds ? new Set(etat.cheminNoeuds)
    : etat.sel !== null ? new Set([etat.sel, ...explicite[etat.sel], ...semantique[etat.sel].keys(), ...N[etat.sel].v.map((v) => v[0])])
    : etat.pontActif ? new Set([etat.pontActif.a, etat.pontActif.b])
    : etat.sens ? new Set(etat.sens)
    : etat.groupe !== null ? new Set(N.filter((x) => x.g === etat.groupe).map((x) => x.i))
    : etat.vue === 'ponts' ? new Set(A.ponts.flatMap((p) => [p.a, p.b])) : null;
  const ec = eclatGeo.attributes.color.array;
  for (let i = 0; i < n; i++) {
    const vis = visible(i);
    let k = taille[i] * (vis ? 1 : 0);
    if (accent && accent.has(i) && (etat.sel === i || etat.cheminNoeuds || etat.pontActif)) k *= 1.6;
    if (accent && !accent.has(i) && (etat.sel !== null || etat.cheminNoeuds || etat.pontActif)) k *= 0.55;
    sc.setScalar(k); m4.compose(P[i], q, sc); noeuds.setMatrixAt(i, m4);
    const f = !accent || accent.has(i) ? 1 : 0.16;
    col.copy(couleurBase[i]).multiplyScalar(f); noeuds.setColorAt(i, col);
    const e = vis ? (N[i].h ? 0.25 : 0.55) * f : 0;
    ec[i * 3] = couleurBase[i].r * e; ec[i * 3 + 1] = couleurBase[i].g * e; ec[i * 3 + 2] = couleurBase[i].b * e;
  }
  noeuds.instanceMatrix.needsUpdate = true; noeuds.instanceColor.needsUpdate = true; eclatGeo.attributes.color.needsUpdate = true;
  G.forEach((g) => { g.halo.visible = N.some((x) => x.g === g.id && visible(x.i)); g.halo.material.opacity = etat.groupe === g.id ? 0.16 : 0.075; });
}
function majAretes() {
  const v = etat.vue, ok = (p) => visible(p[0]) && visible(p[1]);
  const calme = etat.sel !== null || etat.cheminNoeuds || etat.pontActif;
  lMoi.visible = v === 'explicites' || v === 'tous'; lMachine.visible = v === 'semantiques' || v === 'tous';
  lPonts.visible = v === 'ponts'; arcs.visible = v === 'ponts';
  lMoi.material.opacity = (v === 'tous' ? 0.09 : 0.14) * (calme ? 0.35 : 1);
  lMachine.material.opacity = (v === 'tous' ? 0.08 : 0.13) * (calme ? 0.35 : 1);
  lPonts.material.opacity = calme ? 0.1 : 0.32;
  remplir(lMoi, ok); remplir(lMachine, ok); remplir(lPonts, ok);
  arcs.children.forEach((l) => {
    const p = TOP[l.userData.top - 1];
    l.visible = ok([p.a, p.b]);
    l.material.opacity = etat.pontActif ? (etat.pontActif === p ? 1 : 0.15) : 0.7;
  });
  const s = etat.sel;
  lFocusMoi.userData.paires = s === null ? [] : [...explicite[s]].map((j) => [s, j]);
  lFocusMachine.userData.paires = s === null ? [] : N[s].v.map((v) => [s, v[0]]);
  remplir(lFocusMoi, ok); remplir(lFocusMachine, ok);
}
function maj() { majNoeuds(); majAretes(); decaler(); majEtiquettes(true); }

// ——— étiquettes des groupes
const calqueEt = $('#etiquettes');
G.forEach((g) => {
  const d = document.createElement('div'); d.className = 'etiquette'; d.textContent = g.nom; d.style.color = g.teinte;
  d.style.fontSize = `${11 + Math.min(6, Math.sqrt(g.taille) / 2.2)}px`; calqueEt.appendChild(d); g.et = d;
});
const v3 = new THREE.Vector3();
// étiquettes sans chevauchement : les plus grands groupes (ou le groupe choisi) passent d'abord, les autres s'effacent
const priorite = G.map((g) => g.id).sort((a, b) => G[b].taille - G[a].taille);
function majEtiquettes() {
  const w = innerWidth, h = innerHeight;
  // les panneaux ouverts comptent comme déjà occupés
  const poses = ['#entete', '#commandes', '#legende', '#p-note', '#p-top'].map((s) => document.querySelector(s))
    .filter((e) => e && !e.hidden).map((e) => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; });
  const ordre = etat.groupe !== null ? [etat.groupe, ...priorite.filter((g) => g !== etat.groupe)] : priorite;
  for (const id of ordre) {
    const g = G[id];
    if (!g.lw) { g.lw = g.et.offsetWidth; g.lh = g.et.offsetHeight; }
    v3.set(...g.centre3); const dist = camera.position.distanceTo(v3); v3.project(camera);
    const fam = N.some((x) => x.g === g.id && visible(x.i));
    if (v3.z > 1 || !fam) { g.et.style.opacity = 0; continue; }
    const x = (v3.x * 0.5 + 0.5) * w, y = (-v3.y * 0.5 + 0.5) * h;
    const boite = [x - g.lw / 2 - 6, y - g.lh / 2 - 3, x + g.lw / 2 + 6, y + g.lh / 2 + 3];
    const cache = poses.some((b) => boite[0] < b[2] && boite[2] > b[0] && boite[1] < b[3] && boite[3] > b[1]);
    let o = cache ? 0 : Math.max(0, Math.min(1, (620 - dist) / 300)) * (etat.sel !== null || etat.cheminNoeuds || etat.pontActif ? 0.3 : 0.92);
    if (etat.groupe !== null) o *= etat.groupe === g.id ? 1 : 0.3;
    if (o > 0.05) poses.push(boite);
    g.et.style.opacity = o.toFixed(2);
    g.et.style.transform = `translate(${(x - g.lw / 2).toFixed(1)}px, ${(y - g.lh / 2).toFixed(1)}px)`;
  }
}

// étiquettes des notes mises en avant (sélection, pont, chemin)
const etNotes = [];
function etiquettesNotes() {
  const ids = etat.cheminNoeuds || (etat.pontActif ? [etat.pontActif.a, etat.pontActif.b] : etat.sel !== null ? [etat.sel] : etat.sens ? etat.sens.slice(0, 6) : []);
  while (etNotes.length < ids.length) {
    const d = document.createElement('div'); d.className = 'etiquette note'; calqueEt.appendChild(d); etNotes.push(d);
  }
  etNotes.forEach((d, k) => {
    if (k >= ids.length) { d.style.opacity = 0; return; }
    const x = N[ids[k]]; if (d.dataset.i !== String(x.i)) { d.dataset.i = x.i; d.textContent = x.t.length > 60 ? x.t.slice(0, 58) + '…' : x.t; }
    v3.copy(P[x.i]); v3.project(camera);
    if (v3.z > 1) { d.style.opacity = 0; return; }
    d.style.opacity = 1;
    d.style.transform = `translate(${((v3.x * 0.5 + 0.5) * innerWidth + 12).toFixed(1)}px, ${((-v3.y * 0.5 + 0.5) * innerHeight - 8).toFixed(1)}px)`;
  });
}

// ——— taille, boucle
function redim() { renderer.setSize(innerWidth, innerHeight, false); camera.aspect = innerWidth / innerHeight; decaler(); }
// le centre de la vue suit l'espace libre : décalé à gauche quand le panneau de note est ouvert, à droite pour le Top 20
function decaler() {
  const d = (document.querySelector('#p-note').hidden ? 0 : 200) - (document.querySelector('#p-top').hidden && document.querySelector('#p-chemin').hidden ? 0 : 215);
  document.body.classList.toggle('top-ouvert', !document.querySelector('#p-top').hidden);
  if (innerWidth > 900 && d) camera.setViewOffset(innerWidth, innerHeight, d, 0, innerWidth, innerHeight); else camera.clearViewOffset();
  camera.updateProjectionMatrix();
}
addEventListener('resize', redim); redim();
// cadrage initial : toute la sphère des notes dans le champ
const boite = new THREE.Box3().setFromPoints(P), centreNuage = boite.getCenter(new THREE.Vector3());
const rayonNuage = Math.max(...P.map((p) => p.distanceTo(centreNuage)));
function cadrer() {
  const d = rayonNuage / Math.sin(THREE.MathUtils.degToRad(camera.fov / 2)) * (camera.aspect < 1 ? 1.25 : 0.95);
  controls.target.copy(centreNuage); camera.position.copy(centreNuage).add(new THREE.Vector3(0, 0.18, 1).normalize().multiplyScalar(d));
}
cadrer();
let vol = null;
function voler(cible, distance = 70) {
  const dir = camera.position.clone().sub(controls.target).normalize();
  vol = { t0: performance.now(), d: 900, de: controls.target.clone(), a: cible.clone(),
    cde: camera.position.clone(), ca: cible.clone().add(dir.multiplyScalar(distance)) };
  controls.autoRotate = false;
}
const ease = (t) => 1 - Math.pow(1 - t, 3);
function boucle(t) {
  if (vol) {
    const k = Math.min(1, (t - vol.t0) / vol.d), e = ease(k);
    controls.target.lerpVectors(vol.de, vol.a, e); camera.position.lerpVectors(vol.cde, vol.ca, e);
    if (k >= 1) vol = null;
  }
  decaler(); controls.update();
  // pulsation discrète des arcs du Top 20
  if (arcs.visible && !etat.pontActif) { const o = 0.75 + 0.25 * Math.sin(t / 650); arcs.children.forEach((l) => { l.material.opacity = o; }); }
  renderer.render(scene, camera); majEtiquettes(); etiquettesNotes();
  requestAnimationFrame(boucle);
}
maj(); requestAnimationFrame(boucle);

// ——— survol et clic
const ray = new THREE.Raycaster(), souris = new THREE.Vector2();
const bulle = $('#infobulle');
let survol = null, appui = null;
function viser(e) {
  souris.set((e.clientX / innerWidth) * 2 - 1, -(e.clientY / innerHeight) * 2 + 1);
  ray.setFromCamera(souris, camera);
  const h = ray.intersectObject(noeuds).find((x) => visible(x.instanceId));
  return h ? h.instanceId : null;
}
canvas.addEventListener('pointermove', (e) => {
  const i = viser(e);
  if (i !== survol) { survol = i; canvas.style.cursor = i === null ? 'default' : 'pointer'; }
  if (i === null) { bulle.classList.remove('visible'); return; }
  const x = N[i];
  bulle.innerHTML = `<div class="t">${esc(x.t)}</div><div class="p">${esc(parent(x))} · ${esc(G[x.g].nom)}</div>`;
  bulle.style.left = `${Math.min(e.clientX + 14, innerWidth - 350)}px`; bulle.style.top = `${e.clientY + 14}px`;
  bulle.classList.add('visible');
});
canvas.addEventListener('pointerdown', (e) => { appui = [e.clientX, e.clientY]; });
canvas.addEventListener('pointerup', (e) => {
  if (!appui || Math.hypot(e.clientX - appui[0], e.clientY - appui[1]) > 5) return;
  const i = viser(e);
  if (i !== null) selectionner(i); else if (etat.sel !== null || etat.groupe !== null || etat.pontActif) relacher();
});
canvas.addEventListener('dblclick', (e) => { const i = viser(e); if (i !== null) voler(P[i], 55); });
addEventListener('keydown', (e) => {
  if (e.key === 'Escape') { relacher(); fermerListes(); document.activeElement.blur(); }
  if (e.key === '/' && document.activeElement.tagName !== 'INPUT') { e.preventDefault(); $('#recherche').focus(); }
});
function esc(s) { return String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c])); }

// ——— panneau de note
const obsidian = (r) => `obsidian://open?vault=${encodeURIComponent(REG.nom_obsidian)}&file=${encodeURIComponent(r.replace(/\.md$/, ''))}`;
function ligneNote(j, droite = '') {
  const x = N[j];
  return `<li data-i="${j}"><span class="pastille" style="background:${x.h ? '#5d6574' : G[x.g].teinte}"></span>
    <span class="t"><span>${esc(x.t)}</span><small>${esc(parent(x))}</small></span>${droite}</li>`;
}
function selectionner(i, voler_ = false) {
  etat.sel = i; etat.groupe = null; etat.pontActif = null; etat.cheminNoeuds = null; chemin.clear();
  const x = N[i];
  $('#n-parent').textContent = parent(x);
  $('#n-titre').textContent = x.t;
  const puces = [x.f, x.s, x.p && x.p !== x.f ? `pilier ${x.p}` : null, G[x.g].nom + (x.b ? ' (en bordure)' : ''), x.h ? 'note de navigation' : null].filter(Boolean);
  $('#n-puces').innerHTML = puces.map((p) => `<span class="puce">${esc(p)}</span>`).join('');
  $('#n-extrait').textContent = x.e || '(note sans texte courant)';
  $('#n-obsidian').href = obsidian(x.r);
  $('#n-chemin-fichier').textContent = x.r;
  $('#n-voisins').innerHTML = x.v.map(([j, s]) => ligneNote(j,
    `${explicite[i].has(j) ? '' : '<span class="badge">non relié</span>'}<span class="barre"><i style="width:${Math.max(0, (s - 0.6) / 0.35 * 100).toFixed(0)}%"></i></span><span class="score">${s.toFixed(2)}</span>`)).join('');
  const liens = [...explicite[i]].sort((a, b) => N[a].t.localeCompare(N[b].t, 'fr'));
  $('#n-nb-liens').textContent = `· ${liens.length}`;
  $('#n-liens').innerHTML = liens.length ? liens.map((j) => ligneNote(j)).join('') : '<li class="aide">Aucun lien explicite.</li>';
  $('#p-note').hidden = false; $('#p-note').scrollTop = 0;
  maj(); if (voler_) voler(P[i], 95);
}
function relacher() {
  etat.sens = null; etat.sel = null; etat.groupe = null; etat.pontActif = null; etat.cheminNoeuds = null; chemin.clear();
  $('#p-note').hidden = true; document.querySelectorAll('#groupes li, #top-liste li').forEach((l) => l.classList.remove('actif'));
  maj();
}
for (const id of ['#n-voisins', '#n-liens']) $(id).addEventListener('click', (e) => { const li = e.target.closest('li[data-i]'); if (li) selectionner(+li.dataset.i, true); });
$('#n-centrer').addEventListener('click', () => etat.sel !== null && voler(P[etat.sel], 55));
$('#n-chemin').addEventListener('click', () => { if (etat.sel === null) return; ouvrirTiroir('p-chemin', true); choixChemin.a = etat.sel; $('#ch-a').value = N[etat.sel].nom; $('#ch-b').focus(); });
document.querySelectorAll('[data-ferme]').forEach((b) => b.addEventListener('click', () => {
  const id = b.dataset.ferme; $('#' + id).hidden = true;
  if (id === 'p-note') relacher(); if (id === 'p-top') { $('#b-top').setAttribute('aria-expanded', 'false'); etat.pontActif = null; maj(); }
}));

// ——— vues
function vue(v) {
  etat.vue = v;
  document.querySelectorAll('.segment button').forEach((b) => b.setAttribute('aria-checked', String(b.dataset.vue === v)));
  maj();
}
document.querySelectorAll('.segment button').forEach((b) => b.addEventListener('click', () => {
  vue(b.dataset.vue);
  if (b.dataset.vue === 'ponts') { $('#p-top').hidden = false; $('#b-top').setAttribute('aria-expanded', 'true'); }
}));
vue('tous');

// ——— recherche (titre et dossier, sans accents) — réutilisée pour le chemin
function brancherRecherche(input, choisir, modeSens) {
  const liste = input.nextElementSibling; let res = [], k = 0, scores = new Map(), aide = '';
  const rendre = () => {
    liste.innerHTML = (aide ? `<li class="aide">${esc(aide)}</li>` : '') + res.map((i, r) => `<li role="option" aria-selected="${r === k}" data-i="${i}"><span class="pastille" style="background:${N[i].h ? '#5d6574' : G[N[i].g].teinte}"></span><span class="t">${esc(N[i].t)}</span><span class="p">${esc(parent(N[i]))}</span>${scores.has(i) ? `<span class="score">${scores.get(i).toFixed(2)}</span>` : ''}</li>`).join('');
    liste.classList.toggle('ouverte', res.length > 0 || !!aide);
  };
  // recherche par le sens : la question part au serveur local de l'atelier (Ollama + bge-m3), à la touche Entrée
  const parLeSens = async () => {
    const q = input.value.trim(); if (!q) return;
    aide = 'Recherche par le sens…'; res = []; rendre();
    try {
      const r = await fetch('/api/sens?q=' + encodeURIComponent(q)); const d = await r.json();
      if (!r.ok) throw new Error(d.erreur || r.status);
      res = d.resultats.map((x) => x[0]).filter((i) => !N[i].h).slice(0, 10); scores = new Map(d.resultats); k = 0;  // sans les notes de navigation
      aide = `Notes les plus proches par le sens (bge-m3, en local) — « ${q.length > 50 ? q.slice(0, 48) + '…' : q} »`;
      etat.sel = null; etat.groupe = null; etat.pontActif = null; etat.cheminNoeuds = null; chemin.clear(); $('#p-note').hidden = true;
      res.forEach((i) => etat.familles.add(N[i].f)); etat.sens = res.slice(); rendreFamilles();
      const c = res.slice(0, 6).reduce((s, i) => s.add(P[i]), new THREE.Vector3()).multiplyScalar(1 / Math.min(6, res.length));
      voler(c, Math.max(120, Math.max(...res.slice(0, 6).map((i) => P[i].distanceTo(c))) * 2.8));
    } catch (e) {
      aide = /Failed|NetworkError|404|Unexpected/.test(String(e)) ? 'La recherche par le sens demande le serveur de l\'atelier : lance ./lancer.sh.' : String(e.message || e);
    }
    rendre();
  };
  input.addEventListener('input', () => {
    if (modeSens && modeSens()) { scores = new Map(); res = []; aide = input.value.trim() ? 'Entrée : chercher par le sens' : ''; rendre(); return; }
    aide = ''; scores = new Map();
    const mots = norm(input.value).split(/\s+/).filter(Boolean); k = 0;
    if (!mots.length) { res = []; rendre(); return; }
    res = N.filter((x) => mots.every((m) => x.cle.includes(m)))
      .sort((a, b) => (norm(b.t).startsWith(mots[0]) - norm(a.t).startsWith(mots[0])) || (b.deg - a.deg)).slice(0, 14).map((x) => x.i);
    rendre();
  });
  input.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowDown') { k = Math.min(res.length - 1, k + 1); rendre(); e.preventDefault(); }
    if (e.key === 'ArrowUp') { k = Math.max(0, k - 1); rendre(); e.preventDefault(); }
    if (e.key === 'Enter' && modeSens && modeSens() && (!res.length || aide.startsWith('Entrée'))) { e.preventDefault(); parLeSens(); return; }
    if (e.key === 'Enter' && res.length) { choisir(res[k]); input.value = N[res[k]].nom; res = []; aide = ''; rendre(); }
  });
  liste.addEventListener('mousedown', (e) => {
    const li = e.target.closest('li[data-i]'); if (!li) return; e.preventDefault();
    const i = +li.dataset.i; choisir(i); input.value = N[i].nom; res = []; aide = ''; rendre();
  });
  input.addEventListener('blur', () => setTimeout(() => liste.classList.remove('ouverte'), 120));
}
function fermerListes() { document.querySelectorAll('.liste-deroulante').forEach((l) => l.classList.remove('ouverte')); }
const modeSens = () => $('#mode-sens').getAttribute('aria-pressed') === 'true';
$('#mode-sens').addEventListener('click', () => {
  const o = !modeSens(); $('#mode-sens').setAttribute('aria-pressed', String(o));
  $('#recherche').placeholder = o ? 'Pose une question, puis Entrée…' : 'Chercher une note…  ( / )';
  $('#recherche').focus(); $('#recherche').dispatchEvent(new Event('input'));
});
brancherRecherche($('#recherche'), (i) => { if (!visible(i)) { etat.familles.add(N[i].f); etat.hubs = etat.hubs || N[i].h; rendreFamilles(); } selectionner(i, true); $('#recherche').blur(); }, modeSens);

// ——— tiroirs
function ouvrirTiroir(id, force) {
  for (const [t, b] of [['p-filtres', 'b-filtres'], ['p-chemin', 'b-chemin']]) {
    const ouvrir = t === id && (force || $('#' + t).hidden);
    $('#' + t).hidden = !ouvrir; $('#' + b).setAttribute('aria-expanded', String(ouvrir));
  }
}
$('#b-filtres').addEventListener('click', () => ouvrirTiroir('p-filtres'));
$('#b-chemin').addEventListener('click', () => ouvrirTiroir('p-chemin'));
$('#b-top').addEventListener('click', () => {
  const o = $('#p-top').hidden; $('#p-top').hidden = !o; $('#b-top').setAttribute('aria-expanded', String(o));
  if (o) vue('ponts');
});

// ——— filtres par famille ou pilier
const familles = Object.entries(N.reduce((c, x) => (c[x.f] = (c[x.f] || 0) + 1, c), {}))
  .sort((a, b) => (/^\d/.test(b[0]) - /^\d/.test(a[0])) || a[0].localeCompare(b[0], 'fr'));
function rendreFamilles() {
  $('#familles').innerHTML = familles.map(([f, c]) => `<button class="puce ${etat.familles.has(f) ? 'active' : ''}" data-f="${esc(f)}">${esc(f)}<span class="n">${c}</span></button>`).join('');
  $('#f-hubs').checked = etat.hubs; maj();
}
$('#familles').addEventListener('click', (e) => {
  const b = e.target.closest('[data-f]'); if (!b) return;
  const f = b.dataset.f; etat.familles.has(f) ? etat.familles.delete(f) : etat.familles.add(f); rendreFamilles();
});
$('#f-tout').addEventListener('click', () => { familles.forEach(([f]) => etat.familles.add(f)); rendreFamilles(); });
$('#f-rien').addEventListener('click', () => { etat.familles.clear(); rendreFamilles(); });
$('#f-hubs').addEventListener('change', (e) => { etat.hubs = e.target.checked; maj(); });
rendreFamilles();

// ——— légende des groupes
$('#groupes').innerHTML = G.map((g) => `<li data-g="${g.id}" title="${esc(g.description)}"><span class="pastille" style="background:${g.teinte}"></span><span class="t">${esc(g.nom)}</span><span class="n">${g.taille}</span></li>`).join('');
$('#groupes').addEventListener('click', (e) => {
  const li = e.target.closest('li[data-g]'); if (!li) return;
  const g = +li.dataset.g;
  if (etat.groupe === g) { relacher(); return; }
  relacher(); etat.groupe = g; li.classList.add('actif'); maj();
  voler(new THREE.Vector3(...G[g].centre3), Math.max(45, G[g].rayon * 3.4));
});
if (innerWidth < 700) { $('#groupes').hidden = true; $('#b-legende').setAttribute('aria-expanded', 'false'); }
$('#b-legende').addEventListener('click', () => {
  const o = $('#groupes').hidden; $('#groupes').hidden = !o; $('#b-legende').setAttribute('aria-expanded', String(o));
});

// ——— Top 20 des ponts cachés
$('#top-liste').innerHTML = !TOP.length ? '<li class="aide" style="padding-left:12px">Aucun pont lu pour l\'instant. <code>pipeline/a_relire.py</code> prépare les paires à faire lire ; les phrases s\'afficheront ici.</li>' : TOP.map((p) => {
  const a = N[p.a], b = N[p.b];
  return `<li data-top="${p.top}"><div class="paire">${esc(a.t)}<em>↔</em>${esc(b.t)}</div>
    <div class="piliers">${esc(a.p || a.f)} · ${esc(b.p || b.f)} — similarité ${p.sim.toFixed(2)} · surprise ${p.score.toFixed(1)}<span class="verdict">${p.verdict === 'fort' ? 'pont fort' : 'lien attendu'}</span></div>
    <p class="phrase">${esc(p.phrase || '')}</p>${p.usage ? `<p class="usage"><b>Usage</b> · ${esc(p.usage)}</p>` : ''}</li>`;
}).join('');
$('#top-liste').addEventListener('click', (e) => {
  const li = e.target.closest('li[data-top]'); if (!li) return;
  const p = TOP[+li.dataset.top - 1];
  document.querySelectorAll('#top-liste li').forEach((l) => l.classList.toggle('actif', l === li));
  etat.sel = null; etat.groupe = null; etat.cheminNoeuds = null; chemin.clear(); $('#p-note').hidden = true;
  etat.pontActif = p; [p.a, p.b].forEach((i) => { etat.familles.add(N[i].f); }); rendreFamilles();
  voler(P[p.a].clone().add(P[p.b]).multiplyScalar(0.5), Math.max(55, P[p.a].distanceTo(P[p.b]) * 1.5));
});

// ——— chemin le plus court (Dijkstra, hubs exclus ; lien à toi = 1, lien machine = 1,3)
const choixChemin = { a: null, b: null };
brancherRecherche($('#ch-a'), (i) => { choixChemin.a = i; calculerChemin(); });
brancherRecherche($('#ch-b'), (i) => { choixChemin.b = i; calculerChemin(); });
function dijkstra(s, t) {
  const dist = new Float64Array(n).fill(Infinity), prec = new Int32Array(n).fill(-1), fait = new Uint8Array(n);
  dist[s] = 0; const tas = [[0, s]];
  const pousser = (e) => { tas.push(e); let i = tas.length - 1; while (i) { const p = (i - 1) >> 1; if (tas[p][0] <= tas[i][0]) break; [tas[p], tas[i]] = [tas[i], tas[p]]; i = p; } };
  const tirer = () => { const h = tas[0], d = tas.pop(); if (tas.length) { tas[0] = d; let i = 0; for (;;) { const l = 2 * i + 1, r = l + 1; let m = i; if (l < tas.length && tas[l][0] < tas[m][0]) m = l; if (r < tas.length && tas[r][0] < tas[m][0]) m = r; if (m === i) break; [tas[m], tas[i]] = [tas[i], tas[m]]; i = m; } } return h; };
  while (tas.length) {
    const [d, u] = tirer(); if (fait[u]) continue; fait[u] = 1; if (u === t) break;
    const relax = (v, w) => { if (N[v].h && v !== t) return; if (d + w < dist[v]) { dist[v] = d + w; prec[v] = u; pousser([dist[v], v]); } };
    explicite[u].forEach((v) => relax(v, 1)); semantique[u].forEach((_, v) => { if (!explicite[u].has(v)) relax(v, 1.3); });
  }
  if (!isFinite(dist[t])) return null;
  const c = []; for (let v = t; v !== -1; v = prec[v]) c.unshift(v); return c;
}
function calculerChemin() {
  const { a, b } = choixChemin; const ol = $('#ch-etapes');
  if (a === null || b === null) return;
  const c = dijkstra(a, b);
  chemin.clear();
  if (!c) { ol.innerHTML = '<li class="aide">Aucun chemin sans passer par une note de navigation.</li>'; return; }
  etat.sel = null; etat.groupe = null; etat.pontActif = null; etat.cheminNoeuds = c; $('#p-note').hidden = true;
  c.forEach((i) => etat.familles.add(N[i].f)); rendreFamilles();
  let html = '';
  c.forEach((i, k) => {
    html += `<li data-i="${i}"><span class="pastille" style="background:${G[N[i].g].teinte}"></span><span>${esc(N[i].t)}<small style="display:block;color:var(--texte-3);font-size:11px">${esc(parent(N[i]))}</small></span></li>`;
    if (k < c.length - 1) {
      const j = c[k + 1], moi = explicite[i].has(j), s = semantique[i].get(j);
      html += `<li class="arete ${moi ? 'moi' : 'machine'}">${moi ? '↓ ton lien' : `↓ lien machine · similarité ${s.toFixed(2)}`}</li>`;
      const l = moi ? new THREE.Line(new THREE.BufferGeometry().setFromPoints([P[i], P[j]]), new THREE.LineBasicMaterial({ color: 0xdfe8f7, transparent: true, opacity: 0.95 }))
        : arc(i, j, 0x8ff0dd, 0.95);
      l.frustumCulled = false; chemin.add(l);
    }
  });
  ol.innerHTML = html + `<li class="arete">${c.length - 1} étapes</li>`;
  maj();
  const centre = c.reduce((s, i) => s.add(P[i]), new THREE.Vector3()).multiplyScalar(1 / c.length);
  voler(centre, Math.max(60, Math.max(...c.map((i) => P[i].distanceTo(centre))) * 2.6));
}
$('#ch-etapes').addEventListener('click', (e) => { const li = e.target.closest('li[data-i]'); if (li) { const c = etat.cheminNoeuds; selectionner(+li.dataset.i, true); etat.cheminNoeuds = null; } });

// pour les tests : état lisible depuis la console
window.atelier = { etat, N, G, TOP, dijkstra, selectionner, vue };
