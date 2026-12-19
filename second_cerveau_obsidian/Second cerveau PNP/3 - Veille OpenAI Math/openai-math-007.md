---
aliases:
  - "Famille 007 · Corrélations de Liouville et comptage des clauses par intersections"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-007/README.md"
---

# Famille 007 · Corrélations de Liouville et comptage des clauses par intersections

Statut — Prépublication d’OpenAI du 24 septembre 2026. Appui combinatoire au comptage du cycle 35.  
Relevé — 2026-11-28  
Mots-clés — Liouville, Chowla, conjecture corrigée d’Elliott, corrélation à deux points, intersections de clauses, inversion de Möbius  
Concepts — asymptotique, uniforme, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 16)

## Questions et réponses

**Les signes donnés par la parité du nombre de facteurs premiers de deux entiers décalés finissent-ils par s’accorder une fois sur deux ?** Pour tout décalage positif fixé, le manuscrit donne un excès relatif d’accords qui tend vers zéro. Le résultat vaut pour deux formes affines fixées dont le déterminant est non nul. Le manuscrit représente les dilatations multiplicatives par un graphe sur les entiers et borne les contributions des marches fermées pour contrôler la moyenne à chaque échelle. [M1, § 1.2 et 5–9]

**Pourquoi 56 clauses positives sur huit ports donnent-elles seulement 220 termes de comptage ?** La violation d’une clause fixe à zéro son triplet de ports. L’inclusion-exclusion fusionne les intersections ayant la même fixation, soit la fixation vide et tous les sous-ensembles d’au moins trois ports.

**Peut-on appliquer cette fusion aux seuls mots admissibles du cercle ?** Oui. L’identité d’inclusion-exclusion vaut mot par mot sur le cube, ce qui permet de la sommer sur le sous-ensemble des mots admissibles.

## En mots simples

On associe un signe à chaque entier selon qu’il possède un nombre pair ou impair de facteurs premiers, répétitions comprises. On choisit ensuite un décalage et on compare les signes de deux entiers séparés de cette distance. Compter chaque entier une seule fois impose de contrôler la moyenne à chaque échelle. Les marches fermées dans un graphe arithmétique permettent de borner l’excès des accords. Pour un décalage positif fixé, la proportion d’accords tend vers la moitié.

## Ce qui a débloqué

- **Familles** — spectral, combinatoire
- **Sphère de départ** — théorie des nombres
- **Transformation** — Représenter les dilatations par des arêtes et estimer les marches fermées pour contrôler la corrélation.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Le contrôle des marches fermées dans les graphes de dilatations. — ancrage : « Le manuscrit représente les dilatations multiplicatives par un graphe sur les entiers et borne les contributions des marches fermées pour contrôler la moyenne à chaque échelle. »
- **Hypothèse qui rend l’outil applicable** — Les formes affines sont fixées et leur déterminant est non nul. — ancrage : « Le résultat vaut pour deux formes affines fixées dont le déterminant est non nul. »
- **Forme d’obstacle levé** — Borner l’excès des accords dans la moyenne à poids égaux. — ancrage : « Le théorème 1.1 borne ainsi l’excès des accords sur les désaccords, en valeur absolue. »
- **Ce que l’outil ne donne pas** — Le seuil numérique dépend des coefficients et la constante de la borne peut rester ineffective.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict — Un lemme de M1 explique les 220 termes du comptage par fusion au cycle 35. Les théorèmes arithmétiques sur les corrélations ne donnent aucune estimation établie de la loi des petits circuits du cycle 17.**

## Ce que démontre le manuscrit

**M1 est l’unique manuscrit.** La fonction de Liouville vaut +1 quand un entier a un nombre pair de facteurs premiers, et −1 quand ce nombre est impair. Chaque facteur est compté avec sa multiplicité. Si l’on compare les signes de deux entiers, leur produit vaut +1 lorsqu’ils coïncident et −1 lorsqu’ils diffèrent. Le théorème 1.1 borne ainsi l’excès des accords sur les désaccords, en valeur absolue. Il existe un exposant absolu \(c>0\) tel que, pour tous entiers **fixés** \(a_1,a_2\ge1\), \(b_1,b_2\ge0\) avec \(a_1b_2-a_2b_1\ne0\), il existe une constante \(C\) dépendant des quatre coefficients telle que, pour tout réel \(X\ge3\),

\[
\left|\sum_{1\le n\le X}\lambda(a_1n+b_1)\lambda(a_2n+b_2)\right|
\le C\frac{X}{(\log X)^c}.
\]

Chaque entier a le même poids. En particulier, pour tout décalage entier fixé \(h>0\), les signes de \(n\) et \(n+h\) s’accordent dans une proportion qui tend vers la moitié. L’exposant est commun aux formes, mais le seuil numérique déductible dépend de \(C\), que le manuscrit ne garantit pas effective. La condition sur le déterminant est essentielle. Avec les formes proportionnelles \(n\) et \(2n\), la multiplicativité complète donne \(\lambda(n)\lambda(2n)=-1\) pour chaque \(n\). [M1, p. 3, théorème 1.1, et p. 43–44, §9]. [Manuscrit figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf)

**Le théorème d’Elliott corrigé est qualitatif.** Les deux fonctions \(f_1,f_2\) peuvent être complexes, de module au plus un, et multiplicatives seulement sur les entiers premiers entre eux. Au moins une des deux doit s’éloigner de toute fonction modèle \(n\mapsto\chi(n)n^{it}\). Précisément, pour chaque caractère de Dirichlet fixé \(\chi\), la borne inférieure de la distance \(D(f,\chi n^{it};N)\) sur \(|t|\le N\) tend vers l’infini. Le carré de cette distance somme \((1-\operatorname{Re}(f(p)\overline{\chi(p)p^{it}}))/p\) sur les nombres premiers \(p\le N\). La même borne \(N\) contrôle donc les premiers et la plage de fréquences. Pour tous décalages entiers fixés \(h_1,h_2\ge0\) distincts, la moyenne ordinaire de \(f_1(n+h_1)f_2(n+h_2)\) sur \(1\le n\le N\) tend alors vers zéro, sans vitesse annoncée. Le produit ne comporte aucune conjugaison. La conclusion s’étend aux formes affines du théorème 1.1 et, pour les décalages, à toute classe fixée modulo un entier fixé, y compris la classe zéro. [M1, p. 4, (1.1)–(1.2), théorème 1.2 et corollaire 1.3, et p. 84, proposition 18.4].

## Du manuscrit au laboratoire

**Les corrélations du cycle 17.** Le laboratoire tire deux fonctions booléennes indépendamment et uniformément parmi les fonctions *distinctes* calculables avec un budget de portes donné. Il étudie la probabilité que leurs empreintes cubiques soient égales. À 52 entrées et 104 portes, il minore l’effectif de chaque empreinte complète de 50 bits. Estimer les probabilités exige de tenir compte du poids de toutes les fonctions. M1 moyenne deux valeurs au même indice entier translaté ou dilaté. Pour appliquer son résultat, il faudrait une représentation arithmétique qui préserve à la fois la mesure uniforme sur les fonctions, le test d’égalité des empreintes et les hypothèses de multiplicativité. Aucune telle représentation ne figure dans les pièces comparées. [Rapport du cycle 17](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

**Le lemme qui se transporte au cycle 35.** Un *cylindre* fixe certaines coordonnées d’un mot et laisse les autres libres. Pour une famille finie de cylindres interdits dans un produit fini, M1 regroupe les termes d’inclusion-exclusion qui ont la même intersection. Chaque intersection non vide reçoit un coefficient de Möbius. Leur somme pondérée, univers compris, vaut exactement l’indicatrice « aucun interdit réalisé », mot par mot. Le lemme 15.1 contrôle aussi l’erreur lorsqu’on ne garde que les intersections de rang inférieur à un seuil. Ce rang compte au maximum combien de cylindres contenant l’intersection peuvent chacun fixer une coordonnée absente de tous les autres cylindres choisis. [M1, p. 66–67, lemme 15.1, (15.1) et (15.5)].

**Inférence et calcul.** Au cycle 35, la violation d’une clause ternaire fixe trois lampes. On forme les intersections sur le cube binaire entier, puis on somme l’identité de M1 seulement sur les mots admissibles du cercle. Cette restriction est légitime puisque l’égalité vaut pour chaque mot. Considérons les 56 clauses positives sur tous les triplets de huit ports. Une intersection fixe à zéro un ensemble de ports. Tout ensemble d’au moins trois ports apparaît, car il est la réunion de ses triplets. En comptant l’univers, on obtient exactement \(1+2^8-1-8-\binom82=220\) fixations. Cela explique les 220 appels mesurés par la méthode de fusion. Le raccourci déjà établi par le cycle reconnaît directement qu’au plus deux ports peuvent être éteints et demande un seul comptage. [Démonstration du cycle 35, §3 et §5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0035.md) · [Mesures de la fusion et du raccourci](../../../laboratoire/07_EXPERIMENTS/CYC-0035/mesures.json)

**Contrôle des signes.** En développant successivement les 56 facteurs de satisfaction et en additionnant les coefficients des fixations identiques, j’obtiens, pour les tailles de support \(0,3,4,5,6,7,8\), les coefficients respectifs \(1,-1,3,-6,10,-15,21\). Sur chacun des 256 mots de huit ports, la somme vaut un si au plus deux ports sont éteints, zéro sinon. En énumérant séparément les 65 536 mots des seize lampes du témoin local, j’ai retrouvé les 2 206 mots du cercle pur. Parmi eux, 1, 24 et 180 ont respectivement zéro, un et deux ports éteints, soit **205 modèles**. Ce calcul utilise l’identité complète. Pour tirer un gain de la troncature sur d’autres clauses, il faudrait encore borner sur leurs mots admissibles le nombre d’intersections témoins du terme d’erreur (15.3). [M1, p. 66–67] · [Témoin local à seize lampes](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0035.md)

## Portée des vérifications

Lecture ciblée du texte paginé d’un manuscrit de 87 pages, notamment les p. PDF 3–6, 43–44, 65–68 et 84–86. Les pages 3, 4 et 66 ont également été contrôlées sur leur rendu à 200 ppp pour les quantificateurs, les conjugaisons, le signe de la borne et la définition du rang. La contre-lecture a testé les formes proportionnelles et distingué la loi sur les entiers, celle des circuits et la restriction aux mots du cercle. Le titre du manuscrit est absent de l’index Lean fourni. Les recalculs finis ci-dessus et la lecture ont été réalisés par un seul lecteur, sans compilation Lean locale ni audit indépendant de la preuve analytique.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui appellent les travaux. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Kaisa Matomäki, Maksym Radziwiłł et Terence Tao, *An averaged form of Chowla's conjecture* | 2015 | Donne l’estimation des sommes exponentielles sur intervalles courts et la distance aux caractères tordus. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/build/qualitative/affine-corollaries.tex#L282) | à verser |
| Harald Andrés Helfgott et Maksym Radziwiłł, *Expansion, divisibility and parity* | 2021 | Fournit les graphes de divisibilité et le contrôle des traces par marches fermées que M1 adapte aux moyennes ordinaires. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/build/quantitative/04-paths-trace.tex#L14) | à verser |
| Cédric Pilatte, *Improved bounds for the two-point logarithmic Chowla conjecture* | 2026 | Fournit les graphes de divisibilité et le contrôle des traces par marches fermées que M1 adapte aux moyennes ordinaires. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/build/quantitative/07-spectral.tex#L21) | à verser |
| Mark Braverman, *Polylogarithmic independence fools AC^0 circuits* | 2010 | Contrôle les tests par circuits de profondeur bornée après correction de la loi sur les résidus. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/build/quantitative/02-finite-law.tex#L45) | à verser |
| Dimitris Koukoulopoulos, *The Distribution of Prime Numbers* | 2019 | Compte les premiers dans les classes de résidus employées pour les dilatations. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/build/quantitative/01-setup.tex#L66) | à verser |
| Andrew Granville et K. Soundararajan, *Large character sums: pretentious characters and the Pólya–Vinogradov theorem* | 2007 | Fournit la distance aux caractères tordus qui exprime l’hypothèse sur le facteur multiplicatif. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/build/introduction.tex#L116) | à verser |
| Noga Alon, Oded Goldreich et Yishay Mansour, *Almost k-wise independence versus k-wise independence* | 2003 | Corrige une indépendance approchée en indépendance exacte pour la comparaison des résidus. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/build/quantitative/02-finite-law.tex#L122) | à verser |
| Gian-Carlo Rota, *On the foundations of combinatorial theory. I. Theory of Möbius functions* | 1964 | Donne le développement en chaînes des coefficients des intersections. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/build/qualitative/cylinder-sieve.tex#L54) | à verser |
| Paul Erdős et George Szekeres, *A combinatorial problem in geometry* | 1935 | Extrait deux sous-suites dont les ordres s’accordent ou sont inversés. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/build/qualitative/thinning.tex#L249) | à verser |

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-11-28-quatre-regles-et-deux-lampes-communes|Quatre règles toutes reliées : quels groupes faut-il vraiment tester ?]] (explique par les intersections de fixations les 220 termes de fusion du témoin de)

## Liens Obsidian

- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-007/README.md`](../../../fiches/openai-math-007/README.md)
