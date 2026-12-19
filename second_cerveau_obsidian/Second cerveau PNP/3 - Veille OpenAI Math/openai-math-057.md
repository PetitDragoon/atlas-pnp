---
aliases:
  - "Famille 057 · Quand les lacets commutent sur une variété complexe spéciale"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-057/README.md"
---

# Famille 057 · Quand les lacets commutent sur une variété complexe spéciale

Statut — Aucun appui établi aux conclusions P/NP du laboratoire.  
Relevé — 2026-11-28  
Mots-clés — géométrie kählérienne, groupe fondamental, monodromie, orbifold racine, tore discret  
Concepts — restriction, borne, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 21)

## Questions et réponses

**Quand peut-on passer à un revêtement fini où parcourir deux lacets dans un ordre ou dans l’autre donne le même résultat ?** Dans le cas compact spécial du premier manuscrit, on contrôle le noyau de l’application qui envoie les lacets vers ceux d’un tore. Le groupe de départ possède alors un sous-groupe abélien d’indice fini.

**Quel sens précis a la commutation virtuelle des lacets sur une variété kählérienne compacte spéciale ?** Le groupe fondamental contient un sous-groupe abélien d’indice fini. La commutation est affirmée dans ce sous-groupe.

**Sur un tore de variables, qu’est-ce qui détermine si le détecteur atteint tout le bloc ?** Les pas des clauses visibles engendrent un sous-groupe additif U. Depuis z, les positions accessibles forment z+U, et il faut U égal au tore entier, même si le groupe ambiant est abélien.

## En mots simples

Deux boucles qui partent du même point peuvent donner des parcours différents selon l’ordre dans lequel on les suit. On envoie ces parcours dans un tore, où l’ordre ne compte plus. Il reste à contrôler les parcours que ce passage efface. Dans le cas compact étudié, ce contrôle donne un revêtement fini où les boucles commutent.

## Ce qui a débloqué

- **Familles** — réduction, invariants
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — algèbre
- **Outil** — Contrôler le noyau de l’application au groupe du tore d’Albanese après revêtement. — ancrage : « La preuve montre, après passage à un revêtement, que le noyau de l’application au groupe du tore d’Albanese est fini. »
- **Hypothèse qui rend l’outil applicable** — Le premier résultat porte sur les variétés kählériennes lisses, compactes, connexes et spéciales. — ancrage : « Pour toute variété kählérienne complexe lisse, compacte, connexe et spéciale, en toute dimension, le groupe fondamental ordinaire contient un sous-groupe abélien d’indice fini. »
- **Forme d’obstacle levé** — Trouver un revêtement fini où l’ordre des lacets ne compte plus. — ancrage : « Géométriquement, il existe donc un revêtement fini connexe non ramifié où les lacets commutent. »
- **Ce que l’outil ne donne pas** — Dans le cas ouvert du deuxième manuscrit, la borne de classe deux ne porte que sur les images linéaires.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

M2 contrôle les commutateurs dans les images linéaires des groupes de variétés ouvertes. M3 transporte conditionnellement le résultat compact à un groupe orbifold par une surjection [M2, théorème 1.1 ; M3, hypothèse 1.2 et théorème 1.3].

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits ([M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-abelianity-conjecture-for-special-compact-Kahler-manifolds-September-23-2026/paper.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Two-step-monodromy-of-special-quasi-projective-varieties-September-24-2026/paper.pdf), [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-conditional-abelianity-theorem-for-special-fourfold-pairs-with-a-half-weight-divisor-October-5-2026/main.pdf)) et les passages qui emploient ces travaux. Les renvois dans le tableau ouvrent le passage du manuscrit à la révision citée. La [liste complète des 46 travaux](../../../laboratoire/02_LITERATURE/abelianite-des-groupes-fondamentaux-travaux-anterieurs.md) détaille leur rôle pour chaque manuscrit.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Campana, *Orbifolds, special varieties and classification theory* | 2004 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-abelianity-conjecture-for-special-compact-Kahler-manifolds-September-23-2026/build/sections/preliminaries.tex#L34) Caractérise la spécialité par les formes et la conserve après revêtement étale fini. | à verser |
| Campana, *Albanese map of special manifolds: A correction* | 2023 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-abelianity-conjecture-for-special-compact-Kahler-manifolds-September-23-2026/build/sections/descent.tex#L177) Surjectivité et connexité des fibres de l’application d’Albanese corrigée. | à verser |
| Cadorel, Deng et Yamanoi, *Hyperbolicity and fundamental groups of complex quasi-projective varieties (III): applications* | 2025 | [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Two-step-monodromy-of-special-quasi-projective-varieties-September-24-2026/build/sections/linear.tex#L8) Dominance de la quasi-Albanese et exactitude sur les groupes pour les images linéaires. | à verser |
| Hain, *The de Rham homotopy theory of complex algebraic varieties I* | 1987 | [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Two-step-monodromy-of-special-quasi-projective-varieties-September-24-2026/build/sections/mhs.tex#L32) Structure de Hodge fonctorielle sur les complétions unipotentes pointées. | à verser |
| OpenAI, *The abelianity conjecture for special compact Kähler manifolds* | 2026 | [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-conditional-abelianity-theorem-for-special-fourfold-pairs-with-a-half-weight-divisor-October-5-2026/build/source/sections/introduction.tex#L37) Hypothèse externe qui fournit l’abélianité virtuelle sur la variété auxiliaire. | [[3 - Veille OpenAI Math/openai-math-057\|Fiche 057]] |

## Ce que démontrent les trois manuscrits

Un groupe fondamental décrit les lacets que l’on peut tracer depuis un point, en identifiant ceux que l’on déforme l’un en l’autre. Son opération consiste à parcourir deux lacets successivement. Quand le groupe est abélien, leur ordre importe peu. La famille étudie dans quelle mesure la géométrie impose cette commutation. « Virtuellement » signifie qu’une propriété vaut dans un sous-groupe d’indice fini.

**M1 · Variétés compactes.** Pour toute variété kählérienne complexe lisse, compacte, connexe et spéciale, en toute dimension, le groupe fondamental ordinaire contient un sous-groupe abélien d’indice fini. Ici la spécialité exclut, en chaque degré $1\leq p\leq\dim X$, un fibré en droites de dimension d’Iitaka $p$ muni d’un morphisme non nul vers les formes holomorphes de degré $p$. Géométriquement, il existe donc un revêtement fini connexe non ramifié où les lacets commutent. L’indice peut dépendre de la variété. La preuve montre, après passage à un revêtement, que le noyau de l’application au groupe du tore d’Albanese est fini. Une variété kählérienne lisse compacte connexe de dimension de Kodaira zéro est un cas d’application. [M1, p. 2, théorème 1.1 et corollaire 1.2, p. 6–7 et 47–48 pour la preuve]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-abelianity-conjecture-for-special-compact-Kahler-manifolds-September-23-2026/paper.pdf)

**M2 · Variétés ouvertes.** Soit $V$ une variété complexe quasi-projective lisse, connexe et spéciale au sens logarithmique précisé p. 1. Pour tout entier $d\geq1$ et toute représentation $\rho$ du groupe fondamental ordinaire dans les matrices inversibles complexes de taille $d$, son image contient un sous-groupe $H$ d’indice fini tel que $[H,[H,H]]=1$. Autrement dit, dans $H$ tout commutateur est central. Le sous-groupe peut dépendre de la représentation. Le manuscrit donne une autre preuve de cette borne de classe deux, dont il attribue la priorité à Cao–Deng–Hacon–Păun. Obtenir la même conclusion pour le groupe fondamental entier reste la question 8.1. Une représentation peut effacer des éléments dans son noyau. [M2, p. 1–2, théorème 1.1, p. 18, question 8.1]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Two-step-monodromy-of-special-quasi-projective-varieties-September-24-2026/paper.pdf)

Le second résultat de M2 illustre cette perte d’information. Pour tout $n\geq3$, le manuscrit construit une surface ouverte spéciale dont la fibre générale au-dessus d’une courbe elliptique est une droite projective privée de $n$ points distincts. Pour $n=3$, son degré log-canonique vaut $-2+3=1>0$, ce qui exclut la spécialité de la fibre. Son groupe libre de rang deux a pourtant une image triviale dans le groupe de la surface, isomorphe à $\mathbb Z^2$. [M2, p. 1 et p. 3–4, théorème 1.3].

**M3 · Un diviseur de poids moitié.** Soit $X$ une variété complexe projective lisse connexe de dimension quatre, et $D$ un diviseur non vide, lisse, connexe et réduit. On suppose spécial l’orbifold racine d’ordre deux associé à $(X,D)$. En admettant le théorème de M1, le groupe orbifold entier $G=\pi_1(X\setminus D)/\langle\!\langle\gamma^2\rangle\!\rangle$ est virtuellement abélien. Le lacet $\gamma$ fait un tour positif autour de $D$ et le quotient impose que son carré soit trivial. La construction produit une variété spéciale $Y$ de dimension huit, dont la fibre générale est un produit de quatre courbes de genre un. La surjection de $\pi_1(Y)$ sur $G$ transmet l’abélianité virtuelle fournie par M1 en dimension huit. L’énoncé seul de M3 reste conditionnel. [M3, p. 2, hypothèse 1.2 et théorème 1.3, p. 5–6, propositions 3.1 et 4.1, p. 9, conclusion]. [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-conditional-abelianity-theorem-for-special-fourfold-pairs-with-a-half-weight-divisor-October-5-2026/main.pdf)

## Ce que mesure le laboratoire

Dans CYC-0030, le tore est une grille finie de variables d’une formule à trois littéraux par clause. Pour un nombre premier impair $p$, ses positions forment le groupe additif $T=(\mathbb Z/p\mathbb Z)^2$. Les pas des couches encore visibles engendrent un sous-groupe $U$. Les positions joignables depuis $z$ sont exactement celles de la classe $z+U$. Dans cette famille, le détecteur retrouve tout le bloc précisément lorsque $U=T$. La taille de l’entrée se mesure sur les variables et les occurrences de clauses du fichier. [Rapport du cycle 30, critère et témoin à pas parallèles](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md)

**Calcul de contrôle.** Pour $p=11$, les huit pas $(1,0),\ldots,(8,0)$ engendrent une seule ligne de 11 points. Le détecteur voit donc $121/11=11$ classes. Avec $(1,0)$ et $(0,1)$, il atteint les 121 points et voit une seule classe. Dans les deux calculs, le groupe ambiant est le même groupe abélien. La donnée qui change la réponse est la liste des directions encore visibles.

## Verdict de transfert et portée du contrôle

**Aucun appui établi.** L’objet commun est un groupe muni d’un sous-groupe. M1 et M3 garantissent l’existence d’un sous-groupe où les éléments commutent, M2 borne la classe de nilpotence d’une image. Dans la grille du cycle 30, la commutation est acquise avant même de lire les clauses. Pour appliquer la famille 057 à la détection, il faudrait extraire des clauses un objet géométrique spécial et en déduire, à coût borné en fonction du fichier, quelles translations restent visibles. Les manuscrits ne fournissent ni cette correspondance ni un coût en fonction d’une longueur d’encodage. Les dimensions géométriques quatre et huit de M3 et la taille des matrices de M2 ne mesurent pas cette longueur.

**Contrôles réalisés.** Lecture ciblée des textes paginés et contre-lecture des hypothèses et des conclusions. Contrôle sur les rendus PDF à 200 dpi de M1 p. 2, M2 p. 1 et 3, M3 p. 2, notamment de la portée du quantificateur sur les représentations et du carré du méridien. Les deux tailles d’orbites ont été recalculées par énumération des combinaisons des pas modulo 11. Aucune entrée correspondant aux trois manuscrits n’a été repérée dans l’index Lean fourni. Cette vérification documentaire par un seul lecteur ne comprend ni compilation locale ni audit indépendant des preuves.

## Liens Obsidian

- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-057/README.md`](../../../fiches/openai-math-057/README.md)
