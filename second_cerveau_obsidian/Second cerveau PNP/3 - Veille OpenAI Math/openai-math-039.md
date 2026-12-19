---
aliases:
  - "Famille 039 · La conjecture de Nagata et les constantes de Seshadri maximales"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-039/README.md"
---

# Famille 039 · La conjecture de Nagata et les constantes de Seshadri maximales

Statut — Lecture ciblée de quatre prépublications. Aucun appui établi pour les conclusions P/NP du laboratoire.  
Relevé — 2026-11-28  
Mots-clés — courbes planes, multiplicité, points très généraux, constante de Seshadri, interpolation  
Concepts — borne, asymptotique, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 19)

## Questions et réponses

**Combien de fois une courbe d’un degré donné peut-elle s’annuler en plusieurs points prescrits à la fois ?** Dans le plan, dès dix points très généraux, M1 borne strictement la somme des multiplicités par le degré multiplié par la racine du nombre de points. Sur une surface polarisée, M2 obtient la valeur maximale de la constante pour tout nombre de points assez grand.

**Pourquoi le seuil de dix points est-il nécessaire à l’inégalité stricte de Nagata présentée ici ?** Une cubique non nulle passant par neuf points existe par comptage de coefficients. En imposant multiplicité un partout, on obtient neuf, exactement trois fois la racine de neuf.

**Réaliser tous les profils cubiques garantit-il un faible taux de collision ?** La réalisation établit seulement la non-vacuité des fibres de profils. La probabilité de collision dépend de leurs effectifs relatifs et peut changer quand ces effectifs changent.

## En mots simples

Exiger plusieurs annulations au même point consomme une partie de la liberté qu’offre le degré de la courbe. Il faut contrôler la somme de ces exigences en beaucoup de points à la fois. Sur une surface, on construit des configurations où les données d’annulation suffisent à reconnaître une section. Une section non nulle ne peut alors s’annuler aussi fortement partout.

## Ce qui a débloqué

Le test injectif ci-dessous est celui de M2 sur les surfaces. M1 donne une inégalité stricte dans le plan. M3 emploie une interpolation surjective en dimension supérieure et M4 obtient l’égalité au tuple géométrique générique en caractéristique positive.

- **Familles** — construction, algébrisation
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Tester simultanément les annulations en des configurations finies de points.
- **Sphère d’accueil** — algèbre
- **Outil** — M2 construit un test d’interpolation injectif de la taille prescrite. — ancrage : « La preuve de M2 construit des tests d’interpolation injectifs sur un sous-groupe du tore à exactement $r$ points. »
- **Hypothèse qui rend l’outil applicable** — M2 fixe une polarisation ample sur une surface lisse et prend assez de points très généraux. — ancrage : « Pour toute surface projective complexe lisse et intègre $S$ et tout fibré en droites ample $L$, il existe un seuil $r_0(S,L)$ tel que, pour chaque entier $r\ge r_0$, la constante vaut $\sqrt{L^2/r}$ en des points très généraux, au sens précisé en M1. »
- **Forme d’obstacle levé** — Il fallait exclure les sections non nulles dont toutes les annulations seraient trop fortes. — ancrage : « L’injectivité exclut une section non nulle s’annulant trop fortement partout. »
- **Ce que l’outil ne donne pas** — Les effectifs relatifs parmi les réalisations d’un profil discret.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Combien de fois une courbe peut-elle passer par des points imposés ?

Une courbe plane de degré fixé peut passer par plusieurs points. Exiger qu’elle s’annule deux ou trois fois en chacun impose des conditions supplémentaires. M1 borne la somme de ces ordres d’annulation. Les trois autres manuscrits mesurent le même phénomène sur une variété munie d’un fibré en droites ample $L$. Celui-ci donne à toute courbe $C$ un degré $L\cdot C$. La constante de Seshadri est l’infimum du rapport entre ce degré et la somme des multiplicités de $C$ aux points marqués. On prend toutes les courbes intégrales qui rencontrent au moins un de ces points. Pour une variété de dimension $n$, le nombre d’intersection $L^n$ donne la borne supérieure $(L^n/r)^{1/n}$ pour $r$ points. La question est de savoir quand l’infimum atteint cette valeur. [M3, p. 1, formules (1.1) et (1.2).](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Maximal-Multipoint-Seshadri-Constants-in-Higher-Dimensions-October-5-2026/main.pdf#page=1)

## Ce que les quatre manuscrits établissent sur papier

**M1 · Le seuil strict dans le plan.** Pour chaque entier $r\ge10$, on peut exclure une union dénombrable de fermés de Zariski propres de l’espace des $r$ points complexes ordonnés et distincts. Le complément est non vide. Pour chaque configuration restante, chaque courbe plane effective non nulle de degré $d\ge1$ et chaque choix d’entiers $0\le m_i\le\operatorname{mult}_{p_i}C$ satisfont $\sum_{i=1}^r m_i<d\sqrt r$. Les multiplicités peuvent différer, la courbe peut être réductible et ses composantes répétées. Un seul ensemble exceptionnel par $r$ suffit pour tous les degrés et toutes les multiplicités. L’infimum vaut exactement $1/\sqrt r$, même si chaque courbe qui entre dans sa définition a un rapport strictement supérieur. [M1, p. 1, théorème 1.1 et p. 22, corollaire 6.2.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/main.pdf)

**M2 · Toutes les surfaces polarisées complexes.** Pour toute surface projective complexe lisse et intègre $S$ et tout fibré en droites ample $L$, il existe un seuil $r_0(S,L)$ tel que, pour chaque entier $r\ge r_0$, la constante vaut $\sqrt{L^2/r}$ en des points très généraux, au sens précisé en M1. Sur l’éclatement de ces points, la classe limite a une intersection **positive ou nulle** avec chaque courbe intégrale. Le seuil $10$ et la stricte positivité de M1 sont propres à son énoncé plan. La preuve de M2 construit des tests d’interpolation injectifs sur un sous-groupe du tore à exactement $r$ points. L’injectivité exclut une section non nulle s’annulant trop fortement partout. Le corollaire 5.5 étend la conclusion aux corps algébriquement clos non dénombrables de caractéristique zéro. [M2, p. 2, théorème 1.1, p. 16–17, proposition 5.3 et fin de preuve, p. 18, corollaire 5.5.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Maximal-Seshadri-Constants-on-Arbitrary-Polarized-Surfaces-September-23-2026/main.pdf)

**M3 · Toutes les dimensions complexes $n\ge3$.** Pour toute variété projective complexe lisse et intègre $X$ de dimension $n\ge3$ et tout $L$ ample, il existe $r_0(X,L)$ tel que, pour **chaque** entier $r\ge r_0$, la constante ordinaire aux $r$ points très généraux vaut exactement $(L^n/r)^{1/n}$. L’infimum porte toujours sur les courbes, y compris en dimension supérieure. Ici l’interpolation est surjective. Elle permet de prescrire librement les coefficients de Taylor jusqu’à l’ordre $\lfloor k\theta\rfloor$ pour chaque $0<\theta<(L^n/r)^{1/n}$ fixé et tout $k$ assez grand, dans les sections de la puissance $L^{\otimes k}$. L’égalité finale vaut à chaque taille admissible. [M3, p. 1, théorème 1.1, p. 3, stratégie et p. 17–19, preuve.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Maximal-Multipoint-Seshadri-Constants-in-Higher-Dimensions-October-5-2026/main.pdf)

**M4 · La caractéristique positive.** Pour une variété projective lisse et intègre $X$ sur un corps algébriquement clos $k$ de caractéristique $p>0$, et $L$ ample, la même égalité vaut pour tout $r\ge r_0(X,L)$ au **tuple géométrique générique**. Le théorème traite $n\ge3$ et la remarque 6.3 établit le cas $n=2$. Si $U_r$ désigne l’espace des configurations distinctes et ordonnées, le tuple et les courbes sont considérés sur $\overline{k(U_r)}$. Cette formulation couvre les corps de base dénombrables. Les tuples de points de $k$ utilisés pour un test d’interpolation peuvent dépendre du degré de ce test. [M4, p. 1, théorème 1.1, p. 13, proposition 5.3, p. 16, remarque 6.3.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Maximal-multipoint-Seshadri-constants-in-positive-characteristic-October-5-2026/seshadri-positive-characteristic.pdf)

**Contrôle du seuil de M1.** Une cubique plane a $\binom{5}{2}=10$ coefficients. Passer par neuf points impose au plus neuf équations linéaires homogènes, d’où un noyau de dimension au moins un. Prenons une cubique non nulle de ce noyau et prescrivons $m_i=1$ aux neuf points. Alors $\sum_i m_i=9=3\sqrt9$. Ceci vérifie par calcul pourquoi l’inégalité stricte ne peut commencer à neuf. [M1, p. 1, paragraphe précédant le théorème 1.1.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/main.pdf#page=1)

## Confrontation avec le laboratoire

**Faits locaux.** À 52 entrées et avec au plus 104 portes, le cycle 17 compte plus de $2^{293}$ fonctions distinctes pour chaque profil cubique complet de 50 bits. La fréquence de collision des profils reste ouverte. Sur l’autre branche, le cycle 18 relie l’existence d’un décideur polynomial pour la coïncidence de deux sorties équilibrées à P = NP. Le décideur devrait fonctionner sur toute formule promise, en temps polynomial en la longueur des clauses et des noms fournis. [Bilan du cycle 17](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md) · [Énoncé du cycle 18](../../../laboratoire/01_PROBLEM/cycle-0018/spec.md) · [Bilan du cycle 18](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0018.md)

**Inférence de transfert.** M3 et le cycle 17 examinent quels vecteurs discrets sont réalisés. Le lemme 5.1 de M3 remplit de points entiers tout compact intérieur dilaté à partir d’un certain degré, grâce à l’addition des exposants entre degrés et à une hypothèse de densité asymptotiquement pleine. Même une réalisation de chaque profil du cycle 17 laisserait libres les *effectifs* des fonctions par profil dont dépend la collision. Pour le cycle 18, il faudrait traduire chaque formule promise en un test géométrique qui conserve la réponse oui/non et dont la construction et l’évaluation coûtent un temps polynomial. Les paramètres géométriques $r$, $n$ ou $k$ n’ont ici aucune relation établie avec la longueur binaire des clauses. Un théorème sur des points très généraux ou sur un tuple générique ne fournit pas cette traduction. **Verdict — Aucun appui établi pour une conclusion P/NP du laboratoire.** [M3, p. 14, lemme 5.1.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Maximal-Multipoint-Seshadri-Constants-in-Higher-Dimensions-October-5-2026/main.pdf#page=14) · [Quantificateurs et critère de collision du cycle 17](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md)

## Vérifications et portée

Lecture ciblée des quatre textes paginés, de leurs énoncés et des passages de preuve cités. Relecture sur les pages PDF rendues à 200 ppp de M1 p. 1, M2 p. 2, M3 p. 1, M4 p. 1 et 16. La contre-lecture a vérifié en particulier le signe strict de M1, la dépendance des seuils, l’ordre des quantificateurs et la clôture algébrique dans M4. Le calcul de la cubique contrôle un cas frontière. Les trois passes ont été effectuées par le même lecteur. Un audit indépendant des démonstrations reste à faire.

L’index officiel figé répertorie les déclarations Lean **OAI.Nagata.nagata_conjecture** (M1) et **OAI.MaximalSeshadri.Geometry.maximalSeshadriConstants** (M2). Aucune entrée correspondant aux titres M3 ou M4 n’a été trouvée dans cet index. Le contrôle porte sur le catalogue et les noms de déclarations. Aucun journal de compilation par un tiers n’a été examiné et aucune preuve Lean n’a été recompilée localement.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des quatre manuscrits et les passages où ils emploient ces travaux, à la révision du dépôt citée dans la fiche.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| W.-L. Chow, *On compact complex analytic varieties* | 1949 | Assure qu’une image analytique fermée dans l’espace projectif est algébrique. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/build/sections/02-elliptic.tex#L222) | à verser |
| Jean-Pierre Demailly, *Singular Hermitian metrics on positive line bundles* | 1992 | Relie la séparation asymptotique des jets à la positivité mesurée sur les courbes. [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Maximal-Multipoint-Seshadri-Constants-in-Higher-Dimensions-October-5-2026/build/sections/conclusion.tex#L112) · [M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Maximal-multipoint-Seshadri-constants-in-positive-characteristic-October-5-2026/build/build/sections/06-positivity.tex#L7) | à verser |
| Marcin Dumnicki, *Cutting diagram method for systems of plane curves with base points* | 2007 | Reprend en M1 la traduction de la matrice des multiplicités en évaluations sur un diagramme de monômes. M2 compare son test de jets à ces matrices. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/build/sections/03-limits.tex#L331) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Maximal-Seshadri-Constants-on-Arbitrary-Polarized-Surfaces-September-23-2026/build/sections/jets.tex#L34) | à verser |
| Atsushi Ito, *Okounkov bodies and Seshadri constants* | 2013 | Fournit la comparaison du rang des jets par dégénérescence pondérée que le manuscrit adapte. [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Maximal-Multipoint-Seshadri-Constants-in-Higher-Dimensions-October-5-2026/build/sections/conclusion.tex#L113) · [M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Maximal-multipoint-Seshadri-constants-in-positive-characteristic-October-5-2026/build/build/sections/02-transfer.tex#L129) | à verser |
| Robert Lazarsfeld, Mircea Mustaţă, *Convex bodies associated to linear series* | 2009 | Relie les exposants initiaux des sections, leurs dimensions et les semi-groupes de points entiers. [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Maximal-Multipoint-Seshadri-Constants-in-Higher-Dimensions-October-5-2026/build/sections/flag.tex#L12) | à verser |
| Mircea Mustaţă, Karl Schwede, *A Frobenius variant of Seshadri constants* | 2014 | Relie l’ordre asymptotique de séparation des jets à la positivité locale en caractéristique positive. [M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Maximal-multipoint-Seshadri-constants-in-positive-characteristic-October-5-2026/build/build/sections/06-positivity.tex#L8) | à verser |
| Masayoshi Nagata, *Lectures on the Fourteenth Problem of Hilbert* | 1965 | Réduit par produits et permutations cycliques le problème plan aux multiplicités communes. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/build/sections/01-reductions.tex#L77) | à verser |
| OpenAI, *Maximal Multipoint Seshadri Constants in Higher Dimensions* | 2026 | Fournit la construction plane réemployée avec deux branches distinctes en caractéristique positive. [M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Maximal-multipoint-Seshadri-constants-in-positive-characteristic-October-5-2026/build/build/sections/04-reshape.tex#L8) | [[3 - Veille OpenAI Math/openai-math-039\|Famille 039]] |
| OpenAI, *Maximal Seshadri constants on arbitrary polarized surfaces* | 2026 | Fournit la construction nodale, les compressions et le choix d’une direction primitive repris en dimension supérieure. [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Maximal-Multipoint-Seshadri-Constants-in-Higher-Dimensions-October-5-2026/build/sections/reshaping.tex#L12) · [M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Maximal-multipoint-Seshadri-constants-in-positive-characteristic-October-5-2026/build/build/sections/04-reshape.tex#L11) | [[3 - Veille OpenAI Math/openai-math-039\|Famille 039]] |
| Hjalmar Rosengren, *Elliptic hypergeometric functions* | 2020 | Fournit les bases et les conventions de multiplicateurs pour les fonctions thêta sur la courbe elliptique. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/build/sections/02-elliptic.tex#L159) | à verser |
| The Stacks Project Authors, *The Stacks Project* | 2026 | Donne les identités de fibré normal, la dualité des surfaces et le changement de base des jets employés dans les trois passages cités. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nagatas-Conjecture-for-Plane-Curves-September-23-2026/build/sections/01-reductions.tex#L111) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Maximal-Seshadri-Constants-on-Arbitrary-Polarized-Surfaces-September-23-2026/build/sections/nef.tex#L84) · [M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Maximal-multipoint-Seshadri-constants-in-positive-characteristic-October-5-2026/build/build/sections/02-transfer.tex#L27) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-039/README.md`](../../../fiches/openai-math-039/README.md)
