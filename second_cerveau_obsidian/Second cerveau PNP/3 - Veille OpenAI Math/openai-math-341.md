---
aliases:
  - "Famille 341 · Déformer trois formes en conservant leurs périodes"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-341/README.md"
---

# Famille 341 · Déformer trois formes en conservant leurs périodes

Statut — Appui méthodologique à une identité déjà démontrée au cycle 48
Relevé — 2026-11-28
Mots-clés — conjecture de Donaldson, géométrie hyperkählérienne, décomposition par seuils, degrés de basculement
Concepts — transfert, comptage, borne
Repasse — 2026-12-03, GPT (repasse complète, lot 48)

## Questions et réponses

**Peut-on déformer trois formes qui mesurent des aires jusqu’à les rendre parallèles pour une même métrique, sans changer leurs intégrales sur les surfaces fermées ?** Oui, pour les triplets hypersymplectiques lisses sur les variétés fermées orientées de dimension quatre considérées dans la fiche. Le chemin conserve séparément les trois classes de cohomologie.

**Quelles données restent fixes pendant la déformation du triplet hypersymplectique ?** Les trois classes de cohomologie restent fixes. À l’arrivée, les trois formes sont parallèles pour une même métrique hyperkählérienne.

**Pourquoi le solde des listes (0,3) et (1,2) est-il nul alors que leur appariement coûte deux ?** Les écarts de seuil −1 et +1 s’annulent dans le solde. Le coût additionne leurs valeurs absolues, soit deux.

## En mots simples

Trois mesures d’aire sont données sur le même espace. On cherche à les déformer ensemble en conservant ce que chacune mesure au total sur chaque surface fermée. Quand les deux premières varient, il faut encore trouver une troisième mesure qui convienne. Pour une partie du problème, on trie les contributions d’après leur densité et on traite chaque seuil séparément. La partie de densité nulle demande un autre argument.

## Ce qui a débloqué

- **Familles** — décomposition, local-global
- **Sphère de départ** — géométrie et topologie (triplets de formes)
- **Transformation** — Pour le courant séparateur, la positivité se vérifie sur les courbes des niveaux de densité, puis se transmet à la partie de densité positive par intégration.
- **Sphère d’accueil** — analyse (courants et densités)
- **Outil** — Décomposition de la partie de densité positive en cycles de niveaux supérieurs (lemme 4.9). — ancrage : « Pour traiter la partie $N^+$ du courant séparateur portée par une densité strictement positive, les auteurs la découpent suivant les seuils de cette densité. »
- **Hypothèse qui rend l’outil applicable** — Une forme symplectique domine la structure presque complexe, ce qui donne des courbes à multiplicités positives sur chaque niveau. — ancrage : « Si la structure presque complexe $J$ est dominée par une forme symplectique, chaque $I_a$ est une somme finie de courbes $J$-holomorphes fermées irréductibles à multiplicités entières positives. »
- **Forme d’obstacle levé** — Il fallait vérifier un signe pour un courant entier à partir des signes connus sur ses courbes. — ancrage : « L’identité $N^+=\pi^{-1}\int_0^\infty I_a\,da$ permet de déduire la positivité sur $N^+$ non nul de celle sur ces courbes. »
- **Ce que l’outil ne donne pas** — Le découpage en niveaux strictement positifs laisse à traiter la partie de densité nulle.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Sur une variété de dimension quatre, une 2-forme attribue une aire orientée aux couples de vecteurs tangents. Un triplet est *hypersymplectique* si ses trois formes réelles sont fermées et si, en chaque point, toute combinaison linéaire à coefficients non tous nuls a un carré extérieur strictement positif. La question de Donaldson demande si l’on peut déformer un tel triplet jusqu’à rendre les trois formes parallèles pour une même métrique, en conservant pour chacune ses intégrales sur les surfaces fermées.

**M1**, unique manuscrit de la famille, répond par l’affirmative. Pour toute variété lisse, compacte, sans bord, connexe et orientée de dimension quatre et tout triplet hypersymplectique lisse normalisé par $\int_X\omega_i\wedge\omega_j=\delta_{ij}$, il existe un chemin lisse de tels triplets issu du triplet donné. Pour tout $t\in[0,1]$ et chaque $i=1,2,3$, la classe $[\omega_i(t)]$ reste égale à $[\omega_i(0)]$. À l’arrivée, $\omega_i(1)\wedge\omega_j(1)=2\delta_{ij}\mu_1$ pour une même forme volume positive $\mu_1$. Ainsi les produits croisés s’annulent point par point, les trois carrés coïncident, et les trois formes sont parallèles et autoduales pour une métrique hyperkählérienne. Un changement de base constant traite un triplet initial de matrice de périodes quelconque définie positive. Les données sont des formes lisses sur une variété, sans taille d’encodage en bits dans l’énoncé. [M1, p. 1, théorème 1.1, équations (1.1) et (1.2)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Deforming-hypersymplectic-four-manifolds-to-hyperkahler-triples-October-7-2026/paper.pdf)

Dans la preuve, il faut conserver un représentant approprié de la troisième classe pendant que varient les deux premières formes. Un **courant** permet ici de tester une forme par intégration avec un poids. Pour traiter la partie $N^+$ du courant séparateur portée par une densité strictement positive, les auteurs la découpent suivant les seuils de cette densité. Pour tout $a>0$, le courant normalisé $I_a$ du niveau supérieur est un cycle intégral de dimension deux. Si la structure presque complexe $J$ est dominée par une forme symplectique, chaque $I_a$ est une somme finie de courbes $J$-holomorphes fermées irréductibles à multiplicités entières positives. L’identité $N^+=\pi^{-1}\int_0^\infty I_a\,da$ permet de déduire la positivité sur $N^+$ non nul de celle sur ces courbes. La partie de densité nulle exige un argument distinct sur la forme d’intersection. [M1, p. 22, lemme 4.9 et équation (4.24), puis p. 23, preuve du théorème 4.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Deforming-hypersymplectic-four-manifolds-to-hyperkahler-triples-October-7-2026/paper.pdf#page=22)

## Ce que le cycle 48 compte par seuils

Pour un triple fixé de variables, les agents répartissent 256 corrections booléennes en 128 positions paires et 128 impaires. Le degré $j$ d’une position retenue compte combien de ses huit basculements atteignent la couche de circuits de taille minimale $M+1$. Les positions écartées reçoivent le degré zéro. À chacun des huit seuils $t$, les agents comptent les degrés au moins égaux à $t$ de chaque côté, soit $p_t$ et $q_t$. Ils obtiennent le solde brut $C=\sum_{t=1}^8(p_t-q_t)$. Ils démontrent aussi que le coût minimal d’un appariement des deux côtés, avec pour coût d’une paire l’écart absolu de ses degrés, vaut $W=\sum_{t=1}^8|p_t-q_t|$. [Preuve du cycle 48, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0048.md)

**Inférence de transfert.** L’opération commune est de reconstruire un poids positif à partir de ses ensembles de niveau. Pour chaque degré entier, $j=\sum_{t=1}^8\mathbf1_{\{j\ge t\}}$. Sommer cette identité sur les deux côtés puis soustraire redonne exactement $C$. Le passage à $W$ exige un argument propre au cycle. Chaque appariement paie au moins $|p_t-q_t|$ traversées au seuil $t$, et le tri par degré atteint les huit minima simultanément. Le manuscrit éclaire donc la première identité. Il ne chiffre ni les seize effectifs des classes restantes ni leurs compensations dans la somme pondérée visée par C-238. [Bilan du cycle 48](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048.md)

**Contrôle sur deux listes.** Avec les degrés $(0,3)$ d’un côté et $(1,2)$ de l’autre, les huit différences de seuil sont $(-1,0,1,0,0,0,0,0)$. Leur somme vaut zéro, tandis que le prix minimal vaut deux, contre quatre pour l’autre appariement. Un calcul exhaustif des $9^4=6\,561$ couples de listes ordonnées de longueur deux à valeurs de 0 à 8 confirme la formule du prix en comparant les deux bijections dans chaque cas. Ces listes testent l’identité arithmétique sans présumer leur réalisation comme classes de circuits.

**Verdict.** La décomposition par seuils explique comment les agents retrouvent le solde à partir des degrés. Cette étape était acquise au cycle 48. La borne résiduelle demeure ouverte.

**Portée de la vérification.** Lecture ciblée du texte paginé, notamment des pages PDF 1–4, 18–19, 22–23 et 69–70. Les images des pages 1 et 22 à 200 ppp ont servi à vérifier les quantificateurs, le facteur 2 du volume final et le facteur $1/\pi$ de l’intégrale. Une contre-lecture a distingué les poids positifs du courant et les différences signées du cycle. L’index Lean fourni ne répertorie pas ce manuscrit. Le calcul fini a été rejoué localement. La preuve géométrique complète et ses dépendances externes n’ont pas fait l’objet d’un audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie chaque travail. Le tableau reprend les appuis décisifs parmi les 49 travaux du [relevé complet](../../../laboratoire/02_LITERATURE/deformation-des-triplets-hypersymplectiques-travaux-anterieurs.md). [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Deforming-hypersymplectic-four-manifolds-to-hyperkahler-triples-October-7-2026/paper.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, *Taming implies compatibility on four-manifolds* | 2026 | Fournit le découpage du courant par densité et l’argument de résolvante repris dans la preuve. (M1, p. 7 et 16, réf. 37) | [[3 - Veille OpenAI Math/openai-math-342\|Famille 342]] |
| David Preiss, *Geometry of measures in Rn: Distribution, rectifiability, and densities* | 1987 | Établit la rectifiabilité de la partie de mesure à densité positive. (M1, p. 22, réf. 40) | à verser |
| Tristan Rivière et Gang Tian, *The singular set of 1-1 integral currents* | 2009 | Décompose les cycles intégraux en courbes et permet de séparer leurs branches singulières. (M1, p. 23, réf. 41) | à verser |
| Tian-Jun Li et Ai-Ko Liu, *Family Seiberg–Witten invariants and wall crossing formulas* | 2001 | Calcule le caractère de Chern de l’indice de la famille sur le tore de Picard. (M1, p. 28, réf. 27) | à verser |
| Clifford Henry Taubes, *Seiberg–Witten invariants and pseudo-holomorphic subvarieties for self-dual, harmonic 2-forms* | 1999 | Identifie le courant limite et sa classe à partir des zéros des spineurs. (M1, p. 30–34, réf. 48) | à verser |
| Mark Gross et P. M. H. Wilson, *Large complex structure limits of K3 surfaces* | 2000 | Compare modèle local et métrique semi-plate et contrôle les pertes lors du recollement. (M1, p. 62, réf. 16) | à verser |
| Shing-Tung Yau, *On the Ricci curvature of a compact Kähler manifold and the complex Monge–Ampère equation. I* | 1978 | Prescrit le volume dans la classe kählérienne finale. (M1, p. 69, réf. 58) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-341/README.md`](../../../fiches/openai-math-341/README.md)
