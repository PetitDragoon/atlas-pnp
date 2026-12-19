---
aliases:
  - "Famille 302 · Le rayon de comparaison vaut la moitié de la dimension moyenne"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-302/README.md"
---

# Famille 302 · Le rayon de comparaison vaut la moitié de la dimension moyenne

Statut — Aucun appui établi pour la projection exacte d’un bloc de clauses.  
Relevé — 2026-11-28  
Mots-clés — dimension moyenne, produit croisé, cobordisme complexe, compression de cubes, support booléen  
Concepts — compression, borne, asymptotique, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 44)

## Questions et réponses

**Quelle marge faut-il entre deux mesures de taille pour pouvoir comparer les éléments positifs associés à une dynamique ?** Pour un homéomorphisme minimal d’un compact métrisable infini, la marge optimale est la moitié de la dimension moyenne. Pour obtenir le sens difficile, une marge valable doit limiter, pour chaque recouvrement, la dimension nécessaire par pas d’orbite.

**Comment le rayon de comparaison du produit croisé dépend-il de la dynamique ?** Pour un homéomorphisme minimal d’un compact métrisable infini, il vaut la moitié de la dimension moyenne, même lorsque celle-ci est infinie.

**Pourquoi une inclusion des supports ne certifie-t-elle pas le remplacement de l’anneau modifié ?** Les six mots de l’anneau intact appartiennent aux sept mots du nouvel anneau. N’en garder que six perd néanmoins une réponse positive sur les ports.

## En mots simples

On observe une trajectoire de plus en plus longtemps et on mesure la dimension qu’il faut garder par pas. Du côté des opérateurs, on cherche quel écart entre deux tailles mesurées suffit à comparer les objets. Pour relier les deux quantités, on pousse certains blocs de coordonnées jusqu’au bord de leur cube en gardant ceux qui y étaient déjà. Chaque bloc ainsi traité permet de se passer d’une couleur dans la description de la trajectoire, sans réintroduire les couleurs déjà absentes.

## Ce qui a débloqué

- **Familles** — transformation, géométrisation
- **Sphère de départ** — équations et dynamique
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Pousser une partie des blocs de cubes jusqu’au bord en préservant ceux qui y étaient déjà. — ancrage : « Pour relier les deux quantités, on pousse certains blocs de coordonnées jusqu’au bord de leur cube en gardant ceux qui y étaient déjà. »
- **Hypothèse qui rend l’outil applicable** — L’injection du fibré utilisée pour comprimer les cubes doit être commune à tout le lieu paramétré et son rang cible strictement inférieur à deux fois le rang source. — ancrage : « Une même injection continue doit le plonger dans un fibré trivial de rang entier $0\le K<2pn$ sur **tout** le lieu où $f(y)-z$ appartient au produit des tores, pour les déplacements autorisés $z$ ayant au plus $\lfloor an\rfloor$ blocs non nuls. »
- **Forme d’obstacle levé** — Il fallait convertir une marge de comparaison en une borne sur la dimension requise par pas d’orbite. — ancrage : « Pour obtenir la minoration, les auteurs montrent que, pour toute marge de comparaison finie $r$ valable et tout recouvrement ouvert fini, le taux de croissance de son ordre minimal de raffinement le long de l’orbite est au plus $2r$. »
- **Ce que l’outil ne donne pas** — La conservation des zéros ne suffit pas pour garantir la conservation de chaque mot prolongeable sur les ports.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que mesurent les deux manuscrits

**M2 établit une égalité entre deux mesures.** On observe une orbite pendant un nombre croissant de pas. La dimension moyenne mesure la dimension qu’il faut conserver par pas pour rendre compte des observations, en prenant le supremum sur les recouvrements ouverts finis. L’autre mesure concerne l’algèbre qui réunit les fonctions continues sur l’espace et l’action du temps entier. Son rayon de comparaison est l’infimum des marges suffisantes pour comparer deux éléments positifs dès que leurs dimensions mesurées par **toutes** les traces normalisées diffèrent de plus que cette marge, dans le sens prescrit. Pour tout homéomorphisme minimal $h$ d’un espace compact métrisable **infini** $X$, le manuscrit établit $\mathrm{rc}(C(X)\rtimes_h\mathbb Z)=\tfrac12\mathrm{mdim}(X,h)$, y compris lorsque les deux membres sont infinis. La majoration était connue. Pour obtenir la minoration, les auteurs montrent que, pour toute marge de comparaison finie $r$ valable et tout recouvrement ouvert fini, le taux de croissance de son ordre minimal de raffinement le long de l’orbite est au plus $2r$. La longueur d’orbite tend ici vers l’infini [M2, p. 1, équation (1.1) ; p. 2, théorème 1.1 ; p. 17, théorème 5.1]. [Manuscrit M2, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Radius-of-comparison-equals-half-the-mean-dimension-September-25-2026/paper.pdf)

**M1 fournit la compression utilisée par M2.** Soient deux entiers $p,n\ge1$, $t=2p+1$ et $0<a<1/16$. Une application continue $f$ envoie un compact métrisable $Y$ dans un produit de $n$ cubes $[-1,1]^t$. Le critère porte sur le fibré complexe de rang $pn$ associé aux tores fixés par les auteurs. Une même injection continue doit le plonger dans un fibré trivial de rang entier $0\le K<2pn$ sur **tout** le lieu où $f(y)-z$ appartient au produit des tores, pour les déplacements autorisés $z$ ayant au plus $\lfloor an\rfloor$ blocs non nuls. Alors, pour chaque entier $U\ge1$, il existe $u\ge U$ et une application continue sur $Y^u$ qui place, en chaque point, au moins $\lceil(a/8)un\rceil$ des $un$ blocs sur le bord de leur cube. Elle conserve exactement le vecteur entier de chaque bloc initialement au bord. Le résultat vaut sans borne de dimension sur $Y$. L’identité d’un cube, pour $n=1$ et $K=2p$, montre pourquoi l’inégalité de rang est stricte. Les paramètres comptent des blocs et des rangs, sans mesurer le nombre de bits nécessaires pour décrire $f$ [M1, p. 2, notation 1.2 ; p. 3, théorème 1.3 ; p. 24–25, remarque 5.4]. [Manuscrit M1, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Filtered-products-and-boundary-preserving-compression-in-complex-cobordism-September-25-2026/paper.pdf)

**Comment M2 utilise le bord.** Les sommets d’un complexe de dimension au plus $m$ reçoivent $m+1$ couleurs, distinctes sur chaque simplexe. On groupe les couleurs en paquets disjoints de $t+1$. Dans un paquet, atteindre le bord du simplexe des proportions impose au moins une couleur de poids nul. La reconstruction conserve les zéros antérieurs. Si $s$ paquets atteignent le bord, le point reconstruit utilise au plus $m+1-s$ sommets, tous déjà présents dans le point initial. La dimension de la face qui le porte est donc au plus $m-s$. Cette économie se mesure par rapport au plafond commun $m$, même si certaines couleurs étaient déjà absentes [M2, p. 15–16, lemme 4.3].

## La projection demandée par le laboratoire

**Fait du laboratoire.** Dans CYC-0038, un bloc de 871 clauses est remplacé par une relation sur trois ports. Pour **chaque** mot de trois bits, le remplacement doit dire s’il existe des valeurs privées qui satisfont le bloc. Sur l’anneau intact, cette relation est $x_1\lor(x_2=x_3)$. Enlever une implication rend aussi le mot `010` admissible. [Rapport de CYC-0038](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0038.md) · [[1 - Fiches de fond/62-composantes-privees-et-projection-par-resolution|Calcul de la septième ligne]]

**Test du transfert.** L’idée commune consiste à modifier un objet en préservant l’information accessible à son bord. Supposons qu’on représente les mots admissibles par des sommets de poids positif, pour appliquer la reconstruction de M2. En évaluant la relation de l’anneau intact sur les huit mots, on obtient `000, 011, 100, 101, 110, 111`. Ces six mots sont tous dans le support à sept mots de l’anneau modifié. Garder seulement les six respecte donc l’inclusion des supports du lemme 4.3, tout en donnant une réponse fausse sur `010` pour le bloc modifié. Ce calcul éprouve la traduction proposée. Pour certifier le remplacement, il faudrait en plus garantir que chaque mot prolongeable conserve un représentant, puis borner le coût de sa construction à partir des clauses. Ni la proportion de blocs au bord dans M1, ni le taux par pas de M2 ne fournissent cette garantie.

**Verdict.** La conservation des zéros explique comment diminuer la dimension d’un recouvrement. Elle ne certifie pas l’égalité des réglages prolongeables exigée par CYC-0038. Aucun appui à cette étape n’est établi.

**Contrôles.** Lecture ciblée des textes paginés, notamment M1 p. 1–4 et 24–25 et M2 p. 1–4, 15–17. Les images des pages 1 et 3 de M1 et 2 et 15 de M2 ont servi à contrôler les quantificateurs, les seuils et le sens de l’implication sur les sommets. La contre-lecture a porté sur le rang à égalité et le sens manquant pour la projection. Les six mots ont été recalculés à partir de la formule publique. La septième ligne provient du rapport du laboratoire. Ces vérifications ciblées proviennent d’un seul lecteur. Aucun des deux titres n’a été retrouvé dans l’index de formalisation fourni, et aucune preuve Lean n’a été compilée localement.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Filtered-products-and-boundary-preserving-compression-in-complex-cobordism-September-25-2026/paper.pdf) et [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Radius-of-comparison-equals-half-the-mean-dimension-September-25-2026/paper.pdf), ainsi que les passages où chacun emploie ces travaux.

La [liste complète des 20 travaux](../../../laboratoire/02_LITERATURE/rayon-de-comparaison-et-dimension-moyenne-travaux-anterieurs.md) précise le rôle de chacun. Les travaux ci-dessous interviennent dans les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Robert Burklund, Jeremy Hahn et Andrew Senger, [*On the boundaries of highly connected, almost closed manifolds*](<https://doi.org/10.4310/ACTA.2023.v231.n2.a1>) | 2023 | [M1, réf. 3, p. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Filtered-products-and-boundary-preserving-compression-in-complex-cobordism-September-25-2026/paper.pdf#page=8). L’appendice B borne la filtration nécessaire à l’annulation dans la théorie localisée au premier. | à verser |
| Akhil Mathew, [*Examples of descent up to nilpotence*](<https://arxiv.org/abs/1701.01528>) | 2018 | [M1, réf. 10, p. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Filtered-products-and-boundary-preserving-compression-in-complex-cobordism-September-25-2026/paper.pdf#page=8). Fournit la borne sous-linéaire de filtration pour le cobordisme complexe localisé. | à verser |
| Ilan Hirshberg et N. Christopher Phillips, [*Radius of comparison and mean cohomological independence dimension*](<https://arxiv.org/abs/2009.13045>) | 2022 | [M1, réf. 6, p. 21](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Filtered-products-and-boundary-preserving-compression-in-complex-cobordism-September-25-2026/paper.pdf#page=21). Inspire l’obstruction par fibré complémentaire que les auteurs renforcent en cobordisme. [M2, réf. 7, p. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Radius-of-comparison-equals-half-the-mean-dimension-September-25-2026/paper.pdf#page=11). Guide le passage d’une comparaison en algèbre à une injection de fibrés sur les fibres du paramètre. | à verser |
| Zhuang Niu, [*Radius of comparison and mean topological dimension: Zd-actions*](<https://doi.org/10.4153/S0008414X2300038X>) | 2024 | [M2, réf. 10, p. 6, 22](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Radius-of-comparison-equals-half-the-mean-dimension-September-25-2026/paper.pdf#page=6). Fournit les tours et la majoration optimale qui complète la minoration nouvelle. | à verser |
| OpenAI, [*Filtered products and boundary-preserving compression in complex cobordism*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Filtered-products-and-boundary-preserving-compression-in-complex-cobordism-September-25-2026/paper.pdf>) | 2026 | [M2, réf. 11, p. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Radius-of-comparison-equals-half-the-mean-dimension-September-25-2026/paper.pdf#page=5). Le théorème 1.3 du compagnon pousse une proportion des blocs sur le bord tout en préservant les blocs déjà au bord. | [Famille 302](#ce-que-mesurent-les-deux-manuscrits) |

## Liens Obsidian

- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-302/README.md`](../../../fiches/openai-math-302/README.md)
