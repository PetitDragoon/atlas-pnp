# CYC-0045 · Rapport du contradicteur

28 novembre 2026. Énoncé CYC-0045. Démonstration de Chercheur45A figée sous SHA-256 `80dcecaf2c0d1d2a29ce0d9e8656938827cf3baa422110eccc05e42c7e55f7a4`. J’ai testé le résidu avant de lire la démonstration et confronté les objections suivantes à l’instantané exact.

## 1. Un DAG mixte peut-il réutiliser la même quaternaire pour plusieurs obligations ?

La restriction du bloc fixe tous les sélecteurs, les variables des autres blocs et le dernier pivot du bloc choisi. Une affectation des sélecteurs qui viole uniquement l’obligation voulue existe. Après coupure de l’arête, le chemin a deux affectations complémentaires, chacune falsifiant l’une des deux clauses de l’arête. Les blocs sains ont une extension simultanée car leurs variables privées sont disjointes.

J’ai pris successivement une résolution sur pivot fixé, une résolution sur pivot libre disparu d’un des parents et une résolution sur pivot libre présent dans les deux sous-clauses. Le premier cas conserve le parent au pivot faux, le deuxième conserve une sous-clause déjà dérivée, le troisième est une résolution autorisée. Dans le troisième cas, une seconde paire complémentaire donnerait déjà une tautologie dans le nœud initial. Cette construction, appliquée par ordre topologique au seul cône du vide, reste valable lorsqu’un nœud est partagé.

Une clause globale de largeur au plus quatre qui rencontre une variable fixée disparaît, ou perd au moins un littéral. Ainsi une image de largeur quatre exige quatre variables entièrement libres. Deux blocs ont des ensembles libres disjoints. Une quaternaire multibloc, un reparamétrage des sous-clauses et la fusion de nœuds identiques dans le DAG ne peuvent donc expliquer deux obligations avec une même clause comptée. L’hypothèse de largeur globale quatre est utilisée ici.

## 2. Le point fixe peut-il manquer un raccourci ou conduire à un minorant excessif ?

J’ai calculé indépendamment la saturation, par file de clauses et index des littéraux complémentaires. Sur le résidu G de l’instantané, le point fixe compte 186 clauses et ne contient pas le vide. Un second calcul, par paires non ordonnées et tours synchrones, retrouve 32 → 160 → 160 sur le cube et 33 → 162 → 186 → 186 sur G. Le cube conserve uniquement des ternaires. G conserve 185 ternaires et la binaire. Si l’on laisse libre le pivot terminal après avoir mis les deux littéraux de l’obligation à faux, on trouve 188 clauses dont une unité. La différence s’explique par le choix de fixer ou de propager ce pivot. Fixer aussi le relais y à faux ferait disparaître l’obstruction. L’affectation de la démonstration le laisse libre.

Sur G, j’ai ensuite énuméré les 3 321 quaternaires différentes issues d’une résolution de deux membres de la clôture ternaire. Pour chaque candidate, j’ai ajouté cette seule quaternaire à la clôture et repris les résolutions produisant au plus trois littéraux. Dans 328 cas elles donnent le vide. Le coût minimal un du résidu est donc lui-même atteint. Ces comptages complémentaires portent sur G.

J’ai aussi vérifié le second argument par identification de y à d. Si l’image d’un parent devient tautologique alors que l’image du résolvant est cohérente, le complément de l’image du pivot figure dans le résidu du premier parent. Cela place toute l’image du second parent dans le résolvant. Elle est donc cohérente et sa sous-clause suffit. Ce cas couvre la disparition de l’axiome binaire. L’identification ne requiert aucun affaiblissement.

## 3. Les bornes atteintes représentent-elles le minimum, et que compte la reconstruction ?

Sur les 32 moitiés du cube modifié et le seul triple terminal privé (¬y ∨ d ∨ t), j’ai obtenu 153 clauses en saturant à largeur trois. Parmi les 2 521 quaternaires qui apparaissent en frontière, 212 permettent de dériver l’unité t avec cette quaternaire et de nouvelles résolutions de largeur au plus trois. Le demi-cube et l’amorce de la démonstration donnent un témoin explicite de ce comportement, indépendamment de ces nombres. J’ai suivi chaque ligne de sa propagation puis la résolution de t avec la dernière moitié pour obtenir D. Sur les sélecteurs, les deux parcours d’implication autour du cycle fournissent les unités opposées.

L’argument systématique utilise les parents reconstruits comme seules feuilles de la partie supérieure du DAG. Si l’un d’eux était absent de son cône final, cette partie serait une réfutation valide après suppression du parent. Les modèles de suppression écartent cette possibilité. Les 34k parents reconnus, les 34k quaternaires engendrées par cette stratégie et les 2k quaternaires engendrées et employées dans le DAG sélectif sont bien des mesures distinctes. L’optimalité pour tout k suit du minorant précédent et de la construction uniforme.

## 4. La reconnaissance présuppose-t-elle l’historique de génération ?

Dans la CNF promise, les degrés sont 16 pour les axes, 4 pour les sélecteurs et 2 pour les pivots et le relais. Le relais est la variable centrale d’un chemin à trois arêtes de triples, orientable par les degrés des variables aux deux extrémités. Les autres pivots se déduisent des arêtes à deux triples. Les signes et le partage des axes reconstruisent la grille. Les échanges possibles dans la paire des axes gauches ou entre les deux côtés dans le cube préservent les certificats. Le test de connexité, le degré des sélecteurs dans le graphe des arêtes et la parité impaire permettent la lecture du dernier cycle. Les décomptes d’occurrences et la borne déterministe par tri sont cohérents. Ce diagnostic est celui des deux familles spécifiées.

## 5. La suppression d’une moitié est-elle toujours certifiée ?

Sur le cube, j’ai vérifié séparément les 32 affectations complètes, dont le certificat explicite où seules les variables 6, 7 et 8 sont vraies. Sur le cycle, j’ai recherché, par énumération des sélecteurs puis des cinq variables privées de chaque bloc hors pivots, des affectations qui violent exactement le parent voulu. J’ai complété les pivots, puis évalué chaque modèle directement sur la CNF mélangée, renommée et à polarités permutées. Le vérificateur a retrouvé exactement la demi-clause désignée comme unique clause fausse, pour chacune des 204, 272, 408 et 612 suppressions respectives à k = 3, 4, 6 et 9. Total sur la famille cyclique, 1 496 certificats finis. Ces essais recoupent le raisonnement uniforme de l’instantané pour les trois catégories de parents et les deux côtés de la scission.

## Avis

Les objections examinées sont levées pour l’instantané cité. Les minima un et 2k sont établis dans les systèmes et les familles précisés. La nécessité de borner la largeur globale et le caractère promis des entrées délimitent cet avis. Aucune conclusion sur P contre NP ne découle de ce calcul.
