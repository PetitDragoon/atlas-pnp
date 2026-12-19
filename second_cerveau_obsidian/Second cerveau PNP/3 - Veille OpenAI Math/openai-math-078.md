---
aliases:
  - "Famille 078 · Jusqu’où peut-on lisser une coupure de fréquences en trois dimensions ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-078/README.md"
---

# Famille 078 · Jusqu’où peut-on lisser une coupure de fréquences en trois dimensions ?

Statut — Prépublication. Appui explicatif à la fusion conditionnelle du cycle 40.  
Relevé — 2026-11-28  
Mots-clés — multiplicateurs de Bochner–Riesz, analyse de Fourier, rééchantillonnage conditionnel, états partagés, décomposition, géométrisation, série de pertes  
Concepts — borne, uniforme, coupure, transfert
Repasse — 2026-11-29, Claude (agent de repasse 2) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**Comment borner l’amplification d’un signal en trois dimensions quand on atténue ses fréquences à l’approche d’une sphère, si cette atténuation est aussi faible qu’on le veut ?** Pour la norme d’exposant trois, tout ordre d’atténuation strictement positif suffit, avec une constante qui dépend de l’ordre. La preuve majore la contribution de chaque couronne de rayon doublant avec une perte arbitrairement petite, grâce à un contrôle d’entropie pour des particules en ligne droite transféré à des paquets d’ondes. Choisir la perte plus petite que l’ordre rend la série géométrique convergente ; les autres exposants s’en déduisent par interpolation et dualité.

**Qu’apporte le lemme probabiliste de la famille Bochner–Riesz au coût du recollement ?** Il justifie la factorisation conditionnelle sur le bord. Il reste à calculer les comptes des fibres et à traiter les états de bord pour déterminer le coût.

**Pourquoi la fusion de deux témoins devient-elle un produit lorsque le bord est fixé ?** Après fixation des ports et de tous les états partagés, les variables privées des deux côtés sont disjointes. Tout choix d’un témoin de chaque côté se recolle en une affectation globale.

## En mots simples

On filtre un signal en trois dimensions en atténuant progressivement ses fréquences près d’une sphère, puis en coupant celles qui la dépassent. La question est de savoir si une atténuation très douce suffit à empêcher le filtre d’amplifier démesurément certains signaux. On découpe le filtre en couronnes dont chacune a un rayon double de la précédente ; on sait contrôler chaque couronne séparément, mais seulement avec une petite perte, et les couronnes sont en nombre infini. Le déblocage vient d’une image de particules qui se déplacent en ligne droite, dont on contrôle l’entropie, transportée à des paquets d’ondes. Toute atténuation strictement positive compense alors la perte et rend finie la somme des bandes. Le cas sans aucune atténuation reste exclu.

## Ce qui a débloqué

- **Familles** — décomposition, géométrisation
- **Sphère de départ** — analyse (multiplicateurs de Fourier en trois dimensions)
- **Transformation** — découper l’opérateur en couronnes de rayon \(2^j\) et transférer à des paquets d’ondes un contrôle d’entropie établi pour des particules se déplaçant en ligne droite [M1, p. 4, § 1.2].
- **Sphère d’accueil** — information (contrôle d’entropie de particules en ligne droite), analyse (paquets d’ondes)
- **Outil** — majoration de la couronne de rayon \(2^j\) par une constante fois \(2^{-j(\delta-\nu)}\) pour toute perte fixée \(\nu>0\), puis série géométrique ; interpolation et dualité pour \(1\le p\le\infty\) [M1, p. 110–111, corollaire 12.4]. — ancrage : « La contribution d’une couronne de rayon \(2^j\) est alors majorée en norme par une constante fois \(2^{-j(\delta-\nu)}\), pour toute perte fixée \(\nu>0\). Choisir \(0<\nu<\delta\) rend la série géométrique convergente. »
- **Hypothèse qui rend l’outil applicable** — l’ordre \(\delta\) est strictement positif et choisi avant la constante ; la perte vérifie \(0<\nu<\delta\) ; l’inégalité est d’abord établie sur les fonctions de Schwartz, puis prolongée par continuité à \(L^3\). — ancrage : « Choisir \(0<\nu<\delta\) rend la série géométrique convergente. »
- **Forme d’obstacle levé** — il fallait que la somme d’une infinité de bandes reste finie, alors que chaque bande ne se contrôlait qu’avec une petite perte ; une atténuation strictement positive, même minime, absorbe cette perte. — ancrage : « Toute atténuation strictement positive compense alors la perte et rend finie la somme des bandes. »
- **Ce que l’outil ne donne pas** — l’ordre nul, puisque l’inégalité sur \(\delta\) est stricte ; aucune longueur d’encodage ni budget de calcul, l’entrée étant une fonction sur \(\mathbb R^3\).
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages des estimations d’incidence et d’entropie, de leur passage aux paquets d’ondes et de l’interpolation finale qui citent ces travaux. Les renvois indiquent aussi les précédents dont M1 redémontre l’argument. [Manuscrit et bibliographie](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026.pdf#page=111)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| M1 [8] · Charles Fefferman, *The Multiplier Problem for the Ball* | 1971 | P. 2. La non-bornitude du multiplicateur de la boule en dimension au moins deux, hors de la norme de puissance deux, explique l’exclusion de l’ordre nul au seuil étudié. | à verser |
| M1 [10] · Shaoming Guo, Changkeun Oh, Hong Wang, Shukun Wu et Ruixiang Zhang, *The Bochner–Riesz Problem: An Old Approach Revisited* | 2025 | P. 72 et 108. Le changement de variables pseudoconforme met la phase de chaque couronne sous la forme requise pour l’estimation des paquets. | à verser |
| M1 [13] · Michael Hochman, *On Self-Similar Sets with Overlaps and Inverse Theorems for Entropy* | 2014 | P. 13. Le contrôle de l’entropie à plusieurs résolutions sert de précédent au passage diagonal pour les lois finies. Le lemme de rétention est démontré dans M1. | à verser |
| M1 [14] · Michael Hochman et Pablo Shmerkin, *Local Entropy Averages and Projections of Fractal Measures* | 2012 | P. 13. Les moyennes locales d’entropie et la comparaison de partitions motivent le choix des résolutions dans ce même passage diagonal. | à verser |
| M1 [16] · Solomon Kullback et Richard A. Leibler, *On Information and Sufficiency* | 1951 | P. 5. La divergence entre lois finies sert à mesurer le coût du conditionnement dans les estimations d’entropie. | à verser |
| M1 [18] · L. H. Loomis et H. Whitney, *An inequality related to the isoperimetric inequality* | 1949 | P. 31. L’inégalité discrète sur trois projections majore le carré de l’effectif d’un ensemble par le produit des trois effectifs projetés. | à verser |
| M1 [27] · Tuomas Orponen, Pablo Shmerkin et Hong Wang, *Kaufman and Falconer Estimates for Radial Projections and a Continuum Version of Beck's Theorem* | 2024 | P. 57. Le renforcement des estimations pour les tubes fins sert de précédent à l’itération pour la loi conditionnelle de deux particules. | à verser |
| M1 [28] · Kevin Ren et Hong Wang, *Furstenberg Sets Estimate in the Plane* | 2025 | P. 15. Le théorème 4.1 sur les incidences entre points et tubes dans le plan fournit l’estimation géométrique de la preuve. | à verser |
| M1 [30] · Claude E. Shannon, *A Mathematical Theory of Communication* | 1948 | P. 5. L’entropie discrète et sa règle de chaîne sont employées pour décomposer l’information conditionnelle. | à verser |
| M1 [32] · Pablo Shmerkin et Hong Wang, *On the distance sets spanned by sets of dimension d/2 in ℝ^d* | 2025 | P. 57. L’itération des estimations de projections radiales sert de modèle à l’amélioration de pente après linéarisation locale. | à verser |
| M1 [33] · Elias M. Stein, *Interpolation of Linear Operators* | 1956 | P. 111. L’interpolation analytique entre les normes de puissances trois et infinie étend l’estimation à la plage d’exposants du corollaire. | à verser |
| M1 [34] · Terence Tao, *The Bochner–Riesz Conjecture Implies the Restriction Conjecture* | 1999 | P. 3. L’implication du théorème de multiplicateur vers la restriction donne la conséquence sur l’extension sphérique. | à verser |
| M1 [35] · Terence Tao, *A sharp bilinear restriction estimate for paraboloids* | 2003 | P. 72. La localisation en fréquence et la presque-orthogonalité donnent le cadre de la décomposition en paquets. M1 établit ses estimations uniformes de phase. | à verser |
| M1 [36] · Terence Tao, *Sumset and Inverse Sumset Theory for Shannon Entropy* | 2010 | P. 5. Les copies conditionnelles et la sous-modularité sont des précédents du calcul d’entropie. Les bornes de rétention sont démontrées dans M1. | à verser |

## Le résultat de la famille

Pour filtrer un signal en trois dimensions, on peut atténuer progressivement les fréquences à l’approche d’une sphère de rayon \(R\), puis supprimer celles qui la dépassent. L’ordre \(\delta\) règle cette atténuation. L’unique manuscrit de la famille affirme que, pour la norme \(L^3\), un ordre positif aussi petit qu’on le souhaite suffit à borner l’amplification du signal. L’ordre est choisi avant la constante. L’entrée est ici une fonction sur \(\mathbb R^3\), sans longueur d’encodage ni budget de calcul. [M1, p. 2, théorème 1.1]

Plus précisément, pour tout \(\delta>0\), il existe \(C_\delta<\infty\) tel que, pour toute fonction de Schwartz \(f\), on ait \(\|T_\delta f\|_3\le C_\delta\|f\|_3\). L’opérateur \(T_\delta\) multiplie la transformée de Fourier par \((1-|\xi|^2)_+^\delta\), où \(a_+=\max(a,0)\). Il se prolonge par continuité à \(L^3\). Pour \(1\le p\le\infty\), le manuscrit obtient par interpolation et dualité une borne uniforme en tout rayon \(R>0\) dès que

$$
\delta>\max\left\{0,\;3\left|\frac1p-\frac12\right|-\frac12\right\}.
$$

Le seuil vaut zéro pour \(p=3\), un quart pour \(p=4\) et un pour \(p=\infty\). L’inégalité est stricte. Dans la preuve, un contrôle d’entropie pour des particules se déplaçant en ligne droite est transféré à des paquets d’ondes. La contribution d’une couronne de rayon \(2^j\) est alors majorée en norme par une constante fois \(2^{-j(\delta-\nu)}\), pour toute perte fixée \(\nu>0\). Choisir \(0<\nu<\delta\) rend la série géométrique convergente. [M1, p. 4, § 1.2 et p. 110–111, corollaire 12.4] [Prépublication du 24 septembre 2026, révision 3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026/Bochner-Riesz-Multipliers-in-Three-Dimensions-September-24-2026.pdf)

## Cycle 40 · Réunir deux prolongements compatibles

**Fait du manuscrit.** Sur des ensembles finis, on dispose d’une loi \(P(t,c,v)\) et d’une distribution \(\kappa(u\mid t,c)\) pour chaque couple retenu. Le lemme 2.3 construit la loi \(P(t,c,v)\kappa(u\mid t,c)\). Elle conserve la loi initiale après sommation sur \(u\). Une fois \(t,c\) fixés, les choix de \(u\) et de \(v\) sont indépendants. [M1, p. 7–8, lemme 2.3, dernière assertion et preuve]

**Fait du laboratoire.** Le cycle 40 sépare les clauses d’un bloc de celles du contexte. Pour chaque affectation des ports et de tous leurs états partagés, les variables privées restantes des deux côtés sont disjointes. Un témoin du bloc et un témoin du contexte se réunissent alors en une affectation de la formule entière. [Preuve du cycle 40, § 2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0040.md)

**Traduction et test.** Fixons une affectation commune du bord. Si les deux côtés admettent un prolongement, prenons une loi positive sur tous les témoins du contexte et, pour \(\kappa\), une loi positive sur tous ceux du bloc. Le produit du lemme attribue une masse positive exactement aux paires de témoins compatibles. Si l’un des deux ensembles est vide, aucun prolongement n’existe. Cela redonne la justification de la fusion pour chaque affectation, sans hypothèse sur la fréquence avec laquelle elle apparaît.

J’ai énuméré les \(2^9=512\) affectations du fichier de 19 clauses. Sur les 64 réglages des quatre ports et des deux états partagés, l’intersection des deux supports et la formule entière acceptent exactement les mêmes six réglages. Pour le mot public **0101**, le chemin autorise les couples d’états **01** et **10**, tandis que le bloc exige **00**. L’intersection est vide. Si l’on oublie les deux états avant de joindre, chacun des deux côtés accepte ce mot. Le lemme explique donc l’étape de fusion une fois le bord connu. La découverte de ce bord dans les clauses et son coût relèvent du cycle 40. [Fichier DIMACS](../../../laboratoire/07_EXPERIMENTS/CYC-0040/chemin-deux-liaisons.cnf) · [Rapport du cycle 40](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md)

## Cycle 18 · Une borne de probabilité peut laisser une case vide

Le lemme 2.5 compare une loi jointe au produit de ses marges. Une majoration de la première par \(K\) fois le produit borne leur divergence relative par \(\log K\) [M1, p. 9, (2.16)]. Dans la construction du cycle 18, appliquons ce test aux deux cas extrêmes. Quand la formule source est insatisfaisable, les lampes équilibrées prennent **01** et **10** avec probabilité \(1/2\) chacune. Quand toutes les affectations satisfont la formule, elles prennent **00** et **11** avec ces mêmes probabilités. Le produit des marges vaut \(1/4\) dans chaque case. Le meilleur facteur \(K\) vaut donc 2 dans les deux cas, et la divergence vaut exactement \(\log 2\) dans les deux cas. Pourtant **11** a respectivement probabilité zéro et \(1/2\). Ce calcul délimite la portée du lemme pour la décision de coïncidence. [Décompte des modèles du cycle 18](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Verdict.** Le lemme 2.3 donne une lecture probabiliste exacte de la fusion à bord fixé du cycle 40. Le multiplicateur de Fourier ne fournit pas de gain de calcul établi pour cette opération, et la borne du lemme 2.5 laisse indécise la coïncidence du cycle 18.

**Portée des contrôles.** Le texte paginé couvre 114 pages. J’ai contrôlé sur les rendus à 200 dpi les pages PDF 2, 4, 7, 8, 9 et 110, recalculé les seuils et vérifié le témoin fini directement sur les clauses. La contre-lecture a porté sur la stricte positivité de l’ordre, le sens de la domination et la présence de chaque état partagé. L’index Lean fourni mentionne une déclaration Bochner–Riesz sous le comparateur *LocalSmoothing*, une autre voie signalée par M1 p. 3. Cette entrée n’atteste pas la formalisation de la preuve de M1. La présente lecture ciblée ne comprend ni compilation Lean, ni vérification intégrale de la preuve analytique, ni audit par un second lecteur.

## Corrections

- 2 décembre 2026 : signalé par la repasse GPT (lot 54), vérifié sur le corps de la fiche et corrigé par la conduite du pilote Opus qui avait écrit cette section. « En mots simples » parlait de bandes de fréquences ; la preuve découpe l’opérateur en couronnes de rayon 2^j (champ « Transformation », M1 § 1.2). La phrase suivante, « rend finie la somme des bandes », se lit désormais comme la somme de ces couronnes.

## Liaisons

- éclaire : [[1 - Fiches de fond/63-etats-partages-et-verdict-conditionnel|Quels états partagés faut-il conserver dans une relation de remplacement ?]] (justifie sous fixation des états communs le recollement des prolongements de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-078/README.md`](../../../fiches/openai-math-078/README.md)
