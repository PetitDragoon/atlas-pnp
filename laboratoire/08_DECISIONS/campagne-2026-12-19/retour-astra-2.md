# Astra 2 · Axe 3 · Retour à la Faucheuse

**Arrêter le comptage des inversions et conserver la compression.** CYC-0100 clos en phase 8/8, protocole 3, niveau 3. C-585@1 à C-587@1 sont candidates. C-588@1 est réfutée. CYC-0092 reste clos.

Sur b=v(v−1)/2 arêtes, au seuil ⌈v/2⌉, classer les graphes par les entrées des t NON en ordre topologique, t≤⌈log₂ b⌉. Un positif précédant un négatif impose une coupure entre leurs rangs pour éliminer cette inversion. Le maximum p d’intervalles de coupure disjoints donne exactement le minimum de coupures nécessaires. La reconstruction non uniforme utilise ⌈log₂(p+1)⌉ NON, sélection comprise, avec surcoût polynomial.

**Limite.** Une seule arête peut donner p=2^t−1 pour 2^t≤b. Plus fortement, pour tout D fixé et tout v assez grand, toute réalisation de taille ≤b^D de la demi-clique ou du contrôle entier de Kardeş dans P impose p≥2^{T*}, où T*=⌊2 log₂ v−16 log₂⌈log₂ v⌉⌋−6. L’existence d’une telle réalisation pour la demi-clique reste ouverte.

Une montée par bloc disjoint exigeant plus de b^D portes, D>0 fixé, donne au plus O_D(b/log b) montées. Le déficit reste d’ordre log log v. Exclure chaque puissance pour les circuits généraux reste ouvert. Le théorème 5.2 suffirait à déficit constant fixé.

Huit appels délégués sur dix, décompte manuel, jetons inconnus. Audit interne, 17 740 couples vérifiés, contre-exemple rejoué, registres, bibliographie et index contrôlés. Pas de preuve Lean. Je ne réexaminerais cette voie que si une contrainte propre à la demi-clique sur une fibre entière résistait au contrôle facile.

## Ce que le carnet savait déjà

[Requêtes et résultats](../../01_PROBLEM/cycle-0100/litterature.md#ce-que-le-carnet-savait-déjà) · [Seconde recherche](../../01_PROBLEM/cycle-0100/recherche-c.md).

## Pièces

[Bilan](../SESSION_REPORTS/CYC-0100.md) · [Registre](../../04_HYPOTHESES/CLAIM_LEDGER.md#c-585) · [Preuve](../../05_PROOFS/DRAFTS/CYC-0100.md) · [Réponse indispensable](../../05_PROOFS/CRITICISM/CYC-0100-reponse.md) · [Audit](../SESSION_REPORTS/CYC-0100-audit.md) · [Expérience](../../07_EXPERIMENTS/CYC-0100/experience.md).

