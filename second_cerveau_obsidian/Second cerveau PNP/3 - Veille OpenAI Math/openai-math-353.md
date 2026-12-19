---
aliases:
  - "Famille 353 · Quand un graphe affine maximal doit-il être un paraboloïde ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-353/README.md"
---

# Famille 353 · Quand un graphe affine maximal doit-il être un paraboloïde ?

Statut — Appui méthodologique local à la projection monotone de CYC-0008  
Relevé — 2026-11-28  
Mots-clés — problème de Bernstein affine, convexité, dimension dix, boîte invariante, clauses positives  
Concepts — affine, borne, transfert, restriction
Repasse — 2026-12-03, GPT (repasse complète, lot 49)

## Questions et réponses

**En quelle dimension un graphe lisse, complet et strictement convexe peut-il satisfaire l’équation d’aire affine sans être quadratique ?** De trois à neuf variables, la complétude pour la longueur euclidienne induite et l’équation imposent un graphe quadratique. À dix variables, un profil radial donne une solution entière non quadratique, à hessienne partout définie positive.

**Où se situe la transition entre rigidité et contre-exemple pour le problème de Bernstein affine étudié ?** En dimensions trois à neuf, les graphes complets strictement convexes de l’énoncé sont quadratiques. En dimension dix, le premier manuscrit construit une solution entière non quadratique.

**Pourquoi une seule affectation des variables privées suffit-elle dans la projection monotone ?** Lorsque chaque variable privée apparaît avec un seul signe, mettre chacune à sa valeur favorable préserve toute clause déjà satisfaite. Ce sommet teste donc l’existence d’un prolongement.

## En mots simples

Pour reconnaître une fonction quadratique, on peut chercher à faire disparaître toutes ses dérivées d’ordre trois. De trois à neuf variables, on agrandit des sections du graphe et les bornes sur ces dérivées les forcent à s’annuler à l’échelle de départ. À dix variables, l’estimation perd sa force. Pour savoir si la conclusion échoue vraiment, il faut construire un graphe complet dont la courbure varie, ce que permet un profil radial.

## Deux résultats sur la même équation

Une fonction réelle lisse $u$ de $n$ variables décrit une surface par son graphe. Sa hessienne $H=D^2u$, la matrice des dérivées secondes, décrit sa courbure locale. Les deux prépublications supposent $H$ définie positive en tout point et étudient l’équation classique de stationnarité de l’aire affine. En posant $U=(\det H)H^{-1}$ et $w=(\det H)^{-(n+1)/(n+2)}$, cette équation s’écrit $\sum_{i,j=1}^{n}U^{ij}\partial_{ij}w=0$. Une quadratique à hessienne définie positive la satisfait, puisque $w$ est alors constant. La question est de savoir si un graphe complet peut avoir une autre forme. Le paramètre $n$ compte ici les variables réelles. Les énoncés quantifient sur des fonctions lisses, sans encodage fini ni coût de calcul prescrit.

**M2 — Rigidité.** Pour chaque $3\leq n\leq9$, sur tout ouvert convexe non vide $\Omega\subseteq\mathbb R^n$, si $u$ vérifie ces hypothèses et si son graphe est complet pour la longueur euclidienne induite, alors $\Omega=\mathbb R^n$ et $u(x)=\tfrac12 x^\top A x+b\cdot x+c$, avec $A$ symétrique définie positive. La forme quadratique apparaît après que les auteurs ont borné les dérivées troisièmes sur des sections renormalisées, puis montré leur annulation dans les coordonnées d’origine. Une étape explique le seuil de dimension. Pour le paramètre de preuve $\lambda=1$, le déterminant de la matrice à contrôler vaut $(n-2)(10-n)/16$. Il vaut $7/16$ en dimension neuf et zéro en dimension dix. Les auteurs utilisent finalement $\lambda=15/16$, qui garantit à la fois un déterminant d’au moins $7/128$ et un terme constant strictement positif dans les dimensions considérées. [M2, p. 1, théorème 1.1 · p. 14, §4.3 · p. 22–23, preuve du théorème 1.1] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-affine-Bernstein-theorem-in-dimensions-three-through-nine-September-24-2026/main.pdf)

**M1 — Contre-exemple lisse.** En dimension dix, il existe une solution non quadratique sur tout $\mathbb R^{10}$, à hessienne définie positive en chaque point, pour l’exposant classique $-11/12$. Elle a la forme $u(x,t)=\sqrt{F(|x|)^2+t^2}$, où $x\in\mathbb R^9$ et $F(0)=1$. Sur la droite $x=0$, la dérivée seconde en $t$ vaut $(1+t^2)^{-3/2}$. Elle varie et tend vers zéro, ce qui vérifie la non-quadraticité et exclut une minoration globale $H\geq cI$ avec $c>0$. Le graphe entier est complet pour la longueur euclidienne induite. Une suite de Cauchy sur le graphe se projette en une suite de Cauchy dans $\mathbb R^{10}$, puis la régularité de $u$ donne la convergence sur le graphe. La complétude de la métrique affine de Berwald–Blaschke reste hors de l’énoncé. Ainsi M1 fournit le témoin que la perte de positivité d’une estimation de M2 ne pouvait à elle seule fournir. [M1, p. 1, théorème 1.1 · p. 7, preuve finale] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-Nonquadratic-Affine-Maximal-Graph-in-Dimension-Ten-October-5-2026/affine-maximal-dimension-ten.pdf)

## Ce qui a débloqué

- **Familles** — construction, compacité et limite
- **Sphère de départ** — géométrie et topologie
- **Transformation** — M2 renormalise les sections du graphe pour faire disparaître les dérivées troisièmes. En dimension dix, M1 enferme la trajectoire du profil radial dans une boîte pour construire un exemple sur tout l’espace.
- **Sphère d’accueil** — analyse
- **Outil** — M2 contrôle les dérivées troisièmes sur des sections renormalisées, puis revient aux coordonnées initiales. — ancrage : « La forme quadratique apparaît après que les auteurs ont borné les dérivées troisièmes sur des sections renormalisées, puis montré leur annulation dans les coordonnées d’origine. »
- **Hypothèse qui rend l’outil applicable** — La rigidité concerne les graphes de trois à neuf variables, complets pour la longueur euclidienne induite, sous les hypothèses de l’équation. — ancrage : « De trois à neuf variables, la complétude pour la longueur euclidienne induite et l’équation imposent un graphe quadratique. »
- **Forme d’obstacle levé** — La perte d’une estimation en dimension dix laisse à construire un véritable exemple lisse non quadratique. — ancrage : « Ainsi M1 fournit le témoin que la perte de positivité d’une estimation de M2 ne pouvait à elle seule fournir. »
- **Ce que l’outil ne donne pas** — L’exemple entier est complet pour la longueur euclidienne du graphe. La fiche distingue une autre métrique.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le contrôle par un sommet et son emploi en CYC-0008

**Dans la preuve de M1.** Pour prolonger le profil radial à tout rayon, les auteurs changent de variables et enferment trois quantités dans la boîte $[0,9/2]\times[0,7/2]\times[0,33/7]$. Chaque composante du champ de vitesses est croissante au sens large par rapport aux deux autres coordonnées. Sur la face où sa propre coordonnée est maximale, sa valeur est donc majorée par celle au sommet supérieur commun. La substitution de $(9/2,7/2,33/7)$ donne les trois vitesses $(0,0,0)$. Aucune des trois faces supérieures ne laisse ainsi sortir la trajectoire. Le signe sur les faces inférieures est vérifié séparément. [M1, p. 5, lemme 4.1 · p. 6, lemme 4.2 et proposition 4.3]

**Dans le laboratoire.** À un nœud d’un arbre de clauses, CYC-0008 cherche quels réglages des variables visibles au bord se prolongent aux variables privées. Quand chaque variable privée n’apparaît qu’avec un seul signe, on peut lui donner la valeur qui satisfait ce signe. Toutes les clauses touchant une variable privée sont alors satisfaites simultanément. Les clauses entièrement visibles déterminent le support projeté. [Démonstration de la projection en CYC-0008](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0008.md)

**Inférence de transfert.** L’opération commune consiste à remplacer les valeurs libres d’une fonction monotone par leur maximum dans un ordre produit. Pour un réglage visible fixé $b$, orientons chaque bit privé vers la valeur favorable à son signe. Si $P(b,v)$ est la vérité du bloc au réglage privé $v$ et $v_{\max}$ le sommet favorable, alors $P(b,v)\leq P(b,v_{\max})$ pour tout $v$. Tester ce seul sommet décide exactement $\exists v\,P(b,v)$. C’est la comparaison utilisée sur chaque face dans M1, appliquée ici à un prédicat booléen. La monosignature fournit la monotonie nécessaire à partir des clauses. La parité gardée du même cycle en donne la limite. À garde nulle, une parité paire reçoit $000$, rejette $001$ et reçoit $011$. Inverser le sens d’une coordonnée ne rend pas la parité monotone, car changer ce bit inverse la réponse dans les deux sens selon les autres bits. [Résultats et famille adverse de CYC-0008](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0008.md)

**Contrôle fini et portée.** Sur quatre variables, les quatre triplets positifs distincts donnent $2^4=16$ formules par sélection des clauses. Chacune admet $3^4=81$ affectations partielles en comptant, pour chaque bit, les choix libre, zéro ou un. Une énumération directe a comparé la recherche de tous les prolongements au test du sommet où tous les bits libres valent un. Les deux réponses concordent dans les 1 296 cas, dont 1 217 prolongeables. Ce contrôle concerne la décision d’existence. Le sommet seul ne compte pas les prolongements.

**Verdict.** M1 éclaire une étape déjà démontrée de CYC-0008 en donnant un second usage précis de la comparaison au sommet. Le seuil géométrique neuf/dix de M2 et M1 ne fournit aucune borne sur la taille des instances SAT ou des circuits du laboratoire.

Lecture ciblée des textes paginés de M1 (p. 1–7) et de M2 (énoncés, schéma de preuve, coercivité et conclusion). Les deux pages de titre et d’énoncé, M1 p. 6 et M2 p. 14 ont également été contrôlées sur image. La contre-lecture a distingué les deux métriques de complétude et recalculé les valeurs du champ au sommet et les déterminants aux dimensions frontières. L’index Lean de la révision fournie ne contient aucune entrée identifiée pour ces deux manuscrits. Les contrôles rapportés relèvent d’un lecteur unique et ne constituent pas un audit indépendant des preuves.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1, p. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-Nonquadratic-Affine-Maximal-Graph-in-Dimension-Ten-October-5-2026/affine-maximal-dimension-ten.pdf#page=7), [M2, p. 23](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-affine-Bernstein-theorem-in-dimensions-three-through-nine-September-24-2026/main.pdf#page=23) et les passages où chaque travail intervient.

Dans M1, les six références de l’introduction situent la construction parmi les résultats de rigidité et les exemples antérieurs. M1 établit la boîte invariante au §4. Les emprunts techniques du tableau se trouvent dans M2.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Keith Ball, *Ellipsoids of maximal volume in convex bodies* | 1992 | M2, réf. 1, p. 5. La formulation par points de contact borne le rayon extérieur après normalisation d’une section. | à verser |
| Luis A. Caffarelli, *Interior W²,p estimates for solutions of the Monge–Ampère equation* | 1990 | M2, réf. 2, p. 22. La régularité intérieure de l’équation de Monge–Ampère entre dans le contrôle des dérivées sur les sections. | à verser |
| Luis A. Caffarelli et Cristian E. Gutiérrez, *Properties of the solutions of the linearized Monge–Ampère equation* | 1997 | M2, réf. 3, p. 22. L’estimation de l’équation linéarisée fournit l’autre ingrédient du contrôle intérieur. | à verser |
| Eugenio Calabi, *Hypersurfaces with maximal affinely invariant area* | 1982 | M2, réf. 4, p. 8. Le calcul variationnel de l’aire affine détermine les formules redérivées pour le tube. | à verser |
| Fritz John, *Extremum problems with inequalities as subsidiary conditions* | 1948 | M2, réf. 6, p. 5. L’ellipsoïde de volume maximal normalise les sections convexes par une application linéaire. | à verser |
| Neil S. Trudinger et Xu-Jia Wang, *The Bernstein problem for affine maximal hypersurfaces* | 2000 | M2, réf. 9, p. 2,22. La convexité stricte uniforme permet d’appliquer l’estimation intérieure après changement d’échelle. | à verser |
| Neil S. Trudinger et Xu-Jia Wang, *Affine complete locally convex hypersurfaces* | 2002 | M2, réf. 10, p. 23. La complétude affine implique la complétude euclidienne dans le corollaire sur les hypersurfaces. | à verser |
| Neil S. Trudinger et Xu-Jia Wang, [*The affine Plateau problem*](https://arxiv.org/abs/math/0405541v1) | 2005 | M2, réf. 11, p. 11. La reconstruction par fonction d’appui donne la matrice angulaire des sections du tube. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-353/README.md`](../../../fiches/openai-math-353/README.md)
