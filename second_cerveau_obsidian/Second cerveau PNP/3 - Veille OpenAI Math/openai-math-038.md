---
aliases:
  - "Famille 038 · La conjecture de Fujita sur les systèmes sans point de base"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-038/README.md"
---

# Famille 038 · La conjecture de Fujita sur les systèmes sans point de base

Statut — Prépublication mathématique, aucun appui établi pour P/NP  
Relevé — 2026-11-28  
Mots-clés — géométrie algébrique, fibré adjoint, génération globale, point de base, coïncidence de deux lampes  
Concepts — borne, decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 19)

## Questions et réponses

**Combien de copies d’un fibré positif faut-il ajouter pour qu’en chaque point au moins une section soit non nulle ?** Une copie de plus que la dimension suffit sous les hypothèses du manuscrit. La section peut dépendre du point. Sur l’espace projectif, une copie de moins peut laisser l’espace des sections nul.

**Combien de copies d’un fibré ample suffisent à éliminer les points de base selon Fujita ?** Sur une variété projective complexe lisse connexe de dimension n, le fibré K_X+mL est engendré globalement pour tout entier m au moins égal à n+1. À chaque point une section peut y être choisie non nulle.

**Quelle différence de projection empêche d’en déduire un décideur pour les lampes ?** L’évaluation géométrique atteint toute la fibre en chaque point garanti. La projection des modèles sur les deux lampes peut omettre 11 tout en gardant chaque lampe équilibrée.

## En mots simples

Un point pose problème si toutes les sections s’y annulent. On cherche combien de fois il faut ajouter le même fibré pour faire disparaître ces points. Si un tel point subsistait, la preuve pourrait l’isoler et y relever une valeur non nulle en une section globale. Sur l’espace projectif, enlever une seule copie au seuil garanti peut faire disparaître toutes les sections.

## Ce qui a débloqué

- **Familles** — contradiction, optimisation
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Supposer qu’un point de base subsiste et y relever une valeur non nulle.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Minimiser une moyenne des ordres d’annulation avant le relèvement. — ancrage : « Ils minimisent une moyenne exponentielle portant sur les ordres d’annulation des sections d’une base. »
- **Hypothèse qui rend l’outil applicable** — Le point de base supposé est le seul centre des couples minimisants aux degrés auxiliaires retenus. — ancrage : « Pour un paramètre fixé $0<t<n+1$ et pour des degrés auxiliaires arbitrairement grands, tout couple minimisant a alors pour centre le seul point $x$. »
- **Forme d’obstacle levé** — Il fallait produire une section globale non nulle au point commun d’annulation supposé. — ancrage : « Un théorème d’annulation de Kawamata–Viehweg permet ensuite de relever une valeur non nulle jusqu’à une section globale non nulle en $x$, ce qui contredit l’hypothèse. »
- **Ce que l’outil ne donne pas** — La séparation de points ou de directions tangentes.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce qu’établit le manuscrit

En un point où toutes les sections globales d’un fibré en droites s’annulent, aucune de ces sections ne peut fournir une valeur non nulle. On appelle ce point un *point de base*. Combien de copies d’un fibré ample faut-il ajouter au fibré canonique pour éliminer tous les points de base ? M1, seul manuscrit de la famille, donne le seuil universel en fonction de la dimension. [M1, p. 1, théorème 1.1 et paragraphe suivant] [Manuscrit d’OpenAI du 23 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Fujitas-freeness-conjecture-September-23-2026/Fujitas-freeness-conjecture-September-23-2026.pdf)

Soit $X$ une variété projective, lisse et connexe sur $\mathbb C$, de dimension $n\ge 1$, et $L$ un fibré en droites ample sur $X$. Le théorème donne la génération globale de $K_X+(n+1)L$, où $K_X$ désigne le fibré canonique et l’addition le produit tensoriel. Le corollaire l’étend à **tout entier** $m\ge n+1$. Ainsi, pour chaque point $x$, il existe une section globale $s$ de $K_X+mL$ telle que $s(x)\ne 0$. La section peut dépendre de $x$. Cela vaut composante par composante. La séparation de deux points ou de directions tangentes, exigée pour la très-amplitude, dépasse la conclusion. [M1, p. 1, théorème 1.1] [M1, p. 23, corollaire 6.3]

**Contrôle du seuil.** Sur la droite projective, avec $L=\mathcal O(1)$ et $K_X=\mathcal O(-2)$, une copie de $L$ donne $\mathcal O(-1)$, dont l’espace de sections globales est nul. Deux copies donnent $\mathcal O(0)$, où la section constante $1$ convient en tout point. En dimension $n$, le même calcul sur $\mathbb P^n$ donne respectivement $\mathcal O(-1)$ à $m=n$ et $\mathcal O(0)$ à $m=n+1$. On ne peut donc abaisser le seuil pour toutes les variétés. [M1, p. 1, exemple suivant le théorème 1.1]

**Comment la preuve retrouve une section.** Les auteurs supposent qu’un point de base $x$ subsiste. Ils minimisent une moyenne exponentielle portant sur les ordres d’annulation des sections d’une base. Pour un paramètre fixé $0<t<n+1$ et pour des degrés auxiliaires arbitrairement grands, tout couple minimisant a alors pour centre le seul point $x$. Un théorème d’annulation de Kawamata–Viehweg permet ensuite de relever une valeur non nulle jusqu’à une section globale non nulle en $x$, ce qui contredit l’hypothèse. Pour passer à tout $m\ge n+1$, les auteurs appliquent le théorème au produit $X\times\mathbb P^{m-n-1}$ puis restreignent à une copie de $X$. L’argument s’applique même quand $L$ lui-même manque de sections. [M1, p. 9, équation (4.1)] [M1, p. 13, proposition 5.1] [M1, p. 22–23, §6.3 et corollaire 6.3]

## Ce que demande le laboratoire

Le cycle 18 étudie lui aussi le prolongement d’une valeur prescrite. On reçoit une liste de clauses et deux sorties $U,V$. Chacune vaut $1$ dans la moitié des modèles complets. La question est de savoir si la valeur prescrite $(U,V)=(1,1)$ se prolonge en un modèle. Le laboratoire transforme toute formule $F$ de 3-SAT en un tel montage, et le nombre de prolongements de $(1,1)$ vaut exactement le nombre de solutions de $F$. Les deux réponses, oui et non, sont donc possibles sous la même promesse. [CYC-0018, démonstration de l’équivalence et coût en bits](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Verdict de transfert — aucun appui établi.** L’objet comparable est l’image d’une application de restriction. Chez Fujita, l’évaluation des sections en un point atteint toute la droite qui forme la fibre, dès le seuil garanti. Pour les clauses, la projection des modèles sur deux bits peut omettre précisément la valeur recherchée. Une traduction qui poserait uniquement la question de Fujita tout en assurant ses hypothèses répondrait oui même au montage issu d’une formule insatisfaisable. Pour aller plus loin, il faudrait un autre critère géométrique qui préserve les deux réponses, avec un encodage et une décision de coût polynomial en la longueur des clauses. La borne $n+1$ porte sur une puissance de fibré. M1 ne donne ni taille d’entrée binaire ni coût de calcul d’une section en fonction de cette taille.

**Portée des contrôles.** Le texte paginé et le PDF comportent 25 pages. La lecture ciblée a suivi les énoncés et la fin de la preuve indiqués ci-dessus. Les pages PDF 1, 13 et 23 ont été relues en image à 200 ppp. La contre-lecture a vérifié le sens de l’inégalité pour $m$, l’ordre des quantificateurs sur le point et la section, et la portée des degrés auxiliaires. L’index Lean fourni ne comporte aucune entrée au titre de Fujita. Aucune compilation locale ni reproduction intégrale de la preuve n’a été effectuée. Ces vérifications sont celles d’un seul lecteur, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où il emploie ces travaux, à la révision du dépôt citée dans la fiche.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Jean-Pierre Demailly, János Kollár, *Semi-continuity of complex singularity exponents and Kähler–Einstein metrics on Fano orbifolds* | 2001 | Contrôle la semi-continuité des seuils de singularité dans une famille. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Fujitas-freeness-conjecture-September-23-2026/build/sections/preliminaries.tex#L149) | à verser |
| Osamu Fujino, *Kawamata–Viehweg vanishing theorem* | 2009 | Précise la version arrondie du théorème d’annulation utilisée lors du relèvement. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Fujitas-freeness-conjecture-September-23-2026/build/sections/preliminaries.tex#L177) | à verser |
| Takao Fujita, *Remarks on Ein–Lazarsfeld criterion of spannedness of adjoint bundles of polarized threefolds* | 1993 | Adapte le critère de discrépance suivi de l’annulation qui relève la section au point isolé. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Fujitas-freeness-conjecture-September-23-2026/build/sections/isolation.tex#L302) | à verser |
| Richard J. Gardner, *The Brunn–Minkowski inequality* | 2002 | Compare le volume des sommes d’ensembles de monômes pour estimer les ordres d’annulation. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Fujitas-freeness-conjecture-September-23-2026/build/sections/centers.tex#L293) | à verser |
| Jason A. Howald, *Multiplier ideals of monomial ideals* | 2001 | Identifie le seuil d’un idéal monomial par ses exposants. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Fujitas-freeness-conjecture-September-23-2026/build/sections/minimization.tex#L154) | à verser |
| Kiumars Kaveh, Askold G. Khovanskii, *Newton–Okounkov bodies, semigroups of integral points, graded algebras and intersection theory* | 2012 | Relie les exposants initiaux des sections, leurs dimensions et les semi-groupes de points entiers. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Fujitas-freeness-conjecture-September-23-2026/build/sections/centers.tex#L183) | à verser |
| Yujiro Kawamata, *A generalization of Kodaira–Ramanujam's vanishing theorem* | 1982 | Annule la cohomologie qui ferait obstacle au relèvement d’une section à travers le bord. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Fujitas-freeness-conjecture-September-23-2026/build/sections/preliminaries.tex#L176) | à verser |
| Robert Lazarsfeld, Mircea Mustaţă, *Convex bodies associated to linear series* | 2009 | Relie les exposants initiaux des sections, leurs dimensions et les semi-groupes de points entiers. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Fujitas-freeness-conjecture-September-23-2026/build/sections/minimization.tex#L22) | à verser |
| Eckart Viehweg, *Vanishing theorems* | 1982 | Fournit l’annulation pour les fibrés positifs qui permet le passage à une section globale. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Fujitas-freeness-conjecture-September-23-2026/build/sections/preliminaries.tex#L176) | à verser |
| Jarosław Włodarczyk, *Simple Hironaka resolution in characteristic zero* | 2005 | Principalise les idéaux en préservant les croisements normaux existants. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Fujitas-freeness-conjecture-September-23-2026/build/sections/preliminaries.tex#L18) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-038/README.md`](../../../fiches/openai-math-038/README.md)
