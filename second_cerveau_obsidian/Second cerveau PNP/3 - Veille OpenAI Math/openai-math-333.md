---
aliases:
  - "Famille 333 · Réaliser la métrique d’une surface fermée dans l’espace à quatre dimensions"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-333/README.md"
---

# Famille 333 · Réaliser la métrique d’une surface fermée dans l’espace à quatre dimensions

Statut — Appui local à la lecture de CYC-0027, pour sa moyenne sur deux faces.  
Relevé — 2026-11-28  
Mots-clés — immersion isométrique, surface fermée, correction périodique, moyenne, parité des faces  
Concepts — modele, transfert, verification
Repasse — 2026-12-03, GPT (repasse complète, lot 47)

## Questions et réponses

**Comment donner à une surface fermée toutes ses longueurs prescrites dans un espace à quatre dimensions ?** On part d’une immersion trop courte, puis on décompose le défaut de métrique en corrections portées par des disques. Chacune converge avec toutes ses dérivées et préserve les conditions nécessaires à la suivante.

**Une surface riemannienne lisse fermée quelconque peut-elle être réalisée isométriquement dans ℝ⁴ ?** Le manuscrit obtient une immersion lisse préservant les produits scalaires tangents, y compris pour les surfaces non orientables. Une immersion peut avoir des points doubles.

**Quel test de moyenne distingue les paires de signes (1,−1) et (1,1) sur deux faces ?** Toute différence obtenue en échangeant les deux faces a une somme nulle. La première paire est une telle différence, tandis que la deuxième a une moyenne égale à un.

## En mots simples

On part d’un dessin de la surface où toutes les courbes sont trop courtes. L’écart à combler se partage en corrections qui agissent chacune dans une direction sur une petite région. Une oscillation ajoute la longueur voulue et des ajustements successifs éliminent son erreur. On peut alors passer à la région suivante. Le dessin final conserve les longueurs des courbes, même si deux points de la surface se retrouvent au même endroit.

## Le résultat du manuscrit

Peut-on dessiner une surface dans l’espace euclidien à quatre dimensions en conservant la longueur de chaque courbe tracée sur elle ? Pour toute surface lisse compacte sans bord $M$ et toute métrique riemannienne lisse $g$ sur $M$, le manuscrit construit une application lisse $F$ dans $\mathbb R^4$ telle que $\langle dF_p(v),dF_p(w)\rangle=g_p(v,w)$ pour tout point $p$ et tous vecteurs tangents $v,w$ en ce point. La positivité de $g$ rend la différentielle injective. Deux points distincts de la surface peuvent avoir la même image. Le théorème admet les surfaces non orientables ou non connexes, quelle que soit leur courbure. Les données sont une variété et un champ de formes quadratiques lisses, sans taille d’encodage en bits spécifiée. M1 est l’unique manuscrit de la famille [M1, p. 2, théorème 1.1]. [Manuscrit du 23 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-isometric-immersions-of-closed-surfaces-into-Euclidean-four-space-September-23-2026/paper.pdf)

La preuve part d’une immersion dont la métrique est trop petite dans chaque direction. Elle décompose ce qui manque en une somme finie de termes $a_j^2(dx_j)^2$, chacun porté par un disque et n’ajoutant de longueur au carré que selon une forme linéaire $dx_j$. Chaque ajout préserve les conditions géométriques nécessaires aux disques suivants. Le nombre d’ajouts est fini, mais chaque correction exacte utilise une suite infinie qui converge avec ses dérivées de tout ordre [M1, p. 4, §1.2 ; p. 8, proposition 3.1 ; p. 36, lemme 9.2 ; p. 39, §9.3].

## Ce qui a débloqué

- **Familles** — décomposition, approximation
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Ramener l’égalité de deux métriques sur toute la surface à des corrections locales de rang un.
- **Sphère d’accueil** — analyse
- **Outil** — Répartir le défaut entre des disques, dans une seule direction à la fois. — ancrage : « Elle décompose ce qui manque en une somme finie de termes $a_j^2(dx_j)^2$, chacun porté par un disque et n’ajoutant de longueur au carré que selon une forme linéaire $dx_j$. »
- **Hypothèse qui rend l’outil applicable** — L’immersion de départ a un déficit de longueur dans toutes les directions. — ancrage : « La preuve part d’une immersion dont la métrique est trop petite dans chaque direction. »
- **Forme d’obstacle levé** — Les corrections exactes locales s’enchaînent en conservant les conditions des étapes suivantes. — ancrage : « Chaque ajout préserve les conditions géométriques nécessaires aux disques suivants. »
- **Ce que l’outil ne donne pas** — La construction garantit l’injectivité de la différentielle en chaque point. Elle autorise des points doubles.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce qui passe du cercle aux faces booléennes

**Dans la preuve.** Pour corriger une erreur qui oscille au cours d’un tour de cercle, les auteurs en retirent la moyenne. La fluctuation obtenue possède une primitive périodique, que l’on peut choisir de moyenne nulle. Une dérivée périodique a toujours une intégrale nulle sur un tour. Le terme moyen requiert donc un traitement distinct dans la construction [M1, p. 26, §7.1 et lemme 7.2, équation (7.3)].

**Dans le laboratoire.** CYC-0027 fixe trois entrées d’un circuit comme pivots. Pour une classe $R$ et un réglage $z$ des autres entrées, les huit valeurs de la face forment un octet $R(\cdot,z)$. Son signe vaut $+1$ si le nombre de bits à un est pair, $-1$ sinon. Leur moyenne $\rho_R$ multiplie le déséquilibre $C_R$ entre arêtes issues d’octets pairs et impairs dans la formule du solde. À quatre entrées, il n’y a que deux faces, et l’octet de la première vaut zéro par définition. [Démonstration de CYC-0027](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0027.md)

**Transfert et calcul.** Sur ces deux faces, on peut remplacer la dérivée sur le cercle par la différence $Du(z)=u(1-z)-u(z)$. Ses deux valeurs ont toujours pour somme zéro. Si le second octet vaut 01 en hexadécimal, les signes sont $(1,-1)$ et constituent exactement $Du$ pour $u=(0,1)$. Si l’octet vaut 03, les signes sont $(1,1)$ et la moyenne vaut 1. Aucun choix de $u$ ne produit ce couple de signes par différence. En parcourant les 256 octets possibles, on retrouve 128 classes de moyenne zéro et 128 de moyenne un. Le calcul certifie l’annulation du facteur de face dans le premier groupe. Dans la classe 03, le laboratoire trouve $C_R=168$ au rayon de quatre portes, et toute cette contribution subsiste avant normalisation. [Décompte archivé](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0027-classes.txt) · [Contrôle de la classe 03](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0027.md)

**Verdict.** L’opération de centrage utilisée par M1 explique l’annulation déjà établie sur les faces équilibrées de CYC-0027. Elle ne borne ni le déséquilibre des arêtes dans les autres classes ni leur poids cumulé aux rayons prescrits.

## Contrôles et portée

Lecture ciblée du PDF de 41 pages et du texte paginé, avec contrôle visuel à 200 ppp des pages 2, 26 et 36. La contre-lecture a porté sur l’injectivité de la différentielle, les deux niveaux d’itération et la condition de moyenne nulle. Le test sur les 256 octets a été recalculé en arithmétique exacte. Le nombre de 168 arêtes provient de la critique locale. L’index Lean fourni répertorie le compagnon sur la non-immersion locale dans l’espace à trois dimensions, sans entrée trouvée pour le théorème 1.1 de M1. Aucune compilation locale. Cette lecture ciblée à lecteur unique ne constitue pas un audit indépendant de la démonstration géométrique.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-isometric-immersions-of-closed-surfaces-into-Euclidean-four-space-September-23-2026/paper.pdf) et les passages où le manuscrit emploie chaque travail.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Gustave Choquet, [*Les travaux de Nash et Kuiper sur le plongement isométrique des C¹-variétés riemanniennes dans l’espace euclidien*](<https://www.numdam.org/item/SB_1956-1958__4__139_0/>) | 1958 | [M1, réf. 2, p. 20](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-isometric-immersions-of-closed-surfaces-into-Euclidean-four-space-September-23-2026/paper.pdf#page=20) · Décrit la boucle de vitesses périodique qui ajoute un terme de rang un à la métrique. | à verser |
| Misha Gromov, [*Geometric, algebraic and analytic descendants of Nash isometric embedding theorems*](<https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/nash-copy-Oct9.pdf>) | 2015 | [M1, réf. 5, p. 3, 5, 20](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-isometric-immersions-of-closed-surfaces-into-Euclidean-four-space-September-23-2026/paper.pdf#page=3) · Décrit la correction oscillante de rang un dont M1 adapte la boucle. | à verser |
| Anders Källén, [*Isometric embedding of a smooth compact manifold with a metric of low regularity*](<https://doi.org/10.1007/BF02385981>) | 1978 | [M1, réf. 8, p. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-isometric-immersions-of-closed-surfaces-into-Euclidean-four-space-September-23-2026/paper.pdf#page=13) · Précédent de l’ajustement fini des amplitudes oscillantes dans l’équation de la moyenne. | à verser |
| N. H. Kuiper, *On C¹-isometric imbeddings. I* | 1955 | [M1, réf. 9, p. 20](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-isometric-immersions-of-closed-surfaces-into-Euclidean-four-space-September-23-2026/paper.pdf#page=20) · Fournit l’oscillation de vitesse pour ajouter un tenseur de rang un. | à verser |
| John Nash, [*C1-isometric imbeddings*](<https://doi.org/10.2307/1969840>) | 1954 | [M1, réf. 12, p. 20](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-isometric-immersions-of-closed-surfaces-into-Euclidean-four-space-September-23-2026/paper.pdf#page=20) · Fournit le principe de correction oscillante d’une immersion courte. | à verser |
| John Nash, [*The imbedding problem for Riemannian manifolds*](<https://mccuan.math.gatech.edu/courses/6455/nash55.pdf>) | 1956 | [M1, réf. 13, p. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-isometric-immersions-of-closed-surfaces-into-Euclidean-four-space-September-23-2026/paper.pdf#page=15) · Introduit le lissage dans l’itération avec perte de dérivées. | à verser |
| Jürgen Moser, [*A rapidly convergent iteration method and non-linear partial differential equations—I*](<https://numdam.org/item/ASNSP_1966_3_20_2_265_0/>) | 1966 | [M1, réf. 11, p. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-isometric-immersions-of-closed-surfaces-into-Euclidean-four-space-September-23-2026/paper.pdf#page=15) · Développe l’itération avec lissage utilisée comme modèle pour passer aux ordres de dérivation successifs. | à verser |
| Richard S. Hamilton, [*The inverse function theorem of Nash and Moser*](<https://doi.org/10.1090/S0273-0979-1982-15004-2>) | 1982 | [M1, réf. 6, p. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-isometric-immersions-of-closed-surfaces-into-Euclidean-four-space-September-23-2026/paper.pdf#page=15) · Expose l’organisation des estimations avec perte de dérivées. M1 établit directement ses propres estimations. | à verser |
| E. G. Poznyak, [*Isometric immersions of two-dimensional Riemannian metrics in euclidean space*](<https://doi.org/10.1070/RM1973v028n04ABEH001591>) | 1973 | [M1, réf. 15, p. 26](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-isometric-immersions-of-closed-surfaces-into-Euclidean-four-space-September-23-2026/paper.pdf#page=26) · Précédent des corrections isométriques asymptotiques d’ordre fini, ici écrites par récurrence périodique. | à verser |
| Arthur Sard, [*The measure of the critical values of differentiable maps*](<https://doi.org/10.1090/S0002-9904-1942-07811-6>) | 1942 | [M1, réf. 16, p. 38](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-isometric-immersions-of-closed-surfaces-into-Euclidean-four-space-September-23-2026/paper.pdf#page=38) · Permet de choisir des niveaux réguliers pour assurer la transversalité des bords de disques. | [[3 - Veille OpenAI Math/openai-math-262\|Valeurs régulières dans la famille 262]] |
| Hassler Whitney, [*The singularities of a smooth n-manifold in (2n−1)-space*](<https://doi.org/10.2307/1969266>) | 1944 | [M1, réf. 17, p. 35](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Smooth-isometric-immersions-of-closed-surfaces-into-Euclidean-four-space-September-23-2026/paper.pdf#page=35) · Donne une immersion ordinaire de départ pour toute surface fermée. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-333/README.md`](../../../fiches/openai-math-333/README.md)
