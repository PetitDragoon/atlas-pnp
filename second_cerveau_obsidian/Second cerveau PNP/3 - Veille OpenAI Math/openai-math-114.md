---
aliases:
  - "Famille 114 · Compter les bases entières communes à deux polymatroïdes"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-114/README.md"
---

# Famille 114 · Compter les bases entières communes à deux polymatroïdes

Statut — Appui au comptage approché des orientations de glace sous observations  
Relevé — 2026-11-28  
Mots-clés — polymatroïdes entiers, matroïdes de partition, approximation relative, capacités binaires, orientations de glace  
Concepts — comptage, oracles, transfert, restriction, decision
Repasse — 2026-12-02, GPT (repasse complète, lot 26)

## Questions et réponses

**Comment compter les répartitions entières qui saturent deux systèmes de quotas quand une capacité peut être très grande ?** Le manuscrit garde des totaux de groupes de plage polynomiale et corrige le nombre de façons de réaliser le même vecteur avec des unités étiquetées. Il estime ainsi le nombre de répartitions communes avec une erreur relative contrôlée pour des capacités écrites en binaire.

**Quels matroïdes de partition comptent les prolongements complets d’une observation de glace bipartie ?** Un premier groupe les liaisons libres par site A et le second par site B, avec les quotas résiduels en flèches de A vers B. Une base commune sature tous les quotas et détermine les autres directions.

**Quels quotas permettent d’écarter immédiatement une observation ?** Si un site demande un nombre négatif de liaisons libres sélectionnées ou plus que son nombre de liaisons libres incidentes, le nombre de prolongements est zéro.

## En mots simples

On veut répartir des unités en respectant deux collections de quotas à la fois. Une capacité écrite en quelques chiffres peut représenter un très grand nombre d’unités. Donner une étiquette à chacune rendrait la liste trop longue et ferait apparaître plusieurs copies du même choix. Le calcul regroupe les unités et corrige le nombre de copies avant d’estimer le total.

## Ce qui a débloqué

- **Familles** — décomposition, approximation
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — M2 code les choix de bases par des paires et autorise des défauts temporaires. M1 compte les vecteurs entiers à grandes capacités en corrigeant la multiplicité de ce codage (M2, § 2 et M1, § 7).
- **Sphère d’accueil** — probabilités, optimisation
- **Outil** — Garder les totaux de certains groupes et corriger les multiplicités des unités étiquetées. — ancrage : « M1 conserve des totaux de groupes à plage polynomiale, intègre les autres coordonnées et corrige les multiplicités des étiquettes restantes. »
- **Hypothèse qui rend l’outil applicable** — Les deux systèmes ont le même rang total fourni en binaire. — ancrage : « Elles ont le même rang total \(R=r_1(E)=r_2(E)\), fourni en binaire. »
- **Forme d’obstacle levé** — Garder un coût polynomial en la longueur des capacités sans compter plusieurs fois le même vecteur. — ancrage : « Déplier une grande capacité en copies étiquetées risquerait à la fois de produire une entrée exponentielle et de compter plusieurs fois le même vecteur. »
- **Ce que l’outil ne donne pas** — Le passage des couplages aux mots complets du laboratoire laisse leurs multiplicités à déterminer.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict.** M2 s’applique aux réseaux de glace de CYC-0016 et CYC-0020 grâce à une bijection entre orientations complètes et bases communes. Il permet d’en approcher le nombre après toute observation. Cette traduction ne s’étend, dans les pièces examinées, ni au comptage exact des mots de CYC-0037 ni à la décision de 3-SAT général.

## Ce que démontrent les manuscrits

**M2 · Choisir des éléments.** Sur un ensemble de \(n\) éléments explicitement énumérés, deux matroïdes de même rang \(r\) sont donnés chacun par un oracle exact qui décide si un sous-ensemble est indépendant. Une base commune est un choix de \(r\) éléments indépendant des deux côtés. Le théorème 1.1 approche le nombre \(Z\) de ces choix pour toute paire de matroïdes répondant à ces conditions. M2 fournit la construction de départ de la famille. Il code chaque choix par une sélection d’un élément dans chacune de \(n\) paires, puis autorise temporairement une paire vide et une paire double pour passer d’une sélection à l’autre. Le corollaire 9.1 étend le comptage aux ensembles indépendants communs de taille prescrite, de taille maximum ou de taille quelconque, même si les rangs diffèrent. Pour chacune de ces familles non vides, il fournit aussi un membre valide à chaque exécution, avec une loi à distance de variation totale au plus \(\theta\) de l’uniforme, pour tout rationnel \(0<\theta<1\), à coût polynomial en \(n,\ell,\theta^{-1}\). [M2, p. 2, théorème 1.1, p. 3–4, réduction par paires, et p. 22, corollaire 9.1] · [Publication M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Approximate-counting-of-common-bases-of-two-matroids-September-23-2026/main.pdf)

**M1 · Répartir des unités.** Chaque élément peut désormais recevoir plusieurs unités. Sur \(E=\{1,\ldots,n\}\), deux oracles exacts donnent les capacités \(r_i(A)\) de chaque sous-ensemble \(A\). Ces fonctions à valeurs entières positives ou nulles sont croissantes, nulles sur l’ensemble vide et sous-modulaires, c’est-à-dire que \(r_i(A)+r_i(B)\ge r_i(A\cup B)+r_i(A\cap B)\). Elles ont le même rang total \(R=r_1(E)=r_2(E)\), fourni en binaire. En écrivant \(x(A)=\sum_{j\in A}x_j\), M1 compte chaque vecteur entier \(x\ge0\) de total \(x(E)=R\) qui vérifie \(x(A)\le r_i(A)\) pour **tout** \(A\subseteq E\) et pour **chacun** des deux systèmes. Déplier une grande capacité en copies étiquetées risquerait à la fois de produire une entrée exponentielle et de compter plusieurs fois le même vecteur. M1 conserve des totaux de groupes à plage polynomiale, intègre les autres coordonnées et corrige les multiplicités des étiquettes restantes. [M1, p. 1, équation (1.1), p. 2, théorème 1.1, p. 3–4, stratégie, et p. 34, équations (7.2)–(7.3)] · [Publication M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-FPRAS-for-Common-Integer-Polymatroid-Bases-with-Binary-Capacities-October-5-2026/polymatroid-fpras.pdf)

**Garantie commune.** Dans chaque théorème, un même algorithme aléatoire couvre toutes les entrées promises. Pour tous rationnels \(0<\varepsilon,\delta<1\), son estimation rationnelle \(\widehat Z\ge0\) satisfait
\[
\Pr\!\left[(1-\varepsilon)Z\le\widehat Z\le(1+\varepsilon)Z\right]\ge1-\delta .
\]
Un prétest déterministe détecte exactement le cas \(Z=0\). Pour M1, \(R=0\) donne au contraire \(Z=1\), car le vecteur nul est l’unique base. **Sur chaque exécution**, le nombre d’appels aux oracles et le nombre des autres opérations binaires sont chacun bornés par un polynôme fixe en \(n,\ell,\varepsilon^{-1},\log(1/\delta)\). Ici \(\ell\) est la longueur binaire de \(n\), du rang et des deux paramètres rationnels. Les requêtes ont \(n\) bits. Leur écriture et la lecture des réponses entrent dans le coût, le calcul interne des oracles en est exclu. [M1, p. 2, théorème 1.1 et p. 40–41, §7.6] [M2, p. 1–2, théorème 1.1 et p. 21, §8.4]

## Ce qui se transfère au laboratoire

**Fait local.** Dans la glace bipartie étudiée, chaque liaison joint un site \(A\) à un site \(B\). Chacun des sites a quatre liaisons et doit recevoir exactement deux flèches. Le laboratoire décide par flot si les observations admettent un prolongement. En période deux, sur 16 sites et 32 liaisons, les quatre lectures `0=0, 4=1, 8=1, 12=0` laissent 16 orientations complètes. Imposer ensuite `16=1` les élimine toutes, alors que la propagation locale et les six contrôles de tranche acceptent encore. [Énoncé de CYC-0016](../../../laboratoire/01_PROBLEM/cycle-0016/spec.md) · [[2 - Constatations du laboratoire/2026-11-28-glace-apres-propagation|Témoin de CYC-0020]]

**Inférence de transfert.** Sélectionnons les liaisons libres orientées de \(A\) vers \(B\). Chaque site doit toucher exactement deux liaisons de ce sens. Son quota résiduel est donc deux moins le nombre de ces liaisons déjà observées. Un quota négatif ou supérieur au nombre de liaisons libres incidentes donne immédiatement zéro. Sinon, groupons les liaisons libres par site \(A\) pour le premier matroïde de partition, puis par site \(B\) pour le second. Un oracle d’indépendance vérifie simplement qu’aucun groupe ne dépasse son quota. Les sommes des quotas des deux côtés sont égales, car les côtés ont la même taille et chaque flèche observée de \(A\) vers \(B\) consomme une unité de chaque côté. Une base commune sature donc chaque quota. Elle détermine une orientation unique en orientant les liaisons libres restantes de \(B\) vers \(A\). Cette bijection donne à M2 des oracles calculables en temps polynomial et préserve le nombre de **prolongements complets**.

**Recalcul sur le témoin.** J’ai choisi, site \(A\) par site \(A\), les liaisons qui remplissent son quota et additionné les choix qui remplissent aussi tous les quotas du côté \(B\). Le calcul exact retrouve les trois effectifs locaux. Dans la dernière ligne, les rangs restent égaux alors que la base commune a disparu. [Dénombrement du laboratoire](../../../laboratoire/01_PROBLEM/cycle-0020/reponse.md)

| Observations en période deux | Liaisons libres | Rang de chaque matroïde | Bases communes recomptées |
|---|---:|---:|---:|
| Quatre lectures initiales | 28 | 14 | 16 |
| Puis `16=0` | 27 | 14 | 16 |
| Puis `16=1` | 27 | 13 | 0 |

**Limite pour les lampes et pour P/NP.** Dans CYC-0037, le couplage construit un mot satisfaisant. Compter ces couplages demanderait encore de prouver comment leurs multiplicités se rapportent aux mots complets. Sur le cercle de six lampes avec la clause positive aux positions \(1,3,5\), j’ai réénuméré les 64 mots. Le réglage `111` de ces trois positions a un prolongement, chacun des six réglages mixtes en a trois. Les sept réglages admissibles donnent ainsi \(1+6\times3=19\) mots. Dans CYC-0018, une traduction polynomiale préservant même la seule existence du double allumage vers des bases communes à oracles polynomiaux suffirait déjà à décider 3-SAT par le prétest exact. Les manuscrits ne donnent pas cette traduction. [Démonstration de CYC-0037](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Mémoire des réfutations, C-299](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md) · [Conclusion de CYC-0018](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0018.md)

## Portée des contrôles

La lecture ciblée de `M1.txt` et `M2.txt` a servi au relevé des hypothèses, des quantificateurs et des coûts. J’ai contrôlé la pagination des 42 et 26 pages, puis relu sur des rendus à 200 dpi les passages de M1 aux pages PDF 1, 2, 34 et 41, et de M2 aux pages PDF 2, 4, 21 et 22. La contre-lecture a porté sur le zéro exact, le coût sur les exécutions en échec et l’unité effectivement comptée. Les deux recalculs ci-dessus vérifient des instances finies. Les estimations de mélange et de volume des manuscrits n’ont pas été reproduites. Il s’agit d’une relecture par un seul lecteur, sans audit indépendant.

**Lean.** Dans l’index officiel fourni pour la révision `3344da59991ed94f9ba711217b29c1d760badfa6`, M2 figure avec la déclaration `OAI.common_bases_fpras` dans `OAI/Combinatorics/MatroidCounting/CommonBases.lean`. Aucune entrée correspondante à M1 n’y a été trouvée. L’index atteste le référencement de la formalisation de M2. Aucun journal de compilation par un tiers n’a été examiné et aucune compilation Lean n’a été reproduite localement.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages où chacun emploie ces travaux. [M1, p. 41–42](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-FPRAS-for-Common-Integer-Polymatroid-Bases-with-Binary-Capacities-October-5-2026/polymatroid-fpras.pdf#page=41) · [M2, p. 25–26](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Approximate-counting-of-common-bases-of-two-matroids-September-23-2026/main.pdf#page=25)

Les 24 travaux et leurs passages d’emploi figurent dans la [liste complète](../../../laboratoire/02_LITERATURE/bases-entieres-communes-travaux-anterieurs.md). Les étapes décisives sont reprises ici.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Anari et al., *Log-concave polynomials, I: Entropy and a deterministic approximation algorithm for counting bases of matroids* | 2021 | M2, réf. AOV21, p. 4 · Réduit une base commune à une sélection dans des paires en prenant une somme directe avec le matroïde dual. | à verser |
| Brändén et Huh, *Lorentzian polynomials* | 2020 | M2, réf. BH20, p. 5 · Signature des hessiennes et stabilité des polynômes après dérivation et substitution. <br> M1, réf. 6, p. 10 · Signature quadratique et substitutions positives, reprises directement pour les poids entiers. | à verser |
| Chen et al., *Faster FPRAS for the permanent via restricted Poincaré inequalities and coupled flows* | 2026 | M2, réf. CVY26, p. 14 · Borne la variance des moyennes de fréquences par une inégalité restreinte. | à verser |
| Schrijver, *Combinatorial Optimization: Polyhedra and Efficiency* | 2003 | M2, réf. Sch03, p. 2, 22 · Algorithme d’intersection par oracles qui calcule aussi la cardinalité maximale à la fin de la preuve. | à verser |
| Edmonds, *Submodular functions, matroids, and certain polyhedra* | 1970 | M1, réf. 13, p. 7 · Intégralité de l’intersection des polyèdres sous-modulaires, retrouvée par décroisement. | à verser |
| Grötschel et al., *Geometric algorithms and combinatorial optimization* | 1988 | M1, réf. 16, p. 5, 30 · Équivalence séparation–optimisation sur un polyèdre rationnel et mise en forme de l’entrée de l’algorithme de volume. | à verser |
| OpenAI, *An FPRAS for Cell-Bounded Contingency Tables* | 2026 | M1, réf. 20, p. 3–4, 40 · Codage par paires, corrections factorielles et couplage borné pour le comptage avec capacités binaires. | [[3 - Veille OpenAI Math/openai-math-115\|Fiche du carnet]] |
| OpenAI, *Approximate counting of common bases of two matroids* | 2026 | M1, réf. 21, p. 3, 36 · Transport entre configurations, variance des observables et redémarrage après retour aux transversales. | [[3 - Veille OpenAI Math/openai-math-114\|Fiche du carnet]] |

## Liaisons

- compare : [[3 - Veille OpenAI Math/openai-math-113|Famille 113 · Compter les couplages parfaits et borner leur entropie]] (compare les bases communes de deux matroïdes aux sous-graphes à degrés prescrits de)

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Tester une preuve avec accès à une boîte noire|Tester une preuve avec accès à une boîte noire]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-114/README.md`](../../../fiches/openai-math-114/README.md)
