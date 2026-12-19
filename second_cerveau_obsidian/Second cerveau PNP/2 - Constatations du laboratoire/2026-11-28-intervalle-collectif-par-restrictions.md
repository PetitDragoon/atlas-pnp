---
aliases:
  - "Que peut-on borner sur le solde de toutes les sources restantes à 49 entrées ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-intervalle-collectif-par-restrictions.md"
---

# Que peut-on borner sur le solde de toutes les sources restantes à 49 entrées ?
 
Statut — Bornes collectives unilatérales ramenées à la boule entière. Le signe du solde et C-238 restent ouverts.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, solde signé, restrictions, variables essentielles, circuits booléens, masse de couche, boule intérieure, mintermes, dérivée cubique  
Concepts — borne, modele, transfert, meta
Repasse — 2026-12-02, GPT (repasse complète, lot 12)
 
## Questions et réponses

**Comment encadrer la somme de contributions positives et négatives quand le nombre d’entrées qui influencent chaque fonction varie ?** À quarante-neuf entrées et quarante-neuf portes, on regroupe les fonctions selon leur nombre d’entrées essentielles. Fixer des entrées ramène les trois plus grands supports à des calculs sur cinq entrées. L’encadrement obtenu couvre toute la population restante, mais ses extrémités laissent le signe indéterminé.

**Quels calculs sur cinq entrées contrôlent le côté négatif de l’intervalle ?** Aux coûts cinq, six et sept, les maxima moyens de la partie négative de la dérivée triple valent respectivement 12/20, 16/20 et 16/20. Ils s’appliquent aux strates de 49, 48 et 47 entrées essentielles.

**L’intervalle atteint-il la marge suffisante au repère de 49 portes ?** Les deux extrémités de l’enveloppe indépendante des masses dépassent en valeur absolue la marge de 0,00308041622. Le signe du reste et la compensation aux rayons exponentiels demeurent ouverts.

## En mots simples

Certaines fonctions dépendent de toutes leurs entrées, d’autres en ignorent plusieurs. En fixant des entrées, on obtient de petits problèmes sur lesquels on sait mesurer la contribution négative la plus forte. Cette mesure borne d’un coup des groupes entiers de fonctions. De l’autre côté de l’intervalle, deux entrées sans effet parmi les trois choisies annulent la contribution. Même en tenant compte des deux côtés, on ignore encore le signe de la somme.

## Ce qui a débloqué

- **Familles** — réduction, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Transférer aux trois plus grands supports les maxima de la partie négative mesurés sur cinq entrées. — ancrage : « Le maximum moyen de la partie négative de la dérivée triple aux coûts 5, 6 et 7 sur cinq entrées vaut 12/20, 16/20 et 16/20. Par convexité et moyenne sur les triples entièrement essentiels, ces chiffres contrôlent toutes les sources à support 49, 48 ou 47, indépendamment de leurs circuits. »
- **Hypothèse qui rend l’outil applicable** — On ne laisse libres que cinq entrées essentielles et l’on dispose d’un plafond de coût pour chaque section multivariée. — ancrage : « Pour une source à k entrées essentielles, fixer k−5 de ces entrées ramène toute section multivariée à un coût ≤49−k+5. »
- **Forme d’obstacle levé** — Couvrir chaque strate entière par les restrictions. — ancrage : « Les restrictions couvrent l’ensemble de chaque strate. »
- **Ce que l’outil ne donne pas** — Les deux extrémités de l’enveloppe numérique dépassent en valeur absolue la marge suffisante.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

Dans le modèle B₂, au repère M=n=49, le reste X=P_D+Z_H+Z_U de CYC-0048 vérifie P_D−836797500/1015635527≤X≤1495800/1495921. Le terme P_D≥0 inclut les pivots répartis et les triples à une entrée fictive. Le dénominateur est V₄₉, volume de la boule entière de fonctions. Les bornes s’intersectent avec les capacités et les retraits de CYC-0048. Les deux extrémités dépassent en module la marge suffisante 0,00308041622 dans l’enveloppe numérique indépendante des masses. [Bilan, deux extrémités et quantificateurs](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0050.md)
 
Pour une source à k entrées essentielles, fixer k−5 de ces entrées ramène toute section multivariée à un coût ≤49−k+5. Le maximum moyen de la partie négative de la dérivée triple aux coûts 5, 6 et 7 sur cinq entrées vaut 12/20, 16/20 et 16/20. Par convexité et moyenne sur les triples entièrement essentiels, ces chiffres contrôlent toutes les sources à support 49, 48 ou 47, indépendamment de leurs circuits. Le plus grand plafond résiduel vient alors du support 46. À droite, deux entrées fictives dans un triple imposent un poids de basculement nul. Supprimer une porte et décoder une substitution donne en outre A₄₆≤81075α et A₄₈+A₄₉≤12465α, où A_k est la masse de la strate exacte et α=V₄₈/V₄₉. Les images de coût exact 48 occupent une fraction bornée de la boule intérieure. Le double comptage sur les deux feuilles contractées dans un arbre de support plein resserre encore la borne haute. Les restrictions couvrent l’ensemble de chaque strate. [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0050.md) · [Relevé reproductible](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0050-coupes.txt)
 
Pour chaque c≥1, 0<β≤1/4 fixés, à toute longueur suffisamment grande du calendrier, préparer une fois les mintermes de ℓ=⌊1/β⌋+1 blocs coûte o(M). Une table de taille exacte M se trouve à au moins (M−o(M))/ℓ changements de toute table cubique, ce qui garantit un déficit moyen de module d’au moins 16(M−o(M))/(ℓ·2ⁿ·binom(n,3)) sur chaque fonction de la couche. Aux rayons exponentiels, la compensation au seuil de C-238 demeure inconnue. L’identité qui regroupe les arêtes selon leurs cibles conserve cette compensation comme grandeur mesurable. [Preuve locale de la distance](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0041.md) · [[2 - Constatations du laboratoire/2026-11-28-contre-audit-du-budget-de-c238|Point de départ et marges]]

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-28-ecarts-de-degres-du-reste-cubique|Quand les écarts de degrés entre les deux parités coûtent-ils peu dans la boule entière ?]] (prolonge les écarts de degrés de)
- précise : [[2 - Constatations du laboratoire/2026-11-28-contre-audit-du-budget-de-c238|Quelle marge reste-t-il pour le solde signé de C-238 après CYC-0048 ?]] (précise le budget signé étudié dans)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-28-surcout-et-composantes-xor-des-pivots|Quelle part de la boule porte les pivots dans une même composante XOR ou dans plusieurs ?]] (utilise les coupes sur les fonctions et la distance aux cubiques de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-intervalle-collectif-par-restrictions.md`](../../../fiches/2026-11-28-intervalle-collectif-par-restrictions.md)
