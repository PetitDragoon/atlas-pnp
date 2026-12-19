# CYC-0079 · Audit

**Verdict : niveau 4 recommandé pour le seul lemme de forçage du cycle. Décision : poursuivre.** Aucune objection ne fait tomber le résultat. Deux réserves de rédaction restent à corriger.

## Recompilé (Lean 4.24.0, binaire 9544be23…b437, en mémoire)

- Source seul, avec `-DwarningAsError=true` : code 0, sortie vide. SHA-256 recalculé : 5ba4a391…4cce, conforme au reçu.
- Source, suivi de `theorem Verif : <cible> := @Cyc79.forcage` (sans `open`) et de `#print axioms Verif` : code 0. Axiomes : propext, Classical.choice, Quot.sound.
- Cible seule (`def C : Prop := …`), sans le source : elle s'élabore.
- `#eval` de la table : 1000, 0100, 0010, 0001, 0011. Les littéraux 0, 1, 2, 3 de `Fin 4` valent bien 0, 1, 2, 3.
- Deux `example` de mon cru sont acceptés. Pour n = 0, l'hypothèse (P) est fausse pour toute f. Pour n = 1, la projection satisfait (P) sous la forme exacte de la cible.
- Recherche de `axiom`, `sorry`, `admit`, `unsafe`, `native_decide`, `partial`, `instance`, `notation`, `macro`, `syntax`, `elab`, `attribute`, `@[`, `set_option`, `extern`, `implemented_by`, `opaque`, `local`, `scoped`. Seule occurrence : `open Cyc79 in` (l. 157). Elle est inoffensive : les `let` masquent `Cyc79.R` et `Cyc79.Poly`, et `Verif` est accepté sans `open`.

## Recalculé (Python, programme indépendant)

- Fonctions satisfaisant les hypothèses de la cible, pour n = 0 à 4 : 0, 1, 3, 15, 158. Elles vérifient toutes la conclusion.
- Retrait de chaque mot de R, pour n ≤ 3 : seul le retrait de 0011 fait tomber la conclusion, à n = 3. Le contre-exemple sans 0010 pour n = 4, donné par la critique, n'a pas été recalculé.
- La sortie de `lire … cible-lean` fait 575 octets, saut de ligne final compris. Son SHA-256 vaut 445fdc2356a48010e7e255882baa845e9b5553b96eb783ee82511290245c7368. Sans ce saut de ligne, on obtient c4f4b7a4…f4d6.

## Seulement lu

J'ai lu `spec`, `demonstration`, `critique`, `experience` et `formalisation`. J'ai aussi lu le reçu : sa version, ses axiomes et ses trois empreintes concordent avec mes calculs.

## Adéquation

La cible a la forme ∀ n ∀ f, (P) → (N) → ∃ i j, ∀ x. Les indices i et j précèdent x, et rien n'impose i ≠ j. `Nat` contient 0, et f est quelconque. Les colonnes s'écrivent `fun i => R (M i) c`. `M : Fin n → Fin 5` correspond bijectivement aux matrices, car les cinq lignes sont distinctes. La négation de la chaîne v₀ = v₁ ∧ v₁ = v₂ ∧ v₂ = v₃ équivaut à « pas toutes égales ». **La cible est équivalente à l'énoncé**, au codage près : coordonnées 0..n−1, 1 représenté par `true`.

## Preuve mathématique

Dans les quatre quadruplets, S₀, S₁ et S₂ ∪ S₃ sont disjoints et couvrent U. Les inclusions strictes viennent de a, b ∈ X. AUX conserve la contrainte B ⊆ U ∖ A. Je n'ai trouvé aucune lacune.

## Réserves

1. Dans le cas 1, le Lean suit une autre voie que le papier : minimalité pour l'inclusion, puis A = {i}, puis recouvrement. La phrase « toute la preuve de référence est formalisée » est donc inexacte : c'est l'énoncé qui est formalisé, par une preuve voisine. Elle est à corriger.
2. Les lemmes privés reposent sur `autoImplicit` pour `n`. C'est bénin, mais fragile.
3. Je n'ai pas exécuté `controler-lean` : j'ai seulement lu son reçu.

## Ouvert, non formalisé

Restent hors du niveau 4 :
- la borne sur les ensembles forçants disjoints ;
- le choix compatible avec les mineurs ;
- la réduction et la NP-dureté de (R, NAE₄) ;
- la légitimité de la normalisation dans CYC-0078 ;
- l'antériorité ;
- la question R ∖ {1000}.

C'est un sous-problème local, sans conséquence sur P contre NP.

## Attestations

Source — OK. Preuve autonome : aucun théorème externe n'est invoqué, seul `Std` est importé.
Logique — OK. Cas 1 et 2, L2 à L5 et AUX relus : disjonction et couverture sont respectées, l'ordre ∃ i j puis ∀ x est conservé, et le noyau confirme.
Hypothèses — OK. Pour n = 0, (P) est fausse (mon `example`). Le cas i = j est permis et sert au cas 1. La normalisation s'écrit `f (fun _ => false) = false`.
Contre-exemple — OK. Non-vacuité : projection pour n = 1, et 1, 3, 15, 158 fonctions. Nécessité : parité sans 0011. Cas dégénérés examinés : A = U, W vide, n = 0.
Formalisation — OK. Lean 4.24.0 (797c613e), `Cyc79.forcage`, source 5ba4a391f4b750ea3022718a863b9e3f0a978a117b3dba683e7e11ef5a994cce. Recompilé avec warningAsError : code 0. Axiomes : propext, Classical.choice, Quot.sound.
Correspondance — OK. Cible SHA-256 445fdc2356a48010e7e255882baa845e9b5553b96eb783ee82511290245c7368, `Verif` accepté. Ordre ∀ n ∀ f, (P) → (N) → ∃ i j ∀ x, tout n ≥ 0. Table R conforme, chaîne niée équivalente à « pas toutes égales », vacuité pour n = 0, i = j permis. Équivalence établie.
