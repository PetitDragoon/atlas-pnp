# Passe ciblée sur l'objet manquant · notes de la direction

Ouverte le 11 décembre 2026, sur décision de l'auteur du carnet. Elle fait suite à l'[inventaire des transformations globales](../../../fiches/2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide.md). Ce n'est pas un cycle du laboratoire : il n'y a ni énoncé figé au registre, ni piste déclarée. Si un résultat ouvre une voie, il se déclarera avec `pilotage.py piste --methode-de`.

## La question

Existe-t-il une lecture de la structure locale d'un calcul (portes, transitions, tableau de Cook–Levin) qui réunisse trois conditions ?
1. Elle n'est pas fidèle aux oracles : elle ne relativise pas.
2. Elle garde le quantificateur existentiel, au lieu de le remplacer par une somme.
3. Elle aboutit dans une branche des mathématiques où un théorème fort s'applique.

Ou bien peut-on démontrer qu'une telle lecture n'existe pas ? Un théorème d'impossibilité, même partiel, compte autant qu'une construction.

## Conception

| Agent | Rôle | Reçoit | Fichier |
|---|---|---|---|
| G-A | Bibliothécaire : ce qui existe dans les branches où « il existe » est natif, et ce qu'on sait déjà des techniques qui ne relativisent pas | carnet, web, pistes de la direction | `GA-bibliotheque.md` |
| G-B | Explorateur : construire l'objet ou démontrer l'impossibilité | carnet, inventaire, sans web | `GB-exploration.md` |
| G-C | Explorateur sans carnet ni web | la question seule | `GC-sans-carnet.md` |
| L | Contradicteur des trois lois de l'inventaire, qui sont une lecture de la direction jamais contredite | l'inventaire et la fiche | `L-contre-les-trois-lois.md` |

Puis viendront un contradicteur des propositions de G-B et G-C, distinct de L, et la synthèse.

Les pistes de la direction ne sont données qu'au bibliothécaire, pour qu'il les vérifie. G-B et G-C ne les reçoivent pas.

## Ce que le carnet savait déjà

- La fiche de l'inventaire et ses huit rapports, et la [lecture des PDF du 11 décembre](../inventaire-transformations-globales-2026-12-09/lecture-pdf-2026-12-11.md) : Beals et Thakur demandaient en 1998 quelles classes de temps ont de bonnes propriétés algébriques, et le lemme de F y répond pour P sous la forme Mod_q P.
- La [carte des transformations et des barrières](../transformations-et-barrieres/2026-12-01-carte.md), à relire pour la vérification locale d'Arora, Impagliazzo et Vazirani et pour l'algébrisation.

## Coût

Estimation : 1,2 à 1,6 million de tokens pour les quatre premiers agents. Le coût mesuré sera noté.
