# CYC-0033 · Fermeture d’un cycle XOR

Pour tout mot booléen, il existe un état initial qui retrouve sa valeur après lecture du mot si et seulement si le mot contient un nombre pair de bits vrais. La parité est représentée par le résultat de `foldl Bool.xor` avec l’accumulateur initial `false`. La liste vide est admise. [Cible figée](cible.lean.txt) · [Preuve Lean](CycleXor.lean)

```lean
CycleXor.fermeture_iff_parite_nulle :
  ∀ xs : List Bool, (∃ s : Bool, xs.foldl Bool.xor s = s) ↔ xs.foldl Bool.xor false = false
```

Par récurrence sur la liste, inverser le bit initial inverse le résultat final. Si un parcours se ferme en partant de `true`, partir de `false` donne donc `false` à l’arrivée. S’il se ferme en partant de `false`, on dispose directement de l’égalité cherchée. Réciproquement, dès que la parité vaut `false`, ce bit fournit l’état initial témoin.

## Vérification

Le 28 novembre 2026, Lean 4.24.0 (`arm64-apple-darwin23.6.0`, commit `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`) a vérifié la source avec les avertissements traités en erreurs. Un second passage a vérifié une déclaration anonyme dont le type était lu directement dans le fichier cible et dont la preuve était le théorème ci-dessus. La commande `#print axioms` indique que le théorème ne dépend d’aucun axiome.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0033/CycleXor.lean
```

| Fichier | SHA-256 |
|---|---|
| `cible.lean.txt` | `43d8e7cad18ea459c7dfb97a4b7960d7baa863a3c678ca8db70783396e98869e` |
| `CycleXor.lean` | `c48d963bdc2f42bec61893d45088c633367c7118e2a8d7d58b61015579c00bb4` |

La formalisation porte sur le critère de fermeture de la suite d’états du cœur XOR. La traduction des clauses DIMACS en transitions, l’extension aux variables auxiliaires, la détection des domaines, les coûts du solveur et le témoin torique relèvent de la démonstration et des expériences du cycle. [Démonstration mathématique](../../05_PROOFS/DRAFTS/CYC-0033.md) · [Énoncé du cycle](../../01_PROBLEM/cycle-0033/spec.md)

Signé le 28 novembre 2026 par `lean33`, formaliseur indépendant de CYC-0033.
