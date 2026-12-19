# Exploration C · 29 novembre 2026

## 1. Question

Toute orientation de `reseau(6)` équilibrée aux 432 sites et ayant le bit 0 égal à 1 admet-elle un cycle simple dirigé caché de longueur au plus douze ?

## 2. Verdict

Oui. La conjonction qui décrirait une orientation sans un tel cycle est insatisfaisable. Le renversement du cycle préserve les quotas et la lecture.

## 3. Hypothèses

Les 864 variables suivent les arêtes produites par `reseau(6)`, dans l’ordre, avec 1 pour A vers B. Les quotas incluent la liaison 0. La réfutation finale possède 864 variables distinctes et impose seulement le bit lu, les quotas et les exclusions de cycles cachés.

## 4. Construction

L’unité 1 fixe la lecture. Pour chaque site, les quatre triples de liaisons produisent chacun une clause toute positive et une toute négative. Elles imposent exactement deux bits à 1. Une clause de cycle exclut un sens de parcours, son opposée exclut l’autre. Un parcours en profondeur de longueur bornée, traduit des deux parités de couche vers tous les départs A, produit les cycles. La déduplication des clauses et l’exclusion de ceux passant par l’étiquette 0 donnent 115 171 axiomes.

## 5. Comptage

Leurs effectifs par taille 1, 3, 6, 8, 10 et 12 sont respectivement 1, 3 456, 1 716, 2 568, 20 496 et 86 934.

## 6. Certificat

CaDiCaL 2.1.2 produit une trace LRAT textuelle dont les 261 469 ajouts sont tous justifiés par propagation unitaire inverse. L’ajout 376 640 donne la clause vide. Le calcul de décision seul a pris 7,141 secondes sur cette exécution.

## 7. Vérification indépendante

Un second programme repart des arêtes du générateur. Il vérifie chaque axiome directement. Pour une clause de taille supérieure à trois, il oriente les arêtes selon la falsification de la clause puis exige que leur successeur parcoure un unique cycle simple de la taille annoncée et que la lecture en soit absente. Il rejoue ensuite chaque indice de propagation de la trace jusqu’au conflit. La vérification réussit. La nécessité des axiomes suffit à la réfutation, même indépendamment de la complétude de l’énumération.

## 8. Étalon P

Pour les bits `int(e % 4 in (0, 2))`, on retire l’étiquette 0. Pour chacune des 863 autres, le plus court chemin de sa tête à sa queue a longueur onze. Un cycle de longueur douze porte, dans l’ordre, les étiquettes 2, 125, 126, 105, 106, 85, 86, 65, 66, 45, 46, 1. Le plafond uniforme est donc atteint.

## 9. Portée et pièces

Le verdict porte sur la mobilité au plafond douze, pour la période et la lecture fixées. Les pièces indépendantes de travail sont dans `/private/tmp/pnp75c` : `full.py` génère l’instance, `verify.py` contrôle axiomes et trace. Les SHA-256 de `6.6.3.0.0.0.cnf` et `full.lrat` sont respectivement `0934498ebaa88d6025612bff627c401f1f022a6f85f5f4cf06549f119e119e98` et `c8364907d3512ca39348fdcf519e126504b19e0c7bdd01984290439deac55db5`.
