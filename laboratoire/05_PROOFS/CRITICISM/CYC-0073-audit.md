# CYC-0073 · Audit

Périmètre : `spec`, `formalisation`, tableau de `experience`. `demonstration` et `critique` non lues. Calculs avec mon propre code, en mémoire.

**Verdict.** Aucune erreur trouvée dans le théorème corrigé. Les réserves sont documentaires et de procédure.

## 1. Point central — redémontré

U a quatre valeurs propres distinctes, donc U^ℓ = Σ λ_k^ℓ P_k pour tout ℓ ≥ 0 avec Σ P_k = I : évaluer Σ c_μ μ^ℓ en zéro revient à poser U⁰ = I. Chaque groupe porte alors un seul couple (a_g, b_g) et les clauses ne lisent que a_g. Les copies d’une variable coïncident ; (¬u∨¬u∨¬u) devient u = 0, (v∨v∨v) devient v = 1. La jonction impose b_g = a_{g+1} et la mixité de (a_g, a_{g+1}, a_{g+2}). La suite cyclique (x_i, 0, 1) rend toute fenêtre mixte, fermeture comprise, même à trois groupes. Donc Z(0) = #F.

Cas limites : occurrence unique, variable absente (marque libre, facteur 2 correct), littéral répété (une marque par occurrence), q = 1 (cercle contracté de 3 positions, sans objet puisque zéro est formel ; les instances appelées ont N ≥ 7). Aucun ne casse.

## 2. Recalculé

Transfert validé contre l’énumération brute jusqu’à N = 21 (sept cas, aucun écart).

| Formule | s | #F | Multiples de 6 | Récurrence minimale |
|---|---|---|---|---|
| x∨x∨x | 6 | 1 | 1, 13 appels | 1, ordre 52, 114 valeurs |
| q=1 sans clause | 4 | 2 | 2, 9 appels | 2, ordre 27 |
| (x)∧(¬x) | 9 | 0 | 0, 19 appels | 0, ordre 88 |
| x∨y∨y | 9 | 3 | 3, 19 appels | 3, ordre 90, 186 valeurs |
| (x∨y∨y)∧(¬x∨¬y∨¬y)∧(x∨x∨¬y) | 15 | 1 | 1, 31 appels | non tentée |

Il faut 2s+1 valeurs de ℓ avec l’annulateur de Lucas ; sans le spectre (Berlekamp–Massey), deux fois l’ordre. L’évaluation directe à U⁰ = I redonne #F partout. Mes Z(1), Z(2) coïncident avec `experience` (78, 1048 ; 1282, 64806 ; 324, 17186). (x)∧(x) et (x)∧(¬x) donnent tous deux Z(1) = 324 = tr(U¹²) : un seul appel ne suffit pas.

## 3. Produits et inversibilité

Recalculé : 4, 10, 19 produits pour s = 1, 2, 3, puis exactement 12s−18 pour s de 4 à 15. Redémontré : 4s−6 couples (signe, exposant) par résidu cubique. C’est une borne : l’ordre minimal observé est parfois inférieur (52 contre 54, 27 contre 30), conforme à « avant annulation ». Aux multiples de six, les 2s+1 bases φ^{6h} sont réelles et distinctes ; Vandermonde inversible, Q(0) = −1.

## 4. Appartenance et réduction — redémontré

n unaire est nécessaire : sans clause, le compte dépasse 2^{n/2}, sortie exponentielle si n est binaire. La réduction est de Turing, non adaptative, signée. Elle ne peut pas être parcimonieuse : toute instance a un modèle (blocs alternés, Hall). Tailles : N ≤ 3q + 6s(2s+1), coefficients d’environ 2s² bits (88 mesurés pour s = 6, 500 pour s = 15).

## 5. Frontière

Largeur arborescente : redémontré, argument standard. Croisements : redémontré (triangulation, voisins circulaires, 9+3d), mais corollaire du premier. Planarité : caractérisation redémontrée (cordes en conflit formant C_n, biparti exactement si n pair ; prisme 3-connexe, clauses monoparité). Le comptage planaire est bien laissé ouvert.

## 6. Nouveauté — lu

« La priorité bibliographique de la réduction reste indéterminée. » Phrase claire, mais placée dans la réponse au contradicteur, pas dans l’énoncé autonome.

## 7. Niveau et décision

**Niveau 3** pour R1 à R3. **Décision : poursuivre.**

Réserves :
- Attributions non contrôlées (Valiant, Dyer–Greenhill, Hall, fiche CYC-0037).
- Pièce `confrontation` absente : les trois explorations ne sont pas attestées.
- `demonstration` non lue : l’audit porte sur les énoncés de `formalisation`.
- Le bloc de trois de l’argument de Hall doit être alterné (010 ou 101).
- Deux des trois dispositions polynomiales de CYC-0037 restent sans preuve ici.
- Aucun Lean.
