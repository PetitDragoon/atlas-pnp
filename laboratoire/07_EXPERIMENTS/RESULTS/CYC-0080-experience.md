# CYC-0080 · Expérience

Menée par la direction le 29 novembre 2026. Les trois programmes écrits séparément par les explorateurs A, B et C ont été copiés dans `laboratoire/07_EXPERIMENTS/CYC-0080/a`, `b` et `c`, puis rejoués sans modification. Bibliothèque standard, `python3 -B`. Sorties : `CYC-0080-a.txt`, `CYC-0080-b.txt`, `CYC-0080-c.txt`, même dossier que ce rapport.

## Commandes

- A : `python3 -B cfi_wl.py tw|sol|wl|variantes|AC|cercle`, puis `python3 -B cercle_grand.py`
- B : `python3 -B tw.py`, puis `python3 -B experience.py o2|o3|wl|cercle`
- C : `python3 -B run.py`, `python3 -B extra.py`, `python3 -B complements.py`

Le programme `b/hom.py` (comptage d’homomorphismes) n’a pas été rejoué : son auteur l’avait arrêté sans résultat sur la grille 3 × 3.

## Fait élémentaire et isomorphisme

- Solution si et seulement si la somme des charges est paire, par énumération : aucun désaccord (B : 218 charges sur sept graphes connexes ; C : toutes les charges de quatre graphes ; A : comptes 2^(|E|−|V|+1) contre 0).
- Graphe non connexe : la condition porte sur chaque composante (A, B, C).
- Isomorphisme selon la parité : recherche exhaustive sans désaccord sur l’arbre et les anneaux à 3, 4, 5 sommets (B) ; échange le long d’un chemin vérifié sur la grille 3 × 3 (A, B, C).

## Premier niveau séparant les jumeaux, codage B

« c » : confond ; « s » : sépare ; « — » : non calculé.

| Graphe | tw calculée | 1-WL | 2-WL | 3-WL | Implantations |
|---|---:|---|---|---|---|
| arbres (chemins, étoile, arbre à 7 sommets) | 1 | s | | | A, B, C |
| anneaux à 3, 4, 5, 6, 9 sommets ; grille 2 × 2 | 2 | c | s | | A, B, C |
| sucette | 2 | c | s | | C |
| K4, K3,3 | 3 | c | c | s | A, B, C |
| grille 3 × 3 | 3 | c | c | s | A, B, C |
| cube | 3 | c | c | s | C |
| Petersen | 4 | c | c | c | B, C |
| grille 4 × 4 | 4 | c | c | — | A, C |
| tore 3 × 3 | 5 | c | c | — | A, B, C |
| tore 4 × 4 | 6 | c | c | — | C |

Aucun désaccord entre implantations. Dans tous les cas où un niveau sépare, ce niveau est la largeur arborescente. Dans les autres, la confusion est observée à tous les niveaux calculés, tous inférieurs à la largeur.

## Codages A et C

1-WL sépare partout : au tour 0 en A, au tour 1 en C (A, B, C, sur douze graphes en tout). En retirant les signes du codage C, on retrouve les niveaux du codage B sur l’anneau à 6 sommets, K4 et K3,3 (C).

## Variantes de cercle

| Variante | Anneaux | K4 | Grille 3 × 3 | Grille 4 × 4, tore 3 × 3 | Implantations |
|---|---|---|---|---|---|
| cercle sur les inconnues | 2 | 3 | 3 | 2-WL confond | A, B, C |
| cercle reliant les valeurs de même étiquette | 2 | 2 | 2 | 2-WL sépare | A, C |
| cercle par tous les éléments | 1 | — | 1 | — | B |

La divergence relevée à la confrontation tient à deux relations différentes : le cercle « par les valeurs » garde l’échange global des deux étiquettes, le cercle « par tous les éléments » ne garde aucune symétrie.

## Limites

- Aucun cas de largeur 4 ou plus n’a été porté jusqu’au niveau qui sépare : pour ces graphes, seule la confusion sous le seuil est observée.
- Les trois implantations viennent de la même famille de modèles.
- A compare des empreintes pour 3-WL sur K3,3 et la grille 3 × 3 ; une collision ne pourrait que fusionner des classes, donc les séparations restent sûres. B et C redonnent ces deux cas.
- Le calcul vérifie des cas ; il ne remplace pas la démonstration du seuil.
