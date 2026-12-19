# CYC-0075 — Exploration A scellée

## 1. Énoncé figé

Dans `reseau(6)`, chercher une orientation des 864 liaisons dont la liaison 0 va de A vers B, dont chacun des 432 sites a deux sorties et deux entrées et dont le graphe privé de 0 n'a aucun cycle dirigé simple de longueur au plus douze.

## 2. Antécédent

La proposition 4.10 de Gioan, indiquée dans la note bibliographique du cycle, donne une suite de retournements entre orientations cachées de mêmes degrés entrants. Comme P peut bouger, toute orientation de la fibre admet un premier retournement quand la longueur est libre. Son application seule laisse la longueur ouverte.

## 3. Contrôle au départ

Pour l'orientation P de bits positifs sur les types 0 et 2, j'ai construit les arcs cachés avec le générateur, puis parcouru en largeur le graphe depuis chaque site. Le minimum de la distance du départ à la queue d'un arc entrant au départ, augmentée de un, vaut 12.

## 4. Hypothèse de construction

J'ai imposé un flux maximal dans la direction x. Chaque liaison de type 1 est alors dirigée vers x+1, modulo 6. Après suppression des liaisons de type 1, les six feuilles x constant sont indépendantes pour les quotas. Dans une feuille, les trois types restants sont 0, 2, 3. Le nombre de sorties à choisir parmi ces trois arcs vaut deux, diminué de un si la liaison de type 1 sort du site. Elle sort précisément aux A de couche impaire et aux B de couche paire.

## 5. Réduction

Une feuille x distinct de zéro évite entièrement la lecture. Elle a 72 sites et 108 liaisons. Pour chaque site, prendre les trois littéraux orientés vers l'extérieur. Si le quota est q, interdire chaque choix de q+1 sorties et chaque choix de 4−q entrées. Ceci fournit 288 clauses de quota. Pour chaque cycle simple non orienté de longueurs 6 et 12, interdire les deux sens de parcours. La feuille donne 36 cycles de longueur 6 et 198 de longueur 12, soit 468 clauses additives. Le total atteint 756.

## 6. Expérience finie reproductible

Numéroter les variables de 1 à 108 selon l'ordre du générateur dans la feuille, en conservant le signe positif A vers B. Énumérer les cycles par parcours en profondeur depuis leur plus petit sommet, sans répétition, et ne garder qu'un sens en comparant les deux étiquettes d'arcs signées sortant du départ. Construire la formule F comme ci-dessus. Appliquer la récurrence suivante, sans mémorisation.

1. Propager les clauses à un littéral jusqu'à stabilisation. Une clause vide donne faux et une liste vide donne vrai.
2. Parmi les variables des clauses à deux littéraux, choisir celle ayant le plus d'occurrences, puis la plus petite en cas d'égalité. En l'absence d'une telle clause, choisir une variable de la première clause la plus courte.
3. Essayer cette variable vraie puis fausse. Pour un littéral affecté vrai, supprimer ses clauses et ôter son contraire des autres clauses. Renvoyer le « ou » des deux branches.

Le calcul revient faux après 43 appels, racine comprise. Le tri des incidences et des cycles affecte au plus le choix en l'absence de clauses binaires. Un second solveur avec apprentissage de clauses a également renvoyé insatisfaisable. Si seules les contraintes de longueur 12 sont conservées en plus des quotas, cette dernière formule admet un modèle.

## 7. Résultat de l'exploration

Toute orientation à flux maximal positif en x possède dans chaque feuille un cycle dirigé de longueur 6 ou 12. En choisissant x=1, ce cycle est caché. Renverser simultanément tous les arcs donne la même propriété au flux maximal négatif, et l'échange de x et y donne le résultat analogue sur l'autre axe planaire. Le raisonnement sur les feuilles est indépendant du bit de lecture.

## 8. Contre-épreuve et transport

Le nombre prescrit de sorties dans chaque feuille dépend de la liaison de type 1 en chaque site. Si certaines de ces liaisons changent de sens, la formule testée change. Cette réduction ne tranche donc pas les profils intérieurs. Les essais supplémentaires sur des motifs périodiques n'ont pas livré de témoin validé.

## 9. Décision

Écarter comme construction bloquée les deux flux planaires saturés, dans les deux sens. Le verdict global reste ouvert pour cette exploration. Une construction ultérieure doit au moins soustraire les deux directions planaires à cet argument. Aucun fichier de bits n'est associé au rapport.
