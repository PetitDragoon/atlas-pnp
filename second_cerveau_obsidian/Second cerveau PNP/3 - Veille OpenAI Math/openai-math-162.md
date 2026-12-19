---
aliases:
  - "Famille 162 · Combien de sommets faut-il pour toucher toutes les arêtes ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-162/README.md"
---

# Famille 162 · Combien de sommets faut-il pour toucher toutes les arêtes ?

Statut — Appui de preuve à l’existence d’un choix de blocs distincts dans CYC-0037, sous sa promesse de clauses disjointes.  
Relevé — 2026-11-28  
Mots-clés — conjecture de couverture de Ryser, hypergraphes, transversale indépendante, domination totale, cercle signé  
Concepts — borne, decision, verification, transfert, promesse
Repasse — 2026-12-02, GPT (repasse complète, lot 31)

## Questions et réponses

**Comment faire en sorte que deux arêtes se rencontrent toujours, alors qu’en prenant un sommet de moins que la taille d’une arête on ne les touche pas toutes ?** Les deux constructions partent d’un plan fini et gardent une partie par direction. Elles préservent les rencontres entre arêtes tout en écartant chaque couverture qui aurait un sommet de moins qu’une arête. Le premier exemple vaut sur les plans d’ordre premier assez grand, le second sur certaines extensions de degré impair assez grand d’un corps premier dont l’ordre est assez grand et congru à deux modulo trois.

**Que compare la conjecture de couverture de Ryser dans un hypergraphe r-parti ?** Elle compare le minimum de sommets touchant toutes les arêtes au maximum d’arêtes deux à deux disjointes. Dans un exemple intersectant non vide, ce maximum est un.

**À quelle étape du cercle de clauses intervient une transversale ou un système de représentants distincts ?** Chaque clause doit choisir un bloc alternant qu’elle peut orienter et qu’aucune autre ne choisit. L’argument de domination vérifie l’existence sur les supports disjoints.

## En mots simples

On peut toucher toutes les arêtes en prenant tous les sommets de l’une d’elles. Pour montrer que chacun de ces sommets compte, il faut aussi envisager les choix qui mélangent plusieurs parties. Dans la première construction, on réunit certaines droites parallèles et on en partage d’autres. Chaque fois qu’une rencontre risque de disparaître, une autre direction la préserve. Dans la seconde construction, il faut choisir plusieurs copies à la fois pour éviter de créer une petite couverture.

## Les deux contre-exemples

Une arête choisit un sommet dans chacune de $r$ parties. On souhaite toucher toutes les arêtes avec le moins de sommets possible, en ayant le droit de les prendre dans plusieurs parties. Ryser conjecturait que ce minimum $\tau$ vérifie $\tau\le(r-1)\nu$, où $\nu$ est le plus grand nombre d’arêtes deux à deux disjointes. Les deux manuscrits construisent des exemples non vides où toutes les paires d’arêtes se rencontrent. Alors $\nu=1$ et chacune des arêtes forme déjà une couverture de taille $r$. La difficulté est de montrer que tout choix de $r-1$ sommets laisse échapper une arête. [M1, p. 1–2, §1] [M2, p. 1–2, §1]

**M1 · Ordres premiers, parties équilibrées.** Il existe un seuil $q_0$ tel que, pour tout premier $q\ge q_0$, on obtient $r=q+1$ parties de $q+1$ sommets chacune, tous présents dans une arête, avec $\tau=q+1$. Cela fait exactement $(q+1)^2$ sommets. Le seuil n’est pas chiffré. Dans le plan affine, les points retenus représentent les arêtes. Pour chaque direction, on fusionne deux droites parallèles et on scinde deux autres droites en deux blocs chacune. Il reste $(q-4)+1+4=q+1$ blocs. Des fusions dans d’autres directions préservent les rencontres perdues lors des scissions. Un contrôle des couvertures du cœur du plan écarte ensuite les couvertures mixtes de taille $q$. [M1, p. 2, théorème 1.1, p. 3, §1.2, p. 37–38, §7] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Balanced-Counterexamples-to-Rysers-Conjecture-at-Prime-Orders-September-27-2026/paper.pdf)

**M2 · Extensions de degré impair.** Il existe $s_0$ tel que, pour tout premier $s\ge s_0$ congru à $2$ modulo $3$, il existe $n_0(s)\ge3$ tel que, pour tout entier impair $n\ge n_0(s)$, l’ordre $q=s^n$ donne un exemple à $r=q+1$ parties, avec $\tau=q+1$. Le théorème laisse libre la taille des parties. La construction transporte une configuration du petit corps dans le grand plan. Pour les arêtes exceptionnelles, elle utilise notamment le changement de coordonnées $(x,y)\mapsto(x^3,y)$. Il faut choisir simultanément des copies compatibles. C’est cette étape qui rejoint le problème des lampes. Les deux théorèmes portent sur des ordres différents. M2 reprend de l’annexe A de M1 trois estimations élémentaires. [M2, p. 2, théorème 1.1, p. 3–4, stratégie, p. 35–37, §7.3] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Counterexample-to-Rysers-Covering-Conjecture-September-23-2026/paper.pdf)

## Ce qui a débloqué

- **Familles** — construction, géométrisation
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Dans M1, modifier les blocs associés aux directions du plan affine. Dans M2, transporter une configuration du petit corps et choisir des copies compatibles dans le grand plan.
- **Sphère d’accueil** — géométrie et topologie (géométrie finie)
- **Outil** — Dans M1, fusionner et scinder des droites parallèles. Dans M2, sélectionner simultanément des copies compatibles. — ancrage : « Dans la première construction, on réunit certaines droites parallèles et on en partage d’autres. Chaque fois qu’une rencontre risque de disparaître, une autre direction la préserve. Dans la seconde construction, il faut choisir plusieurs copies à la fois pour éviter de créer une petite couverture. »
- **Hypothèse qui rend l’outil applicable** — L’ordre est premier et assez grand dans M1. Dans M2, le premier doit en outre être congru à deux modulo trois et le degré d’extension impair doit être assez grand pour ce premier. — ancrage : « Le premier exemple vaut sur les plans d’ordre premier assez grand, le second sur certaines extensions de degré impair assez grand d’un corps premier dont l’ordre est assez grand et congru à deux modulo trois. »
- **Forme d’obstacle levé** — Écarter aussi les petites couvertures formées en combinant des sommets de plusieurs parties. — ancrage : « Un contrôle des couvertures du cœur du plan écarte ensuite les couvertures mixtes de taille $q$. »
- **Ce que l’outil ne donne pas** — Une valeur numérique du seuil à partir duquel la construction équilibrée est garantie.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Balanced-Counterexamples-to-Rysers-Conjecture-at-Prime-Orders-September-27-2026/paper.pdf) et [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Counterexample-to-Rysers-Covering-Conjecture-September-23-2026/paper.pdf) et les renvois dans leurs démonstrations. Les 17 travaux et leurs emplois figurent dans le [relevé complet](../../../laboratoire/02_LITERATURE/openai-math-162-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Paul Erdős et László Lovász, *Problems and results on 3-chromatic hypergraphs and some related questions* | 1975 | [M1 réf. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Balanced-Counterexamples-to-Rysers-Conjecture-at-Prime-Orders-September-27-2026/paper.pdf#page=10) · P. 10 et 27, comptage des petites couvertures par sous-ensembles alignés et argument conditionnel du lemme local. | à verser |
| Tamás Szőnyi et Zsuzsa Weiner, *A stability theorem for lines in Galois planes of prime order* | 2012 | [M1 réf. 19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Balanced-Counterexamples-to-Rysers-Conjecture-at-Prime-Orders-September-27-2026/paper.pdf#page=15) · P. 15, le théorème 4 transforme une presque-couverture du plan premier en un grand faisceau. | à verser |
| Jean Bourgain, Nets Katz et Terence Tao, *A sum-product estimate in finite fields, and applications* | 2004 | [M2 réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Counterexample-to-Rysers-Covering-Conjecture-September-23-2026/paper.pdf#page=5) · P. 5–11, passage des incidences aux sommes et produits et réduction par coordonnées projectives. | à verser |
| P. E. Haxell, *A note on vertex list colouring* | 2001 | [M2 réf. 19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Counterexample-to-Rysers-Covering-Conjecture-September-23-2026/paper.pdf#page=20) · P. 20, le certificat d’impossibilité d’une transversale indépendante est une forme affaiblie de ce théorème. | à verser |
| OpenAI, *Balanced Counterexamples to Ryser’s Conjecture at Prime Orders* | 2026 | [M2 réf. 27](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Counterexample-to-Rysers-Covering-Conjecture-September-23-2026/paper.pdf#page=14) · P. 14–15, 24 et 27, les trois lemmes de l’annexe A de M1 donnent le second moment affine et les bornes d’exposition et de concentration. | [fiche de la famille 162](#les-deux-contre-exemples) |

## Un représentant par clause sur le cercle

**Fait du laboratoire.** L’entrée de CYC-0037 donne un cercle ordonné de $N\ge5$ lampes et $t$ clauses signées, chacune sur trois positions, à supports deux à deux disjoints. Les fenêtres de trois lampes consécutives doivent toutes contenir les deux valeurs. Le cycle découpe le cercle en blocs de deux lampes, avec un seul bloc de trois si $N$ est impair. Alterner les bits dans chaque bloc satisfait toutes les fenêtres. Il suffit donc d’attribuer à chaque clause un bloc distinct contenant un de ses littéraux, puis d’orienter le bloc pour le rendre vrai. Le cycle prouve cette attribution par le théorème de Hall et construit un témoin par couplage. [Démonstration du cycle 37, §5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Rapport de décision](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

**Fait de M2.** Dans un graphe fini partagé en parties non vides, on cherche un sommet par partie, sans choisir deux voisins. Si ce choix est impossible, le lemme 4.2 produit une sous-famille de $k$ parties et au plus $2(k-1)$ sommets $T$ dans leur réunion. Chaque sommet de la réunion extérieur à $T$ a un voisin dans $T$. La preuve construit $T$ en réunissant des sommets $x_a$ et des ensembles **non vides** $Y_a$ de voisins de $x_a$. [M2, p. 20, lemme 4.2, p. 21, invariant 1 et définition de $T$]

**Inférence pour le cycle.** La construction assure aussi que chaque sommet de $T$ a un voisin dans $T$ : chaque $x_a$ touche un membre de $Y_a$, et chaque membre de $Y_a$ touche $x_a$. Tous les sommets des $k$ parties auraient donc un voisin dans $T$, y compris ceux de $T$ lui-même. C’est la domination totale.

Prenons comme parties les clauses, avec un sommet par occurrence de littéral. Relions deux occurrences de clauses distinctes lorsqu’elles réclament le même bloc de lampes. Un choix indépendant donne exactement le représentant recherché pour chaque clause. Supposons ce choix impossible. Les $k$ parties du certificat contiennent $3k$ occurrences. Tout sommet d’un bloc de deux a au plus un voisin, puisque chaque position appartient à une seule clause. Les trois sommets au plus du bloc impair peuvent avoir chacun un voisin de plus. Les voisins de $T$ sont donc au plus $|T|+3\le2k+1$. Pour $k\ge2$, c’est strictement moins que $3k$. Pour $k=1$, $T$ serait vide. L’obstruction est impossible dans les deux cas. On retrouve ainsi l’existence de l’attribution sur toute la famille promise, quel que soit le signe des littéraux.

**Contre-lecture et calcul.** Sur douze lampes numérotées depuis 1, prenons les quatre clauses positives de supports $(1,3,5)$, $(2,4,6)$, $(7,9,11)$, $(8,10,12)$. Le graphe de conflits consiste en six arêtes disjointes. En prenant une extrémité par arête, six sommets dominent au sens faible, exactement le budget $2(4-1)$. Pourtant l’énumération des $3^4=81$ choix donne **36** sélections indépendantes, dont $(1,4,7,10)$. La domination totale exige ici les douze sommets. Sur neuf lampes, avec le bloc initial de trois et les supports $(1,4,6)$, $(2,5,8)$, $(3,7,9)$, l’énumération donne **11** sélections sur 27. Ces nombres comptent les choix de représentants. Un mot du cercle peut satisfaire plusieurs de ces choix.

**Verdict.** Le mécanisme de domination de M2 fournit une seconde preuve de l’étape d’existence de CYC-0037. La construction polynomiale du mot reste celle du laboratoire. Le comptage exact pour tout câblage disjoint et la décision de SAT général restent ouverts dans cette comparaison.

**Contrôles et portée.** Lecture ciblée des textes paginés, des énoncés, des stratégies et des conclusions. Les deux théorèmes 1.1 et le lemme utilisé avec son invariant ont été vérifiés sur les pages PDF rendues à 200 ppp (M1 p. 2, M2 p. 2, 20 et 21). Les deux petits graphes ont été énumérés en Python pour les représentants et les deux conventions de domination. L’index officiel au relevé `3344da59991ed94f9ba711217b29c1d760badfa6` recense deux déclarations Lean sous les clés `RyserCovering` et `RyserOddExtensions`. La lecture des noms n’atteste ni l’encodage de chaque hypothèse ni une compilation. Aucune compilation locale, construction numérique des grands hypergraphes ou contre-expertise indépendante n’a été effectuée pour cette fiche.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-162/README.md`](../../../fiches/openai-math-162/README.md)
