---
aliases:
  - "Famille 120 · Trouver un couplage maximum ou satisfaire des degrés imposés"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-120/README.md"
---

# Famille 120 · Trouver un couplage maximum ou satisfaire des degrés imposés

Statut — Appui théorique à la construction de témoins pour CYC-0016, CYC-0020 et CYC-0037.  
Relevé — 2026-11-28  
Mots-clés — couplage maximum, facteur à degrés prescrits, glace Ih, cercle de lampes, flot entier  
Concepts — recherche, decision, comptage, modele, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 27)

## Questions et réponses

**Comment trouver rapidement le plus grand nombre de paires voisines possibles sans employer deux fois le même sommet ?** Le manuscrit ramène la recherche à celle d’un couplage parfait dans un graphe de degré au plus trois, en gardant de quoi retrouver les arêtes d’origine. Le temps est presque linéaire à chaque exécution et la probabilité de rendre un couplage maximum atteint au moins deux tiers. [M1, p. 3 et 5, théorème 1.1 et §1.3]

**Comment certifier une orientation partielle de la glace par un facteur à degrés prescrits ?** Le choix des liaisons dans le graphe biparti doit réaliser les quotas résiduels aux sites. Sur le témoin de période deux, le comptage passe de seize facteurs à zéro avec la cinquième lecture opposée.

**Le nombre de couplages entre clauses et blocs donne-t-il le nombre de modèles du cercle ?** Un couplage fournit un choix de blocs pour construire un témoin. Les réglages locaux peuvent avoir des nombres de prolongements différents, comme le montre le cercle à six lampes.

## En mots simples

Chaque paire choisie empêche d’utiliser à nouveau ses deux extrémités. Une paire choisie trop tôt peut donc empêcher de former le plus grand nombre possible de paires. Le calcul transforme le réseau en un autre où chaque sommet a peu de voisins et garde la correspondance avec les liens de départ. Le tirage peut manquer la meilleure réponse, même si sa durée reste bornée.

## Ce qui a débloqué

- **Familles** — réduction, construction
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Ramener les questions de cardinalité à une recherche de couplage parfait de degré borné, avec décodage des arêtes du graphe d’entrée.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — La recherche d’un couplage parfait de degré au plus trois sert de sous-problème à la construction du témoin. — ancrage : « Le manuscrit ramène la recherche à celle d’un couplage parfait dans un graphe de degré au plus trois, en gardant de quoi retrouver les arêtes d’origine. »
- **Hypothèse qui rend l’outil applicable** — Le graphe simple est explicite, non orienté et non pondéré. — ancrage : « Pour tout graphe simple, non orienté, non pondéré, donné par listes d’adjacence, écrivons $n\ge 1$ pour son nombre de sommets, $m$ pour son nombre d’arêtes et $p=n+m$. »
- **Forme d’obstacle levé** — Il fallait rendre les arêtes d’une solution de taille maximum dans le temps annoncé. — ancrage : « Le temps est presque linéaire à chaque exécution et la probabilité de rendre un couplage maximum atteint au moins deux tiers. »
- **Ce que l’outil ne donne pas** — Pour des quotas prescrits, un refus isolé de l’algorithme aléatoire peut survenir alors qu’une solution existe.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict.** Sur le réseau de glace connu, un facteur à degrés prescrits donne exactement une orientation compatible. Sur le cercle à clauses disjointes, un couplage maximum permet de construire un réglage. Le manuscrit donne une borne presque linéaire pour chercher ces témoins. Le nombre de réglages sur un câblage disjoint arbitraire reste ouvert dans le laboratoire.

## Ce que démontre le manuscrit

M1 est l’unique manuscrit de cette famille. Un couplage est un ensemble d’arêtes dont aucune ne partage de sommet avec une autre. Pour tout graphe simple, non orienté, non pondéré, donné par listes d’adjacence, écrivons $n\ge 1$ pour son nombre de sommets, $m$ pour son nombre d’arêtes et $p=n+m$. Un même algorithme aléatoire renvoie les arêtes d’un couplage de cardinalité maximum avec probabilité au moins $2/3$. Pour **tout** tirage, il s’arrête après au plus $Cp^{1+\eta(p)}$ instructions, où $C$ est fixe et $\eta$ est positive ou nulle, décroissante au sens large et tend vers zéro. Le modèle compte les opérations sur des mots de taille logarithmique, les bits tirés, la lecture et l’écriture. [M1, p. 3, théorème 1.1] [OpenAI, *Almost-Linear-Time Maximum-Cardinality Matching in General Graphs*, 24 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Almost-Linear-Time-Maximum-Cardinality-Matching-in-Sparse-General-Graphs-September-24-2026/main.pdf)

Pour chaque sommet $v$, on peut aussi prescrire un entier $f(v)$ d’un mot, compris entre zéro et son degré inclus. On cherche alors un sous-ensemble d’arêtes qui en utilise exactement $f(v)$ en chaque sommet. Le corollaire donne la même forme de borne sur chaque exécution. Un facteur rendu est toujours valide. En l’absence de facteur, la réponse est toujours NON. S’il en existe un, le programme en rend un avec probabilité au moins $2/3$ et peut sinon répondre NON. La réduction construit un graphe auxiliaire dont un couplage parfait se décode en facteur. Construction et décodage coûtent $O(n+m\log(n+2))$ instructions chacun. Le lemme porte sur l’existence et l’extraction d’un témoin. [M1, p. 81, corollaire 10.1 et lemme 10.2, preuve p. 82]

## Glace · Quand un refus établit-il l’impossibilité ?

**Laboratoire.** Le réseau de glace idéal est biparti, tous ses sites ont quatre voisins et doivent recevoir deux flèches. Le flot de CYC-0016 décide exactement si des observations admettent un prolongement. Dans CYC-0020, cinq observations sur 16 sites passent la propagation et les six contrôles de tranche. Elles imposent pourtant cinq sorties sur une frontière de huit liaisons qui n’en autorise que quatre. [Audit de CYC-0016](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0016-audit.md) · [[2 - Constatations du laboratoire/2026-11-28-glace-apres-propagation|Témoin et coupure de CYC-0020]]

**Transfert.** Notons $A$ et $B$ les deux classes de sites. Un site de $A$ doit émettre deux flèches et un site de $B$ doit en recevoir deux. Chaque site est donc incident à exactement deux flèches de sens $A\to B$. Enlevons les liaisons observées et posons $f(v)=2-k(v)$, où $k(v)$ compte les flèches observées de ce sens incidentes à $v$. Si ce quota est négatif ou dépasse le nombre de liaisons encore libres au site, le préfixe est impossible. Sinon, les arêtes du facteur sont précisément les liaisons libres orientées de $A$ vers $B$ et toutes les autres vont de $B$ vers $A$. La correspondance est bijective. Pour un graphe explicite à $N$ sites et $M$ liaisons, former cette entrée et décoder un témoin coûte $O(N+M)$ opérations sur mots.

Un NON du corollaire, pris isolément, peut manquer un facteur existant. Pour certifier une extinction, le laboratoire dispose déjà du flot et d’une coupure vérifiable. M1 rappelle aussi un résultat antérieur de flot entier **déterministe** en $P^{1+o(1)}$ pour un réseau explicite de taille $P$ à capacités, demandes et coûts entiers polynomialement bornés. Il s’applique au réseau de flot du cycle, de taille $O(N+M)$, et fournit une coupe minimum. Cette borne vaut pour une interrogation statique. [M1, p. 7, lemme 2.1] [Construction locale du réseau de flot](../../../experiences/flot_glace.py)

## Lampes · Ce que garantit un bloc par clause

**Laboratoire.** Le cercle est fourni dans l’ordre, avec $L\ge 5$ lampes. Chaque fenêtre de trois lampes doit contenir les deux valeurs. Les $t$ clauses supplémentaires portent chacune sur trois positions distinctes et leurs supports sont deux à deux disjoints. CYC-0037 découpe le cercle en paires, avec un bloc de trois si $L$ est impair. Alterner les valeurs dans chaque bloc assure toutes les fenêtres. Toute famille de $k$ clauses occupe $3k$ positions et rencontre au moins $k$ blocs. Le théorème de Hall permet donc d’attribuer un bloc distinct à chaque clause. Il suffit d’y rendre vrai l’un de ses littéraux. Chaque entrée promise admet déjà un témoin. [Preuve de CYC-0037, § 5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

**Transfert.** Le graphe clauses–blocs a $t+\lfloor L/2\rfloor$ sommets et au plus $3t$ arêtes après suppression des incidences répétées. Sa construction, le choix d’un littéral par bloc attribué et l’écriture des $L$ bits coûtent ensemble $O(L+t)$ opérations. Tout couplage de taille $t$ couvre les clauses. Le théorème 1.1 permet ainsi de construire et vérifier un mot avec probabilité au moins $2/3$, en $(L+t)^{1+o(1)}$ instructions sur chaque exécution. Ici aussi, le lemme 2.1 permet une construction déterministe dans la même borne asymptotique, en faisant passer une unité de flot par clause et par bloc utilisé. Le rapport local donne $O(L+t^2)$ pour son prototype déterministe. Aucune accélération de ce prototype n’a été mesurée dans cette lecture. [Rapport de CYC-0037](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

## Contrôles et portée

- **Glace.** Sur les 32 liaisons du réseau de période deux, j’ai recompté les facteurs en choisissant les voisins de chaque site $A$ et en décrémentant les quotas des sites $B$. Pour les observations `0=0, 4=1, 8=1, 12=0`, j’obtiens **16** facteurs. J’en retrouve **16** après `16=0` et **0** après `16=1`. C’est un contrôle fini de la traduction et du sens des flèches.
- **Lampes.** J’ai énuméré les $2^6=64$ mots du cercle avec la clause positive sur les positions 1, 3 et 5. Le graphe a une clause et trois blocs, donc trois couplages de taille un. Le réglage des trois positions à 111 admet un seul prolongement. Chacun des six réglages mixtes en admet trois, soit **$1+6\times3=19$ mots**. Un algorithme qui livre un couplage ne donne pas ces multiplicités. Le cycle dispose de compteurs pour trois dispositions reconnues. [[2 - Constatations du laboratoire/2026-11-28-blocs-disjoints-trouver-et-compter|Démonstration et dénombrements locaux]]
- **Source et limites.** J’ai contrôlé la continuité des 86 pages du texte paginé, lu les passages cités et vérifié visuellement les énoncés des pages PDF 3, 7 et 81 sur des rendus à 200 dpi. La contre-lecture a porté sur les quantificateurs de temps et de succès, le risque de faux refus et la conservation des témoins. L’index Lean fourni ne répertorie pas ce manuscrit. Cette fiche repose sur un lecteur unique et deux petits calculs locaux. La preuve complète et l’algorithme de M1 n’ont pas fait l’objet d’une reproduction locale ni d’un audit indépendant ici. Le passage à 3-SAT général demanderait de traiter des clauses qui partagent leurs variables, ce qui fait disparaître la garantie de Hall utilisée ici.

## Travaux antérieurs employés

Liste établie d’après les notices bibliographiques et leurs renvois dans le texte de [M1, bibliographie p. PDF 83–86](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Almost-Linear-Time-Maximum-Cardinality-Matching-in-Sparse-General-Graphs-September-24-2026/main.pdf#page=83).

La [liste complète des 22 travaux](../../../laboratoire/02_LITERATURE/couplages-et-degres-prescrits-travaux-anterieurs.md) détaille aussi les autres étapes de la preuve.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| V. E. Beneš, *[Optimal rearrangeable multistage connecting networks](https://doi.org/10.1002/j.1538-7305.1964.tb04103.x)* | 1964 | Réseau réarrangeable récursif pour acheminer les ports et décoder un facteur (M1, lemmes 9.1 et 10.2). | à verser |
| Li Chen, Rasmus Kyng, Yang P. Liu, Simon Meierhans et Maximilian Probst Gutenberg, *[Almost-linear time algorithms for incremental graphs: Cycle detection, SCCs, s–t shortest path, and minimum-cost flow](https://arxiv.org/abs/2311.18295v1)* | 2023 | Les forêts dynamiques, les modifications de chemins et le relèvement des cycles sont adaptés aux changements de représentation (M1, §§5.4, 7 et 8). | à verser |
| Jack Edmonds, *[Paths, trees, and flowers](https://doi.org/10.4153/CJM-1965-045-4)* | 1965 | La contraction des blocs impairs conserve un témoin. L’algorithme déterministe sert aussi de recours polynomial (M1, lemme 2.4 et §3). | à verser |
| Philip Hall, *[On representatives of subsets](https://doi.org/10.1112/jlms/s1-10.37.26)* | 1935 | Le critère des représentants distincts décide si les lignes peuvent être injectées dans les blocs encore disponibles (M1, p. 16). | à verser |
| W. T. Tutte, *[A short proof of the factor theorem for finite graphs](https://doi.org/10.4153/CJM-1954-033-3)* | 1954 | La réduction par ports traduit les degrés prescrits en existence d’un couplage parfait (M1, §10). | à verser |
| Jan van den Brand, Li Chen, Rasmus Kyng, Yang P. Liu, Richard Peng, Maximilian Probst Gutenberg, Sushant Sachdeva et Aaron Sidford, *[A deterministic almost-linear time algorithm for minimum-cost flow](https://arxiv.org/abs/2309.16629v1)* | 2023 | Le flot entier déterministe en temps presque linéaire fournit une primitive exacte de flot maximum avec coupe (M1, lemme 2.1). | à verser |

## Liaisons

- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-28-glace-apres-propagation|Glace Ih après propagation locale jusqu’à stabilisation]] (applique la recherche presque linéaire d’un facteur à degrés prescrits aux orientations de)

## Liens Obsidian

- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-120/README.md`](../../../fiches/openai-math-120/README.md)
