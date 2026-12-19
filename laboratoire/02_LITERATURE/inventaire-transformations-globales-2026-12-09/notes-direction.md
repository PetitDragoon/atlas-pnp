# Inventaire des transformations globales · notes de la direction

Ouvert le 9 décembre 2026 par la direction (session d'orchestration du cycle T1), à la demande de l'auteur du carnet, avec pour consigne de chercher les transformations jamais évoquées plutôt que celles qui pourraient marcher. La consigne demande aussi de penser comme Alpöge et Claude pour Riemann, et comme Perelman pour Poincaré.

Ce n'est pas un cycle du laboratoire : il n'y a ni énoncé figé, ni piste déclarée, ni registre. Si une transformation ouvre une voie, elle se déclarera avec `pilotage.py piste --methode-de`, en citant la fiche de l'inventaire. L'inventaire tourne en parallèle du CYC-0094 (route algébrique, C-496).

## Ce que le carnet savait déjà

- `mots_sens.py`, sur la question « comment Alpöge et Claude ont démontré l'hypothèse de Riemann, quelle transformation » : la fiche de résolution de Riemann sort au rang 2 (le rang 1 est la fiche 18, sur l'audit formel), puis celles de Weil II et de Navier–Stokes. Lue en entier : [Riemann par relèvements thêta itérés](../../../fiches/2026-12-01-resolution-riemann-par-releves-theta-iteres.md).
- `mots_sens.py`, sur « transformations jamais évoquées pour P contre NP, branches absentes » : la bibliothèque transversale des méthodes, la branche de rejeu, les quatre pistes de transformation, les douze formes de P contre NP, le panorama. Aucune fiche ne recense le vide.
- `mots_sens.py`, sur « Perelman, flot de Ricci, chirurgie » : la [résolution de Poincaré](../../../fiches/2026-12-03-resolution-poincare-par-le-flot-de-ricci-avec-chirurgie.md), lue en entier.
- La [carte des transformations et des barrières](../transformations-et-barrieres/2026-12-01-carte.md) et ses écarts existent ; elles recensent ce qui échappe aux barrières, pas ce qui n'a jamais été tenté.
- Bilan : le carnet décrit douze formes de P contre NP et trente fiches de résolution, mais aucune carte du vide.

## Conception

On cherche le vide par trois générateurs indépendants des associations d'un modèle, plus une voix sans carnet.

| Agent | Rôle | Reçoit | Fichier |
|---|---|---|---|
| A | Cartographe du rivage : tout ce qui a déjà été évoqué, grille MSC 2020 | carnet et web | `A-rivage.md` |
| B | Face cachée : les hypothèses implicites communes à toutes les approches, puis leur négation | carnet, sans web | `B-face-cachee.md` |
| D | Gestes des grandes résolutions (Riemann, Poincaré, Furstenberg, Weil, Tate…) appliqués à P contre NP | fiches de résolution, sans web | `D-gestes.md` |
| C | Sans carnet ni littérature, avec la seule liste des reformulations déjà connues à exclure | la question seule | `C-sans-carnet.md` |

Les quatre agents travaillent en parallèle. Ils n'ont pas accès aux rapports des autres.

Règles communes :
- critère unique : l'absence d'évocation connue, sans classement par chance de succès ;
- chaque transformation donne son dictionnaire (instance, témoin, calcul polynomial, énoncé P ≠ NP), sinon elle est déclarée métaphore ;
- chacune donne aussi l'étape manquante et son rapport aux trois barrières.

Phase 2, après les quatre remises :
- E, vérificateur d'antériorité : web, pages de résumé, PDF signalés sans être ouverts ;
- F, contradicteur : réformulation réelle ou métaphore, barrières, face cachée ;
- puis la synthèse de la direction et une fiche datée.

Toute nouveauté reste « non trouvée dans les sources consultées » tant que les sources en PDF n'ont pas été lues, avec l'accord de l'auteur pour les télécharger.

## Coût

Budget annoncé : environ 1,5 à 2 millions de tokens pour la phase 1, et 1 million pour la phase 2. Ce sont des estimations ; le coût mesuré sera noté à la remise.
