# Exploration B · CYC-0071 · 29 novembre 2026

## Objectif

Classer tous les décagones simples cachés selon leurs cordes et leurs chemins extérieurs. Éprouver la simulation sous toute orientation compatible par une recherche d’orientations défavorables. Contexte reçu par B de la famille Codex : énoncé, carte des obligations et dépendances des cycles antérieurs.

## Résultats connus

CYC-0056 compte 5 166 décagones cachés. Pour une orientation complète, son décagone historique a distance quatre. La quantification sur son extérieur et la possibilité de simuler tout décagone sans limite de longueur de trajet restent à examiner.

## Approche

Pour un décagone dirigé, prendre un chemin caché simple P de longueur k dont seules les deux extrémités appartiennent au décagone. Si ses arcs complémentaires ont longueurs a et 10 − a, la condition de longueur est k + max(a, 10 − a) ≤ 8. Quand P est dirigé, on peut choisir le premier des deux arcs en fonction de son sens. Pour neutraliser les petits détours, chercher des orientations sur les 256 arêtes puis vérifier exhaustivement leurs voisinages pertinents. La recherche a utilisé CaDiCaL, la vérification des mots produits utilise seulement Python et le générateur du réseau.

## Dérivation

**Lemme.** Si P va de u vers v, le premier cycle est P suivi de l’arc du décagone allant de v vers u. Après son inversion P va de v vers u, et l’autre arc, intact, va de u vers v. Le deuxième cycle est donc dirigé. Les deux inversions rendent à P son sens initial et inversent chaque arête du décagone exactement une fois. Lorsque P est une corde cachée, l’un de ses deux sens est toujours disponible. La bipartition et l’absence de carré imposent ici deux arcs de longueur cinq pour une corde. Une corde d’étiquette 0 est inutilisable. Pour deux et trois arêtes, l’orientation du chemin tout entier est une hypothèse supplémentaire.

**Recensement.** Le parcours part du site minimal et garde le sens dont le deuxième site est inférieur au dernier. Pour les chemins, les deux extrémités ont des indices croissants dans le circuit et le parcours ne visite aucun site intermédiaire de ce circuit. Le tableau indique les longueurs cachées réalisables géométriquement, avant de lire les flèches.

| Cordes dans le graphe complet | Aucun chemin | 1 seul comme longueur | 2 seul | 3 seul | 1 et 2 | 1 et 3 | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Au moins une corde cachée | 0 | 739 | 0 | 0 | 912 | 738 | 2 389 |
| Seulement l’observée 0 | 1 | 0 | 4 | 4 | 0 | 0 | 9 |
| Aucune corde | 374 | 0 | 2 022 | 372 | 0 | 0 | 2 768 |

Sur les 2 777 supports dépourvus de corde cachée, 2 402 ont au moins un chemin extérieur caché de longueur deux ou trois, et 375 n’en ont aucun. Le calcul de toutes les paires de mouvements courts ayant le bon XOR retrouve 375 supports sans paire. Compter uniquement les chemins ne donne toutefois pas le nombre de paires sur chaque support. Quatre supports ont deux chemins et trois paires, et 180 supports ont trois chemins et cinq paires.

**Classification de portée uniforme.** Pour chaque support, les trois propriétés suivantes sont équivalentes sur ce réseau avec cette lecture : posséder une corde cachée, pouvoir simuler sous tout extérieur en au plus deux pas, pouvoir simuler sous tout extérieur en au plus quatre pas. L’implication vers deux pas suit du lemme, puis deux implique quatre. L’implication réciproque dispose d’un mot complet distinct par ligne du fichier `b_temoins.tsv` pour chacun des 2 777 supports restants, les mots pouvant coïncider d’une ligne à l’autre. Pour chaque mot x, le vérificateur recalcule les deux-deux, la lecture, la direction du décagone D, la cible y = x XOR D et la liste des 250 hexagones et 653 octogones cachés. Un premier pas m doit être dirigé en x, et par réversibilité un dernier pas n doit être dirigé en y. Les chemins de deux pas imposent D XOR m court. Trois pas imposent D XOR m XOR n court. Pour quatre pas, on indexe toutes les paires de masques distincts j, k dont le XOR vaut D XOR m XOR n et on teste les deux ordres dans l’état x XOR m. Aucune paire ne peut démarrer. Deux pas médians identiques s’annuleraient et laisseraient deux pas. La vérification traite tous les premiers et derniers mouvements, y compris ceux qui s’éloignent du décagone.

**Décagone historique.** Sur les mêmes dix étiquettes que CYC-0056, le mot suivant a distance exactement cinq.

```text
3333333393333333363536535539663333339333333633333633533533593533
```

Les deux boules fermées de rayon deux ont 3 970 et 3 794 états, avec intersection vide. Les cinq cycles légaux et l’égalité finale sur les 256 bits figurent dans `b_verifier.py`. Leur existence ne couvre pas tous les autres extérieurs.

**Deuxième support.** Le décagone (1, 12, 13, 8, 9, 4, 7, 193, 192, 3), dirigé dans le mot ci-dessous, est à distance exactement sept de son inversion.

```text
3333333333333339333333333333333a333333333333333a36653666555366c3
```

Les boules fermées de rayon trois ont 137 379 et 147 621 états et sont disjointes. Une trajectoire de sept cycles vérifiée séparément atteint la cible. Le vérificateur conserve l’ordre et les étiquettes des sept pas.

## Hypothèses

Le réseau simple biparti est celui de `reseau(4)`. Le bit e, compté depuis le poids faible, vaut un pour A vers B. Un cycle ordonné est dirigé quand ses bits valent un exactement sur les positions paires ou sur les positions impaires. Sur un décagone plus longuement décomposé par un chemin, la garantie locale se transporte aux deux cycles fils s’ils entrent dans le plafond ou disposent eux-mêmes d’une simulation exacte dans l’état où leur inversion devient nécessaire.

## Points de rupture

La classification tranche une borne uniforme de quatre pour chaque support, et la distance sept exclut aussi un plafond universel de six pas sur l’ensemble des supports. Ces témoins laissent ouverte la simulation sans borne de nombre de pas pour toutes les orientations. Un seul chemin extérieur non dirigé peut déjà faire échouer son utilisation directe. Les détours qui rendent le chemin dirigé peuvent dépendre des flèches éloignées. Le résultat positif sur les cordes n’implique que les décompositions dont les deux cycles fils sont ensuite pris en charge.

## Références

[Énoncé figé](../../01_PROBLEM/cycle-0071/spec.md) · [Carte des obligations](../../01_PROBLEM/cycle-0071/carte.md) · [Orientation historique et quatre pas](../CYC-0056/a.md) · [Générateur](../../../experiences/reseau_glace.py) · [Catalogue géométrique](b_supports.py) · [2 777 orientations](b_temoins.tsv) · [Contrôle indépendant des orientations et des chemins](b_verifier.py) · [Recherche de témoins](b_chercher.py).

## Prochaine expérience

Pour dépasser les obstructions de profondeur, fixer le décagone historique et chercher une famille de réorientations de son extérieur qui réalise un chemin court dirigé et reste réversible après inversion du décagone. Faire varier les liaisons extérieures laissées libres et mesurer quels motifs échappent au certificat.

## Confiance argumentée

Le comptage canonique, les tests de légalité et l’intersection des boules sont reproductibles avec `python3 -B laboratoire/07_EXPERIMENTS/CYC-0071/b_verifier.py`. Les 2 777 témoins sont contrôlés individuellement. Le vérificateur ne fait appel ni à un solveur SAT ni aux symétries qui ont accéléré la recherche de candidats. La question de connexité globale demeure ouverte.
