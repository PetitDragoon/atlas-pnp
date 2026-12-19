---
aliases:
  - "Famille 282 · De la symétrie d’échelle à la symétrie conforme locale"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-282/README.md"
---

# Famille 282 · De la symétrie d’échelle à la symétrie conforme locale

Statut — Appui de méthode pour l’interpolation du masque affine de CYC-0009, étape déjà démontrée.

Relevé — 2026-11-28

Mots-clés — théorie quantique des champs, tenseur énergie-impulsion, identités de Ward, interpolation, masque affine

Concepts — modele, affine, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 42)

## Questions et réponses

**Quand un changement uniforme de longueur laisse les lois physiques intactes, comment établir une symétrie qui change l’échelle de point en point ?** Le manuscrit construit un champ scalaire dans le réseau initial et l’utilise pour annuler la trace du tenseur énergie-impulsion. Les charges de translation et de Lorentz sont conservées et les identités locales suivent.

**L’invariance d’échelle suffit-elle dans le manuscrit sans hypothèse sur les champs locaux ?** Le théorème suppose en particulier un spectre d’échelle discret de multiplicités finies, une réalisation locale compatible des champs et un courant de dilatation satisfaisant les identités de Ward. Dans cette classe il conclut à la symétrie conforme locale.

**Comment les valeurs aux pivots du cycle 9 déterminent-elles un masque affine ?** La valeur en zéro fixe sa constante. Chaque valeur en un vecteur de base fixe alors le coefficient correspondant. Cette interpolation ne contrôle pas ce que les circuits distinguent sur le quotient.

## En mots simples

Changer partout l’unité de longueur est une symétrie moins exigeante que la faire varier d’un point à l’autre tout en gardant les angles. Pour obtenir la seconde propriété, il faut corriger la quantité qui décrit le transport de l’énergie et de l’impulsion. La correction doit provenir d’un champ qui appartient déjà aux observables de la théorie. Le champ construit annule la trace du tenseur et conserve les charges initiales. Le résultat établit les relations locales entre les champs.

## Ce qui a débloqué

- **Familles** — construction, transformation
- **Sphère de départ** — physique mathématique
- **Transformation** — Construire le champ correcteur dans le réseau des observables à partir des ondes sur le vide et de leurs produits mixtes.
- **Sphère d’accueil** — analyse
- **Outil** — Reconstruire les produits puis établir l’affiliation des opérateurs au réseau initial. — ancrage : « Le texte identifie d’abord deux ondes sur le vide, construit les produits mixtes pour toute liste finie ordonnée, puis établit l’affiliation des opérateurs locaux au réseau initial. »
- **Hypothèse qui rend l’outil applicable** — Les champs locaux ont des réalisations compatibles, le spectre est discret avec multiplicités finies et le courant satisfait les identités requises. — ancrage : « Le théorème suppose en particulier un spectre d’échelle discret de multiplicités finies, une réalisation locale compatible des champs et un courant de dilatation satisfaisant les identités de Ward. »
- **Forme d’obstacle levé** — Il fallait réaliser le champ correcteur à l’intérieur même du réseau physique prescrit. — ancrage : « L’étape difficile est l’existence de \(L\) dans le réseau physique prescrit. »
- **Ce que l’outil ne donne pas** — Le résultat s’arrête aux identités locales.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Une théorie peut garder les mêmes lois quand on change uniformément l’unité de longueur. En quatre dimensions d’espace-temps, dans quelles conditions cette invariance s’étend-elle à des transformations qui préservent les angles et dont le facteur d’échelle varie d’un point à l’autre ? L’unique prépublication M1 construit, dans la théorie initiale, le champ local qui rend possible cette extension. La conclusion porte sur les identités locales entre courants et champs observables. L’intégration de ces identités en une action globale sur tout le réseau d’algèbres reste une question distincte. [M1, p. 3–4, théorème 1.1] · [Manuscrit original, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/main.pdf)

Le théorème concerne toute théorie unitaire de la classe définie par l’hypothèse 2.1. L’énergie est positive et le vide est invariant sous Poincaré et les dilatations continues. Les dimensions d’échelle sont bornées inférieurement, en nombre fini dans tout intervalle borné, et chacune a une multiplicité finie. Chaque champ initial a des composantes dans un nombre fini de dimensions. Les champs et leurs adjoints ont des réalisations compatibles dans un réseau fixé d’algèbres d’opérateurs bornés qui respecte la causalité. Un tenseur énergie-impulsion et un courant local de dilatation réalisent les identités de Ward requises. La donnée est une théorie sur l’espace-temps continu. La finitude du support de chaque champ laisse possible toute longueur finie de produit. [M1, p. 7–9, hypothèse 2.1]

Plus précisément, il existe un champ scalaire physique hermitien \(L\) de dimension deux. Pour les composantes de dimensions quatre et trois du tenseur \(T^{(4)}\) et du champ de viriel \(V^{(3)}\), la trace de \(T^{(4)}\) est \(\partial^\mu V_\mu^{(3)}=\Box L\). Avec la métrique de Minkowski \(\eta\) et l’opérateur d’onde \(\Box=\partial^\mu\partial_\mu\), le tenseur corrigé est

$$
t_{\mu\nu}=T_{\mu\nu}^{(4)}+\tfrac13(\partial_\mu\partial_\nu-\eta_{\mu\nu}\Box)L.
$$

Il est symétrique, conservé, de trace nulle et garde les charges de translation et de Lorentz de départ. **Contrôle du coefficient.** La contraction du terme ajouté vaut \((1-4)\Box L/3=-\Box L\), ce qui annule exactement la trace. L’étape difficile est l’existence de \(L\) dans le réseau physique prescrit. Le texte identifie d’abord deux ondes sur le vide, construit les produits mixtes pour toute liste finie ordonnée, puis établit l’affiliation des opérateurs locaux au réseau initial. [M1, p. 4, équation (1.2) · p. 88, théorème 7.11 · p. 89, théorème 8.1 · p. 101, proposition 8.8]

## Quel calcul retrouve-t-on chez les agents ?

**Dans M1.** Pour séparer les termes d’un produit court, les auteurs évaluent plusieurs combinaisons connues des mêmes inconnues. Avec \(q\leq4\) polarisations indépendantes génériques, il y a \(2^q\) termes, indexés par les sous-ensembles des \(q\) positions. Même quand les paramètres de mesure sont contraints au cône de lumière futur et choisis arbitrairement petits, on peut sélectionner des évaluations dont la matrice est inversible. La preuve établit l’indépendance des monômes sans carré sur une portion du cône, puis la persistance du déterminant non nul après remise à l’échelle des colonnes. L’inversion est locale en position, à échelle positive fixée. [M1, p. 75–76, lemme 7.2 et proposition 7.3]

**Dans CYC-0009.** Pour une table de \(2^n\) bits, les agents veulent isoler ce qui subsiste lorsqu’on ajoute un masque affine. Ils lisent la table \(t\) aux \(n+1\) adresses \(0,e_1,\ldots,e_n\), où \(e_i\) contient un seul bit égal à 1. Si ces valeurs sont \(p_0,p_1,\ldots,p_n\), l’unique fonction affine qui les reproduit vaut \(h(x)=p_0+\sum_i(p_i+p_0)x_i\), calculée modulo deux. Aux autres adresses, les valeurs de \(t+h\) constituent le « syndrome », la partie qui reste identique après tout masquage affine. [Démonstration du quotient](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0009.md) · [Rapport CYC-0009](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009.md)

**Inférence de transfert.** La même question de rang décide si les mesures distinguent les coefficients inconnus. Pour le cycle, prenons les colonnes \(1,x_1,\ldots,x_n\) et les lignes données par les pivots. Ajouter la ligne de l’origine à chacune des autres donne la matrice identité sur \(\mathbf F_2\). Cette opération certifie la récupération du masque pour tout \(n\). Elle traduit le mécanisme d’interpolation du lemme 7.2 dans l’arithmétique du cycle. La preuve géométrique sur le cône ne se transporte pas au cube binaire. Le calcul du rang n’indique pas combien de fonctions de petit circuit partagent chaque syndrome, quantité qui gouverne l’avantage statistique des tests.

**Essai fini.** Pour trois bits d’entrée, \(t(x)=x_1x_2\) vaut zéro aux quatre pivots. Aux adresses de supports \(\{1,2\},\{1,3\},\{2,3\},\{1,2,3\}\), son syndrome est \((1,0,0,1)\). Une énumération locale des 256 tables a donné 256 couples distincts (pivots, syndrome). Chacun des 16 masques conserve le syndrome de chacune des tables, soit 4 096 comparaisons exactes.

**Verdict.** Le lemme 7.2 éclaire et permet de rejouer la justification des pivots du cycle 9. La borne de coût des circuits et la question asymptotique du cycle exigent leurs propres arguments.

**Portée de la lecture.** Lecture ciblée du texte paginé de M1, notamment des pages 1–9, 74–76, 88–89, 101, 103 et 105. Les images des pages PDF 4, 75 et 76 ont servi à vérifier le signe de la correction, le coefficient \(1/3\), la condition \(q\leq4\) et la dépendance de l’inverse en l’échelle. La contre-lecture a distingué l’action locale de son intégration globale, et l’interpolation exacte de l’estimation des fréquences. L’index de formalisation fourni ne répertorie pas ce manuscrit. Les contrôles de cette fiche sont ceux d’un seul lecteur, sans reproduction intégrale de la preuve analytique, compilation Lean ni audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui emploient chaque travail. [M1, p. 109–112](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/main.pdf>).

Le tableau retient 8 travaux décisifs. Le [relevé complet des 26 travaux](../../../laboratoire/02_LITERATURE/openai-math-282-symetrie-conforme-locale-travaux-anterieurs.md) indique chaque passage d’emploi.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Huzihiro Araki et László Zsidó, [*Extension of the structure theorem of Borchers and its application to half-sided modular inclusions*](<https://arxiv.org/abs/math/0412061v3>) | 2005 | M1, réf. [2], p. 14–15. Prolonger analytiquement les inclusions modulaires dans une bande. | à verser |
| Joseph J. Bisognano et Eyvind H. Wichmann, [*On the duality condition for quantum fields*](<https://doi.org/10.1063/1.522898>) | 1976 | M1, réf. [3], p. 13. Identifier l’action modulaire du coin avec les transformations de l’espace-temps. | à verser |
| Felix E. Browder, [*On the “edge of the wedge” theorem*](<https://doi.org/10.4153/CJM-1963-015-4>) | 1963 | M1, réf. [8], p. 72. Recoller les limites analytiques sur le bord commun avec contrôle uniforme. | à verser |
| H. Epstein et V. Glaser, [*The role of locality in perturbation theory*](<https://www.numdam.org/item/AIHPA_1973__19_3_211_0/>) | 1973 | M1, réf. [17], p. 37. Prolonger les distributions causales en contrôlant les termes portés par l’origine. | à verser |
| Daniele Guido, Roberto Longo et Hans-Werner Wiesbrock, [*Extensions of conformal nets and superselection structures*](<https://arxiv.org/abs/hep-th/9703129v2>) | 1998 | M1, réf. [22], p. 61. Intégrer les actions des trois sous-groupes au revêtement simplement connexe. | à verser |
| Gustavo Hoepfner et Luis F. Ragognette, [*A new microlocal analysis of hyperfunctions*](<https://arxiv.org/abs/2104.11047>) | 2021 | M1, réf. [24], p. 92–93. Localiser les hyperfonctions avec contrôle exponentiel de l’erreur. | à verser |
| Gerhard Mack, [*All unitary ray representations of the conformal group SU(2,2) with positive energy*](<https://doi.org/10.1007/BF01613145>) | 1977 | M1, réf. [31], p. 84. Contrôler les poids admissibles par positivité des états de basse énergie. | à verser |
| Arthur S. Wightman, [*Quantum field theory in terms of vacuum expectation values*](<https://doi.org/10.1103/PhysRev.101.860>) | 1956 | M1, réf. [40], p. 100. Reconstruire les champs à partir de leurs éléments de matrice dans le vide. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-282/README.md`](../../../fiches/openai-math-282/README.md)
