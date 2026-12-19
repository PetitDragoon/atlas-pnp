# CYC-0095 · Seconde recherche, avec les mots de l’explorateur C

Auteur : direction, 10 décembre 2026, après ouverture simultanée des trois rapports. Recherche dans le carnet seulement : l’outil propre à C y est déjà, et le bibliothécaire du cycle a signalé que la recherche web était indisponible.

## Questions et réponses

**Quelle est l’idée de C ?** Isoler une classe de schémas, dits statiques, où le coefficient d’une forme sur une variable hors du groupe de la clause ne dépend pas du point. Dans un tel schéma, un coefficient hors diagonale ne peut être non nul que pour peu de variables par occurrence, et un lemme du type de Turán (une matrice à diagonale non nulle et à peu de coefficients hors diagonale a un grand rang) force beaucoup de lignes de mesure. C en tire un plancher 2^{Ω(n^{2/3})} pour les schémas statiques, dont le schéma par horaires. C donne aussi des planchers par classe : une ligne par groupe, peu de partages distincts.

**Le bibliothécaire l’avait-il retrouvée ?** Non. Son dossier donne la chute de rang et la largeur d’arbre, pas la classe statique ni le lemme de rang.

**Le carnet la contenait-il ?** L’outil, oui : le dossier H du 8 décembre relève le lemme 3 de Golovnev 2018 (une matrice de rang k à diagonale non nulle a au moins n²/(4k) coefficients non nuls), qui est le même énoncé lu dans l’autre sens. La notion de schéma statique et son emploi, non.

## Requêtes et rendus

Par les mots (`memoire.py mots`) :

- « schéma statique coefficient constant hors du groupe » : aucune fiche ne contient tous les mots ; les plus proches sont les deux cadrages de la route, qui ne définissent pas cette classe.
- « Turán rang matrice diagonale non nulle peu d’entrées hors diagonale » : famille 165, fiche d’O’Donnell 2026, résolution du cap set, fiche du cycle 89 ; aucune n’énonce le lemme.
- « Caro Wei ensemble indépendant rang » : la fiche du cycle 93, qui emploie la borne de Caro–Wei orientée, pour un autre objet.

Par le sens (`mots_sens.py`, -k 8) :

- « Une matrice à diagonale non nulle qui a peu de coefficients hors diagonale a-t-elle forcément un grand rang ? » : fiche 16, familles 157, 126, 239 et 325, résolution du cap set, fiche du cycle 89. Rapprochements de vocabulaire seulement.
- « Un schéma dont les coefficients hors groupe ne dépendent pas du point d’évaluation » : le cadrage du 9 décembre (section « Témoin », essai du lead sur des mesures polynomiales en T) et la fiche du cycle 93.

Par recherche de texte dans `laboratoire/02_LITERATURE/` : « n²/(4k) » et « Golovnev 2018 » sont dans le [dossier H](route-3sat-2026-12-08/H-concentration-inverse-et-minrang.md), lus à travers un outil de lecture, preuve non relue. C redémontre le lemme en une ligne dans son rapport.

Verdict — déjà dans le carnet

Portée du verdict : il vaut pour l’outil, le lemme de rang des matrices creuses à diagonale non nulle. La classe des schémas statiques, le fait que le schéma par horaires en est un, et le plancher qui en découle ne sont ni dans le carnet ni dans les sources lues. L’explorateur B obtient un plancher du même ordre pour tous les schémas, par un autre mécanisme.

Test — l’idée vaut si le plancher des schémas statiques est démontré en entier, s’il s’applique au schéma par horaires au sens du modèle (là où les planchers des cycles 89 et 93 ne se transportent pas), et s’il sert de recoupement indépendant au plancher général de B sur cette classe. Elle serait réfutée par un schéma statique sur une formule expansive dont le coût passe sous la borne.

## Références citées par C, de mémoire

Le lemme de Turán, et la borne de Caro 1979 et Wei 1981 : attributions de mémoire ; les deux dernières ont une ligne dans `memoire/bibliographie-a-integrer/2026-12-08-route-3sat-h.csv`.
