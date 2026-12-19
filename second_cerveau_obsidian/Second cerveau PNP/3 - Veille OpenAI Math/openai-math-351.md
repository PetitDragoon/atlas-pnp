---
aliases:
  - "Famille 351 · Quand la courbure scalaire révèle-t-elle une singularité ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-351/README.md"
---

# Famille 351 · Quand la courbure scalaire révèle-t-elle une singularité ?

Statut — Appui local vérifié sur le comptage du trio de CYC-0032  
Relevé — 2026-11-28  
Mots-clés — flot de Ricci, singularité, dimension quatre, arbre de bulles, détermination des signes, cercle de lampes  
Concepts — borne, asymptotique, comptage, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 49)

## Questions et réponses

**Une borne sur un seul nombre qui résume la courbure en chaque point suffit-elle à empêcher une singularité en temps fini ?** En dimension quatre, le flot sur une variété fermée se prolonge si la courbure scalaire reste uniformément bornée. En grande dimension, la courbure complète peut au contraire diverger en temps fini alors que sa trace reste bornée.

**Une borne uniforme de courbure scalaire suffit-elle à prolonger un flot de Ricci à un instant fini ?** Le deuxième manuscrit obtient ce prolongement en dimension quatre sur une variété fermée connexe. Le premier construit en grande dimension un flot singulier dont la courbure scalaire reste bornée.

**Que révèle le produit des trois signes que les comptes par paires ne voient pas sur le cercle ?** Les comptes simples et doubles coïncident. Les violations simultanées des règles 6, 7 et 8 comptent pourtant un mot dans U, 001101, et aucun dans S.

## En mots simples

En chaque point, un nombre résume plusieurs courbures qui peuvent se compenser. Il pourrait donc rester borné alors que la géométrie devient singulière. En dimension quatre, on examine les régions de forte courbure à des échelles de plus en plus fines et on contrôle la façon dont elles se raccordent. Ce contrôle permet de poursuivre l’évolution sur le même espace. En grande dimension, un exemple montre que la compensation peut effectivement cacher une singularité.

## Résultat

**Verdict.** Un calcul de signes employé dans la preuve de M3 retrouve le nombre de réglages qui enfreignent ensemble les trois règles décisives de CYC-0032. Il fournit une seconde écriture du certificat connu. Le calcul requiert toujours une observation sur les trois règles ensemble.

## Pourquoi la dimension change la réponse

Le flot de Ricci fait évoluer la métrique d’un espace selon sa courbure. Si toute la courbure reste bornée sur une variété fermée (compacte et sans bord), le flot lisse peut continuer au-delà d’un temps fini. Peut-on détecter une singularité en suivant seulement la courbure scalaire $R$, un nombre par point obtenu en prenant la trace du tenseur de Ricci ?

**M1 construit un contre-exemple en grande dimension.** Il existe un entier $q\geq 10$, un temps fini $T>0$ et un flot lisse, de métrique initiale lisse, sur le produit de sphères $X=S^2\times S^{q+1}$ pour lesquels $|R|$ reste uniformément bornée sur $X\times[0,T)$ alors que $\max_X|\mathrm{Rm}|\to+\infty$ lorsque $t$ tend vers $T$ par valeurs inférieures. Ici $\mathrm{Rm}$ est le tenseur complet de courbure. La dimension vaut $q+3$. Le théorème ne fixe pas le plus petit $q$ possible. À dimension suffisamment grande fixée, le corollaire construit des flots distincts dont les vitesses d’explosion suivent des lois de puissance à exposants arbitrairement grands [M1, p. 2, théorème 1.1 et p. 19, corollaire 6.4]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-closed-Ricci-flow-with-bounded-scalar-curvature-and-finite-time-curvature-blowup-September-24-2026/paper.pdf)

**M2 établit le prolongement en dimension réelle quatre.** Pour tout flot lisse issu d’une métrique lisse sur une variété fermée connexe de dimension quatre, et tout $0<T<\infty$, une borne uniforme sur $|R|$ pour tous les points et tout $0\leq t<T$ assure l’existence d’un $\varepsilon>0$ et d’un prolongement lisse sur la même variété jusqu’à $T+\varepsilon$ (exclu). La conclusion s’étend aux variétés fermées non connexes en prenant le minimum des délais de leurs composantes. Si le temps maximal est fini, la limite supérieure du maximum spatial de $R$ vaut donc $+\infty$. M2 utilise M3 pour exclure qu’une concentration de courbure à des échelles de plus en plus petites empêche le prolongement [M2, p. 2, théorème 1.1 et corollaire 1.2, p. 3–4, §§1.2–1.3]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bounded-scalar-curvature-and-smooth-extension-of-four-dimensional-Ricci-flow-September-24-2026/paper.pdf)

**M3 donne l’inégalité utilisée par M2.** Un arbre fini enraciné représente des pièces de dimension quatre à courbure de Ricci nulle, raccordées à des échelles différentes. Fixons l’arbre et les identifications des extrémités. Pour toute suite de métriques $g_j$ convergeant sur les compacts de chaque pièce, sous les hypothèses de décroissance et les bornes métriques uniformes jusqu’à l’ordre 20 du §2.1, supposons que toutes les longueurs logarithmiques de raccord tendent vers l’infini et que l’erreur de Ricci pondérée soit contrôlée jusqu’à l’ordre 10 comme en (2.3), avec $M_j\to0$. Alors $E(g_j)=o(M_j)$ en unités de la racine. La quantité $E$ est l’intégrale de courbure scalaire corrigée d’un flux au bord. Si $M_j=0$, alors $E(g_j)=0$. La conclusion porte sur l’arbre fixé. Pour l’obtenir, le théorème 3.2 réalise une combinaison finie de conditions de signe, satisfaite le long d’une suite, sur un chemin analytique ayant les mêmes limites. Il suppose les fonctions admissibles au sens de la définition 3.1, qui impose notamment des développements asymptotiques contrôlés [M3, p. 5, (2.3)–(2.4), p. 6, théorème 2.2, p. 7–8, définition 3.1 et théorème 3.2]. [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Path-selection-and-an-elliptic-inequality-on-degenerating-Ricci-flat-trees-September-24-2026/paper.pdf)

## Ce qui a débloqué

- **Familles** — décomposition, compacité et limite
- **Sphère de départ** — équations et dynamique
- **Transformation** — M2 traduit une éventuelle singularité en dimension quatre en une concentration sur un arbre de pièces et lui applique M3. M1 construit séparément un flot singulier en grande dimension.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — M2 applique l’inégalité de M3 sur un arbre de pièces pour exclure une concentration aux petites échelles. — ancrage : « M2 utilise M3 pour exclure qu’une concentration de courbure à des échelles de plus en plus petites empêche le prolongement [M2, p. 2, théorème 1.1 et corollaire 1.2, p. 3–4, §§1.2–1.3]. »
- **Hypothèse qui rend l’outil applicable** — Le critère de prolongement suppose une borne uniforme de courbure scalaire jusqu’au temps considéré sur une variété fermée de dimension quatre. — ancrage : « En dimension quatre, le flot sur une variété fermée se prolonge si la courbure scalaire reste uniformément bornée. »
- **Forme d’obstacle levé** — Il faut déterminer si la courbure complète peut diverger alors que sa trace reste bornée. — ancrage : « En grande dimension, la courbure complète peut au contraire diverger en temps fini alors que sa trace reste bornée. »
- **Ce que l’outil ne donne pas** — M1 construit son exemple pour un entier suffisamment grand.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le calcul qui passe au cercle de six lampes

**Dans M3.** Pour une liste finie de polynômes réels à une variable et de degrés bornés, le lemme 3.14 décide si une combinaison de leurs signes est réalisable par des tests de signe sur les coefficients. Sa preuve compte les profils de signes aux racines réelles distinctes d’un polynôme par des formes de trace de Hermite. Pour un signe $s\in\{-1,0,1\}$, l’indicatrice de $s=1$ vaut $(s^2+s)/2$. Multiplier plusieurs indicatrices, puis sommer sur les points examinés, compte ceux qui présentent le profil entier [M3, p. 23–24, lemme 3.14, équation (3.12) et preuve].

**Dans le laboratoire.** Le cercle de six lampes admet 20 réglages où chaque fenêtre de trois voisines contient les deux couleurs. Deux instances U et S ajoutent chacune huit règles. Leurs comptes de violations individuels et par paires sont identiques. Le graphe des paires dont les violations peuvent coïncider a un seul triangle, formé des règles 6, 7 et 8. Les agents comptent donc la violation de ces trois règles pour décider entre les deux instances. [Démonstration du cycle, §§3–4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Transfert et recalcul.** Prenons pour points les 20 réglages admissibles. Posons $s_i(x)=+1$ si le réglage $x$ enfreint la règle $i$, et $-1$ sinon. Comme $s_i^2=1$, le produit des trois indicatrices devient $(1+s_6)(1+s_7)(1+s_8)/8$. On peut réaliser ces signes aux racines réelles distinctes d’un polynôme de degré 20, en numérotant les mots de 1 à 20 et en interpolant chaque signe sur ces entiers. Pour le contrôle ci-dessous, la somme directe sur les mots suffit.

| Somme sur les 20 mots | U | S |
|---|---:|---:|
| Terme constant | 20 | 20 |
| Sommes de $s_6,s_7,s_8$, dans cet ordre | −16, −10, −16 | −16, −10, −16 |
| Sommes des produits des paires $(6,7),(6,8),(7,8)$ | 10, 16, 10 | 10, 16, 10 |
| Somme de $s_6s_7s_8$ | −6 | −14 |
| Nombre de triples violations (total des termes divisé par 8) | **1** | **0** |

Les termes d’ordre inférieur totalisent 14 des deux côtés. Dans U, $(14-6)/8=1$ correspond au mot **001101**. Dans S, $(14-14)/8=0$. Les huit règles totalisent 29 violations individuelles et 10 intersections par paires comptées avec leur multiplicité. L’inclusion-exclusion donne donc $20-29+10-1=0$ solution pour U et $20-29+10-0=1$ pour S. Le mot **001001** satisfait S. Une énumération des 64 mots de six bits à partir des huit règles publiées pour chaque instance retrouve ces deux verdicts. [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Témoins du cycle]]

La donnée manquante est visible dans le tableau. Le terme triple ne se déduit d’aucune combinaison des comptes simples et doubles de ces instances puisqu’ils coïncident tous. Le lemme fournit une façon de vérifier le certificat lorsque ce terme peut être mesuré. Numéroter les réglages à plus grande taille demanderait de les produire, et M3 ne donne aucune borne polynomiale pour cette opération sur une formule de SAT. Les théorèmes géométriques de M1 et M2 portent sur des métriques lisses, sans paramètre de taille en bits.

## Contrôles et portée

Lecture ciblée des textes paginés, notamment M1 p. 1–3 et 18–19, M2 p. 2–4 et 6, M3 p. 3–8 et 23–24. Les énoncés et les signes ont été confrontés aux images des PDF à 200 dpi aux pages 2 de M1, 2 de M2 et 6, 8, 23 de M3. Le contrôle sur le cercle a porté sur toutes les affectations des deux instances. Les estimations analytiques intermédiaires n’ont pas été reproduites intégralement. L’index de formalisation fourni ne référence aucun de ces trois manuscrits. Aucune compilation Lean locale ni aucun audit par un second lecteur n’ont été effectués pour cette fiche.

Révision publique des trois manuscrits — 3344da59991ed94f9ba711217b29c1d760badfa6.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1, p. 19–20](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-closed-Ricci-flow-with-bounded-scalar-curvature-and-finite-time-curvature-blowup-September-24-2026/paper.pdf#page=19), [M2, p. 56–58](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bounded-scalar-curvature-and-smooth-extension-of-four-dimensional-Ricci-flow-September-24-2026/paper.pdf#page=56), [M3, p. 40](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Path-selection-and-an-elliptic-inequality-on-degenerating-Ricci-flat-trees-September-24-2026/paper.pdf#page=40) et les passages où chaque travail intervient.

Le tableau retient 6 travaux décisifs. Le [relevé complet des 31 travaux](../../../laboratoire/02_LITERATURE/courbure-scalaire-flot-ricci-travaux-anterieurs.md) donne les autres emplois.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| W.-X. Shi, [*Deforming the metric on complete Riemannian manifolds*](https://doi.org/10.4310/jdg/1214443292) | 1989 | M1, réf. 11, p. 8. Les estimations de dérivées convertissent une borne de courbure en contrôle sur un cylindre plus petit (aussi M2, réf. 28, p. 11). | à verser |
| M. Stolarski, [*Curvature Blow-up in Doubly-warped Product Metrics Evolving by Ricci Flow*](https://arxiv.org/abs/1905.00087v1) | 2024 | M1, réf. 12, p. 2,4,9. La construction doublement gauchie fournit le flot et ses estimations pondérées. M1 rend quantitative l’obstruction de signe. | à verser |
| Richard H. Bamler et Qi S. Zhang, [*Heat kernel and curvature bounds in Ricci flows with bounded scalar curvature*](https://arxiv.org/abs/1501.01291v3) | 2017 | M2, réf. 3, p. 8–11. Les estimations de chaleur et la conversion d’une borne scalaire en borne locale de courbure de Ricci interviennent au rayon contrôlé. | à verser |
| OpenAI, [*Path selection and an elliptic inequality on degenerating Ricci-flat trees*](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Path-selection-and-an-elliptic-inequality-on-degenerating-Ricci-flat-trees-September-24-2026/paper.pdf) | 2026 | M2, réf. 25, p. 6. L’inégalité statique sur l’arbre fixé exclut la concentration résiduelle qui empêcherait le prolongement. | [[3 - Veille OpenAI Math/openai-math-351\|fiche de la famille 351]] |
| Miles Simon, *Some integral curvature estimates for the Ricci flow in four dimensions* | 2020 | M2, réf. 30, p. 12. L’évolution du quotient de courbures et son intégration fournissent une estimation propre à la dimension quatre. | à verser |
| Daniel Perrucci et Marie-Françoise Roy, [*Elementary recursive quantifier elimination based on Thom encoding and sign determination*](https://arxiv.org/abs/1609.02879v2) | 2017 | M3, réf. 12, p. 23–24. Les formes de trace et les requêtes de signe permettent d’éliminer une variable au cours de la sélection du chemin. | à verser |

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-03-resolution-poincare-par-le-flot-de-ricci-avec-chirurgie|Résolution · Comment reconnaître la sphère de dimension trois en laissant sa géométrie évoluer, quand l’évolution se brise en chemin ?]] (précise qu'en grande dimension une courbure scalaire bornée n'empêche pas l'explosion, ce qui délimite l'hypothèse de dimension trois de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-351/README.md`](../../../fiches/openai-math-351/README.md)
