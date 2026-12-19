---
aliases:
  - "Famille 358 · Une variété sans points conjugués dont la topologie interdit la courbure non positive"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-358/README.md"
---

# Famille 358 · Une variété sans points conjugués dont la topologie interdit la courbure non positive

Statut — Appui méthodologique local au certificat de couverture de CYC-0032.  
Relevé — 2026-11-28  
Mots-clés — géodésiques, points conjugués, recollement de tores, forme d’indice, minimisation quadratique  
Concepts — transfert, verification, borne
Repasse — 2026-12-03, GPT (repasse complète, lot 49)

## Questions et réponses

**Peut-on toujours changer la métrique d’un espace fermé sans points conjugués pour rendre sa courbure partout négative ou nulle ?** En dimension trois, deux pièces peuvent être recollées de sorte que leur topologie interdise une telle métrique. Sur ce même espace, le manuscrit construit pourtant une métrique dont la forme d’indice exclut les points conjugués.

**Une métrique sans points conjugués assure-t-elle l’existence d’une métrique de courbure sectionnelle partout non positive ?** Le manuscrit construit une variété fermée orientable de dimension trois portant une métrique sans points conjugués alors que toute métrique lisse y possède un plan de courbure positive.

**Comment quantifier l’amélioration du résidu quand on ajoute une indicatrice de clause ?** On minimise la norme au carré du résidu après soustraction d’un multiple de l’indicatrice. La complétion du carré exprime le gain par la projection sur cette nouvelle direction.

## En mots simples

On assemble deux pièces en identifiant leurs bords dans des directions différentes. Une courbure partout négative ou nulle imposerait des angles droits incompatibles sur le bord commun. Il reste à réaliser l’autre condition, qui porte sur les déformations des trajectoires suivant la géométrie de l’espace. On insère un raccord dont les contributions à la variation se contrôlent sur chaque passage. Leur somme interdit à une déformation infinitésimale non triviale de s’annuler deux fois le long d’une même géodésique.

## Résultat du manuscrit

Des points sont conjugués le long d’une géodésique lorsqu’une variation infinitésimale de cette géodésique, décrite par un champ de Jacobi non identiquement nul, s’annule à deux instants distincts. Une courbure sectionnelle partout inférieure ou égale à zéro exclut ce phénomène. Si une variété admet une métrique sans points conjugués, peut-on au moins **changer de métrique** pour obtenir cette condition de courbure ? M1, unique manuscrit de la famille, construit un contre-exemple en dimension trois. Il existe une variété lisse, fermée, connexe et orientable qui porte une métrique riemannienne lisse sans points conjugués et sur laquelle **toute** métrique riemannienne lisse possède un plan tangent de courbure sectionnelle strictement positive. C’est un théorème d’existence sur une variété fixée, sans paramètre de taille d’entrée. [M1, p. 1, introduction et p. 2, théorème 1.1] [Manuscrit du 24 septembre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Three-Manifold-Without-Conjugate-Points-and-Without-a-Nonpositively-Curved-Metric-September-24-2026/paper.pdf)

**Pourquoi la topologie interdit cette courbure.** Les deux pièces sont des produits d’un tore privé d’un disque ouvert par un cercle. Sur leur tore de jonction, le bord de la surface et la fibre circulaire ont pour classes respectives $h_i$ et $f_i$. Le recollement impose $h_2=h_1+f_1$ et $f_2=h_1$. Si le groupe fondamental agissait proprement et cocompactement par isométries sur un espace CAT(0) propre non vide, les deux classes de chaque pièce agiraient sur un même plan euclidien par des translations orthogonales. En effet, le bord est un commutateur, à inversion près, dans le centralisateur de la fibre et sa translation a une composante nulle selon cette fibre. Pour les vecteurs $u,v$ de la première pièce, on aurait donc $u\perp v$ et $(u+v)\perp u$. La seconde égalité donnerait $\|u\|^2=0$, alors que $u$ est un vecteur non nul du réseau de translations. L’obstruction exclut même toute métrique de longueur localement CAT(0) induisant la topologie de la variété. [M1, p. 3, (2.1), p. 4, théorème 2.1 et p. 5, (2.6) et corollaire 2.2]

**Pourquoi la métrique construite évite les points conjugués.** Un cylindre de tores relie les pièces. La matrice inverse de la métrique sur ses tores varie de façon concave. Un terme de bord doit encore être contrôlé pour les géodésiques qui repartent du côté par lequel elles sont entrées. Le même petit paramètre positif convient aux deux côtés et à toutes ces excursions, y compris très longues, avec des valeurs du champ libres aux extrémités. La somme des formes d’indice sur les visites entières, complétée par l’intégrale sur le reste de la géodésique, est alors positive ou nulle pour tout champ lisse à support compact. Le critère de la forme d’indice exclut les points conjugués. [M1, p. 7, lemme 3.1, p. 14, proposition 5.1, p. 18, proposition 5.5 et p. 19–20, proposition 6.1 et lemme 6.2]

## Ce qui a débloqué

- **Familles** — construction, local-global
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Le recollement impose des conditions incompatibles aux translations si la courbure est partout non positive. Pour la métrique construite, l’argument assemble des estimations de variation le long d’une géodésique.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — La somme des formes d’indice sur les excursions et sur le reste de la géodésique contrôle la variation globale. — ancrage : « La somme des formes d’indice sur les visites entières, complétée par l’intégrale sur le reste de la géodésique, est alors positive ou nulle pour tout champ lisse à support compact. »
- **Hypothèse qui rend l’outil applicable** — Le même paramètre doit contrôler les excursions des deux côtés, quelle que soit leur durée et pour des valeurs libres aux extrémités. — ancrage : « Le même petit paramètre positif convient aux deux côtés et à toutes ces excursions, y compris très longues, avec des valeurs du champ libres aux extrémités. »
- **Forme d’obstacle levé** — Il faut contrôler les termes de bord des chemins qui ressortent du raccord par leur côté d’entrée. — ancrage : « Un terme de bord doit encore être contrôlé pour les géodésiques qui repartent du côté par lequel elles sont entrées. »
- **Ce que l’outil ne donne pas** — Dans le certificat discret, les seuls comptes individuels et par paires peuvent coïncider malgré des verdicts opposés.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Une étape transportable au cercle signé

**Dans M1.** Pour une excursion revenant au même bord, $p$ désigne l’impulsion conservée dans le tore, $e$ la direction de coordonnée distinguée au bord, $S$ une forme bilinéaire symétrique définie positive sur les covecteurs et $\mu>0$ le poids du terme de bord. Pour resserrer la borne sur la variation, le lemme 5.3 minimise en $\alpha\in\mathbb R$ le facteur $S(p-\alpha e,p-\alpha e)+\alpha^2/\mu$. Compléter le carré donne le minimum

$$
S(p,p)-\frac{S(p,e)^2}{S(e,e)+\mu^{-1}}.
$$

Le carré soustrait mesure le gain fourni par une seule direction dont on connaît la corrélation avec la quantité à borner. [M1, p. 16, lemme 5.3, (5.7)–(5.8)]

**Dans le laboratoire.** CYC-0032 reçoit un ordre cyclique explicite sur $n\ge5$ lampes et des clauses portant chacune sur trois lampes distinctes. Sur les mots du cercle sans triple consécutif monochrome, $X_i$ indique qu’une clause est violée. Chaque modèle contribue exactement un au carré du résidu $r=\mathbf 1-\sum_i a_iX_i$. Ainsi $\|r\|^2<1$ certifie l’absence de modèle, où la norme au carré est la somme des carrés sur les mots. Le cycle optimise déjà tous les coefficients à partir des tailles d’événements et de leurs intersections par paires. [Démonstration du cycle 32, § 1–2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Inférence et contrôle.** Pour examiner une clause supplémentaire d’indicatrice $X$, on peut reprendre la complétion du carré avec le produit scalaire des fonctions sur les mots. Le résidu $r$ joue le rôle de $p$, et $X$ celui de $e$. La quantité $\|r-\alpha X\|^2+\alpha^2/\mu$ majore encore le nombre de modèles de la formule augmentée. Son minimum vaut $\|r\|^2-\langle r,X\rangle^2/(\|X\|^2+\mu^{-1})$. Le produit mixte se calcule avec les comptes déjà prévus, puisque $\langle r,X\rangle=|E|-\sum_i a_i|E_i\cap E|$, où $E$ et $E_i$ sont les événements indiqués par $X$ et $X_i$.

J’ai énuméré les 32 mots de longueur cinq. Dix passent les fenêtres du cercle. Sur les lampes $(1,2,4)$, sept clauses excluant tous les triplets sauf $000$ laissent pour seul modèle $00101$. Avec les sept coefficients égaux à un, le résidu est l’indicatrice de ce seul mot. La huitième clause exclut $000$, donc son indicatrice $X$ est exactement ce résidu. Pour $\mu=2$, on minimise $(1-\alpha)^2+\alpha^2/2$ en $\alpha=2/3$. Le résultat $1/3<1$ certifie la couverture. Avant l’ajout, le résidu valait exactement un en norme carrée et le mot survivait. Le cycle obtient déjà zéro après l’ajout en prenant les huit coefficients égaux à un. L’appui concerne la justification d’une mise à jour scalaire du certificat. Il ne distingue pas les deux instances à six lampes qui ont les mêmes comptes simples et doubles et des verdicts opposés. [Témoins du cycle 32, § 2 et 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Verdict.** La preuve géométrique fournit une dérivation élémentaire d’une étape du certificat de CYC-0032. Le théorème d’existence sur les métriques n’apporte ici ni nouvelle classe décidée ni borne de complexité pour SAT.

**Portée des contrôles.** Lecture ciblée du texte paginé du PDF de 22 pages, avec confrontation sur les images des pages 2, 5 et 16 pour les quantificateurs, l’obstruction et le terme $\mu^{-1}$. L’exemple à cinq lampes a été recalculé par énumération et en fractions exactes. L’index officiel répertorie la déclaration Lean « OAI.ThreeManifold.main_theorem » dans « OAI/Geometry/ConjugatePoints/ThreeManifold.lean ». Cette lecture de l’index ne vérifie ni le contenu exact de la déclaration ni une compilation par un tiers. Aucune compilation locale. La contre-lecture a été effectuée par le rédacteur et la fiche reste sans audit indépendant. [Index officiel à la révision lue](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 22](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Three-Manifold-Without-Conjugate-Points-and-Without-a-Nonpositively-Curved-Metric-September-24-2026/paper.pdf#page=22) et les passages où chaque travail intervient.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Francis Bonahon, [*Low-Dimensional Geometry: From Euclidean Surfaces to Hyperbolic Knots*](https://doi.org/10.1090/stml/049) | 2009 | M1, réf. 1, p. 9. La construction par quadrilatère idéal donne un tore percé dont le bout admet des horocycles de la longueur voulue. | à verser |
| Martin R. Bridson et André Haefliger, [*Metric Spaces of Non-Positive Curvature*](https://doi.org/10.1007/978-3-662-12494-9) | 1999 | M1, réf. 2, p. 5. Le théorème de décomposition de l’ensemble minimal d’une translation impose les directions de translation sur le tore commun. | à verser |
| Sergei Ivanov et Vitali Kapovitch, *Manifolds without conjugate points and their fundamental groups* | 2014 | M1, réf. 5, p. 2. L’équivalence en dimension trois permet de déduire aussi l’obstruction aux métriques sans points focaux. | à verser |
| Michael Kapovich et Bernhard Leeb, *Actions of discrete groups on nonpositively curved spaces* | 1996 | M1, réf. 6, p. 3. Le cadre des actions géométriques de groupes donne l’obstruction que M1 redémontre avec son recollement explicite. | à verser |
| Bernhard Leeb, *3-manifolds with(out) metrics of nonpositive curvature* | 1995 | M1, réf. 7, p. 3. Le recollement de deux pièces reprend l’exemple dont les conditions métriques au bord sont incompatibles. | à verser |
| John Milnor, [*Morse Theory*](https://doi.org/10.1515/9781400881802) | 1963 | M1, réf. 8, p. 2,19–20. La positivité de la forme d’indice le long de chaque géodésique exclut les points conjugués. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-358/README.md`](../../../fiches/openai-math-358/README.md)
