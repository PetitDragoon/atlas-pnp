# Évaluation des recherches dans les fiches

Ce dossier garde un jeu de 36 questions et 685 jugements de pertinence pour remesurer les commandes `mots` et `sens` après un changement. [Protocole fixé avant le calcul](protocole.md) · [Questions](questions.json) · [Jugements](jugements.json)

```sh
python3 -B memoire/evaluation/rejouer.py
```

## Mesure du 28 novembre 2026

Sur les 79 fiches alors indexées, 28 questions ont au moins une fiche jugée pertinente et 8 n’en ont aucune. La précision à 5 est la part de fiches pertinentes parmi les cinq premières.

| Méthode | Précision à 5 | Au moins une bonne fiche dans les 5 |
|---|---:|---:|
| `mots` avant correction, tous les termes exigés | 0,00 | 0 % |
| `sens`, étiquettes de concepts | 0,07 | 32 % |
| Mots seuls, un terme suffit | 0,29 | 86 % |
| Plongements locaux seuls | 0,34 | 82 % |
| Mots et plongements fusionnés par les rangs | 0,34 | 89 % |

L’écart entre la fusion et les mots seuls vaut 4,3 points, avec un intervalle à 95 % de −2,1 à +11,4. L’apport des plongements n’est donc pas établi sur ce carnet. La commande `mots` a été corrigée le même jour pour classer les fiches quand aucune ne contient tous les termes.

## Portée

Les questions ont été écrites par un agent qui n’avait lu aucune fiche. Les juges ne voyaient ni la méthode ni le rang et lisaient chaque fiche en entier. Un contrôle de 20 jugements tirés au sort a donné un désaccord. Les juges et le contrôleur sont de la même famille de modèles. L’auteur du carnet n’a écrit aucune question et n’a contrôlé aucun jugement.

Le rejeu compte comme non pertinente toute fiche jamais jugée, par exemple une fiche écrite après le 28 novembre. Ses chiffres sont donc des minorants, et ils baissent mécaniquement quand le carnet grandit. Pour une comparaison propre, faire juger les nouvelles paires avant de conclure.

## Retrouver une réponse dans un fonds ou entre les deux

Ce second exercice fixe trois questions, des fiches de référence et la réponse que leur lecture permet de construire. Il utilise les index locaux en lecture seule. Le fonds « veille » correspond aux dossiers `fiches/openai-math-*/README.md`. Le fonds « laboratoire » réunit le reste du carnet, y compris sa bibliographie. [Questions et réponses de référence](questions-origines.json)

```sh
python3 -B memoire/evaluation/rejouer_origines.py
```

Le rejeu du 28 novembre 2026 a porté sur 92 fiches du laboratoire et 166 fiches de veille. Les nombres donnent le rang de chaque fiche parmi les résultats directs. Les lignes de renvoi sont consultables séparément. Les rangs peuvent changer à la prochaine indexation.

| Question | Fonds interrogé | Rang par mots | Rang par sens |
|---|---|---:|---:|
| Rang d’une coupure affine et comptage par Gauss | laboratoire | 1 | 2 |
| Argument de Chevalley–Warning et omission unique | veille | 1 | fiche absente |
| Récupérer le mot à partir des marges et vérifier la réparation | ensemble | 4 et 5 | 9 et 69 |

Dans la troisième question, le premier rang indiqué correspond à la fiche de recherche et le second à la fiche de veille. La première explique comment projeter les variables privées, compter chaque mot visible une fois et vérifier la réparation par comparaison exacte des diagrammes. La seconde montre que, sous promesse d’une omission unique sur au moins quatre bits, les parités de ces comptes donnent directement le mot à remettre. Le registre relie les deux fiches par une relation qui décrit cette simplification. [Fiche du laboratoire](../../fiches/44-tomographie-parite-et-mot-manquant.md) · [Famille 006](../../fiches/openai-math-006/README.md)

Les questions ont été rédigées après lecture des fiches. Le jugement porte sur ces seules références, sans lecture à l’aveugle ni évaluation des autres résultats. Les rangs mesurent si ces pièces se retrouvent. La précision globale demanderait d’autres jugements. Le jeu historique de 36 questions garde son protocole et ses jugements.
