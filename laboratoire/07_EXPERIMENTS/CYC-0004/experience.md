# Taille et temps de fusion des supports SAT · 27 novembre 2026

Nous mesurons la relation des affectations de bord prolongeables sous **chaque nœud** d'un arbre de clauses. La sortie à la racine est un booléen. Ces mesures portent sur la décision existentielle de SAT. Elles ne donnent pas la multiplicité des témoins.

## Représentation par clauses de largeur deux

Le programme élimine une variable en produisant les résolvantes de ses occurrences de signes opposés. Un oracle indépendant énumère les affectations des variables des clauses originales, puis conserve leurs restrictions au bord. Sur 14 097 couples formule-arbre, les 70 315 nœuds totalisent **225 212 clés**, dont 151 209 positives. Tous les bits concordent. Le calcul a examiné 5 223 paires de résolution. Le passage archivé cumule 73,330 ms sur 28 108 fusions binaires. La campagne comprend deux formes d'arbre et des cliques où les tables explicites deviennent grandes. Sur les essais de clique à douze variables, les maxima observés sont onze variables de bord, 33 clauses stockées à un nœud et 36 clauses pendant une projection. [Protocole, conventions et résultats](deux_cnf/Rapport.md)

## Formules ternaires conditionnées

Le programme trouve un ensemble D de cardinal minimum rencontrant chaque clause ternaire normalisée. Il conditionne toutes les feuilles sur une **même** affectation de D, fusionne les descriptions binaires branche par branche et réunit les réponses des branches compatibles avec la clé demandée. La campagne contient 93 formules sur deux arbres chacune, dont des unités contradictoires et des ternaires disjointes. L'oracle, qui énumère les témoins dans les clauses initiales, retrouve les **4 036 clés** des 186 essais. Le plus grand D a deux variables. Les calculs totalisent 368 branches conditionnelles et 85 paires de résolution. Cette taille finie éprouve l'implémentation. La garantie asymptotique pour D de taille logarithmique vient de l'algorithme paramétré. [Programme et cas de test](passage_ternaire.py)

## Diagrammes ordonnés et projection

Dans l'ordre des bits de l'indice, puis des variables x, les deux diagrammes imposent respectivement « l'indice égale le poids de x » et « le bit de x à cet indice vaut un ». Les tailles ci-dessous comptent les nœuds de décision accessibles, terminaux exclus. L'union compte les nœuds partagés une seule fois. [Table entière, chronométrage et code](obdd/rapport.md)

| Variables x | Bits oubliés | Union des enfants | Conjonction | Après oubli |
|---:|---:|---:|---:|---:|
| 16 | 5 | 207 | 472 | 854 |
| 24 | 5 | 401 | 1 417 | 8 959 |
| 32 | 6 | 665 | 3 181 | 86 634 |
| 40 | 6 | 987 | 6 014 | 824 377 |

À 40 variables, la conjonction a traité 6 834 paires, les disjonctions nécessaires à la projection 1 227 010 paires. Le passage de référence sur Apple Silicon a pris 3,113 ms pour la conjonction et 1 118,766 ms pour la projection. Ces temps excluent le décompte des tailles et la comparaison à l'oracle. Les 878 521 nœuds alloués au fil du calcul incluent des nœuds temporaires. L'oracle exhaustif des diagrammes vérifie 30 644 couples mot-indice et 2 046 mots projetés pour n de 1 à 10. La borne dans tous les ordres de sortie relève du théorème 2 de Bryant. [Compteurs reproductibles](obdd/resultats.json) · [Mesures de temps](obdd/chronometrage.json) · [Bryant, 1991](https://www.cs.cmu.edu/~bryant/pubdir/ieeetc91.pdf)

Les deux relations sont réalisées dans une même 3-CNF avec des auxiliaires privés pour les portes et un troisième groupe de clauses qui garde tous les x visibles. Le script vérifie les trois frontières par intersection des occurrences. Un solveur indépendant, qui lit uniquement les clauses, teste les deux enfants et leur parent sur tous les mots pour n allant de 1 à 6. Il contrôle 948 couples mot-indice et 126 projections. À n = 6, la formule a 151 clauses et 54 variables. Le compteur et le multiplexeur sont compilés directement en diagrammes pour mesurer la fusion à n = 40. [Encodage et oracle sur les clauses](encodage_hwb.py)

## Changer seulement l’arbre

À partir de la liste des mêmes occurrences de clauses, un second programme construit un arbre en peigne. À chaque variable x traitée, il entrelace les portes du compteur, sa clause extérieure et les portes du multiplexeur dont les deux entrées sont déjà traitées. Il vérifie que la permutation conserve exactement chaque occurrence, puis mesure la frontière de **tous** les nœuds, feuilles comprises. À 40 variables, sa largeur maximale vaut 20. À 256 variables elle vaut 29 pour 17 681 clauses. L’argument général donne une largeur d’au plus 3q+7 pour q bits d’indice. Une table exhaustive sur ces frontières et un parcours exponentiel dans leur largeur ont dès lors un coût polynomial en n. L’expérience mesure la largeur du peigne, distincte du temps nécessaire pour en tabuler tous les supports. [Ordre des clauses et preuve](arbre_hwb.md) · [Calcul des interfaces](arbre_hwb.py)

## Rejouer

Depuis la racine du projet, ces commandes utilisent Python et la bibliothèque standard. Les deux premières comparent les compteurs aux fichiers archivés. Les suivantes testent les clauses et les branches conditionnelles contre un oracle, puis mesurent les frontières du peigne.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0004/deux_cnf/campagne.py --verifier laboratoire/07_EXPERIMENTS/CYC-0004/deux_cnf/resultats.json
python3 -B laboratoire/07_EXPERIMENTS/CYC-0004/obdd/campagne.py --comparer laboratoire/07_EXPERIMENTS/CYC-0004/obdd/resultats.json
python3 -B laboratoire/07_EXPERIMENTS/CYC-0004/passage_ternaire.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0004/encodage_hwb.py
python3 -B laboratoire/07_EXPERIMENTS/CYC-0004/arbre_hwb.py
```
