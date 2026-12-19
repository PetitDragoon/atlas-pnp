# Exploration C · Cubes de dimension trois

Synthèse du rapport de `tomographie_c`, produit dans son contexte indépendant avec le seul énoncé commun. Le rapport a été rendu avant la transmission des synthèses A et B à ce contexte.

## Objectif

Localiser un mot absent à partir des parités sur des cubes de la table du bord, puis retrouver la garde.

## Résultats connus

Sur le corps à deux éléments, la somme d’un polynôme de degré au plus deux sur un cube ayant trois directions de coordonnées distinctes est nulle.

## Approche

Si la garde inactive laisse les données libres, l’indicateur idéal des mots interdits est q(x) = (1+x_g+a)(p+Σ_{i≠g}x_i). L’absence de z ajoute l’indicateur du singleton {z}.

## Dérivation

Choisir quatre coordonnées puis, quatre fois, laisser libres trois d’entre elles. Chaque partition a un seul cube de somme impaire, celui qui contient z. Chacune des coordonnées est fixée par au moins une partition, donc l’intersection des quatre cubes impairs est {z}. Après correction, les termes quadratiques x_g x_i forment une étoile centrée en g. La différence de q dans une direction de donnée vaut 1+x_g+a, ce qui rend a, et une évaluation sur la tranche active rend p.

## Hypothèses

Table complète, branche inactive libre, omission unique et au moins quatre coordonnées. La reconstruction doit être vérifiée par comparaison avec le modèle.

## Points de rupture

Avec moins de quatre coordonnées, le choix des quatre partitions est impossible. Des défauts multiples demandent un contrôle final du désaccord.

## Références

Dérivation autonome sur le corps à deux éléments.

## Prochaine expérience

Comparer à plusieurs tailles le temps de production de la table et celui du décodage. Les partitions utilisent 4 × 2^(n−3) cubes et réutilisent les mêmes 2^n décisions de faisabilité.

## Confiance argumentée

Les parités nulles des cubes idéaux et l’intersection des quatre cubes donnent une localisation garantie sous les hypothèses. Le rapport ne contient aucune durée mesurée.
