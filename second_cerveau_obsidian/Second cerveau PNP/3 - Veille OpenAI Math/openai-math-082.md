---
aliases:
  - "Famille 082 · Mesurer les oscillations de la transformée de Hilbert triangulaire"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-082/README.md"
---

# Famille 082 · Mesurer les oscillations de la transformée de Hilbert triangulaire

Statut — Fiche de lecture ciblée. Deux identités finies de la preuve dyadique éclairent des étapes déjà établies des cycles 14 et 32.  
Relevé — 2026-11-28  
Mots-clés — transformée de Hilbert triangulaire, variation annulaire, signes de Haar, parité à trois ports, trace cyclique  
Concepts — borne, uniforme, affine, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 23)

## Questions et réponses

**Comment borner les oscillations d’une intégrale quand les distances retenues peuvent changer d’un point à l’autre ?** Pour deux entrées de puissance trois intégrable, la preuve continue contrôle les intégrales sur des couronnes successives même si les rayons sont choisis en chaque point. Elle classe les contributions par taille et obtient une borne pour tout exposant de variation strictement supérieur à deux. Dans le modèle dyadique, une différence d’énergie permet de sommer les contributions locales en valeur absolue.

**Comment une trace de produit de matrices révèle-t-elle une intersection triple de violations sur le cercle ?** En fermant la chaîne des matrices de transfert, la trace compte les mots cycliques compatibles. Pour les règles 6, 7 et 8, elle vaut un sur le témoin U et zéro sur S.

**Pourquoi la borne sur la transformée triangulaire ne suffit-elle pas à distinguer ces deux cercles ?** L’inclusion-exclusion exige de trancher exactement entre les valeurs zéro et un du terme triple. Avec vingt mots licites et les mêmes comptes simples et doubles, ce terme détermine le verdict.

## En mots simples

On compare deux valeurs décalées de la même distance, l’une horizontalement et l’autre verticalement. Changer les distances observées peut faire disparaître une partie des compensations. Même si chaque point choisit sa propre suite de distances, les plus fortes oscillations peuvent être classées par taille. Dans le modèle où les intervalles sont coupés en deux, on fait payer chaque contribution par la variation d’une énergie. Les coûts aux niveaux intermédiaires s’annulent dans la somme.

## Ce qui a débloqué

- **Familles** — décomposition, invariants
- **Sphère de départ** — analyse
- **Transformation** — Dans le cas continu, classer les couronnes par rang. Dans le modèle dyadique, comptabiliser les contributions par une énergie de matrices.
- **Sphère d’accueil** — analyse
- **Outil** — Le majorant d’une trace locale est une différence d’énergie entre deux échelles voisines. — ancrage : « Pour des fonctions en escalier, la preuve écrit chaque contribution comme une trace de matrices et la majore par l’accroissement moyen d’une énergie entre un parent et ses quatre enfants admissibles. »
- **Hypothèse qui rend l’outil applicable** — Dans le cas continu, les couronnes successives sont choisies en chaque point et l’exposant de variation est strictement supérieur à deux. — ancrage : « Le classement des contributions par rangs fait converger la série de la preuve pour $r>2$ et laisse le cas $r=2$ hors de cet argument. »
- **Forme d’obstacle levé** — Il fallait additionner les oscillations, même pour des rayons qui dépendent du point. — ancrage : « Pour calculer $V_r$, on choisit en chaque point une suite finie quelconque de rayons positifs strictement croissants, on prend la norme $\ell^r$ des intégrales sur les couronnes successives, puis le supremum de ces normes. »
- **Ce que l’outil ne donne pas** — À la valeur deux, la sommation par rangs employée dans le cas continu ne conclut plus.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## La famille et ses résultats

Deux fonctions sur le plan sont observées depuis un même point $(x,y)$. On décale la première horizontalement et la seconde verticalement d’une même distance signée $t$. On multiplie leurs valeurs puis on intègre avec le poids $1/t$. Les contributions venant des deux sens peuvent se compenser. Que reste-t-il de cette compensation si l’on choisit, en chaque point, les distances à observer ? Le mot *triangulaire* vient de la forme obtenue avec une troisième fonction, où chacune des trois dépend d’une paire parmi $(a,b),(b,c),(c,a)$. Le point *symétrique* correspond à trois exposants égaux à 3. [M3, p. 2, § 1]

**M3 · Le maximum sur une couronne.** Écrivons $B_{\varepsilon,R}(F,G)$ pour l’intégrale de $F(x+t,y)G(x,y+t)\,dt/t$ sur $\varepsilon<|t|<R$. Pour toutes fonctions complexes $F,G\in L^3(\mathbb R^2)$, le supremum ponctuel $B_*=\sup_{0<\varepsilon<R<\infty}|B_{\varepsilon,R}|$ vérifie $\|B_*\|_{3/2}\le C\|F\|_3\|G\|_3$, avec une constante absolue. Les deux rayons peuvent donc varier avec le point. Quand $\varepsilon\downarrow0$ et $R\uparrow\infty$ conjointement, la valeur principale existe presque partout et en norme $L^{3/2}$. [M3, p. 2, théorème 1.1 et p. 24, théorème 7.2] [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-maximal-triangular-Hilbert-transform-at-the-symmetric-point-September-24-2026/paper.pdf)

**M1 · Le cumul sur plusieurs couronnes.** Pour tout réel $r>2$, il existe $C_r<\infty$ tel que, pour toutes les mêmes entrées complexes, $\|V_r\|_{3/2}\le C_r\|F\|_3\|G\|_3$. Pour calculer $V_r$, on choisit en chaque point une suite finie quelconque de rayons positifs strictement croissants, on prend la norme $\ell^r$ des intégrales sur les couronnes successives, puis le supremum de ces normes. Des rayons rationnels donnent le même supremum. Une seule couronne redonne le maximum de M3. L’étape quantitative borne en norme $L^{3/2}$ la somme des modules sur au plus $n$ couronnes disjointes, choisies au mieux en chaque point, par $C\sqrt n\log(2+n)\|F\|_3\|G\|_3$, pour tout entier $n\ge1$. Ici $n$ compte les couronnes. Le classement des contributions par rangs fait converger la série de la preuve pour $r>2$ et laisse le cas $r=2$ hors de cet argument. [M1, p. 2, théorème 1.1, p. 4, théorème 1.2, et p. 32, (8.2)] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Annular-variation-of-the-triangular-Hilbert-transform-at-the-symmetric-point-October-5-2026/annular-variation.pdf)

**M2 · Une somme absolue dans le modèle dyadique.** À l’échelle $k$, chaque intervalle a longueur $2^k$. Un triplet $\mathbf I=(I_0,I_1,I_2)$ est admissible si les indices entiers de ces intervalles ont un XOR nul. Sa contribution $L_{\mathbf I}$ intègre le produit cyclique des trois fonctions sur cette boîte, avec un signe $+1$ ou $-1$ selon la moitié de chaque intervalle et le facteur $2^{-k}$. Pour tout ensemble fini d’échelles $S\subset\mathbb Z$ et trois fonctions réelles mesurables bornées à support compact sur $[0,\infty)^2$, le manuscrit montre

$$
\sum_{k\in S}\ \sum_{\mathbf I\text{ admissible à }k}|L_{\mathbf I}|
\ \le\ 40\prod_{v=0}^2\|F_v\|_3 .
$$

La borne s’étend aux entrées réelles $L^3$ par densité. La valeur absolue porte sur chaque intégrale locale, ce qui autorise un coefficient de module au plus un par triplet. La constante 40 est indépendante de $S$. Pour des fonctions en escalier, la preuve écrit chaque contribution comme une trace de matrices et la majore par l’accroissement moyen d’une énergie entre un parent et ses quatre enfants admissibles. La somme de ces accroissements se télescope. [M2, p. 1, théorème 1.1, p. 7, (4.3) et proposition 4.1, § 5, pp. 8–10] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-L3-bound-for-the-dyadic-triangular-Hilbert-form-October-5-2026/dyadic-triangular-hilbert.pdf)

## Ce que deux étapes de M2 apportent aux cycles

**Cycle 14 · Reconnaître une table projetée sur trois fils.** Dans M2, écrire $b_v=0$ ou $1$ pour le choix de la moitié de $I_v$. Les quatre enfants admissibles sont exactement $000,011,101,110$. Sous la loi uniforme sur ces quatre mots, chaque paire de bits présente une fois chacun de ses quatre réglages. La dépendance à trois reste entière puisque le produit des signes $(-1)^{b_v}$ vaut toujours $+1$. [M2, p. 7, § 4.2 et figure 1]

Au laboratoire, le cycle 14 prend un groupe de variables privées relié à trois ports. Pour chacun des huit mots des ports, il détermine si au moins un réglage privé prolonge le mot. Il peut remplacer le groupe lorsque l’ensemble $E$ des mots prolongeables est une classe de parité. Le témoin de 74 clauses permet cette reconnaissance. Celui de 117 clauses empêche le détecteur d’isoler le groupe requis. [Règle et preuve du cycle 14](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0014.md) · [Résultats sur les deux témoins](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0014.md)

**Transfert vérifié.** Appliquer le produit des trois signes de M2 aux mots **distincts** de $E$ fournit le test entier

$$
D(E)=\sum_{b\in E}(-1)^{b_0+b_1+b_2}
=\#\{\text{mots pairs de }E\}-\#\{\text{mots impairs de }E\}.
$$

Il existe quatre mots de chaque parité dans le cube entier. Ainsi $D(E)=4$ exige les quatre pairs et aucun impair, tandis que $D(E)=-4$ exige les quatre impairs et aucun pair. Parmi les $2^8=256$ supports énumérés, seuls les quatre enfants de M2 et leur classe complémentaire atteignent $|D|=4$. C’est un critère exact pour la dernière comparaison du cycle 14. Compter plusieurs témoins privés d’un même mot fausserait le critère. Il faut toujours obtenir la table projetée, ce qui peut demander jusqu’à $8\cdot2^k$ essais pour $k$ variables privées. [Coût de la projection](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0014.md)

**Cycle 32 · Fermer un comptage sur un cercle.** M2 développe $\operatorname{tr}(D_0W_0D_1W_1D_2W_2)$ en une somme de produits sur trois indices raccordés en boucle. Le cycle 32 compte des mots binaires sur un cercle sans trois bits consécutifs égaux, en imposant aux lampes les valeurs requises par les clauses interrogées. Pour exprimer ce compteur sous la même forme, une matrice $T_i$ relie l’état $(a,b)$ à $(b,c)$ avec poids 1 si $a,b,c$ ne sont pas tous égaux et si la lampe $i$ accepte la valeur $c$. Les autres poids valent zéro. La trace du produit ferme les deux raccords du cercle. Chaque mot indexé admissible détermine un seul chemin fermé avec ce point de départ fixé. [M2, p. 7, § 4.1] [Compteur du cycle 32, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Calcul sur les deux témoins.** Sur six lampes, on groupe les matrices en trois facteurs $T_1T_2,\ T_3T_4,\ T_5T_6$. Pour l’intersection des événements 6, 7 et 8, la trace vaut 1 sur le témoin U (unique mot $001101$) et 0 sur S. L’énumération directe des 64 mots confirme ces deux comptes. Les totaux simples et doubles consignés au laboratoire étant 29 et 10 sur 20 mots licites, l’inclusion-exclusion donne respectivement $20-29+10-1=0$ et $20-29+10-0=1$ modèle. L’identité de trace permet de revérifier la fermeture avec les poids entiers propres au cercle. La majoration analytique de M2 donne une limite supérieure et ne distinguerait pas à elle seule ces deux valeurs. [Témoins et signes de l’inclusion-exclusion, § 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

## Verdict et portée des contrôles

**Verdict.** La preuve de M2 fournit deux vérifications algébriques reproductibles, sur la table de parité du cycle 14 et sur le comptage fermé du cycle 32. Le gain porte sur l’explication et le contrôle de ces étapes. Ni une réduction du coût de découverte des blocs ni une conclusion sur P contre NP ne découle de ces calculs.

Lecture ciblée des trois textes paginés et comparaison avec les PDF à 200 dpi pour M1 pp. 2 et 4, M2 pp. 1 et 7 et M3 pp. 2 et 24. La contre-lecture a porté sur la position du supremum, le seuil strict $r>2$, le domaine réel du modèle dyadique et la différence entre support projeté et multiplicité des témoins. Les deux calculs booléens ci-dessus ont été refaits en Python. L’index officiel de la révision `3344da59991ed94f9ba711217b29c1d760badfa6` répertorie M3 et la déclaration `OAI.TriangularHilbert.main_estimate`. La consultation de cet index ne vérifie pas la portée précise de la déclaration ni un journal de compilation tiers. Aucune compilation Lean, reproduction intégrale des preuves analytiques ou expertise indépendante n’a été effectuée pour cette fiche. [Index de formalisation](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages de preuve qui y renvoient. [M1, p. 35–37](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Annular-variation-of-the-triangular-Hilbert-transform-at-the-symmetric-point-October-5-2026/annular-variation.pdf#page=35) · [M2, p. 10–11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-L3-bound-for-the-dyadic-triangular-Hilbert-form-October-5-2026/dyadic-triangular-hilbert.pdf#page=10) · [M3, p. 26–27](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-maximal-triangular-Hilbert-transform-at-the-symmetric-point-September-24-2026/paper.pdf#page=26).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, *[The maximal triangular Hilbert transform at the symmetric point](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-maximal-triangular-Hilbert-transform-at-the-symmetric-point-September-24-2026/paper.pdf>)* | 2026 | [M2, p. 2–5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-L3-bound-for-the-dyadic-triangular-Hilbert-form-October-5-2026/dyadic-triangular-hilbert.pdf#page=2) : énergie matricielle et inégalité de trace mixte de M3, redémontrées sur les matrices réelles. | [[3 - Veille OpenAI Math/openai-math-082\|Fiche 082]] |
| Yu. L. Daletskii, *Integration and differentiation of functions of Hermitian operators depending on a parameter* | 1957 | [M1, p. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Annular-variation-of-the-triangular-Hilbert-transform-at-the-symmetric-point-October-5-2026/annular-variation.pdf#page=8), [M2, p. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-L3-bound-for-the-dyadic-triangular-Hilbert-form-October-5-2026/dyadic-triangular-hilbert.pdf#page=3) et [M3, p. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-maximal-triangular-Hilbert-transform-at-the-symmetric-point-September-24-2026/paper.pdf#page=4) : dérivée de la racine carrée d’une matrice par différences divisées. | à verser |
| Man Kam Kwong, *Inequalities for the powers of nonnegative Hermitian operators* | 1975 | [M1, p. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Annular-variation-of-the-triangular-Hilbert-transform-at-the-symmetric-point-October-5-2026/annular-variation.pdf#page=8) et [M3, p. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-maximal-triangular-Hilbert-transform-at-the-symmetric-point-September-24-2026/paper.pdf#page=5) : monotonie de la racine positive pour comparer les hessiennes. | à verser |
| Gert K. Pedersen, *Some operator monotone functions* | 1972 | [M2, p. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-L3-bound-for-the-dyadic-triangular-Hilbert-form-October-5-2026/dyadic-triangular-hilbert.pdf#page=4) : monotonie de la racine matricielle dans la comparaison sur le support. | à verser |
| Adrian S. Lewis, *The convex analysis of unitarily invariant matrix functions* | 1995 | [M1, p. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Annular-variation-of-the-triangular-Hilbert-transform-at-the-symmetric-point-October-5-2026/annular-variation.pdf#page=10) et [M3, p. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-maximal-triangular-Hilbert-transform-at-the-symmetric-point-September-24-2026/paper.pdf#page=15) : formule de gradient valable au changement de rang, redérivée pour les coûts de saut. | à verser |
| G. H. Hardy et J. E. Littlewood, *A maximal theorem with function-theoretic applications* | 1930 | [M1, p. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Annular-variation-of-the-triangular-Hilbert-transform-at-the-symmetric-point-October-5-2026/annular-variation.pdf#page=6) et [M3, p. 14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-maximal-triangular-Hilbert-transform-at-the-symmetric-point-September-24-2026/paper.pdf#page=14) : inégalité maximale en dimension un pour comparer les moyennes gaussiennes. | à verser |
| Polona Durcik, *[An L4 estimate for a singular entangled quadrilinear form](<https://arxiv.org/abs/1412.2384>)* | 2015 | [M1, p. 12](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Annular-variation-of-the-triangular-Hilbert-transform-at-the-symmetric-point-October-5-2026/annular-variation.pdf#page=12) et [M3, p. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-maximal-triangular-Hilbert-transform-at-the-symmetric-point-September-24-2026/paper.pdf#page=9) : télescopage continu sous le flot de chaleur, adapté à une énergie de matrices. | à verser |
| Vjekoslav Kovač, *[Bellman function technique for multilinear estimates and an application to generalized paraproducts](<https://arxiv.org/abs/1108.0917>)* | 2011 | [M2, p. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-L3-bound-for-the-dyadic-triangular-Hilbert-form-October-5-2026/dyadic-triangular-hilbert.pdf#page=8) et [M3, p. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-maximal-triangular-Hilbert-transform-at-the-symmetric-point-September-24-2026/paper.pdf#page=3) : sommation des accroissements d’une énergie positive entre échelles. | à verser |
| Vjekoslav Kovač, *[Boundedness of the twisted paraproduct](<https://arxiv.org/abs/1011.6140>)* | 2012 | [M2, p. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-L3-bound-for-the-dyadic-triangular-Hilbert-form-October-5-2026/dyadic-triangular-hilbert.pdf#page=8) et [M3, p. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-maximal-triangular-Hilbert-transform-at-the-symmetric-point-September-24-2026/paper.pdf#page=3) : identité de télescopage du paraproduit qui précède le bilan sur quatre enfants. | à verser |
| Vjekoslav Kovač, Christoph Thiele et Pavel Zorin-Kranich, *Dyadic triangular Hilbert transform of two general functions and one not too general function* | 2015 | [M1, p. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Annular-variation-of-the-triangular-Hilbert-transform-at-the-symmetric-point-October-5-2026/annular-variation.pdf#page=3) et 34 et [M3, p. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-maximal-triangular-Hilbert-transform-at-the-symmetric-point-September-24-2026/paper.pdf#page=3), 6 et 25 : trace cyclique et passage entre les formes triangulaire et scalaire. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-082/README.md`](../../../fiches/openai-math-082/README.md)
