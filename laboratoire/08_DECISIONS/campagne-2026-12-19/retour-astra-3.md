# Astra 3 · Axe 4 · Retour à la Faucheuse

**CYC-0099, phase 8/8, clos au niveau 3.** Abandonner la généralisation locale. Conserver la simulation conditionnelle [C-580@1](../../04_HYPOTHESES/CLAIM_LEDGER.md#c-580).

Pour chaque OUI minimal, choisir une trace du DAG signé exact de S portes. Un même ensemble d’au plus t coordonnées du témoin doit justifier simultanément toutes ses négations marquées, répétitions comprises. Marquer tout ou les conflits possibles entre chemins opposés d’un ET dans l’union des parcours. Alors la taille monotone M vérifie

\[
M+1\le (S+1)\chi\le(S+1)2^t\binom nt.
\]

χ minimise les groupes compatibles pour ces traces. Le partage positif reste libre. Une copie correcte peut suffire même si χ vaut deux.

**Contre-exemple.** Sur 3-XOR-SAT, trois valeurs par occurrence suffisent. Même zéro conflit entre frères à chaque ET peut masquer une contradiction avec le contexte. Chaque affaiblissement prédirait une taille monotone polynomiale, exclue après dualisation et traitement des triplets répétés. Sur 2-SAT, la borne tient sans condition dès t ≥ 1. Restent ouverts ici l’échange seul à zéro sur 2-SAT et les affaiblissements en général sur 3-SAT.

**Obstacle inchangé.** Avant comme après, il reste à exclure, pour tout d, les circuits généraux de taille nᵈ pour 3-SAT à des tailles arbitrairement grandes. Même les contraintes sur χ et t s’appliquent à un petit reconnaisseur des seuls minimaux. P contre NP demeure ouvert. Réexaminer seulement si l’on prouve que l’acceptation de tous les OUI de 3-SAT impose une couverture assez petite pour contredire le minorant monotone.

**Contrôles.** Huit appels manuels sur huit autorisés, sept contextes GPT-6, zéro réservation du lanceur. Jetons et euros inconnus. Audit interne, trois décomptes indépendants, treize dépôts contrôlés, bibliographie et index vérifiés. Aucune certification Lean.

## Ce que le carnet savait déjà

[Requêtes et résultats initiaux](../../02_LITERATURE/CYC-0099-litterature.md#ce-que-le-carnet-savait-déjà) · [Seconde recherche sur la coloration de C](../../02_LITERATURE/CYC-0099-recherche-c.md#ce-que-le-carnet-savait-déjà).

## Pièces

[Énoncé](../../01_PROBLEM/cycle-0099/spec.md) · [Confrontation](../../07_EXPERIMENTS/CYC-0099/confrontation.md) · [Preuve](../../05_PROOFS/DRAFTS/CYC-0099.md) · [Expérience](../../07_EXPERIMENTS/CYC-0099/experience.md) · [Critique](../../05_PROOFS/CRITICISM/CYC-0099-critique.md) · [Réponse rectifiant le cas binaire](../../05_PROOFS/CRITICISM/CYC-0099-reponse.md) · [Formalisation restante](../../05_PROOFS/CRITICISM/CYC-0099-formalisation.md) · [Audit](../../05_PROOFS/CRITICISM/CYC-0099-audit.md) · [Fiche](../../../fiches/2026-12-19-traces-et-simulation-monotone.md).

[Transfert C-581@1](../../04_HYPOTHESES/CLAIM_LEDGER.md#c-581) · [Réfutation C-582@1](../../04_HYPOTHESES/CLAIM_LEDGER.md#c-582) · [2-SAT C-583@1](../../04_HYPOTHESES/CLAIM_LEDGER.md#c-583) · [Corollaire C-584@1](../../04_HYPOTHESES/CLAIM_LEDGER.md#c-584).
