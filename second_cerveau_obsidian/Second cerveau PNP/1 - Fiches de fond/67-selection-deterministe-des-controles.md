---
aliases:
  - "Comment choisir un contrôle qui élimine des faux survivants sans essayer tous les candidats ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/67-selection-deterministe-des-controles.md"
---

# Comment choisir un contrôle qui élimine des faux survivants sans essayer tous les candidats ?

Statut — CYC-0058 clos au niveau 3 le 28 novembre 2026. [Audit indépendant](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0058-audit.md) · [C-405 et C-406](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-405) · [Bilan du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0058.md)  
Relevé — 2026-11-28  
Mots-clés — sélection déterministe, couverture gloutonne, indices de clauses, espérance conditionnelle, suffixe nul, faux survivants, interpolation rationnelle, contrôle de parité  
Concepts — selection_controle, comptage, decision, uniforme, asymptotique, precision_dyadique
Repasse — 2026-12-02, GPT (repasse complète, lot 7)

## Questions et réponses

**Comment écarter une fraction garantie des fausses solutions sans essayer toutes les combinaisons de clauses ?** On choisit les clauses une par une en comptant combien de candidats échappent encore aux violations retenues. On fixe ensuite les bits du contrôle en tenant compte des candidats que les choix restants ne peuvent plus départager. Le contrôle ainsi construit conserve toutes les vraies solutions et laisse au plus onze seizièmes des fausses.

**Comment choisir le prochain bit de parité sur le suffixe nul ?** Les deux valeurs du bit ne se départagent que sur les affectations qui ne violent aucune des clauses restant à traiter. On prend le meilleur des deux comptes sur ces affectations. Le premier bit peut être fixé à un sans appel au compteur.

**Quel gain a été mesuré face à la sélection exhaustive au même taux ?** Sur trois fichiers testés chacun avec deux réglages, les deux sélections prennent 17 tours. La construction progressive demande 184 appels au compteur et la sélection exhaustive 490. Le coût d’une interpolation demeure dans les deux cas.

## En mots simples

Certains candidats passent les contrôles déjà posés alors qu’ils violent encore des clauses. Si chacun en viole beaucoup, on peut choisir une clause qui en touche une fraction garantie, puis recommencer parmi ceux qui restent hors d’atteinte. Pour décider comment combiner les clauses choisies, il suffit à chaque étape de comparer les candidats qui satisfont toutes les clauses encore à traiter parmi celles retenues. Les vraies solutions satisfont toutes les clauses et passent toujours le nouveau contrôle. On économise des appels au compteur, mais chacun de ces appels garde son coût.

## Ce qui a débloqué

- **Familles** — construction, probabilités
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Choisir d’abord les indices qui couvrent des violations, puis fixer les bits en comparant les comptes conditionnels.
- **Sphère d’accueil** — probabilités
- **Outil** — Fixer chaque bit en comparant les deux valeurs sur les affectations sans violation dans les indices restants. — ancrage : « Pour fixer le prochain bit, seules les affectations sans violation dans les indices restant à traiter départagent ses deux valeurs. »
- **Hypothèse qui rend l’outil applicable** — Chaque fausse solution qui passe la matrice initiale doit violer une fraction garantie des clauses. — ancrage : « La matrice initiale garantit que chaque autre affectation viole au moins m/P des m clauses. »
- **Forme d’obstacle levé** — Il fallait construire un contrôle avec un nombre polynomial d’appels au compteur malgré le nombre de candidats. — ancrage : « Une sélection utilise O(m²) requêtes de zéros communs contre (2m)^P scores, ou la somme des coefficients binomiaux de m jusqu’au rang min(m,P) après déduplication. »
- **Ce que l’outil ne donne pas** — Construire le contrôle en moins de requêtes ne réduit pas la borne démontrée pour l’ensemble de la décision.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Sur une feuille de la version rationnelle, U affectations passent les contrôles actuels, dont C sont de vraies solutions. La matrice initiale garantit que chaque autre affectation viole au moins m/P des m clauses. Construire un support d’au plus P indices, puis en fixer les bits de parité, donne un contrôle qui laisse au plus (11/16)(U−C) faux survivants. Si P≥m, le facteur est 1/2. Les contrôles permanents gardent la matrice initiale. La garantie vaut encore si le préfixe a divergé de celui choisi par minimisation exhaustive. [Preuve de couverture et de contraction](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0058.md)

Pour choisir les indices, compter qui survit en satisfaisant aussi chacune des clauses sélectionnées et l’extension candidate. Choisir l’indice qui minimise ce compte. Après P pas, au plus une fraction exp(−1) des faux survivants a échappé à tous les indices. Si P≥m, prendre tous les indices directement. Pour fixer le prochain bit, seules les affectations sans violation dans les indices restant à traiter départagent ses deux valeurs. Chacune des autres passe avec probabilité 1/2 quelle que soit la valeur du bit. Fixer le premier bit à 1 sans compter, puis choisir le meilleur des deux comptes sur ce suffixe nul. Le dernier compte retenu est U après le contrôle. Rendre NON à U=0 ou OUI à U>⌊2^n α^j⌋ au tour j. Aucune étape n’a besoin de recevoir C. [Règle définitive après contradiction](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0058-reponse.md) · [[1 - Fiches de fond/66-precision-decision-compteur-de-zeros|Précision et arrêt de CYC-0057]]

Une sélection utilise O(m²) requêtes de zéros communs contre (2m)^P scores, ou la somme des coefficients binomiaux de m jusqu’au rang min(m,P) après déduplication. Sur trois DIMACS, chacun repris avec deux réglages, les deux méthodes prennent 17 tours au même taux. Elles consomment respectivement 184 et 490 appels au compteur. L’ancienne règle à 3/4 prend 26 tours et 746 appels. Le coût de chaque interpolation et celui du découpage extérieur subsistent. Le pire cas démontré pour une décision reste poly(L+n+m)·2^{O(n(log log n)²/√log n)} opérations binaires et espace polynomial. [Mesures par entrée](../../../laboratoire/07_EXPERIMENTS/CYC-0058/experience.md) · [[1 - Fiches de fond/11-sat-sous-exponentiel|Manuscrit et portée de sa formalisation]]

## Liaisons

- prolonge : [[1 - Fiches de fond/66-precision-decision-compteur-de-zeros|Combien de bits du compteur faut-il pour décider si une fibre est vide ?]] (prolonge la sélection et l’arrêt sur le nombre de faux survivants étudiés dans)
- s'appuie sur : [[1 - Fiches de fond/11-sat-sous-exponentiel|Compter les solutions de SAT en temps sous-exponentiel]] (utilise le théorème de comptage des zéros communs de la version rationnelle de)

## Liens Obsidian

- Concept : [[Concepts/Choisir un contrôle déterministe par couverture et espérances conditionnelles|Choisir un contrôle déterministe par couverture et espérances conditionnelles]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Décider la vacuité à partir de résidus et d'une borne sur les survivants|Décider la vacuité à partir de résidus et d’une borne sur les survivants]]
- Fiche d'origine, qui fait foi : [`fiches/67-selection-deterministe-des-controles.md`](../../../fiches/67-selection-deterministe-des-controles.md)
