---
aliases:
  - "Famille 067 · La conjecture de Campana–Peternell en dimension six"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-067/README.md"
---

# Famille 067 · La conjecture de Campana–Peternell en dimension six

Statut — Aucun appui établi à une conclusion P/NP du laboratoire  
Relevé — 2026-11-28  
Mots-clés — géométrie algébrique, variétés de Fano, grassmannienne, élimination linéaire, fusion sur un bord  
Concepts — transfert, verification, coupure
Repasse — 2026-12-02, GPT (repasse complète, lot 22)

## Questions et réponses

**Comment reconnaître une variété de dimension six à partir des directions des courbes de plus petit degré qui passent par un point ?** Dans le cas de nombre de Picard un et de pseudo-indice cinq, ces directions imposent une équation à deux racines possibles. Le genre d’une courbe élimine l’une des racines et fixe le degré pour l’autre. L’image des directions permet alors de reconnaître la grassmannienne.

**Sous quelles hypothèses Campana–Peternell donne-t-il l’homogénéité en dimension six ?** M1 traite les variétés de Fano projectives complexes lisses et connexes de dimension six dont le fibré tangent est nef. Le cas principal nouveau a nombre de Picard un et pseudo-indice cinq.

**Pourquoi le noyau d’une équation de raccord linéaire ne dénombre-t-il pas à lui seul les solutions de clauses ?** Il décrit les paramètres de restrictions compatibles. Le compteur doit aussi conserver combien de prolongements réalise chaque clé des deux côtés et contrôler le coût de leur fusion.

## En mots simples

On observe une variété depuis un point en regardant les directions des courbes de plus petit degré qui y passent. Les intersections de ces courbes ne laissent que deux valeurs possibles pour un même rapport. La première obligerait une courbe lisse à avoir un genre négatif. La seconde fixe le degré de la famille de directions et permet de reconnaître la variété.

## Ce qui a débloqué

- **Familles** — invariants, algébrisation
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Dans le cas de pseudo-indice cinq et de nombre de Picard un, passer de la variété de dimension six à la famille des directions tangentes de ses courbes minimales en un point général.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Identifier l’image des directions tangentes à partir des relations d’intersection, puis reconnaître la grassmannienne. — ancrage : « Les arguments géométriques de la proposition 6.2 identifient ensuite l’image des directions tangentes, puis la grassmannienne. »
- **Hypothèse qui rend l’outil applicable** — Pour l’identification particulière parmi les variétés de M1, imposer le nombre de Picard un et le pseudo-indice cinq. — ancrage : « Le cas nouveau principal suppose un nombre de Picard égal à un et un pseudo-indice égal à cinq, c’est-à-dire que le plus petit degré anticanonique d’une courbe rationnelle vaut cinq. »
- **Forme d’obstacle levé** — Éliminer l’une des deux valeurs compatibles avec l’équation en montrant qu’elle donnerait un genre négatif. — ancrage : « La racine 4 donnerait un genre au plus égal à $-2$. »
- **Ce que l’outil ne donne pas** — Le calcul de raccord donne une dimension de noyau pour une matrice fixée. Pour un comptage par clauses, il faut aussi connaître les multiplicités.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Une condition de positivité imposée au fibré tangent peut-elle garantir qu’une symétrie algébrique transporte tout point de la variété sur tout autre ? M1, unique manuscrit de la famille, répond oui pour toute variété de Fano projective complexe, lisse et connexe de dimension complexe six dont le fibré tangent est *nef*. « Fano » signifie que le fibré anticanonique est ample. La condition *nef* exige un degré supérieur ou égal à zéro sur **toute** courbe de l’espace projectivisé du fibré tangent, pour le fibré en droites tautologique quotient. La conclusion est un isomorphisme avec un espace homogène rationnel $G/P$, où $G$ est un groupe algébrique complexe connexe semi-simple et $P$ un sous-groupe parabolique. [M1, p. 2, théorème 1.1, preuve p. 20] [Manuscrit d’OpenAI du 25 septembre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Campana-Peternell-conjecture-in-dimension-six-September-25-2026/main.pdf)

Le cas nouveau principal suppose un nombre de Picard égal à un et un pseudo-indice égal à cinq, c’est-à-dire que le plus petit degré anticanonique d’une courbe rationnelle vaut cinq. Pour un point général, les courbes minimales marquées en ce point forment une variété $F$ de dimension trois. Leurs directions tangentes donnent une application finie vers l’espace projectif de dimension cinq. Si $L$ est le fibré hyperplan ramené sur $F$, les relations d’intersection imposent à $u=(c_1(T_F)\cdot L^2)/L^3$ l’équation $32-20u+3u^2=0$. Le manuscrit identifie finalement la variété initiale à la grassmannienne des sous-espaces de dimension deux de $\mathbb C^5$. Cette identification particulière exige les deux hypothèses numériques supplémentaires. [M1, p. 3, §1.1, p. 10, lemme 4.1, p. 15, lemme 5.1, et p. 19–20, proposition 6.2]

**Vérification du calcul.** Le polynôme se factorise en $(u-4)(3u-8)$. Pour la courbe lisse connexe $B$ découpée par deux sections générales de $L$, le genre vaut $1+(1-u/2)L^3$, avec $L^3\geq 3$. La racine 4 donnerait un genre au plus égal à $-2$. Pour $u=8/3$, le genre est $1-L^3/3\geq 0$, d’où $L^3=3$ et un genre nul. Les arguments géométriques de la proposition 6.2 identifient ensuite l’image des directions tangentes, puis la grassmannienne. [M1, p. 19–20, équation (6.3)]

## Ce qui se rapproche du laboratoire

**Fait du manuscrit.** Le calcul auxiliaire recolle deux espaces de solutions linéaires en imposant l’égalité de leurs coordonnées sur la zone commune. Pour sa matrice fixée de 8 280 lignes et 6 820 colonnes, le rang 6 814 modulo 10 007 minore le rang rationnel, car les dénominateurs sont inversibles modulo ce premier. Le noyau rationnel a donc dimension au plus $6\,820-6\,814=6$. Six colonnes rationnelles indépendantes permettent de conclure à l’égalité. La dimension géométrique six est fixée dès l’énoncé et le certificat porte sur cette matrice déterminée. [M1, p. 17–18, §§5.2–5.3, et annexe A, p. 22–25]

**Fait du laboratoire.** Le cycle 2 recolle lui aussi des données qui coïncident sur un bord. Sur un arbre fourni, chaque case compte les affectations satisfaisantes d’un côté du bord. La fusion multiplie les comptes compatibles et en somme les contributions. Pour une entrée explicite de $N$ bits et une largeur maximale $w$, le coût démontré est $O(4^w\,\mathrm{poly}(N))$. [Rapport du cycle 2](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0002.md)

**Inférence de transfert.** L’objet commun est la paire de solutions partielles dont les restrictions coïncident. Dans M1, l’égalité sur le recouvrement est une équation linéaire entre paramètres et son noyau décrit toutes les paires. Pour transposer cette compression au compteur, il faudrait représenter aussi les multiplicités imposées par les clauses et borner le coût de leurs fusions pour des entrées de longueur croissante. Le rang d’une matrice géométrique fixée ne donne aucune de ces deux propriétés. **Verdict — aucun appui établi à un décideur polynomial pour SAT ni à une preuve que SAT exige un temps superpolynomial.**

**Portée des contrôles.** Lecture ciblée du texte paginé, avec vérification visuelle à 200 dpi des pages PDF 2, 3, 17 et 19. La contre-lecture a porté sur les hypothèses de la grassmannienne, le point général et le sens de la borne modulaire. Les deux racines, les genres au degré minimal et la soustraction des rangs ont été recalculés en arithmétique exacte. Le rang lui-même est celui publié. Le programme de l’annexe n’a pas été exécuté ici. Aucune entrée correspondant au manuscrit n’a été trouvée dans l’index Lean fourni. La présente lecture individuelle ne constitue pas un audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les notices bibliographiques de [M1, p. 25–27](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Campana-Peternell-conjecture-in-dimension-six-September-25-2026/main.pdf#page=25) et les passages qui les emploient. Les pages indiquées dans le tableau sont celles des PDF. Le [relevé complet des 23 travaux](../../../laboratoire/02_LITERATURE/homogeneite-en-dimension-six-travaux-anterieurs.md) précise les autres emprunts.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Akihiro Kanemitsu, *Fano n-folds with nef tangent bundle and Picard number greater than n − 5* | 2016 | Couvre le cas de grand nombre de Picard et les fibres de dimension au plus cinq. [M1, p. 21, réf. 18](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Campana-Peternell-conjecture-in-dimension-six-September-25-2026/main.pdf#page=21) | à verser |
| Akihiro Kanemitsu, *Fano 5-folds with nef tangent bundles* | 2017 | Restreint la liste des fibres possibles dans la factorisation de la famille universelle. [M1, p. 8, réf. 19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Campana-Peternell-conjecture-in-dimension-six-September-25-2026/main.pdf#page=8) | à verser |
| Armand Borel et Jean-Pierre Serre, *Le théorème de Riemann–Roch* | 1958 | Calcule les relations caractéristiques par intégration le long des fibres. [M1, p. 12, réf. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Campana-Peternell-conjecture-in-dimension-six-September-25-2026/main.pdf#page=12) | à verser |
| Stefan Kebekus, *Families of singular rational curves* | 2002 | Contrôle la finitude des courbes singulières et de l’application tangente au point général. [M1, p. 11, réf. 20](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Campana-Peternell-conjecture-in-dimension-six-September-25-2026/main.pdf#page=11) | à verser |
| David Eisenbud, Mark Green, Klaus Hulek, Sorin Popescu, *Small schemes and varieties of minimal degree* | 2006 | Classe l’image de degré minimal des directions tangentes. [M1, p. 20, réf. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Campana-Peternell-conjecture-in-dimension-six-September-25-2026/main.pdf#page=20) | à verser |
| Ngaiming Mok, *Recognizing certain rational homogeneous manifolds of Picard number 1 from their varieties of minimal rational tangents* | 2008 | Reconnaît la grassmannienne d’après sa variété de tangentes en un point général. [M1, p. 20, réf. 24](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Campana-Peternell-conjecture-in-dimension-six-September-25-2026/main.pdf#page=20) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-067/README.md`](../../../fiches/openai-math-067/README.md)
