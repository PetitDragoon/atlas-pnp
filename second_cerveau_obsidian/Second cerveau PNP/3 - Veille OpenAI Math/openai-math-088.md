---
aliases:
  - "Famille 088 · Les ombres des convexes et la trace d’un mot manquant"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-088/README.md"
---

# Famille 088 · Les ombres des convexes et la trace d’un mot manquant

Statut — Lecture ciblée des deux manuscrits. Appui local au diagnostic d’une omission dans CYC-0013.  
Relevé — 2026-11-28  
Mots-clés — corps de projection, ellipsoïde, simplexe, prolongement d’une fibre, parité gardée  
Concepts — borne, comptage, transfert, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 24)

## Questions et réponses

**À volume fixé, quelle forme donne le plus petit corps d’ombres, et le simplexe donne-t-il le plus grand ?** À partir de la dimension quatre, le minimum du quotient de volumes est atteint exactement par les ellipsoïdes. Pour le maximum, le produit de deux simplexes de dimension dix dépasse le simplexe de dimension vingt. La valeur maximale reste ouverte.

**Comment une translation entière d’un support binaire permet-elle de compter son ombre ?** Au-dessus d’une projection qui oublie le bit i, chaque fibre non vide gagne exactement un point quand on la réunit à sa translation de +1 selon i. Le gain total est donc le nombre de mots projetés distincts.

**Que certifie cette identité lorsqu’on soupçonne un mot manquant dans une parité gardée ?** Sous la promesse d’une omission unique, elle contrôle la branche touchée et peut restituer le mot de la branche de parité. Sur une entrée quelconque, des intrus ou plusieurs omissions restent possibles.

## En mots simples

On mesure la taille de l’ombre d’un solide dans chaque direction. Ces mesures déterminent un nouveau solide dont on veut comparer le volume d’une forme à l’autre. Pour trouver le minimum, on exprime les ombres par des intégrales qu’on sait minorer ensemble. Pour éprouver le maximum proposé, on assemble deux formes dont on connaît déjà les ombres. Le produit donne une valeur supérieure à celle du simplexe de même dimension.

## Ce qui a débloqué

- **Familles** — transformation, construction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — M1 passe des ombres à un couple de mesures. M2 passe des facettes des facteurs à celles du produit.
- **Sphère d’accueil** — analyse, géométrie et topologie
- **Outil** — Pour le minimum, écrire le volume des ombres par une intégrale et minorer l’accouplement de deux mesures. — ancrage : « La preuve représente les volumes d’ombre par des intégrales de $|x\cdot y|$, puis applique une minoration à deux mesures satisfaisant une même condition de volume. »
- **Hypothèse qui rend l’outil applicable** — Pour le calcul du produit, les deux facteurs sont des polytopes de pleine dimension et ont chacun au moins deux dimensions. — ancrage : « Pour deux polytopes convexes de pleine dimension $A\subset\mathbb R^r$ et $B\subset\mathbb R^s$, avec $r,s\ge2$, la proposition 3 donne $R_{r+s}(A\times B)=R_r(A)R_s(B)$. »
- **Forme d’obstacle levé** — Il fallait comparer une forme candidate avec des formes de même dimension dont les ombres se calculent exactement. — ancrage : « Pour le maximum, le produit de deux simplexes de dimension dix dépasse le simplexe de dimension vingt. »
- **Ce que l’outil ne donne pas** — Le contre-exemple de M2 laisse ouverte la détermination du maximum.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Deux extrêmes pour un même volume

Lorsqu’on éclaire un corps convexe $K$ selon une direction unitaire $u$, son ombre sur l’hyperplan perpendiculaire a un volume de dimension $n-1$. Le *corps de projection* $\Pi K$ rassemble ces mesures pour toutes les directions. Sa distance de support dans la direction $u$, c’est-à-dire le maximum de $u\cdot x$ pour $x\in\Pi K$, vaut le volume de cette ombre. Les deux manuscrits comparent $R_n(K)=|\Pi K|/|K|^{n-1}$, où les barres désignent le volume en dimension $n$. Cette normalisation rend le quotient invariant par transformation affine inversible [M1, p. 1, introduction].

**M1 établit le minimum.** Pour tout entier $n\ge4$ et tout convexe compact $K\subset\mathbb R^n$ d’intérieur non vide,

$$R_n(K)\ \ge\ \kappa_{n-1}^{\,n}\kappa_n^{\,2-n},$$

où $\kappa_j$ est le volume de la boule unité euclidienne de dimension $j$. L’égalité caractérise exactement les ellipsoïdes, translations comprises. La boule permet de vérifier les exposants car son corps de projection est la boule de rayon $\kappa_{n-1}$. La preuve représente les volumes d’ombre par des intégrales de $|x\cdot y|$, puis applique une minoration à deux mesures satisfaisant une même condition de volume. Le résultat en dimension trois est attribué séparément à Chen et ses coauteurs [M1, p. 1, théorème 1.1, p. 2, travaux antérieurs, p. 24, théorème 6.1]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Pettys-projection-volume-conjecture-in-dimensions-at-least-four-September-24-2026/paper.pdf)

**M2 réfute le maximum proposé pour le simplexe.** Tout simplexe de dimension $d\ge2$ a pour valeur $c_d=(d+1)d^d/d!$. Pour deux polytopes convexes de pleine dimension $A\subset\mathbb R^r$ et $B\subset\mathbb R^s$, avec $r,s\ge2$, la proposition 3 donne $R_{r+s}(A\times B)=R_r(A)R_s(B)$. Chaque facette du produit vient d’une facette d’un facteur et de la totalité de l’autre. Pour le produit de deux simplexes de dimension dix, le quotient par la valeur du simplexe de dimension vingt vaut donc

$$\frac{c_{10}^2}{c_{20}}=\frac{121\binom{20}{10}}{21\cdot2^{20}}
=\frac{22\,355\,476}{22\,020\,096}>1.$$

Le numérateur dépasse le dénominateur de $335\,380$. Le texte cite une réfutation antérieure dès la dimension neuf. Son apport est le témoin produit explicite et son amplification. Il existe $\lambda>1$ et un entier $N\ge20$ tels que, pour tout $n\ge N$, un produit de simplexes a une valeur au moins égale à $\lambda^n c_n$. Le maximum exact reste ouvert dans le manuscrit. Ici, $n$ désigne une dimension géométrique. Les deux théorèmes ne donnent aucun coût de calcul en fonction de l’encodage d’un polytope [M2, p. 1, introduction, p. 2, théorème 1, p. 3, proposition 3, p. 4–5, proposition 5, p. 6, corollaire 6]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-product-counterexample-to-the-simplex-maximum-for-projection-body-volume-September-24-2026/paper.pdf)

## Ce que l’argument par fibres apporte au cycle 13

**Fait des manuscrits.** Fixons une direction. Chaque droite parallèle qui rencontre le convexe y découpe un intervalle. Ajouter au corps un segment parallèle de longueur un allonge chaque intervalle non vide d’une unité, sans changer l’ensemble des droites rencontrées. Le gain de volume mesure ainsi l’ombre. M1 applique cet argument à un convexe arbitraire, M2 au cube prolongé suivant sa diagonale [M1, p. 7, preuve de la proposition 2.5] [M2, p. 5, preuve de la proposition 5].

**Fait du laboratoire.** Dans CYC-0013, seules les affectations visibles ayant au moins un prolongement sont comptées. Pour le bloc historique de 19 clauses, la garde à zéro impose une parité paire aux trois données, la garde à un les laisse libres. Le détecteur retrouve la garde par les effectifs des tranches, puis vérifie l’omission par comparaison exacte de deux diagrammes. [Démonstration du cycle](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md) · [Bloc historique, 19 premières clauses](../../../laboratoire/07_EXPERIMENTS/CYC-0012/contre-exemple-3-donnees.cnf)

**Transfert.** Pour un ensemble $S$ de mots binaires, effaçons une coordonnée $i$ et notons $\pi_i S$ les mots restants distincts. Au-dessus de chacun, les valeurs possibles du bit sont $\{0\}$, $\{1\}$ ou $\{0,1\}$. En réunissant $S$ et sa translation d’un cran selon $i$, chaque fibre non vide gagne exactement un point. La translation se calcule dans les entiers, de sorte que $1+1=2$. Si $e_i$ est le vecteur unité de la coordonnée, on obtient l’identité discrète

$$\#(S\cup(S+e_i))-\#S=\#\pi_i S.$$

Supposons la garde identifiée, avec $m\ge3$ bits de données, et le modèle complet connu à une omission près. Effaçons n’importe quel **bit de données**, en gardant la garde. Sur la branche de parité, les $m-1$ données conservées déterminent le bit effacé. Sur la branche libre, elles admettent deux prolongements. L’ombre complète compte donc $2^m$ mots. En cas d’omission sur la branche contrainte, elle en compte $2^m-1$. Si l’on dispose de l’ombre elle-même, son seul mot absent fournit les bits conservés, puis la parité restitue le dernier. Une omission sur la branche libre conserve toute l’ombre. Il faut alors une autre observation pour retrouver le mot.

**Contrôle sur les clauses.** L’énumération des $2^{10}$ affectations des dix variables du bloc donne douze mots sur les quatre ports. Chacune des trois directions de données donne huit mots projetés. Pour chacun des quatre retraits possibles sur la branche paire et chacune des trois directions, le compte descend à sept et la reconstruction retrouve le mot exact. Pour les huit retraits possibles sur la branche libre, les trois comptes restent à huit. Les gains par translation sont respectivement $20-12=8$, $18-11=7$ et $19-11=8$. Ces chiffres portent sur les supports projetés après élimination des variables privées.

**Verdict.** L’allongement des fibres fournit un contrôle exact de la branche touchée lorsqu’une omission unique est promise et permet de restituer un mot manquant sur la branche de parité. Sur une entrée quelconque, ce contrôle ne certifie ni l’unicité de l’omission ni l’absence d’intrus. Construire les supports depuis les clauses conserve le coût de projection du cycle. Aucun gain de complexité n’a été établi. [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Portée et coût du détecteur]]

## Vérifications de lecture

Les pages citées sont celles des PDF. Les énoncés, les conditions d’égalité et les passages sur les fibres ont été rapprochés des textes paginés. Les pages 1, 7 et 24 de M1 et 2, 3, 5 et 6 de M2 ont également été relues en image à 200 dpi. Le rapport des constantes a été recalculé en arithmétique rationnelle. La contre-lecture a porté sur le seuil asymptotique de M2 et sur l’omission invisible dans la branche libre. L’index officiel de la révision figée recense les déclarations Lean `OAI.PettyProjection.petty_projection_volume` et `OAI.ProjectionCounterexample.universal_simplex_upper_bound_false`. Seules les entrées de l’index ont été contrôlées. Aucune compilation locale ni revue indépendante des preuves n’a été effectuée pour cette fiche.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1, p. 29–30](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Pettys-projection-volume-conjecture-in-dimensions-at-least-four-September-24-2026/paper.pdf#page=29), [M2, p. 6–7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-product-counterexample-to-the-simplex-maximum-for-projection-body-volume-September-24-2026/paper.pdf#page=6) et les passages de preuve ou d’application où les travaux interviennent. Les numéros entre crochets renvoient à la bibliographie du manuscrit indiqué.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| L. E. J. Brouwer, *Über Abbildung von Mannigfaltigkeiten* | 1911 | M1 [1] · Lemme 5.4, p. 22. Le point fixe choisit une position commune pour les mesures. | à verser |
| R. J. Gardner, *The Brunn–Minkowski inequality* | 2002 | M1 [3] · Théorème 2.2 et §2.3. L’inégalité de volume et son cas d’égalité donnent la première variation utilisée pour les mesures. | à verser |
| E. Lutwak, *On a conjectured projection inequality of Petty* | 1990 | M1 [11] · Introduction. M1 reprend l’intégrale à deux corps avec noyau en valeur absolue et l’étend à une classe de mesures. | à verser |
| G. Ólafsson, A. Pasquale et B. Rubin, *Analytic and group-theoretic aspects of the cosine transform* | 2013 | M1 [14] · §3, p. 9. Les transformées en cosinus et de Funk fournissent les opérateurs dont M1 recalcule les multiplicateurs. | à verser |
| C. Saroglou, *On the shape of a convex body with respect to its second projection body* | 2015 | M1 [17] · M1, §2.3, et M2, lemme 2. Les formules d’aire et de projection donnent, pour un polytope, la somme sur ses facettes. M2 en vérifie le facteur. | à verser |
| C. M. Petty, *Projection bodies* | 1967 | M2 [6] · M2, p. 1. La covariance du corps de projection justifie l’invariance du quotient sur la classe affine des simplexes. | à verser |

[Liste complète des 16 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/corps-de-projection-travaux-anterieurs.md).

## Liaisons

- précise : [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Retrouver la garde d’une parité et le mot qui manque]] (identifie par l’effacement d’un bit la branche de parité amputée décrite dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-088/README.md`](../../../fiches/openai-math-088/README.md)
