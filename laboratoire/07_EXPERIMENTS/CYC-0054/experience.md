# Retrancher chaque axiome hors des cercles

La première base contient les quatre paires de signes possibles sur deux variables x et y. Chaque clause interdit une affectation différente. Retirer la première, la deuxième, la troisième ou la quatrième dans l’ordre `++`, `+−`, `−+`, `−−` autorise respectivement `00`, `01`, `10`, `11`. La deuxième base est la chaîne `(x), (¬x ∨ y), (¬y)`. Les témoins critiques sont respectivement `00`, `10`, `11`. La dernière base contient uniquement la clause vide, qui reçoit le même encodage que les autres obligations. Sa garde finale est l’unité `¬t`.

| Base | Partage (indices à partir de 1) | Axiomes | Modèles de retrait contrôlés | Quaternaires distinctes du cône | Résolutions dans le cône construit |
|---|---|---:|---:|---:|---:|
| Quatre binaires | {1,2}, {3,4} | 76 | 76 | 2 | 111 |
| Quatre binaires | Pivot commun | 136 | 136 | 4 | 191 |
| Chaîne avec unités | {1,3}, {2} | 72 | 72 | 2 | 103 |
| Chaîne avec unités | Pivot commun | 102 | 102 | 3 | 143 |
| Singleton vide encodé | Un cœur | 34 | 34 | 1 | 47 |
| Singleton vide encodé | Pivot de l’unique cœur | 34 | 34 | 1 | 47 |

Les quatre premières lignes totalisent 386 retraits. Les deux dernières ajoutent 68 vérifications du cas limite. Pour un seul bloc les deux définitions donnent des instances isomorphes. L’archive contient six formules, six réfutations complètes et les 454 affectations. Dans `modeles_positifs`, la liste en position i, numérotée depuis zéro, donne toutes les variables vraies lors du retrait de l’axiome en position i. Toutes les autres variables déclarées sont fausses. [Archive des certificats](certificats.json)

## Rejouer

Depuis la racine du projet, `python3 -B laboratoire/07_EXPERIMENTS/CYC-0054/verifier_extension.py` relit l’archive. L’option `--reconstruire` refait les DAG par partage du circuit local et élimination des variables de la base, puis recherche à nouveau tous les modèles de retrait avec le DPLL. Le plan de construction est fourni au constructeur des DAG. Le DPLL reçoit seulement le nombre de variables et les clauses restantes. Le vérificateur de CYC-0045 recalcule indépendamment les résolvantes, le cône, son coût et la satisfaction de toutes les clauses conservées. Le pilote exige aussi que le modèle falsifie exactement l’axiome retiré. SHA-256 de l’archive vérifiée : `f74ae2ef1317b5a3ca9597bb73dbda99aba757ad8ab686df8ab49985a789a27e`. [Pilote](verifier_extension.py) · [Vérificateur indépendant](../CYC-0045/verifier.py)

Le nombre de résolutions dans le tableau décrit uniquement les DAG archivés. La preuve établit séparément l’optimalité de la colonne des quaternaires pour toute base et toute partition admises. [Preuve générale](../../05_PROOFS/DRAFTS/CYC-0054.md)
