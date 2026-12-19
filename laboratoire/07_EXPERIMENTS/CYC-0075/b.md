## Objectif

Décider pour toute la fibre de période six si un état peut être bloqué au plafond douze. L’observation d’étiquette 0 est fixée à 1.

## Résultats connus

Le graphe d’incidence livré par `reseau(6)` a 432 sites et 864 liaisons. À partir de P, défini par les classes 0 et 1 modulo quatre orientées de A vers B, le contrôle en largeur mesure douze pour le plus court cycle caché. Un cycle qui atteint la borne parcourt les étiquettes 4, 30, 28, 54, 52, 78, 76, 102, 100, 126, 124 et 6 dans cet ordre.

## Approche

Donner une variable d’orientation à chaque étiquette. Une clause interdit une réalisation incompatible avec la lecture, les quotas ou le blocage. Éprouver chaque clause directement sur les incidences du générateur, puis vérifier une dérivation propositionnelle de la clause vide. Cette seconde étape évite de dépendre de l’annonce du solveur.

## Dérivation

La variable numéro e+1 est vraie pour A vers B. La lecture donne la clause unitaire (1). Pour chacune des quatre façons d’omettre une liaison incidente à un site, les trois autres ne peuvent être toutes vraies ni toutes fausses. Cela donne 3 456 clauses de quota. Pour un cycle simple caché, chaque sens de parcours produit une clause dont tous les littéraux deviennent faux lorsque le cycle est dirigé dans ce sens. Le parcours en profondeur compte 858 cycles de longueur 6, 1 284 de longueur 8, 10 248 de longueur 10 et 43 467 de longueur 12. La formule contient 115 171 clauses sur 864 variables distinctes.

CaDiCaL 2.1.2 réfute la formule complète. Le contrôleur séparé valide la portée de chaque clause initiale sur les incidences et les 255 002 ajouts de la preuve LRAT par propagation unitaire inverse. Pour chaque ajout, il suppose faux ses littéraux, utilise les antécédents cités jusqu’à une contradiction, puis accepte la clause. L’ajout numéro 370173 est la clause vide. Tout état satisfaisant le blocage aurait satisfait toutes les prémisses, ce qui donne une contradiction. Par conséquent, chaque état de la fibre autorise au moins un mouvement de longueur au plus douze. L’état P montre que ce plafond est exactement le seuil de mobilité universelle.

## Hypothèses

Le bit 1 oriente chaque paire du premier sommet A vers le second sommet B. Les deux quotas portent sur le graphe complet. Le cycle candidat exclut l’étiquette 0, possède des sommets distincts et respecte la même orientation sur toute sa longueur. Dans la réfutation finale, la fonction associant une variable à chaque étiquette est la bijection e vers e+1. Les recherches auxiliaires avec contraintes de translation sont étrangères aux prémisses de cette réfutation.

## Points de rupture

Une clause interdite sur un cycle non fermé, un assemblage de cycles disjoints, une marche comprenant l’étiquette 0 ou un signe inversé sur une seule liaison pourraient fabriquer un faux verdict. Le contrôle de chaque clause longue impose un successeur unique à chacun de ses sommets, teste la fermeture en une seule orbite et exclut la liaison lue. La réfutation reste valable même si une énumération indépendante omet certains cycles légitimes, puisque seules la validité des prémisses utilisées et leur incompatibilité suffisent.

## Références

Les entrées sont `laboratoire/01_PROBLEM/cycle-0075/spec.md`, `carte.md` du même dossier et `experiences/reseau_glace.py`. Pièces de travail de B dans `/private/tmp/pnp75b/` : générateur `probe.cpp`, incidences `edges`, formule `1.0.0.6.6.0.1.0.6.cnf`, preuve `full.lrat` et contrôleur `check.py`. Empreintes SHA-256 de la formule `ae63f7ab1eb2985bb3072609b4ba6c6c8e00be66f4bef50b766afe8af5b887f9` et de la preuve `267328b308b80309ad6b017f26c1a2eae9dace628c9a991aa324d2a3bac790f7`. Le fichier `core.lrat.gz` extrait les ancêtres de la clause vide tout en gardant les identifiants originaux.

## Prochaine expérience

Rejouer `python3 -B /private/tmp/pnp75b/check.py` pour contrôler la formule et la preuve sur les incidences relues. Le lancement de la génération complète puis du premier appel au solveur a pris 7,85 secondes sur cette machine. Les essais de quotient et la vérification sont des calculs supplémentaires.

## Confiance argumentée

Le résultat tient pour chacun des états de cette fibre finie. Il s’appuie sur une preuve d’insatisfiabilité contrôlée indépendamment de la génération, sur la vérification des degrés et sur la mesure de douze depuis P. Le seuil établi concerne la disponibilité d’un premier mouvement.
