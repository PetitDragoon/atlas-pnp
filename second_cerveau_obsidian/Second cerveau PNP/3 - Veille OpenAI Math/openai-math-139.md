---
aliases:
  - "Famille 139 · Échantillonner une loi log-concave et distinguer deux distributions"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-139/README.md"
---

# Famille 139 · Échantillonner une loi log-concave et distinguer deux distributions

Statut — Appui méthodologique au test à sept XOR de CYC-0009, à la longueur déjà traitée par le laboratoire.  
Relevé — 2026-11-28  
Mots-clés — échantillonnage log-concave, oracle de gradient, variation totale, degré polynomial, parité du cube  
Concepts — oracles, borne, modele, transfert, asymptotique
Repasse — 2026-12-02, GPT (repasse complète, lot 28)

## Questions et réponses

**Combien de fois faut-il mesurer une énergie et sa pente pour tirer un point selon la loi voulue ?** Quand le minimum est connu et la courbure encadrée comme dans le manuscrit, tout exposant positif fixé suffit pour majorer le nombre de requêtes en fonction de la dimension, à une constante près. Même pour des énergies quadratiques, le nombre de requêtes croît au moins comme le logarithme de la dimension en grande dimension.

**Quel oracle et quelles hypothèses de courbure définissent l’échantillonnage log-concave étudié ?** L’oracle rend valeur et gradient du potentiel. Le minimum est connu à l’origine et les valeurs propres de la hessienne sont comprises entre un et deux.

**Pourquoi un test par orthogonalité sur un petit cube ne se prolonge-t-il pas automatiquement aux budgets de circuits croissants ?** L’annulation exige un plafond de degré. Un monôme cubique réalisable au budget supérieur peut avoir une parité impaire sur les huit points et faire échouer l’argument.

## En mots simples

On veut tirer un point au hasard selon une loi dont on peut interroger l’énergie et la pente. On commence par une version à laquelle on a ajouté du bruit. Des tirages successifs réduisent ce bruit jusqu’à ce qu’on puisse achever le calcul près du minimum. On contrôle ainsi l’erreur sur la loi de départ et le nombre de mesures nécessaires.

## Ce qui a débloqué

- **Familles** — probabilités, approximation
- **Sphère de départ** — probabilités
- **Transformation** — Passer par des lois conditionnelles bruitées et ramener progressivement leur variance à l’échelle de l’approximation finale.
- **Sphère d’accueil** — analyse
- **Outil** — Réduire la variance par conditionnements successifs avant l’approximation au mode. — ancrage : « Des conditionnements successifs réduisent sa variance, puis une approximation gaussienne centrée au mode achève le retour à la cible initiale. »
- **Hypothèse qui rend l’outil applicable** — La courbure du potentiel est uniformément encadrée. — ancrage : « En tout point, les valeurs propres de sa hessienne sont comprises entre 1 et 2, bornes incluses. »
- **Forme d’obstacle levé** — Contrôler la précision du tirage pour la loi de départ malgré le bruit employé aux étapes intermédiaires. — ancrage : « La précision finale porte bien sur la loi sans bruit ajouté. »
- **Ce que l’outil ne donne pas** — Les bornes en nombre de requêtes laissent ouvert leur ordre exact ainsi que le coût du calcul entre elles.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Le résultat du manuscrit

Combien de fois faut-il interroger une fonction d’énergie pour tirer un point avec la bonne loi de probabilité ? M1, seul manuscrit de la famille, considère un potentiel $V$ deux fois continûment différentiable sur $\mathbb R^d$, pour tout entier $d\ge2$. Son minimum est connu à l’origine, $V(0)=0$ et $\nabla V(0)=0$. En tout point, les valeurs propres de sa hessienne sont comprises entre 1 et 2, bornes incluses. Une requête en $x$ renvoie exactement la valeur et le gradient. L’algorithme mesurable peut choisir sa prochaine requête d’après les réponses précédentes et utiliser des réels aléatoires. Le calcul entre deux requêtes est libre. La taille considérée est la dimension $d$. [M1, p. 1, §1.1 et (1.1)]

La loi cible a pour densité $e^{-V}$ divisée par son intégrale. Une erreur en variation totale d’au plus $1/10$ signifie que la probabilité de chaque événement mesurable s’écarte de sa valeur cible d’au plus $1/10$. On cherche un algorithme qui atteint cette précision pour **tout** potentiel admissible. Son budget de requêtes doit être respecté sur **chaque exécution**. On note $Q(d)$ le plus petit budget possible. Pour tout exposant fixé $\varepsilon>0$, il existe une constante $C_\varepsilon$ telle que $Q(d)\le C_\varepsilon d^\varepsilon$ pour tout $d\ge2$. En sens inverse, il existe des constantes absolues $c>0$ et $d_0$ telles que $Q(d)\ge c\log d$ pour tout $d\ge d_0$, même pour les potentiels quadratiques et les algorithmes adaptatifs randomisés. L’exposant optimal en dimension est donc nul. L’ordre de croissance entre ces bornes et le coût en opérations sur des bits restent indéterminés. [M1, p. 2, théorème 1.1 et p. 48, théorème 9.1] [Manuscrit original, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Subpolynomial-query-complexity-for-well-conditioned-log-concave-sampling-September-26-2026/article.pdf)

La majoration passe par des tirages conditionnels auxquels est ajouté un bruit gaussien. Des conditionnements successifs réduisent sa variance, puis une approximation gaussienne centrée au mode achève le retour à la cible initiale. La précision finale porte bien sur la loi sans bruit ajouté. [M1, p. 4, §1.3 et p. 47, (8.10) et théorème 8.5]

## Ce que la preuve apporte au cycle 9

**Dans le manuscrit.** Pour minorer le nombre de requêtes, les auteurs choisissent une matrice à base propre aléatoire. Si $2q+1<d$, après $q$ requêtes un couplage place la sortie, dans cette base, dans un espace engendré par des puissances d’ordre au plus $q$ de la matrice diagonale appliquées à des vecteurs gaussiens. La preuve choisit alors la fréquence $2q+1$, au-delà de la somme des degrés de deux facteurs. L’orthogonalité des cosinus annule les termes correspondants **en espérance**. Pour $q$ au plus logarithmique en $d$, avec une constante assez petite et $d$ assez grand, une borne de concentration contrôle ensuite la forme quadratique sur tout cet espace à la fois. La gaussienne cible donne à cette même statistique un biais détectable. [M1, p. 49, lemme 9.2, p. 50–51, lemme 9.3 et (9.4), p. 52–53, lemme 9.4 et fin de preuve]

**Au laboratoire.** Avec $n=44$, $c=1$ et $\beta=1/4$, le budget intérieur est d’une porte binaire. Le cycle tire une fonction uniformément parmi les fonctions distinctes permises, ajoute un masque affine uniforme et indépendant, puis compare la table obtenue à une table uniforme de $2^{44}$ bits. Le témoin lit les huit adresses d’un cube de dimension trois et calcule leur parité avec sept portes XOR. [Énoncé gelé](../../../laboratoire/01_PROBLEM/cycle-0009/spec.md) · [Résultat à 44 variables](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009.md)

**Transfert et calcul.** L’opération commune consiste à choisir un test qui élimine toute la partie de faible degré. Sur le cube booléen, on remplace le test en cosinus par la somme modulo deux des huit valeurs. Toute fonction d’une porte a degré au plus deux sur le corps à deux éléments, et l’ajout d’un masque affine conserve ce plafond. Sur les huit sommets, un monôme constant égal à un, un monôme linéaire et un produit de deux variables distinctes valent un respectivement 8, 4 et 2 fois. Leur parité est donc exactement nulle, ainsi que celle de toute somme de tels termes. Pour une table uniforme, retourner un seul des huit bits apparie les tables de parité paire et impaire. L’écart des probabilités d’acceptation vaut ainsi $1/2-0=1/2$. Cette annulation exacte retrouve le témoin du cycle. L’étape de concentration propre aux gaussiennes y est superflue. [Contrôle du laboratoire sur les fonctions distinctes](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0009-contradiction.md)

**Limite.** Le cycle demande des longueurs admissibles arbitrairement grandes pour chaque couple fixé $(c,\beta)$. Lorsque le budget intérieur croît, trois variables peuvent déjà produire un monôme cubique de parité impaire sur ce cube. La borne en requêtes de gradient ne fournit alors ni plafond de degré pour les circuits admis ni coût de construction d’un distingueur booléen aux longueurs requises. Le niveau du cycle et sa question asymptotique restent inchangés.

## Contrôles et portée du verdict

Lecture ciblée du texte paginé, avec retour à l’image des pages PDF 1, 2, 50, 52 et 53 pour les hypothèses, les sens des bornes et l’événement séparateur. La contre-lecture a distingué l’annulation en moyenne de M1 et l’annulation identique sur le cube. Une énumération locale des 128 polynômes multilinéaires en trois variables de degré au plus deux donne zéro restriction de parité impaire. Sur les 256 tables des trois variables, 128 ont une parité impaire. Ce calcul vérifie le témoin fini indépendamment des poids des fonctions intérieures.

L’index officiel fourni associe l’entrée `ComparatorChallenges/LogConcaveQuery.json` à la déclaration Lean `OAI.LogConcaveSampling.exact_source_main`. Le contrôle s’est limité à cette entrée, sans consultation d’un reçu de compilation tierce ni compilation locale. La relecture du manuscrit et le calcul sur le cube ont été réalisés par un seul lecteur. **Verdict — La technique du degré explique le certificat de distinction fini de CYC-0009. Son extension aux budgets croissants reste ouverte.**

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où les auteurs emploient ces travaux. [M1, p. 53–55](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Subpolynomial-query-complexity-for-well-conditioned-log-concave-sampling-September-26-2026/article.pdf#page=53).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Yin Tat Lee, Ruoqi Shen et Kevin Tian, *Structured logconcave sampling with a restricted Gaussian oracle* | 2021 | M1, p. 3 et 43. L’alternance entre ajout de bruit et tirage conditionnel sert de cadre à l’échantillonnage. | à verser |
| Yongxin Chen, Sinho Chewi, Adil Salim et Andre Wibisono, *Improved analysis for a proximal algorithm for sampling* | 2022 | M1, p. 3 et 43. L’analyse fonctionnelle de la chaîne proximale fournit le cadre de la contraction, redémontrée pour la variable bruitée. | à verser |
| Michael S. Albergo, Nicholas M. Boffi et Eric Vanden-Eijnden, *Stochastic interpolants: A unifying framework for flows and diffusions* | 2025 | M1, p. 3 et 8. La vitesse conditionnelle de l’interpolation gaussienne fournit le transport entre deux lois lissées. | à verser |
| Yang Song, Jascha Sohl-Dickstein, Diederik P. Kingma, Abhishek Kumar, Stefano Ermon et Ben Poole, *Score-based generative modeling through stochastic differential equations* | 2021 | M1, p. 3. Le flot de probabilité est l’un des précédents de la représentation par une vitesse conditionnelle. | à verser |
| Radosław Adamczak et Paweł Wolff, *Concentration inequalities for non-Lipschitz functions with bounded derivatives of higher order* | 2015 | M1, p. 4 et 9. Les inégalités d’ordre supérieur relient les dérivées à des bornes de covariance des tenseurs. | à verser |
| Michael Anshelevich, *Appell polynomials and their relatives* | 2004 | M1, p. 9. Les polynômes multivariés dont les dérivées inférieures sont centrées servent au contrôle des cumulants. | à verser |
| Pravesh K. Kothari et Jacob Steinhardt, *Better agnostic clustering via relaxed tensor norms* | 2017 | M1, p. 4 et 9. Précédent pour le contrôle des covariances par normes tensorielles et dérivées centrées. | à verser |
| Dominique Bakry, Ivan Gentil et Michel Ledoux, *Analysis and Geometry of Markov Diffusion Operators* | 2014 | M1, p. 6. La méthode de courbure fournit les inégalités fonctionnelles pour les lois uniformément convexes. | à verser |
| Yi-An Ma, Tianqi Chen et Emily B. Fox, *A complete recipe for stochastic gradient MCMC* | 2015 | M1, p. 4 et 21. Une dérive à matrice antisymétrique préserve la loi jointe de position et d’impulsion. | à verser |
| Yin Tat Lee, Zhao Song et Santosh S. Vempala, *Algorithmic theory of ODEs and sampling from well-conditioned logconcave densities* | 2018 | M1, p. 24. La collocation polynomiale calcule simultanément les mises à jour d’une itération sur un intervalle. | à verser |
| Fan Chen, Sinho Chewi, Jianfeng Lu et Matthew S. Zhang, *Smoothed Picard Hamiltonian Monte Carlo* | 2026 | M1, p. 8, 24 et 45. Le lissage gaussien, l’approximation d’ordre élevé et l’appel récursif au tirage conditionnel sont adaptés au budget par exécution. | à verser |
| Sinho Chewi, Jaume de Dios Pont, Jerry Li, Chen Lu et Shyam Narayanan, *Query lower bounds for log-concave sampling* | 2024 | M1, p. 48. La réduction des requêtes adaptatives à un espace engendré par des puissances de matrice guide le minorant logarithmique. | à verser |
| Thomas A. Courtade, Max Fathi et Ashwin Pananjady, *Existence of Stein kernels under a spectral gap, and discrepancy bounds* | 2019 | M1, p. 20. Le noyau représentant une observable centrée par une divergence sert de point de comparaison pour construire le noyau de transport de l’observable modifiée. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Tester une preuve avec accès à une boîte noire|Tester une preuve avec accès à une boîte noire]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-139/README.md`](../../../fiches/openai-math-139/README.md)
