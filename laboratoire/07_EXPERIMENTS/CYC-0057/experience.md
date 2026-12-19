# Précision du compteur · essais ciblés

Les mesures portent sur la correction de l’étape sélectionnée, sur son interface et sur les clauses des témoins. L’algorithme asymptotique du manuscrit n’a pas été exécuté de bout en bout. Aux petites tailles il prescrit d’ailleurs des replis exhaustifs. La preuve montre séparément pourquoi la famille de témoins atteint le chemin de sparsification visé à des tailles arbitrairement grandes. La borne temporelle générale est analytique. [Preuve](../../05_PROOFS/DRAFTS/CYC-0057.md) · [Énoncé figé](../../01_PROBLEM/cycle-0057/spec.md)

## Trois issues de décision

| Entrée | Variables | Clauses | Solutions | Résidu modulo 2 | Verdict exact |
|---|---:|---:|---:|---:|---|
| [Cœur unique](unique.cnf) | 3 | 4 | 1 | 1 | OUI |
| [Triplets contradictoires](triplets-zero.cnf) | 15 | 18 | 0 | 0 | NON |
| [Triplets compatibles](triplets-multiple.cnf) | 15 | 18 | 1 024 | 0 | OUI |

Toutes les clauses des deux derniers fichiers ont trois noms distincts. L’oracle indépendant évalue les clauses par colonnes de vérité et compare chaque vecteur de violations à celui obtenu en retournant le bit inactif d’un bloc. Il vérifie la normalisation, un contrôle négatif qui retourne le mauvais bit et un témoin ternaire strict à une seule solution. Les dix-huit entrées de la campagne comprennent les formes courtes jusqu’à t=5 et les formes strictes jusqu’à t=2. À t=2, les deux DIMACS stricts de 21 variables donnent 0 et 16 384 solutions. Aucun des retournements inactifs ne change leurs vecteurs de violations. [Génération](temoins.py) · [Oracle indépendant](oracle.py) · [Tables et empreintes](oracle.json)

## Toutes les observations sur un petit couple

La forme courte avec t=1 possède sept clauses. Pour chaque entrée, l’énumérateur construit l’histogramme du masque des clauses violées. Une base échelonnée réduite unique par sous-espace de F₂⁷ donne 29 212 noyaux distincts de contrôles. Le nombre de points qui passent est pair dans les deux fichiers pour chacun de ces noyaux. Les nombres entiers sont égaux dans 10 412 cas et différents dans les 18 800 autres, malgré les mêmes bits observés. Dans les contrôles du relèvement, le script construit les formes multilinéaires, développe p_ell en puissances de Y(Y−1), multiplie réellement les facteurs tronqués et vérifie le reste à l’origine. Quarante contrôles emploient quatre matrices, cinq précisions et les deux entrées. [Calcul des noyaux](controle.py) · [Relèvement](relevement.py) · [Archive déterministe](controles.json)

## Gain exact admissible

Un second banc indépendant parcourt tous les systèmes ordonnés de zéro, une ou deux équations booléennes en zéro à trois variables. Les 66 094 systèmes couvrent tous les polynômes de ces dimensions, leurs annulations et les nombres 0 à 2^b de chaque cube. Il compare l’énumération, le relèvement à précision b+1 et la variante b avec son test du système identiquement nul. Un autre contrôle fini de la sélection parcourt toutes les lignes binaires sur ses petites entrées, avec départage fixé. Les 9 114 scores sur 220 formules donnent les mêmes choix, dont 1 199 tours avec plusieurs minima. Reprendre le dernier minimum exact redonne le compte recalculé dans les 220 cas. Le banc ne reconstruit pas les codes initiaux de l’article. [Programme](precision_exacte.py) · [Résultats](precision-exacte.json)

Depuis la racine du dépôt, les trois commandes suivantes vérifient les archives sans les modifier.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0057/controle.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0057/oracle.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0057/precision_exacte.py
```
