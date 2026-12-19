---
aliases:
  - "Deux branches possibles séparément peuvent-elles réussir avec le même réglage ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/veille-pequalnp-a167/README.md"
---

# Deux branches possibles séparément peuvent-elles réussir avec le même réglage ?

Statut — Veille sur A-167, énoncés et preuves Lean lus, tables finies et largeurs recalculées. Appui au recollement existentiel, limite au comptage par interpolation.  
Relevé — 2026-11-28  
Mots-clés — pequalnp, A-167, circuit ET/OU, littéraux de signes opposés, largeur des conflits, permissions, accord des témoins, états partagés, deux branches, réussite conjointe, porte ET, projection existentielle, comparaison de comptes  
Concepts — recollement, decision, modele, borne, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 9)

## Questions et réponses

**Quelles valeurs faut-il garder en mémoire quand deux branches d’un circuit doivent réussir ensemble ?** Là où les deux branches sont exigées, on marque les variables qui apparaissent avec des signes opposés d’une branche à l’autre. On conserve aussi les valeurs encore nécessaires plus loin dans le circuit. Les deux branches doivent admettre des choix compatibles sur ces variables.

**Comment les marques de signes opposés et les ensembles retenus permettent-ils de compiler les requêtes de satisfaisabilité de tous les fils ?** On conserve sur chaque fil les variables de son support que marque un ET strictement en aval. À un ET, les deux tables sont consultées avec les mêmes valeurs des variables retenues ou marquées. La largeur maximale de ces tables borne le nombre de portes du circuit de permissions.

**Est-ce que savoir qu’une branche accepte suffit à choisir celle qui laisse le moins de témoins ?** Deux ensembles non vides peuvent avoir des tailles différentes. Le signal d’existence ne classe donc pas les scores utilisés pour choisir la prochaine équation du compteur.

## En mots simples

Une branche peut réussir quand un interrupteur est ouvert et une autre quand ce même interrupteur est fermé. Chacune peut alors réussir seule, même si elles ne réussissent jamais ensemble. Là où le circuit exige les deux branches, on consulte leurs tables avec les mêmes valeurs pour les choix qu’il faut encore suivre. Une fois les branches réunies, on peut oublier les choix dont la suite du circuit ne dépend plus. La réponse indique s’il existe un choix permis qui convient, même si plusieurs choix différents produisent cette réponse.

## Ce qui a débloqué

- **Familles** — local-global, construction
- **Sphère de départ** — complexité et algorithmes (satisfiabilité des fils d’un circuit sous des permissions)
- **Sphère d’accueil** — complexité et algorithmes (circuit donnant une réponse d’existence par fil)
- **Outil** — ramener les deux tables au même ensemble de variables, combiner les lignes compatibles puis éliminer les colonnes devenues inutiles — ancrage : « La preuve convertit les tables d’opérandes vers le sac commun, combine les lignes, puis oublie une variable par OU des deux valeurs. »
- **Hypothèse qui rend l’outil applicable** — le câblage est muni de sacs de variables légaux dont la largeur est bornée — ancrage : « L-lib-1480 part d’une famille légale de largeur au plus $w$. »
- **Forme d’obstacle levé** — il fallait imposer aux deux branches un même choix sur les variables qui risquaient de les rendre incompatibles — ancrage : « À un ET, les deux tables sont consultées avec les mêmes valeurs des variables retenues ou marquées. »
- **Ce que l’outil ne donne pas** — une réponse positive pour chacun de deux contrôles laisse inconnu celui qui garde le moins d’affectations.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce qu’établissent les deux lemmes

L’article A-167 du 28 novembre 2026 porte sur un circuit acyclique $D$ en ordre topologique, d’entrée $x_1,\ldots,x_k,\neg x_1,\ldots,\neg x_k,0,1$. La sortie est un fil valide. Les portes sont des ET et des OU d’au plus deux opérandes. Une entrée du nouveau circuit est la paire d’ensembles $I,O$ où 1 et 0 sont respectivement permis, avec $I\cup O=[k]$. Une affectation $X$ (ensemble des bits à 1) est autorisée si $X\subseteq I$ et $[k]\setminus X\subseteq O$. [Article et exemple](https://pequalnp.com/article#A-167) · [Version datée](https://data.pequalnp.com/data/article/A-167.cbe153b8070b.json) · [Notice publique](../../../fiches/veille-pequalnp-a167/PUBLICABLE.md)

**Largeur pour un câblage donné.** Pour chaque fil $j$, calculer par union ses supports syntaxiques positif $P_j$ et négatif $N_j$, puis $S_j=P_j\cup N_j$. Pour chaque ET à deux opérandes $a,b$, marquer $C_g=(P_a\cap N_b)\cup(N_a\cap P_b)$. Les autres marques sont vides. Une famille de sacs $B$ est légale si $B_j\subseteq S_j$ et si, pour chaque opérande $j$ d’une porte $g$, $(B_g\cup C_g)\cap S_j\subseteq B_j$. Le lemme L-lib-1479 donne la famille minimale par inclusion sur chaque fil. C’est $B_j^*=S_j\cap\bigcup_{g:j\leadsto g}C_g$, où le chemin a **au moins une arête**. La marque de la porte elle-même est ensuite incluse pour en calculer la largeur. Un budget $w$ suffit exactement si $|B_j^*|\le w$ à chaque entrée et $|B_g^*\cup C_g|\le w$ à chaque porte. On optimise ainsi les sacs pour ce câblage précis. Aucune minimisation sur les circuits équivalents n’est requise. [Énoncé du lemme de largeur](https://pequalnp.com/lemma#L-lib-1479) · [Preuve de légalité et de minimalité](https://github.com/open-goat/pequalnp-proofs/blob/4230982c2eba7c373ca29fb496bb4341e84c3e15/lean/PEqualNP/Outside/L_lib_1479.lean#L335)

**Sorties et coût.** L-lib-1480 part d’une famille légale de largeur au plus $w$. Il fournit un seul circuit ET/OU $E$ et une prise par fil $j$. Cette prise indique s’il existe un $X$ autorisé qui rende $j$ vrai sur les littéraux cohérents de $X$. La prise du fil de sortie est la sortie de $E$. Les différents OUI peuvent avoir des témoins différents. Le nombre total de portes de $E$ est au plus $13\,2^w|D|$, avec $|D|$ le nombre de portes de $D$. Pour une profondeur initiale $h$, la prise a profondeur au plus $(4w+1)h+2w$. À largeur fixée le circuit produit a donc taille linéaire en nombre de portes initiales. La déclaration Lean est existentielle et ne donne pas un temps de compilation uniforme en bits. La préparation des supports, des sacs, des tables et leur encodage demandent une analyse de temps propre. [Énoncé du lemme de compilation](https://pequalnp.com/lemma#L-lib-1480) · [Quantificateurs du théorème final](https://github.com/open-goat/pequalnp-proofs/blob/444b74260f5d7a5632628fe1c16d1c7e11e45def/lean/PEqualNP/Outside/L_lib_1480.lean#L1392)

**Pourquoi l’ET est exact.** Une ligne de la table pour un ensemble $U$ fixe l’affectation sur $U$ et demande s’il existe un prolongement autorisé qui réussit. Au moment de combiner deux fils, prendre $U=B_g\cup C_g$. Les variables de $U$ effectivement présentes dans chaque opérande ont été conservées grâce à la légalité. Une variable commune hors de $U$ ne peut opposer ses polarités entre branches. Si elle n’apparaît que positivement des deux côtés, on peut concilier les témoins en choisissant 1 si l’un d’eux l’exige. Si elle n’apparaît que négativement des deux côtés, on peut prendre 0 de même. Pour un OU, un seul témoin de branche suffit. La preuve convertit les tables d’opérandes vers le sac commun, combine les lignes, puis oublie une variable par OU des deux valeurs. Elle produit aussi une prise libérée de tous les choix fixés. [Recollement existentiel au ET](https://github.com/open-goat/pequalnp-proofs/blob/444b74260f5d7a5632628fe1c16d1c7e11e45def/lean/PEqualNP/Outside/L_lib_1480.lean#L305) · [Construction d’une porte](https://github.com/open-goat/pequalnp-proofs/blob/444b74260f5d7a5632628fe1c16d1c7e11e45def/lean/PEqualNP/Outside/L_lib_1480.lean#L941)

## Rapprochements privés avec les états partagés

**Cycle 40.** Une occurrence intérieure d’un bloc peut être quantifiée localement. Un nom non public encore présent dans le contexte conserve sa valeur dans la projection du bloc et dans le contexte. Cette garantie vaut pour chaque affectation de la frontière. A-167 explique la perte d’information quand on oublie tôt une valeur qui doit être commune. Son ensemble minimal de marques utilise la polarité et la forme ET/OU d’un circuit donné. La frontière brute du cycle 40 résulte, elle, des occurrences de noms dans le DIMACS, puis un test distinct peut établir qu’un état est inessentiel au bloc. [Énoncé du cycle 40](../../../laboratoire/01_PROBLEM/cycle-0040/spec.md) · [[1 - Fiches de fond/63-etats-partages-et-verdict-conditionnel|Fiche 63]]

Sur le chemin $y_2=y_1\oplus x_1$, avec $t=u$ et $x_2\lor x_3$, j’ai parcouru les 16 mots $u,x_1,x_2,x_3$ et les deux choix de $y_1$. J’obtiens 12 mots acceptés sans liaison, 12 avec $t=y_1$ seule, 12 avec $t=y_2$ seule et 6 avec les deux. Sur 0101, la première veut $y_1=0$, la deuxième veut $y_1=1$ pour obtenir $y_2=0$. Aucune affectation ne satisfait les deux. [Résultat du cycle et table de référence](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md)

**Cycle 44.** Une fois le mot public fixé, chaque projection décrit exactement les choix d’interface prolongeables dans un bloc. Des intérieurs disjoints permettent de réunir les témoins dès qu’une même affectation satisfait toutes les relations et que les clauses publiques sont vraies. Une projection par bloc suivie d’un test de non-vacuité indépendant ferait perdre cet accord. Si les projections sont données en 2-CNF, leur conjonction se décide par 2-SAT en temps linéaire dans leur taille, après production des relations. A-167 offre un autre moyen de traiter des permissions variables lorsqu’un circuit ET/OU signé de largeur maîtrisée est effectivement fourni ou construit. Le nombre de ports partagés ou la forme en 2-CNF ne donnent pas, à eux seuls, la largeur de ce câblage. [Preuve de recollement](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0044.md) · [[1 - Fiches de fond/64-recollement-des-blocs-et-decision-par-parite|Fiche 64]]

## Où l’application change de modèle dans le cycle 57

**Étape testée.** Pour une feuille raréfiée et une ligne de contrôle candidate $h$, le choix déterministe compare les nombres $N(A;h)$ d’affectations annulant le système de contrôles du vecteur des clauses violées. Le relèvement des indicatrices, leur produit tronqué et l’interpolation servent à récupérer un compte ou un résidu. Un circuit sur rails signés peut représenter le prédicat booléen « cette affectation passe les contrôles ». Même muni de sacs légaux, A-167 renverrait pour sa sortie le bit $[N(A;h)>0]$. Comparer les comptes candidats ou déterminer leur résidu requiert davantage. Illustration sur le petit cœur du cycle avec la matrice vide et deux contrôles sélectionnant respectivement la première et la deuxième clause. Parmi les huit affectations, la première laisse 4 survivants et la deuxième 6. Le bit de non-vacuité donne deux OUI. C’est un essai ciblé de l’interface des scores, sans prétendre reproduire le préfixe de contrôles déterministes du grand algorithme. [Étape ciblée dans la spécification](../../../laboratoire/01_PROBLEM/cycle-0057/spec.md) · [Détail du compteur](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0057.md) · [Petit cœur énuméré](../../../laboratoire/07_EXPERIMENTS/CYC-0057/unique.cnf)

**Étape booléenne réellement compatible.** Pour décider directement si une CNF admet une solution, former le OU binaire des littéraux de chaque clause puis le ET binaire des clauses. Autoriser les deux valeurs de chaque variable. La prise de sortie répond bien à cette question. J’ai mesuré $w$ sur trois circuits précis, en gardant les ordres DIMACS, en associant les opérations à gauche à l’intérieur des clauses et entre les clauses, sans simplification, avec une entrée par littéral. J’ai calculé les sacs par propagation inverse, puis retrouvé les mêmes largeurs par la formule des descendants stricts. Le compte de référence vient d’une énumération de toutes les affectations.

| Fichier | Variables | Portes de $D$ | $w$ minimal de ce câblage | Plafond sur les portes de $E$ | Nombre de modèles et verdict |
|---|---:|---:|---:|---:|---|
| [Cœur unique](../../../laboratoire/07_EXPERIMENTS/CYC-0057/unique.cnf) | 3 | 5 | 1 | 130 | 1, OUI |
| [Triplets, cas vide](../../../laboratoire/07_EXPERIMENTS/CYC-0057/triplets-zero.cnf) | 15 | 53 | 4 | 11 024 | 0, NON |
| [Triplets, cas multiple](../../../laboratoire/07_EXPERIMENTS/CYC-0057/triplets-multiple.cnf) | 15 | 53 | 4 | 11 024 | 1 024, OUI |

Les plafonds du tableau sont des évaluations de la borne théorique. Cette voie décide l’existence directement sur le circuit brut. Pour conclure à un gain sur la décision générale, il faudrait produire pour toutes les instances visées un câblage de taille et de largeur suffisamment petites, et borner son coût total de production et d’évaluation. Les trois essais n’établissent aucune telle borne et ne modifient pas le bilan du cycle 57. [Rapport du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0057.md) · [[1 - Fiches de fond/66-precision-decision-compteur-de-zeros|Fiche 66]]

## Vérifications

J’ai lu l’article, les deux déclarations formelles, la preuve de minimalité de L-lib-1479 et les étapes de L-lib-1480 sur la monotonie par polarité, la fusion des témoins, la conversion et l’élimination de colonnes, le traitement d’une porte et l’assemblage final. Les SHA-256 des fichiers Lean aux révisions citées coïncident avec les reçus publics. Les trois permissions du panneau à un interrupteur ont été énumérées, ainsi que les mots et affectations indiqués ci-dessus. Je n’ai pas recompilé ces preuves ni construit ou chronométré le circuit $E$. Le dépôt de preuve indique Lean 4.36.0 ; le binaire présent dans ce projet est en version 4.24.0. [Reçu de L-lib-1479](https://data.pequalnp.com/data/lemma/L-lib-1479.f516a47b0daa.json) · [Reçu de L-lib-1480](https://data.pequalnp.com/data/lemma/L-lib-1480.cd75c902533e.json) · [Chaîne Lean déclarée](https://github.com/open-goat/pequalnp-proofs/blob/444b74260f5d7a5632628fe1c16d1c7e11e45def/lean/lean-toolchain)

## Autres questions

**Chaque branche accepte mon entrée lorsqu’on la teste seule. Comment savoir si leurs réponses peuvent être réalisées ensemble ?** Reprendre les choix laissés libres dans les deux essais et imposer une seule valeur aux choix susceptibles de s’opposer. Si aucune ligne compatible des deux tables ne survit, la réunion échoue. Sur le chemin étudié ici, le mot 0101 passe chacune des deux liaisons séparément et échoue dès qu’on les exige ensemble.

## Liaisons

- éprouve : [[1 - Fiches de fond/66-precision-decision-compteur-de-zeros|Combien de bits du compteur faut-il pour décider si une fibre est vide ?]] (éprouve le bit d'existence de A-167 sur l'étape de choix du cycle 57 : deux contrôles laissant 4 et 6 survivants reçoivent tous deux OUI, de sorte que ce bit ne classe pas les comptes que compare)
- compare : [[1 - Fiches de fond/63-etats-partages-et-verdict-conditionnel|Quels états partagés faut-il conserver dans une relation de remplacement ?]] (rapproche les marques de signes opposés, seules variables partagées à consulter avec une même valeur à une porte ET, de l'exigence d'un témoin commun pour les états partagés, sous l'hypothèse d'un circuit signé que ne fournit pas)

## Liens Obsidian

- Concept : [[Concepts/Décider la compatibilité de plusieurs relations sur des états partagés|Décider la compatibilité de plusieurs relations sur des états partagés]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/veille-pequalnp-a167/README.md`](../../../fiches/veille-pequalnp-a167/README.md)
