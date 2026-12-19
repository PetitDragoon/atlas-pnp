---
aliases:
  - "Famille 192 · La somme des corrélations linéaires peut dépasser tout multiple de la racine du degré"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-192/README.md"
---

# Famille 192 · La somme des corrélations linéaires peut dépasser tout multiple de la racine du degré

Statut — Prépublication d’OpenAI du 26 septembre 2026, un manuscrit  
Relevé — 2026-11-28  
Mots-clés — fonctions booléennes, coefficients de Fourier, degré polynomial réel, conjecture de Gopalan–Servedio, Gap-MCSP  
Concepts — borne, modele, asymptotique, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 33)

## Questions et réponses

**La somme des corrélations d’une sortie binaire avec ses entrées peut-elle dépasser tout multiple fixé de la racine du degré de son polynôme ?** Oui. Une observation de blocs de signes conserve plus de variance de leur somme que ne le laisserait prévoir le degré nécessaire pour décrire ses issues. Répéter ce gain puis prendre le signe d’une somme de scores donne un dépassement pour tout multiple fixé.

**Quelle borne universelle sur les coefficients de Fourier linéaires est réfutée ?** Pour tout $C>0$, une fonction booléenne sur un cube fini a une somme signée de coefficients de degré un supérieure à $C\sqrt{\deg f}$, où le degré est le degré polynomial réel. La somme des valeurs absolues dépasse également cette borne.

**Pourquoi les corrélations linéaires ne mesurent-elles pas l’avantage du test de parité à huit lectures ?** Sous des signes indépendants, le produit des huit signes a une corrélation nulle avec chacun d’eux. La parité est impaire pour 128 des 256 mots uniformes et toujours paire sous la loi masquée étudiée. Le test distingue ces lois avec un avantage de $1/2$.

## En mots simples

On donne le même poids à toutes les suites de signes et on mesure à quel point la réponse s’accorde avec chacun des signes. Pour que le total soit grand, on cherche à prédire leur somme sans devoir décrire toutes les entrées à la fois. Une observation indique parfois seulement qu’une valeur manque son intervalle, ce qui renseigne déjà sur la somme. On répète cette petite économie sur des blocs indépendants. À la fin, le signe de la somme des scores donne une réponse binaire qui dépasse le seuil choisi pour la somme des corrélations.

## Ce qui a débloqué

- **Familles** — probabilités, construction
- **Sphère de départ** — analyse
- **Transformation** — Suivre la variance de la somme des signes que conserve une observation, puis amplifier le rapport entre cette variance et le degré des indicatrices.
- **Sphère d’accueil** — probabilités
- **Outil** — Répéter une observation qui accroît d’un facteur strictement supérieur à un la variance conservée par unité de degré. — ancrage : « À chaque étape, le rapport entre la variance conservée et la borne de degré des indicatrices est multiplié par au moins \(1+\eta/m\). »
- **Hypothèse qui rend l’outil applicable** — La construction fixe un nombre impair de positions et une marge strictement positive avant l’itération. — ancrage : « Un entier impair \(m\geq3\) et une marge \(\eta>0\) sont fixés avant l’itération. »
- **Forme d’obstacle levé** — Il fallait obtenir le dépassement sur une sortie qui ne prend que deux valeurs. — ancrage : « Une fois ce rapport supérieur à \(4C^2\), prendre le signe d’une somme de scores indépendants donne la fonction du théorème. »
- **Ce que l’outil ne donne pas** — La construction garantit une dimension finie sans majorant utile en fonction du dépassement demandé.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 (p. 23), les comparaisons de l’introduction et les renvois probabilistes des §§2–5. Les deux travaux sur les arbres situent l’origine de la quantité conditionnelle et la construction la traite pour d’autres observations. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Unbounded-Violations-of-the-Square-Root-Degree-Bound-September-26-2026/Unbounded-Violations-of-the-Square-Root-Degree-Bound-September-26-2026.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| E. Blais, L.-Y. Tan et A. Wan, [An inequality for the Fourier spectrum of parity decision trees](https://arxiv.org/abs/1506.01055v1) | 2015 | [1], introduction. Précédent pour l’emploi de la somme conditionnelle des coordonnées dans le modèle des arbres à questions de parité. M1 adapte cette quantité à d’autres observations. | à verser |
| R. Durrett, [Probability: Theory and Examples](https://sites.math.duke.edu/~rtd/PTE/PTE5_011119.pdf) | 2019 | [2], §§2–3 et 5. Projection par espérance conditionnelle, limite centrale, convergence faible et intégrabilité uniforme justifient le passage des observations gaussiennes aux blocs finis. | à verser |
| N. Nisan et M. Szegedy, [On the degree of Boolean functions as real polynomials](https://doi.org/10.1007/BF01263419) | 1994 | [6], introduction, lemme 2.4 et corollaire 2.5 de la référence. L’influence totale donne la borne linéaire en degré qui reste valable pour la somme absolue. | à verser |
| R. O’Donnell et R. A. Servedio, [Learning monotone decision trees in polynomial time](https://doi.org/10.1137/060669309) | 2007 | [8], introduction. Le contrôle par la variance de la somme conditionnelle sur des sous-cubes précède le choix de cellules décrites par des indicatrices de degré borné. | à verser |

## Résultat

**Verdict — Aucun appui établi à une conclusion des agents sur P/NP.** M1 réfute une borne universelle sur les corrélations d’une fonction booléenne. Dans le test du laboratoire qui s’en rapproche le plus, les huit corrélations linéaires sont toutes nulles, alors que le test distingue les deux distributions avec un avantage de \(1/2\).

## Le résultat du manuscrit

On donne à une fonction \(f\) une entrée de \(n\) signes indépendants et équiprobables. Son coefficient \(\widehat f(\{i\})=\mathbb E[f(X)X_i]\) est la probabilité que sa réponse coïncide avec le signe \(i\), moins la probabilité qu’elle lui soit opposée. La somme de ces coefficients mesure donc l’accord de la réponse avec la somme des entrées. Elle vaut au plus \(\sqrt n\). Gopalan et Servedio demandaient si l’on pouvait remplacer \(n\) par le degré \(d\) du polynôme multilinéaire réel qui représente exactement \(f\). [M1, p. 1, introduction]

**Pour tout réel \(C>0\), il existe un entier fini \(n\geq 1\) et une fonction non constante \(f:\{-1,1\}^n\to\{-1,1\}\) tels que**
\[
\sum_{i=1}^{n}\widehat f(\{i\})>C\sqrt{\deg(f)}.
\]
La construction dépasse le seuil avec la somme **signée**. Le rapport avec \(\sum_i|\widehat f(\{i\})|\) au numérateur est donc lui aussi non borné. La borne linéaire \(\sum_i|\widehat f(\{i\})|\leq d\) reste valable. En combinant les bornes, tout témoin doit satisfaire \(d>C^2\) et \(n>C^2d\). Le manuscrit ne donne pas de majorant utile de la dimension nécessaire en fonction de \(C\). [M1, p. 1, théorème 1.1 et paragraphe suivant ; p. 2, borne par l’influence totale] [Manuscrit M1, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Unbounded-Violations-of-the-Square-Root-Degree-Bound-September-26-2026/Unbounded-Violations-of-the-Square-Root-Degree-Bound-September-26-2026.pdf)

**Pourquoi le dépassement s’amplifie.** Révéler \(m\) valeurs parmi \(m+1\) entrées indépendantes de variance un laisse une unité de variance inexpliquée dans leur somme lorsque les \(m\) positions sont fixées d’avance. M1 construit une observation plus informative. Une entrée choisit l’une des \(m\) autres. Si cette entrée choisie est la seule à manquer son intervalle, l’observation signale simplement cet événement. Pour des intervalles bien choisis, la variance conditionnelle de la somme y est strictement inférieure à un. Pourtant, par soustraction du cas où toutes les entrées testées sont dans leur intervalle, l’indicatrice de l’événement s’écrit comme une somme de termes utilisant chacun au plus \(m\) coordonnées. [M1, p. 5–6, § 3.1 et identité (3) ; p. 7, lemme 3.2]

Un entier impair \(m\geq3\) et une marge \(\eta>0\) sont fixés avant l’itération. Le passage des gaussiennes à des blocs finis de signes préserve le gain pour des blocs assez grands. À chaque étape, le rapport entre la variance conservée et la borne de degré des indicatrices est multiplié par au moins \(1+\eta/m\). Une fois ce rapport supérieur à \(4C^2\), prendre le signe d’une somme de scores indépendants donne la fonction du théorème. La taille des blocs peut changer à chaque étape. Les sections 2 et 3 contiennent la preuve complète. La section 4 varie l’information révélée, la section 5 autorise un coût moyen de degré, et les annexes A et B donnent d’autres choix gaussiens. [M1, p. 4–5, lemme 2.2 et proposition 2.3 ; p. 8, § 3.3 ; p. 13, théorème 5.2 ; p. 19 et 23, conclusions des annexes]

## Les faits du laboratoire

Au cycle 9, le circuit extérieur lit une table de \(N=2^{44}\) bits. Pour les paramètres \(c=1\) et \(\beta=1/4\), le laboratoire tire uniformément une fonction distincte calculable avec au plus une porte, puis lui ajoute modulo deux un masque affine aléatoire indépendant. Sept portes XOR calculent la parité de huit valeurs de la table. Le test distingue cette loi de celle d’une table uniforme avec un avantage de \(1/2\). Ce témoin réfute l’assertion renforcée à *chaque* longueur admissible. L’assertion portant sur des longueurs favorables arbitrairement grandes reste ouverte. [Rapport du cycle 9](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009.md) · [Mémoire des réfutations, C-088](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md)

## Calcul de transfert

L’objet commun est une fonction des bits d’une table. La traduction se voit sur les huit adresses obtenues en faisant varier trois entrées et en fixant les autres à zéro. Si \(Y_j=(-1)^{t_j}\) code le bit de table \(t_j\), le signe de leur parité est \(g(Y)=\prod_{j=1}^{8}Y_j\). Cette même parité donne le coefficient cubique du polynôme de la fonction intérieure sur \(\mathbb F_2\), dont le cycle 22 cherche à mesurer la fréquence parmi les fonctions de petit circuit. [Énoncé du cycle 22](../../../laboratoire/01_PROBLEM/cycle-0022/spec.md)

Sous la loi uniforme, chacun des huit coefficients linéaires de \(g\) vaut \(\mathbb E[g(Y)Y_i]=\mathbb E[\prod_{j\ne i}Y_j]=0\). L’énumération donne **128 mots de parité impaire sur 256**. Sous la loi masquée du cycle 9, la restriction aux trois entrées est un polynôme de degré au plus deux sur \(\mathbb F_2\). Chacun de ses monômes vaut un un nombre pair de fois sur les huit adresses. L’énumération des 128 polynômes possibles de degré au plus deux confirme que **zéro** a une table de parité impaire. On retrouve ainsi l’avantage \(128/256-0=1/2\), avec une somme de coefficients linéaires exactement nulle.

Pour transférer M1 au cycle 22, il faudrait contrôler cette parité de huit bits sous la loi uniforme **sur les fonctions distinctes du budget de portes prescrit**. Pour la piste de magnification de Gap-MCSP, il faudrait en outre une borne de taille contre **tout** circuit extérieur correct sur la promesse, au seuil \(N^{1+\varepsilon}\) pour un même \(\varepsilon>0\) et aux longueurs requises. L’existence dans M1 d’une fonction à forte somme linéaire sous la loi uniforme du cube ne fournit aucune de ces deux estimations. [Bilan du cycle 22](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0022.md) · [Obligation de magnification du cycle 5](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0005.md)

## Portée des contrôles

Les 23 pages de `M1.txt`, annexes comprises, ont été lues avec vérification de la pagination. Les pages PDF 1, 2, 4 à 8 et 13 de `M1.pdf` ont aussi été examinées en rendu à 200 dpi. La contre-lecture a porté sur la somme signée, le sens strict de l’inégalité, l’ordre des choix de \(C\), de \(m\) et des tailles de blocs, puis sur le changement de loi dans le rapprochement local. Les deux énumérations ci-dessus ont été recalculées. Elles vérifient le test de parité à huit bits ; la construction amplifiée de M1 n’a pas été reproduite numériquement.

L’index officiel `formalization.yaml` fourni ne recense aucune déclaration Lean pour M1. Aucune compilation par un tiers n’est attestée dans les pièces consultées et aucune compilation locale n’a été effectuée. Cette contre-lecture est celle d’un seul lecteur. Un audit indépendant reste à faire.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-192/README.md`](../../../fiches/openai-math-192/README.md)
