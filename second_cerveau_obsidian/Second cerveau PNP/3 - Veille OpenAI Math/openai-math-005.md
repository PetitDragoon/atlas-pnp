---
aliases:
  - "Famille 005 · La constante de Catalan est irrationnelle"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-005/README.md"
---

# Famille 005 · La constante de Catalan est irrationnelle

Statut — Prépublication examinée · aucun appui établi pour les trajectoires P/NP  
Relevé — 2026-11-28  
Mots-clés — constante de Catalan, irrationalité, déterminants de moments, coefficient cubique  
Concepts — borne, asymptotique, verification, transfert
Repasse — 2026-12-02, GPT (repasse pilote) ; complément 2026-12-02, GPT (Fournit, Manque)

## Questions et réponses

**Comment exclure qu’une somme alternée d’inverses de carrés impairs soit exactement une fraction ?** Le manuscrit construit des déterminants qui seraient rationnels si la somme l’était. Sur les indices premiers assez grands, ils seraient non nuls. Leur taille devrait alors satisfaire deux estimations incompatibles.

**Comment les moments interviennent-ils dans la preuve d’irrationalité de la constante de Catalan ?** Deux familles d’intégrales forment un déterminant de côté 48N. Leur combinaison élimine le terme en ζ(2) et, si la constante était rationnelle, imposerait la rationalité des déterminants.

**Quelle correspondance de mesures manque pour estimer un biais cubique avec ces moments ?** Les noyaux d’intégration sont fixés. Le biais du cycle 22 utilise la distribution des fonctions distinctes admises à un budget de portes et demanderait une comparaison qui conserve ce budget.

## En mots simples

La somme infinie pourrait en principe être égale à une fraction. Si elle l’était, certains déterminants construits à partir d’intégrales seraient eux aussi des fractions. Leurs facteurs premiers les empêcheraient de devenir trop petits. Or les intégrales imposent une taille encore plus petite aux mêmes déterminants. Cet écart exclut l’égalité de départ.

## Ce qui a débloqué

- **Familles** — contradiction, transformation
- **Sphère de départ** — théorie des nombres
- **Sphère d’accueil** — analyse
- **Outil** — Construire un déterminant de moments mixtes et en comparer les estimations arithmétique et intégrale (M1, p. 5, 17 et 34). — ancrage : « La combinaison choisie élimine le terme en $\zeta(2)$. »
- **Hypothèse qui rend l’outil applicable** — Sous l’hypothèse de rationalité, appliquer la borne arithmétique aux déterminants non nuls de la sous-suite première (M1, p. 7 et 19). — ancrage : « Sous cette hypothèse, $\Delta_p$ est non nul pour tout nombre premier $p$ assez grand. »
- **Forme d’obstacle levé** — Faire porter les deux bornes incompatibles sur les mêmes objets (M1, p. 42). — ancrage : « Une estimation des intégrales donne une borne supérieure sur la **même** suite. »
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

La constante de Catalan vaut $G=1-1/3^2+1/5^2-1/7^2+\cdots$. Le théorème principal affirme que pour tout entier $a$ et tout entier $b\geq1$, $G\ne a/b$. Il porte sur un seul nombre réel. La prépublication ne donne pas de mesure d’irrationalité, c’est-à-dire de borne quantitative sur la précision des approximations par des fractions en fonction de leur dénominateur. M1 est l’unique manuscrit de la famille. [M1, p. 1, théorème 1.1, et p. 3, § 1.2.] [Prépublication d’OpenAI, 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf)

Pour chaque entier $N\geq1$, les auteurs construisent une matrice carrée de côté $48N$ à partir de deux familles d’intégrales, appelées moments. La combinaison choisie élimine le terme en $\zeta(2)$. Si $G$ était rationnel, le déterminant $\Delta_N$ de cette matrice serait donc rationnel pour tout $N$. Le paramètre $N$ règle la taille d’un objet de la preuve. [M1, p. 5, équation (7), et p. 7, proposition 2.1.]

Sous cette hypothèse, $\Delta_p$ est non nul pour tout nombre premier $p$ assez grand. Les exposants des facteurs premiers de ces déterminants imposent alors une borne inférieure à leur taille. Une estimation des intégrales donne une borne supérieure sur la **même** suite. Pour $\mathcal L_N=\log|\Delta_N|/(48N)^2-\tfrac12\log 2$, la limite inférieure le long des premiers serait strictement supérieure à $-2{,}29084$, alors que la limite supérieure sur tous les entiers est au plus $-2{,}290939875$. L’écart entre les deux seuils vaut exactement $0{,}000099875$. C’est la contradiction. [M1, p. 3, équation (1), p. 17, proposition 3.4, p. 19, proposition 4.1, p. 34, proposition 7.1, et p. 42, conclusion.]

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit reprend ces travaux, dans la révision du dépôt citée par la fiche. [M1, bibliographie](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf#page=42).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| M1 [1] · Ian Agol, *The minimal volume orientable hyperbolic 2-cusped 3-manifolds* | 2010 | P. 42, conséquence géométrique. L’identification du minimum à deux pointes avec quatre fois la constante transmet l’irrationalité aux volumes. | à verser |
| M1 [7] · René Descartes, *La Géométrie* | 1637 | P. 37. La règle des signes borne le nombre de racines positives dans le certificat des extrema. | à verser |
| M1 [10] · Peter J. Forrester, *Meet Andréief…* | 2018 | P. 25. Deux applications de l’identité d’intégration d’Andréief convertissent le déterminant en intégrale multiple. | à verser |
| M1 [11] · Stavros Garoufalidis et Ionel Popescu, *Analyticity of the Planar Limit of a Matrix Model* | 2013 | § 6. Le développement du noyau logarithmique en polynômes de Tchebychev permet de majorer les interactions. | à verser |
| M1 [12] · Christian Krattenthaler, *Advanced determinant calculus* | 1999 | P. 25, formule (2.7) de la référence. L’alternant de Cauchy factorise le noyau en produits de Vandermonde. | à verser |
| M1 [16] · National Institute of Standards and Technology, *Digital Library of Mathematical Functions, Section 18.5* | s. d. (consulté en 2026) | P. 4, formules 18.5.1–2. Les expressions de Laurent des polynômes de Tchebychev réécrivent les moments. | à verser |
| M1 [21] · Donald Sarason, *Generalized Interpolation in H∞* | 1967 | P. 28, prop. 5.2. La preuve reprend le point de vue de la compression d’un noyau d’interpolation et démontre l’estimation finie. | à verser |
| M1 [24] · John Voight, *Quaternion Algebras* | 2021 | P. 42, conséquence arithmétique. La formule de covolume sur les rationnels de Gauss donne un multiple rationnel positif de la constante. | à verser |
| M1 [25] · Don Zagier, *Newman's short proof of the prime number theorem* | 1997 | P. 18. Le théorème des nombres premiers donne l’asymptotique de la somme des logarithmes des premiers qui entre dans le minorant. | à verser |
| M1 [27] · Wadim Zudilin, *A determinantal approach to irrationality* | 2017 | § 1.2. Précédent de la comparaison déterminantale. Le manuscrit doit établir séparément la non-nullité de son déterminant signé. | à verser |

## Ce que cela apporte au laboratoire

**Fait local.** Le cycle 22 étudie la fréquence d’un coefficient cubique parmi les fonctions booléennes calculables avec un budget de portes donné. Chaque fonction distincte compte une fois. Le cycle exprime cette fréquence à l’aide d’un premier moment spectral. À 52 entrées et 104 portes, la question est de placer la fréquence entre $19/40$ et $21/40$, bornes incluses. La contribution des fonctions à douze portes ou moins est déjà bornée, celle de la population restante demeure ouverte. [Énoncé du cycle 22](../../../laboratoire/01_PROBLEM/cycle-0022/spec.md) · [Résultats du cycle 22](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0022.md)

**Inférence de transfert.** L’objet commun est le moment, une somme ou une intégrale pondérée. Chez M1, les poids proviennent de deux noyaux d’intégration fixés. Dans le cycle 22, ils dépendent du nombre de fonctions distinctes admissibles au budget de portes. Pour transférer la majoration, il faudrait une identité ou une inégalité reliant les moments de M1 à cette distribution et conservant le budget. Aucune des pièces examinées ne donne cette relation. **Verdict — aucun appui établi pour une conclusion P/NP du laboratoire.**

## Contrôles et portée

Lecture ciblée du texte paginé et confrontation des passages décisifs aux images du PDF à 200 dpi (p. 1, 3, 17, 19, 23, 24, 34 et 42). À partir des récurrences des pages 23 et 24, le recalcul modulo 101 des trois matrices de côté 48 retrouve les 144 pivots du tableau 1. Pour les paramètres $0,1,-1$, leurs déterminants valent respectivement $27,50,74$ modulo 101. Ce contrôle reproduit le certificat fini de non-nullité. Les estimations intégrales intermédiaires et le certificat des points stationnaires n’ont pas fait l’objet d’une reproduction intégrale. L’index Lean fourni ne contient aucune entrée pour M1. Aucune compilation locale ni aucun audit indépendant de la démonstration n’ont été effectués.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-005/README.md`](../../../fiches/openai-math-005/README.md)
