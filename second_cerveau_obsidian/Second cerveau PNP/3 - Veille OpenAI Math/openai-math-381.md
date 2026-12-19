---
aliases:
  - "Famille 381 · Sphères exotiques de dimension quatre : la structure lisse vue par des surfaces et par des monopôles"
origine: "veille"
releve: "2026-12-11"
source: "fiches/openai-math-381/README.md"
---

# Famille 381 · Sphères exotiques de dimension quatre : la structure lisse vue par des surfaces et par des monopôles

Statut — Six prépublications d’OpenAI du 4 décembre 2026, 465 pages. Lecture ciblée des énoncés principaux, de leurs hypothèses et des étapes annoncées, environ 45 pages lues ; démonstrations non auditées. Énoncé Lean lu, preuve formelle ni lue ni recompilée. Aucun appui établi pour une conclusion du laboratoire.  
Relevé — 2026-12-11  
Mots-clés — OpenAI, famille 381, conjecture de Poincaré lisse en dimension quatre, sphère d’homotopie, structure lisse exotique, module de lasagnes, homologie de Khovanov, recollement le long d’une coupure, largeur, équations de monopôles non abéliennes, invariant de Yamabe, somme connexe, monoïde, invariants, local-global, CYC-0002, CYC-0040  
Concepts — transfert, recollement, comptage, verification

## Questions et réponses

**Comment montrer que deux variétés de dimension quatre, indiscernables par l’homotopie et par la forme d’intersection, n’ont pas la même structure lisse ?** Les manuscrits annoncent deux réponses indépendantes sur la sphère de dimension quatre. La première évalue des surfaces fermées modulo des relations locales venues d’une homologie de nœuds : sur la sphère standard tout se ramène à un scalaire, alors que sur les sphères construites des paires de tores donnent une famille infinie de classes indépendantes [M1, p. 2, théorème 1.1]. La seconde compte avec signe les solutions d’équations de monopôles non abéliennes ; un compte non nul force, pour toute métrique, une partie négative de la courbure scalaire de norme L² au moins 8√2 π, ce qui exclut la métrique ronde, de courbure positive [M4, p. 2, théorème 1.1 ; M5, p. 1, théorème 1.1]. Les variétés obtenues sont fermées, lisses et homotopiquement équivalentes à la sphère, donc homéomorphes à elle ; le carnet n’a vérifié aucune démonstration.

**Ce recollement d’évaluations le long d’une coupure appuie-t-il une conclusion du laboratoire ?** Aucun appui établi. L’opération commune est la fusion de deux morceaux par les états de leur frontière, celle du cycle 2. Sur une 3-boule de coupure sans extrémités, le recollement devient un produit tensoriel sur ℂ et les dimensions se multiplient, comme les comptes de modèles de deux formules à variables disjointes (recalcul : 5 × 2 = 10). Sur les coupures décisives, M1 exclut par rigidité des caractères les entrelacs qui croisent les tores marqués, puis recolle sur l’algèbre des endomorphismes du vide, qui n’est pas ℂ, et calcule ces contributions par une théorie de représentations. Ces deux ingrédients tiennent aux groupes de nœuds choisis et n’ont pas de pendant connu pour une frontière de formule ; le résultat est un minorant de dimension, sans procédure ni certificat court.

## Vérification extérieure du 8 décembre 2026

La [[2 - Constatations du laboratoire/2026-12-12-alpoge-sutherland-sphere-exotique-quatre|comparaison par Andrew Sutherland]] donne les déclarations Lean des deux équipes, les implications qui les relient et les journaux du rejeu indépendant. Elle identifie la construction d’Alpöge diffusée par Manolescu et le développement OpenAI de cette famille.

## Complément de veille du 13 décembre 2026

La [livraison du 12 décembre](https://github.com/openai/math/pull/8) ajoute deux fichiers de cibles à cette famille. [SmoothPoincareClearing](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/SmoothPoincareClearing.lean) énonce à nouveau la négation de la conjecture lisse en dimension quatre. [YamabeFamily](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/YamabeFamily.lean#L99-L131) demande une infinité de sphères exotiques deux à deux non difféomorphes et une même constante $c>0$ pour toutes. Pour toute métrique lisse, la norme $L^2$ de la partie négative de la courbure scalaire doit être au moins $c$. L’invariant de Yamabe de chaque sphère doit appartenir à $[-8\sqrt2\pi,-c]$. Cet encadrement ne donne pas sa valeur exacte sur chaque sphère.

Les deux déclarations ont été lues à la révision `0a7d702ba75d`. Le contrôle du 8 décembre porte sur la révision antérieure. Il ne valide pas ces deux nouveaux fichiers. Les rubriques historiques ci-dessous décrivent le relevé initial.

## En mots simples

On a deux objets qui se ressemblent en tout point quand on les regarde de loin, et l’on veut prouver qu’ils diffèrent dans leur structure fine. Aucune mesure habituelle ne les sépare, parce que toutes donnent zéro sur l’un comme sur l’autre. L’idée est d’emprunter à une autre théorie une quantité qui se calcule morceau par morceau et qui ne dépend pas de la façon de découper. Sur l’objet simple, cette quantité se réduit à un seul nombre, car tout ce qu’on y dessine tient dans une petite région. Sur l’objet construit, elle prend une infinité de valeurs indépendantes, ou bien elle impose une courbure négative quelle que soit la forme choisie, ce qui suffit à séparer les deux.

## Ce qui a débloqué

- **Familles** — invariants, local-global
- **Sphère de départ** — géométrie et topologie (structures lisses sur la sphère de dimension quatre)
- **Transformation** — On remplace la question « ces deux variétés sont-elles difféomorphes ? » par le calcul de deux invariants empruntés ailleurs : un espace de surfaces modulo des relations locales tirées d’une homologie de nœuds, évalué par découpage, et un degré de monopôles non abéliens relié à la courbure scalaire.
- **Sphère d’accueil** — algèbre (homologie de Khovanov, catégorie annulaire, caractères dans PGL₂), équations et dynamique (équations de monopôles non abéliennes), géométrie et topologie (courbure scalaire et invariant de Yamabe)
- **Outil** — Un module de surfaces modulo les relations locales de l’homologie de Khovanov, évalué par recollement le long de coupures, et un compte signé de solutions de monopôles non abéliens. — ancrage : « L’outil décisif de M1 est le module de surfaces modulo les relations locales de l’homologie de Khovanov, évalué par recollement le long de coupures. »
- **Hypothèse qui rend l’outil applicable** — Après localisation en des traces choisies, les états de coupure qui croisent les tores marqués ne contribuent plus, et il reste un recollement sur l’algèbre des endomorphismes du vide. — ancrage : « Après localisation en des traces choisies, les entrelacs qui croisent les tores de coupure ne contribuent plus, et la projection sur la charge zéro laisse un recollement sur l’algèbre des endomorphismes du vide. »
- **Forme d’obstacle levé** — Il fallait séparer deux structures lisses sur une même sphère topologique, alors que les invariants classiques de dimension quatre y sont tous triviaux. — ancrage : « Sur une sphère d’homotopie, la forme d’intersection est de rang zéro et l’indice de Dirac est nul : aucun de ces deux invariants ne sépare les structures lisses »
- **Ce que l’outil ne donne pas** — Ni procédure de reconnaissance de la sphère standard, ni borne de coût ; M1 ne sait pas si les classes de tores restent indépendantes après une somme connexe arbitraire [M1, p. 2], et la conjecture de Schoenflies lisse reste ouverte [M1, p. 2].
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après les bibliographies lues de M1 (p. 175–177), M3 (p. 42), M4 (p. 56–57) et des extraits de celles de M2 et M5, avec les passages d’introduction qui les emploient. Elle retient les travaux décisifs ; le relevé exhaustif des six bibliographies reste à faire.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| M. H. Freedman, *The topology of four-dimensional manifolds* | 1982 | M1 réf. 3, p. 6 ; M4 réf. 1, p. 1. Une sphère d’homotopie lisse est homéomorphe à la sphère standard. | à verser |
| S. K. Donaldson, *An application of gauge theory to four-dimensional topology* | 1983 | M1 réf. 4, p. 3. Établit la distinction entre catégories lisse et topologique en dimension quatre. | à verser |
| M. Khovanov, *A categorification of the Jones polynomial* | 2000 | M1 réf. 9 ; M3 réf. 21, p. 3. Fournit l’homologie de nœuds dont viennent les relations locales. | à verser |
| D. Bar-Natan, *Khovanov’s homology for tangles and cobordisms* | 2005 | M1 réf. 33, p. 5. Formalisme des cobordismes planaires pour la catégorie locale. | à verser |
| K. Morrison, K. Walker et P. Wedrich (initiales telles qu’imprimées), *Invariants of 4-manifolds from Khovanov–Rozansky link homology* | 2022 | M1 réf. 16, p. 2 ; M2 réf. 6. Définit le module de lasagnes, objet central de M1, M2, M3 et M6. | à verser |
| K. Morrison et K. Walker, *Blob homology* | 2012 | M1 réf. 34, p. 6 ; M2 réf. 5, p. 4. Précédent de la forme « barre » du recollement. | à verser |
| C. Manolescu et I. Neithalath, *Skein lasagna modules for 2-handlebodies* | 2022 | M2 réf. 11, p. 4. Calculs par anses, précédent le plus proche des formules de recollement. | à verser |
| J. Batson et C. Seed, *A link-splitting spectral sequence in Khovanov homology* | 2015 | M2 réf. 35, p. 4. Déformation par poids étendue aux recollements (couleurs, collisions). | à verser |
| E. Witten, *Monopoles and four-manifolds* | 1994 | M4 réf. 12, p. 2. Équations de monopôles et borne de courbure par la formule de Dirac tordue. | à verser |
| V. Ya. Pidstrigach, *Hyperkähler manifolds and Seiberg–Witten equations* ; A. Haydys, *Gauge theory, calibrated geometry and harmonic spinors* | 2004 ; 2012 | M4 réf. 20–21, p. 5. Cadre des équations de Seiberg–Witten généralisées employées pour G = SU(2)⁴. | à verser |
| P. M. N. Feehan et T. G. Leness, *PU(2) monopoles. I* | 1998 | M4 réf. 19, p. 3. Compactification d’Uhlenbeck et transversalité, que M4 doit compléter par des arbres de bulles. | bibliographie (BIB-02373), sans fiche dédiée |
| C. LeBrun, *Four-manifolds without Einstein metrics* | 1996 | M5 réf. 16, théorèmes 6 et 7, p. 2. Après un éclatement, toute classe conforme d’une surface de type général a une constante strictement plus petite : précédent de la non-atteinte sur X. | à verser |
| C. LeBrun, *Kodaira dimension and the Yamabe problem* | 1999 | M4 réf. 14 ; M5 réf. 17, p. 2. Invariant de Yamabe des surfaces de type général, cité avec le précédent. | à verser |
| O. Kobayashi, *Scalar curvature of a metric with unit volume* | 1987 | M4 réf. 29, p. 11. Inégalité de somme connexe Y(Mₙ#E) ≥ Y(E), qui rend la borne de Yamabe nette pour r = 1. | à verser |
| R. Kobayashi, *Kähler–Einstein metric on an open algebraic manifold* | 1984 | M5 réf. 35. Métrique complète de Kähler–Einstein sur la surface ouverte qui donne la borne inférieure. | à verser |
| A. Kawauchi, *Ribbonness of a stable-ribbon surface-link, I* | 2021 | M3 réf. 13, p. 2. M3 affirme que son théorème 1.1 contredit le corollaire 1.3 de ce travail en genre zéro. | à verser |

## Résultat

**[Source]** Les six manuscrits datent du 4 décembre 2026 et forment l’entrée 381 du catalogue, « Exotic four-spheres and the smooth Poincaré conjecture ». Ils annoncent la réfutation de la conjecture de Poincaré lisse en dimension quatre par deux voies indépendantes, puis en tirent des conséquences : décompositions en anses, plongements, sphère nouée, infinité de structures, monoïde de la somme connexe. M1 et M4 annoncent chacun la réfutation ; M5 la déduit d’un calcul d’invariant de Yamabe. [Catalogue local, entrée 381](../../../laboratoire/02_LITERATURE/openai-math/catalogue.json)

Dans les références croisées des manuscrits, [X] désigne M1, [F] M2, [K] M3, [D] M4, [E] M5 et [M] M6 ; la table des lettres figure dans les bibliographies [M1, p. 175 ; M4, p. 56].

## Ce qu’annoncent les manuscrits

### M1 — des tores qui détectent la structure lisse

**[Source M1, théorème 1.1, p. 2]** Les sphères Xᵢ = X(K(p_{i1}), K(p_{i2})) sont bâties à partir de deux nœuds satellites de compagnons les nœuds toriques T(2,p), pour une suite de couples de nombres premiers. Pour tout i : (1) un tore orienté normalement encadré existe dans Xᵢ tel que, pour j ≥ 0, les surfaces formées de j paires de copies parallèles d’orientations opposées sont linéairement indépendantes dans le module de lasagnes gl₂ rationnel ; (2) pour **toute** sphère d’homotopie lisse orientée S, Xᵢ#S est homéomorphe à S⁴ et non difféomorphe à elle, et toute décomposition en anses de Xᵢ#S contient une 1-anse et une 3-anse ; (3) ôter une boule de coordonnées donne une boule exotique compacte sans plongement lisse dans S⁴. [M1, p. 2](https://raw.githubusercontent.com/openai/math/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf#page=2)

**[Source M1, p. 2–4]** L’outil décisif de M1 est le module de surfaces modulo les relations locales de l’homologie de Khovanov, évalué par recollement le long de coupures. Sur la sphère standard, toute configuration évite un point, tient dans une boule et s’y évalue en un multiple scalaire de la surface vide. Sur une sphère d’homotopie, la forme d’intersection est de rang zéro et l’indice de Dirac est nul : aucun de ces deux invariants ne sépare les structures lisses [M1, p. 3 ; M4, p. 2]. La classe de deux tores opposés s’identifie à la « trace au carré » t(γ) = tr(G)²/det G sur les caractères dans PGL₂ d’un morceau ; ses puissances sont indépendantes là où t varie [M1, p. 4]. Les auteurs posent eux-mêmes la difficulté : tout système local de la sphère fermée est trivial, et ils demandent « How can a varying trace survive gluing? » [M1, p. 4].

**[Source M1, théorème 1.2 et preuve, p. 6–7]** La boule ôtée de Xᵢ#S est une somme connexe de bord des boules ôtées de Xᵢ et de S. On recolle le long de la 3-boule séparante sans extrémités, dont la catégorie est engendrée par l’enchevêtrement vide, d’algèbre d’endomorphismes ℂ ; d’où P(Xᵢ#S) ≃ P(Xᵢ) ⊗_ℂ P(S). La cohomologie de gauche est donc de dimension infinie ou nulle ; pour S⁴ elle serait la seule droite du vide. Par le théorème 6.9 de M2, toute décomposition de Xᵢ#S contient donc une 1-anse, et une 3-anse par dualité.

**[Source M1, p. 7–8]** Un entrelacs qui croise un tore de coupure force un pôle d’un opérateur de trace, modulo les entrelacs de moindre croisement ; un tel pôle donnerait une courbe rationnelle non constante de caractères appariés, que la proposition 3.2 exclut. Après localisation en des traces choisies, les entrelacs qui croisent les tores de coupure ne contribuent plus, et la projection sur la charge zéro laisse un recollement sur l’algèbre des endomorphismes du vide. Il reste des entrelacs de largeur nulle, pas forcément vides, et cette algèbre n’est pas ℂ : un terme de la barre de longueur s décale δ de −s, si bien que des flèches de degré positif contribuent en degré zéro [M1, p. 7]. La partie III calcule ces contributions en identifiant la catégorie annulaire aux représentations graduées du groupe d’arcs PGL₂[{}[u]{}] (théorème 7.1) ; la partie IV conclut par une estimation sur la page à quatre trous (théorème 11.1). M1 fait 177 pages ; les parties II à IV ne sont connues que par leur résumé en introduction.

### M2 — recoller par les états de la coupure et réduire la largeur

**[Source M2, résumé et théorème 6.1, p. 1–2 et 72]** Si une chirurgie encadrée sur r lacets de #ʳ(S¹×S³) donne W avec det A ≠ 0, alors la cohomologie de l’évaluation non relevée de la boule ôtée, à l’entrelacs vide, est ℂ^{|det A|} en degré 0, nulle ailleurs ; |det A| = |H₁(W;ℤ)|. [M2, p. 72](https://raw.githubusercontent.com/openai/math/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Gluing-sweep-operators-and-skein-width-in-dimension-four-December-4-2026/paper.pdf#page=72)

**[Source M2, théorème 6.9, p. 85]** Si une sphère d’homotopie lisse admet une décomposition sans 1-anse, la cohomologie de l’évaluation de sa boule ôtée, sur ℂ, est la seule droite du vide en bidegré (0,0). C’est l’obstruction aux anses utilisée par M1.

**[Source M2, théorème 4.4 et p. 3]** Un « balayage » fait tourner une courbe auxiliaire de poids w autour d’un facteur S¹ et donne une série de Laurent d’endomorphismes ; les séries vérifient les identités de traces de GL₂. Si l’entrelacs coupe S¹×g en m points, le balayage apparié a un pôle d’ordre au plus m ; son coefficient en w⁻ᵐ est un isomorphisme, à décalage près, modulo les entrelacs de largeur plus petite (théorème 4.4). Si des relations géométriques rendent ce coefficient localement nilpotent, toute classe tuée par l’une de ses puissances s’annule là où il est inversible : la récurrence porte sur la largeur, entier qui décroît. Un second mécanisme sert à employer les balayages des deux côtés d’une coupure : une puissance de la différence des actions d’un coefficient aux deux bouts raccourcit un cycle de la barre, et comme chaque cycle est de longueur finie, ses puissances successives finissent par tuer sa classe [M2, p. 3].

**[Source M2, théorème 7.1, p. 86]** Pour une variété compacte connexe orientée à bord non vide et triangulée, la dimension D_W(n) des classes de bidegré (0,0) réalisées en largeur au plus n vérifie log(1 + D_W(n)) ≤ C n² log(2 + n), où C ne dépend que de la triangulation.

### M3 — une 2-sphère nouée à groupe cyclique infini

**[Source M3, théorème 1.1, p. 1]** Il existe une 2-sphère lisse K ⊂ S⁴ de groupe ℤ, topologiquement isotope à l’équateur, qui ne borde aucune 3-boule lisse ; la chirurgie sur K donne Y homéomorphe à S¹×S³ et non difféomorphe à (S¹×S³)#Σ pour **toute** sphère d’homotopie lisse Σ. Le théorème 1.2 en déduit un ℝ⁴ exotique comme revêtement universel du complément. [M3, p. 1](https://raw.githubusercontent.com/openai/math/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/A-smoothly-knotted-two-sphere-with-infinite-cyclic-knot-group-December-4-2026/paper.pdf#page=1)

**[Source M3, théorème 1.3, p. 3, contrôlé sur l’image]** Pour tout n ≥ 1, il existe F/ℂ, des u₁, …, uₙ algébriquement indépendants et une forme linéaire Φₙ telle que Φₙ(P_m) = ∏ⱼ (uⱼ + uⱼ⁻¹)^{2mⱼ} pour m ∈ ℤⁿ_{≥0}. Une paire dans un seul collier vaut tⱼ = (uⱼ + uⱼ⁻¹)², transcendant sur ℂ ; si le tore tenait dans une boule lisse, cette valeur serait un scalaire complexe. M3 affirme contredire le corollaire 1.3 d’un article de Kawauchi en genre zéro [M3, p. 2].

### M4 — un degré de monopôles polynomial en les multiplicités

**[Source M4, théorème 1.1, p. 2, contrôlé sur l’image]** Il existe une infinité de structures lisses X sur S⁴, deux à deux non difféomorphes, avec Y(X) ≤ −8√2 π et ‖R_g⁻‖_{L²} ≥ 8√2 π pour **toute** métrique g ; même conclusion pour le spin de L(n,1), n impair positif. [M4, p. 2](https://raw.githubusercontent.com/openai/math/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/paper.pdf#page=2)

**[Source M4, p. 3–5]** Le groupe est G = SU(2)⁴ ; l’indice de Fredholm s’annule à la charge q* = (−1,−1,−1,0), et le moment vérifie |μ(ψ)|² ≥ |ψ|⁴/24. Un invariant rationnel ν du type de difféomorphisme orienté coïncide avec le compte à toute extrémité « propre » ; il est **polynomial** en les multiplicités des sphères d’homotopie d’une somme connexe (théorème 4.1). Comme r ↦ ν(#ʳE) vaut 0 en 0 et non 0 en 1, deux sommes difféomorphes rendraient ce polynôme non constant périodique. La polynomialité vient de ce qu’un produit de longueur quelconque n’exige l’information de stabilisateur que d’au plus quatre facteurs [M4, p. 3–4] ; les différences finies d’ordre assez grand s’annulent [M4, p. 5 et 56].

### M5 — l’invariant de Yamabe exact d’une sphère exotique

**[Source M5, théorème 1.1, p. 1]** Il existe une sphère d’homotopie lisse X avec Y(X) = −8√2 π, et Y(X,[g]) < −8√2 π pour toute métrique g ; le supremum n’est pas atteint. La sphère standard a Y = 8√6 π. [M5, p. 1](https://raw.githubusercontent.com/openai/math/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-exact-Yamabe-invariant-of-an-exotic-four-sphere-December-4-2026/paper.pdf#page=1)

**[Source M5, p. 2–4]** La borne supérieure vient d’un compte de degré ±1 modulo 3 à une extrémité propre (théorème 10.3) et de l’inégalité stricte ∫(R_g⁻)² dV_g > 128π² pour toute métrique ; l’égalité est exclue par un argument d’holonomie. La borne inférieure vient de métriques qui coïncident, sur des compacts croissants, avec une métrique complète de Kähler–Einstein de courbure scalaire −4 et de volume 8π² sur une surface ouverte tirée du del Pezzo de degré cinq. La construction recolle un cœur à huit faces, quatre barres et quatre remplissages T²×D².

### M6 — le monoïde des sphères d’homotopie

**[Source M6, théorèmes 1.1 à 1.3, p. 2–3]** Pour E la sphère de M5 et tout Z, pour presque tout u ≥ 0, les puissances mX de X = uZ + E sont deux à deux non difféomorphes, même sans orientation ; E engendre un sous-monoïde cyclique libre. Il existe une suite Yᵢ telle que deux sommes à supports disjoints, non toutes deux vides, ne sont pas difféomorphes ; le monoïde n’est pas de type fini (proposition 2.3). Le corollaire 2.1 donne une infinité dénombrable de structures lisses sur S⁴. [M6, p. 2](https://raw.githubusercontent.com/openai/math/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-connected-sum-monoid-of-smooth-homotopy-four-spheres-December-4-2026/paper.pdf#page=2)

**[Source M6, p. 3–4 et 12–13]** La séparation insère, par interpolation polynomiale, l’indicatrice de chaque uplet de traces permises (valeur 4 inactive, valeurs 2 + ζ + ζ⁻¹ actives). Les collisions de couleurs forcent chaque indicatrice à valoir m/d avec 0 ≤ m ≤ d et d = 32ʳ pour r sommandes. Les orbites galoisiennes des uplets actifs ont une taille divisible par un premier ℓ, donc la multiplicité de l’uplet tout inactif est congrue à d modulo ℓ : la classe vaut le vide en caractéristique ℓ, alors qu’un opérateur de bord la force à zéro.

## Relevé des quantificateurs et des chiffres

| Énoncé | Quantificateurs critiques | Chiffres |
|---|---|---|
| M1, th. 1.1 | pour tout i de la suite ; pour toute sphère d’homotopie lisse orientée S ; pour j ≥ 0 | indépendance de toutes les puissances ; une 1-anse et une 3-anse |
| M2, th. 6.1 | det A ≠ 0, sur ℂ, évaluation non relevée | dimension \|det A\| = \|H₁(W;ℤ)\|, degré h = 0 |
| M2, th. 7.1 | n > 0, variété à bord non vide | log(1 + D_W(n)) ≤ C n² log(2+n) |
| M3, th. 1.3 | pour tout n ≥ 1, il existe F, u₁…uₙ, Φₙ | Φₙ(P_m) = ∏(uⱼ+uⱼ⁻¹)^{2mⱼ} |
| M4, th. 1.1 | infinité de X ; pour toute métrique g | Y ≤ −8√2 π ; ‖R⁻‖ ≥ 8√2 π ; q* = (−1,−1,−1,0) ; 1/24 |
| M5, th. 1.1 | il existe X ; pour toute g, inégalité stricte | Y = −8√2 π ; 128π² ; 8π² ; 8√6 π pour S⁴ |
| M6, th. 1.1–1.3 | tout Z, tout u hors d’un ensemble fini ; supports disjoints, non tous deux vides | d = 32ʳ ; m/d, 0 ≤ m ≤ d |

**[Recalcul, passe sur les formules]** Le script `controles.py` du dossier de travail de cette lecture, hors dépôt, rejoue cinq contrôles. (1) En reprenant la formule de Lichnerowicz avec le terme 4|μ|² annoncé [M4, p. 5], |ψ|² ≤ √24 |μ| et ‖F⁺‖² ≥ 12π² donnent ‖R⁻‖ ≥ 16√12 π/√24 = 8√2 π. (2) (8√2 π)² = 128π² = 16 · 8π², ce qui accorde l’inégalité de M5 à la limite Kähler–Einstein. (3) 12 · (8π²/3)^{1/2} = 8√6 π, valeur de Y(S⁴). (4) Pour G = c·diag(u, u⁻¹), tr(G)²/det G = (u + u⁻¹)², indépendant de c, ce qui accorde M1 p. 4 et M3 th. 1.3. (5) Une suite p(m + kd) d’un polynôme non constant n’est pas constante (témoin p(r) = r(r−1)/2 + r). Le contrôle (1) reconstruit l’argument à partir des constantes citées ; il ne vérifie ni la borne de Chern–Weil ni la normalisation du moment.

**[Contre-lecture]** Le point (2) de M1 vaut pour toute sphère S ajoutée, mais l’indépendance des classes de tores après somme connexe arbitraire n’est pas établie [M1, p. 2]. M4 annonce la réfutation par la seule borne de courbure, mais le compte non nul vient de M5 ; M5 utilise l’estimation du moment et les conventions d’orientation de M4 ; le théorème 1.1 de M4 utilise en retour le compte non nul de M5 (théorème E:10.3), tandis que le théorème 4.1 de M4 n’en dépend pas [M4, p. 3 ; M5, p. 3]. M6 ne sait pas si les puissances de la sphère Z de M1 elle-même sont distinctes [M6, p. 2]. M1 à M6 sont des prépublications sans auteur nommé ; l’indépendance des deux voies est affirmée par les auteurs [M1, p. 2].

## Preuve formelle (Lean)

**[Source, extrait du manifeste]** L’extrait local de `formalization.yaml` déclare `OAI.Geometry.SmoothPoincare.smooth_dimension_four_false` dans le fichier `OAI/Geometry/SmoothPoincare.lean`, avec la configuration `ComparatorChallenges/SmoothPoincare.json`. Sa liste de sources ne nomme que M5. Les champs copiés portent `review: status: unchecked`, `automation: method: agent` et, dans le bloc de statut, `scope: "Partial progress."`. Dans ce fichier, `status` (avec `scope`), `automation` et `review` sont des blocs de premier niveau : ils valent pour tout le catalogue, pas pour cette seule entrée. La liste `sources` est elle aussi globale, et seul M5 y figure parmi les six manuscrits. [Manifeste à la révision figée](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/formalization.yaml)

**[Source, notice 381]** La notice dit que la preuve formelle diffère des articles : elle reprend les remplissages par tores de M5 et un compte de monopôles non abéliens, et exclut directement le difféomorphisme sans calculer l’invariant de Yamabe. [Notice 381](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/docs/381.md)

**[Source, énoncé de comparaison]** `SmoothConjectureFor n` dit : pour tout type M muni de `TopologicalSpace`, `T2Space`, `ChartedSpace (ℝ^n) M` et `IsManifold (𝓡 n) ∞ M`, une équivalence d’homotopie `M ≃ₕ 𝕊ⁿ` entraîne l’existence d’un difféomorphisme lisse `M ≃ₘ⟮𝓡 n, 𝓡 n⟯ 𝕊ⁿ`. Le théorème visé est `¬ SmoothConjectureFor.{u} 4`. Dans le fichier de comparaison, la preuve est `sorry`, comme il se doit pour un énoncé à comparer. [SmoothPoincare.lean, l. 35–42](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/ComparatorChallenges/SmoothPoincare.lean#L35-L42)

**[Vérification de la note de préparation]** L’énoncé formel ne demande ni base dénombrable, ni paracompacité, ni compacité, ni connexité : les seules hypothèses sont celles listées ci-dessus, ce qui confirme la note. L’hypothèse porte sur une équivalence d’homotopie, pas sur un homéomorphisme. **[Inférence, confirmée par la contre-lecture]** La négation demande un seul M dans une classe a priori plus large que celle des variétés fermées des articles. Mais une équivalence d’homotopie avec S⁴ donne la connexité et H₄(M;ℤ) ≅ ℤ, alors qu’une variété connexe non compacte de dimension quatre a H₄ nul (Hatcher, proposition 3.29 `[de mémoire]`). M est donc compacte, couverte par un nombre fini de cartes, donc à base dénombrable. L’omission de ces hypothèses ne rend pas l’énoncé formel plus faible que celui des articles.

**[Statut]** Déclaration présente dans le manifeste ; preuve annoncée comme formalisée par OpenAI, avec un statut de revue `unchecked` ; aucune reproduction locale. Le carnet n’a ni lu le fichier de preuve, absent de l’extrait, ni recompilé quoi que ce soit. L’énoncé formel ne dit rien des anses, des plongements, de l’infinité des structures ni de l’invariant de Yamabe.

## Ce que le carnet savait déjà

Quatre requêtes ont été lancées avant la rédaction : trois par le sens, avec l’outil `mots_sens.py` (-k 10), et une par les mots, avec `memoire.py mots` et `rg`.
- « invariant d’une autre théorie qui détecte une structure invisible aux invariants classiques » a rendu le [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|catalogue des preuves d’absence]], dont la rubrique « Une quantité tranche » range invariants, estimations et obstructions topologiques, et l’[[2 - Constatations du laboratoire/2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide|inventaire des transformations globales]]. Ces deux fiches ont été lues sur leurs sections utiles.
- « recollement d’une évaluation locale sur une coupure… » a rendu des fiches de recollement de blocs de clauses (familles 368 et 317, [[1 - Fiches de fond/22-fusion-clauses-parites|fiche 22]]).
- « un polynôme … constant sur un ensemble infini … » n’a rien rendu de propre à l’argument de M4 et M6.
- Par les mots, « Khovanov » ne donne aucune fiche ; « exotique, Seiberg, Yamabe » donne les familles [[3 - Veille OpenAI Math/openai-math-305|305]] (disques en dimension quatre), [[3 - Veille OpenAI Math/openai-math-306|306]] (pente de chirurgie par un compte signé d’instantons), [[3 - Veille OpenAI Math/openai-math-335|335]] (courbure scalaire et volume simplicial) et 341.

Le carnet ne contenait aucune fiche sur les sphères exotiques ni sur le module de lasagnes. La bibliographie maîtresse ne contient, parmi les travaux ci-dessus, que Feehan et Leness 1998.

## Fait du laboratoire et inférence de transfert

**[Résultat du laboratoire, CYC-0002]** Le cycle 2 compte exactement les solutions en réunissant les groupes de clauses le long d’un arbre fourni. Chaque table est indexée par les valeurs des formes communes à la frontière, et la fusion coûte O(4^w · poly(N)), où w est la dimension de la plus grande frontière. [Rapport du cycle 2](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0002.md) · [[1 - Fiches de fond/22-fusion-clauses-parites|Fiche 22]]

**[Résultat du laboratoire, CYC-0040]** Sur l’anneau à douze ports, 1 536 mots sur 4 096 sont admis sans pont, encore 1 536 avec chacune des deux liaisons partagées seule, et 1 024 avec les deux : c’est l’interaction des deux liaisons qui change la réponse, et l’état partagé doit être conservé pour la voir. [Rapport du cycle 40](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md)

**[Objet commun et traduction]** L’objet commun est le recollement de deux morceaux par une somme sur les états de leur frontière. Chez M1 et M2, c’est le produit tensoriel dérivé K_U ⊗^L_{C(M)} K_{U′} sur la catégorie des entrelacs de la coupure [M1, p. 5–6]. Au laboratoire, c’est la fusion des tables par les valeurs de bord. La traduction : morceau de variété ↔ bloc de clauses ; entrelacs sur la coupure ↔ réglage des variables de frontière ; enchevêtrement vide sur une 3-boule sans extrémités ↔ frontière de dimension nulle ; entrelacs de largeur nulle et charges ↔ aucun pendant identifié ; largeur de M2 ↔ largeur w.

**[Test simple, recalcul]** Sur la 3-boule de coupure sans extrémités, M1 obtient P(X#S) ≃ P(X) ⊗_ℂ P(S) ; sur un corps, la dimension d’un produit tensoriel est le produit des dimensions. L’analogue fini est la conjonction de deux formules à variables disjointes. Le script du dossier de travail trouve 5 modèles pour une 3-CNF sur trois variables, 2 pour une parité sur deux variables, et 10 pour leur conjonction après renommage. C’est le cas w = 0 du cycle 2, déjà couvert par la table de taille 4⁰ = 1.

**[Lemmes examinés pour un usage local]**
- *Retrouver un état* : Φₙ(P_m) détermine le multi-indice m, puisque les uⱼ sont algébriquement indépendants [M3, p. 3]. C’est une forme linéaire existentielle, sans procédure.
- *Construire un certificat* : l’absence de 1-anse se lit sur une cohomologie qui doit être une droite [M2, th. 6.9]. Ce certificat d’impossibilité est un espace de dimension infinie, pas un objet court.
- *Expliquer une fusion* : sur la 3-boule de coupure sans extrémités, l’évaluation devient un produit tensoriel [M1, p. 6]. M4 fait de même pour ses classes de courants, qui se multiplient par somme connexe [M4, p. 4].
- *Préciser une condition d’arrêt* : la récurrence sur la largeur s’arrête parce que la largeur est un entier qui décroît, le coefficient de tête étant inversible modulo les largeurs inférieures ; la finitude des cycles de la barre sert à un autre pas, la nilpotence locale des différences de balayage [M2, p. 3]. Le développement en différences finies s’arrête au-delà de l’ordre 5L + 1 [M4, p. 56].

**[Inférence, différence précise]** Le transfert échoue sur le point qui porte la preuve. L’étape décisive de M1 exclut, par rigidité des caractères, les entrelacs qui croisent les tores marqués ; ce qui subsiste est un recollement dérivé sur l’algèbre des endomorphismes du vide, calculé par la théorie annulaire [M1, p. 7–8 ; M3, p. 4]. La première étape repose sur une propriété des groupes de nœuds choisis : leurs traces sont constantes le long de toute famille polynomiale passant par le caractère choisi, bien qu’elles varient sur une courbe [M3, p. 4]. La seconde repose sur la théorie des représentations de PGL₂[{}[u]{}]. Le carnet ne connaît de pendant à aucune des deux pour un bloc de clauses, dont les états de frontière portent la projection existentielle (cycle 40). Le produit final est un minorant de dimension, sans procédure ni certificat court. Une seconde différence tient au cadre : l’invariant est un espace vectoriel sur un corps, et M6 conclut par un compte d’orbites modulo ℓ. On reste dans le monde des comptes, où l’addition n’est pas idempotente ; l’[[2 - Constatations du laboratoire/2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide|inventaire]] y range les transformations algébriques connues. La borne de M2, log(1 + D_W(n)) = O(n² log n), compte des classes de surfaces sur une variété à bord, pas des états d’une frontière de formule, et sa constante dépend de la triangulation.

## Verdict et étendue de la vérification

**[Verdict]** Aucun appui établi pour une conclusion des agents du laboratoire : la technique est un invariant importé, linéaire ou analytique. Son étape décisive exclut, par rigidité des caractères, les états de coupure qui croisent les tores marqués, puis calcule le reste par une théorie de représentations ; ces deux ingrédients sont propres aux variétés construites et n’ont pas de pendant connu pour une frontière de formule.

**[Contrôles effectués]** Lecture du texte paginé de M1 p. 1–10 et 175–177, de M2 p. 1–5, 50, 72, 85–86, de M3 p. 1–4, de M4 p. 1–5 et 56–57, de M5 p. 1–5, de M6 p. 1–5 et 12–13. Les bibliographies de M2, M3 et M5 ont été lues par extraits. Ces lectures couvrent environ 45 pages sur 465. Les pages 2 de M1, 3 de M3 et 2 de M4 ont été rendues en image à 110 ppp et relues pour les énoncés et les formules. Cinq recalculs de formules et un test de multiplicativité ont été rejoués dans le dossier de travail. Le manifeste, la notice et l’énoncé Lean ont été lus.

**[Lacunes]** Aucune démonstration n’a été vérifiée. Les parties II à IV de M1 (p. 35–174, résumées p. 7–8), les sections 1 à 5 de M2, les sections 4 à 12 de M4, 4 à 11 de M5 et 6 à 7 de M6 n’ont pas été lues. Le lemme 5.1 de M6 n’est connu que par son résumé [M6, p. 4]. Aucune source extérieure n’a été consultée, et les affirmations historiques des introductions (par exemple sur Kawauchi) n’ont pas été recoupées. Cette fiche est une lecture interne unique ; elle n’a reçu ni contre-audit ni relecture indépendante.

## Relations proposées à l’orchestration

1. **→ [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|Comment prouve-t-on qu’une chose n’existe pas ?]]** — libellé : « illustre les lignes Invariant, Estimation et rigidité et Obstruction topologique de la rubrique Une quantité tranche : un espace de dimension un sur la sphère standard et infinie sur la sphère construite, puis une borne de courbure valable pour toute métrique, excluent tout difféomorphisme ». Fait : P(Xᵢ#S) ≃ P(Xᵢ) ⊗ P(S) est de dimension nulle ou infinie, jamais un [M1, p. 6] ; M4 annonce ‖R_g⁻‖_{L²} ≥ 8√2 π pour toute métrique g [M4, th. 1.1].
2. **→ [[3 - Veille OpenAI Math/openai-math-306|Famille 306]]** — libellé : « rapproche deux preuves de non-existence d’une identification, entre variétés de dimension quatre par difféomorphisme ici, entre variétés de dimension trois par homéomorphisme préservant l’orientation dans 306, toutes deux par un compte signé non nul de solutions de jauge confronté à l’annulation orientée du bord d’un espace de modules ». Fait : M4 annonce établir l’invariance de ν par la formule de Stokes, avec dB = B², dΦ = BΦ − ΦB et dH = Φ_end − Φ_start + BH + HB [M4, p. 4]. La famille 306 oppose un compte signé d’instantons non nul à l’annulation du bord d’un espace de solutions de dimension un. Les sources diffèrent : M4 cite *PU(2) monopoles I* (1998, BIB-02373), la famille 306 *PU(2) monopoles II* (2001, BIB-02375).

La relation vers la fiche 22 a été retirée : le recollement sur une 3-boule sans extrémités et la fusion à frontière nulle du cycle 2 sont tous deux un simple produit, et aucun contraste précis n’en sort.

## Bibliographie proposée

Lignes au format de `memoire/bibliographie.csv`, à ne pas écrire dans le maître ; l’identifiant BIB est à attribuer.

```csv
BIB-?????;OpenAI 2026;OpenAI;2026;Exotic four-spheres detected by Khovanov homology;OpenAI Math Release, prépublication;;gratuit;https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf;0;lu en partie (p. 1–10, 175–177);2026-12-11, énoncés relus dans le PDF local de la famille 381, p. 2 en image;fiches/openai-math-381/README.md;;Famille 381, M1
BIB-?????;OpenAI 2026;OpenAI;2026;Gluing, sweep operators and skein width in dimension four;OpenAI Math Release, prépublication;;gratuit;https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Gluing-sweep-operators-and-skein-width-in-dimension-four-December-4-2026/paper.pdf;0;lu en partie (p. 1–5, 50, 72, 85–86);2026-12-11, énoncés relus dans le PDF local de la famille 381;fiches/openai-math-381/README.md;;Famille 381, M2
BIB-?????;OpenAI 2026;OpenAI;2026;A smoothly knotted two-sphere with infinite cyclic knot group;OpenAI Math Release, prépublication;;gratuit;https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/A-smoothly-knotted-two-sphere-with-infinite-cyclic-knot-group-December-4-2026/paper.pdf;0;lu en partie (p. 1–4, 42);2026-12-11, énoncés relus dans le PDF local de la famille 381, p. 3 en image;fiches/openai-math-381/README.md;;Famille 381, M3
BIB-?????;OpenAI 2026;OpenAI;2026;Polynomial monopole degrees and infinitely many exotic four-spheres;OpenAI Math Release, prépublication;;gratuit;https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026/paper.pdf;0;lu en partie (p. 1–5, 56–57);2026-12-11, énoncés relus dans le PDF local de la famille 381, p. 2 en image;fiches/openai-math-381/README.md;;Famille 381, M4
BIB-?????;OpenAI 2026;OpenAI;2026;The exact Yamabe invariant of an exotic four-sphere;OpenAI Math Release, prépublication;;gratuit;https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-exact-Yamabe-invariant-of-an-exotic-four-sphere-December-4-2026/paper.pdf;0;lu en partie (p. 1–5);2026-12-11, énoncés relus dans le PDF local de la famille 381;fiches/openai-math-381/README.md;;Famille 381, M5 ; seule source nommée par le manifeste Lean
BIB-?????;OpenAI 2026;OpenAI;2026;The connected-sum monoid of smooth homotopy four-spheres;OpenAI Math Release, prépublication;;gratuit;https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-connected-sum-monoid-of-smooth-homotopy-four-spheres-December-4-2026/paper.pdf;0;lu en partie (p. 1–5, 12–13);2026-12-11, énoncés relus dans le PDF local de la famille 381;fiches/openai-math-381/README.md;;Famille 381, M6
BIB-?????;Freedman 1982;M. H. Freedman;1982;The topology of four-dimensional manifolds;Journal of Differential Geometry 17 (1982), 357–453;;à vérifier;;à vérifier;cité dans la bibliographie, non lu;2026-12-11, notice relevée dans M1 réf. 3 et M4 réf. 1;;;Famille 381
BIB-?????;Donaldson 1983;S. K. Donaldson;1983;An application of gauge theory to four-dimensional topology;Journal of Differential Geometry 18 (1983), 279–315;;à vérifier;;à vérifier;cité dans la bibliographie, non lu;2026-12-11, notice relevée dans M1 réf. 4;;;Famille 381
BIB-?????;Khovanov 2000;M. Khovanov;2000;A categorification of the Jones polynomial;Duke Mathematical Journal 101 (2000), 359–426;;à vérifier;;à vérifier;cité dans la bibliographie, non lu;2026-12-11, notice relevée dans M1 réf. 9 et M3 réf. 21;;;Famille 381
BIB-?????;Bar-Natan 2005;D. Bar-Natan;2005;Khovanov's homology for tangles and cobordisms;Geometry & Topology 9 (2005), 1443–1499;;à vérifier;;à vérifier;cité dans la bibliographie, non lu;2026-12-11, notice relevée dans M1 réf. 33;;;Famille 381
BIB-?????;Morrison 2022;K. Morrison, K. Walker et P. Wedrich (initiales imprimées dans M1, à vérifier);2022;Invariants of 4-manifolds from Khovanov–Rozansky link homology;Geometry & Topology 26 (2022), 3367–3420;;à vérifier;;à vérifier;cité dans la bibliographie, non lu;2026-12-11, notice relevée dans M1 réf. 16 et M2 réf. 6;;;Famille 381
BIB-?????;Morrison 2012;K. Morrison et K. Walker (initiales imprimées dans M1, à vérifier);2012;Blob homology;Geometry & Topology 16 (2012), 1481–1607;;à vérifier;;à vérifier;cité dans la bibliographie, non lu;2026-12-11, notice relevée dans M1 réf. 34 et M2 réf. 5;;;Famille 381
BIB-?????;Manolescu 2022;C. Manolescu et I. Neithalath;2022;Skein lasagna modules for 2-handlebodies;Journal für die reine und angewandte Mathematik 788 (2022), 37–76;;à vérifier;;à vérifier;cité dans la bibliographie, non lu;2026-12-11, notice relevée dans M1 réf. 18 et M2 réf. 11;;;Famille 381
BIB-?????;Batson 2015;J. Batson et C. Seed;2015;A link-splitting spectral sequence in Khovanov homology;Duke Mathematical Journal 164 (2015), 801–841;;à vérifier;;à vérifier;cité dans la bibliographie, non lu;2026-12-11, notice relevée dans M2 réf. 35;;;Famille 381
BIB-?????;Witten 1994;E. Witten;1994;Monopoles and four-manifolds;Mathematical Research Letters 1 (1994), 769–796;;à vérifier;;à vérifier;cité dans la bibliographie, non lu;2026-12-11, notice relevée dans M4 réf. 12;;;Famille 381
BIB-?????;Pidstrigach 2004;V. Ya. Pidstrigach;2004;Hyperkähler manifolds and Seiberg–Witten equations;Proceedings of the Steklov Institute of Mathematics 246 (2004), 249–262;;à vérifier;;à vérifier;cité dans la bibliographie, non lu;2026-12-11, notice relevée dans M4 réf. 20;;;Famille 381
BIB-?????;Haydys 2012;A. Haydys;2012;Gauge theory, calibrated geometry and harmonic spinors;Journal of the London Mathematical Society (2) 86 (2012), 482–498;;à vérifier;;à vérifier;cité dans la bibliographie, non lu;2026-12-11, notice relevée dans M4 réf. 21;;;Famille 381
BIB-?????;LeBrun 1996;C. LeBrun;1996;Four-manifolds without Einstein metrics;Mathematical Research Letters 3 (1996), 133–147;;à vérifier;;à vérifier;cité dans la bibliographie, non lu;2026-12-11, notice relevée dans M5 réf. 16, emploi p. 2 (théorèmes 6 et 7);;;Famille 381
BIB-?????;LeBrun 1999;C. LeBrun;1999;Kodaira dimension and the Yamabe problem;Communications in Analysis and Geometry 7 (1999), 133–156;;à vérifier;;à vérifier;cité dans la bibliographie, non lu;2026-12-11, notice relevée dans M4 réf. 14 et M5 réf. 17;;;Famille 381
BIB-?????;Kobayashi 1987;O. Kobayashi;1987;Scalar curvature of a metric with unit volume;Mathematische Annalen 279 (1987), 253–265;;à vérifier;;à vérifier;cité dans la bibliographie, non lu;2026-12-11, notice relevée dans M4 réf. 29, emploi p. 11;;;Famille 381
BIB-?????;Kobayashi 1984;R. Kobayashi;1984;Kähler–Einstein metric on an open algebraic manifold;Osaka Journal of Mathematics 21 (1984), 399–418;;à vérifier;;à vérifier;cité dans la bibliographie, non lu;2026-12-11, notice relevée dans M5 réf. 35;;;Famille 381
BIB-?????;Kawauchi 2021;A. Kawauchi;2021;Ribbonness of a stable-ribbon surface-link, I. A stably trivial surface-link;Topology and its Applications 301 (2021), article 107522;arXiv:1804.02654;à vérifier;;à vérifier;cité dans la bibliographie, non lu;2026-12-11, notice relevée dans M3 réf. 13 ; M3 annonce contredire son corollaire 1.3;;;Famille 381
```

Feehan et Leness 1998 figure déjà au maître (BIB-02373) : ajouter seulement la mention « Famille 381, M4 réf. 19 ».

## Liaisons

- éclaire : [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|Comment prouve-t-on qu’une chose n’existe pas ?]] (illustre les lignes Invariant, Estimation et rigidité et Obstruction topologique de la rubrique Une quantité tranche : un espace de dimension un sur la sphère standard et infinie sur la sphère construite, puis une borne de courbure valable pour toute métrique, excluent tout difféomorphisme)
- compare : [[3 - Veille OpenAI Math/openai-math-306|Famille 306 · Peut-on retrouver la pente d’une chirurgie sur un nœud ?]] (rapproche deux preuves de non-existence d’une identification, entre variétés de dimension quatre par difféomorphisme ici, entre variétés de dimension trois par homéomorphisme préservant l’orientation dans 306, toutes deux par un compte signé non nul de solutions de jauge confronté à l’annulation orientée du bord d’un espace de modules)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Décider la compatibilité de plusieurs relations sur des états partagés|Décider la compatibilité de plusieurs relations sur des états partagés]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-381/README.md`](../../../fiches/openai-math-381/README.md)
