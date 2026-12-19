# Test cyclique du cas nº 16 : confrontation des programmes X et Y (3 décembre 2026)

Question figée : [QUESTION.md](QUESTION.md) (SHA-256 46605b4d…c1db90). Programme X : [x/resultats.md](x/resultats.md), à partir de l'encodage CEGAR du cycle 82. Programme Y : [y/resultats.md](y/resultats.md), écrit depuis l'énoncé seul, sans lire aucun programme existant. Les deux intervenants ne se sont pas lus.

## Verdicts

| Arité n | X | Y | Statut retenu |
|---|---|---|---|
| 3, 5, 7 | la majorité, seule solution | la majorité, seule solution | fait fini démontré (deux programmes, unicité énumérée par Y sur 2, 8 et 512 fonctions candidates) |
| 9, 11, 13, 15, 17, 19, 21 | aucune, certifiée | aucune, certifiée | **fait fini démontré** : deux programmes indépendants, preuves LRAT contrôlées chacune par deux vérificateurs, dont celui du cycle 71 |
| 23 | non atteint (65 min de calcul) | aucune, certifiée | **démontré par un seul programme**, avec certificat LRAT contrôlé et provenance des clauses recalculée par un code Python distinct ; à reproduire par un second programme |

Influences exactes de la majorité : identiques dans les deux programmes (par exemple 35/16 sous la loi uniforme et 1 120 000/531 441 sous μ_{4/9} à l'arité 7).

Contrôle de la direction : à l'arité 9, les 7 matrices du certificat de Y, recalculées par un code écrit pour ce contrôle, et l'idempotence suffisent. L'énumération de toutes les valeurs possibles sur les orbites en jeu ne laisse aucune solution.

## Mécanismes distincts, prémisse commune

- **Prémisse commune** : une variable par paire {orbite, orbite complémentaire} sous la rotation, qui impose le pliage et la cyclicité par construction ; une clause « au moins une ligne vaut 1 » par matrice à colonnes dans A.
- **X** : génération paresseuse de contraintes, enrichie des images des matrices par i ↦ a·i mod n, du raccourcissement des contre-exemples et d'une fouille de clauses courtes. La fouille suffit seule de 9 à 19.
- **Y** : formule complète pour 9 et 11 ; au-delà, la sous-famille des matrices dont trois lignes sont dans une même orbite (« triangles »), dont l'insatisfiabilité suffit.
- **Convergence** : les deux programmes réfutent avec des noyaux minuscules, de 7 à 39 clauses d'au plus trois littéraux (sauf X à 19 et 21, 147 et 1 510 matrices). La réfutation est presque de la propagation unitaire.

## Germe d'un argument pour toutes les arités (vérifié par la direction)

Avec les colonnes 00111, 01011 et 01100 posées sur une partition (X, Y, Z) des coordonnées, les cinq lignes valent 0, ¬1_X, ¬1_Y, ¬1_Z, ¬1_Z. Par le pliage, la contrainte devient : f ne vaut pas 1 à la fois sur 1_X, 1_Y et 1_Z. Quand 3 divise n et que X, Y, Z sont les classes modulo 3, la cyclicité égalise les trois valeurs, d'où f(1_X) = 0 : des clauses unitaires. Les noyaux, presque périodiques, suggèrent un argument combinatoire uniforme pour tout n impair ≥ 9. [Inférence] Il n'est pas démontré.

## Portée

- Par la proposition 6 du cycle 82, l'absence à l'arité m s'étend à tout multiple de m. Aucune symétrie pliée, idempotente et cyclique n'existe donc à une arité impaire qui a un diviseur entre 9 et 23. En arité paire, aucune fonction pliée n'est cyclique.
- Restent non couvertes les arités impaires sans diviseur entre 9 et 23 : 25, 29, 31, 35, 37, 41…
- Le contre-exemple naturel à la méthode de Banakh et Michno, des symétries cycliques à des arités impaires arbitrairement grandes, n'apparaît pas sur la plage testée. Cela ne démontre ni C2, ni la condition 2-à-1 aléatoire.

## Suite proposée

1. Démontrer l'absence pour toute arité impaire n ≥ 9, à partir des familles de matrices des noyaux. Ce serait un lemme démontrable et réutilisable, qui fermerait la voie cyclique du contre-exemple à toute arité.
2. Reproduire l'arité 23 par un second programme. Le programme X propose de construire une famille explicite de matrices à clauses courtes, d'après la forme des noyaux, au lieu de les tirer au hasard.
3. La piste « loi 4/9 » reste ouverte, avec ses deux conditions (relevé du lemme 3.6).

Coût : programme X, 245 000 tokens et environ 70 minutes de calcul ; programme Y, 231 000 tokens et quelques minutes de calcul.
