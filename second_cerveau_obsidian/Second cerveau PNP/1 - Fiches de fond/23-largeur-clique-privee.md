---
aliases:
  - "Combien de clés faut-il écrire, même avec le meilleur arbre de clauses ?"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/23-largeur-clique-privee.md"
---

# Combien de clés faut-il écrire, même avec le meilleur arbre de clauses ?

Statut — Largeur et support prouvés au niveau 3 de CYC-0003, audit indépendant et contrôles exhaustifs sur les petites tailles  
Relevé — 2026-11-27  
Mots-clés — largeur de branche, clique, Helly, arbre de clauses, matérialisation, clés positives, tables creuses  
Concepts — coupure, borne, compression, modele
Repasse — 2026-12-02, GPT (repasse complète, lot 5)

## Questions et réponses

**Peut-on toujours éviter une grande table en choisissant l’ordre des regroupements de clauses et en écartant les cases vides ?** Il existe une formule à une clause par paire de sommets pour laquelle tout arbre a une grande frontière. Comme chaque clause a une variable qui lui est propre, chaque choix sur cette frontière se prolonge. Un stockage par clé positive doit les écrire toutes.

**Pourquoi la clique à variables privées remplit-elle toutes les clés d’une grande coupure ?** Pour chaque paire i,j, le littéral privé yᵢⱼ peut satisfaire sa clause. Toute clé des variables communes se prolonge donc de chaque côté, y compris à une coupure de largeur au moins ⌈2n/3⌉ de tout arbre.

**Quelle stratégie de compression la clique privée réfute-t-elle ?** Optimiser l’arbre puis supprimer les clés nulles laisse au moins 2^⌈2n/3⌉ écritures si la table matérialise chaque clé positive. Regrouper les clés demande un autre modèle de représentation.

## En mots simples

Supposons que chaque paire de sommets impose une condition. Quelle que soit la façon de réunir ces conditions deux par deux, il y a une étape où beaucoup de sommets appartiennent aux deux côtés. Chaque condition dispose en outre d’une variable qui permet de la satisfaire à elle seule. Tous les choix sur les sommets communs restent donc possibles, et retirer les cases vides ne réduit pas la table à cette étape.

## Ce qui a débloqué

- **Familles** — construction, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Appliquer le résultat de Robertson et Seymour sur la largeur de la clique, puis vérifier que chaque clé de la coupure a un prolongement.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Prolonger une clé arbitraire en satisfaisant toutes les clauses du côté examiné avec leurs variables privées. — ancrage : « Pour la prolonger, mettre tous les y du côté examiné à un. »
- **Hypothèse qui rend l’outil applicable** — Chaque clause a une variable qui peut la satisfaire indépendamment des autres clauses. — ancrage : « Pour chaque paire i,j, le littéral privé yᵢⱼ peut satisfaire sa clause. »
- **Forme d’obstacle levé** — Même le meilleur arbre impose une grande coupure dont toutes les clés sont positives. — ancrage : « Pour **tout** arbre binaire sur ces clauses, une coupure a au moins ⌈2n/3⌉ variables communes et chacune de ses clés admet un prolongement satisfaisant de chaque côté. »
- **Ce que l’outil ne donne pas** — La minoration suppose une case par clé positive. Elle laisse ouverte la possibilité d’un stockage groupé.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

Pour chaque n ≥ 3, Fₙ contient une clause (xᵢ ∨ xⱼ ∨ yᵢⱼ) par paire i < j, sans parité. Chaque y est propre à sa clause. Pour **tout** arbre binaire sur ces clauses, une coupure a au moins ⌈2n/3⌉ variables communes et chacune de ses clés admet un prolongement satisfaisant de chaque côté. Il existe un arbre qui réalise exactement cette largeur maximale. La partie graphique est le résultat (4.4) de Robertson et Seymour. [Source primaire, §4](https://doi.org/10.1016/0095-8956(91)90061-N) · [Énoncé et conditions de réfutation](../../../laboratoire/01_PROBLEM/cycle-0003/spec.md)

La clé prescrit les bits des x qui apparaissent de part et d’autre. Pour la prolonger, mettre tous les y du côté examiné à un. L’évaluateur qui écrit une case par clé positive doit donc écrire au moins 2^⌈2n/3⌉ cases, quel que soit son choix d’arbre. Pour le codage explicite de longueur L = Θ(n² log n), cette borne dépasse Lᵏ pour chaque k fixé dès que n est assez grand. Les largeurs minimales calculées en tenant compte de tous les arbres sont 2, 3, 4, 4 pour n = 3, 4, 5, 6. [Preuve](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0003.md) · [Calcul reproductible](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0003-experience.md)

Un majorant de comptage en 2^O(w) poly(L), comme celui étudié dans CYC-0002, admet ces entrées de grande largeur. Le renforcement réfuté porte sur l’espoir d’obtenir **toujours** une table explicite de taille polynomiale en optimisant l’arbre et en supprimant les cases nulles. Une procédure qui regroupe plusieurs clés dans un même enregistrement change de modèle. [Affirmation réfutée C-007](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-007) · [[1 - Fiches de fond/22-fusion-clauses-parites|Récurrence étudiée]] · [[1 - Fiches de fond/24-comptage-clique-privee|Contournement par comptage]]

Sur quatre sommets, l’auditeur a énuméré les 945 arbres binaires pleins enracinés à feuilles étiquetées, à l’ordre des enfants près. Il en a trouvé 396 de largeur trois et 549 de largeur quatre. Le prototype de CYC-0002 donne 545 solutions avec deux de ces arbres et écrit respectivement 8 et 16 cases dans sa plus grande table, toutes positives. [Audit et convention d’énumération](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0003-audit.md) · [Commande du contrôle croisé](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0003.md)

## Liaisons

- précise : [[1 - Fiches de fond/22-fusion-clauses-parites|Compter les solutions en réunissant deux sous-arbres de clauses]] (précise par une famille où tous les arbres imposent une grande table explicite la limite de)
- précise : [[1 - Fiches de fond/07-magnification|Une petite borne ciblée suffirait-elle à séparer P et NP ?]] (isole une restriction de modèle absente de la prémisse de magnification étudiée dans)
- prolonge : [[1 - Fiches de fond/26-recurrence-tests-et-largeur|Pourquoi la fusion compte juste et pourquoi la largeur reste un obstacle]] (étend aux tables limitées aux clés positives l’obstruction de largeur des tables denses de)

## Liens Obsidian

- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/23-largeur-clique-privee.md`](../../../fiches/23-largeur-clique-privee.md)
