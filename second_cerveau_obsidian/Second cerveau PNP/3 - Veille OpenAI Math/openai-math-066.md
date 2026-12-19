---
aliases:
  - "Famille 066 · Un indice commun pour les compléments klt des contractions de Fano"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-066/README.md"
---

# Famille 066 · Un indice commun pour les compléments klt des contractions de Fano

Statut — Aucun appui établi aux conclusions P/NP du laboratoire  
Relevé — 2026-11-28  
Mots-clés — géométrie birationnelle, contraction de Fano, complément klt, seuil log canonique, diviseur de Cartier  
Concepts — uniforme, borne, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 22)

## Questions et réponses

**Comment rendre trivial un multiple du diviseur canonique corrigé près de chaque point, avec le même entier pour toute une classe de variétés ?** La dimension et la marge de singularité sont fixées avant de choisir la contraction. Elles déterminent un entier qui convient en tout point fermé, même si le diviseur ajouté et le voisinage changent.

**De quels paramètres dépend l’indice uniforme des compléments klt des contractions de Fano ?** M1 fixe la dimension d et une marge rationnelle ε strictement positive pour les log-discrépances. Un même indice convient aux contractions admissibles et aux points considérés.

**Pourquoi cet indice uniforme ne donne-t-il pas un coût uniforme pour la décision sur le cercle ?** L’indice multiplie un diviseur géométrique. Pour le cercle, la borne recherchée porte sur des opérations en fonction de la longueur binaire du câblage et des clauses.

## En mots simples

On cherche à corriger une variété au voisinage d’un point tout en gardant ses singularités assez douces. Pour chaque point, une correction peut demander un multiplicateur différent. On fixe la dimension et une marge de départ sur les singularités. Si aucun seuil commun ne convenait, un diviseur aurait une marge plus petite que celle autorisée. Un même multiplicateur suffit donc, même si la correction reste propre à chaque point.

## Ce qui a débloqué

- **Familles** — contradiction, réduction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — M1 ramène la recherche d’un indice commun à une borne inférieure sur un seuil local. M2 passe des compléments birationnels au choix d’une section de la base.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Minorer le seuil de l’idéal du point dans le cas birationnel, puis passer aux compléments locaux. — ancrage : « M1 passe par une minoration du seuil de l’idéal du point dans le cas birationnel. »
- **Hypothèse qui rend l’outil applicable** — Fixer la dimension et la marge rationnelle strictement positive dans la classe de contractions du théorème M1. — ancrage : « M1 fixe la dimension d et une marge rationnelle ε strictement positive pour les log-discrépances. »
- **Forme d’obstacle levé** — Écarter une suite de seuils tendant vers zéro en retrouvant une singularité interdite. — ancrage : « En supposant une suite qui viole la minoration, la preuve finit par produire un diviseur premier de log-discrépance strictement inférieure à $\epsilon$. »
- **Ce que l’outil ne donne pas** — L’indice uniforme ne fixe ni le diviseur à ajouter ni son domaine de validité. Pour le seuil de section, M2 donne une existence sans valeur calculée.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultats des manuscrits

Les deux articles étudient ce qu’on peut ajouter à une variété algébrique au-dessus d’un point tout en maîtrisant ses singularités. La marge se mesure par les *log-discrépances* des diviseurs premiers sur les modèles birationnels. La condition $\epsilon$-lc leur impose une valeur au moins égale à $\epsilon$. La condition klt demande qu’elles soient toutes strictement positives et la condition lc autorise zéro. [M1, p. 2–3, introduction] [M2, p. 1, introduction]

**M1. Un même entier pour tous les points et toutes les contractions admissibles.** Fixons une dimension entière $d>0$ et un rationnel $\epsilon>0$. Sur tout corps algébriquement clos de caractéristique zéro, considérons une contraction projective surjective $f:X\to Z$ entre variétés normales intègres, avec $f_*\mathcal O_X=\mathcal O_Z$. On suppose $\dim X=d$, $X$ $\epsilon$-lc, $K_X$ rationnellement Cartier et $-K_X$ ample sur $Z$. Il existe un entier $N=N(d,\epsilon)>0$, choisi avant $f$ et le point fermé $z\in Z$, tel qu’on puisse trouver un diviseur rationnel effectif $B$ et un voisinage ouvert $U$ de $z$ où deux propriétés sont simultanément vraies. Sur $f^{-1}(U)$, le couple $(X,B)$ est klt et le multiple $N(K_X+B)$ est un diviseur de Cartier entier linéairement équivalent à zéro. Autrement dit, ce multiple définit le fibré en droites trivial. Le voisinage et le complément peuvent changer avec $f$ et $z$. [M1, p. 3, théorème 1.1]

Sur $\mathbb C$, le corollaire traite aussi un couple $\epsilon$-lc avec $\epsilon>0$ réel et une frontière $\Delta$ à coefficients dans un ensemble fini fixé $I\subseteq[0,1]\cap\mathbb Q$. Pour une contraction de variétés normales quasi-projectives, avec $X$ de type Fano sur $Z$ et $-(K_X+\Delta)$ nef sur $Z$, le complément local peut être choisi avec $\Delta^+\geq\Delta$ et un indice commun $M(d,\epsilon,I)$. La conclusion garantit la stricte positivité des log-discrépances après cet ajout. M1 passe par une minoration du seuil de l’idéal du point dans le cas birationnel. En supposant une suite qui viole la minoration, la preuve finit par produire un diviseur premier de log-discrépance strictement inférieure à $\epsilon$. [M1, p. 3, corollaire 1.2 et p. 4, précision sur la conclusion] [M1, p. 6, proposition 2.1 et p. 92, fin de la preuve] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bounded-klt-complements-for-Fano-contractions-September-25-2026/Bounded-klt-complements-for-Fano-contractions-September-25-2026.pdf)

**M2. Une hypersurface que l’on peut choisir à travers le point.** Fixons $d>0$ entier et $\epsilon>0$ réel. Pour toute contraction de type Fano entre variétés normales intègres quasi-projectives sur un corps algébriquement clos de caractéristique zéro, supposons $\dim X=d$, $\dim Z>0$, $(X,B)$ rationnel et $\epsilon$-lc, et $-(K_X+B)$ nef sur $Z$. « De type Fano » permet une frontière auxiliaire, distincte au besoin de $B$, qui rend le couple klt et son anticanonique relatif ample. Il existe un même réel $\tau(d,\epsilon)>0$ tel que, pour tout point fermé $z$ de la base, on puisse choisir sur un voisinage $U$ un diviseur de Cartier effectif non nul $D$ passant par $z$. Ajouter $\tau f^*D$ à $B$ préserve la log-canonicité sur tout $f^{-1}(U)$. Le manuscrit qualifie la constante de « non-effective ». Sur $\mathbb C$, le corollaire 3 permet une frontière réelle effective avec $K_X+B$ réel-Cartier. M2 obtient son propre théorème de compléments birationnels par un argument sur les caractères de groupes cycliques, puis applique l’équivalence de Chen pour obtenir les sections de Cartier. [M2, p. 2, théorème 1] [M2, p. 3, théorème 2 et corollaire 3] [M2, annexe H, p. 102–103, lemme H.6 et conclusions] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026.pdf)

**Contrôle du quantificateur sur $D$.** Prenons l’identité d’une courbe lisse, $B=0$, et un point fermé $z$. Pour $D=m[z]$, la log-discrépance au point après ajout de $tD$ vaut $1-tm$. Elle reste positive ou nulle exactement lorsque $t\leq 1/m$. Pour $m=1$ le seuil vaut donc $1$, pour $m=4$ il vaut $1/4$, et il tend vers zéro si $m$ augmente. Cet exemple du manuscrit, recalculé ici, montre pourquoi le choix de $D$ après celui de $z$ est essentiel. [M2, p. 1, introduction]

## Comparaison avec le laboratoire

**Fait local.** Pour CYC-0029, l’entrée est un fichier de clauses décrivant un cercle signé accompagné de $t$ clauses supplémentaires. Les agents bornent le coût de reconnaissance et de décision par $2^t$ fois un polynôme en la longueur encodée du fichier. Quand $t$ est libre, une réduction représente toute instance de 3-SAT, y compris lorsque l’ordre du cercle est donné. [Rapport du cycle 29](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0029.md)

**Inférence de transfert.** Le lien formel est la dépendance d’une borne envers des paramètres fixés. Pour le cercle, la grandeur bornée compte du travail de calcul. Pour les contractions, $d$ mesure la dimension de $X$, $N$ multiplie un diviseur et $\tau$ mesure une marge de log-canonicité. Aucun des deux théorèmes ne définit une longueur binaire d’entrée. Pour déduire une décision SAT, il faudrait encoder la formule par des données géométriques de taille contrôlée, distinguer les cas satisfaisable et insatisfaisable par une propriété géométrique, et borner le coût du test. L’existence d’un complément ou d’une section vaut pour toute entrée satisfaisant les hypothèses géométriques et ne fournit donc, à elle seule, aucune telle distinction. **Verdict — aucun appui établi à une conclusion P/NP du laboratoire.**

## Portée de la vérification

Lecture ciblée des énoncés, des réductions et de leurs conclusions dans les textes paginés. Comparaison avec les pages PDF rendues à 200 dpi de M1 (p. 3) et M2 (p. 1–3). La contre-lecture a porté sur l’ordre des quantificateurs, les corps de base, les inégalités strictes ou larges et l’exigence $\dim Z>0$ propre au théorème de sections. Les détails intermédiaires des deux longues démonstrations n’ont pas fait l’objet d’un audit indépendant.

À la révision figée, l’index Lean mentionne M2 et la déclaration auxiliaire de compacité OAI.CartierSections.isCompact_closedChartFieldRetraction_cone. Il n’y identifie pas les théorèmes principaux de cette fiche par une déclaration dédiée. Le statut général de revue y est indiqué comme *unchecked*. La lecture a porté sur l’index, sans constater une compilation par un tiers ni reproduire une compilation locale. [Fichier Lean référencé par l’index](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/AlgebraicGeometry/CartierSections/ChartCompactness.lean)

## Travaux antérieurs employés

Liste établie d’après les notices bibliographiques de [M1, p. 92–93](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bounded-klt-complements-for-Fano-contractions-September-25-2026/Bounded-klt-complements-for-Fano-contractions-September-25-2026.pdf#page=92), [M2, p. 104–106](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026.pdf#page=104) et les passages qui les emploient. Les pages indiquées dans le tableau sont celles des PDF. Le [relevé complet des 48 travaux](../../../laboratoire/02_LITERATURE/complements-et-sections-fano-travaux-anterieurs.md) précise les autres emprunts.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Caucher Birkar, *Anti-pluricanonical systems on Fano varieties* | 2019 | Donne un complément lc relatif d’indice borné au début de la réduction. [M1, p. 8, réf. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bounded-klt-complements-for-Fano-contractions-September-25-2026/Bounded-klt-complements-for-Fano-contractions-September-25-2026.pdf#page=8) Donne les compléments lc bornés pour les coefficients initiaux zéro et un. [M2, p. 8, réf. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026.pdf#page=8) | à verser |
| Bingyi Chen, *Boundedness of klt complements on Fano fibrations over surfaces* | 2025 | Convertit la minoration locale du seuil en un indice de complément commun. [M1, p. 6, réf. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bounded-klt-complements-for-Fano-contractions-September-25-2026/Bounded-klt-complements-for-Fano-contractions-September-25-2026.pdf#page=6) Convertit le résultat birationnel sur les compléments en sections locales sur la base. [M2, p. 102, réf. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026.pdf#page=102) | à verser |
| Shunsuke Takagi, *An interpretation of multiplier ideals via tight closure* | 2004 | Fournit la comparaison par clôture serrée nécessaire à la génération par traces. [M1, p. 78, réf. 37](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bounded-klt-complements-for-Fano-contractions-September-25-2026/Bounded-klt-complements-for-Fano-contractions-September-25-2026.pdf#page=78) | à verser |
| Chenyang Xu et Ziquan Zhuang, *Stable degenerations of singularities* | 2025 | Assure la génération finie de l’algèbre graduée de la valuation minimisante. [M1, p. 12, réf. 41](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bounded-klt-complements-for-Fano-contractions-September-25-2026/Bounded-klt-complements-for-Fano-contractions-September-25-2026.pdf#page=12) Donne la génération finie et le cône central de la dégénérescence stable. [M2, p. 71, réf. 38](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026.pdf#page=71) | à verser |
| Dan Abramovich, Jan Denef, Kalle Karu, *Weak toroidalization over non-closed fields* | 2013 | Rend toroïdales les familles marquées après modifications birationnelles. [M2, p. 14, réf. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026.pdf#page=14) | à verser |
| OpenAI, *The ordinary-double-point gap in every dimension* | 2026 | Fournit le modèle de relèvement adjoint par éclatement pondéré. [M2, p. 47, réf. 26](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026/Uniform-Cartier-sections-for-Fano-type-contractions-September-25-2026.pdf#page=47) | [[3 - Veille OpenAI Math/openai-math-037\|Famille 037]] |

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-066/README.md`](../../../fiches/openai-math-066/README.md)
