---
aliases:
  - "Autoriser un modèle dans plusieurs feuilles réduit-il le prix de la sparsification ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/68-sparsification-partition-et-recouvrement.md"
---

# Autoriser un modèle dans plusieurs feuilles réduit-il le prix de la sparsification ?

Statut — CYC-0065 clos au niveau 3 le 28 novembre 2026, branche P = NP. [Audit indépendant](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0065-audit.md) · [C-424 à C-426](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-424) · [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0065.md)  
Relevé — 2026-11-28  
Mots-clés — sparsification de SAT, recouvrement des modèles, partition disjointe, décomposition en feuilles, bornes d’occurrences, cœur et pétales, formule NON, biclique  
Concepts — sparsification_decision, comptage, decision, asymptotique
Repasse — 2026-12-02, GPT (repasse complète, lot 7)

## Questions et réponses

**Peut-on examiner moins de branches en autorisant une même solution à apparaître dans plusieurs d’entre elles ?** Pour savoir s’il existe une solution, il suffit qu’au moins une branche l’accepte. Autoriser les répétitions permet de simplifier une branche mais ne garantit pas un arbre plus petit. Sur une famille sans solution, les deux règles produisent exactement le même nombre de feuilles.

**Qu’est-ce qui distingue le recouvrement par les pétales de la partition disjointe ?** Les deux règles gardent une branche où le cœur est vrai. Dans la branche des pétales, la partition impose aussi que le cœur soit faux. Lever cette exigence permet aux branches de partager des modèles tout en préservant le verdict d’existence.

**Quel témoin fixe la portée de la comparaison des deux arbres ?** Sur des bicliques positives indépendantes accompagnées d’un noyau ternaire incompatible, chaque règle produit exactement (M+1)^t feuilles pour M≥3. Toutes sont rejetées si la décision a lieu aux feuilles. Reconnaître le noyau à la racine permettrait de rejeter directement cette famille.

## En mots simples

Pour savoir si une solution existe, on peut accepter dès qu’une branche en contient une. Deux branches peuvent donc partager une solution sans fausser la réponse. Leur enlever la contrainte qui les séparait peut toutefois laisser subsister des clauses qu’elle aurait permis d’éliminer. Sur certains fichiers sans solution, les deux arbres vont jusqu’au même nombre de feuilles avant de tout rejeter. Le coût dépend aussi de l’endroit où l’on sait reconnaître que des clauses sont incompatibles.

## Ce qui a débloqué

- **Familles** — décomposition, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Autoriser le recouvrement des branches pour la décision et comparer leur nombre de feuilles avec celui de la partition disjointe.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Former le fils du cœur et celui des pétales sans imposer la négation du cœur dans le second. — ancrage : « Pour prendre le OU des verdicts, G∧H et G∧Q suffisent. »
- **Hypothèse qui rend l’outil applicable** — Les clauses à scinder ont un cœur commun, ce qui donne au parent la forme d’une alternative entre le cœur et l’ensemble des pétales. — ancrage : « Si plusieurs clauses ont le même cœur H, écrire Q pour la conjonction des pétales et G pour le reste du fichier. »
- **Forme d’obstacle levé** — Il fallait déterminer quels modèles se trouvent dans les deux fils dès qu’on cesse de les rendre disjoints. — ancrage : « Les modèles de G∧H∧Q se trouvent alors dans les deux fils. »
- **Ce que l’outil ne donne pas** — Le recouvrement peut engendrer autant de feuilles rejetées que la partition sur la famille témoin, et les majorations par feuille subsistent.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

Si plusieurs clauses ont le même cœur H, écrire Q pour la conjonction des pétales et G pour le reste du fichier. Le parent est G∧(H∨Q). La partition de comptage conserve G∧H et G∧Q∧¬H. Pour prendre le OU des verdicts, G∧H et G∧Q suffisent. Les modèles de G∧H∧Q se trouvent alors dans les deux fils. C’est le principe de la sparsification classique pour SAT, avec ici les seuils et la comptabilité de l’annexe figée. [IPZ](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/ImpagliazzoPaturiZane_2001_jcss.pdf) · [CIP, section 6](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/CalabroImpagliazzoPaturi_2006_ccc.pdf) · [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0065.md)

Impagliazzo, Paturi et Zane (2001) expriment une formule de largeur bornée comme une disjonction de formules clairsemées dans leur corollaire 1. Calabro, Impagliazzo et Paturi (2006) précisent en section 6 la priorité donnée à la plus petite largeur de clause, puis au plus grand cœur, et bornent le nombre d’insertions le long d’une branche. La comparaison ci-dessous reprend ces deux ingrédients avec les seuils de l’annexe figée.

La disjonction coûte jusqu'à deux unités complémentaires sur le fils des pétales ; ces unités peuvent aussi éliminer des clauses par subsomption. Les crédits forcés restent une insertion côté cœur et au moins M^j pétales côté droit, où j est la largeur des pétales. Sur chacune des deux règles, un chemin choisit au plus 16n/M fois les pétales. La construction génère au plus poly(n,1/σ)·2^{σn} nœuds, chacun calculé en poly(n,log M) opérations binaires après lecture de l'entrée, avec M=O(σ⁻¹log(2/σ)). Les feuilles gardent les n variables déclarées et au plus 2(1+M+M²) occurrences par variable.

Sur t bicliques positives K_{M,M} indépendantes avec un noyau ternaire NON, M≥3, les deux règles produisent exactement (M+1)^t feuilles, toutes rejetées si l'on décide aux feuilles. La famille atteint un exposant de branchement d'ordre n log(M)/M pour M=o(n). Un prétraitement extérieur qui repère le noyau pourrait rejeter le fichier à la racine. Les expériences donnent aussi des entrées où l’une ou l’autre règle gagne. [Comparaison exécutée](../../../laboratoire/07_EXPERIMENTS/CYC-0065/experience.md) · [Sens du contre-exemple](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0065.md)

Sur toute 3-CNF à entrée identique, la chaîne rationnelle reste à poly(L+n+m)·2^{O(n(log log n)²/√log n)} et la tensorielle à poly(L+n+m)·2^{O(n log log n/√log n)} opérations binaires. On peut réduire la majoration externe par le choix de σ dans les deux arbres ; les majorations du calcul sur la feuille subsistent. [[1 - Fiches de fond/11-sat-sous-exponentiel|Deux bornes du manuscrit]] · [[1 - Fiches de fond/67-selection-deterministe-des-controles|Choix des contrôles clos en CYC-0058]]

## Liaisons

- précise : [[1 - Fiches de fond/11-sat-sous-exponentiel|Compter les solutions de SAT en temps sous-exponentiel]] (précise le coût du découpage préalable aux deux algorithmes de)
- prolonge : [[1 - Fiches de fond/67-selection-deterministe-des-controles|Comment choisir un contrôle qui élimine des faux survivants sans essayer tous les candidats ?]] (complète la mesure du coût par feuille après clôture du choix des contrôles de)

## Liens Obsidian

- Concept : [[Concepts/Découper en feuilles clairsemées en conservant le verdict|Découper en feuilles clairsemées en conservant le verdict]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Fiche d'origine, qui fait foi : [`fiches/68-sparsification-partition-et-recouvrement.md`](../../../fiches/68-sparsification-partition-et-recouvrement.md)
