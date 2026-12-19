---
aliases:
  - "Famille 183 · Les droites qui partagent un nuage de points en deux"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-183/README.md"
---

# Famille 183 · Les droites qui partagent un nuage de points en deux

Statut — Prépublication examinée. Appui local au comptage de CYC-0037 lorsque quelques clauses suffisent à couvrir les croisements.  
Relevé — 2026-11-28  
Mots-clés — droite de partage, ensembles séparables, balayage de rang, clauses emboîtées, inclusion-exclusion  
Concepts — borne, asymptotique, comptage, restriction, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 33)

## Questions et réponses

**Combien de droites passant par deux points d’un nuage peuvent laisser autant de points de chaque côté ?** Quand la pente varie, on suit les points situés sous la coupure médiane. Chaque échange à cette coupure compte une paire de partage. Le nombre de ces échanges est majoré, à une constante près, par une puissance du nombre de points d’exposant strictement inférieur à quatre tiers.

**Quelle amélioration d’exposant vaut pour les droites de partage d’un nuage plan ?** Pour tout nombre pair $n$ assez grand et tout nuage sans trois points alignés, au plus $Cn^{4/3-\varepsilon}$ paires laissent exactement $(n-2)/2$ autres points de chaque côté. Le gain $\varepsilon>0$ est absolu et sa valeur reste non chiffrée.

**Quel paramètre gouverne le comptage des clauses dont les triangles se croisent ?** On choisit $r$ clauses touchant toutes les paires en croisement. Le reste est emboîté et se compte par pile. Une inclusion-exclusion sur les violations des $r$ clauses retirées demande $2^r$ appels à ce compteur.

## En mots simples

On fait tourner une droite et on suit les points qui passent d’un côté à l’autre au milieu du nuage. Un même point peut sortir puis revenir. On découpe la rotation en intervalles et on compte les points distincts qui bougent dans chacun. Si trop d’intervalles faisaient bouger beaucoup de points, la figure obtenue à la limite devrait concentrer une masse que les croisements ne lui permettent pas de porter. On peut alors recommencer le découpage sur des groupes plus petits.

## Ce qui a débloqué

- **Familles** — compacité et limite, décomposition
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Remplacer le comptage des droites par celui des échanges à rang fixé, puis passer à une mesure limite pour borner le nombre de blocs actifs.
- **Sphère d’accueil** — analyse
- **Outil** — Un découpage récursif du balayage en blocs contenant peu de points actifs. — ancrage : « Une fois le seuil obtenu, la preuve fixe une échelle $q$ et découpe le balayage en au plus $q^{4/3}/2$ blocs portant chacun sur au plus $N/q$ points actifs. »
- **Hypothèse qui rend l’outil applicable** — Pour un balayage générique, les échanges sont isolés. — ancrage : « Quand la pente augmente, une seule paire peut s’échanger à la fois sur une configuration générique. »
- **Forme d’obstacle levé** — Il fallait interdire l’accumulation d’intervalles où beaucoup de points changent de côté. — ancrage : « Si trop d’intervalles subsistaient, une mesure limite aurait simultanément une activité positive et trop peu de masse dans les bandes où cette activité doit se trouver. »
- **Ce que l’outil ne donne pas** — La preuve d’existence laisse la taille du gain et le seuil indéterminés.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 (p. 29–31) et les renvois des §§1–8 aux outils géométriques, analytiques et combinatoires. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-planar-halving-lines-September-25-2026/main.pdf)

La [liste complète des 17 travaux](../../../laboratoire/02_LITERATURE/openai-math-183-droites-de-partage-travaux-anterieurs.md) donne le rôle de chacun. Les travaux ci-dessous interviennent dans le passage du balayage fini aux mesures limites et dans la borne finale par rang.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Pankaj K. Agarwal, Boris Aronov, Timothy M. Chan et Micha Sharir, [On levels in arrangements of lines, segments, planes, and triangles](https://tmc.web.engr.illinois.edu/kset.pdf) | 1998 | [1], §8.1. Le découpage près des premiers niveaux ramène la borne uniforme en rang à une borne dépendant du rang. | à verser |
| Tamal K. Dey, [Improved bounds for planar k-sets and related problems](https://doi.org/10.1007/PL00009354) | 1998 | [7], §2. Les chaînes convexes et le contrôle de leurs croisements fournissent le point de départ fini du balayage. | à verser |
| János Pach, József Solymosi et Gábor Tardos, [Crossing numbers of imbalanced graphs](https://doi.org/10.1002/jgt.20435) | 2010 | [13], §2. L’échantillonnage asymétrique des deux parts contrôle les arêtes incidentes à un petit ensemble de sommets. | à verser |
| Hans Rademacher, [Über partielle und totale Differenzierbarkeit von Funktionen mehrerer Variabeln und über die Transformation der Doppelintegrale](https://doi.org/10.1007/BF01498415) | 1919 | [17], §4.1. La différentiabilité presque partout s’applique aux prolongements lipschitziens des coordonnées. | à verser |
| Marcelo Viana, [Disintegration into conditional measures: Rokhlin’s theorem](https://w3.impa.br/~viana/out/rokhlin.pdf) | s. d. | [21], §3. La désintégration sur des espaces métrisables compacts donne les mesures conditionnelles de temps utilisées à la limite. | à verser |

## Combien de droites laissent autant de points de chaque côté ?

**Résultat du manuscrit.** Prenons un nombre pair de points dans le plan, sans trois points alignés. Une droite passant par deux d’entre eux partage le nuage si elle laisse exactement $(n-2)/2$ autres points de chaque côté. Pour quatre sommets d’un quadrilatère convexe, les deux diagonales conviennent. À grande taille, M1 annonce des constantes absolues $\varepsilon>0$, $C<\infty$ et $n_0$ telles que, pour tout entier pair $n\ge n_0$ et toute configuration de cette taille, le nombre de paires non ordonnées qui conviennent est au plus $Cn^{4/3-\varepsilon}$. Le gain porte sur l’exposant de l’ancienne borne en $n^{4/3}$. La preuve ne chiffre ni le gain, ni le seuil de taille. [M1, p. 2, théorème 1.1]. [Manuscrit unique, OpenAI, 25 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-power-saving-for-planar-halving-lines-September-25-2026/main.pdf)

**Ce qui se passe à tous les rangs.** Pour une pente $s$, marquons les $k$ points de plus petite valeur $y-sx$. Quand la pente augmente, une seule paire peut s’échanger à la fois sur une configuration générique. Celle-ci a des abscisses et des pentes de paires distinctes, sans trois points alignés ni croisement propre de deux segments sur un troisième. Pour tout $N\ge1$, la même borne $CN^{4/3-\varepsilon}$ vaut uniformément pour le nombre d’échanges à chaque rang entier $0\le k\le N$. Au rang médian, un échange désigne précisément une paire de partage. Un autre résultat compte les groupes de $k$ points strictement séparables du reste par une droite. Pour tout $n\ge2$, tout $1\le k\le n/2$ entier et tout nuage sans trois points alignés, il y en a au plus $C_0 n(k+1)^{1/3-\varepsilon_0}$ pour des constantes absolues $C_0<\infty$ et $\varepsilon_0>0$. La même estimation borne le nombre de sommets et de morceaux d’arêtes du niveau $k$ de $n$ droites entières non verticales, sans parallèles ni triple concours. [M1, p. 3, théorème 1.2 et corollaire 1.3, p. 28–29, §8.1].

**Pourquoi un exposant baisse.** Sur un intervalle du balayage, l’activité compte les points distincts qui changent au moins une fois de statut. Pour tout $\xi>0$, dès que $N/b$ dépasse un seuil dépendant de $\xi$, il y a au plus $\xi(N/b)^{4/3}$ intervalles disjoints en pas et d’activité au moins $b$, uniformément en $k$ et pour tout entier $1\le b\le N$. Pour y parvenir, les auteurs relient les points perdus aux points gagnés et contrôlent les croisements des segments par des chaînes convexes et concaves. Si trop d’intervalles subsistaient, une mesure limite aurait simultanément une activité positive et trop peu de masse dans les bandes où cette activité doit se trouver. Trois directions transverses permettent de passer des rangs aux distances dans le plan. Une fois le seuil obtenu, la preuve fixe une échelle $q$ et découpe le balayage en au plus $q^{4/3}/2$ blocs portant chacun sur au plus $N/q$ points actifs. En retirant les points constamment marqués, le rang change mais reste fixe dans chaque bloc. L’induction produit $\varepsilon=\log(2)/(2\log q)$, avec $q$ non explicite. [M1, p. 5, théorème 2.1, p. 6, lemme 2.4, p. 16, lemme 5.1, p. 20, proposition 6.1, p. 23, lemme 7.1, p. 27–28, proposition 8.1].

## Une étape de preuve réutilisable pour les lampes de CYC-0037

**Fait du laboratoire.** Le cercle de $n\ge5$ lampes est fourni dans l’ordre. Tout triplet consécutif doit contenir deux valeurs différentes. Les $t$ clauses supplémentaires ont trois positions chacune, des signes libres et des supports deux à deux disjoints. Le compteur par pile traite exactement les clauses emboîtées. Pour deux triples, leurs enveloppes sont alors disjointes ou les trois positions de l’un tiennent dans un même intervalle intérieur de l’autre. À chaque position libre, le compteur additionne deux matrices, une pour chaque valeur possible du bit. Le laboratoire sait construire un mot pour tout câblage disjoint. Le comptage rapide sur tout câblage reste ouvert. [Démonstration de CYC-0037, §2 et §5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Compteur par pile](../../../laboratoire/07_EXPERIMENTS/CYC-0037/emboites.py)

**Inférence de transfert.** Dans la preuve du lemme 2.5, effacer une arête par croisement suffit à obtenir un dessin sans croisement [M1, p. 7]. Plaçons les lampes dans leur ordre sur un cercle et traçons le triangle de chaque clause. Deux cordes de triangles distincts se croisent exactement lorsque leurs extrémités alternent. Ainsi, deux triangles se croisent si et seulement si leurs clauses violent le critère de la pile. Cela se vérifie aussi en lisant seulement les six positions des deux clauses. En l’absence d’alternance, les trois positions d’une clause sont dans un seul intervalle circulaire de l’autre, ce qui donne le critère linéaire du cycle après prise en compte de la coupure à la lampe 1.

Écartons provisoirement un ensemble $D$ de clauses qui touche chaque paire de triangles se croisant. On peut le construire en examinant chaque paire et en écartant l’une des clauses si les deux sont encore présentes. Pour chaque sous-ensemble $S\subseteq D$, calculons avec la pile le nombre $N_S$ de mots qui satisfont les clauses conservées et rendent fausses toutes celles de $S$. Falsifier une clause fixe ses trois bits. Comme les supports sont disjoints, ces bits tombent à des positions libres de la pile, où l’on utilise la matrice du bit fixé. Chaque mot qui viole $j$ clauses de $D$ reçoit le poids $(1-1)^j$ si $j>0$, et le poids un si $j=0$. Le compte exact vaut donc $\sum_{S\subseteq D}(-1)^{|S|}N_S$. Le retrait d’un croisement vient de M1, la restitution des solutions combine la pile du cycle avec l’inclusion-exclusion déjà utilisée au laboratoire. [Comptage des intersections dans CYC-0035](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0035.md)

Pour $r=|D|$, cela coûte $O(t^2)$ comparaisons de paires, puis $2^r$ appels à la pile, chacun linéaire en $n+t$ en opérations sur matrices de taille quatre. Sur le cercle à six lampes, prenons les clauses positives $A=(1,3,5)$ et $B=(2,4,6)$. Leurs triangles se croisent. En écartant $B$, on trouve 19 mots satisfaisant $A$, dont un seul, $101010$, falsifie $B$. Le total est donc $19-1=18$. La limite du transfert est visible si l’ordre de $t$ clauses est répété trois fois autour du cercle. Chaque paire se croise et tout $D$ contient au moins $t-1$ clauses. La borne sur les droites de partage ne borne pas $r$ pour ces triangles.

**Verdict.** Le retrait des croisements donne à CYC-0037 un comptage exact paramétré par le nombre de clauses écartées pour retrouver l’emboîtement. Ce résultat local laisse ouverts le coût sur tout câblage disjoint et P contre NP.

**Contrôles réalisés.** Lecture ciblée du texte paginé des sections 1 à 8 et des énoncés dans le PDF. Les pages PDF 2, 3, 7 et 28 ont été revues en image à 200 ppp pour les quantificateurs, les exposants et le passage utilisé. Sur les dix partitions de six positions en deux triples, un calcul a trouvé sept paires incompatibles qui se croisent et trois compatibles sans croisement. Une adaptation en mémoire de la pile a reproduit l’énumération directe pour les 640 instances signées à six lampes et deux clauses, puis pour 256 tirages à neuf lampes et trois clauses (graine 183). L’index de formalisation fourni ne répertorie pas ce manuscrit. Ces contrôles viennent d’un seul lecteur et ne constituent ni un audit indépendant de la preuve géométrique, ni une validation du cycle.

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-28-blocs-disjoints-trouver-et-compter|Les 256 combinaisons du cercle : trouver un réglage et les compter tous]] (étend le compteur de clauses emboîtées en paramétrant les croisements du cercle de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-183/README.md`](../../../fiches/openai-math-183/README.md)
