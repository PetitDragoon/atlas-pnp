---
aliases:
  - "Demi-clique · combien de coupures les graphes incomparables imposent-ils ?"
origine: "laboratoire"
releve: "2026-12-19"
source: "fiches/2026-12-19-demi-clique-partitions-ordonnees.md"
---

# Demi-clique · combien de coupures les graphes incomparables imposent-ils ?

Statut — Résultat local de CYC-0100. La borne sur les circuits généraux reste ouverte.  
Relevé — 2026-12-19  
Mots-clés — demi-clique, négations, partitions ordonnées, graphes incomparables, séparateur monotone, intervalles, coupes de rang, portes NON, Kardeş  
Concepts — transfert, borne, barriere, verification

## Questions et réponses

**Deux graphes incomparables peuvent-ils forcer une coupure ?** Oui, si le graphe accepté précède le graphe refusé dans le classement et qu’on veut éliminer ces inversions. Chaque paire impose alors de couper quelque part entre ses deux rangs.

**Combien de coupures faut-il ?** Autant que le nombre maximal p d’intervalles de coupure deux à deux disjoints. On peut ensuite recalculer la fonction avec ⌈log₂(p+1)⌉ portes NON, au prix d’une augmentation polynomiale de taille dans le régime étudié.

**Un grand nombre suffit-il à reconnaître une fonction difficile ?** Non. Même la lecture d’une seule arête peut donner le maximum pour un classement choisi. Une fonction en temps polynomial impose aussi de nombreuses coupures dans toutes ses petites réalisations.

## En mots simples

Une porte NON reçoit un bit. Lire ces bits dans un ordre de calcul fixé donne un numéro à chaque graphe. Lorsque des arêtes sont ajoutées, ce numéro ne diminue jamais. Un graphe accepté de petit numéro et un graphe refusé de grand numéro sont donc incomparables. Ils empêchent de réunir leurs rangs si on exige que tous les refus précèdent les acceptations, à égalité de rang près. Mais un calcul monotone peut très bien traiter ces deux graphes ensemble. C’est la limite du comptage.

## Transformation et portée

Pour b=v(v−1)/2 arêtes et t≤⌈log₂ b⌉ NON, M=2^t. Geler les NON selon chacun des M mots permet de calculer toutes les coupes et les sorties locales en M(s+t) portes monotones au plus pour une taille initiale s. Inversement, des coupes et feuilles de coût monotone partagé B suffisent pour reproduire les mots et la sortie avec t NON et au plus B+6M+t portes. La preuve utilise une seule négation par profondeur de l’arbre. Elle ne préserve pas nécessairement la taille exacte.

Dans une plage sans inversion, prendre le premier rang positif i. Le calcul monotone accepte au-dessus de i, refuse en dessous et utilise la feuille i à égalité. L’algorithme qui coupe à la première extrémité droite disponible réalise le minimum annoncé.

Pour H de seuil ⌈v/2⌉, L=⌈log₂ v⌉ et T*=⌊2 log₂ v−16 log₂ L⌋−6, toute réalisation de taille ≤b^D, pour D fixé et v assez grand, dans le régime indiqué, impose p≥2^{T*}. Sinon on contredirait le [[2 - Constatations du laboratoire/2026-12-07-clique-negations-a380-et-kardes|budget mobile]] par compression. La [variante entière](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0100-reponse.md) du [contrôle de Kardeş](https://arxiv.org/html/2612.00464v1#S2) impose au moins autant. Pour garantir le calcul en temps polynomial, prendre le plus petit entier u tel que u²≥⌈log₂ b⌉⁵ pour la dimension des matrices de couplage. Le [théorème 5.2](https://arxiv.org/html/2612.00464v1#S5) garantit au contrôle de petites réalisations à chaque déficit constant fixé. L’exposant peut dépendre de cette constante.

## Ce que le comptage perd

Un seul bit x₁ suffit pour la sortie. Si M≤b, classer les graphes selon le nombre d’autres arêtes, plafonné à M−1. Chaque rang porte les deux valeurs de x₁ et impose donc les M−1 coupures, malgré une feuille commune. Sans NON, le même calcul a p=0.

Une liste polynomiale de graphes ne certifie pas davantage la difficulté. Le OU des monômes des graphes positifs consultés donne les mêmes réponses avec une seule feuille monotone, en conservant toutes les coupes d’un classement économique. La feuille dépend de la liste. La séparation sur des fibres entières reste à étudier. Le [théorème 3 de de Rezende et Vinyals](https://doi.org/10.4230/LIPIcs.CCC.2025.36) porte sur la promesse complète clique contre coloration. La difficulté de cette promesse après restriction par les coupes reste à justifier.

## Ce que le carnet savait déjà

« demi-clique » retrouve la comparaison de décembre. « partition négations » ne retrouvait pas le calcul des coupes. [Questions par le sens et résultats](../../../laboratoire/01_PROBLEM/cycle-0100/litterature.md) · [recherche de l’idée de C](../../../laboratoire/01_PROBLEM/cycle-0100/recherche-c.md).

[Preuve](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0100.md) · [Vérifications](../laboratoire/07_EXPERIMENTS/CYC-0100/experience.md) · [Bilan](../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0100.md)

## Liaisons

- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-07-clique-negations-a380-et-kardes|CLIQUE · comparer deux bornes avec le même graphe, la même clique et les mêmes négations]] (utilise le budget mobile de la demi-clique pour minorer le nombre de coupures dans toute petite réalisation)
- compare : [[2 - Constatations du laboratoire/2026-12-04-pequalnp-portes-non-cliques-et-plan-projectif|Ce que pequalnp.com apporte le 4 décembre 2026 : portes NON et cliques, plan projectif, somme nulle]] (compare la sélection par les coupes de rang à l’élimination d’une négation par réduction de moitié des sommets)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-19-demi-clique-partitions-ordonnees.md`](../../../fiches/2026-12-19-demi-clique-partitions-ordonnees.md)
