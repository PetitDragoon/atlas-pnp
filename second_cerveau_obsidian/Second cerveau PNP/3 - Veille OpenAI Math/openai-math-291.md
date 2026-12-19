---
aliases:
  - "Famille 291 · Quand partager une trace en deux permet-il de compter une coïncidence ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-291/README.md"
---

# Famille 291 · Quand partager une trace en deux permet-il de compter une coïncidence ?

Statut — Appui de lecture pour le contrôle des marges du cycle 18. La décision de coïncidence reste ouverte.  
Relevé — 2026-11-28  
Mots-clés — algèbres de Jiang–Su, comparaison de Cuntz, dimension nucléaire, propriété Gamma, indépendance, lampes équilibrées  
Concepts — uniforme, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 43)

## Questions et réponses

**Comment partager une moyenne en deux en gardant exactement la moitié de la contribution de chaque observation ?** M4 trouve une même projection qui partage la trace de chaque coefficient pour toutes les traces limites désignées. Il suppose notamment le rang réel zéro de l’ultrapuissance traciale de la complétion.

**Sous quelles hypothèses la dimension nucléaire finie équivaut-elle à la stabilité de Jiang–Su dans le cas non simple ?** Le résultat porte sur les C*-algèbres nucléaires séparables sans sous-quotient d’idéal élémentaire non nul.

**Partager les marges de deux lampes en moitiés détermine-t-il leur coïncidence au cycle 18 ?** Le partage contrôle chaque moyenne sous les coefficients effectivement testés. La coïncidence dépend d’une moyenne conjointe que les seules marges ne fixent pas.

## En mots simples

On peut partager une masse en deux parts égales et pourtant concentrer toute une observation dans la première part. Pour tester le partage, il faut peser les deux parts à l’aide de cette observation. Ici, une seule découpe divise par deux le poids de chaque observation admise. La garantie dépend donc des observations que l’on a le droit de tester.

## Ce qui a débloqué

- **Familles** — décomposition, construction
- **Sphère de départ** — analyse
- **Transformation** — Dans M4, passer du partage de la masse totale au partage simultané des traces pondérées par un coefficient.
- **Sphère d’accueil** — analyse
- **Outil** — Moyennes suivies de compressions en blocs qui contrôlent les coefficients et les commutateurs. — ancrage : « Les compressions en blocs conservent les traces avec coefficient et les estimations de commutateurs. »
- **Hypothèse qui rend l’outil applicable** — Le rang réel de l’ultrapuissance traciale est nul pour la norme quotient, dans le cadre unitaire, simple et nucléaire de M4. — ancrage : « Pour tout ultrafiltre libre $\omega$ sur les entiers, si l’ultrapuissance traciale $B^\omega$ a rang réel zéro pour sa norme quotient, il existe une projection $p$ dans $B^\omega$ qui commute avec $B$ et vérifie $\lambda(px)=\lambda(x)/2$ pour **tout** $x\in B$ et toute trace limite désignée $\lambda\in\Lambda_\omega$. »
- **Forme d’obstacle levé** — Il fallait partager la moyenne tout en suivant une seconde observation. — ancrage : « L’opération qui touche le laboratoire consiste à partager cette moyenne en deux tout en contrôlant ce que devient une seconde observation. »
- **Ce que l’outil ne donne pas** — Dans le modèle fini, la projection et la seconde indicatrice sont prescrites. L’équilibre sur les entrées ne détermine pas leur coïncidence.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontrent les quatre manuscrits

Les quatre textes étudient la régularité d’algèbres d’opérateurs. Une algèbre $A$ absorbe celle de Jiang–Su, notée $\mathcal Z$, si $A$ est isomorphe à son produit tensoriel avec $\mathcal Z$. Les articles donnent des conditions de comparaison, d’approximation et de symétrie qui conduisent à cette propriété. Une trace joue ici le rôle d’une moyenne. L’opération qui touche le laboratoire consiste à partager cette moyenne en deux tout en contrôlant ce que devient une seconde observation.

**M1 — Conservation des symétries.** Soit $A$ une C*-algèbre complexe simple, séparable, unitaire, nucléaire, stablement finie, de dimension infinie et absorbant déjà $\mathcal Z$. Pour tout groupe discret dénombrable moyennable et toute action $\alpha$ sur $A$, cette action est conjuguée à cocycle près à $\alpha\otimes\mathrm{id}_{\mathcal Z}$. Un isomorphisme transporte donc les deux actions l’une sur l’autre après correction par une famille cohérente d’unitaires. Le groupe peut déplacer les traces. Un lemme de la preuve précise quand on peut multiplier les moyennes. Si des sous-algèbres unitaires commutent deux à deux et engendrent l’algèbre, toute trace **extrémale** sur celle-ci transforme le produit d’éléments pris dans des sous-algèbres d’indices distincts en produit de leurs traces. L’extrémalité intervient dans la preuve pour rendre scalaire la densité qui relie les deux moyennes. [M1, p. 1, théorème 1.1 et p. 4–5, lemme 3.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Equivariant-Jiang-Su-Stability-for-Amenable-Actions-in-the-Unital-Stably-Finite-Case-October-5-2026/paper.pdf)

**M2 — De la comparaison à l’absorption.** Pour toute C*-algèbre complexe séparable, simple, nucléaire et non élémentaire, la comparaison stricte suivante implique l’absorption de $\mathcal Z$, même sans unité. Soient $x,y$ des classes du semi-groupe de Cuntz, qui ordonne des opérateurs positifs après stabilisation. La propriété demandée est que $x\le y$ dès que, pour **toute** fonctionnelle de dimension $\varphi$ de ce semi-groupe, $\varphi(x)\le\varphi(y)$, avec inégalité stricte chaque fois que $0<\varphi(y)<\infty$. Le qualificatif « stricte » porte ainsi sur les valeurs positives finies de la cible. [M2, p. 1, équation (1.1) et théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Cuntz-comparison-and-Jiang-Su-absorption-September-23-2026/paper.pdf)

**M3 — Nombre de morceaux d’approximation.** Pour toute C*-algèbre complexe séparable nucléaire dont aucun sous-quotient d’idéaux n’est une algèbre non nulle d’opérateurs compacts, trois propriétés sont équivalentes : avoir une dimension nucléaire finie, absorber $\mathcal Z$, avoir une dimension nucléaire au plus un. Cette dernière borne autorise deux morceaux préservant l’orthogonalité dans les applications de retour d’une approximation de dimension finie. La taille des matrices intermédiaires demeure libre. L’exclusion des sous-quotients est substantielle : une algèbre de matrices a dimension nucléaire zéro et n’absorbe pas $\mathcal Z$. [M3, p. 1, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nuclear-dimension-and-Jiang-Su-stability-without-elementary-subquotients-September-23-2026/paper.pdf)

**M4 — Partager aussi la moyenne d’un coefficient.** Soit $A$ unitaire, séparable, simple, de dimension infinie, nucléaire, stablement finie et admettant au moins un état tracial. Soit $B$ sa complétion pour la 2-norme tracialement uniforme, sur les suites bornées. Pour tout ultrafiltre libre $\omega$ sur les entiers, si l’ultrapuissance traciale $B^\omega$ a rang réel zéro pour sa norme quotient, il existe une projection $p$ dans $B^\omega$ qui commute avec $B$ et vérifie $\lambda(px)=\lambda(x)/2$ pour **tout** $x\in B$ et toute trace limite désignée $\lambda\in\Lambda_\omega$. La même projection convient simultanément à tous ces choix. On en déduit la propriété Gamma uniforme de $A$. Le choix $x=1$ donne une moitié de la masse totale. Le choix d’un autre $x$ teste ce qui arrive à ce coefficient dans la moitié retenue. [M4, p. 3, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tracial-projection-methods-and-uniform-property-Gamma-September-23-2026/paper.pdf)

Dans la voie par le rang réel zéro, les auteurs choisissent les applications de moyenne avant de fixer la projection à partager. Les compressions en blocs conservent les traces avec coefficient et les estimations de commutateurs. On peut alors prélever des sous-projections dans les blocs, les assembler orthogonalement et passer à une projection dans l’ultrapuissance. [M4, p. 5, construction par blocs et passage à la limite](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tracial-projection-methods-and-uniform-property-Gamma-September-23-2026/paper.pdf#page=5)

## L’épreuve des deux lampes

**Fait du laboratoire.** Dans CYC-0018, $F$ est une 3-CNF sur $n$ variables déclarées. Chacun de ses $N=2^n$ réglages $z$ a deux prolongements complets dans le montage, un par valeur de la lampe $U$. Si $F(z)$ est vraie, $V$ copie $U$. Sinon, $V$ l’inverse. Les deux lampes sont individuellement équilibrées et le nombre de doubles allumages est exactement le nombre de solutions de $F$. La réduction a une taille polynomiale en la longueur des clauses et de la liste de variables. [Démonstration du cycle 18](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Traduction et test.** Prenons pour $\lambda$ la moyenne uniforme des $2N$ modèles et pour $p$ l’indicatrice de $U=1$. Pour toute fonction $h$ du seul réglage source $z$, le couplage des deux prolongements donne exactement

$$
\lambda(ph)=\frac{1}{2N}\sum_z h(z)=\frac{\lambda(h)}2.
$$

La même égalité vaut avec l’indicatrice de $V=1$ à la place de $p$, puisque $V$ prend chaque valeur une fois sur chaque paire. La forme de M4 donne ainsi un contrôle du décompte plus fin que le seul total : chaque lampe reste équilibrée après restriction à n’importe quel sous-ensemble de réglages sources. La bijection du laboratoire suffit à le vérifier. En revanche, si le **coefficient** est l’indicatrice $q$ de l’autre lampe $V=1$, il dépend aussi de $U$. Alors $\lambda(pq)=\#\mathrm{SAT}(F)/(2N)$. Le tableau montre le calcul par énumération des deux prolongements des huit réglages.

| Clauses unitaires de $F$ | Effectifs de 00, 01, 10, 11 | Moyenne $\lambda(pq)$ | $\lambda(q)/2$ |
|---|---|---:|---:|
| $a,b,c,a$ | 1, 7, 7, 1 | 1/16 | 1/4 |
| $a,b,c,\neg a$ | 0, 8, 8, 0 | 0 | 1/4 |

Dans les deux cas, les indicatrices commutent mais la trace uniforme est un mélange d’évaluations en plusieurs points de l’algèbre des sorties. L’hypothèse d’extrémalité de M1 échoue sur cette algèbre. M4 construit pour sa part une projection nouvelle dans une ultrapuissance, tandis que le cycle impose les deux lampes dans une formule déjà écrite. Aucun des énoncés cités ne fournit le nombre de modèles portant ces deux indicatrices prescrites. [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Témoins du laboratoire]]

**Verdict.** Le partage de trace avec coefficient éclaire et vérifie l’équilibre conditionnel des lampes sur les réglages sources du cycle 18. Son application à la coïncidence demanderait précisément le contrôle conjoint que la promesse laisse indéterminé.

**Contrôles et portée.** Lecture ciblée des textes paginés, avec relecture sur les images originales de M1 p. 1 et 4, M2 p. 1, M3 p. 1 et M4 p. 3. La contre-lecture a porté sur l’extrémalité, les cibles de valeur infinie, l’exclusion des sous-quotients et le domaine du coefficient. Les deux lignes du tableau ont été recalculées sur 16 états chacune. L’index public de la révision figée répertorie pour la propriété Gamma la déclaration Lean OAI.ComparatorModel.CurrentMain.main dans OAI/Analysis/TracialSplitting/Challenge.lean. Ce repérage ne donne ni un journal de compilation ni une reproduction locale. La lecture ciblée et la contre-lecture ont été faites par le même lecteur. Un audit indépendant des démonstrations reste à faire. [Index de formalisation, révision 3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Equivariant-Jiang-Su-Stability-for-Amenable-Actions-in-the-Unital-Stably-Finite-Case-October-5-2026/paper.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Cuntz-comparison-and-Jiang-Su-absorption-September-23-2026/paper.pdf), [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nuclear-dimension-and-Jiang-Su-stability-without-elementary-subquotients-September-23-2026/paper.pdf), [M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tracial-projection-methods-and-uniform-property-Gamma-September-23-2026/paper.pdf) et les passages où la démonstration emploie ces travaux. Les numéros de page renvoient au manuscrit citant.

Le [relevé complet des 49 travaux](../../../laboratoire/02_LITERATURE/openai-math-291-travaux-anterieurs.md) détaille les apports à chaque étape.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| G. Szabó et L. Wouters, [*Equivariant property Gamma and the tracial local-to-global principle for C∗-dynamics*](<https://arxiv.org/abs/2301.12846>) | 2025 | [M1, réf. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Equivariant-Jiang-Su-Stability-for-Amenable-Actions-in-the-Unital-Stably-Finite-Case-October-5-2026/paper.pdf#page=3) — Passage de la propriété Gamma équivariante à l’absorption équivariante, p. 3. | à verser |
| George A. Elliott, Leonel Robert, Luis Santiago, [*The cone of lower semicontinuous traces on a C∗-algebra*](<https://arxiv.org/abs/0805.3122>) | 2011 | [M2, réf. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Cuntz-comparison-and-Jiang-Su-absorption-September-23-2026/paper.pdf#page=9) — Correspondance traces-fonctionnelles et critère de comparaison, p. 9–10. [M3, réf. ERS](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nuclear-dimension-and-Jiang-Su-stability-without-elementary-subquotients-September-23-2026/paper.pdf#page=7) — Critère de comparaison par les rangs et représentation des fonctionnelles par les quasitraces, p. 7–8. [M4, réf. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tracial-projection-methods-and-uniform-property-Gamma-September-23-2026/paper.pdf#page=23) — Fonctionnelle sur le semi-groupe associée à une trace, p. 23. | à verser |
| James Gabe, [*A new proof of Kirchberg’s O2-stable classification*](<https://arxiv.org/abs/1706.03690>) | 2020 | [M2, réf. 16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Cuntz-comparison-and-Jiang-Su-absorption-September-23-2026/paper.pdf#page=52) — Domination approchée à partir des inclusions d’idéaux, p. 52. [M3, réf. Gabe](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nuclear-dimension-and-Jiang-Su-stability-without-elementary-subquotients-September-23-2026/paper.pdf#page=10) — Domination simultanée à partir de la comparaison des idéaux, p. 10. | à verser |
| Joan Bosa, Nathanial P. Brown, Yasuhiko Sato, Aaron Tikuisis, Stuart White, Wilhelm Winter, [*Covering dimension of C∗-algebras and 2-coloured classification*](<https://arxiv.org/abs/1506.03974>) | 2019 | [M3, réf. BBSTWW](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nuclear-dimension-and-Jiang-Su-stability-without-elementary-subquotients-September-23-2026/paper.pdf#page=30) — Critère d’équivalence unitaire dans le commutant relatif pour recoller deux approximations, p. 30. | à verser |
| OpenAI, [*Cuntz comparison and Jiang–Su absorption*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Cuntz-comparison-and-Jiang-Su-absorption-September-23-2026/paper.pdf>) | 2026 | [M3, réf. OAI-Cu](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nuclear-dimension-and-Jiang-Su-stability-without-elementary-subquotients-September-23-2026/paper.pdf#page=38) — Comparaison des semi-groupes dans le corollaire sur l’inclusion tensorielle, p. 38–39. | [Famille 291, M2](#ce-que-démontrent-les-quatre-manuscrits) |
| L. Robert et A. Tikuisis, [*Nuclear dimension and Z-stability of non-simple C∗-algebras*](<https://arxiv.org/abs/1308.2941>) | 2017 | [M3, réf. RT](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nuclear-dimension-and-Jiang-Su-stability-without-elementary-subquotients-September-23-2026/paper.pdf#page=37) — Critère d’absorption par deux éléments pleins orthogonaux, p. 37. | à verser |
| José R. Carrión, Jorge Castillejos, Samuel Evington, James Gabe, Christopher Schafhauser, Aaron Tikuisis, Stuart White, [*Tracially complete C∗-algebras*](<https://arxiv.org/abs/2310.20594>) | 2023 | [M4, réf. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tracial-projection-methods-and-uniform-property-Gamma-September-23-2026/paper.pdf#page=21) — Conservation du type et des traces à la complétion, puis partitions de l’unité, p. 21–22. | à verser |
| Jorge Castillejos, Samuel Evington, Aaron Tikuisis, Stuart White, [*Uniform property Γ*](<https://arxiv.org/abs/1912.04207>) | 2022 | [M4, réf. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tracial-projection-methods-and-uniform-property-Gamma-September-23-2026/paper.pdf#page=23) — Relèvement central et passage à la propriété Gamma uniforme de l’algèbre, p. 23 et 53–54. | à verser |
| Shuang Zhang, [*C∗-algebras with real rank zero and the internal structure of their corona and multiplier algebras. Part III*](<https://doi.org/10.4153/CJM-1990-010-5>) | 1990 | [M4, réf. 39](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tracial-projection-methods-and-uniform-property-Gamma-September-23-2026/paper.pdf#page=10) — Lemme de décomposition ordonnée des projections en rang réel zéro, p. 10. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-291/README.md`](../../../fiches/openai-math-291/README.md)
