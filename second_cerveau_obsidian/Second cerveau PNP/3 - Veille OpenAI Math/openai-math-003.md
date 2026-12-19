---
aliases:
  - "Famille 003 · Jusqu’où les zéros des fonctions L peuvent-ils s’approcher de 1 ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-003/README.md"
---

# Famille 003 · Jusqu’où les zéros des fonctions L peuvent-ils s’approcher de 1 ?

Statut — Trois prépublications examinées. Aucun appui établi à une conclusion des agents P/NP.  
Relevé — 2026-11-28  
Mots-clés — quasi-hypothèse de Riemann, fonctions L, zéros de Landau–Siegel, racine carrée modulaire, biais cubique  
Concepts — uniforme, borne, asymptotique, decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 16)

## Questions et réponses

**Comment exclure des zéros à une distance fixe du bord droit, même quand leur hauteur et le conducteur augmentent ?** Le premier manuscrit compare deux expressions d’une somme pour prolonger l’inverse de la fonction. Il atteint d’abord la frontière de onze douzièmes, puis celle de sept huitièmes grâce à des estimations de moments. La frontière elle-même reste en dehors de la région ouverte obtenue.

**Jusqu’à quelle frontière M1 exclut-il les zéros des fonctions L de Dirichlet ?** La région ouverte de partie réelle strictement supérieure à 7/8 est sans zéro, uniformément en la hauteur et le conducteur. La droite de partie réelle 7/8 reste hors de cette exclusion.

**Sur quelles populations sont mesurés le biais de caractères et le biais cubique du cycle 22 ?** Le premier échantillonne des nombres premiers sélectionnés par un caractère avec un poids logarithmique. Le second donne le même poids à chaque fonction booléenne distincte réalisable sous le budget de portes.

## En mots simples

On voudrait qu’une même région reste exempte de zéros aussi haut que l’on monte. Il faut aussi que sa largeur tienne quand on change de fonction dans la famille. Une même somme se calcule de deux façons et permet de prolonger l’inverse de la fonction dans une première région. Des estimations supplémentaires élargissent cette région. La preuve laisse ouverte la possibilité d’un zéro sur son bord.

## Ce qui a débloqué

- **Familles** — transformation, approximation
- **Sphère de départ** — théorie des nombres
- **Transformation** — Passer de la position des zéros à des estimations de sommes qui contrôlent le prolongement de l’inverse.
- **Sphère d’accueil** — analyse
- **Outil** — Comparer deux expressions d’une somme arithmétique. — ancrage : « La preuve compare deux expressions d’une somme arithmétique pour prolonger l’inverse de la fonction L dans le domaine visé. »
- **Hypothèse qui rend l’outil applicable** — La fonction appartient aux familles de caractères précisées au théorème. — ancrage : « Le théorème 1.1 exclut tout zéro dans $\operatorname{Re}(s)>7/8$ pour chaque fonction L de Dirichlet, y compris zêta, et pour chaque fonction L de Hecke d’ordre fini sur $\mathbb Q(\sqrt{-3})$. »
- **Forme d’obstacle levé** — Obtenir une frontière commune à tous les conducteurs et à toutes les hauteurs. — ancrage : « Le seuil vaut simultanément pour tous les caractères, conducteurs et hauteurs. »
- **Ce que l’outil ne donne pas** — La droite qui délimite la région reste hors du théorème.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que disent les trois manuscrits

Les zéros de la fonction zêta de Riemann renseignent sur la répartition des nombres premiers. Écrivons un zéro sous la forme $s=\sigma+it$. La quasi-hypothèse de Riemann demande s’il existe une valeur fixe $\sigma_0<1$ telle que tous les zéros non triviaux de zêta satisfassent $\sigma\leq\sigma_0$, quelle que soit leur hauteur $|t|$. L’hypothèse de Riemann complète les placerait tous sur la droite $\sigma=1/2$. [M1, p. 4, introduction et théorème 1.1]

**M1 · Une frontière fixe à $7/8$.** Le théorème 1.1 exclut tout zéro dans $\operatorname{Re}(s)>7/8$ pour chaque fonction L de Dirichlet, y compris zêta, et pour chaque fonction L de Hecke d’ordre fini sur $\mathbb Q(\sqrt{-3})$. Le seuil vaut simultanément pour tous les caractères, conducteurs et hauteurs. L’inégalité est stricte, et le caractère principal peut donner un pôle en $s=1$. La preuve compare deux expressions d’une somme arithmétique pour prolonger l’inverse de la fonction L dans le domaine visé. Elle obtient d’abord $11/12$, puis emploie des estimations de moments supplémentaires pour atteindre $7/8$. [M1, p. 4, théorème 1.1, p. 5, plan de la preuve, et p. 197, conclusion] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/paper.pdf)

**M2 · Une autre preuve au seuil $11/12$.** Pour les mêmes familles, le théorème 1.1 exclut tout zéro dans $\operatorname{Re}(s)>11/12$. La preuve borne la moyenne des carrés de sommes de Möbius tordues par des caractères. Elle isole ensuite une somme dont la transformée de Mellin ferait apparaître une singularité si la fonction L avait un zéro dans ce domaine. Ce manuscrit donne une autre voie vers la première frontière de M1. [M2, p. 2, théorème 1.1, et p. 11–12, proposition 3.1 et déduction du théorème] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Quasi-Riemann-Hypothesis-October-5-2026/paper2.pdf)

**M3 · Une marge logarithmique pour les zéros réels.** Il existe une constante absolue $c>0$ telle que, pour tout caractère de Dirichlet réel, primitif et non principal de conducteur $q\geq3$, chaque zéro réel $\beta\in(0,1)$ de sa fonction L satisfait $(1-\beta)\log q\geq c$. La largeur garantie, $c/\log q$, dépend donc du conducteur. L’argument suppose un zéro si proche de 1 que les premiers de signe $\chi(p)=1$ auraient trop peu de poids. Les premiers de signe opposé imposeraient alors à un déterminant d’interpolation non nul une divisibilité incompatible avec sa taille. [M3, p. 1, théorème 1, p. 2, lemme 2, et p. 8, fin de la preuve] [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-exclusion-of-Landau-Siegel-zeros-October-1-2026/paper.pdf)

**Calcul de cohérence.** Comme $11/12-7/8=1/24$, M1 exclut en plus la bande $7/8<\operatorname{Re}(s)\leq11/12$. Sur les seuls zéros visés par M3, M1 entraîne $1-\beta\geq1/8$, donc $(1-\beta)\log q\geq(\log3)/8$. C’est une déduction de M1 sur cette sous-famille. La preuve propre à M3 porte sur l’écart logarithmique.

## Deux rapprochements avec le laboratoire

**Un algorithme polynomial pour un problème précis.** M1 déduit que, pour tout premier impair $p$, le plus petit entier positif qui n’est pas un carré modulo $p$ est au plus $C(\log p)^A$, avec $A,C>0$ absolus. On peut donc chercher cet entier dans l’ordre en temps polynomial en $\log p$. L’algorithme de Tonelli–Shanks l’utilise pour trouver une racine carrée d’un résidu. L’entrée est un couple $(p,a)$ en binaire, avec $a\in\mathbb F_p$, et l’algorithme renvoie une racine ou signale son absence. [M1, p. 7, corollaire 1.2] [Preuve et algorithme](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/paper.pdf)

Au cycle 18, le laboratoire donne un autre problème de recherche de témoin. Ses clauses codent deux sorties équilibrées dont les allumages simultanés sont aussi nombreux que les solutions de la 3-CNF initiale. Un transfert du corollaire demanderait, par exemple, une construction déterministe polynomiale associant à toute formule un premier impair $p$ et un élément $a$, avec une racine modulo $p$ si et seulement si les deux sorties peuvent s’allumer ensemble. Les pièces examinées donnent la traduction de la formule en clauses équilibrées. Aucune n’en donne une vers ce problème modulaire. [Cycle 18, construction et coût en bits](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Deux biais mesurés sur des populations différentes.** Dans M3, la somme porte sur des premiers $p\leq X$ sélectionnés par le signe de $\chi(p)$ et pondérés par $(\log p)/p$ [M3, p. 2, lemme 2]. Au cycle 22, chaque fonction booléenne distincte calculable avec le budget de portes a le même poids. Son signe est déterminé par le coefficient de $x_1x_2x_3$ sur $\mathbb F_2$. À 52 entrées et 104 portes, la cible demande que le déséquilibre entre les deux effectifs, divisé par leur somme, vaille au plus $1/(4\sqrt{25})=1/20$. Pour obtenir cette borne à partir de M3, il faudrait relier les deux signes **et** transporter les poids. Le lemme de M3 borne un poids de premiers sous l’hypothèse d’un zéro réel. Il ne fournit aucune estimation des effectifs de fonctions du cycle 22. [Énoncé du cycle 22](../../../laboratoire/01_PROBLEM/cycle-0022/spec.md) · [Bilan et terme encore inconnu](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0022.md)

**Verdict.** Aucun appui établi à une conclusion des 38 trajectoires examinées. La conséquence algorithmique a un domaine d’entrée précis, et l’estimation de biais concerne une autre mesure que celle du laboratoire.

**Contrôles et portée.** La pagination du texte correspond aux 199, 49 et 9 pages des trois PDF. La lecture ciblée a porté sur les énoncés et passages de preuve référencés ci-dessus. Les pages 4 et 7 de M1, 2 de M2, 1 et 2 de M3 ont été relues sur des rendus à 200 dpi. La contre-lecture a porté sur les frontières strictes, le pôle permis, les restrictions de M3, les poids et les tailles d’entrée. L’index Lean répertorie des déclarations à $7/8$ pour zêta, Dirichlet et Hecke, ainsi qu’une déclaration pour l’écart réel de M3. La consultation de cet index atteste leur référencement. Une compilation par un tiers, une compilation locale, une formalisation distincte de la preuve alternative M2 et un audit indépendant des démonstrations restent hors des contrôles effectués ici. [Index Lean de la révision étudiée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages qui appellent les travaux. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/paper.pdf) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Quasi-Riemann-Hypothesis-October-5-2026/paper2.pdf) · [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-exclusion-of-Landau-Siegel-zeros-October-1-2026/paper.pdf)

La [liste complète des 38 travaux](../../../laboratoire/02_LITERATURE/openai-math-003-travaux-anterieurs.md) donne le passage d’emploi dans chaque manuscrit. Les entrées ci-dessous portent sur les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| A. Dunn et M. Radziwiłł, *Bias in cubic Gauss sums: Patterson's conjecture* | 2024 | Donne la réciprocité cubique et les formules de réflexion des coefficients thêta utilisées. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L998) Donne les coefficients et la transformation thêta repris dans la complétion cubique. [M2, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Quasi-Riemann-Hypothesis-October-5-2026/build/paper2.tex#L375) | à verser |
| V. Blomer, L. Goldmakher et B. Louvel, *L-functions with n-th-order twists* | 2014 | Fournit la récurrence en norme pour le grand crible sextique. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L4693) Fournit le cadre des récurrences de grand crible et des exposants admissibles adapté à la suppression du facteur cube. [M2, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Quasi-Riemann-Hypothesis-October-5-2026/build/paper2.tex#L412) | à verser |
| D. R. Heath-Brown, *Kummer's conjecture for cubic Gauss sums* | 2000 | Fournit le cadre récursif des grands cribles et la borne cubique sur les coefficients sans facteur carré. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L7499) Fournit le cadre des récurrences de grand crible et des exposants admissibles adapté à la suppression du facteur cube. [M2, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Quasi-Riemann-Hypothesis-October-5-2026/build/paper2.tex#L657) | à verser |
| J. Thorner et A. Zaman, *A unified and improved Chebotarev density theorem* | 2019 | Compte les idéaux premiers dans une classe de rayon fixée. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026/build/paper.tex#L13464) | à verser |
| E. Hecke, *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen, I, II* | 1918 | Prolonge méromorphiquement les fonctions dans l’identité issue des moments. [M2, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Quasi-Riemann-Hypothesis-October-5-2026/build/paper2.tex#L752) | à verser |
| H. Davenport, *Multiplicative number theory* | 1980 | Donne l’identité de dérivée logarithmique qui relie le zéro supposé au poids des premiers. [M3, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-exclusion-of-Landau-Siegel-zeros-October-1-2026/build/paper.tex#L214) | à verser |
| M. Laurent, *Sur quelques résultats récents de transcendance* | 1991 | Fournit la méthode du déterminant d’interpolation pour comparer divisibilité et taille. [M3, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-exclusion-of-Landau-Siegel-zeros-October-1-2026/build/paper.tex#L515) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-003/README.md`](../../../fiches/openai-math-003/README.md)
