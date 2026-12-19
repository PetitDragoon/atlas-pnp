---
aliases:
  - "Famille 124 · Ordonner des tâches sur trois machines identiques"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-124/README.md"
---

# Famille 124 · Ordonner des tâches sur trois machines identiques

Statut — Prépublication. Appui local à la projection des triplets positifs de CYC-0008.  
Relevé — 2026-11-28  
Mots-clés — ordonnancement, contraintes de précédence, intervalles, seuils de rang, triplets positifs  
Concepts — decision, borne, compression, restriction, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 27)

## Questions et réponses

**Comment savoir si trois machines peuvent finir à temps des tâches de même durée dont certaines doivent attendre les autres ?** On complète les créneaux libres par des tâches isolées, puis on recherche des intervalles de créneaux compatibles. Tout planning réalisable se laisse réordonner de façon à donner une description courte de ces intervalles. On peut ainsi construire un planning qui respecte le délai.

**Quel problème d’ordonnancement traite la famille des trois machines identiques ?** Les tâches sont unitaires, les précédences données par un DAG explicite et l’échéance entière est fixée. Le décideur fournit un planning lorsqu’il en existe un.

**Pourquoi la projection d’un intervalle lexicographique de triplets positifs reste-t-elle un intervalle dans l’ordre induit ?** On retire les triplets dont les noms ne survivent pas au bord parent. L’ordre relatif des survivants est conservé, ce qui permet d’en rechercher les deux extrémités.

## En mots simples

Trois machines se partagent des tâches de même durée. Une machine libre peut devoir attendre si les tâches restantes dépendent de travaux inachevés. On découpe un planning possible en intervalles dont les tâches peuvent être décrites par un nombre borné de conditions. Le calcul essaie ces descriptions et assemble celles qui respectent les précédences.

## Ce qui a débloqué

- **Familles** — décomposition, construction
- **Sphère de départ** — optimisation
- **Transformation** — Décrire les intervalles d’un planning plein par des tests de précédence et de rang, puis recoller les descriptions compatibles.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — L’énumération des descriptions courtes permet de recoller des intervalles sans connaître le planning qui prouve leur existence. — ancrage : « Elle énumère ces descriptions et recolle les intervalles compatibles, sans avoir à trouver le planning normalisé utilisé dans la preuve d’existence. »
- **Hypothèse qui rend l’outil applicable** — Les tâches durent une unité de temps, et le graphe de précédence et l’échéance entière sont fournis. — ancrage : « Les tâches sont unitaires, les précédences données par un DAG explicite et l’échéance entière est fixée. »
- **Forme d’obstacle levé** — Il fallait décrire les sous-problèmes par un nombre borné de conditions, même lorsque la liste de tâches grandit. — ancrage : « La preuve montre que **tout planning plein réalisable** admet, après des réordonnancements internes, une décomposition où moins de 500 feuilles de formule suffisent à décrire chaque ensemble de tâches et chaque coupure relative. »
- **Ce que l’outil ne donne pas** — Pour les clauses, restreindre les triplets d’un enfant à son domaine ne réalise qu’une partie de la fusion.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

M1, unique manuscrit de la famille, traite de tâches qui durent toutes une unité de temps. Trois machines identiques peuvent travailler en parallèle. Certaines tâches doivent être terminées avant que d’autres commencent. Pour tout graphe orienté acyclique **donné explicitement** sur $n ≥ 1$ tâches et toute échéance entière $1 ≤ T ≤ n$, le théorème 1.1 donne un algorithme déterministe uniforme. Il décide exactement si toutes les tâches peuvent finir à temps et fournit un planning si la réponse est positive. Il construit aussi un planning de durée minimale. Les tâches sont sans interruption, sans date de disponibilité ni délai de communication. La borne est $O((L+2)^{150020})$ étapes sur une machine de Turing déterministe à plusieurs rubans, où $L$ est la longueur binaire totale de l’entrée. Cet exposant est une borne de preuve. [M1, p. 1–2, théorème 1.1, et p. 20–21, §9] · [Prépublication d’OpenAI du 24 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-polynomial-time-algorithm-for-three-machine-unit-job-scheduling-September-24-2026/paper.pdf)

Si $n > 3T$, le délai est impossible. Sinon, $3T-n$ tâches isolées remplissent les places libres. On cherche alors une suite de créneaux de trois tâches incomparables. L’algorithme essaie des descriptions d’intervalles construites avec des tests de précédence, d’appartenance à un triplet ou de rang dans un ordre fixé. La preuve montre que **tout planning plein réalisable** admet, après des réordonnancements internes, une décomposition où moins de 500 feuilles de formule suffisent à décrire chaque ensemble de tâches et chaque coupure relative. La recherche autorise 10 000 feuilles. Elle énumère ces descriptions et recolle les intervalles compatibles, sans avoir à trouver le planning normalisé utilisé dans la preuve d’existence. [M1, p. 3–6, lemmes 2.1–2.3, proposition 3.1 et théorème 3.4]

Dans un même ordre, restreindre plusieurs fois une entrée par un rang minimal revient à conserver le plus grand des seuils. Lorsqu’une formule prolonge une coupure locale, son sens n’est garanti que sur le domaine où l’accord a été prouvé. Le manuscrit relocalise donc les tâches dans ce domaine avant d’appliquer le test. La borne sur le nombre de conditions conservées demande un autre argument propre à l’ordonnancement. Les ensembles ajoutés et encore présents sont disjoints sur le parent et fermés par passage aux successeurs. Chacun contient une tâche du créneau terminal, distincte de celle des autres ensembles. Sa capacité de trois borne donc leur nombre à trois, auxquels s’ajoutent au plus deux ensembles initiaux. [M1, p. 11–13, lemme 6.1, §6.3 et lemme 6.4, p. 17, proposition 7.3, et p. 18–19, équations (8.1)–(8.5)]

## L’étape du laboratoire

Dans CYC-0008, chaque triplet représente une **clause positive** sur trois variables distinctes. Les variables qui quittent le bord peuvent être fixées à un, ce qui satisfait toutes les clauses qui les contiennent. Il suffit donc de garder les triplets entièrement visibles. Sur l’arbre choisi pour la famille complète des triplets, le cycle démontre que ceux qui restent occupent au plus une plage dans l’ordre lexicographique des triplets **du bord considéré**. Sur un autre arbre, quatre variables suffisent déjà pour qu’il faille deux plages. [Rapport de CYC-0008](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0008.md) · [Preuve de la restriction et témoin à deux plages](../../../laboratoire/07_EXPERIMENTS/CYC-0008/intervalles.md)

## Transfert et épreuve

L’opération commune consiste à restreindre un intervalle dans un ordre fixé. Pour un bord enfant $C$, soient $a, b$ les deux triplets extrêmes exprimés avec les **noms des variables**, et $P$ le bord parent. Parmi les triplets de $C ∩ P$, on garde ceux qui vérifient $a ≤ t ≤ b$ dans l’ordre lexicographique. Ils sont consécutifs dans cet ordre induit, car retirer des éléments d’une liste ordonnée conserve l’ordre des survivants. On peut y chercher la première et la dernière position admissibles. Ce calcul explique l’étape de projection d’un enfant. Pour recomposer la fusion, il reste à réunir ce résultat avec celui de l’autre enfant dans les coordonnées du parent.

**Pourquoi garder le domaine de validité ?** Avec $C = \{1,2,4,5\}$, la plage de 124 à 145 représente 124, 125 et 145 (124 désigne la clause sur 1, 2 et 4). Dans $P = \{1,2,3,4,5\}$, les mêmes seuils admettent aussi 134 et 135. Avec les seuls bits 2 et 5 à un, les trois clauses de départ sont satisfaites, mais 134 est fausse. L’exigence $t ⊆ C ∩ P$ empêche donc un faux rejet concret. Ce calcul transpose la précaution de domaine de M1. La preuve qu’une seule plage suffit sur tout l’arbre retenu reste celle du cycle 8.

**Contrôles effectués.** Sur six variables, les 20 triplets donnent 210 intervalles non vides. Pour chacun des 64 sous-ensembles de variables, deux recherches dichotomiques dans la liste triée des triplets visibles ont retrouvé le résultat du filtrage direct des clauses. Les 13 440 comparaisons concordent, dont 8 390 projections vides. Le prototype du laboratoire a aussi été rejoué à huit variables sur deux présentations, ainsi que sur son arbre dispersé à quatre variables. Chacune des deux premières exécutions a compté 111 nœuds, 105 supports à une plage et 213 clauses décodées aux fusions. La contre-lecture a porté sur la différence entre domaine enfant et domaine parent, entre bornes strictes et larges, et sur le rôle des trois machines. Les pages PDF 2, 13 et 18 ont été contrôlées sur image en complément du texte paginé. L’index Lean fourni ne répertorie pas M1. Ces vérifications individuelles n’incluent ni compilation Lean, ni exécution de l’algorithme complet de M1, ni audit indépendant. [Prototype du cycle 8](../../../laboratoire/07_EXPERIMENTS/CYC-0008/intervalles.py)

**Verdict.** M1 éclaire et permet de vérifier la restriction par seuils de CYC-0008. Aucune borne de trois conditions pour les clauses, aucune accélération mesurée de la fusion et aucune conclusion sur P contre NP ne découlent de ce rapprochement.

## Travaux antérieurs employés

Liste établie d’après les notices bibliographiques et leurs renvois dans le texte de [M1, bibliographie p. PDF 21–22](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-polynomial-time-algorithm-for-three-machine-unit-job-scheduling-September-24-2026/paper.pdf#page=21).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Danny Dolev et Manfred K. Warmuth, *Scheduling precedence graphs of bounded height* | 1984 | La normalisation d’un planning puis sa coupure à un créneau inspirent la séparation des intervalles (M1, §1 et p. 6). | à verser |
| Jesper Nederlof, Céline M. F. Swennenhuis et Karol Węgrzycki, *[A subexponential time algorithm for makespan scheduling of unit jobs with precedence constraints](https://doi.org/10.1137/1.9781611978322.16)* | 2025 | La décomposition à des créneaux choisis et la mémorisation des sous-problèmes précèdent les intervalles marqués. M1 redémontre le séparateur nécessaire (p. 2 et 6). | à verser |

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-124/README.md`](../../../fiches/openai-math-124/README.md)
