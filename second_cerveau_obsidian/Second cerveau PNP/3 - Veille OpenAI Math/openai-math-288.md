---
aliases:
  - "Famille 288 · Un changement de coordonnées pour respecter les adjoints"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-288/README.md"
---

# Famille 288 · Un changement de coordonnées pour respecter les adjoints

Statut — Appui de méthode sur une identité déjà établie au CYC-0034  
Relevé — 2026-11-28  
Mots-clés — problème de similitude de Kadison, commutateur, moyenne sur un groupe, translations des entrées, degré de basculement  
Concepts — uniforme, borne, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 43)

## Questions et réponses

**Comment choisir un seul changement de coordonnées qui respecte l’adjoint de chaque opérateur à la fois ?** Le manuscrit contrôle le défaut de commutation par une même constante, quel que soit le nombre de copies de l’espace. Il en déduit un changement de coordonnées inversible qui convient à toute la représentation.

**Un homomorphisme seulement borné peut-il être rendu compatible avec l’adjoint ?** Oui pour un homomorphisme complexe-linéaire unitaire d’une C*-algèbre complexe unitaire vers les opérateurs bornés sur un Hilbert. Les auteurs obtiennent une similarité vers un *-homomorphisme.

**Quelle grandeur les translations préservent-elles dans la symétrisation de CYC-0034 ?** Elles permutent les fonctions d’une même classe et préservent le total signé sur cette classe. Le signe d’une face individuelle peut changer, donc la moyenne s’applique au total.

## En mots simples

Une règle de calcul conserve déjà les sommes et les produits, mais elle peut perdre une opération de symétrie. Il faudrait choisir les coordonnées une fois pour retrouver cette symétrie partout. La preuve mesure le défaut de commutation sur une copie de l’espace. Elle montre que cette mesure suffit encore quand on juxtapose autant de copies que l’on veut.

## Ce qui a débloqué

- **Familles** — transformation, réduction
- **Sphère de départ** — analyse
- **Transformation** — Ramener le choix simultané des coordonnées à une estimation sur les commutateurs de matrices de toute taille.
- **Sphère d’accueil** — analyse
- **Outil** — Borne de commutateur uniforme en taille, suivie du critère de similitude par les dérivations. — ancrage : « Cette borne uniforme en $h$ permet au manuscrit de contrôler les dérivations, puis de conclure par l’équivalence de Kirchberg. »
- **Hypothèse qui rend l’outil applicable** — La représentation de l’algèbre unifère est complexe-linéaire, unitale et bornée. — ancrage : « Pour toute C*-algèbre complexe unifère $A$, tout espace de Hilbert complexe $H$ et tout homomorphisme d’algèbres unital, borné et complexe-linéaire $\pi:A\to B(H)$, il existe un opérateur borné $S$, inversible à inverse borné, tel que $\rho(a)=S\pi(a)S^{-1}$ vérifie $\rho(a^*)=\rho(a)^*$ pour **tout** $a\in A$. »
- **Forme d’obstacle levé** — Il fallait retrouver la compatibilité avec l’adjoint pour tous les éléments dans les mêmes coordonnées. — ancrage : « Le même $S$ convient à tous les éléments et peut dépendre de $\pi$. »
- **Ce que l’outil ne donne pas** — Le transfert au comptage ne relie pas la norme de commutateur aux poids signés.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Une représentation peut conserver les sommes et les produits d’opérateurs sans conserver leur adjoint. Peut-on changer les coordonnées une fois pour toute la représentation et retrouver cette dernière propriété ? Le manuscrit unique d’OpenAI, daté du 23 septembre 2026, donne une réponse positive. Pour toute C*-algèbre complexe unifère $A$, tout espace de Hilbert complexe $H$ et tout homomorphisme d’algèbres unital, borné et complexe-linéaire $\pi:A\to B(H)$, il existe un opérateur borné $S$, inversible à inverse borné, tel que $\rho(a)=S\pi(a)S^{-1}$ vérifie $\rho(a^*)=\rho(a)^*$ pour **tout** $a\in A$. Le même $S$ convient à tous les éléments et peut dépendre de $\pi$. L’espace peut être de dimension infinie et non séparable. L’énoncé ne présuppose aucune borne sur le conditionnement de $S$ et n’associe aucune longueur d’entrée à ces objets. [M1, p. 1, théorème 1.1] [Manuscrit dans la révision étudiée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Kadisons-similarity-theorem-through-uniform-derivation-estimates-September-23-2026/paper.pdf)

L’estimation principale compare deux manières de mesurer le défaut de commutation. Pour une algèbre de von Neumann unifère $P\subset B(K)$ sur un Hilbert complexe et un opérateur $Y\in B(K)$, on mesure d’abord $g_P(Y)=\sup_{a\in P,\,\|a\|\le1}\|Ya-aY\|$. Il existe une constante absolue $C<\infty$ telle que $\|[Y^{(h)},X]\|\le Cg_P(Y)\|X\|$ pour **tous** $K,P,Y$, tous les entiers $h\ge1$ et toutes les matrices $X\in M_h(P)$. Ici $Y^{(h)}$ agit comme $Y$ sur chacune des $h$ copies de $K$, et $[T,U]=TU-UT$. Cette borne uniforme en $h$ permet au manuscrit de contrôler les dérivations, puis de conclure par l’équivalence de Kirchberg. [M1, p. 2, théorème 1.2, équation (1)] [M1, p. 7, théorème 2.5] [M1, p. 28, proposition 7.3 et preuve du théorème 1.1]

## Ce que le cycle peut reprendre

**Fait du manuscrit.** Le lemme de symétrisation remplace $G$ par des moyennes de ses conjugués unitaires, puis prend une valeur d’adhérence en topologie faible des opérateurs. Il conserve exactement le commutateur comprimé sur $L^2(A_0)$ car les unitaires fixent point par point ce sous-espace et commutent avec la multiplication par l’élément testé. La borne initiale reste aussi valable car la conjugaison permute les coins de trace prescrite. Ce sont deux vérifications distinctes. [M1, p. 8, théorème 3.1] [M1, p. 9, lemme 3.3]

**Fait du laboratoire.** Le CYC-0034 compte des fonctions booléennes de coût minimal $M$ sur $n$ entrées. Pour trois entrées fixées, une adresse est l’un de leurs huit réglages. Le degré $j$ compte les adresses pour lesquelles basculer la sortie à cette adresse, sur toutes les faces, augmente le coût minimal d’une porte. Le poids $w(F)$ est le signe de parité des huit valeurs de $F$, moyenné sur les faces. Le cycle conserve les fonctions ayant moins de $p$ entrées capables de forcer individuellement la sortie, avec $n\ge4$, $M\ge n$ et $2\le p\le n-2$. [Énoncé du CYC-0034](../../../laboratoire/01_PROBLEM/cycle-0034/spec.md)

**Inférence de transfert.** L’opération commune consiste à moyenner sur un groupe après avoir déterminé quelle observation il préserve. Dans le cycle, la traduction des entrées permute les fonctions de chaque classe de degré $D_j$, en préservant leur coût et le nombre d’entrées forçantes. Le **total signé sur la classe** est donc invariant. Pour une fonction individuelle, le signe d’une face peut changer. Les translations des trois entrées choisies parcourent les huit adresses, celles des entrées restantes parcourent indépendamment les faces. La moyenne du produit de l’indicateur de passage et du signe vaut alors $(j/8)w(F)$. Cette version finie du raisonnement justifie l’étape de symétrisation déjà employée par les agents. La constante $C$ du manuscrit contrôle une norme de commutateur. Pour en tirer une borne sur le solde du cycle, il manquerait une construction reliant cette norme aux poids signés des classes restantes. [Rapport et neuf classes du CYC-0034](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0034.md)

**Contrôle numérique.** À $n=M=4$ et $p=2$, le tableau du cycle donne une somme des poids de $-576$ au degré 1 et de $768$ au degré 5. La moyenne prédit respectivement $-576/8=-72$ et $5\times768/8=480$. Le recalcul des neuf contributions donne $0-72-32+72+504+480+216+0+144=1\,312$. Avec les $13\,624$ fonctions de la boule de coût au plus 4 au dénominateur, le solde normalisé vaut $164/1703$. Ce contrôle arithmétique réutilise les effectifs du rapport. [Table de référence](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0034.md)

**Verdict.** La symétrisation du lemme 3.3 éclaire l’identité de comptage du CYC-0034. L’estimation du solde aux grandes tailles reste ouverte.

**Portée de la vérification.** Lecture ciblée du texte paginé, notamment des pages PDF 1–3, 7–9, 20 et 28–29. Les pages 1, 2 et 9 ont été relues sur les images du PDF pour contrôler l’ordre des quantificateurs, le sens de l’inégalité et l’observation exactement conservée. La contre-lecture a distingué l’invariance du total de celle d’une fonction individuelle. La lecture et le recalcul ont un seul auteur. La preuve complète de 31 pages n’a pas fait ici l’objet d’un audit indépendant. L’index de formalisation fourni ne contient aucune entrée identifiée pour ce titre. Aucune compilation Lean locale n’a été effectuée.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Kadisons-similarity-theorem-through-uniform-derivation-estimates-September-23-2026/paper.pdf) et les passages où la démonstration emploie ces travaux. Les numéros de page renvoient au manuscrit citant.

Le [relevé complet des 17 travaux](../../../laboratoire/02_LITERATURE/openai-math-288-travaux-anterieurs.md) détaille les apports à chaque étape.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| L. Dickson, [*A Kadison Kastler row metric and intermediate subalgebras*](<https://arxiv.org/abs/1404.3070>) | 2014 | [M1, réf. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Kadisons-similarity-theorem-through-uniform-derivation-estimates-September-23-2026/paper.pdf#page=4) — Borne sur les lignes d’un homomorphisme, appliquée aussi aux colonnes, p. 4. | à verser |
| E. Kirchberg, [*The derivation problem and the similarity problem are equivalent*](<https://jot.theta.ro/jot/archive/1996-036-001/1996-036-001-004.html>) | 1996 | [M1, réf. 16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Kadisons-similarity-theorem-through-uniform-derivation-estimates-September-23-2026/paper.pdf#page=7) — Équivalence entre intériorité des dérivations et similitude, p. 7. | à verser |
| N. Ozawa, [*An invitation to the similarity problems (after Pisier)*](<https://www.kurims.kyoto-u.ac.jp/~narutaka/notes/similarity.pdf>) | 2006 | [M1, réf. 18](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Kadisons-similarity-theorem-through-uniform-derivation-estimates-September-23-2026/paper.pdf#page=5) — Version par algèbre de cette équivalence et argument de la métrique triangulaire, p. 5–7. | à verser |
| V. I. Paulsen, [*Completely bounded homomorphisms of operator algebras*](<https://doi.org/10.1090/S0002-9939-1984-0754708-X>) | 1984 | [M1, réf. 19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Kadisons-similarity-theorem-through-uniform-derivation-estimates-September-23-2026/paper.pdf#page=5) — Similitude d’un homomorphisme complètement borné avec contrôle du conditionnement, p. 5. | à verser |
| S. Popa, [*Independence properties in subalgebras of ultraproduct II1 factors*](<https://arxiv.org/abs/1308.3982>) | 2014 | [M1, réf. 25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Kadisons-similarity-theorem-through-uniform-derivation-estimates-September-23-2026/paper.pdf#page=22) — Indépendance relative dans l’ultrapuissance où se réalise le produit libre, p. 22. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-288/README.md`](../../../fiches/openai-math-288/README.md)
