# CYC-0064 · Exploration indépendante C

**28 novembre 2026.** Toutes les orientations de départ rejoignent P. On peut atteindre un état de poids 1 ou 15 en modifiant uniquement les quatorze colonnes constantes, avec des retournements horizontaux pour préparer les tours de colonne. Le profil de désaccord reste donc exactement celui du départ jusqu’à ce secteur. Le raccord du secteur à P utilise CYC-0056, dont la preuve autorise la variation du profil. [Énoncé du cycle](../../01_PROBLEM/cycle-0064/spec.md) · [Proposition CYC-0056, partie 3](../../05_PROOFS/DRAFTS/CYC-0056.md)

## Réduction

Écrivons le quadruplet de masques sous la forme `(U, U, V, V)`. Le poids égal de `U` et de `V`, et leur différence symétrique `{0, 10}`, imposent qu’une des deux colonnes appartienne à `U` et l’autre à `V`. Fixons l’une des deux affectations des colonnes exceptionnelles et posons `S = U ∩ V`. On laisse `S` parcourir tous les sous-ensembles des quatorze colonnes communes. Les départs demandés sont exactement les masques ainsi obtenus avec `|S| = 7`.

Pour un tel quadruplet, dans chaque couche `k` le bit vertical fixé demande en chaque A de colonne `a` exactement `2 − Iₖ(a)` bits horizontaux positifs, et en chaque B de colonne `b` exactement `2 − Iₖ₊₁(b)`. Les choix horizontaux admissibles sont indépendants entre les quatre couches. Le catalogue et la routine de partition de CYC-0056 énumèrent ces choix, appliquent la lecture en couche 0 et les répartissent en composantes pour les retournements de cycles simples horizontaux cachés de longueur au plus huit. Sur un support simple, passer d’un mot admissible à un autre par XOR du support impose que les bits diffèrent aux deux liaisons du support incidentes à chacun de ses sites. Le cycle est alors dirigé dans le premier mot. Le produit cartésien de quatre composantes est connexe puisque les quatre couches peuvent être réglées successivement. [Calcul repris](../CYC-0056/colonnes.cpp)

Pour chaque (a\notin S\cup\{0,10\}), un octogone parcourt en alternance la liaison horizontale de type 0 de la colonne `a` et la liaison verticale de type 3 de cette colonne, aux quatre étages. Le générateur donne huit sites distincts, une fermeture après le quatrième étage et l’absence de la liaison observée puisque `a ≠ 0`. Si les mots d’une couche avant et après le retournement diffèrent seulement sur sa liaison horizontale de type 0 en `a`, et sont admissibles respectivement pour `S` et (S\cup\{a\}), le couple de leurs composantes est retenu. Le programme calcule cette relation séparément dans les quatre couches. Une arête de quotient demande quatre couples pour **la même colonne**. Leurs quatre témoins peuvent être installés simultanément dans les classes de départ. Aux huit sites du tour, le maintien des quotas impose que les deux liaisons changées aient des bits opposés. L’octogone est ainsi dirigé et son retournement donne le quadruplet de classes d’arrivée. L’arête de quotient se relève dans les deux sens, quel que soit le représentant initial. Aucune exigence de monotonie sur la taille de `S` n’intervient.

## Vérification finie et raccord

Chaque classe de produit reçoit un numéro unique. On réunit d’abord à un sommet auxiliaire toutes les classes avec `S = ∅` ou `S` plein. Leurs états complets ont poids 1 ou 15 et appartiennent tous à la composante de P par CYC-0056. On réunit ensuite les paires reliées par le mécanisme précédent. L’appartenance au sommet auxiliaire signifie que la classe atteint au moins l’un des deux secteurs avec des mouvements effectifs. Le nombre d’états d’une classe est le produit des quatre tailles horizontales. Les classes et les masques distincts décrivent des états disjoints.

| Colonne exceptionnelle de `U` | Classes produits tous poids | Classes de poids huit | Orientations de poids huit | Classes de poids huit hors raccord |
|---|---:|---:|---:|---:|
| 0 | 73 880 | 19 126 | 249 708 928 574 | 0 |
| 10 | 70 536 | 19 902 | 935 872 198 154 | 0 |
| Total | 144 416 | 39 028 | 1 185 581 126 728 | 0 |

Toutes les orientations désignées par l’énoncé sont ainsi raccordées. La preuve traite les deux affectations séparément pour respecter la lecture en colonne 0. Elle ne borne ni la longueur des chemins, ni la hauteur après l’arrivée dans un secteur extrême, et ne tranche aucune autre famille de profils.

## Rejeu

Depuis la racine du dépôt, compiler le vérificateur puis l’alimenter avec les 256 couples du générateur. Le programme réutilise le catalogue, les partitions et le calcul de la relation entre deux couches de CYC-0056. L’ancienne fonction principale renommée est inutilisée. [Vérificateur du profil](c_colonnes.cpp) · [Générateur](../../../experiences/reseau_glace.py)

```sh
c++ -O3 -std=c++17 laboratoire/07_EXPERIMENTS/CYC-0064/c_colonnes.cpp -o /tmp/pnp64-c
python3 -B -c 'from experiences.reseau_glace import reseau; print("\n".join(f"{a} {b}" for a,b in reseau(4)[1]))' | /tmp/pnp64-c
```
