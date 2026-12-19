# Antériorité externe · corbeau des recouvrements (X031 DPLL, X030 programme de branchement)

Statut — Contrôle d'antériorité externe selon l'[amendement du 4 décembre 2026](../../memoire/evaluation/2026-12-03-corbeaux/amendement-2026-12-04-anteriorite.md). Bibliothécaire Claude neuf, distinct du rédacteur, du trieur, du juge et du relecteur. Il n'a reçu ni les autres paires ni les verdicts des autres bras.  
Relevé — 2026-12-04  
Blocage — [Un certificat qui ne regarde que quelques règles à la fois](../../fiches/2026-11-29-blocage-certificat-qui-paie-les-recouvrements.md) (blocage 5)  
Mots-clés — DPLL, arbre de décision, partition en sous-cubes, formules « hitting », Iwama, inclusion-exclusion, Nullstellensatz, Sherali–Adams, jonte conique, viol_C, programme de branchement

## Questions et réponses

**Est-il publié qu'un arbre DPLL donne un certificat d'absence de solution par une partition disjointe des affectations, vérifiée en additionnant des effectifs sans correction ?** Oui. Filmus, Hirsch, Riazanov, Smal et Vinyals (Filmus 2024) en font un système de preuve, « Hitting ». Une réfutation y est une formule dont les ensembles d'affectations falsifiantes sont des sous-cubes disjoints. On la vérifie en comptant, comme le remarquait déjà Iwama 1989. Leur théorème 4.7 tire cette partition d'un arbre de décision, donc d'un calcul DPLL. Le corbeau X031 est **publié**.

**Le « reste » du juge est-il connu, c'est-à-dire obtenir la partition à partir des seuls comptes de violations conjointes d'ordre fixé, à un coût qui ne dépend pas du nombre de règles enfreintes ensemble ?** Aucune source ne le donne. La littérature va plutôt dans l'autre sens. Pour des ensembles quelconques, les comptes d'ordre K ne fixent pas la taille de la réunion (Linial 1990). Quand une affectation peut enfreindre jusqu'à k règles, la vérification publiée par inclusion-exclusion demande l'ordre k (Filmus 2024, théorème 3.10). Pour la version exacte du certificat, les bornes inférieures de degré connues sur les 3-CNF aléatoires interdisent un ordre fixé (inférence, voir plus bas). Pour la version approchée (Q_d < 1) sur la famille du cercle, rien n'a été trouvé.

**Et le programme de branchement (X030) ?** L'inégalité de taille est publiée (Krajíček 2019, remarque après le théorème 5.3.1). Aucune source ne l'emploie comme certificat de comptage. Les chemins d'un programme général partitionnent bien les affectations, mais rien ne donne les effectifs des sorties. L'étiquette est **voisin**.

## Ce que le carnet savait déjà

Index par le sens : manifeste du 4 décembre 2026 à 00 h 54, `memoire/par-sens.md` du 4 décembre à 00 h 31. Les fiches écrites ensuite le 4 décembre ne sont peut-être pas indexées.

Recherche par les mots (`python3 -B memoire.py mots`) :

| Requête | Rendu utile |
|---|---|
| « arbre de décision certificat degré » | Rien sur le sujet (khanukov-p-np2, familles 315, 229, 271). |
| « DPLL résolution arborescente » | Aucune fiche avec tous les mots. Plus proches : fiche 32 (arbre des clauses), [résolution, taille par la largeur](../../fiches/2026-12-03-resolution-taille-par-la-largeur-en-resolution.md), la fiche des corbeaux du 4 décembre. |
| « Nullstellensatz degré » | [Méthode polynomiale](../../fiches/2026-11-29-methode-polynomiale.md) ; famille 201. |
| « Sherali-Adams » | Seulement l'état de l'art des problèmes à promesse booléens. |
| « somme de carrés degré » | [Le degré du certificat croît avec le cercle](../../fiches/2026-11-29-le-degre-du-certificat-croit-avec-le-cercle.md), famille 095 (matrices de Gram), parité hors de AC0[p]. |
| « programme de branchement » | Fiche des corbeaux, solveur par quotas et branchements, fiches 28, 39, 12. |

Recherche par le sens (`mots_sens.py -k 10`), quatre questions :

1. « Un arbre de décision ou DPLL fournit-il une partition des affectations en sous-cubes disjoints qui certifie l'insatisfiabilité ? » : en tête, [fiche 68, sparsification par partition ou recouvrement](../../fiches/68-sparsification-partition-et-recouvrement.md), puis les familles 244, 171 et 376, la fiche du blocage, les fiches 26, 32 et 19.
2. « Quel lien entre le degré d'un certificat somme de carrés ou Nullstellensatz et la taille d'un arbre de résolution ? » : méthode polynomiale, fiche du degré, fiche 32, fiche du blocage, fiches 23 et 26, familles 090 et 096.
3. « Le degré du certificat quadratique croît-il avec le nombre de règles violées simultanément ? » : fiche du degré, fiche du blocage, fiche 42, familles 277, 107, 221, 351, 090, 127, glace ternaire.
4. « Borne inférieure de degré Sherali-Adams Positivstellensatz pour formules aléatoires » : fiches 08 et 06, magnification, familles 230, 223, 176, 260, 002, 143.

Lues en entier : la fiche du blocage, la [fiche du degré](../../fiches/2026-11-29-le-degre-du-certificat-croit-avec-le-cercle.md) et la fiche 68. La fiche des corbeaux du 4 décembre n'a pas été ouverte : elle porte les verdicts des autres bras, que l'amendement me tient à l'écart.

Ce que le carnet savait : son critère (Q_d ≥ 1 quand chaque partie non vide de d + 1 règles est enfreinte exactement par assez d'affectations) et la croissance mesurée du degré. Il cite aussi Linial 1990 et Kahn 1996 pour l'inclusion-exclusion approchée, résumés seulement, ainsi que Gallot et Kounias pour le degré 1. La fiche 68 compare partition et recouvrement dans la sparsification, ce qui n'est pas un certificat de comptage. Le carnet ne contient ni les formules « hitting », ni Iwama, ni la caractérisation de Sherali–Adams par viol_C. Il ne relie pas non plus DPLL à un certificat de comptage.

## Bibliothèque du projet

- **Krajíček 2019**, `bibliotheque/.extraits/krajicek-2019/pages/`. L'index p0112 correspond à la page imprimée 95.
  - p0112–p0113 (impr. 95–96), section 5.2 : la construction DPLL et le lemme 5.2.1, qui fait correspondre les arbres DPLL et les réfutations R*.
  - p0114 (impr. 97) : la taille minimale d'un arbre de décision pour Search(C) égale celle d'une réfutation R*.
  - p0114–p0115 (impr. 97–98) : le théorème 5.3.1 (k = s pour la résolution régulière et les programmes à lecture unique) et la remarque « s ≤ k does hold without the restriction ».
  - p0135–p0136 (impr. 118–119), lemme 6.2.1 : une réfutation par résolution se traduit en PC de degré au plus 2w, et une réfutation arborescente de hauteur h en PC arborescent de hauteur au plus 2h.
  - p0138 (impr. 121), lemme 6.2.4 (ii) : un PC arborescent de hauteur h, dont les multiplicateurs sont de degré au plus d, donne un Nullstellensatz de degré d·h + d_F.
  - p0354 (impr. 337), lemme 16.1.1 : les designs de degré t minorent le degré NS.
  - p0364 (impr. 347), théorème 16.3.3 (Grigoriev) : degré Positivstellensatz Ω(n) pour Tseitin et les systèmes linéaires.
  - p0149 : les degrés de Sherali–Adams et de Lasserre sont les degrés minimaux d'un Positivstellensatz sans ou avec les inégalités Q² ≥ 0.
- **Fleming 2019** (Fleming, Kothari, Pitassi), `fleming-2019/pages/` :
  - p0010 : un arbre DPLL est une réfutation par résolution arborescente.
  - p0045 (impr. 43), proposition 2.34 : une résolution de largeur w se traduit en Sherali–Adams de degré O(w).
  - p0046, proposition 2.36 : Sherali–Adams avec variables jumelles, de taille O(ws).
- Recherche plein texte sur toute la bibliothèque (« inclusion-exclusion », « Bonferroni », « Linial », « hitting », « Iwama », « subcube partition ») : rien sur un certificat de comptage par sous-cubes. Jukna 2012 ne cite Linial que pour l'influence. Linial–Nisan n'est pas dans la bibliothèque.

## Requêtes externes et rendu

Aucune donnée du projet n'a été envoyée. Les requêtes reprennent les mots du juge, puis les miens :

| Requête | Rendu |
|---|---|
| Nullstellensatz degree simulates tree-like resolution decision tree depth | Pas d'énoncé direct. Sur les formules de pavage, le degré NS égale la profondeur des arbres de recherche (de Rezende 2021 et travaux voisins). Un arbre de parité de profondeur d donne un NS de degré au plus d sur F₂. |
| Linial Nisan approximate inclusion-exclusion | Linial 1990 (lu : résumé, page HUJI), Kahn 1996, Sherstov 2009, Klein 2008 (résumé seul). |
| Iwama 1989 CNF satisfiability test by counting hitting formulas | Iwama 1989, Peitl–Szeider (arXiv:2206.15225), **Filmus 2024 (arXiv:2302.06241)**, Lozinskii 1992. |
| « Proving Unsatisfiability with Hitting Formulas » | Publication : ITCS 2024, LIPIcs 287, 48:1–48:20. Version HTML arXiv v2 lue : sections 1.1.2, 2.1–2.3, 3.2 et 4.1, références. |
| Bonferroni, Gallot–Kounias, LP de Prékopa, moments binomiaux | Prékopa 1988, Boros 1989 (Boros et Prékopa), Yang 2014 (Yang, Alajaji, Takahara ; arXiv:1401.5543), Kuai 2000 (Kuai, Alajaji, Takahara). Ce sont des bornes sur la réunion à partir des sommes S_k, pas des certificats exacts. |
| Buresh-Oppenheim, Clegg, Impagliazzo, Pitassi, homogénéisation | Computational Complexity 11 (2002). Rien sur la simulation de R* trouvé dans les résumés. |
| Sherali-Adams, tree-like, conical junta, falsified clause search | **Fleming 2022** (résumé ECCC 2022/003 lu), Filmus 2023 (Filmus, Mahajan, Sood, Vinyals ; arXiv:2005.11589, résumé lu), de Rezende 2021 (STOC 2021). |

Incident : la page ECCC TR20-064 de de Rezende 2021 a renvoyé un PDF, que l'outil a enregistré de lui-même dans le dossier `tool-results` de la session. Je ne l'ai pas ouvert, et rien n'en est tiré ici.

### Ce que disent les sources lues

- **Filmus 2024**
  - Déf. 2.1 et 2.3 : une formule « hitting » a toutes ses paires de clauses en conflit. Une réfutation « Hitting » est une formule hitting insatisfiable dont chaque clause affaiblit une clause de la formule réfutée.
  - § 2.2 : une telle réfutation se vérifie en temps polynomial, en comptant les affectations falsifiantes, « as implicitly noticed by Iwama ». Le nombre de solutions vaut 2^n − Σ 2^(n−|H_i|).
  - § 1.1.2 et th. 4.7 : Hitting p-simule la résolution arborescente. On convertit la réfutation en arbre de décision, puis « the assignments in the leaves provide a disjoint partition of the Boolean cube ».
  - § 4.1 : « every hitting formula defines a subcube partition ».
  - Th. 4.2 : une réfutation Hitting de taille m donne une réfutation R* de taille 2^(O(log³ m)).
  - Th. 4.14 : la séparation n'est que quasi polynomiale.
  - Déf. 2.8 et th. 3.10, **Hitting[k]** : chaque affectation falsifiante enfreint au plus k clauses (d'après Kullmann 2011). La vérification passe par l'identité d'inclusion-exclusion, dont les termes de plus de k clauses sont nuls.
  - Prop. 4.4 : Hitting simule Hitting[k] avec une perte n^(O(k² log² m)), pour k au plus polylogarithmique.
  - § 1.1.2 : « Hitting is simulated by NS with respect to width vs degree ». Aucune démonstration n'est donnée dans le texte lu.
- **Iwama 1989** : test de satisfiabilité par comptage des affectations falsifiantes, par inclusion-exclusion, et classe des formules hitting. Connu par Filmus 2024, non lu.
- **Fleming 2022** : il existe une réfutation Sherali–Adams de degré d si et seulement si viol_C(x) − ε est une jonte conique de degré d pour un ε > 0. Ici viol_C(x) compte les clauses falsifiées par x, c'est-à-dire la somme des X_i du carnet. Pour des formules qui ont des preuves par résolution courtes et étroites, représenter viol_C − 1 demande un degré Ω(n). Le degré se compte en variables. Source : résumé ECCC.
- **Linial 1990** : connaître les intersections d'au plus K ensembles parmi n ne fixe la réunion qu'à un facteur Θ(n/K²) près quand K ≤ O(√n). Source : résumé.

## Étiquettes

### X031 · DPLL : **publié**

- **Référence** : Filmus 2024, *Proving Unsatisfiability with Hitting Formulas*, ITCS 2024, LIPIcs 287, 48:1–48:20 (doi:10.4230/LIPIcs.ITCS.2024.48), arXiv:2302.06241.
  - Th. 4.7 et § 1.1.2 : de l'arbre de décision à la partition disjointe du cube.
  - § 2.2 : vérification par comptage, sans inclusion-exclusion, d'après Iwama 1989.
  - Lu dans la version HTML arXiv v2, sans pagination.
- **Côté outil** : Krajíček 2019, lemme 5.2.1 (impr. p. 96) et énoncé sur Search(C) (impr. p. 97), lus sur les pages p0113–p0114.
- **Ce qui est publié** : un certificat d'absence de solution fait d'une partition des affectations en sous-cubes disjoints, chacun enfreignant une règle. Ses effectifs 2^(n−r) s'additionnent sans correction. Il existe pour toute formule insatisfiable, et sa taille ne dépend pas du nombre de règles enfreintes ensemble. C'est l'exemple même que donne le manque.
- **Ce qui ne l'est pas** : le reste du juge. Les effectifs viennent des littéraux fixés le long de chaque chemin, pas des comptes de violations conjointes des règles d'origine. Le juge l'a noté.
- **Taille** `[Inférence]` : sur les 3-CNF aléatoires, la résolution exige une taille exponentielle (Chvátal 1988). Par le th. 4.2 de Filmus 2024, une réfutation Hitting de taille m en donne une R* de taille 2^(O(log³ m)), donc m ≥ 2^(Ω(n^(1/3))). Ce certificat a un coût indépendant des recouvrements, mais il n'est pas petit.

### X030 · programme de branchement : **voisin**

- **Référence** : Krajíček 2019, th. 5.3.1 et remarque « s ≤ k does hold without the restriction to regular and read-once (as the proof shows) », impr. p. 97–98 (p0114–p0115). L'inégalité est publiée. La correspondance avec la résolution régulière vient de Krajíček 2019 et de ses sources.
- **Écart** : aucune source trouvée n'emploie un programme de branchement comme certificat de comptage.
  - Dans un programme général, les chemins cohérents partitionnent le cube, mais ils peuvent être exponentiellement nombreux.
  - `[Inférence]` Compter les entrées qui atteignent une sortie d'un programme général de taille polynomiale est #P-difficile, car un tel programme peut évaluer une CNF clause par clause en relisant les variables.
  - Dans le cas à lecture unique (régulier), le programme se vérifie directement, sans comptage.
  - Le plus proche publié reste Filmus 2024 (arbres et formules hitting) et Hitting[k].
- **Ce qui reste à faire** : la traduction du juge, c'est-à-dire obtenir les effectifs des sorties à partir des comptes conjoints.

B_neuf pour ce blocage : 1 (X030 est voisin).

## Le « reste » : possible ou impossible ?

Rien de publié ne l'établit. Quatre éléments en délimitent la portée.

1. **La dépendance à k est publiée, pas sa suppression.** Quand chaque affectation enfreint au plus k règles, l'identité d'inclusion-exclusion s'arrête à l'ordre k (Filmus 2024, th. 3.10). C'est exactement le certificat du carnet au degré k, avec Q_k = 0. Pour passer de là à une partition (prop. 4.4), il faut un facteur n^(O(k² log² m)), qui croît encore avec k.
2. **Pour des ensembles quelconques, c'est impossible.** Les comptes d'ordre K ne fixent pas la réunion (Linial 1990 ; Kahn 1996 pour l'erreur optimale).
   - `[Inférence]` On peut modifier les effectifs « exactement R » sur un groupe T de K + 1 ensembles par ±t·(−1)^|R|, en gardant tous les effectifs positifs. Tous les comptes d'ordre au plus K restent les mêmes, alors que le nombre de points hors de la réunion change.
   - Deux systèmes d'ensembles abstraits peuvent donc avoir les mêmes comptes, l'un couvrant tout et l'autre non. C'est la forme duale du critère du carnet. Pour des formules du cercle, savoir si une telle paire est réalisable n'a **pas été trouvé**.
3. **La version exacte est bornée inférieurement sur les 3-CNF aléatoires.** `[Inférence]`
   - Une identité 1 = Σ c_S ∏_{i∈S} X_i, avec |S| ≤ d, est une réfutation Nullstellensatz de degré au plus 3d, car chaque X_i est un produit de trois littéraux.
   - Or le degré PC, donc NS, des 3-CNF aléatoires à Δn clauses est Ω(n) (Ben-Sasson et Impagliazzo 2010 ; notice de mémoire, à contrôler). L'ordre exact d croît donc au moins linéairement.
   - Le transfert à la famille du cercle n'est pas établi : ajouter les contraintes « jamais toutes égales » peut faciliter la réfutation.
   - Les degrés Positivstellensatz ou SOS Ω(n) (Grigoriev 2001 ; Schoenebeck 2008) vont dans le même sens pour d'autres systèmes.
4. **Pour la version approchée (Q_d < 1), il n'y a pas de traduction directe.**
   - Q_d < 1 force g ∈ (0, 2) partout. C'est un certificat sémantique, pas une réfutation NS, SA ou SOS de degré borné.
   - `[Inférence]` Q_d se calcule à partir des comptes d'ordre au plus 2d, la matrice de Gram ayant pour entrées ⟨∏_S X, ∏_T X⟩ = |V_{S∪T}|.
   - Le plus proche publié est Fleming 2022. Le degré Sherali–Adams s'y lit sur viol_C = Σ X_i, et viol_C − 1 peut exiger un degré Ω(n) même quand la résolution est facile. Le degré y est compté en variables, et la représentation y est à coefficients positifs, ce qui n'est pas le cas du certificat du carnet.
   - Aucune borne inférieure publiée sur Q_d lui-même n'a été trouvée. Le critère du carnet reste la seule pièce.

**Bilan.** Le reste n'est connu ni comme possible ni comme impossible pour la famille du cercle. Il est impossible pour des ensembles abstraits, et pour la version exacte sur les 3-CNF aléatoires (par inférence). Toute partition publiée lit les variables le long des chemins, jamais les seuls comptes de règles.

## Références

- **Krajíček 2019** — Jan Krajíček, *Proof Complexity*, Cambridge UP (2019). Lemme 5.2.1, th. 5.3.1, lemmes 6.2.1, 6.2.4 et 16.1.1, th. 16.3.3.
- **Fleming 2019** — Noah Fleming, Pravesh Kothari, Toniann Pitassi, *Semialgebraic Proofs and Efficient Algorithm Design*, Foundations and Trends in TCS 14, 2019. Prop. 2.34 et 2.36.
- **Filmus 2024** — Yuval Filmus, Edward A. Hirsch, Artur Riazanov, Alexander Smal, Marc Vinyals, *Proving Unsatisfiability with Hitting Formulas*, ITCS 2024, LIPIcs 287, 48:1–48:20 (doi:10.4230/LIPIcs.ITCS.2024.48), arXiv:2302.06241.
- **Iwama 1989** — Kazuo Iwama, *CNF-satisfiability test by counting and polynomial average time*, SIAM J. Comput. 18(2), 385–391, 1989 (doi:10.1137/0218026).
- **Kullmann 2011** — Oliver Kullmann, *Constraint satisfaction problems in clausal form II: minimal unsatisfiability and conflict structure*, Fundamenta Informaticae 109(1), 83–119, 2011 (doi:10.3233/FI-2011-429).
- **Peitl 2023** — Tomáš Peitl, Stefan Szeider, *Are hitting formulas hard for resolution?*, Discrete Applied Mathematics, 2023, arXiv:2206.15225.
- **Fleming 2022** — Noah Fleming, Stefan Grosser, Mika Göös, Robert Robere, *On Semi-Algebraic Proofs and Algorithms*, ITCS 2022, LIPIcs 215, 69:1–69:25 (doi:10.4230/LIPIcs.ITCS.2022.69).
- **Filmus 2023** — Yuval Filmus, Meena Mahajan, Gaurav Sood, Marc Vinyals, *MaxSAT Resolution and Subcube Sums*, ACM Trans. Comput. Logic 24(1), art. 8, 2023, arXiv:2005.11589.
- **Linial 1990** — Nathan Linial, Noam Nisan, *Approximate inclusion-exclusion*, Combinatorica 10(4), 349–365, 1990 (doi:10.1007/BF02128670).
- **Kahn 1996** — Jeff Kahn, Nathan Linial, Alex Samorodnitsky, *Inclusion-exclusion: exact and approximate*, Combinatorica 16, 1996 (doi:10.1007/BF01271266).
- **Klein 2008** — Andreas Klein, Klaus Metsch, *On approximate inclusion-exclusion*, Innov. Incidence Geom. 6–7, 249–270, 2008 (doi:10.2140/iig.2008.6.249).
- **Prékopa 1988** — András Prékopa, *Boole–Bonferroni inequalities and linear programming*, Operations Research 36(1), 1988 (notice de mémoire).
- **Chvátal 1988** — Vašek Chvátal, Endre Szemerédi, *Many hard examples for resolution*, J. ACM 35, 1988.
- **Ben-Sasson et Impagliazzo 2010** — Eli Ben-Sasson, Russell Impagliazzo, *Random CNF's are hard for the polynomial calculus*, Computational Complexity 19(4), 2010 (notice de mémoire, à contrôler).
- **Lozinskii 1992** — Eliezer L. Lozinskii, *Counting propositional models*, Information Processing Letters 41(6), 1992 (notice de mémoire).
- **Boros 1989** — Endre Boros, András Prékopa, *Closed form two-sided bounds for probabilities that at least r and exactly r out of n events occur*, Math. Oper. Res. 14(2), 1989 (notice de mémoire).
- **Kuai 2000** — Hongsheng Kuai, Fady Alajaji, Glen Takahara, *A lower bound on the probability of a finite union of events*, Discrete Mathematics 215, 2000 (notice de mémoire).
- **Yang 2014** — Jun Yang, Fady Alajaji, Glen Takahara, *Lower bounds on the probability of a finite union of events*, arXiv:1401.5543 (2014).
- **Sherstov 2009** — Alexander A. Sherstov, *Approximate inclusion-exclusion for arbitrary symmetric functions*, Computational Complexity 18, 2009 ; ECCC TR07-116 (notice de mémoire).
- **de Rezende 2021** — Susanna F. de Rezende, Mika Göös, Jakob Nordström, Toniann Pitassi, Robert Robere, Dmitry Sokolov, *Automating algebraic proof systems is NP-hard*, STOC 2021, 209–222 ; ECCC TR20-064.
- **Grigoriev 2001** ; **Schoenebeck 2008** — déjà dans la bibliographie maîtresse.
