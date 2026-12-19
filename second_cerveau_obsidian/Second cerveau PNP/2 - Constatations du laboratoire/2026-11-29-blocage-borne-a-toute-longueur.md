---
aliases:
  - "Blocage · Comment garantir la difficulté à toute longueur, et non de loin en loin ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-blocage-borne-a-toute-longueur.md"
---

# Blocage · Comment garantir la difficulté à toute longueur, et non de loin en loin ?

Statut — Blocage ouvert. Goulot laissé par CYC-0062, précisé par CYC-0067 : l’écart est borné, la borne entière à toute longueur demande une hypothèse ouverte.  
Relevé — 2026-11-29  
Mots-clés — presque partout, infiniment souvent, hiérarchie de temps non déterministe, diagonalisation retardée, écart entre longueurs difficiles, source en désaccord presque partout, NE, coNE  
Concepts — barriere, borne, uniforme, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 3)

## Questions et réponses
**Comment garantir qu’un même problème exige de grands circuits à chaque longueur assez grande ?** La preuve garantit une longueur difficile dans chaque intervalle considéré, ce qui laisse les autres longueurs sans garantie. Pour obtenir la borne entière à chaque longueur assez grande, il suffirait de disposer d’une source sur laquelle chaque machine rapide finit par se tromper à toutes les longueurs.

**Que garantit le transfert sur les longueurs ?** Une longueur difficile dans tout intervalle [N, N·2^N], à la borne entière, pour une variante du langage fixée avant le solveur. [C-447](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-447)

**Que faudrait-il ?** Une source avec laquelle toute machine rapide est en désaccord à chaque longueur assez grande. L’égalité NE = coNE la fournirait ; son existence sans hypothèse n’est pas connue du laboratoire.

## En mots simples

On sait prouver qu’une tâche est difficile « une infinité de fois », parce que la preuve procède par l’absurde : si elle était facile partout, on obtiendrait une contradiction. Cela laisse la possibilité qu’elle soit facile presque toujours et difficile seulement de loin en loin. On voudrait la difficulté à chaque taille assez grande. L’outil qui force l’erreur de l’adversaire agit avec retard : il attend très longtemps avant de pouvoir contredire une réponse donnée au début. Ce retard fixe la distance entre deux tailles difficiles. Il manque un moyen de contredire l’adversaire tout de suite, à chaque taille.

## Ce qui manquait

Une borne C_W(dn) > ⌊U_T(n)/K⌋ pour tout n assez grand, pour un langage de E^NP fixé avant le solveur.

## Témoin

- [C-429](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-429) : pour une source vide aux longueurs impaires, le langage vaut la parité de 2n bits à ces longueurs, de taille exactement 2n − 1.
- [Bilan de CYC-0067](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0067.md) : l’inversion finale de la diagonalisation retardée coûte un temps exponentiel en la taille de la devinette, ce qui fixe l’écart à N·2^N ; plafonner la devinette à N^k le ramène à N^k·log N.
- Une suite à croissance en tour d’exponentielles rencontre tous les intervalles exponentiels et aucun intervalle polynomial : un écart exponentiel n’entraîne pas un écart polynomial.

## Ce que CYC-0067 a établi

| Garantie | Prix |
|---|---|
| Une longueur difficile dans tout [N, N·2^N], borne entière | aucun |
| Une dans tout [N, N^k·log N] | borne plafonnée à n^k, k ≥ 2 |
| Une dans tout [N, N^q] | solveur quasi polynomial, langage dépendant du solveur |
| Toute longueur, borne entière | source en désaccord presque partout, hypothèse ouverte |
| Toute longueur, borne en racine cubique | langage dépendant du solveur ; utile seulement si le solveur est très rapide |

## Ce qui débloquerait

Chaque ligne est une hypothèse de lecture.

- Une hiérarchie de temps non déterministe « presque partout ». À instruire par le bibliothécaire : la direction la croit ouverte.
- Une diagonalisation dont le retard est court, par exemple parce que l’adversaire à contredire est d’une forme restreinte.
- Une construction qui n’a pas besoin de source : le langage diagonalise directement contre les petits circuits à chaque longueur. Elle existe, mais avec une perte en racine cubique.
- Familles : contradiction, compacité et limite · sphère de départ : complexité et algorithmes · sphère visée : logique et preuve (diagonalisation, hiérarchies).

## Conditions de réexamen

- Une source établit une hiérarchie non déterministe presque partout, ou une borne presque partout pour E^NP par une autre méthode.
- Le dénombrement direct est amélioré au-delà de la racine cubique.

## Corrections

- **2 décembre 2026, direction, sur signalement de GPT pendant la repasse complète (lot 3).** Au témoin, « rencontre […] aucun intervalle polynomial » est trop fort : un intervalle qui commence à un terme de la suite contient ce terme. Lire : la suite laisse vides des intervalles polynomiaux aussi loin qu'on veut, par exemple [b_j + 1, (b_j + 1)^c] à partir de j = 3 pour c = 2, et de j = 4 pour c = 5 et c = 20 ([expérience du cycle 67](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0067-experience.md), point 2). La conclusion est inchangée : un écart exponentiel n'entraîne pas un écart polynomial.

## Pièces

- Registre : [C-447](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-447), [C-448](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-448), [C-427](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-427), [C-429](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-429).
- Bilans : [CYC-0062](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0062.md), [CYC-0067](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0067.md).
- Fiches : [[2 - Constatations du laboratoire/2026-11-29-du-temps-du-solveur-a-la-borne-de-circuits|du temps du solveur à la borne de circuits]], [[2 - Constatations du laboratoire/2026-11-29-blocage-temoin-choisi-par-oracle|témoin choisi par oracle]].

## Autres questions

**Pourquoi pas à toute longueur ?** La preuve contredit une hiérarchie de temps qui dit seulement : toute machine rapide se trompe une infinité de fois. Elle ne dit pas où. Avec une source vide une longueur sur deux, le langage y vaut une simple parité.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-29-du-temps-du-solveur-a-la-borne-de-circuits|Que vaut un solveur SAT plus rapide, en portes de circuit ?]] (isole la garantie « pour une infinité de longueurs » laissée ouverte par)
- compare : [[2 - Constatations du laboratoire/2026-11-29-blocage-temoin-choisi-par-oracle|Blocage · Peut-on choisir un témoin cohérent sans oracle ?]] (relie le goulot des longueurs au goulot de la classe décrit dans)
- précise : [[1 - Fiches de fond/03-preuves-naturelles|Pourquoi une propriété fréquente des tables de vérité peut échouer]] (précise l’écart entre « utile à certaines longueurs » et « presque partout » évoqué dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-blocage-borne-a-toute-longueur.md`](../../../fiches/2026-11-29-blocage-borne-a-toute-longueur.md)
