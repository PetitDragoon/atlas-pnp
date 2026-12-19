"use strict";
const langText = (fr, en) => document.documentElement.lang === "en" ? en : fr;


const $ = selector => document.querySelector(selector);
const axes = {
  sat: {label: langText("Résoudre SAT", "Solving SAT"), color: "#80e8cc", y: 96},
  circuits: {label: "Circuits", color: "#ac9df6", y: 196},
  glace: {label: langText("Glace", "Ice"), color: "#7ccaff", y: 295},
  lampes: {label: langText("Lampes", "Lamps"), color: "#ffae87", y: 379},
  socle: {label: langText("Fondations", "Foundations"), color: "#eaca8e", y: 280}
};
const phases = [langText("Définition", "Definition"), langText("Littérature", "Literature"), langText("Décomposition", "Decomposition"), langText("Exploration indépendante", "Independent exploration"), langText("Confrontation", "Comparison"), langText("Démonstration et calcul", "Proof and computation"), langText("Contradiction et formalisation", "Critical review and formalization"), langText("Audit et décision", "Audit and decision")];
const niveaux = ["Intuition", langText("Piste argumentée", "Supported approach"), langText("Preuve partielle", "Partial proof"), langText("Preuve mathématique relue", "Reviewed mathematical proof"), langText("Preuve formelle auditée", "Audited formal proof")];
const directions = {
  egalite: "P = NP",
  separation: "P ≠ NP",
  transversal: langText("Exploration transversale", "Cross-cutting exploration"),
  "non-renseignee": langText("Direction à préciser", "Unspecified direction")
};
const directionSigns = {egalite:"=",separation:"≠",transversal:"↔","non-renseignee":"?"};
const relationNames = {
  suite: langText("Poursuite d’une piste", "Continued research"),
  methode: langText("Reprise d’un outil ou d’une méthode", "Reuse of a tool or method"),
  inconnue: langText("Lien à préciser", "Unspecified link")
};
const data = window.CARTE;
const cycles = data.cycles;
const byId = new Map(cycles.map(c => [c.id, c]));
const children = new Map(cycles.map(c => [c.id, []]));
cycles.forEach(c => c.parents.forEach(parent => children.get(parent).push(c.id)));
const pad = n => String(n).padStart(2, "0");
const ref = n => "CYC-" + String(n).padStart(4, "0");
const escape = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[c]);
const norm = s => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
const end = c => c.clos && !children.get(c.id).length;
const directionOf = c => Object.hasOwn(directions, c.direction) ? c.direction : "non-renseignee";
const relation = (from, to) => to.liens?.[from] ?? {};
const relationType = link => Object.hasOwn(relationNames, link.type) ? link.type : "inconnue";
function cycleFromHash() {
  const match = /^#cycle-(\d+)$/i.exec(window.location.hash);
  const id = match ? Number(match[1]) : null;
  return byId.has(id) ? id : null;
}
let filter = "all";
let directionFilter = "all";
const defaultSelection = cycles.at(-1)?.id;
const requestedCycle = cycleFromHash();
let selected = requestedCycle ?? defaultSelection;
let isolate = false;
let mode = "carte";
let zoom = 1;
let search = "";

/* Disposition sans chevauchement, calculée une fois pour tous les cycles.
   1. Chaque cycle a sa propre colonne, dans l’ordre des numéros : un trait vertical
      posé dans la colonne d’un cycle ne rencontre donc aucun autre point.
   2. Chaque thème occupe une bande dont la hauteur dépend de son contenu.
      Les bandes s’empilent sans se recouvrir, dans l’ordre des valeurs y de axes.
   3. Dans une bande, une lignée de poursuites suit une voie horizontale. Une bifurcation
      prend la voie libre la plus basse sur tout l’intervalle qu’elle parcourt.
   4. Les autres liens (reprises, fusions, liens entre thèmes) passent par le couloir
      situé au-dessus des voies de la bande d’arrivée. Deux tronçons horizontaux d’un
      même niveau ne partagent aucun intervalle.
   Les traits ne peuvent donc que se croiser à angle droit, jamais se superposer. */
const COLUMN = 26, SAME_TRACK = 34, TRACK = 30, LEVEL = 9, BAND_GAP = 16;
const axisOrder = Object.keys(axes).sort((a,b)=>axes[a].y-axes[b].y)
  .filter(axis=>cycles.some(c=>c.axe===axis));
const order = new Map(cycles.map((c,i)=>[c.id,i]));
const edgeKey = (from,to) => from+"-"+to;
const trackOf = new Map(), tracks = {}, route = new Map();
const pendingSuite = (id, after) => children.get(id).some(child=>order.get(child)>after &&
  byId.get(child).axe===byId.get(id).axe && relationType(relation(id,byId.get(child)))==="suite");
for (const c of cycles) {
  const lanes = tracks[c.axe] ??= [], i = order.get(c.id);
  const suites = c.parents.filter(id=>byId.get(id).axe===c.axe && relationType(relation(id,c))==="suite");
  // Poursuite : rester sur la voie d’un parent qui en occupe encore l’extrémité.
  let lane = -1, via = null;
  for (const id of suites) if (lanes[trackOf.get(id)].last===id) {lane=trackOf.get(id);via=id;break;}
  if (lane===-1) {
    // Bifurcation ou départ : la voie doit être libre depuis le parent principal.
    const from = suites[0], since = from===undefined ? i : order.get(from);
    const free = lanes.map((l,k)=>k).filter(k=>order.get(lanes[k].last)<since && k!==trackOf.get(from));
    lane = free.find(k=>!pendingSuite(lanes[k].last,i)) ?? free[0] ?? lanes.length;
    if (lane===lanes.length) lanes.push({});
    if (from!==undefined) route.set(edgeKey(from,c.id),"branch");
  }
  const previous = lanes[lane].last;
  // Un lien droit vers le dernier point de la voie n’est permis que si aucune bifurcation n’y arrive.
  const branched = suites.length && via===null;
  if (!branched && previous!==undefined && c.parents.includes(previous)) route.set(edgeKey(previous,c.id),"track");
  if (via!==null) route.set(edgeKey(via,c.id),"track");
  lanes[lane].last = c.id;
  trackOf.set(c.id, lane);
}
const point = new Map(), laneX = new Map();
let cursor = 8;
for (const c of cycles) {
  const key = c.axe+":"+trackOf.get(c.id);
  cursor = Math.max(cursor + COLUMN, (laneX.get(key) ?? -Infinity) + SAME_TRACK);
  laneX.set(key, cursor);
  point.set(c.id, {x: cursor + 13, y: 0});
}
// Tronçons de couloir : niveau le plus bas sans recouvrement, les plus courts près des voies.
const corridor = new Map(), levelsOf = {};
for (const axis of axisOrder) {
  const links = cycles.filter(c=>c.axe===axis).flatMap(c=>c.parents
    .filter(id=>!route.has(edgeKey(id,c.id))).map(id=>({from:id,to:c.id,
      left:point.get(id).x-10,right:point.get(c.id).x+10})));
  links.sort((a,b)=>(a.right-a.left)-(b.right-b.left) || a.left-b.left);
  const levels = [];
  for (const link of links) {
    let level = levels.findIndex(used=>used.every(o=>o.right<link.left || link.right<o.left));
    if (level===-1) {level=levels.length;levels.push([]);}
    levels[level].push(link);
    corridor.set(edgeKey(link.from,link.to),{axis,level});
  }
  levelsOf[axis] = levels.length;
}
// Bandes : ligne du titre, couloir, puis voies.
const band = {};
let bandTop = 6;
for (const axis of axisOrder) {
  const levels = levelsOf[axis], lanes = tracks[axis].length;
  const tracksTop = bandTop + 18 + (levels ? 31 + (levels-1)*LEVEL : 24);
  band[axis] = {top: bandTop, labelY: bandTop + 13, tracksTop, levelY: k => tracksTop - 27 - k*LEVEL};
  bandTop = tracksTop + (lanes-1)*TRACK + 24 + BAND_GAP;
}
for (const c of cycles) point.get(c.id).y = band[c.axe].tracksTop + trackOf.get(c.id)*TRACK;
// Attaches verticales : plusieurs traits issus d’un même point reçoivent des décalages distincts.
const attach = new Map();
const addAttach = (id, key, dir, otherX, role="out") => {
  const list = attach.get(id) ?? []; list.push({key, dir, otherX, role}); attach.set(id, list);
};
for (const c of cycles) for (const id of c.parents) {
  const key = edgeKey(id,c.id), kind = route.get(key), a = point.get(id), b = point.get(c.id);
  if (kind==="track") continue;
  if (kind==="branch") {addAttach(id, key, b.y<a.y ? "up" : "down", b.x); continue;}
  addAttach(id, key, band[byId.get(id).axe].top<band[c.axe].top ? "down" : "up", b.x);
  addAttach(c.id, key, "up", a.x, "in");
}
const offset = new Map();
for (const [id, list] of attach) for (const dir of ["up","down"]) {
  const group = list.filter(l=>l.dir===dir).sort((p,q)=>p.otherX-q.otherX);
  if (group.length<=5) {
    const step = group.length>1 ? Math.min(5, 18/(group.length-1)) : 0;
    group.forEach((l,k)=>offset.set(id+"@"+l.key, (k-(group.length-1)/2)*step));
  } else {
    // Au-delà de cinq traits, les liens entrants et sortants ont chacun leur tronc commun.
    const roles = ["in","out"].filter(role=>group.some(l=>l.role===role));
    group.forEach(l=>offset.set(id+"@"+l.key, roles.length>1 ? (l.role==="in" ? -4 : 4) : 0));
  }
}
function rounded(points, radius=8) {
  const f = n => Math.round(n*10)/10;
  let d = "M"+f(points[0][0])+" "+f(points[0][1]);
  for (let k=1; k<points.length-1; k++) {
    const [x0,y0]=points[k-1], [x1,y1]=points[k], [x2,y2]=points[k+1];
    const l1=Math.hypot(x1-x0,y1-y0), l2=Math.hypot(x2-x1,y2-y1), r=Math.min(radius,l1/2,l2/2);
    if (!r) {d+=" L"+f(x1)+" "+f(y1); continue;}
    d += " L"+f(x1+(x0-x1)/l1*r)+" "+f(y1+(y0-y1)/l1*r)+" Q"+f(x1)+" "+f(y1)+" "+f(x1+(x2-x1)/l2*r)+" "+f(y1+(y2-y1)/l2*r);
  }
  return d+" L"+f(points.at(-1)[0])+" "+f(points.at(-1)[1]);
}
// edgeRun garde le tronçon horizontal de chaque lien pour que les étiquettes l’évitent.
const edgePath = new Map(), edgeRun = new Map();
for (const c of cycles) for (const id of c.parents) {
  const key = edgeKey(id,c.id), kind = route.get(key), a = point.get(id), b = point.get(c.id);
  const ax = a.x + (offset.get(id+"@"+key) ?? 0);
  if (kind==="track") {edgePath.set(key, rounded([[a.x,a.y],[b.x,b.y]])); edgeRun.set(key,[a.x,b.x,a.y]);}
  else if (kind==="branch") {edgePath.set(key, rounded([[ax,a.y],[ax,b.y],[b.x,b.y]])); edgeRun.set(key,[ax,b.x,b.y]);}
  else {
    const {axis, level} = corridor.get(key), y = band[axis].levelY(level);
    const bx = b.x + (offset.get(c.id+"@"+key) ?? 0);
    edgePath.set(key, rounded([[ax,a.y],[ax,y],[bx,y],[bx,b.y]]));
    edgeRun.set(key,[ax,bx,y]);
  }
}
const W = Math.max(860, cursor + 58), H = Math.max(300, bandTop - BAND_GAP + 14);
const graph = $("#map");
graph.setAttribute("viewBox", "0 0 " + W + " " + H);

function makeSky() {
  // Grille, courbes de niveau et lumière restent en arrière des trajectoires.
  const glow = (name, x, y, col) => '<radialGradient id="' + name + '" cx="' + x + '" cy="' + y + '" r="64%"><stop stop-color="' + col + '" stop-opacity=".29"/><stop offset="1" stop-color="' + col + '" stop-opacity="0"/></radialGradient>';
  let out = '<defs>' + glow("aube","22%","5%","#277b76") + glow("nuit","75%","49%","#49466f") + glow("cuivre","91%","100%","#875b47") + '<pattern id="grid" width="31" height="31" patternUnits="userSpaceOnUse"><path d="M31 0H0V31" fill="none" stroke="#b4c5d4" stroke-opacity=".053"/></pattern><filter id="bloom" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="3"/></filter><radialGradient id="dust"><stop stop-color="#b4d9ce" stop-opacity=".11"/><stop offset="1" stop-color="#b4d9ce" stop-opacity="0"/></radialGradient></defs>';
  out += '<g aria-hidden="true" pointer-events="none">';
  for (const fill of ["#0e1523","url(#nuit)","url(#aube)","url(#cuivre)","url(#grid)"]) out += '<rect width="100%" height="100%" fill="' + fill + '"/>';
  for (let i=0;i<28;i++) {
    const d = 'M -55 ' + (242+i*3.5) + ' C ' + W*.18 + ' ' + (212+i*1.9) + ', ' + W*.13 + ' ' + (53+i*3.1) + ', ' + W*.43 + ' ' + (85+i*1.8) + ' S ' + W*.74 + ' ' + (291+i*3.5) + ', ' + (W+30) + ' ' + (68+i*1.7);
    out += '<path d="' + d + '" fill="none" stroke="#9bbfb9" stroke-opacity=".043" stroke-width=".7"/>';
  }
  let seed=42;
  const random=()=>{seed=(seed*16807)%2147483647;return seed/2147483647;};
  for(let i=0;i<150;i++) {
    const x=random()*W,y=random()*H,r=random(),alpha=.14+random()*.41;
    if (i%26===0) out += '<path d="M'+(x-3.5)+' '+y+'h7m-3.5-3.5v7" stroke="#d2d7c9" stroke-width=".55" opacity=".46"/>';
    else out += '<circle cx="'+x+'" cy="'+y+'" r="'+(.35+r*.68)+'" fill="#d3e3e0" opacity="'+alpha+'"/>';
  }
  return out + '</g>';
}
const sky = makeSky();
function isVisible(c) {
  return (filter === "all" || c.axe === filter) &&
    (directionFilter === "all" || directionOf(c) === directionFilter);
}
function matchesSearch(c) {
  const searchable = [ref(c.id), c.titre, c.titreOfficiel, c.question, axes[c.axe].label, directions[directionOf(c)]];
  return norm(searchable.join(" ")).includes(norm(search.trim()));
}
function linkTitle(from, to) {
  const link = relation(from, to);
  return pad(from) + " → " + pad(to.id) + " · " + relationNames[relationType(link)] +
    (link.libelle ? " · " + link.libelle : "");
}
function connectedPath(id) {
  const related=new Set([id]);
  for(const direction of ["parents","children"]) {
    const visited=new Set(), stack=[id];
    while(stack.length) {
      const next=stack.pop();
      if(visited.has(next)) continue;
      visited.add(next);related.add(next);
      stack.push(...(direction==="parents"?byId.get(next).parents:children.get(next)));
    }
  }
  return related;
}
function placeCallout(c, used) {
  const p=point.get(c.id), active=c.id===selected;
  const label=pad(c.id)+' · '+c.titre;
  const width=label.length*(active?7.1:6.5)+5;
  for(const offset of (active?[-30,-46,36,51,-62,66,-78,81]:[34,48,-28,-43,-60,63])) {
    for(const align of [.5,.1,.9]) {
      const x=Math.max(8,Math.min(W-width-8,p.x-width*align)), y=p.y+offset;
      const box={left:x-3,right:x+width+3,top:y-14,bottom:y+4};
      if(box.top<2||box.bottom>H-2) continue;
      if(used.some(r=>r.left<box.right&&r.right>box.left&&r.top<box.bottom&&r.bottom>box.top)) continue;
      used.push(box);
      return '<text x="'+x+'" y="'+y+'" font-family="system-ui,sans-serif" font-weight="'+(active?680:450)+'" font-size="'+(active?12.5:11.5)+'" stroke="#141c29" stroke-width="3" stroke-linejoin="round" paint-order="stroke" fill="'+(active?'#fff1d5':'#c9d1db')+'">'+escape(label)+'</text>';
    }
  }
  return "";
}
function draw() {
  let paths="", selectedPaths="", nodes="", labels="", callouts="";
  const relatedIds=isolate && byId.has(selected) ? connectedPath(selected) : null;
  const visible = cycles.filter(c => isVisible(c) && (!relatedIds || relatedIds.has(c.id)));
  const visibleIds = new Set(visible.map(c => c.id));
  const empty = visible.length === 0;
  $("#map-empty").hidden = !empty;
  $("#map-stage").hidden = empty;
  $("#map-count").textContent = visible.length + (visible.length === 1 ? langText(" cycle affiché", " cycle shown") : langText(" cycles affichés", " cycles shown")) +
    langText(" sur ", " of ") + cycles.length + (relatedIds ? langText(" · Chemin isolé autour du cycle ", " · Isolated path around cycle ") + pad(selected) : "");
  const first={};
  const used=visible.map(c=>point.get(c.id)).map(p=>({left:p.x-16,right:p.x+26,top:p.y-26,bottom:p.y+22}));
  for(const c of visible) for(const id of c.parents) if(visibleIds.has(id)) {
    const [x1,x2,y]=edgeRun.get(edgeKey(id,c.id));
    used.push({left:x1,right:x2,top:y-2,bottom:y+2});
  }
  const named=[];
  for(const c of visible) {
    const p=point.get(c.id), axe=axes[c.axe], isSelected=c.id===selected;
    if(first[c.axe]===undefined) {
      first[c.axe]=c.id;
      const labelX = Math.max(15, Math.min(W-axe.label.length*8-12,p.x-11)), labelY = band[c.axe].labelY;
      used.push({left:labelX,right:labelX+axe.label.length*8,top:labelY-13,bottom:labelY+4});
      labels += '<text x="'+labelX+'" y="'+labelY+'" fill="'+axe.color+'" opacity=".84" font-family="system-ui,sans-serif" font-weight="600" font-size="11.5" letter-spacing="1.15">'+escape(axe.label.toLocaleUpperCase(langText("fr", "en")))+'</text>';
    }
    for(const id of c.parents) {
      if (!visibleIds.has(id)) continue;
      const from=byId.get(id), related=from.id===selected||isSelected;
      const type=relationType(relation(id,c)), d=edgePath.get(edgeKey(id,c.id));
      const opacity=related ? 1 : (type==="methode" ? .43 : .72);
      const edge='<g class="edge '+type+'" opacity="'+opacity+'"><title>'+escape(linkTitle(id,c))+'</title><path class="edge-hit" d="'+d+'"/><path class="line-curve" d="'+d+'" stroke="'+axe.color+'" stroke-width="'+(related?2.7:1.8)+'"/></g>';
      if(related) selectedPaths+=edge; else paths+=edge;
    }
    const dark="#172632", r=10.3;
    const nodeShape=end(c)
      ? '<rect x="-8" y="-8" width="16" height="16" rx="2" transform="rotate(45)"'
      : '<circle r="'+r+'"';
    const fill=isSelected?axe.color:dark;
    const name=ref(c.id)+' · '+c.titre+' · '+directions[directionOf(c)];
    const tooltip=[name, ...c.parents.map(id=>linkTitle(id,c)), ...children.get(c.id).map(id=>linkTitle(c.id,byId.get(id)))].join("\n");
    nodes += '<g class="node" data-node="'+c.id+'" role="button" tabindex="0" aria-pressed="'+isSelected+'" aria-label="'+escape(name)+'" transform="translate('+p.x+' '+p.y+')"><title>'+escape(tooltip)+'</title><circle class="hit" r="18"/><circle class="halo" r="'+(isSelected?14:11)+'" fill="'+axe.color+'" opacity="'+(isSelected?.48:.29)+'" filter="url(#bloom)"/>';
    if(children.get(c.id).length>1) nodes += '<path d="M-4 16.5L0 20L4 16.5" fill="none" stroke="'+axe.color+'" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>';
    if(!c.clos) nodes += '<circle r="16.4" fill="none" stroke="#9affcf" stroke-width="1.8" stroke-dasharray="4 2.8"/>';
    if(isSelected) nodes += '<circle r="15" fill="none" stroke="'+axe.color+'" stroke-width="1.3"/><circle r="19.7" fill="none" stroke="'+axe.color+'" opacity=".28"/>';
    nodes += nodeShape+' stroke="'+axe.color+'" stroke-width="1.4" fill="'+fill+'"/><text x="0" y=".7" dominant-baseline="middle" text-anchor="middle" fill="'+(isSelected?'#141a22':'#edf3f4')+'" font-size="10.4" font-weight="650">'+pad(c.id)+'</text>'+
      '<g class="direction-tag" aria-hidden="true" transform="translate(15 -16)"><rect x="-8.5" y="-7.5" width="17" height="15" rx="3"/><text y=".5" text-anchor="middle" dominant-baseline="middle">'+directionSigns[directionOf(c)]+'</text></g></g>';
    if(isSelected || [16,26,32,34].includes(c.id)) named.push(c);
  }
  named.sort((a,b)=>Number(b.id===selected)-Number(a.id===selected));
  for(const c of named) callouts+=placeCallout(c,used);
  graph.innerHTML=sky+'<g aria-hidden="true">'+paths+selectedPaths+'</g><g class="axis-labels" aria-hidden="true" pointer-events="none">'+labels+'</g>'+nodes+'<g aria-hidden="true" pointer-events="none">'+callouts+'</g>';
  applyZoom();
}
function applyZoom() {
  const visibleWidth=$("#map-stage").clientWidth;
  const minWidth=Math.max(735,W*.91);
  $("#map-frame").style.width=Math.round(Math.max(minWidth,visibleWidth)*zoom)+"px";
  $("#zoom-reset").textContent=Math.round(zoom*100)+" %";
  $("#zoom-in").disabled=zoom>=1.8;
  $("#zoom-out").disabled=zoom<=.4;
}
function routeLinks(c, incoming) {
  const ids=incoming ? c.parents : children.get(c.id);
  const title=incoming ? langText("Ce cycle vient de", "Earlier cycles") : langText("Cycles qui le reprennent", "Follow-up cycles");
  const empty=incoming && c.filiationDocumentee===false ? langText("La filiation de ce cycle reste à documenter.", "The origins of this cycle still need to be documented.") :
    (incoming ? langText("Aucun cycle antérieur indiqué dans ce relevé.", "No earlier cycles listed.") : langText("Aucune reprise indiquée dans ce relevé.", "No follow-up cycles listed."));
  const items=ids.map(id=>{
    const other=byId.get(id), link=incoming ? relation(id,c) : relation(c.id,other);
    const type=relationType(link);
    return '<li><button type="button" class="route-link" data-jump="'+id+'"><span class="route-kind"><i class="line-key '+type+'" aria-hidden="true"></i>'+relationNames[type]+'</span><span class="route-name">'+pad(id)+' · '+escape(other.titre)+'</span>'+
      (link.libelle?'<span class="route-note">'+escape(link.libelle)+'</span>':'')+'</button></li>';
  });
  return '<section class="route-group"><h3 class="next-title">'+title+'</h3>'+(items.length?'<ul class="route-links">'+items.join("")+'</ul>':'<p>'+empty+'</p>')+'</section>';
}
// Un raccourci méthodologique peut coexister avec un parcours de poursuites.
function continuationPath(from, to) {
  const previous=new Map([[from,null]]), queue=[from];
  for(let i=0;i<queue.length;i++) {
    const parent=queue[i];
    for(const id of children.get(parent)) {
      if(previous.has(id) || relation(parent,byId.get(id)).type!=="suite") continue;
      previous.set(id,parent);
      if(id===to) {
        const path=[];
        for(let step=id;step!==null;step=previous.get(step)) path.push(step);
        return path.reverse();
      }
      queue.push(id);
    }
  }
  return [];
}
function intermediateRoutes(c) {
  const edges=[
    ...c.parents.map(id=>[id,c.id]),
    ...children.get(c.id).map(id=>[c.id,id])
  ];
  return edges.filter(([from,to])=>relation(from,byId.get(to)).type==="methode").map(([from,to])=>{
    const path=continuationPath(from,to);
    if(path.length<3) return "";
    const steps=path.map(id=>{
      const title=escape(byId.get(id).titre);
      return '<li><button type="button" data-jump="'+id+'"><span class="step-id">'+pad(id)+'</span> '+title+'</button></li>';
    }).join('');
    return '<details class="intermediate"><summary>' + langText("Étapes intermédiaires de ", "Intermediate steps from ") + ''+pad(from)+langText(' à ', ' to ')+pad(to)+'</summary><p>' + langText("Le trait en tirets indique une reprise directe. Les traits pleins permettent aussi de suivre ce parcours, dans l’ordre.", "The dashed line shows a direct connection. Follow the solid lines to trace the intermediate steps in order.") + '</p><ol class="path-steps">'+steps+'</ol></details>';
  }).join("");
}
function detail() {
  const c=byId.get(selected), node=$("#detail");
  if(!c) {
    node.innerHTML='<h2>' + langText("Aucun cycle sélectionné", "No cycle selected") + '</h2><p class="empty-note">' + langText("Une fiche apparaît ici quand un cycle correspond à votre sélection.", "Cycle details appear here when a cycle matches your selection.") + '</p>';
    return;
  }
  const axe=axes[c.axe];
  node.style.setProperty("--tint",axe.color);
  const section=(label,body,cl="")=>'<div class="detail-section '+cl+'"><h3>'+label+'</h3><p>'+escape(body)+'</p></div>';
  const decision=c.clos ? langText('Décision du laboratoire · ', 'Lab decision · ')+escape(c.decision||langText('Cycle clos', 'Closed cycle')) : langText('Étape ', 'Step ')+c.phase+langText(' sur 8 · ', ' of 8 · ')+escape(phases[c.phase-1]);
  const level=Number.isInteger(c.niveau) ? langText('<p>Niveau ', '<p>Level ')+c.niveau+langText(' sur 4 · ', ' of 4 · ')+escape(niveaux[c.niveau])+'</p>':'';
  const labels={"spec":langText("Énoncé", "Statement"),"litterature":langText("Littérature", "Literature"),"carte":"Obligations","exploration-a":"Exploration A","exploration-b":"Exploration B","exploration-c":"Exploration C","confrontation":langText("Confrontation", "Comparison"),"demonstration":langText("Démonstration", "Proof"),"experience":langText("Expérience", "Experiment"),"critique":"Critique","formalisation":langText("Formalisation", "Formalization"),"audit":"Audit","propositions-1":"Propositions 1","propositions-2":"Propositions 2","propositions-3":"Propositions 3","recuperation":langText("Récupération", "Recovery")};
  Object.assign(labels, {
    "recherche-c":langText("Recherche C","Search C"),
    "source-lean":langText("Source Lean","Lean source"),
    "cible-lean":langText("Cible Lean","Lean target"),
    "journal-lean":langText("Journal Lean","Lean log")
  });
  const trace=c.depots.map(k=>escape(labels[k]||k)).join(' · ');
  const critere=c.critereArret && c.critereArret!==c.limite ? section(langText("Critère fixé à l’ouverture", "Initial criterion"),c.critereArret) : "";
  const motif=c.motifDecision && c.motifDecision!==c.resultat ? section(langText("Motif de la décision", "Reason for the decision"),c.motifDecision) : "";
  const source=c.source ? '<a href="https://github.com/PetitDragoon/atlas-pnp/blob/main/'+escape(encodeURI(c.source))+'" target="_blank" rel="noopener">' + langText("Lire la source du laboratoire", "Read the lab source (FR)") + '</a>' : "";
  node.innerHTML='<div class="detail-top"><span class="cycle-id">'+ref(c.id)+'</span><span class="cycle-status '+(c.clos?'':'current')+'">'+(c.clos?langText('Cycle clos', 'Closed cycle'):langText('En cours', 'In progress'))+'</span></div><h2 tabindex="-1">'+escape(c.titre)+'</h2><dl class="cycle-meta"><div><dt>Thème</dt><dd><i class="dot" style="--chip:'+axe.color+'"></i>'+axe.label+'</dd></div><div><dt>Direction</dt><dd>'+directions[directionOf(c)]+'</dd></div></dl>'+
    section(langText("Question de départ", "Initial question"),c.question)+section(c.clos?langText("Ce que les agents ont trouvé", "What the agents found"):langText("Où en sont les agents", "Current progress"),c.clos?c.resultat:phases[c.phase-1]+'. '+c.resultat)+
    (c.limite?section(c.clos?langText("Limite rencontrée", "Limitation"):langText("Point à vérifier", "Point to check"),c.limite,"limit"):'')+
    '<a class="read-cycle" href="../#cycles/'+c.id+'">' + langText("Consulter les pièces du cycle →", "Read cycle documents →") + '</a>'+
    '<button class="isolate" type="button" id="isolate" aria-pressed="'+isolate+'">'+(isolate?langText('Afficher tous les chemins', 'Show all paths'):langText('Isoler ce chemin', 'Isolate this path'))+'</button><div class="route-controls">'+routeLinks(c,true)+routeLinks(c,false)+intermediateRoutes(c)+'</div>'+
    '<details class="proof-info"><summary>' + langText("Pièces et décision", "Documents and decision") + '</summary><p>'+decision+'</p>'+level+critere+motif+'<p>'+trace+'</p>'+source+'</details>';
}
function renderFilters() {
  const entries=[["all",langText("Tous les thèmes", "All topics"),null],...Object.entries(axes).map(([id,v])=>[id,v.label,v.color])];
  $("#filters").innerHTML=entries.map(([id,name,color])=>'<button type="button" class="chip" data-axis="'+id+'" aria-pressed="'+(filter===id)+'" '+(color?'style="--chip:'+color+'"':'')+'>'+(color?'<i class="dot" aria-hidden="true"></i>':'')+name+'</button>').join('');
  const options=[["all",langText("Toutes les directions", "All directions")], ...Object.entries(directions).filter(([id])=>
    id!=="non-renseignee" || cycles.some(c=>directionOf(c)===id))];
  $("#direction-filters").innerHTML=options.map(([id,name])=>'<button type="button" class="chip" data-direction="'+id+'" aria-pressed="'+(directionFilter===id)+'">'+
    (id==="all"?'':'<span class="direction-sign" aria-hidden="true">'+directionSigns[id]+'</span>')+name+'</button>').join('');
}
function renderIndex() {
  const found=cycles.filter(c=>isVisible(c)&&matchesSearch(c));
  $("#index-count").textContent=found.length+' cycle'+(found.length===1?'':'s')+(search.trim()?langText(' pour cette recherche', ' for this search'):'');
  $("#index-list").innerHTML=found.length ? found.map(c=>'<button type="button" class="index-item" data-jump="'+c.id+'" aria-pressed="'+(selected===c.id)+'" style="--chip:'+axes[c.axe].color+'"><span class="num">'+pad(c.id)+'</span><span><span class="idx-name">'+escape(c.titre)+'</span><span class="idx-meta"><span class="idx-theme">'+axes[c.axe].label+'</span> · '+directions[directionOf(c)]+(!c.clos?langText(' · En cours', ' · In progress'):'')+'</span></span></button>').join('') :
    '<div class="empty">' + langText("Aucun cycle ne correspond à votre sélection.", "No cycles match your selection.") + ' <button type="button" data-clear>' + langText("Effacer les filtres et la recherche", "Clear filters and search") + '</button></div>';
}
function selectCycle(id, {mobile=false, reveal=false, focusDetail=false}={}) {
  const c=byId.get(id);
  if(c && !isVisible(c)) {
    if(filter!==c.axe) filter="all";
    if(directionFilter!==directionOf(c)) directionFilter="all";
    renderFilters();
  }
  if(c && mode==="index" && !matchesSearch(c)) {search="";$("#search").value="";}
  selected=id;detail();draw();renderIndex();
  if(!c) {$("#announce").textContent=langText("Aucun cycle correspondant.", "No matching cycle.");return;}
  $("#announce").textContent=ref(id)+' · '+c.titre+' · '+directions[directionOf(c)];
  if(focusDetail) $("#detail h2").focus({preventScroll:true});
  if(mobile && window.matchMedia("(max-width:820px)").matches) $("#detail").scrollIntoView({block:"start"});
  if(reveal && mode==="carte") {
    const stage=$("#map-stage"), x=point.get(id).x/W*$("#map-frame").offsetWidth;
    if(x<stage.scrollLeft+16||x>stage.scrollLeft+stage.clientWidth-16) stage.scrollLeft=x-stage.clientWidth/2;
  }
}
function selectMatch(options={}) {
  const matches = c => isVisible(c) && (mode==="carte" || matchesSearch(c));
  const current=byId.get(selected);
  selectCycle(current && matches(current) ? selected : cycles.find(matches)?.id, options);
}
function switchMode(value) {
  mode=value;
  const mapMode=value==="carte";
  $("#map-pane").hidden=!mapMode;$("#zoom").hidden=!mapMode;$("#index-pane").hidden=mapMode;
  $("#board-title").textContent=mapMode?langText("Parcours des cycles", "Cycle paths"):langText("Index des cycles", "Cycle index");
  $("#nav-map").toggleAttribute("aria-current",mapMode);
  $("#nav-index").toggleAttribute("aria-current",!mapMode);
  (mapMode?$("#nav-map"):$("#nav-index")).setAttribute("aria-current","page");
  selectMatch({reveal:mapMode});
  if(!mapMode) $("#search").focus();
}
$(".filter-bar").addEventListener("click",e=>{
  const btn=e.target.closest("[data-axis],[data-direction]");if(!btn)return;
  const axis=btn.hasAttribute("data-axis");
  if(axis) filter=btn.dataset.axis;
  else directionFilter=btn.dataset.direction;
  isolate=false;
  renderFilters();selectMatch({reveal:true});
  $(axis?'[data-axis="'+filter+'"]':'[data-direction="'+directionFilter+'"]').focus({preventScroll:true});
});
$("#workspace").addEventListener("click",e=>{
  if(!e.target.closest("[data-clear]")) return;
  filter="all";directionFilter="all";isolate=false;search="";$("#search").value="";
  renderFilters();selectMatch({reveal:true});
  (mode==="carte" ? $('[data-axis="all"]') : $("#search")).focus();
});
graph.addEventListener("click",e=>{const hit=e.target.closest("[data-node]");if(hit)selectCycle(Number(hit.dataset.node),{mobile:true});});
graph.addEventListener("keydown",e=>{
  if(e.key==="Enter"||e.key===" ") {e.preventDefault();const id=Number(e.target.closest("[data-node]")?.dataset.node);selectCycle(id,{mobile:true,focusDetail:true});}
});
for(const container of [$("#index-list"),$("#detail")]) container.addEventListener("click",e=>{
  if(e.target.closest("#isolate")) {
    isolate=!isolate;filter="all";directionFilter="all";renderFilters();switchMode("carte");
    if(window.matchMedia("(max-width:820px)").matches) $("#workspace").scrollIntoView({block:"start"});
    else $("#isolate").focus({preventScroll:true});
    return;
  }
  const b=e.target.closest("[data-jump]");if(b)selectCycle(Number(b.dataset.jump),{mobile:true,reveal:true,focusDetail:e.detail===0});
});
$("#nav-map").onclick=()=>switchMode("carte");
$("#nav-index").onclick=()=>switchMode("index");
$(".brand").onclick=e=>{e.preventDefault();switchMode("carte");window.scrollTo(0,0);};
$("#search").addEventListener("input",e=>{search=e.target.value;selectMatch();});
for(const [id,step] of [["#zoom-in",.2],["#zoom-out",-.2],["#zoom-reset",0]]) $(id).onclick=()=>{
  zoom=step?Math.min(1.8,Math.max(.4,Math.round((zoom+step)*10)/10)):1;
  applyZoom();if(!step)$("#map-stage").scrollLeft=0;
};
window.addEventListener("resize",applyZoom);
window.addEventListener("hashchange",()=>{
  if(/^#cycle-/i.test(window.location.hash)) {
    const id=cycleFromHash() ?? defaultSelection;
    isolate=false;
    switchMode("carte");
    selectCycle(id,{reveal:true,mobile:true});
  }
});
$("#total").textContent=cycles.length;
$("#axes-count").textContent=new Set(cycles.map(c=>c.axe)).size;
$("#active-count").textContent=cycles.filter(c=>!c.clos).length;
$("#unknown-key").hidden=!cycles.some(c=>c.parents.some(parent=>relationType(relation(parent,c))==="inconnue"));
const day=new Intl.DateTimeFormat(langText("fr-FR", "en-US"),{day:"numeric",month:"long",year:"numeric"}).format(new Date(data.actualise+"T12:00:00"));
$("#fresh").textContent=langText("Relevé du ", "Snapshot from ")+day;
renderFilters();selectCycle(selected,{reveal:true,mobile:requestedCycle!==null});

window.atlasFragment=()=>{
  if (!location.hash && selected===defaultSelection) return "";
  return selected ? "#cycle-"+selected : "";
};
