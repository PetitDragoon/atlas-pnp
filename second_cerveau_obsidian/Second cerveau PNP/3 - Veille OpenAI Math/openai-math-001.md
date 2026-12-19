---
aliases:
  - "Famille 001 · Rationalité de Milne et spécialisation algébrique des classes de Hodge"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-001/README.md"
---

# Famille 001 · Rationalité de Milne et spécialisation algébrique des classes de Hodge

Statut — Prépublication du 7 octobre 2026, manuscrit unique  
Relevé — 2026-11-28  
Mots-clés — variétés abéliennes, bonne réduction, classes de Hodge, nombres d’intersection, complexité de SAT  
Concepts — transfert, comptage, decision, uniforme
Repasse — 2026-12-02, GPT (repasse complète, lot 16)

## Questions et réponses

**Comment savoir si plusieurs façons de mesurer la même intersection après réduction donnent le même nombre rationnel ?** À place de réduction fixée, le manuscrit transporte la classe sur une variété auxiliaire. Pour les classes auxquelles il ramène le calcul, les intersections sont toutes nulles ou se calculent avec le même polynôme rationnel en diviseurs.

**Dans la conjecture de Milne, quelles réalisations donnent le même nombre d’intersection ?** Pour une classe de Hodge rationnelle sur une variété abélienne de bonne réduction et des diviseurs complémentaires sur la fibre spéciale, les traces ℓ-adiques et cristalline donnent un même rationnel. La place de réduction est fixée.

**Que faudrait-il décider pour utiliser cette rationalité sur les deux lampes du cycle 18 ?** Il faudrait coder les clauses par une intersection de taille polynomiale et décider sa non-nullité en temps polynomial. Le nombre de modèles où les deux lampes valent 1 est déjà entier.

## En mots simples

Après réduction, de nouveaux diviseurs peuvent apparaître. On voudrait mesurer leur intersection avec une classe venue de la variété initiale. La difficulté vient des diviseurs que l’on ne sait pas relever. Sur une variété auxiliaire, le calcul se ramène à deux cas. Dans le premier, toutes les mesures donnent zéro. Dans le second, une seule expression rationnelle donne toutes les mesures.

## Ce qui a débloqué

- **Familles** — transformation, réduction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Transporter la classe sur une variété auxiliaire, puis calculer sur des classes de type particulier.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Transport de la classe vers une variété à multiplication complexe dans les codimensions intermédiaires. — ancrage : « Pour \(0<r<d\), M1 transporte la classe vers une variété auxiliaire à multiplication complexe (CM), par un morphisme rationnel entre fibres spéciales. »
- **Hypothèse qui rend l’outil applicable** — La classe de départ est rationnelle et la variété a bonne réduction à la place fixée. — ancrage : « Pour une classe de Hodge rationnelle sur une variété abélienne de bonne réduction et des diviseurs complémentaires sur la fibre spéciale, les traces ℓ-adiques et cristalline donnent un même rationnel. »
- **Forme d’obstacle levé** — Comparer les mesures même pour les diviseurs apparus après réduction. — ancrage : « M1 traite aussi les diviseurs qui ne se relèvent pas à la variété d’origine. »
- **Ce que l’outil ne donne pas** — Le théorème compare les réalisations pour une place fixée.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict — Aucun appui établi à une conclusion des agents P/NP.** M1 prouve que plusieurs façons de mesurer une intersection géométrique donnent le même rationnel. Pour le cycle 18, la difficulté est de décider, à partir des clauses et en temps polynomial, si une intersection contient au moins un modèle.

## Ce que démontre M1

Une variété abélienne peut acquérir de nouveaux diviseurs lorsqu’on la réduit modulo un nombre premier. Si la classe de départ provient d’un cycle algébrique, on sait interpréter son intersection avec des diviseurs de la réduction comme un degré rationnel. Milne demande si l’on retrouve ce rationnel lorsque, au départ, on sait seulement que la classe est une classe de Hodge. M1 traite aussi les diviseurs qui ne se relèvent pas à la variété d’origine. [M1, p. 1, introduction et théorème 1.1]. [Manuscrit d’OpenAI, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Milnes-rationality-conjecture-for-abelian-varieties-October-7-2026/paper.pdf)

**Énoncé et quantificateurs.** Fixons un premier \(p\), y compris \(2\), et une place \(w\) de \(\overline{\mathbb Q}\) au-dessus de \(p\). Soit \(A/\overline{\mathbb Q}\) de dimension \(d\), de bonne réduction \(A_0/\overline{\mathbb F}_p\) en \(w\), après descente à un corps de nombres et extension locale finie si nécessaire. Pour tout entier \(0\le r\le d\), toute classe de Hodge rationnelle \(\gamma\in H^{2r}(A(\mathbb C),\mathbb Q(r))\) et toute liste de \(d-r\) diviseurs de Cartier sur \(A_0\), il existe **un même** \(q\in\mathbb Q\) pour toutes les réalisations. La trace du produit de la classe spécialisée avec les classes de ces diviseurs vaut \(q\) dans chaque \(\mathbb Q_\ell\) pour \(\ell\ne p\), et dans le complété \(C_w\) pour la cohomologie cristalline. Le rationnel dépend des données fixées. L’énoncé ne compare pas deux places de réduction. [M1, p. 1–2, théorème 1.1 et précision qui le suit].

**Contrôle sur un cas limite.** Pour \(r=d\) et \(\gamma=\tfrac12[\mathrm{point}]\), la liste compte \(d-r=0\) diviseur. Son produit vaut \(1\), et la trace normalisée de la classe d’un point vaut \(1\). On obtient donc \(q=\tfrac12\), y compris pour \(p=2\). [M1, p. 2, normalisation des traces et p. 31, preuve du théorème 1.1].

**Preuve et portée.** Pour \(0<r<d\), M1 transporte la classe vers une variété auxiliaire à multiplication complexe (CM), par un morphisme rationnel entre fibres spéciales. Il ramène ensuite le calcul à des classes de Weil à signatures équilibrées. Pour ces classes, si l’espace d’endomorphismes défini en (5.2) ne contient aucun élément inversible, tous les accouplements complémentaires avec les produits de diviseurs sont nuls. S’il en contient un, un même polynôme rationnel en diviseurs représente la classe spécialisée dans chaque réalisation. [M1, p. 5, figure 1, p. 17, corollaire 3.4, p. 24, proposition 5.2, et p. 29, lemme 6.1].

Le **corollaire 6.4** ajoute un résultat extérieur au manuscrit, le théorème de Hodge pour les variétés abéliennes CM [OAI26]. Il obtient sur \(A_0\) un cycle à coefficients rationnels \(z_\gamma\in\mathrm{CH}^r(A_0)_{\mathbb Q}\) qui représente \(\gamma\) spécialisée pour **tous** les \(\ell\ne p\) et en cohomologie cristalline après extension à \(C_w\). Pour tout cycle complémentaire \(y\), la trace vaut alors \(\deg(z_\gamma\cdot y)\). L’existence porte sur la fibre spéciale. L’unicité du corollaire 6.3 concerne la classe dans une théorie de Tate rationnelle fixée. L’unicité de \(z_\gamma\) modulo équivalence rationnelle reste hors de l’énoncé. La preuve du théorème 1.1 est indépendante de [OAI26]. [M1, p. 32, corollaire 6.3, p. 33, corollaire 6.4, et p. 36, référence OAI26].

## Fait du laboratoire et test de transfert

**Laboratoire.** Au cycle 18, l’entrée est une formule satisfaisable donnée par ses clauses de largeur au plus trois. Deux variables désignées \(U,V\) valent chacune \(1\) dans la moitié des modèles complets. Le laboratoire démontre qu’un décideur uniforme polynomial de leur coïncidence, sur **toutes** les entrées promises, existe si et seulement si P = NP. La réduction part d’une formule \(F\) à \(n\) variables et conserve son nombre de solutions dans la case \(U=V=1\). [Énoncé du cycle 18](../../../laboratoire/01_PROBLEM/cycle-0018/spec.md) · [Preuve de la réduction et coût en bits](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Calcul refait.** Sur les deux exemples à trois variables du laboratoire, j’ai énuméré les huit affectations et les deux valeurs de \(U\). Dans l’ordre \(00,01,10,11\), les effectifs sont \((1,7,7,1)\) pour la formule à une solution et \((0,8,8,0)\) pour la formule contradictoire. Chaque lampe s’allume huit fois sur seize dans les deux montages. La réponse à la question de coïncidence change. [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Exemples du cycle 18]]

**Inférence de transfert.** L’objet commun est un accouplement donnant un nombre. Pour les lampes, il s’écrit \(\sum_{\omega}U(\omega)V(\omega)\), où \(\omega\) parcourt les modèles complets. Ce nombre est déjà un entier. Pour tirer un décideur de M1, il faudrait traduire les clauses en données géométriques de taille polynomiale, prouver que la non-nullité de l’intersection obtenue équivaut à la coïncidence, puis la décider en temps polynomial en la longueur des clauses. M1 donne une dimension \(d\), une codimension \(r\) et une égalité de traces. Il ne fournit ni cet encodage ni cette borne de calcul.

## Contrôles et limites de lecture

J’ai lu le texte paginé de M1, p. 1–33 pour le corps du manuscrit et p. 34–36 pour la bibliographie. Les 36 repères concordent avec la pagination imprimée. J’ai contrôlé sur des extraits du PDF rendus à 200 ppp les p. 1, 2, 5, 17, 24, 29, 31, 32 et 33. La contre-lecture a porté sur l’ordre des quantificateurs, le cas \(r=d\), la distinction entre les deux fibres et la différence entre classe unique et cycle commun. Ces contrôles relèvent d’une lecture par un seul agent, sans audit indépendant de la preuve ni de ses références.

**Lean.** L’index officiel fourni ne recense aucune déclaration pour M1. Il répertorie `HodgeCM.hodge_conjecture_for_cm_abelian_varieties` pour le résultat CM cité en [OAI26]. J’ai vérifié cette inscription dans `formalization.yaml`. Je n’ai consulté aucun journal de compilation par un tiers ni reproduit de compilation locale.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui appellent les travaux. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Milnes-rationality-conjecture-for-abelian-varieties-October-7-2026/paper.pdf)

La [liste complète des 25 travaux](../../../laboratoire/02_LITERATURE/openai-math-001-travaux-anterieurs.md) donne le passage d’emploi dans chaque manuscrit. Les entrées ci-dessous portent sur les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Pierre Colmez et Jean-Marc Fontaine, *Construction des représentations p-adiques semi-stables* | 2000 | Réalise la filtration faiblement admissible par une représentation cristalline. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Milnes-rationality-conjecture-for-abelian-varieties-October-7-2026/build/sections/03_filtration.tex#L447) | à verser |
| Y. André, *Une remarque à propos des cycles de Hodge de type CM* | 1992 | Ramène les classes de Hodge sur les variétés CM à des images réciproques de classes de Weil de type déployé. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Milnes-rationality-conjecture-for-abelian-varieties-October-7-2026/build/sections/05_reduction.tex#L13) | à verser |
| B. Moonen, *Models of Shimura varieties in mixed characteristics* | 1998 | Assure la compatibilité des classes de Hodge avec la comparaison cristalline utilisée pour le relèvement local. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Milnes-rationality-conjecture-for-abelian-varieties-October-7-2026/build/sections/01_preliminaries.tex#L71) | à verser |
| M. Kisin et R. Zhou, *Strongly compatible systems associated to semistable abelian varieties* | 2025 | Fournit le modèle intégral et la réalisation du point local de Shimura à période prescrite. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Milnes-rationality-conjecture-for-abelian-varieties-October-7-2026/build/sections/02_transport.tex#L524) | à verser |
| G. Pappas et M. Rapoport, *p-adic shtukas and the theory of global and local Shimura varieties* | 2024 | Fournit le modèle intégral et la réalisation du point local de Shimura à période prescrite. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Milnes-rationality-conjecture-for-abelian-varieties-October-7-2026/build/sections/02_transport.tex#L477) | à verser |
| J. S. Milne, *Lefschetz classes on abelian varieties* | 1999 | Donne les correspondances de Lefschetz pour l’alternative d’orthogonalité. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Milnes-rationality-conjecture-for-abelian-varieties-October-7-2026/build/sections/04_weil.tex#L95) | à verser |
| OpenAI, *The rational Hodge conjecture for CM abelian varieties* | 2026 | Au corollaire 6.4, donne un cycle sur la variété CM dont la spécialisation représente la classe dans toutes les réalisations. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Milnes-rationality-conjecture-for-abelian-varieties-October-7-2026/build/sections/05_reduction.tex#L412) | [[3 - Veille OpenAI Math/openai-math-032\|Famille 032]] |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-001/README.md`](../../../fiches/openai-math-001/README.md)
