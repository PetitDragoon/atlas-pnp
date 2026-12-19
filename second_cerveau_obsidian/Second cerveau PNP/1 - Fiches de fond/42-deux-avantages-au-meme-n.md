---
aliases:
  - "À quelle longueur les deux tests de Gap-MCSP distinguent-ils ensemble ?"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/42-deux-avantages-au-meme-n.md"
---

# À quelle longueur les deux tests de Gap-MCSP distinguent-ils ensemble ?

Statut — Sous-résultats audités au niveau 3 dans leur portée. Cycle clos au niveau 2 sur la conjecture asymptotique C-090, ouverte.  
Relevé — 2026-11-27  
Mots-clés — Gap-MCSP, quotient affine, masque quadratique, avantage de distinction, graphe quadratique, rang, projection cubique, taille totale  
Concepts — modele, borne, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 6)

## Questions et réponses

**Peut-on détecter à une même longueur ce que le brouillage efface et ce qu’il laisse encore distinguer du hasard ?** À quarante-neuf variables, deux tests comparent des lignes de coefficients. Le premier détecte des contraintes que le masque efface et le second des contraintes qui subsistent. Chacun tient dans son budget de portes à cette longueur.

**Comment deux tests de lignes distinguent-ils les profils quadratiques et cubiques à n = 49 ?** Au budget intérieur m = n, les contraintes sur les fils du cône imposent un sommet de petit degré ou des lignes proches pour le graphe quadratique, et des lignes égales ou nulles hors de trois indices pour le profil cubique.

**La violation de la somme des deux avantages à n = 49 réfute-t-elle C-090 ?** Elle réfute l’exigence à chaque longueur admissible. C-090 demande des longueurs arbitrairement grandes où les deux avantages sont petits ensemble, et une longueur exceptionnelle reste compatible avec cette demande.

## En mots simples

Un petit circuit qui dépend de toutes ses entrées dispose ici de très peu de fils supplémentaires. Cette contrainte laisse des traces dans deux tableaux de coefficients. Le brouillage efface les traces dans le premier tableau et conserve celles du second. À la taille étudiée, deux tests peuvent ainsi repérer les deux écarts, chacun dans le budget fixé. Quand le nombre de portes augmente, on ignore à quelle fréquence ces traces subsistent.

## Ce qui a débloqué

- **Familles** — combinatoire, construction
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Traduire la rareté des fils supplémentaires en contraintes sur les lignes des coefficients de degrés deux et trois.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Comparer les lignes des coefficients, en cherchant un degré petit, des lignes proches ou des égalités hors de quelques indices. — ancrage : « Les coefficients quadratiques donnent un graphe avec un sommet de degré ≤2 ou deux lignes proches. Les coefficients cubiques donnent deux lignes égales, ou une ligne nulle, hors de trois indices. »
- **Hypothèse qui rend l’outil applicable** — Lorsque le nombre de portes égale le nombre d’entrées et que toutes sont utilisées, le cône a au plus un fil supplémentaire. — ancrage : « Dans le cône d’un circuit à m portes qui dépend de ses n variables, chaque sommet autre que la sortie doit émettre au moins un fil. À m=n, il reste au plus une occurrence de fil supplémentaire. »
- **Forme d’obstacle levé** — Les deux écarts peuvent être minorés à la même longueur avec un budget séparé pour chaque test. — ancrage : « Le test du graphe, avec 7 627 535 portes, certifie B₄₉≥1−170569/2⁴⁸. Celui des cubiques, avec 228 881 351 portes, certifie R₄₉≥1−165816/2¹⁰³⁵. Les deux budgets sont individuels et inférieurs à 49·2⁴⁹. »
- **Ce que l’outil ne donne pas** — Le témoin à quarante-neuf variables ne fournit pas de réfutation asymptotique.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Deux tests à une même longueur.** Pour c=1, β=1/4 et n=49, les seuils intérieurs donnent a=99, b=4870, m=49. Dans le cône d’un circuit à m portes qui dépend de ses n variables, chaque sommet autre que la sortie doit émettre au moins un fil. À m=n, il reste au plus une occurrence de fil supplémentaire. Une variable omise ou deux feuilles exclusives après fixation éventuelle d’un indice contraignent les coefficients du polynôme de la table. Les coefficients quadratiques donnent un graphe avec un sommet de degré ≤2 ou deux lignes proches. Les coefficients cubiques donnent deux lignes égales, ou une ligne nulle, hors de trois indices. Sous le masque, le graphe quadratique est uniforme et les cubiques sont conservés. Sous l’uniforme du quotient tous ces coefficients sont équitables indépendants.

Le test du graphe, avec 7 627 535 portes, certifie B₄₉≥1−170569/2⁴⁸. Celui des cubiques, avec 228 881 351 portes, certifie R₄₉≥1−165816/2¹⁰³⁵. Les deux budgets sont individuels et inférieurs à 49·2⁴⁹. Ces bornes additionnées réfutent l’exigence renforcée à chaque longueur où m≥n. C-090 demande des bonnes longueurs arbitrairement grandes. Le test cubique distingue aussi directement la loi d’origine, par invariance de son résultat sous le masque. Un deuxième argument pour R utilise un protocole sur deux fils et le rang de matrices binaires. [Preuve et circuits](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0011.md) · [Trois explorations](../../../laboratoire/01_PROBLEM/cycle-0011/confrontation.md) · [Contrôles de rang et de coûts](../../../laboratoire/07_EXPERIMENTS/partage_des_avantages.py)

**Lorsque m croît à paramètres fixés.** Pour k=⌊(n−2)/2⌋, une projection lit k coefficients quadratiques Z et k cubiques Y. Écrire ρ pour leur loi sous ν, ρᵧ pour sa marginale et Uₖ pour l’uniforme sur k bits. Toute décision sur ces 2k bits peut se réaliser par un DAG d’au plus nN portes pour n≥4. Les deux maxima sont donc minorés simultanément par TV(ρ,Uₖ×ρᵧ) et TV(ρᵧ,Uₖ). Dès m≥n, tout profil est réalisable en au plus 2k+1 portes. Pour n=52, m=104, cela donne les 2⁵⁰ profils, dont les fréquences sous la loi des fonctions distinctes restent inconnues. La somme des deux minorants est une condition nécessaire pour la conjecture aux mêmes longueurs. Un excès sur chaque longueur suffisamment grande pour un couple fixé suffirait à la réfuter. [Calculs numériques et portée](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0011-experience.md)

Si p=binom(n,2) et m≥2p, chaque translation quadratique envoie Eₘ₋₂ₚ dans Eₘ, ce qui donne Bₙ≤1−|Eₘ₋₂ₚ|/|Eₘ|. Sur l’ensemble des coefficients de degrés deux et trois, les deux lois avant et après masquage contiennent une part uniforme de poids au moins |Eₘ₋d|/|Eₘ| avec d=2p+3·binom(n,3), dès m≥d. À c et β fixés, ces deux conditions sont finalement remplies. Les rapports de cardinalités restent à estimer. Pour la loi η sur le quotient entier, la variation totale par rapport à U tend vers un. Le coût de la reconnaissance de son support reste inconnu au budget nN. [Preuve du recouvrement](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0011.md) · [Masse uniforme sur les profils projetés](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0011-contradiction.md)

**Témoin en croissance et condition de réexamen.** À n=127, c=1, β=1/4, un polynôme explicite de 16 064 portes échappe aux règles quadratique et cubique prolongées alors que m=28 437 845. Ses arêtes sont données par le produit scalaire et ses triples par la somme nulle dans l’espace binaire à sept dimensions. Pour prolonger les faibles coûts de n=49 vers une réfutation asymptotique, il faudrait estimer la masse acceptée par ces tests ou d’autres à toutes les longueurs admissibles après un même rang. Une preuve positive demanderait de contrôler tous les DAG sur une même suite de bonnes longueurs. [Contre-exemple reproductible](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0011-contradiction.md) · [Bilan de la branche](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0011.md)

**Conséquence sur toute la suite des grandes longueurs.** Pour chaque couple fixé, m≥d à partir d’un rang. Sur un profil uniforme quadratique-cubique, les probabilités d’acceptation des deux règles de lignes sont respectivement O(n³)2^(−n) et O(n³)2^(−binom(n−3,2)). En appliquant la minoration par θ à l’événement du rejet commun, celui-ci a donc sous ν une masse ≥θ(1−o(1)) strictement positive à toute longueur assez grande. La règle cubique est invariante sous le masque. Il reste à estimer θ et les masses complètes. [Audit du corollaire](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0011-audit.md)

## Liaisons

- éprouve : [[1 - Fiches de fond/40-masque-quadratique-du-quotient-affine|Quels circuits distinguent le quotient affine après un masque quadratique ?]] (éprouve la somme des deux maxima à une première longueur admissible et borne leurs projections en croissance dans)
- s'appuie sur : [[1 - Fiches de fond/38-quotient-et-tests-tables-masquees|Que distingue un circuit sur les tables masquées de Gap-MCSP ?]] (relève un test cubique du quotient sur les tables grâce aux budgets établis dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/42-deux-avantages-au-meme-n.md`](../../../fiches/42-deux-avantages-au-meme-n.md)
