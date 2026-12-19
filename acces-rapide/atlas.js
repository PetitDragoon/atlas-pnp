"use strict";
const $ = id => document.getElementById(id);
const query = $("query"), filter = $("filter"), pane = $("detail"), list = $("items");
const fold = s => String(s).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"");
const number = n => n.toLocaleString("fr-FR");
const code = i => "CYC-" + String(i).padStart(4,"0");
const titles = new Map(FICHES.map(f=>[f[0], f[1]]));
const related = new Map();
for(const [a,why,b] of LIENS) {
  for (const [id,x,y] of [[a,b,why],[b,a,"Lien entrant"]]) {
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
  return "../"+path;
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
  fiches:FICHES.map(f=>({id:f[0],title:f[1],sub:f[3]+" · "+(f[0].startsWith("openai-math")?"Veille":"Carnet"),tags:f[4],value:f})),
  cycles:cycles.map(c=>({id:String(c.id),title:c.titre,sub:code(c.id)+" · "+(c.clos?"Niveau "+c.niveau:"En cours"),tags:[c.clos?"clos":"ouvert","n"+c.niveau],value:c})),
  sources:REFERENCES.map(r=>({id:r[0],title:r[1]||r[7]||r[0],sub:r[0]+" · "+r[3],tags:[r[8]?"url":"papier",fold(r[4]).startsWith("gratuit")?"gratuit":"autre"],value:r}))
};
$("nf").textContent=number(FICHES.length); $("nc").textContent=cycles.length; $("ns").textContent=number(REFERENCES.length);
const opts={
  fiches:[["","Tous les concepts"],...Object.entries(CONCEPTS).sort((a,b)=>a[1].localeCompare(b[1],"fr"))],
  cycles:[["","Tous les cycles"],["ouvert","En cours"],["clos","Clos"],...Array.from({length:5},(_,i)=>["n"+i,"Niveau "+i])],
  sources:[["","Toutes les références"],["url","Avec un lien"],["gratuit","Accès signalé gratuit"],["papier","Sans lien direct"]]
};
let tab="", shown=[], active="", timer;
function showFiche(f) {
  const path="fiches/"+f[0]+".md";
  node("small",f[3]+"  /  FICHE"); node("h2",f[1]); node("p",f[2],pane,"note");
  const links=node("div",null,pane,"links");
  link("Fiche originale ↗","../"+path,links);
  const refs=[...new Set(f[6].match(/CYC-\d{4}/g)||[])].filter(x=>DEPOTS[Number(x.slice(4))]);
  for(const ref of refs.slice(0,12)) link(ref,"#cycles/"+Number(ref.slice(4)),links);
  node("p",f[5]); const rel=related.get(f[0])||[];
  if(rel.length) {
    const details=node("details",null);
    node("summary",rel.length+" relation"+(rel.length===1?"":"s")+" entre fiches",details);
    for(const [id,reason] of rel) {
      const row=node("p",reason+" · ",details);link(titles.get(id),"#fiches/"+encodeURIComponent(id),row);
    }
  }
  node("hr","");md(f[6],path);
}
function showCycle(c) {
  node("small",code(c.id)+"  /  "+(c.clos?"CLOS · NIVEAU "+c.niveau:"EN COURS · PHASE "+c.phase));
  node("h2",c.titre);
  const links=node("div",null,pane,"links");
  link("Carte du cycle ↗","../laboratoire/carte/index.html#cycle-"+c.id,links);
  if(c.source)link("Document source ↗","../"+c.source,links);
  for(const parent of c.parents)link("Précédent "+code(parent),"#cycles/"+parent,links);
  for(const [label,val] of [["Question",c.question],["Résultat",c.resultat],["Limite",c.limite],["Décision",c.motifDecision],["Critère d’arrêt",c.critereArret]]) {
    if(val){node("h3",label);node("p",val,pane,label==="Limite"?"note":"");}
  }
  const docs=DEPOTS[c.id]||{};
  node("h3","Pièces du cycle");
  const sel=node("select",null); sel.setAttribute("aria-label","Choisir une pièce");
  sel.add(new Option("Consulter les "+Object.keys(docs).length+" dépôts…",""));
  const labels={spec:"Énoncé",litterature:"Bibliographie",carte:"Carte des obligations",critique:"Critique",demonstration:"Démonstration",experience:"Expérience",audit:"Audit",formalisation:"Formalisation"};
  for(const k of Object.keys(docs))sel.add(new Option(labels[k]||k,k));
  const raw=node("pre","");raw.hidden=true;
  sel.onchange=()=>{raw.textContent=docs[sel.value]||"";raw.hidden=!sel.value;};
  const notes=FICHES.filter(f=>f[6].includes(code(c.id)));
  if(notes.length) node("h3","Fiches qui citent ce cycle");
  for(const f of notes)link(f[1],"#fiches/"+encodeURIComponent(f[0]),node("p",null));
}
function showSource(r){
  node("small",r[0]+"  /  "+r[3]);node("h2",r[1]||r[7]||r[0]);node("p",r[2]);
  node("p",[r[6],r[5]].filter(Boolean).join(" · "));
  node("p","Accès relevé dans le carnet · "+(r[4]||"à vérifier"),pane,"note");
  if(r[8]) link("Consulter la source externe ↗",r[8]);
  else node("p","Pas de lien direct enregistré. Cherchez le titre ou l’identifiant dans un catalogue de bibliothèque.");
  if(r[7])node("p","Clé bibliographique · "+r[7]);
  node("p","Les conditions de consultation et de réutilisation sont celles de la source. Vérifiez la version et la licence sur le site d’origine.");
}
function guide(){
  pane.replaceChildren();node("small","PRISE EN MAIN");node("h2","Trois chemins dans le carnet");
  for(const [name,url,help] of [
    ["Lire la première fiche","#fiches/01-probleme","Cherchez des mots sans tenir compte des accents ou filtrez par concept. Dépliez les relations pour suivre les renvois."],
    ["Consulter le cycle 1","#cycles/1","Repérez son résultat et sa limite. Choisissez ensuite un dépôt pour lire l’énoncé, la critique ou l’audit."],
    ["Retrouver un article","#sources","Utilisez un auteur, un titre ou un identifiant. Seuls les liens externes nécessitent Internet."],
    ["Explorer le réseau en 3D","../second_cerveau_obsidian/atelier_3d/app/hors-ligne.html","La carte montre les liens éditoriaux et les voisinages précalculés. Une proximité suggère une lecture. Elle ne prouve aucune implication."]
  ]) {link(name,url,node("h3",null));node("p",help);}
  node("p","Les niveaux 0 à 4 mesurent la validation d’un résultat local. Une clôture ne règle pas à elle seule P contre NP.",pane,"note");
  node("p","Raccourci / pour chercher. Les flèches du navigateur vous ramènent aux documents consultés.");
}
function render(item){
  pane.replaceChildren();pane.scrollTop=0;active=item?.id||"";
  for(const a of list.querySelectorAll("a")) {
    if(a.dataset.id===active)a.setAttribute("aria-current","true");else a.removeAttribute("aria-current");
  }
  if(!item){node("h2","Aucun résultat");node("p","Essayez un autre mot ou effacez le filtre.");return;}
  ({fiches:showFiche,cycles:showCycle,sources:showSource})[tab](item.value);
}
function page(start){
  const n=Math.min(shown.length,start+60);
  for(const item of shown.slice(start,n)){
    const a=link("","#"+tab+"/"+encodeURIComponent(item.id),list);
    a.dataset.id=item.id;node("small",item.sub,a);a.append(item.title);
    if(item.id===active)a.setAttribute("aria-current","true");
  }
  if(n<shown.length){
    const b=node("button","Afficher la suite",list);b.onclick=()=>{b.remove();page(n);};
  }
}
function find(id){
  const words=fold(query.value).trim().split(/\s+/).filter(Boolean);
  shown=data[tab].filter(item=>{
    if(filter.value&&!item.tags.includes(filter.value))return false;
    if(!words.length)return true;
    if(!item.search)item.search=fold(item.sub+" "+(tab==="fiches"?[item.id,item.title,item.value[5],item.value[6],...item.tags.map(x=>CONCEPTS[x]||"")].join(" "):JSON.stringify(item.value)));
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
  if(selected && shown.indexOf(selected)>=60)shown=[selected,...shown.filter(x=>x!==selected)];
  $("count").textContent=number(shown.length)+(shown.length>1?" résultats":" résultat");
  list.replaceChildren();list.parentElement.scrollTop=0;page(0);render(selected||shown[0]);
}
function route(){
  const [name,hash]=location.hash.slice(1).split("/");
  const next=Object.hasOwn(data,name)?name:"fiches";
  let id="";
  try{id=decodeURIComponent(hash||"");}catch{}
  if(next!==tab || (!hash && name==="aide")) {
    tab=next;query.value="";filter.replaceChildren();
    for(const [v,t] of opts[tab])filter.add(new Option(t,v));
    query.placeholder={fiches:"Un mot, une idée, un titre…",cycles:"Un numéro, un résultat, une limite…",sources:"Un auteur, un titre, un DOI…"}[tab];
    for(const a of document.querySelectorAll(".tabs a")) {
      if(a.hash==="#"+tab)a.setAttribute("aria-current","page");else a.removeAttribute("aria-current");
    }
  }
  find(id);if(name==="aide")guide();
  if((hash||name==="aide") && innerWidth<=780)pane.scrollIntoView();
}
function search(){
  history.replaceState(null,"","#"+tab);find();
}
$("reset").onclick=()=>{query.value="";filter.value="";search();query.focus();};
query.oninput=()=>{clearTimeout(timer);timer=setTimeout(search,90);};
filter.onchange=search;
for(const a of document.querySelectorAll(".tabs a"))a.addEventListener("click",e=>{
  e.preventDefault(); clearTimeout(timer);
  history.pushState(null,"",a.hash); tab="";route();
});
window.onhashchange=route;
document.addEventListener("keydown",e=>{if(e.key==="/"&&document.activeElement!==query){e.preventDefault();query.focus();}});
route();
