# CYC-0080 · Carte des obligations

Rédigée par la direction à partir de l’énoncé et du rapport du bibliothécaire. Convention : k-WL = logique à comptage à k + 1 variables. tw(G) désigne la largeur arborescente de G. « Jumeaux » : P(G, 0) et P(G, 1_v) dans le codage B.

| nº | Obligation | Dépend de | Statut à l’ouverture | Ce qui la ferait tomber |
|---|---|---|---|---|
| O1 | Le codage B est défini sans ambiguïté : éléments, relations, et ce qui n’est pas étiqueté. | — | à écrire | deux lectures de l’énoncé donnant des structures non isomorphes |
| O2 | Solution de P(G, c) ⇔ choix cohérent dans la structure B ; les jumeaux ont des verdicts opposés quand G est connexe. | O1 | élémentaire, à écrire | un petit graphe où l’énumération contredit la parité des charges |
| O3 | Pour G connexe, les structures B de c et c′ sont isomorphes ⇔ les sommes de charges ont la même parité. | O1 | connu pour la forme compacte (Neuen, lemme 3.2) ; à transposer à B | deux charges unité donnant une structure non isomorphe à la charge nulle |
| O4 | **Confusion.** Si tw(G) ≥ k + 1, k-WL confond les jumeaux dans B. | O1, O3 | connu pour la forme compacte (Neuen, lemme 4.4) ; **transfert à B à prouver** | un calcul où k-WL sépare les jumeaux avec tw(G) ≥ k + 1 |
| O5 | **Séparation.** k-WL sépare les jumeaux dans B dès que k ≥ tw(G), ou seulement dès tw(G) + 1 : trancher. | O1 | connu pour la forme compacte (Roberson et Neuen, réunis par le bibliothécaire) ; **ouvert pour B** | un calcul où tw(G)-WL confond les jumeaux |
| O6 | Valeurs de tw : arbre 1, anneau 2, grille L × L : L, tore L × L. | — | anneau et arbre élémentaires ; grille « fait classique » sans source lue ; tore par une prépublication | une source primaire donnant une autre valeur |
| O7 | Énoncé pour le carnet : seuil exact pour l’anneau, la grille L × L et le tore, dans B. | O4, O5, O6 | à déduire | — |
| O8 | Codages A et C : niveau séparant et raison. Ce qui, dans un codage, rend la charge lisible. | O1 | à établir (attendu : dès 1-WL) | un graphe où 1-WL confond les jumeaux en A ou en C |
| O9 | Portée : la classe de procédés exclue ; ces systèmes restent dans P ; rien sur NP. | O4 | donné par Atserias, Bulatov et Dawar pour la logique à comptage infinitaire | — |
| O10 | Cercle ajouté sur les seules inconnues : les jumeaux restent-ils confondus pour k < tw(G) ? Et si le cercle passe par tous les éléments ? | O4 | inférence du bibliothécaire, **à prouver ou réfuter** | un calcul où 2-WL sépare les jumeaux d’une grille 3 × 3 munie du cercle |
| O11 | Expérience : programme qui construit A, B, C, calcule 1-WL, 2-WL, 3-WL si possible, et redonne O2 par énumération. | O1 | à écrire | désaccord entre deux implantations indépendantes |

## Points durs

- **O4 et O5 pour le codage B.** Les éléments-valeurs ajoutent des points où poser un pion. Un pion sur une valeur vaut-il un gendarme sur une extrémité de l’arête, ou sur l’arête ? La réponse fixe le seuil : tw(G) ou tw(G) + 1.
- **O10.** Un ordre sur les inconnues n’ordonne pas les deux valeurs de chaque inconnue. Il faut dire précisément quelle relation est ajoutée à la structure.

## Cas à calculer en priorité

Arbre à trois sommets ; anneaux à 3, 4, 5 sommets ; grille 3 × 3 (seuil attendu 3 ou 4) ; tore 3 × 3 si le calcul le permet.
