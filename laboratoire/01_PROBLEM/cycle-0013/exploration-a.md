# Exploration A · Différence de relations

Synthèse de la réponse du contexte indépendant `tomographie_a`, établie d’après le retour reçu par la direction. L’exploration a reçu l’énoncé commun et l’appui bibliographique.

## Objectif

Déterminer si une fibre de la relation projetée coïncide avec une parité à une omission près.

## Résultats connus

Un ROBDD ordonné et réduit représente une fonction booléenne de façon canonique pour l’ordre fixé. Des opérations booléennes permettent de construire les différences de relations.

## Approche

Fixer une coordonnée et une valeur candidates, projeter les variables internes et comparer la fibre active à la parité attendue sur les autres bits.

## Dérivation

La différence orientée entre les mots de parité et la fibre contient les mots attendus absents. Vérifier qu’elle est vide ou réduite à un singleton et contrôler l’absence de mots étrangers. Un singleton fournit le mot absent avec la coordonnée fixée réinsérée.

## Hypothèses

La projection et les comparaisons sont exactes. Le rôle de la branche inactive devait être précisé.

## Points de rupture

Une comparaison limitée à la fibre active laisse passer une modification dans la fibre inactive.

## Références

Bryant, *Graph-Based Algorithms for Boolean Function Manipulation*. [Archive de l’auteur](https://doi.org/10.1184/r1/6622400.v1)

## Prochaine expérience

Contrôler l’absence et l’unicité du mot dans la différence sur un support de référence et un support amputé.

## Confiance argumentée

Le verdict sur la fibre découle des deux inclusions et de la taille de la différence. Son extension au support complet exige de spécifier et vérifier l’autre branche.
