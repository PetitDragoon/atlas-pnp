---
aliases:
  - "Famille 087 · Les conjectures de Mahler et la médiane de trois témoins booléens"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-087/README.md"
---

# Famille 087 · Les conjectures de Mahler et la médiane de trois témoins booléens

Statut — Appui explicatif ciblé au cycle CYC-0004, par un lemme du manuscrit symétrique.  
Relevé — 2026-11-28  
Mots-clés — produit de Mahler, polaire, point de Santaló, largeur de Gromov, médiane de Hamming, 2-CNF  
Concepts — borne, restriction, compression, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 23)

## Questions et réponses

**Jusqu’où peut descendre le produit des volumes d’un corps convexe et de son polaire, et quelles formes atteignent ce minimum ?** Dans le cas symétrique, les corps extrémaux sont construits à partir de segments centrés par produits cartésiens et sommes directes, à changement linéaire inversible près. Dans le cas général, on place le centre de manière à minimiser le volume du polaire et seuls les simplexes atteignent la borne.

**Pourquoi la majorité bit par bit est-elle la médiane de trois témoins booléens ?** Pour chaque coordonnée, deux mots au moins coïncident. Tout point qui est entre ces deux mots pour la distance de Hamming reprend ce bit. La majorité ainsi formée satisfait les trois égalités de médiane.

**D’où vient la fermeture par majorité du support projeté utilisé au cycle 4 ?** Elle provient des clauses binaires et du choix de prolongements pour les trois témoins. L’interprétation métrique indique la médiane à tester, sans établir cette fermeture pour une formule arbitraire.

## En mots simples

Quand on étire un corps convexe, le corps défini par ses contraintes duales se contracte dans la direction correspondante. On cherche la plus petite valeur possible du produit de leurs volumes. Pour un corps symétrique, une preuve utilise des simplexes contenus dans le polaire et examine les formes qui atteignent exactement la borne. Pour un corps quelconque, le choix du centre compte et le minimum caractérise les simplexes. Une autre preuve du cas symétrique fait entrer des boules dans le produit des deux corps.

## Ce qui a débloqué

- **Familles** — transformation, géométrisation
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Dans le cas général, relever le corps en un cône et remplacer les volumes par des intégrales duales. Dans le cas symétrique, exploiter des simplexes inscrits ou des plongements de boules.
- **Sphère d’accueil** — analyse
- **Outil** — Comparaison d’intégrales sur deux cônes duaux par projections gaussiennes dans le cas général. — ancrage : « Sa preuve relève le corps dans un cône en dimension $n+1$ et compare des intégrales sur ce cône et son dual à l’aide de projections gaussiennes. »
- **Hypothèse qui rend l’outil applicable** — Le corps est compact, convexe et d’intérieur non vide. Dans le cas général, le volume polaire est minimisé sur les translations du centre. — ancrage : « Pour tout $n\ge1$ et tout corps $K$, le point de Santaló $s(K)$ est l’unique point intérieur qui minimise le volume du polaire translaté. »
- **Forme d’obstacle levé** — Dans le cas général il fallait, avec le bon centre, identifier les corps qui atteignent la borne. — ancrage : « Le manuscrit établit $|K|\,|(K-s(K))^\circ|\ge (n+1)^{n+1}/(n!)^2$, avec égalité exactement pour les simplexes. »
- **Ce que l’outil ne donne pas** — Le passage des volumes aux intégrales de fonctions convexes conserve la borne et laisse les égalités fonctionnelles à déterminer.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultats des trois manuscrits

Quand on étire un corps convexe dans une direction, son polaire se contracte dans la direction correspondante. Quel est le plus petit produit possible de leurs volumes ? Un corps est ici un convexe compact d’intérieur non vide de $\mathbb R^n$. Pour un corps $K$ contenant l’origine à l’intérieur, son polaire $K^\circ$ est l’ensemble des $y$ tels que $\langle x,y\rangle\le 1$ pour tout $x\in K$. Les énoncés portent sur la dimension $n$ et sur tous les corps de la classe indiquée. Ils ne fixent aucun encodage fini de $K$ ni temps de calcul en bits.

**M1 · Corps symétriques.** Pour tout entier $n\ge1$ et tout corps $K=-K$, le manuscrit établit $|K|\,|K^\circ|\ge 4^n/n!$. L’égalité caractérise les images linéaires inversibles de polytopes de Hanner, obtenus à partir de segments centrés par produits cartésiens et sommes directes de type $\ell_1$. La preuve minore une intégrale de volumes de simplexes inclus dans le polaire. Dans le cas d’égalité, elle obtient une médiane pour chaque triple de points dans la norme dont $K^\circ$ est la boule unité. Cette propriété intervient ensuite dans la classification. [M1, p. 2, théorème 1.1, p. 3–4, stratégie de preuve, p. 21–23, proposition 8.1 et lemme 8.2]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-symmetric-Mahler-conjecture-and-its-equality-cases-September-22-2026/paper.pdf)

**M2 · Corps généraux.** Pour tout $n\ge1$ et tout corps $K$, le point de Santaló $s(K)$ est l’unique point intérieur qui minimise le volume du polaire translaté. Le manuscrit établit $|K|\,|(K-s(K))^\circ|\ge (n+1)^{n+1}/(n!)^2$, avec égalité exactement pour les simplexes. Sa preuve relève le corps dans un cône en dimension $n+1$ et compare des intégrales sur ce cône et son dual à l’aide de projections gaussiennes. En dimension deux, le minimum général est $27/4$ pour le triangle. Le carré centré de côté 2 et son polaire, un losange d’aire 2, donnent $4\times2=8$, le minimum symétrique de M1. [M2, p. 1, théorème 1.1, p. 2–3, stratégie de preuve]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Mahler-Conjecture-for-General-Convex-Bodies-September-22-2026/paper.pdf)

**Forme fonctionnelle.** Les deux corollaires 1.2 remplacent le polaire par la conjuguée convexe $\varphi^*(y)=\sup_x(\langle x,y\rangle-\varphi(x))$. Pour $n\ge1$, $\varphi$ propre, convexe, semi-continue inférieurement et $0<\int_{\mathbb R^n} e^{-\varphi}<\infty$, le produit des intégrales de $e^{-\varphi}$ et de $e^{-\varphi^*}$ vaut au moins $e^n$, et au moins $4^n$ si $\varphi$ est paire. La seconde intégrale peut être infinie. La déduction fait appel aux inégalités géométriques en toutes dimensions et laisse ouverte dans cet argument la classification des fonctions extrémales. [M1, p. 4–5, corollaire 1.2 et sa preuve] · [M2, p. 4, corollaire 1.2, p. 40–41, §8.1].

**M3 · Boules symplectiques.** Pour tout $n\ge2$, tout corps $K=-K$ et toute capacité $0<c<4$, une boule ouverte de dimension $2n$ et de capacité $c$ admet un plongement symplectique lisse dans $\operatorname{int}K\times\operatorname{int}K^\circ$. La largeur de Gromov, borne supérieure des capacités admissibles, vaut 4. Le plongement préserve le volume $c^n/n!$. En faisant tendre $c$ vers 4, on retrouve la borne de M1. Le cas $n=1$ se vérifie sur les intervalles. Ce second chemin vers la borne symétrique laisse à M1 la classification des cas d’égalité. [M3, p. 1, théorème 1.1, p. 16–17, corollaire 5.3]. [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Symplectic-Balls-in-Symmetric-Polar-Products-September-22-2026/paper.pdf)

## Le témoin du laboratoire

**Fait local.** Dans CYC-0004, un mot du bord est accepté s’il se prolonge en une solution du bloc. Pour une 2-CNF, le cycle calcule ce support sur tout arbre fourni et le représente en au plus $\max(1,2b^2)$ clauses pour $b$ variables visibles. Il emploie aussi la majorité de trois solutions pour certifier qu’un support donné échappe à ce format. [Manuscrit du cycle, §2–3](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0004.md) · [Rapport de décision](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0004.md)

**Transfert.** Une médiane métrique $m$ de trois points vérifie $d(a,m)+d(m,b)=d(a,b)$ pour chacune des trois paires. Dans M1, prenons le cube $K=[-1,1]^b$. Son polaire est la boule unité de la norme $\ell_1$. Sur les mots de $\{0,1\}^b$, cette distance compte les bits différents. Deux des trois mots s’accordent sur chaque bit. Pour se trouver entre ces deux mots, la médiane doit reprendre ce bit. La majorité coordonnée est donc l’unique médiane et satisfait les trois égalités. Pour que cette médiane reste dans un support de solutions, il faut encore un argument sur les clauses. Si la majorité falsifiait une clause binaire, chacun des deux littéraux serait faux dans au moins deux des trois solutions. L’une des solutions les falsifierait donc tous deux. Oublier des variables conserve cette fermeture, car on peut prendre la majorité des trois prolongements avant de les projeter. [M1, p. 21, proposition 8.1] · [Argument booléen du cycle](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0004.md)

**Test recalculé.** Le bloc local $(x\lor y\lor h)\land(\neg h\lor z)$ a seize affectations possibles avant la projection. Après l’oubli de $h$, il accepte les sept mots $(x,y,z)$ différents de $000$. Parmi eux, $100,010,001$ sont deux à deux à distance 2. Leur médiane $000$ se trouve à distance 1 de chacun et le bloc la rejette. Ces trois mots et ce rejet certifient que le support ne peut s’écrire en 2-CNF, même en autorisant des variables existentielles supplémentaires. [Témoin du cycle](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0004.md)

**Verdict.** La médiane de M1 donne une lecture géométrique exacte du certificat déjà utilisé dans CYC-0004. La fermeture du support vient des clauses binaires. Les estimations de volume de M2 et de capacité de M3 ne testent pas cette fermeture et aucun gain de complexité n’en découle pour le cycle.

## Portée de la vérification

Les textes paginés correspondent aux 26, 72 et 19 pages des trois PDF. Les énoncés, constantes et quantificateurs ont été contrôlés sur les images de M1 p. 2, 4 et 21, de M2 p. 1 et 4 et de M3 p. 1. La contre-lecture a porté sur le choix du centre, la parité du potentiel, la capacité strictement inférieure à 4 et la différence entre médiane de l’espace et médiane appartenant au support. L’énumération locale a parcouru les seize affectations et vérifié les trois égalités de distances.

À la révision `3344da59991ed94f9ba711217b29c1d760badfa6`, l’index Lean répertorie `OAI.SymmetricMahler.symmetric_mahler`, `OAI.SymmetricMahler.symmetric_mahler_equality` et `OAI.SymmetricPolar.symmetric_polar_main`. Aucun résultat correspondant à M2 n’y a été identifié. Ce relevé atteste les déclarations répertoriées. Aucun journal de compilation tiers n’a été vérifié et aucune preuve Lean n’a été recompilée ici. La lecture ciblée et les calculs sont ceux d’un seul lecteur, sans audit indépendant des preuves analytiques. [Index de formalisation](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages de preuve qui y renvoient. [M1, p. 23–26](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-symmetric-Mahler-conjecture-and-its-equality-cases-September-22-2026/paper.pdf#page=23) · [M2, p. 70–72](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Mahler-Conjecture-for-General-Convex-Bodies-September-22-2026/paper.pdf#page=70) · [M3, p. 17–19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Symplectic-Balls-in-Symmetric-Polar-Products-September-22-2026/paper.pdf#page=17). Le tableau retient les étapes décisives. [Liste complète des 27 travaux](../../../laboratoire/02_LITERATURE/produits-polaires-et-boules-symplectiques-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Renan Gross, *[A conformal Skorokhod embedding](<https://arxiv.org/abs/1905.00852>)* | 2019 | [M1, p. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-symmetric-Mahler-conjecture-and-its-equality-cases-September-22-2026/paper.pdf#page=7) et [M3, p. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Symplectic-Balls-in-Symmetric-Polar-Products-September-22-2026/paper.pdf#page=7) : application conforme donnant la loi uniforme au bord, tournée pour construire le domaine plan. | à verser |
| Allan B. Hansen et Åsvald Lima, *[The structure of finite dimensional Banach spaces with the 3.2. intersection property](<https://doi.org/10.1007/BF02392457>)* | 1981 | [M1, p. 23](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-symmetric-Mahler-conjecture-and-its-equality-cases-September-22-2026/paper.pdf#page=23) : classification des espaces de dimension finie satisfaisant la condition d’intersection. | à verser |
| Matthieu Fradelizi et Mathieu Meyer, *[Some functional inverse Santaló inequalities](<https://doi.org/10.1016/j.aim.2008.03.013>)* | 2008 | [M1, p. 4–5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-symmetric-Mahler-conjecture-and-its-equality-cases-September-22-2026/paper.pdf#page=4) et [M2, p. 40–41](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Mahler-Conjecture-for-General-Convex-Bodies-September-22-2026/paper.pdf#page=40) : passage de l’inégalité géométrique en toutes dimensions à l’inégalité fonctionnelle. | à verser |
| Bo’az Klartag, *[Isotropic constants and Mahler volumes](<https://arxiv.org/abs/1710.08084>)* | 2018 | [M2, p. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Mahler-Conjecture-for-General-Convex-Bodies-September-22-2026/paper.pdf#page=2) et 5 : expression du produit des volumes par deux intégrales sur des cônes duaux. | à verser |
| Jean-Jacques Moreau, *Décomposition orthogonale d’un espace hilbertien selon deux cônes mutuellement polaires* | 1962 | [M2, p. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Mahler-Conjecture-for-General-Convex-Bodies-September-22-2026/paper.pdf#page=10) : décomposition orthogonale d’un vecteur par projection sur deux cônes. | à verser |
| Jürgen Moser, *On the volume elements on a manifold* | 1965 | [M3, p. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Symplectic-Balls-in-Symmetric-Polar-Products-September-22-2026/paper.pdf#page=6) : transport de la boule par déformation des formes symplectiques. | à verser |
| Mikhael Gromov, *Pseudo holomorphic curves in symplectic manifolds* | 1985 | [M3, p. 16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Symplectic-Balls-in-Symmetric-Polar-Products-September-22-2026/paper.pdf#page=16) : impossibilité de plonger une boule de capacité supérieure dans le cylindre. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-087/README.md`](../../../fiches/openai-math-087/README.md)
