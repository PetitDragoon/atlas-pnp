---
aliases:
  - "Famille 004 · Chercher un zéro rationnel et vérifier un témoin booléen"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-004/README.md"
---

# Famille 004 · Chercher un zéro rationnel et vérifier un témoin booléen

Statut — Deux prépublications d’OpenAI, lecture ciblée par un seul lecteur  
Relevé — 2026-11-28  
Mots-clés — dixième problème de Hilbert, rationnels, indécidabilité, courbes elliptiques, 3-SAT  
Concepts — decision, transfert, verification, borne, oracles
Repasse — 2026-12-02, GPT (repasse complète, lot 16)

## Questions et réponses

**Peut-on toujours décider si un polynôme entier admet un zéro rationnel, même quand la recherche de fractions ne donne aucun témoin ?** Une procédure qui répondrait dans tous les cas rationnels permettrait de décider aussi l’existence d’un zéro entier. Chaque échec d’un des tests finis serait détectable avec cette procédure, tandis que l’énumération trouverait un zéro entier s’il en existe un.

**Quel est le domaine des témoins dans le problème indécidable du zéro d’un polynôme entier ?** On cherche un tuple de rationnels, avec un nombre de variables fourni par l’entrée. Énumérer les fractions finit par trouver tout témoin existant, sans garantir un arrêt pour les entrées négatives.

**Que conserve la traduction porte par porte lorsqu’on impose des inconnues booléennes ?** Les entrées fixent de façon unique les valeurs intermédiaires du circuit. Sur des bits, la recherche des entrées est finie, et l’indécidabilité sur les rationnels ne détermine pas son coût.

## En mots simples

On peut essayer les fractions une par une jusqu’à trouver une solution. Si aucune ne convient, cette recherche peut durer indéfiniment. Supposons pourtant que l’on sache répondre à coup sûr pour les fractions. On pourrait alors chercher en parallèle une solution entière et un test fini qui échoue. L’une des deux recherches donnerait toujours la réponse à un problème entier déjà reconnu indécidable.

## Ce qui a débloqué

- **Familles** — réduction, contradiction
- **Sphère de départ** — logique et preuve
- **Transformation** — Transformer l’existence d’un zéro entier en une suite de conditions finies interrogeables sur les rationnels.
- **Sphère d’accueil** — théorie des nombres
- **Outil** — Mettre en concurrence la recherche d’un zéro entier et celle d’un test négatif. — ancrage : « On peut alors chercher en parallèle un zéro entier et un test qui échoue. »
- **Hypothèse qui rend l’outil applicable** — La procédure supposée répond pour chaque test rationnel fini. — ancrage : « Avec un oracle décidant l’existence de zéros rationnels, chaque test demande un nombre fini d’appels. »
- **Forme d’obstacle levé** — Faire aboutir aussi la recherche dans un cas entier négatif. — ancrage : « L’existence d’un zéro **entier** de \(f\) équivaut à la réussite de **tous** les tests. »
- **Ce que l’outil ne donne pas** — La restriction à des inconnues binaires admet une recherche finie.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict — Aucun appui nouveau à une conclusion de complexité du laboratoire.** Le cycle 18 et le premier manuscrit utilisent le même principe pour traduire un circuit en contraintes. L’indécidabilité annoncée pour les équations à inconnues rationnelles laisse ouverte la question du temps nécessaire quand chaque inconnue est un bit.

## Ce que disent les deux manuscrits

**M1.** L’entrée est une description finie d’un polynôme à coefficients entiers, avec un nombre de variables \(n\) qui fait partie de l’entrée. On demande s’il existe un \(n\)-uplet de rationnels qui l’annule. Le théorème 1.1 affirme qu’aucun algorithme ne peut terminer avec la bonne réponse pour toute entrée. L’énumération des fractions finit par trouver un témoin dans chaque cas positif. La difficulté est de pouvoir aussi conclure dans tous les cas négatifs. [M1, p. 3, théorème 1.1]. [Hilbert’s tenth problem over the rational numbers, 6 octobre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026/main.pdf)

Pour tout polynôme non constant \(f\), M1 construit une suite effective de tests finis. L’existence d’un zéro **entier** de \(f\) équivaut à la réussite de **tous** les tests. Avec un oracle décidant l’existence de zéros rationnels, chaque test demande un nombre fini d’appels. On peut alors chercher en parallèle un zéro entier et un test qui échoue. L’une des recherches aboutit, ce qui déciderait le problème entier. C’est une réduction de Turing. [M1, p. 5, (1.1), et p. 17, fin de la preuve du théorème 1.1].

M1 attribue au problème rationnel le degré de Turing \(0'\), celui du problème de l’arrêt. Il conserve ce degré pour les polynômes de degré total au plus quatre, y compris sous la présentation par une liste non vide de quadratiques de degré au plus deux dont on somme les carrés. Le nombre de variables, la longueur de la liste et la hauteur des coefficients peuvent croître. Le passage du problème rationnel général à ces formes restreintes transforme chaque instance en une seule instance équivalente. L’argument entier-vers-rationnel ne donne pas cette dernière propriété. [M1, p. 56–57, corollaire 7.1].

**M2.** Pour toute courbe elliptique \(E/\mathbb Q\) ayant un point rationnel d’ordre deux, supposons que \(s_2(E)\), le corang sur \(\mathbb Z_2\) du groupe de Selmer associé à toutes les puissances de deux, vaille zéro ou un. Alors le rang du groupe des points rationnels et l’ordre d’annulation en \(s=1\) de la fonction \(L(E,s)\) valent tous deux \(s_2(E)\), et le groupe de Tate–Chafarevitch est fini. Tous les types de réduction en 2 sont admis. L’hypothèse porte sur le corang du groupe complet. Connaître seulement un rang de Mordell–Weil au plus un ne suffit pas à l’appliquer. [M2, p. 2, théorème 1.1, et p. 4–5, lemme 2.1]. [A pointwise 2-converse for elliptic curves with rational two-torsion, 7 octobre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-pointwise-2-converse-for-elliptic-curves-with-rational-two-torsion-October-7-2026/paper.pdf)

M1 utilise M2 à un endroit précis. Pour certaines courbes auxiliaires, M1 vérifie que le corang est compris entre zéro et un, puis applique M2 pour obtenir la finitude du groupe de Tate–Chafarevitch. L’accouplement de Cassels–Tate permet ensuite à M1 de réaliser une classe donnée par un point rationnel dont l’abscisse appartient à la classe de carrés voulue. [M1, p. 23–24, lemme 3.4].

## Ce qui se transfère au cycle 18

**Fait du laboratoire.** Le cycle 18 construit en temps polynomial un montage à deux lampes équilibrées à partir d’une formule \(F\) de 3-SAT. Les contraintes de chaque porte imposent une unique valeur à sa sortie. Le nombre de modèles complets où les deux lampes sont allumées est exactement le nombre de solutions de \(F\). Un décideur polynomial de la coïncidence sur tous les montages promis existe si et seulement si P = NP. [Démonstration et coût en bits du cycle 18](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Inférence et test.** La traduction porte par porte de M1 conserve, elle aussi, l’unicité des valeurs intermédiaires [M1, p. 57]. Pour adapter cette traduction à une porte ET de sortie imposée à 1, écrivons

\[
Q(x,y,z)=(x^2-x)^2+(y^2-y)^2+(z-xy)^2+(z-1)^2 .
\]

Sur les huit triplets binaires, le calcul exact trouve un seul zéro, \((1,1,1)\). Sur les rationnels, la positivité des carrés impose aussi l’annulation de chaque terme et les deux premiers forcent \(x,y\in\{0,1\}\). Si on les retire, \((2,\tfrac12,1)\) donne zéro pour la somme restante, alors que \(Q(2,\tfrac12,1)=65/16\). Les équations de bit précisent donc exactement quelle restriction on introduit.

Une formule sur \(n\) bits admet une recherche exhaustive en \(2^n\) affectations et chaque affectation a une longueur connue. Pour les équations rationnelles générales de M1, une borne calculable, en fonction de l’entrée, sur la longueur d’au moins un témoin de chaque instance positive donnerait déjà un décideur par recherche finie. L’indécidabilité de la classe générale ne fournit donc aucune borne inférieure pour la restriction booléenne. Dans M2, le résultat qui rend deux tests simultanément positifs autorise l’ajout de sommets auxiliaires à un graphe arithmétique sous des règles de contraction et de réalisation précises. Le cycle 18 demande si une coïncidence existe dans le montage donné. [M2, p. 68–69, théorème 8.3].

## Portée des contrôles

Les textes paginés couvrent sans trou les 62 pages de M1 et les 91 pages de M2. La lecture a ciblé les énoncés, la réduction et la dépendance entre les deux manuscrits. Les passages de M1 aux p. 3, 5, 23, 24, 56 et 57 et de M2 aux p. 2, 68 et 69 ont été confrontés à des rendus à 200 ppp. La contre-lecture a porté sur les domaines des témoins, les types de réduction et l’hypothèse de corang. Le test en arithmétique exacte porte uniquement sur la porte ET ci-dessus. L’index officiel fourni ne recense pas de formalisation Lean pour ces deux titres. La fiche ne reproduit aucune compilation ni l’ensemble des démonstrations arithmétiques. Aucun audit indépendant n’a été effectué.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages qui appellent les travaux. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026/main.pdf) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-pointwise-2-converse-for-elliptic-curves-with-rational-two-torsion-October-7-2026/paper.pdf)

La [liste complète des 92 travaux](../../../laboratoire/02_LITERATURE/openai-math-004-travaux-anterieurs.md) donne le passage d’emploi dans chaque manuscrit. Les entrées ci-dessous portent sur les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, *A pointwise 2-converse for elliptic curves with rational two-torsion* | 2026 | Donne la finitude du groupe de défaut sur les courbes auxiliaires ayant un point rationnel d’ordre deux. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026/build/sections/03-parity.tex#L458) | [[3 - Veille OpenAI Math/openai-math-004\|Famille 004]] |
| OpenAI, *Fontaine–Mazur modularity at the prime 2* | 2026 | Donne la modularité en poids deux utilisée dans la borne de hauteur. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026/build/sections/04-height.tex#L902) | [[3 - Veille OpenAI Math/openai-math-010\|Famille 010]] |
| J. W. S. Cassels, *Arithmetic on curves of genus 1. IV. Proof of the Hauptvermutung* | 1962 | Assure l’alternance de l’accouplement sur le quotient pertinent pour relever une classe par un point. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026/build/sections/03-parity.tex#L499) | à verser |
| David Marker, *Model Theory: An Introduction* | 2002 | Assemble les tests finis dans une extension élémentaire par compacité. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026/build/sections/02-reduction.tex#L569) | à verser |
| Yu. V. Matiyasevich, *Diofantovost' perechislimykh mnozhestv* | 1970 | Donne l’indécidabilité du problème entier à laquelle aboutit la réduction. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026/build/sections/02-reduction.tex#L886) | à verser |
| Martin Davis, *Hilbert's tenth problem is unsolvable* | 1973 | Donne la normalisation arithmétique reprise pour borner le degré par quatre. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026/build/sections/07-consequences.tex#L56) | à verser |
| Benedict H. Gross et Don B. Zagier, *Heegner points and derivatives of L-series* | 1986 | Identifie la hauteur de la somme de genre à la dérivée d’un produit. [M2, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-pointwise-2-converse-for-elliptic-curves-with-rational-two-torsion-October-7-2026/build/sections/coefficients.tex#L548) | à verser |
| Viktor A. Kolyvagin, *Euler systems* | 1990 | Fournit les opérateurs dérivés et le calcul local utilisés pour changer de condition. [M2, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-pointwise-2-converse-for-elliptic-curves-with-rational-two-torsion-October-7-2026/build/sections/ring-determinants.tex#L201) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Tester une preuve avec accès à une boîte noire|Tester une preuve avec accès à une boîte noire]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-004/README.md`](../../../fiches/openai-math-004/README.md)
