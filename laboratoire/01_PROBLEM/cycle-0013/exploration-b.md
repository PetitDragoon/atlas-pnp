# Exploration B · Cardinalité et XOR

Synthèse de la réponse du contexte indépendant `tomographie_b`, établie d’après le retour reçu par la direction. L’exploration a reçu l’énoncé commun et les obligations de vérification.

## Objectif

Reconnaître le modèle et identifier une solution de bord absente à partir d’invariants calculés sur les mots distincts.

## Résultats connus

Une parité sur des données binaires admet la moitié des mots. Le XOR d’un mot avec lui-même est nul.

## Approche

Compter les mots du bord et vérifier l’inclusion de la relation observée dans un modèle candidat. Examiner les statistiques des tranches pour retrouver la garde.

## Dérivation

Une inclusion avec égalité des cardinaux donne l’égalité. Sous inclusion, un déficit d’une unité donne un unique mot absent. Le XOR des mots du modèle et des mots observés annule toute contribution commune et renvoie ce mot. L’exploration identifie une arité suffisante de quatre ports pour l’unicité du modèle.

## Hypothèses

Chaque mot du bord est compté une fois, quel que soit le nombre de ses prolongements privés. Les comptages et l’inclusion portent sur l’ensemble des mots.

## Points de rupture

Le cardinal et le XOR n’établissent pas l’inclusion. Une substitution de mots peut conserver le cardinal sans conserver la relation.

## Références

Argument combinatoire à partir des obligations de comptage et de certification.

## Prochaine expérience

Comparer les diagnostics de cardinalité et le mot issu du XOR au résultat exact sur des bords de petite taille.

## Confiance argumentée

L’inclusion et le déficit d’un mot rendent le décodage par XOR exact. La représentation choisie doit permettre d’établir cette inclusion.
