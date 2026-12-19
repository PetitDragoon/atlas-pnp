# Le coefficient de l'ancre sur un cycle impair

L'équation d'incidence d'une couche donne sur une orbite la suite de coordonnées booléennes v(i). À chaque pas, la coordonnée est conservée si le coefficient b de l'ancre est faux, et inversée s'il est vrai. Pour tout k naturel, la proposition gelée affirme qu'une telle récurrence sur 2k+1 arêtes, avec v(2k+1)=v(0), impose b=faux. Lean raisonne par paires d'arêtes puis utilise l'ultime arête. La récurrence est requise seulement sur les arêtes du cycle fini. L'énoncé vaut aussi pour k=0.

Lean 4.24.0 accepte la déclaration `ToreCroissant.ancre_nulle` avec les axiomes standard `propext` et `Quot.sound`. SHA-256 de la source `ba561f48bfaee1e2ae244708306c5a4523e11f7cc115888ca95e17e460606a9e`. SHA-256 de la cible `f0267199347f0aaee8aeac07f4e5df086a1e1680b2d02b46e3350a9575cc47eb`. La classification des ancres, l'identification des classes, les coûts et les comptages relèvent du manuscrit et de son audit. [Cible](cible.lean.txt) · [Source](CycleImpair.lean) · [Manuscrit](../../05_PROOFS/DRAFTS/CYC-0030.md)

## Attestation du formaliseur indépendant

Le 28 novembre 2026, j'ai reconstruit la preuve à partir de la cible avant de lire le prototype. Ma preuve procède par récurrence sur k. Lorsque k = 0, une unique inversion contredit la fermeture. Au pas de récurrence, les deux dernières transitions composées restituent leur valeur de départ pour chacun des deux choix de b. Leur suppression laisse un chemin fermé de longueur 2k+1 auquel s'applique l'hypothèse de récurrence. Lean 4.24.0 a accepté cette preuve avec les avertissements traités en erreurs.

J'ai ensuite contrôlé le prototype de la direction. Son invariant porte sur toutes les positions paires du chemin. J'ai fait vérifier par Lean la déclaration anonyme obtenue en donnant à `ToreCroissant.ancre_nulle` le type lu directement dans `cible.lean.txt`. Le noyau a accepté cette déclaration et `#print axioms` a retourné exactement `[propext, Quot.sound]` pour le théorème déposé. J'adopte la source identifiée par l'empreinte ci-dessus pour le dépôt de formalisation.

Signé le 28 novembre 2026 par `lean30`, formaliseur indépendant de CYC-0030.
