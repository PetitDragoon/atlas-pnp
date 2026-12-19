---
aliases:
  - "Famille 380 · Trouver un optimum linéaire et mesurer le chemin entre deux sommets"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-380/README.md"
---

# Famille 380 · Trouver un optimum linéaire et mesurer le chemin entre deux sommets

Statut — Deux prépublications d’OpenAI, lecture ciblée et contre-lecture des énoncés. Certificat de coupe et contre-exemple booléen vérifiés en arithmétique exacte.  
Relevé — 2026-11-28  
Mots-clés — OpenAI, famille 380, programmation linéaire, Smale, Hirsch, diamètre, simplexe, Farkas, intégralité, glace, 3-SAT, CYC-0020  
Concepts — modele, borne, verification, transfert, barriere
Repasse — 2026-12-03, GPT (repasse complète, lot 52)

## Questions et réponses

**Comment trouver le meilleur point autorisé quand suivre les arêtes peut demander trop de pas ?** Quand l’optimum est fini, les coefficients explicites permettent de chercher directement un point et des poids sur les contraintes qui en certifient l’optimalité. Dans les exemples du second manuscrit, les deux sommets extrêmes sont connus et un trajet entre eux reste long même si un pas peut traverser une face de petite dimension.

**Comment concilier un algorithme fortement polynomial d’optimisation et un diamètre superpolynomial ?** M1 borne le nombre d’opérations à partir des coefficients explicites. M2 borne le nombre de déplacements entre sommets lorsqu’un pas doit rester dans une face de petite dimension. L’algorithme de M1 peut travailler directement avec les contraintes et les certificats.

**Pourquoi un système linéaire réalisable peut-il provenir d’une 3-CNF insatisfaisable ?** Les huit clauses sur trois variables, une par combinaison de signes, excluent toutes les affectations booléennes. Leur traduction en huit inégalités admet pourtant $(1/2,1/2,1/2)$, chaque somme valant $3/2$. La relaxation clause par clause ne garantit donc pas l’intégralité.

## En mots simples

On cherche le point qui donne la plus grande valeur tout en respectant chaque contrainte. En se déplaçant de sommet en sommet, on peut devoir faire un très long chemin, même si on connaît déjà sa destination. Les coefficients des contraintes permettent aussi de vérifier la valeur atteinte en additionnant les contraintes avec des poids convenables. Sur certains exemples, cette addition suffit à prouver que le sommet annoncé est bien le meilleur. Si le problème impose des choix entiers, un point à coordonnées fractionnaires peut toutefois respecter chaque inégalité.

## Ce qui a débloqué

- **Familles** — optimisation, construction
- **Sphère de départ** — optimisation (programmation linéaire)
- **Transformation** — M1 cherche lequel de deux sous-espaces orthogonaux contient un vecteur non négatif dont la dernière coordonnée est strictement positive. M2 construit séparément des polytopes où chaque trajet entre certains sommets exige de nombreux déplacements sur de petites faces.
- **Sphère d’accueil** — algèbre (sous-espaces et supports des témoins), géométrie et topologie (faces de polytopes)
- **Outil** — M1 retrouve un témoin exact par algèbre linéaire après réduction de son support. — ancrage : « Sur le support minimal restant, l’algèbre linéaire récupère un générateur exact. »
- **Hypothèse qui rend l’outil applicable** — Les coefficients de l’objectif et de chaque contrainte linéaire sont donnés explicitement. — ancrage : « Le problème est de maximiser $c^\top x$ sous $Ax\le b$, avec $m$ inégalités, $n$ variables réelles et les coefficients de $A,b,c$ donnés explicitement. »
- **Forme d’obstacle levé** — Il fallait prouver qu’un point est optimal même lorsque tout trajet autorisé depuis le sommet opposé est long. — ancrage : « On certifie ainsi l’optimum sans parcourir le chemin dont le manuscrit minore la longueur. »
- **Ce que l’outil ne donne pas** — Le certificat concerne le système réel fourni. Dans la relaxation clause par clause, un point fractionnaire peut satisfaire les inégalités d’une formule sans modèle booléen.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits M1 et M2 et les passages qui citent ces travaux dans les arguments. Le [relevé complet](../../../laboratoire/02_LITERATURE/optimisation-lineaire-diametre-polytopes-travaux-anterieurs.md) réunit 46 travaux distincts et indique, pour chaque emploi, le manuscrit, la référence et la page. [M1, p. 51–58](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strongly-polynomial-linear-programming-November-24-2026/paper.pdf#page=51) · [M2, p. 57](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/paper.pdf#page=57)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| J. Farkas, *Theorie der einfachen Ungleichungen* | 1902 | M1, réf. 53, p. 5 et 10. Garantit l’existence d’un témoin non négatif du côté primal ou du côté orthogonal. | à verser |
| A. Frank et É. Tardos, *An application of simultaneous Diophantine approximation in combinatorial optimization* | 1987 | M1, réf. 57, p. 8 et 19. Fournit l’approximation simultanée qui préserve les signes des petites combinaisons entières lors de l’arrondi. | à verser |
| A. K. Lenstra, H. W. Lenstra Jr. et L. Lovász, *Factoring polynomials with rational coefficients* | 1982 | M1, réf. 95, p. 8 et 20. Trouve un vecteur court du réseau associé aux approximations simultanées des logarithmes. | à verser |
| M. Grötschel, L. Lovász et A. Schrijver, *Geometric algorithms and combinatorial optimization* | 1988 | M1, réf. 71, p. 11. Décide la faisabilité des tests auxiliaires dont les coefficients rationnels ont une écriture courte.<br>M1, réf. 71, p. 13, 20 et 32. Borne les tailles binaires et transforme un oracle de séparation en optimisation exacte pour le choix des prix. | à verser |
| A. Soleymani et G. Farina, *A quasipolynomial algorithm for ℓ∞ contractions* | 2026 | M1, réf. 131, p. 9 et 26. Amplifie récursivement une indication de signe en repondérant les réponses.<br>M1, réf. 131, p. 39. Ramène la recherche d’un petit résidu d’une application non expansive au cas d’une contraction. | à verser |
| I. S. Reed et G. Solomon, *Polynomial codes over certain finite fields* | 1960 | M2, réf. 11, p. 24. Étiquette les objets en évaluant des polynômes dont deux distincts coïncident en peu de positions. | à verser |
| V. Klee et D. W. Walkup, *The d-step conjecture for polyhedra of dimension d<6* | 1967 | M2, réf. 5, p. 53. Ajoute une dimension au-dessus d’une facette sans raccourcir la distance entre les deux sommets distingués. | à verser |

## Résultat

**[Source]** Les deux manuscrits datent du 24 novembre 2026. *Strongly polynomial linear programming* donne un algorithme qui calcule un optimum à partir des coefficients des contraintes. *Superpolynomial graph diameter of simple polytopes* construit des exemples où se déplacer d’un sommet à l’autre prend un nombre superpolynomial de pas, même si les deux extrémités sont connues. La fiche examine quelle opération concerne notre laboratoire lorsqu’il cherche une orientation de glace ou une affectation de 3-SAT. [Catalogue local, entrée 380](../../../laboratoire/02_LITERATURE/openai-math/catalogue.json) · [Catalogue original figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/CONTENTS.md#family-380)

## Premier manuscrit — calculer un certificat

**[Source M1, théorème 1, p. 1]** Le problème est de maximiser $c^\top x$ sous $Ax\le b$, avec $m$ inégalités, $n$ variables réelles et les coefficients de $A,b,c$ donnés explicitement. Le même programme déterministe traite toutes les dimensions. Le nombre de pas est polynomial en $m,n$ dans un modèle comptant arithmétique scalaire exacte, comparaisons et travail de contrôle. Pour des données rationnelles, les nombres intermédiaires ont une longueur binaire polynomiale en la longueur binaire totale de l’entrée. La distinction importe dès qu’un coefficient comporte beaucoup de chiffres. [*Strongly polynomial linear programming*, p. 1, §3.4 p. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strongly-polynomial-linear-programming-November-24-2026/paper.pdf)

| [Source M1, théorème 1] Situation | Réponse vérifiable |
|---|---|
| Optimum fini | Un point $x$ et des multiplicateurs $y\ge0$. Les marges $s=b-Ax$ satisfont $s\ge0$, $A^\top y=c$, $s^\top y=0$ et $s+y>0$ coordonnée par coordonnée. |
| Objectif non borné supérieurement | Un point réalisable $x$ et une direction $r$ telle que $Ar\le0$ et $c^\top r>0$. |
| Contraintes incompatibles | Des poids $y\ge0$ avec $A^\top y=0$, $b^\top y<0$ et au plus $1+\operatorname{rang} A$ poids non nuls. Additionner les inégalités avec ces poids donne $0\le b^\top y<0$. |

**[Source M1, p. 2, §3.2–3.3 p. 11–12, théorème 4 p. 16]** Pour décider la faisabilité, les auteurs placent les marges homogénéisées dans un espace et les multiplicateurs dans son orthogonal. Ils cherchent lequel contient un vecteur non négatif dont la dernière coordonnée est strictement positive. Des changements d’échelle rendent visibles certains signes. Des approximations courtes des logarithmes de valeurs absolues de mineurs préservent les comparaisons nécessaires aux requêtes. Une fois le côté identifié, l’algorithme essaie d’annuler les coordonnées une à une en gardant un témoin possible. Sur le support minimal restant, l’algèbre linéaire récupère un générateur exact. La phrase « Recover a witness circuit at the last coordinate » situe l’étape qui produit le certificat. [M1, §3.3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strongly-polynomial-linear-programming-November-24-2026/paper.pdf#page=12)

## Second manuscrit — compter des déplacements autorisés

**[Source M2, théorème 1.1, p. 1]** Fixons une fonction entière positive $s(n)=n^{o(1)}$. Pour tout $n$ assez grand, les auteurs construisent un polytope rationnel borné simple, avec exactement $n$ facettes et une dimension $n^{o(1)}$. Un déplacement joint deux sommets d’une même face de dimension au plus $s(n)$. Le diamètre, maximum sur les couples de sommets du nombre minimal de déplacements, est $n^{\omega(1)}$ et dépasse donc toute puissance fixe de $n$. La famille peut dépendre de la fonction $s$ choisie. Avec $s(n)=1$, le déplacement suit une arête. Pour un objectif linéaire d’étendue $\Delta>0$ choisi dans la construction et chaque constante $0<\alpha<1$, même le couple le plus proche parmi ceux d’écart d’objectif au moins $n^{-\alpha}\Delta$ exige un nombre superpolynomial de pas. [*Superpolynomial graph diameter of simple polytopes*, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/paper.pdf#page=1)

**[Source M2, §1.2 p. 2–3 et §2 p. 4–5]** La construction force des changements de direction au passage de certains niveaux d’un objectif, puis imbrique des passages coûteux dans des intervalles disjoints. Les variables auxiliaires partagées limitent le nombre d’inégalités nécessaires. La borne compte les passages même si le trajet revient en arrière. La réalisation bornée, simple et rationnelle est traitée au lemme 2.2. [M2, §2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/paper.pdf#page=4)

**[Contre-lecture, M2, corollaire 14.3, p. 55–56]** Dans les exemples de la forme $z\ge0,\ Bz\le\mathbf 1$, la matrice rationnelle $B$ est inversible, symétrique, strictement positive et doublement stochastique. Pour l’objectif $\sum_i z_i$, le minimiseur est $\mathbf 0$ et le maximiseur est $\mathbf 1$, tous deux uniques et à distance superpolynomiale sous les déplacements permis. **[Vérification algébrique]** En dimension $d$, sommer les lignes donne $\sum_i z_i\le d$. À l’égalité, les $d$ marges non négatives sont nulles. L’inversibilité et $B\mathbf 1=\mathbf 1$ donnent alors $z=\mathbf 1$. On certifie ainsi l’optimum sans parcourir le chemin dont le manuscrit minore la longueur. [M2, corollaire 14.3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/paper.pdf#page=55)

## Test du transfert à la glace et à 3-SAT

**[Verdict]** Le premier manuscrit éclaire le refus du flot sur la glace par un certificat court et vérifiable. Le second borne le coût d’une marche géométrique imposée. L’intégralité nécessaire pour décider 3-SAT demeure à établir.

**[Résultat du laboratoire, CYC-0020]** En période deux, la glace comporte 16 sites et 32 liaisons. Le témoin du cycle fixe d’abord `0=0, 4=1, 8=1, 12=0`. La propagation locale et les bilans des six tranches laissent passer la lecture supplémentaire `16=1`. Une coupe à huit liaisons impose pourtant exactement quatre sorties, alors que cette lecture en fixe cinq. Le flot refuse. Le rejeu de `temoin_periode_deux()` retrouve 16 orientations à la racine, les mêmes 16 après `16=0`, et aucune après `16=1`. [[2 - Constatations du laboratoire/2026-11-28-glace-apres-propagation|Fiche du cycle]] · [Énumération et flot rejoués](../../../experiences/temoin_glace_periode_deux.py) · [Registre C-205](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-205)

**[Test exact de la forme du certificat M1]** Pour la liaison $e$, la variable $u_e\in[0,1]$ représente le sens du site A vers le site B. Chaque site impose une somme de ses quatre variables égale à 2. Sur la région `{1,2,4,7,8,11,13,14}`, prendre le bilan dans le sens $\le$ aux sites A et dans le sens opposé aux sites B. La somme des huit lignes donne

$$-u_0+u_4+u_8-u_{12}+u_{16}-u_{20}-u_{24}+u_{28}\le0.$$

**[Recalcul]** Sur les cinq valeurs imposées, les cinq premiers termes totalisent 3. Les trois autres totalisent au moins $-2$ par les bornes de boîte. Le membre de gauche vaut donc au moins 1. En additionnant explicitement aux huit bilans cinq bornes d’observation et trois bornes de boîte avec des poids unitaires, le contrôle Python a obtenu **32 coefficients nuls et un second membre égal à $-1$**. C’est un certificat de Farkas lisible sur l’instance d’origine. Le script du laboratoire rejoue indépendamment le dénombrement et vérifie les solutions positives. [Construction des 32 liaisons](../../../experiences/reseau_glace.py) · [Région et lectures du témoin](../../../experiences/temoin_glace_periode_deux.py)

**[Contre-exemple de transfert à 3-SAT]** Sur trois variables, prendre les huit clauses obtenues en donnant successivement chaque combinaison de signes aux trois littéraux. Chaque affectation booléenne rend fausse exactement une clause. Pour traduire une clause en inégalité, remplaçons un littéral positif par $x_i$, un littéral négatif par $1-x_i$, et exigeons une somme au moins égale à 1. L’énumération des huit affectations donne **zéro modèle**. Le contrôle en fractions exactes donne **$3/2$ pour chacune des huit sommes** au point $(1/2,1/2,1/2)$. La relaxation est donc réalisable, et un certificat d’incompatibilité du type de M1 y est impossible. Le contre-exemple réfute précisément la traduction clause par clause. [[2 - Constatations du laboratoire/2026-11-28-solveur-quotas-et-branchements|Comparaison avec les hypothèses de représentation du solveur à quotas]]

**[Inférence pour P contre NP]** Une voie vers un algorithme polynomial de 3-SAT exigerait ici une construction uniforme, de coût et de taille binaire polynomiaux, d’un système rationnel réalisable exactement quand la formule possède un modèle booléen. Le point fractionnaire ci-dessus localise l’obligation manquante. Dans l’autre direction, le diamètre de M2 borne une marche entre sommets dont le point de départ et les pas autorisés sont fixés. Pour séparer P de NP, il faudrait un minorant sur tous les algorithmes de décision d’un langage de NP. Le même exemple de M2 accepte un certificat d’optimalité obtenu par somme des contraintes.

## Étendue de la vérification

**[Contrôle effectué]** Les deux PDF correspondent en taille et en empreinte d’objet aux manuscrits de la révision `3344da59991ed94f9ba711217b29c1d760badfa6` du catalogue local. M1 a 58 pages et M2 en a 57. Lecture ciblée du texte de M1 p. 1–3, des passages sur le choix du côté et les certificats p. 10–13, du théorème 4 p. 16 et de la conclusion de son algorithme de prix p. 32. Pour M2, lecture du théorème 1.1, des étapes de construction p. 2–5 et du corollaire 14.3 p. 55–56. Contrôle visuel sur rendus à 205 ppp des pages 1 et 12 de M1 et 1, 55 et 56 de M2, dont les seuils, signes et quantificateurs cités. Les expériences locales portent sur la coupe et la relaxation de 3-SAT. La lecture ciblée laisse hors audit les démonstrations intégrales, l’implémentation asymptotique et les applications de M1 à la programmation quadratique et aux jeux.

**[Portée Lean]** La notice, les deux comparateurs et le manifeste ont été lus. Les cibles de faisabilité et d’optimisation de M1 portent sur des **rationnels**, avec au moins une variable et une contrainte. Pour un optimum fini, le comparateur exige des solutions primale et duale de même valeur. La complémentarité stricte et les réels arbitraires sont des affirmations du manuscrit. Pour M2, le comparateur expose le diamètre par arêtes, les déplacements sur petites faces, l’écart d’objectif et la borne à dimension et excès de facettes prescrits. Le manifeste désigne des fichiers de preuves distincts des cibles de comparaison. La présente lecture ne comprend ni recompilation Lean, ni vérification indépendante des preuves importées. [Notice 380](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/380.md) · [Comparateur de programmation linéaire](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/LinearProgramming.lean#L127-L171) · [Comparateur de Hirsch](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/Hirsch.lean#L108-L160) · [Manifeste](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Liaisons

- éprouve : [[2 - Constatations du laboratoire/2026-11-28-glace-apres-propagation|Glace Ih après propagation locale jusqu’à stabilisation]] (certifie par une inégalité linéaire le refus du flot dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-380/README.md`](../../../fiches/openai-math-380/README.md)
