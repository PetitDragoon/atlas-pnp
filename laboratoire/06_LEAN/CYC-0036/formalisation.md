# CYC-0036 · Projection de l’anneau et substitution

Pour toute affectation des trois ports, l’anneau à deux attaches possède un prolongement privé exactement lorsque la garde vaut vrai ou que les deux ports attachés ont la même valeur. Lean vérifie ce résultat pour un anneau de `m + 2` sites, pour tout entier naturel `m`. Il couvre ainsi les longueurs impaires de l’énoncé. [Source Lean](Interface.lean)

| Théorème | Portée |
|---|---|
| `Interface36.projection_anneau` | Quantifie sur les deux listes de bits privés. Les égalités par site imposent `b = a`, les deux attaches fixent les deux premiers bits de `a`, et chaque arête doit satisfaire sa clause gardée. La projection vaut `g = true ∨ u = v`. |
| `Interface36.deux_clauses_iff` | La conjonction des deux clauses `g ∨ ¬u ∨ v` et `g ∨ ¬v ∨ u` exprime exactement la projection. |
| `Interface36.substitution_contextuelle` | Pour toute affectation extérieure fixée et toute lecture de ses ports, un bloc à projection exacte peut être remplacé par sa relation dans une conjonction avec un contexte qui ne dépend que de cette affectation extérieure. |
| `Interface36.substitution_anneau` | Pour toute taille `m + 2`, toute lecture des trois ports, tout contexte extérieur et toute affectation extérieure `e`, il existe deux listes privées qui satisfont le contexte et l’anneau si et seulement si le contexte est vrai en `e` et que les ports lus vérifient `g e = true ∨ u e = v e`. |

La première arête va de `u` à `v`. Le reste de l’anneau forme un chemin de `v` à `u`. La transitivité de l’implication gardée fournit la seconde clause aux extrémités. Réciproquement, pour tout triplet admis, choisir la valeur `v` sur chacun des sites intermédiaires puis copier la liste `a` dans `b` fournit un prolongement explicite. Le lemme contextuel conserve les valeurs extérieures dans les deux sens, y compris les variables du contexte situées hors de l’interface.

Le modèle Lean commence après l’identification des occurrences et le transport des littéraux vers les coordonnées sémantiques de la présentation. La reconnaissance DIMACS, la correction de cette traduction signée et les coûts de calcul relèvent des autres vérifications de CYC-0036. La formalisation est une pièce du niveau 3 visé.

## Contrôle indépendant de correspondance

Pour identifier le bloc de la démonstration à `blocAnneau`, poser `m = k − 2` et lire `g, u, v` aux ports canoniques `x₁, x₂, x₃`. L’égalité des deux listes exprime les deux implications de chaque couple privé. Fixer la tête et la deuxième entrée de `a` aux valeurs `u` et `v` exprime les quatre binaires d’attache. La première arête et le chemin de retour énumèrent les `k` implications gardées, y compris la dernière arête qui referme l’anneau. Pour `k = 3`, la liste intermédiaire contient exactement un bit. [Énoncé du cycle](../../01_PROBLEM/cycle-0036/spec.md) · [Démonstration, sections 1 à 3](../../05_PROOFS/DRAFTS/CYC-0036.md)

Le nouveau théorème `Interface36.substitution_anneau` applique la substitution contextuelle à cette projection précise. Le contexte peut, par exemple, lire tous les ports et tous les états auxiliaires du cycle XOR. Dans les deux sens de l’équivalence, son argument `e` reste identique et seuls les deux témoins privés sont quantifiés existentiellement. Les obligations sur la décision globale, la découverte du bloc, les graphes d’implications et la comparaison de coût restent traitées dans la démonstration en français et les expériences.

Contribution signée le 28 novembre 2026 par **lean36**, formaliseur indépendant du cycle, pour la comparaison ci-dessus, le théorème de composition et la vérification des quatre déclarations.

## Vérification

Le 28 novembre 2026, Lean 4.24.0, commit `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`, a accepté la source avec les avertissements traités en erreurs. L’empreinte SHA-256 du fichier vérifié est `297ec8705078814819ec1dbd48733e26dd17068732cdd19b2c5d2cbdefb3285c`. Les quatre commandes `#print axioms` ont donné la sortie suivante.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true laboratoire/06_LEAN/CYC-0036/Interface.lean
```

```text
'Interface36.substitution_contextuelle' does not depend on any axioms
'Interface36.deux_clauses_iff' does not depend on any axioms
'Interface36.projection_anneau' does not depend on any axioms
'Interface36.substitution_anneau' does not depend on any axioms
```
