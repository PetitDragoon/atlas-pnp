---
aliases:
  - "Famille 050 · Un contre-exemple à la conjecture de positivité de Griffiths"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-050/README.md"
---

# Famille 050 · Un contre-exemple à la conjecture de positivité de Griffiths

Statut — Aucun appui établi aux conclusions P/NP du laboratoire  
Relevé — 2026-11-28  
Mots-clés — fibré ample, courbure de Griffiths, droite projective, mesure invariante  
Concepts — transfert, restriction
Repasse — 2026-12-02, GPT (repasse complète, lot 20)

## Questions et réponses

**L’amplitude d’un fibré garantit-elle une mesure lisse des longueurs dont la courbure soit positive dans toutes les directions ?** Les fibrés construits sur le produit de deux droites projectives sont amples pour tous les exposants positifs. Si la métrique cherchée existait pour des exposants arbitrairement grands, elle imposerait sur la droite une mesure finie non nulle invariante sous deux transformations incompatibles.

**L’amplitude d’un fibré de rang deux impose-t-elle une métrique à courbure de Griffiths strictement positive ?** La construction sur le produit de deux droites projectives donne des fibrés amples pour tout m positif. À partir d’un certain m, aucune métrique hermitienne lisse du fibré n’a cette positivité.

**Que donne la symétrie par renommage sur les solutions de la clique privée à trois sommets ?** Sur les 64 affectations, on compte 45 solutions, réparties en 8, 24, 12 et 1 selon le nombre de sommets nuls. Attribuer 1/45 à chacune donne une mesure invariante par renommage.

## En mots simples

On sait plonger dans un espace projectif l’espace des droites quotients du fibré en utilisant une puissance convenable. On voudrait en déduire une manière de mesurer les longueurs avec une courbure positive partout. Si cette mesure des longueurs existait pour des exposants arbitrairement grands, il resterait à la limite une masse positive de taille finie sur une droite projective. La première contrainte concentre cette masse sur au plus deux points, tandis que les deux transformations imposées ne peuvent les fixer en commun.

## Ce qui a débloqué

- **Familles** — compacité et limite, contradiction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Traduire l’existence hypothétique des métriques en l’existence d’une mesure positive de masse finie invariante sous les deux actions projectives.
- **Sphère d’accueil** — analyse
- **Outil** — Passer à une limite de métriques puis en déduire une mesure invariante impossible. — ancrage : « Si la métrique cherchée existait pour des exposants arbitrairement grands, elle imposerait sur la droite une mesure finie non nulle invariante sous deux transformations incompatibles. »
- **Hypothèse qui rend l’outil applicable** — Les identifications du fibré doivent valoir le long des trois graphes prescrits. — ancrage : « Le fibré $G$ impose des identifications le long des graphes de trois transformations de la droite projective, l’identité, $A$ et $B$. »
- **Forme d’obstacle levé** — Forcer la masse sur les points fixes d’une dilatation, puis exclure un tel support commun. — ancrage : « Les actions projectives de $A$ et $B$, d’ordre trois, devraient donc fixer chacun de ces points, alors qu’elles n’ont aucun point fixe commun. »
- **Ce que l’outil ne donne pas** — Le seuil d’exclusion des métriques positives reste ineffectif.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où les auteurs emploient ces travaux. Les repères entre crochets renvoient à la numérotation des sources. [M1, p. 17–18](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/ample-rank-two-bundles-on-the-quadric-surface-without-griffiths-positive-metrics-September-24-2026/paper.pdf#page=17)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| B. Berndtsson et M. Păun, *Bergman kernels and the pseudoeffectivity of relative canonical bundles* | 2008 | M1 [2] · Régularisation des métriques singulières et passage du carré de norme à son logarithme (p. 11 et 13). | à verser |
| J.-P. Demailly, *Complex analytic and differential geometry* | 2012 | M1 [4] · Prolongement des fonctions plurisousharmoniques et limite décroissante (p. 10 et 12). | à verser |
| J.-P. Demailly, *Hermitian–Yang–Mills approach to the conjecture of Griffiths on the positivity of ample vector bundles* | 2021 | M1 [5] · Convention de signe de la courbure employée pour le critère de positivité (p. 4). | à verser |
| F. Forstnerič et Y. Kusakabe, *Oka tubes in holomorphic line bundles* | 2025 | M1 [9] · Critère par les normes sur le fibré dual (p. 9). | à verser |
| H. Furstenberg, *A note on Borel’s density theorem* | 1976 | M1 [10] · Concentration du support d’une mesure projective invariante, adaptée ici au rang deux (p. 16). | à verser |
| R. Hartshorne, *Ample vector bundles* | 1966 | M1 [12] · Filtration des puissances symétriques et amplitude de la droite tautologique (p. 7). | à verser |
| M. Maruyama, *On a generalization of elementary transformations of algebraic vector bundles* | 1987 | M1 [18] · Transformation élémentaire qui définit le fibré par recollement sur les trois graphes (p. 6). | à verser |
| M. Păun et S. Takayama, *Positivity of twisted relative pluricanonical bundles and their direct images* | 2018 | M1 [20] · Polarisation pour obtenir une forme hermitienne définie dans chaque fibre (p. 11). | à verser |
| H. Raufi, *Singular hermitian metrics on holomorphic vector bundles* | 2015 | M1 [23] · Dualité et régularisation des métriques singulières pour la limite quadratique (p. 9, 11 et 13). | à verser |
| The Stacks Project Authors, *The Stacks Project* | 2026 | M1 [24] · Annulation cohomologique sur le produit et plongement par le fibré tautologique (p. 8). | à verser |
| H. Umemura, *Some results in the theory of vector bundles* | 1973 | M1 [26] · Critère reliant la courbure aux normes des sections du dual (p. 9). | à verser |

## Ce que démontre le manuscrit

Une métrique hermitienne mesure les longueurs des vecteurs dans chaque fibre. Si sa courbure est strictement positive pour toute direction tangente non nulle et tout vecteur non nul de la fibre, le fibré est ample. L’amplitude signifie ici qu’une puissance de la droite tautologique des quotients donne un plongement dans un espace projectif. Griffiths demandait si cette propriété algébrique garantissait en retour l’existence d’une telle métrique. [M1, p. 1, introduction et p. 4, conventions.]

M1, seul manuscrit de la famille, construit un fibré algébrique $G$ de rang deux sur la surface complexe $S=\mathbb P^1\times\mathbb P^1$. L’application $f_m$ élève les coordonnées homogènes de chaque facteur à la puissance $m$. Pour **tout entier $m\geq1$**, le fibré $E_m=f_m^*G\otimes\mathcal O_S(1,1)$ est ample. **Il existe un entier $m_0$ tel que, pour tout $m\geq m_0$**, aucune métrique hermitienne lisse sur $E_m$ n’a une courbure strictement positive au sens de Griffiths. La preuve laisse $m_0$ sans valeur effective. Elle fournit en revanche un seuil explicite pour le plongement projectif associé à $E_m$. Toute puissance paire $n$ de la droite tautologique convient si $n-1\geq3m$. Les deux paramètres sont des exposants géométriques. [M1, p. 2, théorème 1.1] [M1, p. 7, proposition 3.1 et p. 16, §6.] [Manuscrit original, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/ample-rank-two-bundles-on-the-quadric-surface-without-griffiths-positive-metrics-September-24-2026/paper.pdf)

Le fibré $G$ impose des identifications le long des graphes de trois transformations de la droite projective, l’identité, $A$ et $B$. Si une infinité de $E_m$ admettaient la métrique voulue, un passage à la limite donnerait sur le dual de $G$ une fonction plurisousharmonique non identiquement nulle, quadratique hermitienne semi-définie positive sur **chaque** fibre. Cette précision permet d’utiliser les identifications jusque sur les trois graphes. Elles imposeraient une mesure positive sur $\mathbb P^1$, de masse $2\pi\times24=48\pi$, invariante sous $A$ et $B$. [M1, p. 5, équation (2.2), p. 6, proposition 2.3, p. 9, proposition 4.1, p. 13–14, lemmes 5.1 et 5.2.]

Or le produit $AB$ dilate une coordonnée projective. Entre ses deux points fixes, les images successives d’une couronne partitionnent la région en une infinité de couronnes de même masse. La finitude force cette masse à zéro. Le support restant aurait un ou deux points. Les actions projectives de $A$ et $B$, d’ordre trois, devraient donc fixer chacun de ces points, alors qu’elles n’ont aucun point fixe commun. [M1, p. 5, lemme 2.1 et p. 16, lemme 5.3 et proposition 5.4.]

## Épreuve de transfert au laboratoire

**Fait local.** Dans CYC-0003, à chaque paire de sommets $i<j$ correspond une clause $(x_i\lor x_j\lor y_{ij})$ avec une variable privée $y_{ij}$. Pour $N\geq3$ sommets, tout arbre de fusion exige au moins $2^{\lceil2N/3\rceil}$ enregistrements si son évaluateur écrit séparément chaque clé de compte positif. Un compteur par symétrie calcule pourtant le nombre exact de solutions en temps polynomial en la longueur binaire de l’entrée. [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0003/spec.md) · [Résultat et limites](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0003.md)

**Inférence et test.** On peut chercher le même objet des deux côtés, une mesure invariante sous des transformations. Or renommer simultanément les sommets et leurs variables privées permute les solutions d’une formule du cycle. À trois sommets, l’énumération des $2^6=64$ affectations donne respectivement $8,24,12,1$ solutions selon qu’il y a zéro, un, deux ou trois $x_i$ nuls. La masse $1/45$ sur chacune des $45$ solutions définit donc une probabilité invariante sous tous ces renommages. Pour transporter l’obstruction de M1, il faudrait une action liée au coût de calcul dont les invariances soient incompatibles. Le calcul montre pourquoi les renommages ne la fournissent pas.

**Verdict.** Aucun appui établi pour P/NP. M1 exclut une métrique dans une famille de fibrés. Il ne relie cette inexistence ni au nombre d’écritures d’un évaluateur, ni au temps d’un décideur de SAT.

## Contrôles et portée

Lecture du texte paginé de M1 et confrontation aux images du PDF. Les passages des pages 2, 5, 7, 9, 14 et 16 ont été examinés à 200 ppp. La contre-lecture a porté sur la positivité stricte, la parité de $n$, le sens de l’inégalité et la portée du seuil $m_0$. L’énumération à trois sommets a été refaite pour cette fiche. L’index officiel fourni, `formalization.yaml` (lignes 1703–1705), référence la déclaration Lean `OAI.QuadricCounterexample.main_theorem`. Seule cette inscription a été vérifiée, sans attestation de compilation par un tiers examinée ni compilation locale. Ces contrôles par un seul lecteur ne constituent pas un audit indépendant.

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-050/README.md`](../../../fiches/openai-math-050/README.md)
