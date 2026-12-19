# CYC-0030 · Découverte, certificats et proportion du fichier entier

### Générateur de CYC-0019

Chaque expérience part du constructeur historique. Dans la présentation masquée, la campagne remplace les binaires par le gadget de CYC-0021 avec une paire de noms commune au bloc, une autre à la clique et déduplication propre à chaque zone. Le décor gardé est ajouté ensuite. A et B sont les deux couplages d'un cycle de t noms, avec des égalités sur toutes les arêtes sauf la fermeture, qui impose une inégalité. Chaque système accepte une valuation et utilise les t noms. Leur réunion impose à la fois l'égalité et l'inégalité aux extrémités. Chacun compte t occurrences binaires, y compris pour t=2 où une garde active une égalité et l'autre l'inégalité sur la même paire.

Le même détecteur de CYC-0028 lit les clauses d'un véritable fichier DIMACS sérialisé, sans paramètre sur H, les gardes ou le bord. Après son retour, l'évaluateur identifie H parmi les candidats, retrouve le certificat émis, recommence la vérification sur H fourni et évalue le signe du témoin à chaque indice brut. Le certificat doit contenir exactement les dp² arcs d'origine et le pont. Une permutation de noms accompagnée d'inversions de polarité, du mélange des clauses et de leurs littéraux, donne une deuxième présentation de chaque fichier. Le contrôle rétablit les indices canoniques après la permutation. [Campagne exécutable](croissance.py)

| n | p | Noms de H | Noms frais communs | Clauses par système | Brut, retirées / fichier entier | Masqué, retirées / fichier entier |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 5 | 25 | 2 | 2 | 251 / 904 (27,77 %) | 251 / 1 597 (15,72 %) |
| 4 | 7 | 49 | 8 | 8 | 687 / 2 747 (25,01 %) | 687 / 4 866 (14,12 %) |
| 5 | 11 | 121 | 12 | 12 | 2 179 / 11 970 (18,20 %) | 2 179 / 21 891 (9,95 %) |

Les trois tailles ont donné 1 742, 4 594 et 13 699 sondes pour le brut, et 3 920, 10 051 et 32 671 pour la présentation masquée. Les douze reçus de ce répertoire, nommés mesure-n-p-t-présentation-graine, conservent notamment la liste exacte des indices, l'affectation du domaine, le nombre de noms et les tours. Le suffixe 0 désigne la présentation canonique, 3007 la présentation signée. [Brut à 121 noms cachés](mesure-5-11-12-brut-0.json) · [Masque à 121 noms, renommé](mesure-5-11-12-masque-3007.json)

### Vérification des ancrages

Le contrôle séparé parcourt les tailles n=3 à 18. Il reconstruit les valuations de toutes les portes pour les données sans zéro ou avec un zéro, complétées de la garde fausse lorsque n est pair. Il vérifie les affectations sur les clauses de la chaîne et vérifie par propagation la reconnaissance des unités sur la chaîne et la clique restreinte aux ports. Il recompte les clauses et les littéraux signés qui survivent à la déduplication du masque. Un témoin avec A=(w) et B=(¬w) donne deux certificats distincts au détecteur. [Script](ancres.py) · [Reçu](ancres.json)

### Pas assignés librement

Dans ces expériences, tous les noms, les portes, la clique et les gadgets respectent les mêmes contraintes. Seule l'affectation des pas est changée par rapport à l'ordre du générateur. Les pas des ancres non forcées sont tous horizontaux, ceux des ancres forcées verticaux. Les deux vecteurs de base sont présents. Les systèmes de gardes utilisent la même construction des deux couplages. Chaque configuration est soumise à CYC-0028 et à la variante qui conserve entière une clause contenant une unité acquise. Les deux reçoivent le même DIMACS entier, dans sa présentation canonique puis sous une permutation signée de graine 3019. [Comparaison et export DIMACS](directions.py) · [Reçu contradictoire](directions.json)

| n, p, t | Résultat CYC-0028 sur H | Résultat de la variante | Brut, retirées / total | Masqué, retirées / total |
|---|---|---|---|---|
| 3, 11, 4 | 11 droites de 11 noms, aucune certifiée | H de 121 noms découvert et certifié | 1 211 / 9 884 (12,25 %) | 1 211 / 18 689 (6,48 %) |
| 4, 13, 8 | 13 droites de 13 noms, aucune certifiée | H de 169 noms découvert et certifié | 2 367 / 19 247 (12,30 %) | 2 367 / 36 306 (6,52 %) |

Le même H fourni au vérificateur, après la recherche, couvre exactement ces occurrences dans chacun des deux fichiers et sous les renommages. Le rejet de chaque droite s'explique sur les **occurrences brutes**. Les deux arcs verticaux entrant et sortant d'un de ses points imposent, après restriction à cette droite, des unités de signes opposés. Le pont exige par ailleurs que le témoin soit vrai en son point d'attache, dans la numérotation d'origine.

### Reproduction

Depuis la racine du projet, les commandes suivantes rejouent les reçus. La dernière paire de commandes permet aussi de tester la variante depuis un DIMACS livré seul à son interface.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0030/croissance.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0030/ancres.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0030/directions.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0030/directions.py --emettre-temoin > /tmp/cyc0030-directions.cnf
python3 -B laboratoire/07_EXPERIMENTS/CYC-0030/directions.py --cnf /tmp/cyc0030-directions.cnf
```
