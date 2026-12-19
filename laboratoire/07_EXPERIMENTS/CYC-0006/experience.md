# CYC-0006 · Du choix des clauses au coût des supports

Le sélecteur reçoit seulement la suite des clauses signées. Les générateurs, les rôles des variables et les solutions connues restent du côté des tests. La règle initiale et les deux formats ont été fixés avant la campagne. Les 90 plans complets et les compteurs hors chronométrage sont reproductibles. [Règle figée](../../01_PROBLEM/cycle-0006/regle.md) · [Rapport, données et commandes des campagnes](campagnes.md)

| Épreuve | Ce qui a été calculé |
|---|---|
| Clique binaire à 40 variables, 780 clauses | Sous les trois présentations, le plus grand bord a 39 variables et le support stocké le plus grand a 38 clauses. Le moteur finit avec 12 219 inspections de clauses ou de paires candidates. |
| Compteur à 16 entrées, 665 clauses | Trois calculs complets, dont deux après permutation des occurrences, des littéraux et des identifiants. La plus grande table comporte 131 072 à 262 144 cellules selon la présentation. Les inspections s’échelonnent de 6 855 784 à 12 921 092. |
| Compteur à 40 entrées, 1 867 clauses | Les trois arbres ont été construits. La plus grande table occuperait de 2²² à 2²⁸ cellules et le nombre total de visites irait de 1 669 901 168 à 8 706 058 948. Les calculs des tables ont été arrêtés avant matérialisation selon les plafonds annoncés. |
| Tous les triplets positifs sur huit variables | La plus grande table occupe 256 cellules. Les fusions et feuilles ont inspecté 3 688 affectations. Les clauses sont toutes satisfaites par le mot tout à un. |
| Égalités de parité sur toutes les paires, douze variables publiques | La plus grande table entièrement vraie du plan a 2 048 cellules, toutes vérifiées à l’exécution. Pour 64 variables publiques, le programme retrouve le nœud dont les 2⁶³ clés sont toutes prolongeables. Sa taille exacte est déduite du bord et des quatre clauses de chaque paire. |

Le nombre d’inspections en 2-CNF compte le travail sur les clauses. Dans le cas des tables, il compte les affectations inspectées. Chacune de ces unités est définie dans le rapport de la campagne. Sur 90 plans, 66 ont été exécutés jusqu’à la racine. Les vérifications de supports sur les familles et sur 841 petites formules totalisent 87 291 clés. Pour vérifier le nœud des parités au-delà des tailles exécutables, le programme suivant identifie ses feuilles dans le plan effectivement produit, recalcule le bord et vérifie sur chaque quadruplet de clauses que toute affectation des deux entrées a un unique prolongement. [Vérificateur du témoin signé](temoin.py)

## Ce que coûte la recherche d’un meilleur arbre

Dans la règle initiale, un premier ordre de largeur dépassant k peut déclencher une recherche par séparateurs. Un graphe obtenu en subdivisant vingt arêtes d’une clique à 41 sommets exerce cette branche dans la fonction publique, avec 841 clauses et k = 39. Le secours est bien consulté, le choix retient finalement une largeur de 40. Les tests indépendants du constructeur exercent aussi une véritable recherche de coupe par flot. [Test d’intégration](controle_secours.py) · [Preuve et 22 contrôles du constructeur](separateurs.md)

Deux essais supplémentaires du compteur ont atteint le plafond de **20 secondes pour le choix initial du plan**, indépendamment de l’exécution des tables. Dans un essai comparatif distinct, fixé par un deuxième checkpoint, on conserve immédiatement le premier ordre si sa largeur respecte déjà la borne promise de 5(k+1)−1. La largeur est recalculée à partir des clauses et du remplissage déterministe. Si ce certificat manque, on reprend la règle initiale. Ce raccourci conserve la garantie polynomiale sur les deux familles positives et le même premier ordre sur le témoin signé.

| Compteur | Clauses | k | Largeur obtenue | Temps de choix avec le raccourci |
|---|---:|---:|---:|---:|
| 128 entrées, renommage de graine 406 décrit dans le script | 7 951 | 48 | 52 | 0,067 s |
| 256 entrées, présentation d’origine | 17 681 | 54 | 63 | 0,147 s |

Ces deux chronométrages locaux concernent exclusivement le plan. Une largeur de 63 peut encore donner une table considérable. Les durées de la variante ont été relevées au cours du même rejeu qui plafonne la version initiale à 20 secondes par cas. [Variante certifiée](raccourci.py) · [Protocole comparatif](essai_raccourci.py)

Depuis la racine du projet, les commandes suivantes contrôlent la campagne archivée, le témoin signé et les deux essais supplémentaires.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0006/campagne.py --verifier
python3 -B laboratoire/07_EXPERIMENTS/CYC-0006/temoin.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0006/controle_secours.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0006/essai_raccourci.py --comparer
```
