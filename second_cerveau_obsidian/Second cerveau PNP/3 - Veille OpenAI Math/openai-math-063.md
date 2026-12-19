---
aliases:
  - "Famille 063 · La conjecture généralisée de Mukai"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-063/README.md"
---

# Famille 063 · La conjecture généralisée de Mukai

Statut — Aucun appui établi pour les conclusions P/NP du laboratoire  
Relevé — 2026-11-28  
Mots-clés — géométrie algébrique, variété de Fano, nombre de Picard, pseudo-indice, courbes rationnelles  
Concepts — borne, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 21)

## Questions et réponses

**Combien de classes indépendantes de diviseurs peut-on avoir si toute courbe rationnelle a un degré élevé ?** La preuve trouve des degrés de courbes indépendants dont les opérateurs ont un produit non nul. Chacun consomme au moins le degré minimal diminué d’une unité en codimension, et la baisse totale ne peut dépasser la dimension.

**Quand l’inégalité généralisée de Mukai entre nombre de Picard et pseudo-indice est-elle une égalité ?** Pour une variété de Fano complexe lisse de dimension n, ρ(ι−1) est au plus n. L’égalité caractérise le produit de ρ espaces projectifs de dimension ι−1.

**Pourquoi le nombre de Picard ne borne-t-il pas directement la largeur d’une coupure de clauses ?** Le nombre de Picard est le rang des classes numériques d’une variété. La largeur compte des directions binaires à transmettre entre deux sous-formules, dont il faudrait construire un modèle géométrique efficace.

## En mots simples

Chaque courbe rationnelle a un degré au moins égal à un minimum donné. On cherche combien de directions indépendantes la variété peut porter à ce prix. La preuve choisit des opérateurs associés à des classes de courbes indépendantes dont le produit reste non nul. Chacun fait baisser la codimension, et la baisse totale est bornée par la dimension de la variété. Quand la baisse totale atteint la dimension, les degrés choisis sont minimaux et la variété se décompose en espaces projectifs.

## Ce qui a débloqué

- **Familles** — invariants, algébrisation
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — algèbre
- **Outil** — Utiliser une trace alternée pour obtenir un produit non nul d’opérateurs associés à des degrés indépendants. — ancrage : « Une trace alternée en déduit l’existence de \(\rho_X\) degrés de courbes indépendants dont les opérateurs ont un produit non nul. »
- **Hypothèse qui rend l’outil applicable** — Travailler sur une variété projective complexe lisse et connexe de dimension positive à diviseur anticanonique ample. — ancrage : « Il considère toute variété projective complexe \(X\), lisse et connexe, de dimension \(n>0\), dont le diviseur anticanonique \(-K_X\) est ample. »
- **Forme d’obstacle levé** — Borner la somme des baisses de codimension par la dimension de la variété. — ancrage : « Le produit non nul ne peut la faire baisser de plus de \(n\). »
- **Ce que l’outil ne donne pas** — L’inégalité ne spécifie pas comment calculer les quantités qu’elle relie.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit ([M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Generalized-Mukai-Conjecture-September-24-2026/article.pdf)) et les passages qui emploient ces travaux. Les renvois dans le tableau ouvrent le passage du manuscrit à la révision citée.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Khalkhali, *Basic noncommutative geometry* | 2009 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Generalized-Mukai-Conjecture-September-24-2026/build/sections/trace.tex#L11) Point de départ de l’argument de trace sous conjugaison, redémontré pour les formes différentielles. | à verser |
| Bonavero et al., *Sur une conjecture de Mukai* | 2003 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Generalized-Mukai-Conjecture-September-24-2026/build/sections/equality.tex#L39) Minore la dimension du lieu balayé par les familles de courbes indépendantes. | à verser |
| Bonavero et al., *Erratum to Sur une conjecture de Mukai* | s. d. | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Generalized-Mukai-Conjecture-September-24-2026/build/sections/equality.tex#L40) Précise l’hypothèse de composante irréductible indispensable à cette minoration. | à verser |
| Occhetta, *A characterization of products of projective spaces* | 2006 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Generalized-Mukai-Conjecture-September-24-2026/build/sections/equality.tex#L53) Reconnaît le produit d’espaces projectifs à partir des familles couvrantes au cas d’égalité. | à verser |
| Tian et Zong, *One-cycles on rationally connected varieties* | 2014 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Generalized-Mukai-Conjecture-September-24-2026/build/sections/descendants.tex#L397) Engendre les classes de courbes par des courbes rationnelles. | à verser |
| Mustaţă et Mustaţă, *Intermediate moduli spaces of stable maps* | 2007 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Generalized-Mukai-Conjecture-September-24-2026/build/sections/descendants.tex#L115) Construit l’espace intermédiaire des applications à un point marqué. | à verser |
| Mustaţă et Mustaţă, *The Chow ring of $\overline{M}_{0,m}(\mathbb{P}^{n},d)$* | 2008 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Generalized-Mukai-Conjecture-September-24-2026/build/sections/descendants.tex#L117) Donne l’espace de modules fin utilisé pour suivre la droite cotangente. | à verser |
| Campana, *Connexité rationnelle des variétés de Fano* | 1992 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Generalized-Mukai-Conjecture-September-24-2026/build/sections/descendants.tex#L391) Donne la connexité par chaînes rationnelles de la variété. | à verser |
| Kollár, Miyaoka et Mori, *Rational connectedness and boundedness of Fano manifolds* | 1992 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Generalized-Mukai-Conjecture-September-24-2026/build/sections/descendants.tex#L396) Donne la connexité rationnelle des variétés considérées. | à verser |
| Debarre, *Rational curves on algebraic varieties* | 2011 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Generalized-Mukai-Conjecture-September-24-2026/build/sections/descendants.tex#L392) Relie les diverses formulations de la connexité rationnelle. | à verser |
| Behrend, *Gromov–Witten invariants in algebraic geometry* | 1997 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Generalized-Mukai-Conjecture-September-24-2026/build/sections/setup.tex#L37) Classes virtuelles et identités de genre zéro nécessaires à la récurrence. | à verser |
| Kontsevich et Manin, *Relations between the correlators of the topological sigma-model coupled to gravity* | 1998 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Generalized-Mukai-Conjecture-September-24-2026/build/sections/setup.tex#L111) Équation du diviseur et récurrence des invariants descendants. | à verser |
| Pandharipande, *Rational curves on hypersurfaces* | 1998 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Generalized-Mukai-Conjecture-September-24-2026/build/sections/setup.tex#L125) Équation de la corde au degré de dimension prévu. | à verser |
| Kontsevich et Manin, *Gromov–Witten classes, quantum cohomology, and enumerative geometry* | 1994 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Generalized-Mukai-Conjecture-September-24-2026/build/sections/setup.tex#L37) Associativité et identités du produit en cohomologie quantique. | à verser |

## Ce que borne le manuscrit

Combien de classes de diviseurs numériquement indépendantes peut porter une variété de Fano lorsque ses courbes rationnelles ont toutes un degré élevé ? M1, seul manuscrit de la famille, donne une borne et décrit exactement les variétés qui l’atteignent. Il considère toute variété projective complexe \(X\), lisse et connexe, de dimension \(n>0\), dont le diviseur anticanonique \(-K_X\) est ample. Le nombre de Picard \(\rho_X\) est le rang des classes numériques de diviseurs. Le pseudo-indice \(\iota_X\) est le **minimum** des degrés \(-K_X\cdot C\) sur toutes les courbes rationnelles irréductibles \(C\) de \(X\). [M1, p. 2, introduction et théorème 1.1]

Le manuscrit démontre \(\rho_X(\iota_X-1)\le n\). L’égalité a lieu si et seulement si \(X\) est isomorphe au produit de \(\rho_X\) copies de l’espace projectif complexe de dimension \(\iota_X-1\). Pour \(\iota_X=1\), le membre de gauche vaut zéro et l’inégalité est stricte par l’hypothèse \(n>0\). L’énoncé vaut en dimension arbitraire. Il ne fixe aucun encodage binaire de \(X\) ni aucun coût de calcul de ses invariants. [M1, p. 2, théorème 1.1 et début de la démonstration] [Manuscrit d’OpenAI, 24 septembre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Generalized-Mukai-Conjecture-September-24-2026/article.pdf)

Pour \(\iota_X\ge2\), une minoration d’invariants de courbes représentées par des applications rationnelles libres et une récurrence permettent de trouver un tuple de valeurs propres algébriquement indépendantes. Une trace alternée en déduit l’existence de \(\rho_X\) degrés de courbes indépendants dont les opérateurs ont un produit non nul. Si ces degrés anticanoniques valent \(d_1,\ldots,d_{\rho_X}\), chaque opérateur fait baisser la codimension de \(d_j-1\). Le produit non nul ne peut la faire baisser de plus de \(n\). Comme chaque \(d_j\ge\iota_X\), on obtient la borne. À l’égalité tous les degrés choisis sont minimaux. La preuve construit alors des familles de courbes qui couvrent \(X\) et applique la caractérisation du produit par Occhetta. [M1, p. 6, proposition 3.1 ; p. 11, proposition 4.1 ; p. 15, proposition 5.3 ; p. 16–17, théorème 6.2 et proposition 6.4]

**Contrôle numérique.** Pour \(X=\mathbb P^2\times\mathbb P^2\), la réciproque du manuscrit donne \(\rho_X=2\), \(\iota_X=3\) et \(n=4\). Une droite dans l’un des facteurs réalise le degré anticanonique minimal 3. On retrouve \(2(3-1)=4\). Ce calcul vérifie la place du facteur et du décalage dans la formule. [M1, p. 17, réciproque après la proposition 6.4]

## Comparaison avec le laboratoire

**Fait local.** Dans CYC-0002, pour une entrée de longueur binaire \(N\) avec arbre fourni, le compte exact s’obtient en temps \(O(4^w\,\mathrm{poly}(N))\). La largeur \(w\) est le maximum des dimensions d’intersection de deux espaces de formes linéaires binaires aux coupures de cet arbre. Le rapport donne une famille de clauses par paires dont la largeur croît linéairement avec le nombre de variables sur tout arbre. [Bilan de CYC-0002](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0002.md)

**Inférence de transfert.** Le point commun est la dimension d’un espace vectoriel, donc le nombre de directions indépendantes. Dans M1, \(\rho_X\) compte des classes sur une variété fixée. Dans le cycle, une direction de bord est une information binaire à transmettre pour réunir deux groupes de clauses. Pour tirer un gain algorithmique de Mukai, il faudrait associer efficacement aux coupures des variétés de Fano, relier \(w\) à leurs invariants, puis obtenir une borne de l’ordre de \(\log N\) sur \(w\) pour rendre le facteur \(4^w\) polynomial. Aucune telle correspondance n’est fournie dans les pièces lues. La famille de clauses par paires exclut déjà cette dernière borne pour la représentation du cycle sur toutes ses entrées.

**Verdict.** La borne de Mukai classe le cas extrême de variétés de Fano complexes et ne fournit aucun appui établi à une conclusion des agents sur P/NP.

**Portée des contrôles.** Lecture du texte paginé du seul manuscrit, repérage des hypothèses et contre-lecture du cas \(\iota_X=1\), du produit non nul et des deux sens de l’égalité. Les pages PDF 2, 15 et 17 ont été contrôlées sur leur rendu à 200 ppp. L’index officiel fourni ne comporte aucune entrée sous « Mukai ». Aucune compilation Lean n’a été reproduite. Cette lecture ciblée par un seul agent laisse les résultats géométriques invoqués dans les références sans audit indépendant.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-063/README.md`](../../../fiches/openai-math-063/README.md)
