# CYC-0079 · Critique

Pièces lues : `spec`, `demonstration`, `experience`, `formalisation`, `Forcage.lean`. Calculs refaits par moi, en mémoire, sans fichier : une compilation Lean et trois énumérations Python.

## 1. Cible contre énoncé

- **Quantificateurs.** L'ordre est ∃ i j, puis ∀ x : i et j ne dépendent pas de x. Rien n'impose `i ≠ j`, ce qui est conforme. Le forçage porte sur tout x. La conclusion n'est pas affaiblie.
- **Table R.** Pour r < 4, le second disjoint est faux. Pour r = 4, l'égalité `r.val = c.val` est impossible puisque c ≤ 3. Les lignes sont donc 1000, 0100, 0010, 0001, 0011. Les littéraux 0 à 3 sont des éléments de `Fin 4`, sans repli modulo 4.
- **« Pas toutes égales ».** La négation de v₀ = v₁ ∧ v₁ = v₂ ∧ v₂ = v₃ est équivalente, par transitivité et symétrie.
- **Matrices.** `M : Fin n → Fin 5` est en bijection avec les matrices, car les cinq lignes sont distinctes.
- **n = 0.** Les colonnes sont égales par `funext`, donc `Poly 0 f` est faux : l'énoncé est vrai par vacuité. Au-delà, la cible n'est pas vide : la projection est prouvée en Lean, et le miroir trouve 1, 3, 15, 158 fonctions.
- **Normalisation.** Elle est nécessaire. Témoin : n = 1, f = ¬x₀. (P) vaut, mais la conclusion tombe. Je l'ai compilé (`example` accepté).

Aucun écart sémantique.

## 2. Preuve mathématique

J'ai vérifié ligne par ligne les quatre tables de quadruplets. Les cas limites tiennent :

- A = U : f(∅) = faux, donc on est dans le cas 1.
- B n'est utilisé que dans le cas 2, où U ∖ A habite Q_B.
- W vide est cohérent.
- On a A ∖ X ⊊ A et B ∖ X ⊊ B, car a, b ∈ X.
- Le minimum existe par le bon ordre.

Le cas 1 implique en fait A = {a}. Le Lean le prouve (`seul`) ; le papier n'en a pas besoin.

Écart de forme : le papier minimise le poids. Le Lean n'emploie que la minimalité pour l'inclusion (`Minimal`) et ne se sert du poids que pour l'existence. Les deux suffisent.

Aucune erreur trouvée.

## 3. Source Lean

- **Recherche de constructions suspectes** : `axiom`, `sorry`, `unsafe`, `native_decide`, `partial`, `instance`, `notation`, `macro`, `set_option`, `attribute`, `implemented_by`, `extern`. Aucune occurrence.
- **`open Cyc79 in`** : les `let` de l'énoncé masquent les noms globaux. Pour m'en assurer, j'ai ajouté, sans `open`, `theorem PnpCritique : <cible du spec> := @Cyc79.forcage`. Résultat : code 0, sortie vide, axiomes propext, Classical.choice, Quot.sound. Le type est bien la cible, sans argument ajouté.
- **`Cyc79.R` et `Cyc79.Poly`** (l. 8-14) reprennent mot pour mot les `let` (l. 160-161). Le `change` passe, ce qui confirme qu'ils coïncident à réduction près.
- **Compléments.** `projection_est_polymorphisme` porte sur n = 1, f = x₀. `parite_sans_derniere_ligne` utilise `castSucc`, qui donne les lignes 0 à 3. Il réécrit la condition en ligne au lieu de reprendre `Poly`, ce qui est acceptable. Il inclut la normalisation et l'absence de tout couple forçant, y compris i = j. Les deux sont conformes au compte rendu.

## 4. Portée

| Étape | Mots de R employés |
|---|---|
| L3 / `recouvrement` (avec (N)) | 0010, 0001, 0011 |
| Cas 1 | 1000, 0100, 0010, puis L3 |
| f(W) = faux | 1000, 0100, 0011 |
| Cas 2, final | les cinq |

La preuve consomme les cinq mots. Retirer un mot affaiblit (P) et renforce donc l'énoncé. J'ai fait une énumération exhaustive pour n ≤ 3, et pour n = 4 sur deux cas :

- **Sans 0011** : contre-exemple pour n = 3, la parité. Il est prouvé en Lean.
- **Sans 0010** (ou 0001 par symétrie) : contre-exemple pour n = 4. f(x) = (x₀ = 0 ∧ x ≠ 0) ∨ x = 1111, et aucun couple ne force. C'est calculé, non prouvé.
- **Sans 1000** (ou 0100) : la conclusion vaut pour n = 1 à 4. On compte 1, 3, 19, 480 polymorphismes normalisés, tous forcés. La preuve ne s'y transporte pas, car le cas 2 place A ∖ X et B ∖ X dans les colonnes 0 et 1. **Question ouverte** : le lemme vaut-il pour R ∖ {1000} ? Si oui, ce serait un énoncé strictement plus général.

**Prouvé** : le lemme H seul. **Calculé** : les variantes à quatre mots, pour n ≤ 4. **Reste au niveau 3** : les ensembles forçants disjoints, le choix compatible avec les mineurs, la réduction et la NP-dureté. C'est un sous-problème local, sans effet sur P contre NP.

## 5. Verdict

**Objections retenues** : aucune ne fait tomber le résultat.

**Écartées** :
- la négation de la chaîne d'égalités ;
- les littéraux de `Fin 4` ;
- le cas r = 4 ;
- la vacuité ;
- `open Cyc79` ;
- i = j ;
- n = 0 ;
- A = U.

**À préciser avant l'audit** :
1. Le papier (§6) doit dire que la preuve emploie les cinq mots. Il faut aussi inscrire au registre, avec le statut « calculé, n ≤ 4 », le contre-exemple sans 0010 et la question R ∖ {1000}.
2. La formule « toute la preuve de référence » est formalisée doit mentionner deux écarts de structure : la minimalité pour l'inclusion, et l'unicité du singleton dans le cas 1.
3. Ma recompilation ne remplace pas `controler-lean`. L'audit doit citer la version exacte de la cible (SHA-256 `445fdc…`).
