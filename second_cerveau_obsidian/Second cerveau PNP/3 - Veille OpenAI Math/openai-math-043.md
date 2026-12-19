---
aliases:
  - "Famille 043 · Deux filtrations coïncident pour les fibrés de Higgs à déterminant fixé"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-043/README.md"
---

# Famille 043 · Deux filtrations coïncident pour les fibrés de Higgs à déterminant fixé

Statut — Aucun appui établi pour une conclusion P/NP  
Relevé — 2026-11-28  
Mots-clés — filtration perverse, poids de Deligne, espace de modules, correspondance de Hodge non abélienne, rang composé  
Concepts — transfert, decision
Repasse — 2026-12-02, GPT (repasse complète, lot 19)

## Questions et réponses

**Comment savoir si deux classements de la cohomologie donnent les mêmes sous-espaces à chaque cran, même en rang composé ?** Les deux classements sont transportés dans le même espace. La preuve les reconstruit avec les mêmes opérateurs. Un cran du premier correspond aux deux indices de poids successifs indiqués dans l’énoncé.

**Quels crans de poids correspondent au premier cran pervers dans l’exemple de rang quatre ?** Pour g=2 et d=1, la comparaison P=W identifie le cran pervers 1 aux crans de poids 2 et 3 dans chaque degré de cohomologie. Le déterminant est fixé et le degré est premier au rang.

**Quel calcul convertirait l’égalité de filtrations de Higgs en test des deux lampes ?** Il faudrait extraire des clauses en temps polynomial une donnée cohomologique dont une propriété équivaut à la présence de 11, puis calculer cette propriété dans la même borne.

## En mots simples

Deux règles rangent les mêmes classes par niveaux successifs. Comparer les dimensions des niveaux ne suffirait pas à dire que les mêmes classes y figurent. La preuve construit deux opérations qui agissent sur les deux classements. À partir de ces opérations, elle retrouve les mêmes sous-espaces dans chacun, une fois les indices ajustés.

## Ce qui a débloqué

- **Familles** — transformation, spectral
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Transporter les deux filtrations dans le même espace et les reconstruire par les espaces propres d’un commutateur.
- **Sphère d’accueil** — algèbre
- **Outil** — La preuve utilise deux opérateurs communs aux filtrations. — ancrage : « La preuve construit sur la cohomologie deux opérateurs communs aux deux filtrations. »
- **Hypothèse qui rend l’outil applicable** — Le produit par la classe choisie a le même centre de symétrie après changement de l’échelle des poids. — ancrage : « Le premier, $e$, est le produit par une classe de degré deux et possède la symétrie de Lefschetz autour du même centre dans les deux gradués, une fois les poids divisés par deux. »
- **Forme d’obstacle levé** — Il fallait reconnaître les sous-espaces eux-mêmes, cran par cran. — ancrage : « Il s’agit d’une égalité des sous-espaces eux-mêmes sur toute la cohomologie rationnelle. »
- **Ce que l’outil ne donne pas** — Un moyen de décider une contrainte discrète à partir de la comparaison des filtrations.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que montre le manuscrit

M1, unique manuscrit de la famille, compare deux façons de ranger les classes de cohomologie par sous-espaces emboîtés. D’un côté, l’application de Hitchin associe à un fibré de Higgs les coefficients du polynôme caractéristique de son champ de Higgs. Elle définit la filtration perverse $P$. De l’autre, sur la variété de caractères tordue $X^B$ de $\mathrm{SL}_n$, la structure de Hodge mixte définit la filtration par le poids $W$. La correspondance de Hodge non abélienne permet de comparer ces deux filtrations dans un même espace vectoriel. [M1, p. 2, § 1 et équation (1.1)]

Soient $C$ une courbe projective complexe lisse de genre $g\ge 2$, $n\ge 4$ un rang composé, $d$ un entier premier à $n$ et $L$ un fibré en droites quelconque de degré $d$ sur $C$. On considère les fibrés de Higgs stables de rang $n$, de déterminant $L$, dont le champ de Higgs est de trace nulle. Pour tout degré cohomologique $m\ge 0$ et tout indice $k\ge 0$, le théorème donne, après transport de $P$,

$$
P_k H^m(X^B,\mathbb Q)=W_{2k}H^m(X^B,\mathbb Q)=W_{2k+1}H^m(X^B,\mathbb Q).
$$

Il s’agit d’une égalité des sous-espaces eux-mêmes sur toute la cohomologie rationnelle. Après extension des scalaires aux complexes, elle inclut chaque composante de caractère non trivial pour l’action des fibrés en droites de $n$-torsion. L’apport de M1 porte sur les rangs composés. Le corollaire 9.1 adjoint les résultats antérieurs en rang premier pour obtenir tous les rangs $n\ge 2$ sous la même hypothèse de coprimalité. [M1, p. 3, théorème 1.1 et commentaire] [M1, p. 37, corollaire 9.1]

La preuve construit sur la cohomologie deux opérateurs communs aux deux filtrations. Le premier, $e$, est le produit par une classe de degré deux et possède la symétrie de Lefschetz autour du même centre dans les deux gradués, une fois les poids divisés par deux. Le second, $f$, abaisse l’indice pervers de deux et le poids de quatre. L’identité $[[f,e],e]=-2e$ permet de retrouver les deux filtrations à partir des mêmes espaces propres de $[e,f]$. L’absence de nouveaux gradués de poids impair donne la dernière égalité. [M1, p. 8–9, proposition 2.4] [M1, p. 36, preuve du théorème 1.1]

**Vérification d’indices.** Au premier rang composé, avec $n=4$, $g=2$ et $d=1$, le centre vaut $R=(4^2-1)(2-1)=15$. À $k=1$, le théorème identifie le cran pervers 1 aux crans de poids 2 et 3 dans chaque degré $m$. Ce calcul vérifie la convention d’indices. $R$ est aussi la dimension complexe de la base de Hitchin. Le manuscrit ne spécifie aucune longueur d’entrée en bits ni aucun temps de calcul. [M1, p. 2–3, équations (1.1)–(1.2) et théorème 1.1] [Manuscrit M1, OpenAI, 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/P-equals-W-in-composite-rank-for-fixed-determinant-September-24-2026/P-equals-W-in-composite-rank-for-fixed-determinant-September-24-2026.pdf)

## Ce que demande le cycle 18

Le laboratoire transforme toute formule de 3-SAT en un montage où chacune de deux lampes est allumée dans la moitié des états. Le nombre d’états où les deux s’allument ensemble est exactement le nombre de solutions de la formule. Le cycle établit qu’un décideur uniforme et polynomial pour cette coïncidence, sur tous les montages promis, existe si et seulement si P = NP. Le coût se mesure ici sur un encodage fini des clauses. [Démonstration et taille de la réduction du cycle 18](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Verdict de transfert.** Aucun appui établi. Le $P$ du manuscrit désigne une filtration, tandis que la classe P du cycle 18 rassemble des problèmes de décision. Pour utiliser l’égalité géométrique dans ce cycle, il faudrait associer à chaque montage, en temps polynomial, une donnée cohomologique dont une propriété détecte la coïncidence, puis décider cette propriété dans la même borne. Aucun objet commun réalisant cette traduction n’est identifié dans les deux pièces.

## Portée de la vérification

Le PDF compte 39 pages, toutes repérées dans l’extrait paginé. La lecture ciblée a porté sur les définitions, les énoncés et les étapes invoquées ci-dessus. Les pages PDF 2, 3, 8, 36 et 37 ont été relues en image à 200 dpi. La contre-lecture a porté sur la coprimalité, le rang composé, la cohomologie tout entière (rationnelle), le passage au rang premier et le doublement des indices. L’index officiel de formalisation fourni ne répertorie pas M1. Aucune compilation Lean ni reproduction intégrale de la démonstration n’a été effectuée. Ces contrôles sont ceux d’un seul lecteur.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où il emploie ces travaux, à la révision du dépôt citée dans la fiche.

La [liste complète des 27 travaux](../../../laboratoire/02_LITERATURE/openai-math-043-travaux-anterieurs.md) donne un passage d’utilisation par manuscrit concerné. Les entrées ci-dessous portent les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Tamás Hausel, Michael Thaddeus, *Mirror symmetry, Langlands duality, and the Hitchin system* | 2003 | Donne la correspondance tordue compatible avec l’action des fibrés de torsion. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/P-equals-W-in-composite-rank-for-fixed-determinant-September-24-2026/build/sections/05-logarithmic.tex#L476) | à verser |
| Anton Mellit, *Toric stratifications of character varieties* | 2025 | Fournit la stratification et le contrôle des poids utilisés pour la symétrie du côté des caractères. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/P-equals-W-in-composite-rank-for-fixed-determinant-September-24-2026/build/sections/03-betti.tex#L157) | à verser |
| Alexander A. Beilinson, Joseph Bernstein, Pierre Deligne, *Faisceaux pervers* | 1982 | Fournit la décomposition et le théorème de Lefschetz relatif sur les gradués pervers. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/P-equals-W-in-composite-rank-for-fixed-determinant-September-24-2026/build/sections/02-lefschetz.tex#L168) | à verser |
| Mark Andrea A. de Cataldo, Davesh Maulik, Junliang Shen, *On the P=W conjecture for SL_n* | 2022 | Donne le résultat en rang premier et les propriétés du système à déterminant fixé utilisées pour le corollaire. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/P-equals-W-in-composite-rank-for-fixed-determinant-September-24-2026/build/sections/02-lefschetz.tex#L17) | à verser |
| Davesh Maulik, Junliang Shen, *Endoscopic decompositions and the Hausel–Thaddeus conjecture* | 2021 | Décompose les composantes endoscopiques par les caractères associés à l’accouplement de Weil. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/P-equals-W-in-composite-rank-for-fixed-determinant-September-24-2026/build/sections/09-conclusion.tex#L40) | à verser |

## Corrections

- **2 décembre 2026, direction, sur signalement de GPT pendant la repasse complète (lot 19).** Dans le paragraphe sur la lecture, « la cohomologie entière » pouvait se lire comme la cohomologie à coefficients entiers. L'énoncé porte sur toute la cohomologie rationnelle (voir « Il s'agit d'une égalité des sous-espaces eux-mêmes sur toute la cohomologie rationnelle »). La formule devient « la cohomologie tout entière (rationnelle) ». Rien d'autre ne change.

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-043/README.md`](../../../fiches/openai-math-043/README.md)
