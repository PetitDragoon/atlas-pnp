"use strict";
const langText = (fr, en) => document.documentElement.lang === "en" ? en : fr;

const {notes:FICHES, liens:LIENS, concepts:CONCEPTS} = window.ATLAS;
const repository = "https://github.com/PetitDragoon/atlas-pnp/blob/main/";
const paths = new Set();
const cache = new Map();
let wordsIndex, requestId = 0, renderId = 0;
async function load(path) {
  if(!cache.has(path)) {
    const pending = fetch((path==="chemins" && document.documentElement.lang==="en" ? "../data/" : "data/")+path+".json").then(response=>{
      if(!response.ok) throw new Error("HTTP "+response.status);
      return response.json();
    }).catch(error=>{cache.delete(path);throw error;});
    cache.set(path,pending);
  }
  return cache.get(path);
}
function failed(){
  pane.replaceChildren();
  node("h2",langText("Lecture interrompue", "Could not load this page"));
  node("p",langText("Vérifiez votre connexion, puis réessayez.", "Check your connection and try again."));
  node("button",langText("Réessayer", "Retry")).onclick=route;
  link(langText(" Voir le dépôt sur GitHub", " View repository on GitHub"),repository.replace("/blob/main/",""));
}
const $ = id => document.getElementById(id);
const query = $("query"), filter = $("filter"), pane = $("detail"), list = $("items");
const fold = s => String(s).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"");
const number = n => n.toLocaleString(langText("fr-FR", "en-US"));
const code = i => "CYC-" + String(i).padStart(4,"0");
const titles = new Map(FICHES.map(f=>[f[0], f[1]]));
const related = new Map();
for(const [a,why,b] of LIENS) {
  for (const [id,x,y] of [[a,b,why],[b,a,langText("Lien entrant", "Incoming link")]]) {
    if (!related.has(id)) related.set(id,[]);
    related.get(id).push([x,y]);
  }
}
function node(tag,text,parent=pane,cls="") {
  const x = document.createElement(tag);
  if(text !== null) x.textContent = text;
  if(cls) x.className = cls;
  parent.append(x); return x;
}
function link(text,url,parent=pane) {
  const a=node("a",text,parent); a.href=url;
  if(!url.startsWith("#")) { a.target="_blank"; a.rel="noopener noreferrer"; }
  return a;
}
function internal(raw,src) {
  if(/^https?:\/\//i.test(raw)) return raw;
  if(/^[a-z][\w+.-]*:|^[/\\]|^#/i.test(raw)) return "";
  const parts=src.split("/").slice(0,-1);
  for(const s of raw.split("/")) {
    if(s==="..") { if(!parts.length) return ""; parts.pop(); }
    else if(s!==".") parts.push(s);
  }
  const path=parts.join("/");
  const id=path.replace(/^fiches\//,"").split("#")[0].replace(/\.md$/,"");
  if(path.startsWith("fiches/") && titles.has(id)) return "#fiches/"+encodeURIComponent(id);
  const c=path.match(/\/CYC-(\d{4})\.md/i);
  if(c && path.includes("SESSION_REPORTS")) return "#cycles/"+Number(c[1]);
  if(!/\.(?:md|txt|lean|csv|json|py)(?:#.*)?$/i.test(path)) return "";
  const [clean, hash]=path.split("#");
  let key;
  try {key=decodeURIComponent(clean);} catch {return "";}
  if(!paths.has(key)) return "";
  return repository+encodeURI(key)+(hash?"#"+encodeURIComponent(hash):"");
}
function md(text,src="") {
  let pre=null;
  for (const line of text.split("\n")) {
    if(line.startsWith("~~~") || line.startsWith("\x60\x60\x60")) {
      pre=pre ? null : node("pre",""); continue;
    }
    if(pre) {pre.append(line+"\n");continue;}
    if(!line.trim())continue;
    const p=node(/^#{1,5} /.test(line)?"h3":"p",null);
    const s=line.replace(/^#{1,5} /,"").replace(/^[-*] /,"• ");
    let pos=0;
    for(const m of s.matchAll(/\[([^\]]+)\]\(<?([^)\s>]+)>?\)|\*\*([^*]+)\*\*|\x60([^\x60]+)\x60/g)){
      p.append(s.slice(pos,m.index));
      if(m[1]) {
        const url=internal(m[2],src);
        if(url) link(m[1],url,p); else p.append(m[1]);
      } else node(m[3]?"strong":"code",m[3]||m[4],p);
      pos=m.index+m[0].length;
    }
    p.append(s.slice(pos));
  }
}
const cycles = CARTE.cycles.slice().sort((a,b)=>b.id-a.id);
const data={
  fiches:FICHES.map(f=>({id:f[0],title:f[1],sub:f[3]+" · "+(f[0].startsWith("openai-math")?langText("Veille", "Research watch"):langText("Carnet", "Notebook")),tags:f[4],value:f})),
  cycles:cycles.map(c=>({id:String(c.id),title:c.titre,sub:code(c.id)+" · "+(c.clos?langText("Niveau ", "Level ")+c.niveau:langText("En cours", "In progress")),tags:[c.clos?"clos":"ouvert","n"+c.niveau],value:c})),
  sources:[]
};
function sourceRecords(rows){
  return rows.map(r=>({id:r[0],title:r[1]||r[7]||r[0],sub:r[0]+" · "+r[3],
    tags:[r[8]?"url":"papier",/^(gratuit|free)/.test(fold(r[4]))?"gratuit":"autre"],value:r}));
}
$("nf").textContent=number(FICHES.length); $("nc").textContent=cycles.length;
$("ns").textContent=number(ATLAS.references);
const opts={
  fiches:[["",langText("Tous les concepts", "All concepts")],...Object.entries(CONCEPTS).sort((a,b)=>a[1].localeCompare(b[1],langText("fr", "en")))],
  cycles:[["",langText("Tous les cycles", "All cycles")],["ouvert",langText("En cours", "In progress")],["clos",langText("Clos", "Closed")],...Array.from({length:5},(_,i)=>["n"+i,langText("Niveau ", "Level ")+i])],
  sources:[["",langText("Toutes les références", "All references")],["url",langText("Avec un lien", "With a link")],["gratuit",langText("Accès signalé gratuit", "Listed as free")],["papier",langText("Sans lien direct", "No direct link")]]
};
let tab="", shown=[], active="", timer;
function showFiche(f,body) {
  const path="fiches/"+f[0]+".md";
  node("small",f[3]+langText("  /  FICHE", "  /  NOTE")); node("h2",f[1]); node("p",f[2],pane,"note");
  const links=node("div",null,pane,"links");
  link(langText("Fiche originale ↗", "Original note (FR) ↗"),repository+encodeURI(path),links);
  const refs=f[7].filter(x=>cycles.some(c=>code(c.id)===x));
  for(const ref of refs.slice(0,12)) link(ref,"#cycles/"+Number(ref.slice(4)),links);
  node("p",f[5]); const rel=related.get(f[0])||[];
  if(rel.length) {
    const details=node("details",null);
    node("summary",rel.length+" relation"+(rel.length===1?"":"s")+langText(" entre fiches", " between notes"),details);
    for(const [id,reason] of rel) {
      const row=node("p",reason+" · ",details);link(titles.get(id),"#fiches/"+encodeURIComponent(id),row);
    }
  }
  node("hr","");md(body,path);
}
function showCycle(c,docs) {
  node("small",code(c.id)+"  /  "+(c.clos?langText("CLOS · NIVEAU ", "CLOSED · LEVEL ")+c.niveau:langText("EN COURS · PHASE ", "IN PROGRESS · PHASE ")+c.phase));
  node("h2",c.titre);
  const links=node("div",null,pane,"links");
  link(langText("Carte du cycle ↗", "View on cycle map ↗"),"carte/#cycle-"+c.id,links);
  if(c.source)link(langText("Document source ↗", "Source document (FR) ↗"),repository+encodeURI(c.source),links);
  for(const parent of c.parents)link(langText("Précédent ", "Previous ")+code(parent),"#cycles/"+parent,links);
  for(const [label,val] of [["Question",c.question],[langText("Résultat", "Result"),c.resultat],[langText("Limite", "Limitation"),c.limite],[langText("Décision", "Decision"),c.motifDecision],[langText("Critère d’arrêt", "Stopping criterion"),c.critereArret]]) {
    if(val){node("h3",label);node("p",val,pane,label===langText("Limite", "Limitation")?"note":"");}
  }
  node("h3",langText("Pièces du cycle", "Cycle documents"));
  const sel=node("select",null); sel.setAttribute("aria-label",langText("Choisir une pièce", "Choose a document"));
  sel.add(new Option(langText("Consulter les ", "Browse ")+Object.keys(docs).length+langText(" dépôts…", " documents…"),""));
  const labels={spec:langText("Énoncé", "Problem statement"),litterature:langText("Bibliographie", "Bibliography"),carte:langText("Carte des obligations", "Proof obligations"),critique:"Critique",demonstration:langText("Démonstration", "Proof"),experience:langText("Expérience", "Experiment"),audit:"Audit",formalisation:langText("Formalisation", "Formalization"),
    "exploration-a":"Exploration A","exploration-b":"Exploration B","exploration-c":"Exploration C",
    "recherche-c":langText("Recherche C", "Search C"),confrontation:langText("Confrontation", "Comparison"),
    "source-lean":langText("Source Lean", "Lean source"),"cible-lean":langText("Cible Lean", "Lean target"),"journal-lean":langText("Journal Lean", "Lean log")};
  for(const k of Object.keys(docs))sel.add(new Option(labels[k]||k,k));
  const raw=node("pre","");raw.hidden=true;
  sel.onchange=()=>{
    raw.textContent=docs[sel.value]||"";raw.hidden=!sel.value;
    history.replaceState(null,"",window.atlasFragment());
  };
  const part=location.hash.split("/")[2];
  if(part && Object.hasOwn(docs,part)) {sel.value=part; sel.onchange();}
  const notes=FICHES.filter(f=>f[7].includes(code(c.id)));
  if(notes.length) node("h3",langText("Fiches qui citent ce cycle", "Notes citing this cycle"));
  for(const f of notes)link(f[1],"#fiches/"+encodeURIComponent(f[0]),node("p",null));
}
function showSource(r){
  node("small",r[0]+"  /  "+r[3]);node("h2",r[1]||r[7]||r[0]);node("p",r[2]);
  node("p",[r[6],r[5]].filter(Boolean).join(" · "));
  node("p",langText("Accès relevé dans le carnet · ", "Recorded access · ")+(r[4]||langText("à vérifier", "to be checked")),pane,"note");
  if(r[8]) link(langText("Consulter la source externe ↗", "Open external source ↗"),r[8]);
  else node("p",langText("Pas de lien direct enregistré. Cherchez le titre ou l’identifiant dans un catalogue de bibliothèque.", "No direct link on file. Look up the title or identifier in a library catalog."));
  if(r[7])node("p",langText("Clé bibliographique · ", "Bibliographic key · ")+r[7]);
  node("p",langText("Les conditions de consultation et de réutilisation sont celles de la source. Vérifiez la version et la licence sur le site d’origine.", "Access and reuse follow the source’s terms. Check the version and license on its website."));
}
function guide(){
  pane.replaceChildren();node("small",langText("PRISE EN MAIN", "GETTING STARTED"));node("h2",langText("Quatre chemins dans le carnet", "Four ways to explore the notebook"));
  for(const [name,url,help] of [
    [langText("Lire la première fiche", "Read the first note"),"#fiches/01-probleme",langText("Cherchez des mots sans tenir compte des accents ou filtrez par concept. Dépliez les relations pour suivre les renvois.", "Search by keyword or filter by concept. Accents are optional. Expand the connections to follow links between notes.")],
    [langText("Consulter le cycle 1", "Explore cycle 1"),"#cycles/1",langText("Repérez son résultat et sa limite. Choisissez ensuite un dépôt pour lire l’énoncé, la critique ou l’audit.", "Find the result and its limitations. Then choose a document to read the statement, critique or audit.")],
    [langText("Retrouver un article", "Find a paper"),"#sources",langText("Utilisez un auteur, un titre ou un identifiant. Les liens externes ouvrent le site de la source.", "Enter an author, title or identifier. External links open the source website.")],
    [langText("Explorer le réseau en 3D", "Explore the 3D network"),"3d/",langText("La carte montre les liens éditoriaux et les voisinages précalculés. Une proximité suggère une lecture. Elle ne prouve aucune implication.", "The map shows editorial links and precomputed similarities. Proximity suggests further reading. It does not prove an implication.")]
  ]) {link(name,url,node("h3",null));node("p",help);}
  node("p",langText("Les niveaux 0 à 4 mesurent la validation d’un résultat local. Une clôture ne règle pas à elle seule P contre NP.", "Levels 0 to 4 measure the validation of a local result. Closing a cycle does not by itself settle P vs NP."),pane,"note");
  node("p",langText("Appuyez sur / pour chercher. Sélectionnez un résultat, puis utilisez ↑ et ↓ pour lire les résultats précédents et suivants.", "Press / to search. Select a result, then use ↑ and ↓ to read the previous and next results."));
}
async function render(item){
  const token=++renderId;
  pane.replaceChildren(); pane.scrollTop=0; active=item?.id||"";
  list.querySelector("a[aria-current]")?.removeAttribute("aria-current");
  if(item) list.querySelector('a[data-index="'+shown.indexOf(item)+'"]')?.setAttribute("aria-current","true");
  if(!item){node("h2",langText("Aucun résultat", "No results"));node("p",langText("Essayez un autre mot ou effacez le filtre.", "Try a different word or clear the filter."));return;}
  if(tab==="sources"){showSource(item.value);return;}
  node("h2",item.title);node("p",langText("Chargement…", "Loading…"));
  try{
    const isNote=tab==="fiches";
    const content=await load(isNote ? "notes/"+item.value[6] : "cycles/"+item.id);
    if(isNote && !paths.size)for(const path of await load("chemins"))paths.add(path);
    if(token!==renderId)return;
    pane.replaceChildren();
    if(isNote) showFiche(item.value,content); else showCycle(item.value,content);
  }catch{if(token===renderId)failed();}
}
const batchSize=60;
function page(start, position="initial"){
  const end=Math.min(shown.length,start+batchSize);
  const rows=document.createDocumentFragment();
  function more(label,offset,direction){
    const button=node("button",label,rows);
    button.onclick=()=>{
      button.remove();
      page(offset,direction);
    };
  }
  if(position!=="after" && start>0) more(langText("Afficher les précédents","Show previous"),start-batchSize,"before");
  for(let i=start;i<end;i++){
    const item=shown[i];
    const a=link("","#"+tab+"/"+encodeURIComponent(item.id),rows);
    a.dataset.id=item.id;
    a.dataset.index=i;
    node("small",item.sub,a);a.append(item.title);
  }
  if(position!=="before" && end<shown.length) more(langText("Afficher la suite","Show more"),end,"after");
  if(position==="before") list.prepend(rows); else list.append(rows);
}
async function find(id){
  const words=fold(query.value).trim().split(/\s+/).filter(Boolean);
  const token=++requestId;
  ++renderId;
  const refs = tab==="sources" && !data.sources.length;
  const fulltext = tab==="fiches" && words.length && !wordsIndex;
  if(refs || fulltext){
    list.replaceChildren();pane.replaceChildren();
    $("count").textContent=refs?langText("Chargement des références…", "Loading references…"):langText("Chargement de l’index…", "Loading index…");
    try{
      if(refs)data.sources=sourceRecords(await load("references"));
      else wordsIndex=await load("mots");
    }catch{if(token===requestId)failed();return;}
    if(token!==requestId)return;
  }
  shown=data[tab].filter(item=>{
    if(filter.value&&!item.tags.includes(filter.value))return false;
    if(!words.length)return true;
    if(!item.search)item.search=fold(item.sub+" "+(tab==="fiches"?[item.id,item.title,item.value[5],item.value[7],wordsIndex[item.value[6]],...item.tags.map(x=>CONCEPTS[x]||"")].join(" "):JSON.stringify(item.value)));
    return words.every(w=>item.search.includes(w));
  });
  if(words.length) {
    for(const item of shown) {
      const title=fold(item.title), subtitle=fold(item.sub);
      const tags=fold(tab==="fiches"?item.value[5]:tab==="sources"?item.value[2]:"");
      item.rank=words.reduce((v,w)=>v+(title.includes(w)?8:subtitle.includes(w)?6:tags.includes(w)?3:0),0);
    }
    shown.sort((a,b)=>b.rank-a.rank);
  }
  const selected=shown.find(x=>x.id===id);
  if(id && !selected && (query.value||filter.value)){query.value="";filter.value="";return find(id);}
  const index=selected ? shown.indexOf(selected) : 0;
  $("count").textContent=number(shown.length)+(shown.length>1?langText(" résultats", " results"):langText(" résultat", " result"));
  list.replaceChildren();
  list.parentElement.scrollTop=0;
  page(index-index%batchSize);
  render(selected||shown[0]);
  if(index>0){
    const row=list.querySelector("a[aria-current]");
    list.parentElement.scrollTop=row.getBoundingClientRect().top-list.getBoundingClientRect().top;
  }
}
function route(){
  clearTimeout(timer);
  const [name,hash]=location.hash.slice(1).split("/");
  const next=Object.hasOwn(data,name)?name:"fiches";
  let id="";
  try{id=decodeURIComponent(hash||"");}catch{}
  if(next!==tab || !hash) {
    tab=next;query.value="";filter.replaceChildren();
    for(const [v,t] of opts[tab])filter.add(new Option(t,v));
    query.placeholder={fiches:langText("Un mot, une idée, un titre…", "A word, an idea, a title…"),cycles:langText("Un numéro, un résultat, une limite…", "A number, a result, a limitation…"),sources:langText("Un auteur, un titre, un DOI…", "An author, a title, a DOI…")}[tab];
    for(const a of document.querySelectorAll(".tabs a")) {
      if(a.hash==="#"+tab)a.setAttribute("aria-current","page");else a.removeAttribute("aria-current");
    }
  }
  if(name==="aide") active="";
  find(id);if(name==="aide"){++renderId;guide();}
  if((hash||name==="aide") && innerWidth<=780)pane.scrollIntoView();
}
function search(){
  clearTimeout(timer);
  history.replaceState(null,"","#"+tab);find();
}
$("reset").onclick=()=>{query.value="";filter.value="";search();query.focus();};
query.oninput=()=>{clearTimeout(timer);timer=setTimeout(search,90);};
filter.onchange=search;
for(const a of document.querySelectorAll(".tabs a"))a.addEventListener("click",e=>{
  e.preventDefault(); clearTimeout(timer);
  history.pushState(null,"",a.hash); tab="";route();
});
// Keep the results mounted so moving the selection preserves focus and scroll.
function selectResult(row, byKey){
  clearTimeout(timer);
  const item=shown[Number(row.dataset.index)];
  if(row.hash!==location.hash){
    if(byKey) history.replaceState(null,"",row.hash);
    else history.pushState(null,"",row.hash);
  }
  render(item);
  row.focus({preventScroll:true});
  if(byKey) row.scrollIntoView({block:"nearest",inline:"nearest"});
  else if(innerWidth<=780) pane.scrollIntoView();
}
list.addEventListener("click",event=>{
  const row=event.target.closest("a[data-index]");
  if(!row || event.button!==0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey)return;
  event.preventDefault();
  selectResult(row,false);
});
list.addEventListener("keydown",event=>{
  if(event.key!=="ArrowDown" && event.key!=="ArrowUp")return;
  if(event.ctrlKey || event.metaKey || event.shiftKey || event.altKey)return;
  const row=event.target.closest("a[data-index]");
  if(!row)return;
  event.preventDefault();
  const down=event.key==="ArrowDown";
  const adjacent=()=>down ? row.nextElementSibling : row.previousElementSibling;
  if(adjacent()?.matches("button")) adjacent().click();
  const next=adjacent();
  if(next)selectResult(next,true);
});
window.atlasFragment=()=>{
  if(!location.hash || location.hash==="#aide") return location.hash;
  const part=pane.querySelector("select")?.value;
  return "#"+tab+(active?"/"+encodeURIComponent(active):"")+(part?"/"+part:"");
};
window.onhashchange=route;
document.addEventListener("keydown",e=>{if(e.key==="/"&&document.activeElement!==query){e.preventDefault();query.focus();}});
route();
