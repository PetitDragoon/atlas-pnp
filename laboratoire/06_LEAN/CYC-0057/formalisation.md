# CYC-0057 · Collision des résidus pour les deux formules à sélecteurs

Contrôle indépendant du 28 novembre 2026. La preuve Lean établit pour tout entier naturel *t* les comptes exacts 0 et 2ᵗ des deux formules avant bourrage. Elle établit aussi que tout compteur dont le filtre dépend des valeurs de clauses donne un résidu nul sur les deux entrées à toute précision ℓ ≤ t. [Énoncé du cycle](../../01_PROBLEM/cycle-0057/spec.md) · [Preuve Lean](Residus.lean)

## Objets comptés

Pour chaque sélecteur *s*, les deux clauses sont (s ∨ x) et (¬s ∨ y). Si *s* vaut faux, leurs valeurs sont (x, 1). S’il vaut vrai, elles sont (1, y). Le changement de coordonnées (x, y) ↦ (actif, inactif) est une involution pour chaque valeur de *s*. Les théorèmes `Cyc57.coordinates_involutive` et `Cyc57.gadget_reads_active` vérifient ces deux identités.

Pour un mot donné de *t* sélecteurs, `rawCount` parcourt les quatre couples (x, y) à chaque position et somme un poids naturel arbitraire sur la liste ordonnée des valeurs des clauses. `activeCount` parcourt les deux valeurs du bit actif. Le théorème `Cyc57.rawCount_factor` établit que le premier compte vaut 2ᵗ fois le second. En choisissant le poids indicateur de la satisfaction de toutes les clauses du gadget, un seul mot actif convient. Le théorème `Cyc57.rawCount_satisfied` donne alors 2ᵗ.

## Comptes des témoins

`core` traduit les quatre clauses du cœur, `links` les implications depuis sa première variable *a* jusqu’au dernier sélecteur. `witnessCount` énumère les huit affectations du cœur, les mots de *t* sélecteurs puis toutes les paires privées. Dans l’entrée positive, la seule ligne publique admissible a (a, b, c) = (1, 0, 0) et tous les sélecteurs à 1. Dans l’entrée négative, aucune ligne publique ne convient. `Cyc57.witness_row` vérifie le compte à ligne fixée et `Cyc57.witness_count` somme toutes les lignes, y compris pour t = 0. La correspondance entre les définitions booléennes de Lean et les clauses signées de la fonction Python `formule` a été contrôlée par lecture. [Générateur des témoins](../../07_EXPERIMENTS/CYC-0057/temoins.py)

## Filtres et décisions adaptatives

Une ligne de `total` fixe le cœur, les sélecteurs et, le cas échéant, les bits de bourrage. Une requête peut utiliser la ligne entière et les valeurs ordonnées des deux clauses de chaque gadget. Par exemple, une ligne de contrôle sur le vecteur des violations se lit en complémentant les valeurs de vérité correspondantes. Un contrôle à plusieurs lignes se traduit par le poids 1 quand toutes ses équations sont vérifiées et 0 sinon. `Cyc57.total_factor` et `Cyc57.total_mod_zero` s’appliquent à toute liste finie de lignes avec *t* sélecteurs chacune.

`Cyc57.adaptive_collision` permet à chaque requête *q* d’avoir son poids et sa précision ℓ(q) ≤ t. La fonction qui, à *q*, associe le résidu est identique des deux côtés car elle est constamment nulle. Tout calcul déterministe qui reçoit cette fonction pour seule entrée donne donc la même sortie, y compris lorsqu’il choisit le contrôle suivant après lecture des réponses précédentes. Si la procédure dispose aussi du texte DIMACS, l’emploi de cette information demande un autre argument.

Dans la conversion en clauses de largeur exactement trois, chaque clause étendue est la disjonction de l’ancienne clause et de littéraux de bourrage. À bourrages fixés, sa valeur se déduit de la ligne publique et de l’ancienne valeur de clause. Cela donne l’application du théorème de filtrage par lecture de `stricte`. La preuve Lean du compte exact `witness_count` porte sur les formules avant bourrage. La traduction DIMACS, le relèvement et le coût de l’interpolation restent extérieurs au fichier Lean.

## Rejeu

Depuis la racine du projet, exécuter la commande suivante.

```sh
.outils/lean-4.24.0-darwin_aarch64/bin/lean laboratoire/06_LEAN/CYC-0057/Residus.lean
```

Lean 4.24.0, révision `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`, termine avec le code 0. Les neuf commandes `#print axioms` donnent zéro axiome pour les deux identités de coordonnées et seulement `propext`, `Quot.sound` pour les sept autres résultats contrôlés. Le fichier importe `Std`.

| Pièce contrôlée | SHA-256 |
|---|---|
| `Residus.lean` | `aa14716a2d17467ff96dd819660099e9ae752bc4938754c225dc0a7d59a4e403` |
| `temoins.py` | `4511c8ff0655e7319c7a01f8aaf587412003194b637a450a240e951215f14885` |
| `spec.md` | `17964e3dcbf8708cc5632951e92c04a1735e6f12e277ad36c477924a7e4952cd` |
