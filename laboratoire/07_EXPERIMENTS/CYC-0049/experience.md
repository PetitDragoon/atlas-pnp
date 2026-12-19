# Retrouver et mesurer la preuve dans le fichier de clauses

Le point d’entrée de production reçoit un DIMACS et le chemin où écrire la preuve. Il réutilise les primitives de résolution et de vérification du cycle 45. Le générateur de partitions et de permutations est dans un fichier séparé. Le renommage est une bijection signée. Les littéraux de chaque ligne et toutes les lignes sont ensuite permutés. [Solveur](partage.py) · [Générateur](instances49.py) · [Vérificateur de résolution indépendant](../CYC-0045/verifier.py)

## Résultats séparés

Soit k le nombre de liaisons et g le nombre de cœurs de quinze cellules. Le minimum démontré est g sur le quotient défini dans le cycle. Le nombre d’inférences du constructeur est 40g + 16k − 1. Il calcule 40 lignes par cœur, emploie sept lignes pour chacune des 2k gardes, puis 2k − 1 résolutions sur les sélecteurs. Le constructeur atteint son minimum de *clauses quaternaires*. La longueur minimale en inférences de toutes largeurs reste indéterminée. [Démonstration](../../05_PROOFS/DRAFTS/CYC-0049.md)

| Entrée | Clauses ternaires | Quaternaires dans le cône du vide | Total d’inférences dans ce cône | Occurrences indexées à la découverte |
|---|---:|---:|---:|---:|
| k = 3, un cœur | 54 | 1 | 87 | 162 |
| k = 3, deux cœurs | 84 | 2 | 127 | 252 |
| k = 3, cœurs séparés | 204 | 6 | 287 | 612 |
| k = 3, un seul pivot interne commun | 204 | 6 | 287 | 612 |
| k = 12, un cœur | 126 | 1 | 231 | 378 |
| k = 32, un cœur | 286 | 1 | 551 | 858 |

Pour le quotient par cœurs, l’entrée contient M = 30g + 8k clauses, avec 19g + 7k variables. La première passe indexe 3M occurrences. Les 15g + 6k noms de degré deux forment 15g paires de clauses ordinaires et 2k chemins de quatre clauses. L’extrémité de degré quatre repère les sélecteurs. L’autre porte des axes de degré 15 + h dans un cœur commun à h obligations. Les signes des gardes orientent la table locale et les quinze signatures sont vérifiées. Le cycle d’interfaces est contrôlé avant la construction. Les références aux noms sont sur mots machine, avec accès moyen constant par hachage. Les visites et les parcours sont linéaires en M et la mémoire aussi. Il faut en outre lire les octets du fichier. Les 3M occurrences indexées ne constituent pas un décompte de toutes les instructions. Par exemple, pour k = 3 et g = 1, l’extraction des parties de clauses réexamine 180 littéraux, en plus des 162 indexés. Le constructeur suit six arcs d’implication pour terminer. [Compteurs de toutes les présentations](mesures.json)

Dans le témoin où un seul pivot neutre est commun, les 4k demi-cellules de ce pivot sont les seuls triples sans variable de degré deux. Leur intersection en noms de variables révèle le pivot, même si son degré coïncide avec le degré d’un axe. Les deux axes de chaque demi-cellule rattachent celle-ci au cœur adéquat. Le constructeur contrôle que chaque moitié possède un littéral d’axe déjà vrai aux valeurs de repos. Le nombre de visites demeure linéaire. Le validateur recalcule chaque résolvante et parcourt les ancêtres de la clause vide, y compris tous les axiomes.

## Banc et rejeu

Le banc couvre les 203 partitions des six obligations pour k = 3. La série supplémentaire emploie k = 3, 5, 12, 32, quatre nombres de groupes par taille et trois graines signées. Le pivot seul reçoit trois graines supplémentaires par taille. Soit 263 exécutions depuis le DIMACS, avec contrôle des DAG et de leurs cônes. Un test séparé retire chaque clause de trois DIMACS archivés et fait rechercher un modèle par le DPLL générique de CYC-0045. Le vérificateur de modèle évalue toutes les clauses conservées et le test vérifie également que la clause retirée est effectivement la seule fausse. [Banc](essai49.py) · [Contrôle des retraits](retraits49.py) · [Modèles et compteurs DPLL](retraits.json) · [Témoins archivés](temoins/)

Depuis ce répertoire, avec Python standard et les assertions actives, on peut vérifier les résultats par les commandes suivantes.

```sh
python3 -B essai49.py | cmp - mesures.json
python3 -B retraits49.py | cmp - retraits.json
python3 -B partage.py temoins/cycle3-g1.cnf /tmp/cyc49-preuve.json
python3 -B ../CYC-0045/verifier.py preuve temoins/cycle3-g1.cnf /tmp/cyc49-preuve.json
python3 -B ../CYC-0045/verifier.py preuve temoins/cycle3-pivot.cnf temoins/cycle3-pivot.preuve.json
```
