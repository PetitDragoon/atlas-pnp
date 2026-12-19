# CYC-0070 · Audit indépendant du 29 novembre 2026

Source — OK. J’ai examiné le [manuscrit v1](../DRAFTS/CYC-0070.md) d’empreinte SHA-256 `8c25f38e2fe47ec9c8f71514329b735e8cded67f741a5ca903ca932b04b99771`. CYC-0056, §§ 2–3, rattache à P toute orientation aux quatre masques égaux et toute orientation de poids 1 ou 15. Son argument pour le poids 15 passe par la complémentation vers le poids 1 **avec lecture 0**, puis retrouve la lecture 1 avant le raccord à P. Les chemins de CYC-0070 utilisent les étiquettes d’origine. L’unique mutualisation géométrique concerne les tables horizontales des couches 1 et 3, après vérification de leurs incidences et supports locaux. Le noyau recompilé pour cet audit a le SHA-256 `0458128fb513d3770d4097b58b4295ba62895f3e50c970e2e2a3a0b02df105a9`. [Théorème d’ancrage](../DRAFTS/CYC-0056.md) · [Noyau des couches](../../07_EXPERIMENTS/CYC-0056/colonnes.cpp)

Logique — OK. Aux bords fixés, l’énumération choisit une fois les trois bits horizontaux de chaque A. Un quota restant de B doit se situer entre zéro et le nombre de ses voisins non traités, donc l’élagage conserve tous les mots possibles et impose le quota exact au dernier voisin. Deux mots admissibles qui diffèrent sur un cycle simple caché y ont une entrée et une sortie par site. Le parcours horizontal calcule donc ses vraies composantes. Leur produit se parcourt depuis **tout** représentant par quatre réglages successifs. Pour un tour droit de colonne commune \(c\ne0\), les quatre relations doivent porter sur ce même \(c\). À l’ajout de sa verticale, chaque témoin local inverse de 1 à 0 son bit horizontal \(4c\). Les témoins peuvent être préparés simultanément dans les quatre couches indépendantes. Le tour assemblé est alors dirigé et sa réversibilité justifie les unions dans les deux sens. Ainsi tout chemin du quotient se relève depuis chaque orientation complète. [Quotient et transferts](../../07_EXPERIMENTS/CYC-0070/profils.cpp)

Le constructeur traite toutes les unions avant de marquer les racines qui touchent une extrémité habitée de poids 1 ou 15. Il parcourt ensuite tous les produits de poids huit, y compris les produits distincts d’une même racine. L’ordre des mots exporte le minimum réel de chaque classe de couche. Les racines sont numérotées à l’intérieur d’un secteur. L’identifiant entre secteurs est le quadruplet des masques avec ses quatre minima horizontaux dans les couches étiquetées. Dans **chacun des 2 700 secteurs**, j’ai vérifié que le nombre de racines rencontrant le poids huit excède d’une unité le nombre de racines résiduelles et que chaque racine résiduelle rencontre un seul produit de poids huit. Parmi 5 634 racines rencontrées, 2 700 touchent déjà un extrême. L’arrivée mixte d’un détour appartient à un seul des produits énumérés. Une clé absente de la liste exhaustive des 2 934 exceptions atteint donc un extrême indépendamment de tous les détours. [Inventaire](../../07_EXPERIMENTS/RESULTS/CYC-0070-profils.jsonl) · [Recherche sur les orientations complètes](../../07_EXPERIMENTS/CYC-0070/detours.cpp)

Hypothèses — OK. J’ai reconstruit les couples d’extrémités des 256 liaisons à partir de \(i=x+4y\) et du décalage alterné des couches. La verticale \(64k+4i+3\) part de A vers le B de la couche précédente quand son bit vaut 1. Les quotas horizontaux de la couche \(k\) dépendent donc de \(I_k\) en A et de \(I_{k+1}\) en B. Chaque côté compte le même total de bits horizontaux, d’où les poids égaux. La lecture porte sur l’horizontale d’étiquette 0. Si 0 est commune, ses verticales restent fixes et treize colonnes sont disponibles pour les tours. Le seul extrême possible est 1 si ce bit est nul, 15 s’il vaut un. Si 0 est échangée, quatorze colonnes sont disponibles et les deux extrêmes sont candidats. La parité de chaque distance et la fermeture cyclique donnent deux jonctions portant la même paire de colonnes. Les deux jonctions, les deux colonnes et la phase sont étiquetées. Les sept autres bits positifs du masque initial donnent \(2\binom{14}{7}\) candidats dans chacun des 720 profils. Les deux facteurs de couches 1 et 3 restent libres l’un de l’autre. [Énoncé figé](../../01_PROBLEM/cycle-0070/spec.md) · [Incidences](../../../experiences/reseau_glace.py)

Contre-exemple — OK. La critique, SHA-256 `43eec0a1245bc752dbd0935e39488c93494b03fc36267968a6245a9b69541444`, distingue les effectifs du bon marquage des racines. La réponse de l’auteur, SHA-256 `f2303af7bc0d03adce89300af8ca7c1560da89ff85db6ffd533a7fce732ab54b`, précise la dépendance au constructeur et la portée des segments courts. J’ai comparé les 2 700 lignes de secteurs et les 2 934 clés aux sorties brutes des 120 paires et recompilé le quotient depuis ses sources pour deux paires. Les six paires de jonctions ont été rejouées pour chacune. Avec la colonne 0 commune, la sortie de \(\{1,4\}\) se reproduit à l’octet près (SHA-256 `64aa4dff21d505768f40ae6de83cd0ef5f961f192c185247b5d94fc7eeaa5295`). Avec 0 échangée, celle de \(\{0,10\}\) a le SHA-256 `7811a081a5236cd12fb8b52a68f824a32206c953bbeb7dd7027d4db8e6643bc6`. Le quadruplet adverse hexadécimal (0ed9,0ed3,0ed3,0ed9) donne de nouveau les multiplicités de couche (0,86,158,102). [Critique](../../07_EXPERIMENTS/CYC-0070/critique.md) · [Réponse](../../07_EXPERIMENTS/CYC-0070/reponse.md) · [Contrôle du quadruplet par rangées](../../07_EXPERIMENTS/CYC-0064/b_comptage.py)

Mon second contrôleur a suivi les 5 077 inversions des 2 934 lignes, dans le sens courant des flèches. Il a vérifié l’absence de la liaison 0, la fermeture du cycle, ses sites distincts, les 128 quotas et la lecture après chaque pas. Son parcours indépendant des cycles horizontaux simples sur les couches reconstruites donne respectivement 24, 28, 28 et 28 supports. En suivant ces mouvements, il retrouve les minima et les quatre cardinalités de chaque produit résiduel. Les segments se répartissent en 1 083 de longueur 1, 1 559 de longueur 2 et 292 de longueur 3. Les 971 arrivées aux masques égaux couvrent 10 127 259 orientations initiales. Les 1 963 arrivées mixtes couvrent 21 701 325 orientations. Parmi les 1 963 segments à arrivée mixte, 205 conservent le profil, 902 changent de jonctions en gardant la paire de colonnes et 856 changent de paire de colonnes. Le vérificateur archivé rejette trois altérations essayées séparément en mémoire, la suppression d’un départ, l’inversion de la lecture de son témoin et la permutation de deux liaisons dans le premier cycle. [Archive des sorties](../../07_EXPERIMENTS/RESULTS/CYC-0070-detours.jsonl) · [Vérificateur archivé](../../07_EXPERIMENTS/CYC-0070/verifier_detours.py)

J’ai également recherché, depuis chacune des **1 963 arrivées mixtes**, un raccord positif à un poids extrême, sans consulter les unions, les racines ou la liste résiduelle. Pour un produit visité, le parcours retrouve dans chaque couche tous les mots de la composante courante, retient ceux qui dirigent le tour d’une même colonne, puis forme les produits de leurs destinations. Les produits à explorer sont ordonnés par écart au poids extrême le plus proche, puis par longueur. Sur chaque chemin retourné, j’ai contrôlé l’orientation de chaque octogone et les quotas avant et après inversion. Le calcul aboutit **1 094 fois au poids 1 et 869 fois au poids 15**. Il trouve sept tours dans 1 177 cas, neuf dans 780 et onze dans six. Ces comptes décrivent les chemins trouvés entre réglages horizontaux, sans condition d’optimalité. La réserve sur l’archive agrégée est ainsi testée à chaque arrivée effective.

<details>
<summary>Rejouer le contrôle positif depuis la racine du projet</summary>

Le programme ci-dessous lit uniquement l’archive des détours. Il part de leurs arrivées après les 5 077 retournements déjà contrôlés. Les états de la file sont identifiés par le premier masque et les quatre mots minimaux. Un chemin mémorise le témoin choisi de part et d’autre de chaque tour.

```sh
python3 -B - <<'PY'
from pathlib import Path
from collections import Counter, defaultdict
import json

edges=[]
for k in range(4):
    d=1 if k%2 else -1
    for y in range(4):
        for x in range(4):
            site=lambda x,y,k: 32*(k%4)+8*(y%4)+2*(x%4)
            a=site(x,y,k)
            edges.extend([(a,site(u,v,h)+1) for u,v,h in ((x,y,k),(x+d,y,k),(x,y+d,k),(x,y,k-1))])
incidence=[sum(1<<e for e,ends in enumerate(edges) if x in ends) for x in range(128)]
def control(w):
    assert w&1 and w.bit_length()<=256 and all((w&i).bit_count()==2 for i in incidence)
# Énumérer les circuits horizontaux par les sommets de chaque couche, en dédoublant leurs supports.
loops=[{} for k in range(4)]
adj=defaultdict(list)
for e,(u,v) in enumerate(edges):
    if e and e%4 != 3:
        adj[u].append((v,e))
        adj[v].append((u,e))
def walk(v,seen,trail):
    for t,e in adj[v]:
        if t==seen[0] and 4<=len(seen)<=8:
            labels=trail+(e,)
            mask=sum(1<<(z%64) for z in labels)
            p=sum(1<<(z%64) for z in labels[::2])
            loops[v//32][mask]=min(p,mask^p)
        elif len(seen)<8 and t>seen[0] and t not in seen:
            walk(t,seen+(t,),trail+(e,))
for v in range(128): walk(v,(v,),())
horizontal=0x7777777777777777
known=[{} for _ in range(4)]
def component(k,w):
    if w not in known[k]:
        todo=[w]
        found={w}
        for s in todo:
            for support,alt in loops[k].items():
                q=s&support
                if q==alt or q==(support^alt):
                    t=s^support
                    if t not in found: found.add(t);todo.append(t)
        info=(min(found),len(found))
        for s in found: known[k][s]=info
    return known[k][w]
def masks(w):
    return tuple(sum(((w>>(64*k+4*c+3))&1)<<c for c in range(16)) for k in range(4))
def recover(r):
    a,b=r['colonnes']
    m=r['masque_initial']
    ms=[]
    for k in range(4):
        ms.append(m)
        if r['jonctions_bits'] & 1<<k: m ^= 1<<a|1<<b
    assert m==ms[0] and all(t.bit_count()==8 for t in ms)
    h=tuple(int(v,16) for v in r['horizontales_hex'])
    return tuple(ms),h
def encode(m,h):
    w=sum(x<<(64*k) for k,x in enumerate(h))
    for k in range(4):
        for c in range(16):
            if m[k]>>c&1: w |= 1<<(64*k+4*c+3)
    return w


from itertools import product
from heapq import heappush, heappop
from functools import lru_cache
from itertools import count
@lru_cache(maxsize=131072)
def words(k,w):
    todo=[w]
    found={w}
    for s in todo:
        for support,alt in loops[k].items():
            q=s&support
            if q==alt or q==(support^alt):
                t=s^support
                if t not in found: found.add(t);todo.append(t)
    return tuple(todo)
@lru_cache(maxsize=262144)
def destinations(k,h,c,z):
    res={}
    for u in words(k,h):
        if u>>(4*c)&1==1-z:
            t=component(k,u^(1<<(4*c)))[0]
            if t not in res: res[t]=u
    return res
def sample_search(initial,targets,maxnodes=100):
    start=masks(initial)[0]
    m=masks(initial)
    exception=0
    for v in m: exception|=v^start
    available=[c for c in range(1,16) if (exception>>c)&1==0]
    root=(start,tuple(component(k,(initial>>(64*k))&horizontal)[0] for k in range(4)))
    todo=[]
    def dist(s): return min(abs(s.bit_count()-t) for t in targets)
    seq=count()
    heappush(todo,(dist(start),0,next(seq),root))
    prev={root:None}
    explored=0
    while todo and explored<maxnodes:
        _,nb,_,current=heappop(todo)
        sm,hh=current
        if sm.bit_count() in targets:
            witness=[]
            while current!=root:
                current,c,before,after=prev[current]
                control(before)
                control(after)
                witness.append(c)
            return tuple(reversed(witness)),sm.bit_count(),explored
        explored+=1
        for c in available:
            z=sm>>c&1
            choices=[destinations(k,h,c,z) for k,h in enumerate(hh)]
            for targ in product(*choices):
                smtarget=sm^1<<c
                child=(smtarget,targ)
                if child in prev: continue
                mcur=tuple(x^start^sm for x in m)
                before=encode(mcur,tuple(dest[t] for dest,t in zip(choices,targ)))
                # Vérifier l'octogone, y compris les deux phases possibles.
                path=[64*((-k)%4)+4*c+off for k in range(4) for off in (0,3)]
                arcs=[edges[e] if before>>e&1 else edges[e][::-1] for e in path]
                assert (all(arcs[i][1]==arcs[(i+1)%8][0] for i in range(8))
                        or all(arcs[i][0]==arcs[(i+1)%8][1] for i in range(8)))
                after=before^sum(1<<e for e in path)
                prev[child]=(current,c,before,after)
                heappush(todo,(dist(smtarget),nb+1,next(seq),child))
    return (),0,explored

archives=Path('laboratoire/07_EXPERIMENTS/RESULTS/CYC-0070-detours.jsonl')
extremes=Counter()
longueurs=Counter()
for ligne in archives.read_text().splitlines():
    r=json.loads(ligne)
    m,h=recover(r)
    w=encode(m,h)
    for cycle in r['cycles']:
        w ^= sum(1<<e for e in cycle)
    fin=masks(w)
    if len(set(fin))==1:
        continue
    assert all(x.bit_count()==8 for x in fin)
    delta=0
    for k in range(4):
        delta |= fin[k]^fin[(k+1)%4]
    assert delta.bit_count()==2
    objectifs=(1,15) if delta&1 else (15 if fin[0]&1 else 1,)
    tours,poids,visites=sample_search(w,objectifs,90)
    assert visites<=38 and poids in objectifs
    extremes[poids]+=1
    longueurs[len(tours)]+=1
assert extremes=={1:1094,15:869} and longueurs=={7:1177,9:780,11:6}
print(extremes,longueurs)
PY
```

</details>

Formalisation — OK. J’ai recompilé le dénombrement par traces de matrices et obtenu les 720 lignes de B à l’octet près, SHA-256 `0ae92220b9876f743e140d858b8cc5ac6e5b526b4c2089bfdceb7f5bf3e47948`. Les entrées des matrices de deux lignes comptent au plus \(3^8\) affectations et la trace de quatre lignes au plus \(3^{16}\). Les produits et les sommes d’orientations accumulés en entier 64 bits font l’objet de contrôles de capacité. Les quotas et le bit de lecture interviennent dans la trace, indépendamment de l’usage de mouvements. Les 2 700 sous-totaux d’orientations et les 720 nombres de masques réalisables concordent avec le quotient. J’ai retrouvé les empreintes `fa200b1350629dbf56f2b01075a2b23b46ae823de180da3112b270be8a327753` et `4b81909ee3c1037dd862adce41493aa6833be3a2c833c00f9121a937415adcf3` des archives de profils et de détours. La formalisation disponible précise les quantificateurs, les témoins et le contrôle fini en langage mathématique. Aucune proposition Lean correspondante n’a été gelée ou compilée pour ce cycle. [Rapport du formaliseur](../../07_EXPERIMENTS/CYC-0070/formalisation.md) · [Dénombrement indépendant](../../07_EXPERIMENTS/CYC-0070/b_denombrement.cpp) · [Table de B](../../07_EXPERIMENTS/CYC-0070/b_profils.tsv)

Correspondance — OK. L’[énoncé figé](../../01_PROBLEM/cycle-0070/spec.md), SHA-256 `48ffd95747f910ac961af869cfd20518e778265e0d4f2489e21d8e4a48ea8795`, est satisfait au **niveau 3**. Les fibres des 4 854 596 quadruplets réalisables se décomposent en 18 892 014 produits de poids huit. La préparation seule couvre 879 114 965 835 416 orientations. Les 31 828 584 restantes dans 448 profils rejoignent également P. Le reste vaut donc **zéro sur 879 114 997 664 000 orientations et 720 profils**. Les longueurs de 1 à 3 concernent le segment étiqueté au départ du représentant canonique. La préparation éventuelle de ce représentant et la continuation vers P peuvent ajouter des pas. Le cycle laisse ouvertes la hauteur optimale sur l’ensemble de ces départs et la connexité des autres secteurs de la fibre. Il établit un résultat fini local sur `reseau(4)`.
