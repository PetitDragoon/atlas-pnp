---
aliases:
  - "Famille 210 · Sixièmes puissances symétriques et stabilisation de Foulkes–Howe"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-210/README.md"
---

# Famille 210 · Sixièmes puissances symétriques et stabilisation de Foulkes–Howe

Statut — Appui au dénombrement des antécédents dans CYC-0041.  
Relevé — 2026-11-28  
Mots-clés — conjecture de Foulkes, pléthysme, symétrisation, blocs XOR disjoints  
Concepts — comptage, borne, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 35)

## Questions et réponses

**Comment montrer qu’inverser deux étages de symétrie ne diminue aucune multiplicité quand le premier étage compte six groupes ?** En grand degré, une application surjective dans le sens opposé donne une injection après choix d’une section. Dans les degrés restants, le premier manuscrit compare directement les multiplicités. Le seuil obtenu pour la surjectivité est suffisant et son optimalité n’est pas établie.

**Comment se partagent les cas du sixième pléthysme et de la stabilisation ?** Au rang intérieur $a=6$, la surjectivité canonique de M2 vaut pour $b\ge a(a-1)=30$. Pour $6\le b\le29$, M1 compare les multiplicités pour établir l’injection dans l’autre sens entre les deux représentations.

**Pourquoi le compte des anciens assemblages XOR contient-il un diviseur $r!$ ?** Les $r$ blocs non vides sont disjoints sur $s=kr$ variables étiquetées. Les permuter agit librement sur les listes décorées. Avec $a_k$ tables par bloc, il reste $s!a_k^r/((k!)^r r!)$ assemblages, un majorant si le budget de portes en exclut certains.

## En mots simples

On peut ranger les mêmes facteurs en six groupes ou faire de six la taille de chaque groupe. On veut savoir si tout constituant garde au moins sa multiplicité quand on échange les rôles. Lorsque le second paramètre est assez grand, une application dans le sens inverse atteint tout son but et permet de choisir une injection. Pour les degrés plus petits, on compare les nombres de copies un par un. Les deux arguments se rejoignent au degré trente.

## Ce qui a débloqué

- **Familles** — décomposition, combinatoire
- **Sphère de départ** — algèbre
- **Transformation** — Partager les degrés entre une preuve uniforme de surjectivité et une comparaison des multiplicités dans la plage restante.
- **Sphère d’accueil** — algèbre
- **Outil** — Combiner calcul exact des coefficients et bornes dans les degrés laissés par la stabilisation. — ancrage : « La preuve utilise un calcul exact jusqu’à $b=25$, puis des bornes et une vérification exacte des différences dans la bande restante. »
- **Hypothèse qui rend l’outil applicable** — La dérivation transfère un degré injectivement lorsque le premier degré dépasse le second. — ancrage : « Elle est injective sur les polynômes de bidegré $(p,q)$ si $p>q$. »
- **Forme d’obstacle levé** — Couvrir également les petits degrés où le théorème de surjectivité ne donne pas la comparaison. — ancrage : « À $a=6$, M2 couvre $b\ge6\times5=30$. Pour $6\le b\le29$, M1 compare les multiplicités associées aux partitions de $6b$ ayant au plus six parts. »
- **Ce que l’outil ne donne pas** — Le seuil uniforme du second manuscrit ne détermine pas le début exact de la surjectivité.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Les deux résultats

**M1.** Réunir six groupes de $b$ facteurs ou $b$ groupes de six donne deux façons d’imposer la symétrie à l’intérieur des groupes et entre eux. Pour tout entier $b\ge6$ et tout espace vectoriel complexe $V$ de dimension finie, il existe une injection $\mathrm{Sym}^6(\mathrm{Sym}^b V)\hookrightarrow\mathrm{Sym}^b(\mathrm{Sym}^6 V)$ qui commute avec les changements de base. Autrement dit, chaque représentation irréductible figure au moins aussi souvent à droite qu’à gauche. Les paramètres sont le degré $b$ et la dimension de $V$, avec six groupes fixés. À $b=6$, l’identité donne l’injection, bien que l’application canonique ait un noyau dès que $\dim V\ge6$. [M1, p. 1, théorème 1.1, et p. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Foulkes-Conjecture-for-the-Sixth-Symmetric-Power-September-25-2026/main.pdf#page=1)

**M2.** Pour tous entiers $a\ge2$ et $b\ge a(a-1)$, en toute dimension complexe finie, la multiplication canonique $\mathrm{Sym}^b(\mathrm{Sym}^a V)\to\mathrm{Sym}^a(\mathrm{Sym}^b V)$ est surjective. Le seuil est suffisant. Dans la preuve, une dérivation directionnelle transfère un degré du bloc de variables $U$ au bloc $Y$. Elle est injective sur les polynômes de bidegré $(p,q)$ si $p>q$. L’auteur vérifie cette condition avant chaque dérivation pour remonter d’une identité nulle jusqu’à la forme initiale. La complète réductibilité sur $\mathbb C$ permet ensuite de choisir une section équivariante dans le sens de l’injection de M1. [M2, p. 1, théorème 1, p. 4, lemme 2, et p. 6, corollaire 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/paper.pdf#page=1)

À $a=6$, M2 couvre $b\ge6\times5=30$. Pour $6\le b\le29$, M1 compare les multiplicités associées aux partitions de $6b$ ayant au plus six parts. La preuve utilise un calcul exact jusqu’à $b=25$, puis des bornes et une vérification exacte des différences dans la bande restante. Pour les degrés 26 à 29, M1 rapporte 467 068 coefficients vérifiés dans cette bande, dont 2 114 nuls et aucun négatif. La voie de preuve alternative prolonge les vérifications jusqu’à 149 et utilise, à partir de 150, une autre borne démontrée dans M1. [M1, p. 19–21, §7.3–7.4 et remarque 7.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Foulkes-Conjecture-for-the-Sixth-Symmetric-Power-September-25-2026/main.pdf#page=19)

## Ce que la symétrisation vérifie dans CYC-0041

**Fait du laboratoire.** Le cycle remplace $r$ composantes XOR sur des blocs disjoints de $k$ variables par une chaîne de portes sur leur réunion $U$. Pour inverser ce remplacement, il faut borner le nombre d’anciens assemblages sur $U$, une fois le fond fixé. Le support a $s=kr$ variables étiquetées, avec $k,r\ge1$ et $2\le s\le n$. Chaque bloc porte l’une des $a_k$ tables connexes sur ses variables, normalisées à zéro à l’origine. Les blocs sont interchangeables. [Preuve de CYC-0041, §3](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0041.md)

**Inférence de transfert.** Dans M1, la formule (4) calcule la trace sur six facteurs symétrisés en moyennant sur leurs permutations et en regroupant les facteurs le long de chaque cycle de permutation. Appliquons cette moyenne à $r$ positions occupées par des blocs décorés d’une table. Une liste fixée par une permutation doit répéter le même bloc sur toutes les positions de chaque cycle. Comme les supports sont disjoints et non vides, seule l’identité fixe une liste. Elle fixe les $s!a_k^r/(k!)^r$ listes ordonnées. Diviser par $r!$ donne le nombre d’assemblages sans ordre,

$$
\frac{s!\,a_k^r}{(k!)^r r!}.
$$

C’est le facteur qui majore le nombre d’antécédents dans le cycle. Le budget de portes peut exclure certains assemblages comptés. La vérification qu’une chaîne de remplacement tient dans le budget $M\ge n$ dépend de la restriction du circuit établie par le laboratoire. [M1, p. 8, §3.2, formule (4)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Foulkes-Conjecture-for-the-Sixth-Symmetric-Power-September-25-2026/main.pdf#page=8) · [Bilan de CYC-0041](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0041.md)

**Test.** Pour $r=k=2$, quatre variables admettent trois partitions en deux paires. Sur chaque paire $x,y$, les quatre tables connexes normalisées s’écrivent $xy\oplus ux\oplus vy$, avec $u,v\in\{0,1\}$. Les deux monômes quadratiques identifient les paires, les termes linéaires leurs décorations. Le calcul donne donc $3\times4^2=48$. Une énumération locale des sommes XOR, évaluées chacune sur les 16 entrées puis dédupliquées, retrouve exactement 48 tables.

**Verdict.** La moyenne sur les permutations employée dans M1 redonne le facteur de multiplicité d’un codage de CYC-0041. La fréquence des composantes dans la boule de circuits et le solde des passages à une porte supplémentaire restent à déterminer. M2 règle la partie de grand degré du problème de Foulkes.

**Contrôles.** Lecture ciblée des deux PDF et de leurs textes paginés. Les flèches des deux théorèmes, le seuil, la condition stricte du lemme différentiel, la formule (4) et les effectifs de la bande 26–29 ont été relus sur les pages rendues. Le calcul à quatre variables a été exécuté ici. M1 rapporte son propre rejeu des deux programmes C++ avec comparaison aux sorties de référence. L’index officiel signale pour M2 la déclaration Lean `OAI.Problem346.canonical_foulkes_howe_surjective`. Cette lecture individuelle ne comprend ni exécution locale de ces programmes, ni compilation Lean, ni audit indépendant. Révision consultée `3344da59991ed94f9ba711217b29c1d760badfa6`. [Index des formalisations](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages qui appellent leurs références. [M1, p. 21](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Foulkes-Conjecture-for-the-Sixth-Symmetric-Power-September-25-2026/main.pdf#page=21) · [M2, p. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/paper.pdf#page=7).

La [liste complète des 19 travaux](../../../laboratoire/02_LITERATURE/sixieme-puissance-symetrique-foulkes-travaux-anterieurs.md) donne les renvois pour chaque étape. Les travaux suivants interviennent dans les arguments décrits ci-dessus.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Peter Bürgisser, Matthias Christandl, Christian Ikenmeyer, *Even partitions in plethysms* | 2011 | M1 [4] · Donne l’occurrence rectangulaire et la construction déterminantielle des vecteurs de plus haut poids. | à verser |
| I. G. Macdonald, *Symmetric Functions and Hall Polynomials* · ISBN 9780198534891 | 1995 | M1 [17] · Fournit la formule d’alternant employée pour extraire les coefficients. M2 [9] · Permet de choisir un supplémentaire invariant du noyau et de construire la section équivariante. | à verser |
| OpenAI, *Quadratic stabilization of the canonical Foulkes–Howe map* | 2026 | M1 [21] · Donne la surjectivité canonique à partir du degré trente. | [[3 - Veille OpenAI Math/openai-math-210\|fiche de la famille 210]] |
| Mark Wildon, *A combinatorial proof of a plethystic Murnaghan–Nakayama rule* | 2016 | M1 [27] · Donne la règle de bandes utilisée dans le calcul exact des coefficients. | à verser |
| J. M. Aldaz et H. Render, *A Fischer type decomposition theorem from the apolar inner product* | 2023 | M2 [1] · Fournit le produit scalaire apolaire qui rend adjoints les déplacements de degré. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-210/README.md`](../../../fiches/openai-math-210/README.md)
