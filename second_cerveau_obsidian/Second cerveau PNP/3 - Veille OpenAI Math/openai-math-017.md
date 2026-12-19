---
aliases:
  - "Famille 017 · Jusqu’où une fraction peut-elle approcher π ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-017/README.md"
---

# Famille 017 · Jusqu’où une fraction peut-elle approcher π ?

Statut — Prépublication mathématique, aucun appui établi pour P contre NP  
Relevé — 2026-11-28  
Mots-clés — approximation rationnelle, exposant d’irrationalité, déterminant d’interpolation, série de Flint–Hills, Gap-MCSP  
Concepts — borne, asymptotique, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 17)

## Questions et réponses

**Quelle précision une fraction peut-elle atteindre indéfiniment quand elle approche le rapport entre la circonférence d’un cercle et son diamètre ?** Le manuscrit fixe à deux l’exposant critique du dénominateur. Pour tout exposant supérieur à deux, seules des fractions de dénominateur borné peuvent faire mieux que la précision correspondante.

**Que signifie l’exposant d’irrationalité deux de π pour les grands dénominateurs ?** Pour tout exposant ν supérieur à deux, à partir d’un seuil dépendant de ν les fractions de dénominateur q ne peuvent plus approcher π à une erreur strictement inférieure à q puissance −ν.

**Pourquoi une puissance du dénominateur ne donne-t-elle pas une borne de circuits pour Gap-MCSP ?** Le dénominateur q s’écrit en un nombre de bits de l’ordre de log q. Le cycle 5 mesure un coût de circuit en fonction de la longueur de la table et exige une réponse sur toutes les tables promises.

## En mots simples

Une fraction isolée peut donner une approximation exceptionnellement précise du rapport entre la circonférence et le diamètre. La question est de savoir si ce gain peut se reproduire avec des dénominateurs de plus en plus grands. Si cela se produisait, on pourrait choisir plusieurs de ces fractions et former un nombre non nul. Ses dénominateurs l’empêcheraient de devenir trop petit, tandis que la précision supposée le forcerait à passer sous cette limite.

## Ce qui a débloqué

- **Familles** — contradiction, approximation
- **Sphère de départ** — théorie des nombres
- **Transformation** — Changer une suite hypothétique de très bonnes fractions en un problème de taille pour un déterminant non nul.
- **Sphère d’accueil** — analyse
- **Outil** — Un déterminant d’interpolation non nul admet une minoration arithmétique et une majoration analytique incompatibles. — ancrage : « Une interpolation produit un déterminant non nul. Ses dénominateurs fournissent une borne inférieure arithmétique pour sa valeur absolue. Un développement autour des périodes exactes de l’exponentielle fournit une borne supérieure incompatible. »
- **Hypothèse qui rend l’outil applicable** — Le raisonnement suppose des approximations trop précises à des dénominateurs arbitrairement grands pour pouvoir en choisir plusieurs de suite. — ancrage : « Sous l’hypothèse de dénominateurs arbitrairement grands donnant une erreur trop petite, les auteurs en choisissent plusieurs successivement. »
- **Forme d’obstacle levé** — Il fallait exclure la répétition de précisions exceptionnelles sans exclure les bons exemples isolés. — ancrage : « Pour tout exposant supérieur à deux, seules des fractions de dénominateur borné peuvent faire mieux que la précision correspondante. »
- **Ce que l’outil ne donne pas** — Le seuil à partir duquel l’inégalité vaut dépend de l’exposant.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet


## Ce qu’affirme le manuscrit

Quand on autorise de plus grands dénominateurs, certaines fractions approchent π avec une précision exceptionnelle. À quelle fréquence l’erreur peut-elle descendre sous une puissance donnée de l’inverse du dénominateur ? L’unique manuscrit de la famille, signé OpenAI le 24 septembre 2026, donne la valeur critique **2**. Pour chaque réel $\nu>2$, il existe un entier $Q(\nu)$ tel que, pour tout entier $q\ge Q(\nu)$ et tout entier $p$, on a $|\pi-p/q|\ge q^{-\nu}$. Cette borne vaut même pour les fractions non réduites. Dans l’autre sens, pour chaque $0<\nu<2$, une infinité de fractions réduites vérifient $0<|\pi-p/q|<q^{-\nu}$. Les deux sens déterminent l’exposant. Le seuil dépend de $\nu$ et la preuve ne donne pas de moyen de le calculer. Une borne $c/q^2$ valable pour tous les dénominateurs avec une constante $c>0$ serait un énoncé plus fort. [M1, p. 1, théorème 1.1 et p. 19, fin de la preuve]. [Prépublication originale](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/paper.pdf)

La preuve raisonne par contradiction. Sous l’hypothèse de dénominateurs arbitrairement grands donnant une erreur trop petite, les auteurs en choisissent plusieurs successivement. Une interpolation produit un déterminant non nul. Ses dénominateurs fournissent une borne inférieure arithmétique pour sa valeur absolue. Un développement autour des périodes exactes de l’exponentielle fournit une borne supérieure incompatible. La dimension est fixée avant le choix des dénominateurs, et le degré des polynômes tend vers l’infini en dernier. [M1, p. 3, aperçu de la preuve, p. 16, proposition 3.4, et p. 18, preuve du théorème 1.1].

Le manuscrit en déduit un critère de convergence. Pour deux réels fixés $a,b>0$, la série $\sum_{n\ge1}1/(n^a|\sin n|^b)$, avec les angles en radians, converge si et seulement si $a>\max\{1,b\}$. Les entiers proches d’un multiple de π ont un sinus très petit. L’espacement de ces entiers permet de contrôler ensemble leurs contributions. La série classique de Flint–Hills correspond à $(a,b)=(3,2)$ et satisfait le critère, car $3>2$. [M1, p. 1, corollaire 1.2, p. 19, lemme 5.1, et p. 20, corollaire 5.2].

## Comparaison avec le laboratoire

**Fait local.** Dans CYC-0005, l’entrée est la table de vérité complète d’une fonction booléenne, de longueur $N=2^n$ bits. Aux seuils de la promesse étudiée, tout circuit correct qui sépare les petites fonctions des grandes utilise au moins $N-o(N)$ portes non affines. La piste de magnification demanderait de dépasser $N^{1+\varepsilon}$ portes au total pour un même $\varepsilon>0$ sur des longueurs arbitrairement grandes, aux seuils précisés dans le cycle. [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0005/spec.md) · [Résultat et obligation ouverte](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0005.md)

**Inférence de transfert.** Les deux arguments comparent des bornes de puissance. Dans M1, la grandeur bornée est l’erreur d’approximation d’un réel fixé et le paramètre qui croît est la valeur du dénominateur $q$. Son écriture binaire ne comporte que $\lfloor\log_2 q\rfloor+1$ bits. Dans CYC-0005, la grandeur bornée est le coût d’un circuit qui doit répondre correctement sur toutes les tables promises de longueur $N$. Pour faire porter l’inégalité arithmétique sur ce coût, il faudrait montrer comment un circuit trop petit produirait des approximations de π violant M1 pour un même $\nu>2$ et des dénominateurs non bornés. Aucune telle construction ne figure dans les deux pièces. **Verdict. Aucun appui établi pour la borne de circuits recherchée ni pour une conclusion sur P contre NP.**

## Contrôles et portée

Un calcul numérique donne $|\pi-355/113|\simeq2{,}668\times10^{-7}$, tandis que $113^{-3}\simeq6{,}931\times10^{-7}$. Cette fraction bat donc l’exposant 3 à un dénominateur particulier. Elle illustre pourquoi le mot « suffisamment » compte dans le théorème. Ce calcul ponctuel ne fixe pas $Q(3)$.

Lecture ciblée du texte paginé pour les énoncés, l’aperçu de preuve et le choix des paramètres. Vérification sur les images des pages PDF 1 et 20 des inégalités, des domaines et du cas frontière du critère de convergence. Contre-lecture par le même lecteur sur le seuil dépendant de $\nu$ et la distinction entre valeur de $q$ et longueur d’entrée. La preuve d’interpolation n’a pas été reproduite intégralement. Aucune entrée correspondant à ce manuscrit n’a été repérée dans l’index de formalisation fourni. Aucune compilation Lean ni aucun audit indépendant n’a été réalisé pour cette fiche.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/paper.pdf) et les passages qui citent ces travaux. Le tableau distingue l’interpolation du théorème principal et le passage à la convergence de la série.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Max A. Alekseyev, *On convergence of the Flint Hills series* | 2011 | M1 [1], p. 19 — Le corollaire 4 donne la condition nécessaire connue pour la série classique, comparée au critère général. | à verser |
| Jean-Pierre Demailly, *Singular hermitian metrics on positive line bundles* | 1992 | M1 [6], p. 10 — Le lien entre positivité et séparation des jets guide le passage aux idéaux pondérés en plusieurs points. | à verser |
| Bakir Farhi, *Un lemme de Roth sur les groupes algébriques commutatifs* | 2006 | M1 [7], p. 3 — Le choix de multidegrés séparés inspire le contrôle du contact avec les courbes. | à verser |
| Michel Laurent, *Sur quelques résultats récents de transcendance* | 1991 | M1 [9], p. 12 — Un mineur de rang maximal du déterminant d’interpolation permet de comparer deux estimations de sa taille. | à verser |
| Michel Laurent, *Interpolation determinants of exponential polynomials* | 2000 | M1 [10], p. 15 — L’annulation des termes de degrés répétés dans le développement du déterminant donne un gain quadratique. | à verser |
| Robert Lazarsfeld, *Positivity in Algebraic Geometry I: Classical Setting: Line Bundles and Linear Series* | 2004 | M1 [11], p. 11 — La somme d’une classe numériquement effective et d’une classe ample, avec coefficients positifs, est ample sur l’éclatement. | à verser |
| Alex Meiburg, *Bounds on irrationality measures and the Flint-Hills series* | 2022 | M1 [15], p. 1 — Le critère suffisant pour la série classique relie la valeur de l’exposant à sa convergence. Le manuscrit redonne l’argument d’espacement. | à verser |
| Pinaki Mondal, *How many zeroes? counting the number of solutions of systems of polynomials via geometry at infinity (Draft III)* | 2021 | M1 [17], p. 6 — La borne de degré avec multiplicités limite la somme des longueurs aux intersections isolées. | à verser |
| Patrice Philippon, *Lemmes de zéros dans les groupes algébriques commutatifs* | 1986 | M1 [18], p. 8 — Les idéaux de dérivées isolent une composante sur laquelle persiste l’annulation. | à verser |
| K. F. Roth, *Rational approximations to algebraic numbers* | 1960 | M1 [19], p. 2 — Les dénominateurs sont choisis successivement et très espacés pour l’interpolation à plusieurs variables. | à verser |
| The Stacks Project Authors, *The Stacks Project* | 2026 | M1 [22], p. 11 — Les résultats sur les éclatements, les puissances ordinaires et la cohomologie des grands tordus justifient le passage aux jets. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-017/README.md`](../../../fiches/openai-math-017/README.md)
