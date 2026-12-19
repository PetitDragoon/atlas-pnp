# CYC-0083 · Carte des obligations

Rédigée par la direction à partir de l'énoncé et du rapport du bibliothécaire (`02_LITERATURE/CYC-0083-sources.md`, empreinte d01195e2…). Notations : « symétrie cyclique » désigne une symétrie pliée, idempotente et invariante par rotation de (A, OU₅) ; F = f⁻¹(1) ; n est impair. Le reste à couvrir est l'ensemble des n impairs sans diviseur entre 9 et 23 : 25, 29, 31, 35, 37, 41, 43, 47, 49, 53, …

## Ce que le carnet savait déjà et qui touche les obligations

- **Calcul certifié** (test cyclique du 3 décembre, `07_EXPERIMENTS/C2-cyclique/`) : majorité seule aux arités 3, 5, 7 ; absence de 9 à 21 (deux programmes, LRAT), à 23 (un programme). Les noyaux de réfutation ont 7 à 39 clauses d'au plus trois littéraux ; le programme Y les tire des matrices dont trois lignes sont dans une même orbite de rotation ; le programme X d'une fouille de clauses courtes et des images des matrices par i ↦ a·i mod n. Les familles de matrices à trois ou quatre colonnes distinctes de A ne suffisent pas.
- **Germe d'argument** (vérifié par la direction) : les colonnes 00111, 01011, 01100 posées sur une partition (X, Y, Z) des coordonnées donnent les lignes 0, ¬1_X, ¬1_Y, ¬1_Z, ¬1_Z ; par le pliage, f ne vaut pas 1 à la fois sur 1_X, 1_Y et 1_Z. Si 3 | n et X, Y, Z sont les classes modulo 3, la cyclicité donne f(1_X) = 0.
- **Cycle 82, proposition 6** : pas de fonction pliée cyclique en arité paire ; passage de l'arité km à l'arité m par identification modulo m.
- **Cycle 82, autres faits** : la loi q* = (1, 1, 3, 0, 2, 2)/9 sur A donne cinq lignes de biais 4/9 ; la majorité n'est plus une symétrie dès 9 ; il existe des symétries non unates dès l'arité 4 (56 symétries contre 52 unates à l'arité 4).
- **Bibliothécaire** (déductions [Inférence], non auditées) : μ_{4/9}(F) ≥ 1/5 pour toute symétrie, 4/9 optimal (certificat dual y = (3, 2, 2, 1, 1)/9) ; seuil abrupt de Friedgut et Kalai ⇒ aucune symétrie cyclique **croissante** pour n ≥ 3^{18c} ; critère des affectations t-fixantes ⇒ aucune symétrie cyclique pour n > t² − t + 1 ; la cible entraîne que fiPCSP(A, OU₅) n'est pas finiment traitable (Barto et Kozik, Asimi et Barto).

## Obligations

| nº | Obligation | Dépend de | Statut à l'ouverture | Ce qui la ferait tomber |
|---|---|---|---|---|
| O1 | **Lemme uniforme.** Une famille explicite de matrices, définie pour tout n impair ≥ 9, dont les clauses sont contradictoires pour toute fonction pliée et cyclique, avec une preuve écrite de la contradiction (pas un appel au solveur). | — | ouvert ; seul indice : noyaux courts et presque périodiques de 9 à 23 | une arité du reste où la famille proposée est satisfiable (contrôle par solveur) |
| O2 | **Arités premières.** Le point dur : à n premier, aucune partition invariante par une rotation non triviale n'existe, et le germe modulo 3 ne s'applique pas directement. L'argument de O1 doit couvrir n = 29, 31, 37, … sans passer par un diviseur. | O1 | ouvert | — (c'est le cas test de O1) |
| O3 | **Rôle de l'idempotence et du seuil 9.** Dire où l'argument utilise l'idempotence, et pourquoi il échoue à n = 7 (la majorité y est une symétrie cyclique). | O1 | à faire | un argument qui exclurait aussi la majorité à 7 serait faux |
| O4 | **Couverture calculée.** Reproduire l'arité 23 par un second programme ; traiter 25, 29, 31, puis plus loin si possible, chacune avec un certificat LRAT contrôlé par deux vérificateurs, ou un témoin vérifié par un recalcul indépendant des contraintes. Si O1 donne une famille candidate, la tester d'abord aux arités du reste. | — | 9 à 21 doublement certifiés ; 23 simplement | un témoin à une arité du reste |
| O5 | **Voie par la croissance.** Vérifier sur les textes le théorème de Friedgut et Kalai (énoncé exact, sens de « symétrique ») et la constante de Rossignol (corollaire 1.6), pour un seuil N₀ explicite dans le cas croissant ou unate. Puis chercher si toute symétrie cyclique est croissante, ou un substitut sans croissance. | — | déduction du bibliothécaire non auditée ; la croissance des symétries cycliques n'a aucun appui hors des arités 3, 5, 7 | une symétrie cyclique non croissante à une arité quelconque (aucune n'est connue, faute d'existence) ; la famille pliée non croissante du bibliothécaire montre que la mesure seule ne conclut pas |
| O6 | **Voie par les affectations fixantes.** Vérifier l'argument de rotation disjointe (n > t² − t + 1) ; examiner si une forme restreinte du critère d'Austrin, Håstad et Martinsson, propre aux fonctions cycliques, est démontrable pour le cas nº 16. | — | argument vérifié de tête par la direction ; le critère général ne s'applique pas (tailles 3, 3, 4, 4, 5) | — |
| O7 | **Portée.** Ce que le résultat ferme pour la méthode de Banakh et Michno (le contre-exemple cyclique, à toute arité ou seulement sur le reste couvert) ; ce qu'il ne dit pas (condition 2-à-1, borne C2) ; corollaire « pas finiment traitable » par Asimi et Barto, qui demande seulement une infinité d'arités premières. | O1 ou O4 | à rédiger | une hypothèse d'Asimi et Barto non satisfaite par fiPCSP(A, OU₅) |
| O8 | **Expérience.** Un programme (bibliothèque standard, `cadical`, `kissat`) qui, pour n donné, construit la famille de O1, en vérifie la contradiction par un contrôle indépendant du solveur, et produit les certificats de O4. | O1, O4 | à écrire | désaccord entre deux implantations |

## Points durs

- **O2 contre le germe.** Le germe donne des clauses unitaires quand 3 | n ; aux arités premières il faut une autre source de contradiction. Les noyaux du test ont été trouvés aussi aux arités premières 11, 13, 17, 19 et 23 : une famille existe donc à chacune, reste à la décrire uniformément.
- **Pas de composition.** Dans un problème à promesse on ne compose pas les symétries : l'absence ne se propage que vers les multiples, jamais vers les nombres premiers.
- **Croissance non acquise.** Les symétries générales ne sont pas toutes unates ; l'argument par seuil abrupt ne vaut que si la croissance des symétries cycliques est démontrée.

## Cas à traiter en priorité

n = 25 (plus petit élément du reste, 5², où la réduction aux diviseurs ne sert à rien puisque la majorité existe à 5), n = 29 et 31 (premiers) ; n = 7 comme témoin de l'échec attendu ; relecture des noyaux des arités premières 11, 13, 17, 19, 23 du test cyclique.
