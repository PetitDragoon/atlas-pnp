# CYC-0067 · Audit

C-427 et son maillon local (1) sont admis. Aucune source externe consultée.

## 1. Écart exponentiel

**Redémontré.** Codes w = e0^r1, un par longueur N ≥ |e|+1, décodés par le dernier 1. Chaîne L(y_i) = a_{i+1}, L(y_h) = 1 − a_N. Si tout indice de [N, h] est facile, (1) donne a_N = … = a_h = 1 − a_N. Aucun point fixe requis : L vaut pour toutes les machines, puis viennent W, M_A et son code e. Budgets : 2^{7(i+1)} à l'intérieur, 2^{2^{7N}+O(N)} ≤ 2^{O(h)} au terme pour h = 2^{9N} ; la source reste dans NE. Version tronquée, redémontrée aussi : b(N) = O(N·2^N), inversion en 2^{b(N)+O(N)}, d'où [N, N·2^N].

Ordre : ∃W, d, K ∀(A, T) ∃N₀ ∀N ≥ N₀. W précède le solveur. N₀ dépend de |e_A|, de la constante de temps de M_A face à l'horloge 2^{7t} et du seuil de (1) ; de T seulement à travers A.

**Réserves.** (i) Le langage est une variante, pas le W de C-427 ; le tableau écrit « W ». (ii) **Lu seulement** : (1) est appliqué par tranche à une source d'exposant de temps plus grand. Le temps O(2^{6n}) et la sûreté de M_A ne doivent pas en dépendre. L'auteur laisse lui-même ces budgets « à contrôler ».

## 2. Écart polynomial

**Devinette bornée, redémontré.** L'énoncé (3) et la disjonction de la formalisation sont corrects ; inversion en 2^{A_k N^k log N + O(N)}. W_k ne dépend pas du solveur. H_k équivaut à plafonner la borne à min{B(n), n^k}. **Erreur de portée** : k = 1 est vide, car n < 2n − 1 ≤ C_W(dn) toujours. Il faut k ≥ 2, ou un plafond cn avec c ≥ 2.

**Solveur quasi polynomial, redémontré.** 3-CNF de taille 2^{O(N)}, décidée en 2^{O(N^q)}, terme ⌈N^q⌉ ; q = 1 donne chaque longueur. Précision : l'ensemble source ne dépend que de q ; sa machine NE, donc W, d et K, dépendent de A.

**Facteur logarithmique.** Compte p^m exact ; il limite l'énumération, pas le résultat.

## 3. Limite

**Redémontré.** Le plus petit b_j ≥ N vérifie b_j ≤ 2^{N−1} ; le terme suivant 2^{b_j} dépasse (b_j+1)^c. Cela montre seulement qu'une propriété d'espacement n'entraîne pas l'autre pour des ensembles d'indices abstraits. Aucune source ne réalise cette suite. L'écart polynomial à borne entière n'est ni réfuté ni barré.

## 4. Toute longueur

**(a) Redémontré.** H_S et la contraposée de (1) pour M_A donnent la borne finalement. NE = coNE donne H_S par le complément de l'acceptation sous horloge sur codes bourrés. De mémoire, non vérifié : H_S est une hiérarchie non déterministe presque partout, ouverte, avec oracle contraire (Buhrman–Fortnow–Santhanam, 2009).

**(b) Redémontré.** O(s²) par ligne, Θ(s log s) lignes, soit O(s³ log s) variables et clauses. Requêtes NP de préfixe bourrées, 2^{O(n)} hors oracle : V_A ∈ E^NP. À v = u(n), exactitude et délai donnent une table de complexité > s. V_A dépend de A, pas de T. **Réserve** : « essentiel » est excessif. E^NP peut calculer le plus grand v ≤ 2^n où A s'arrête partout en 2^n pas, ce qui supprime le champ. Remarque : un circuit universel de Valiant ramènerait le test à O(s² log² s), donc l'exposant à 1/2.

**(c) Redémontré.** a < 1/2 suffit au dénombrement ; test Σ₂ en taille de table ; P = NP le rend polynomial ; F ∈ E, fixé avant le solveur. Résultat classique (Kannan), pas un transfert.

## 5. Portée

Le tableau ne dépasse pas le démontré, sauf trois libellés : « W » pour une variante, « transfert démontré » pour la ligne inconditionnelle, « k ≥ 1 ». Le cycle n'établit aucune impossibilité. La borne entière à toute longueur dans E^NP reste ouverte ; seules des hypothèses suffisantes (H_S, NE = coNE, P = NP) sont données.

## 6. Niveau et décision

**Niveau 3** pour l'écart [N, N·2^N] de la variante, la devinette bornée (k ≥ 2), les bornes par dénombrement et la suffisance de H_S, sous réserve de (1). **Décision : poursuivre**, après correction des libellés.

Objections résiduelles : inscrire (1) comme lemme par tranche, uniforme en l'exposant de la source ; contrôler les attributions.
