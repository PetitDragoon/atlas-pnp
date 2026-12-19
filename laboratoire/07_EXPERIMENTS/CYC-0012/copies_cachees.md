# Copies cachées par des clauses ternaires

Sur dix entrées satisfaisables, le compilateur de CYC-0012 refuse la coupe des ports **et** la racine. À la coupe, chaque certificat contient une résolvante non tautologique de largeur quatre. Une passe d’absorption des gardes privés avant le compilateur suffit à retrouver dans les dix cas le support à deux branches et une décision vraie à la racine.

## Entrée et coupe effective

Partir du bloc des ports copiés de CYC-0010. À chaque port, remplacer les deux implications `E = (¬s ∨ c)` et `D = (s ∨ ¬c)` par quatre clauses `(E ∨ h), (E ∨ ¬h), (D ∨ k), (D ∨ ¬k)`. Les gardes h et k sont privés et frais pour ce port et pour cette implication. Les deux clauses d’un même garde sont satisfaites exactement lorsque l’implication l’est, quelle que soit la valeur du garde. Le modèle historique se prolonge donc en attribuant zéro à tous les nouveaux gardes. Le script vérifie ce modèle sur chaque occurrence de la formule entière, clique comprise.

Le bloc a `d = 22n − 20` noms et `32(n − 1) + 1` clauses. La clique binaire positive extérieure possède `q = d + 1` noms, dont les n entrées x et le drapeau a. Tant qu’un privé local subsiste, son degré dans le graphe rempli est au plus d − 1. Chaque nom de clique garde au moins q − 1 voisins. Les privés sont donc éliminés avant la clique par l’ordre de degré minimum. Les clauses du bloc sont toutes incidentes à des privés et reliées par ces privés le long de la chaîne. Le script contrôle le préfixe d’ordre, l’égalité exacte des ensembles de feuilles et la frontière brute reconstruite par l’ancien plan. Les marques du générateur servent uniquement à identifier la coupe témoin pour ce contrôle. Les procédures de compilation et d’absorption reçoivent les clauses et le bord brut.

La présentation I conserve les noms et l’ordre historiques du bloc. La présentation R applique une permutation déterministe des identifiants, mélange les occurrences et inverse les littéraux de chaque clause. L’arbre est recalculé sur chaque entrée.

## Refus et réparation à la coupe

Les deux clauses opposées sur h ont trois noms et représentent deux mots interdits de parités opposées. Aucun des deux masques ne forme une moitié de cube complète. La première lecture ne produit aucune équation de copie et les gardes ont deux occurrences. La condensation historique exige deux privés présents sur les mêmes quatre occurrences. Les compteurs de paquets, substitutions, condensations et retraits sont tous nuls. Le secours tente alors une projection par résolution.

À n = 3 en présentation I, la coupe est le nœud 2071. Les clauses parentes `(−15, −13, 5)` et `(−18, −16, −5)` fournissent sur le pivot 5 la résolvante `(−18, −16, −15, −13)`. Pour chaque présentation et chaque taille, le script recalcule la résolvante et vérifie les seize mots de ses quatre coordonnées sur les deux clauses parentes. Il effectue le même contrôle du certificat à la racine, lors d’une compilation séparée au bord vide.

La passe expérimentale parcourt les occurrences des seuls noms privés. Elle remplace `(C ∨ h) ∧ (C ∨ ¬h)` par C si h a exactement deux occurrences, une de chaque signe, avec le même reste normalisé. Deux paires admissibles distinctes ne peuvent partager une clause. Si deux pivots h et k apparaissaient dans une clause commune, le jumeau pour h contiendrait k et le jumeau pour k contiendrait h, donnant à chacun trois occurrences. Une seule passe simultanée suffit ici. Son index occupe un espace linéaire dans le nombre d’occurrences et chaque comparaison de restes traite au plus deux littéraux après normalisation. Les accès au dictionnaire et les opérations sur identifiants ont le coût de leur représentation.

Sur ces entrées, la passe rétablit les huit implications par étage de chaîne. Les copies visibles permettent ensuite au moteur de récupérer les quatre clauses de chaque équation XOR. Après projection des sorties privées, il rend deux branches : a vaut 1, ou les n entrées ont une somme paire. Ce descripteur emploie n + 1 coordonnées au total. Pour `a = 0`, chaque entrée x est essentielle puisque la changer inverse la parité. Lorsque la parité est impaire, changer a change également la réponse.

## Mesures

Les colonnes DPLL sont les décomptes pour **une** présentation. Pour les dix entrées, le script traite 224 mots du bord par DPLL sur les seules feuilles brutes, dont 168 admis. Le DPLL et les deux branches obtenues concordent sur tous ces mots. Les tirets correspondent aux tailles sans énumération DPLL. La colonne des absorptions compte les paires traitées avant d’appeler le moteur. Les trois dernières colonnes comptent respectivement les copies substituées, les condensations et les équations récupérées par le moteur après cette passe.

| n | Clauses totales | Feuilles à la coupe | Nœuds I / R | DPLL admis / essayés | Absorptions | Substitutions | Condensations | Paquets |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1 146 | 65 | 2 071 / 1 820 | 12 / 16 | 16 | 8 | 8 | 2 |
| 4 | 2 443 | 97 | 4 528 / 4 528 | 24 / 32 | 24 | 12 | 12 | 3 |
| 5 | 4 224 | 129 | 7 936 / 7 936 | 48 / 64 | 32 | 16 | 16 | 4 |
| 8 | 12 471 | 225 | 23 939 / 23 636 | — | 56 | 28 | 28 | 7 |
| 16 | 55 759 | 481 | 109 030 / 98 791 | — | 120 | 60 | 60 | 15 |

Sur les dix coupes, la règle brute fait un tour et rencontre le refus à la première ou à la deuxième paire de résolution. Après la passe expérimentale, le moteur fait trois tours et évalue 120, 180, 240, 420 et 900 affectations locales pour ses condensations, respectivement. À n = 16, les deux branches admettent analytiquement 98 304 des 131 072 clés du bord. À la racine, la règle brute refuse dix fois et la variante expérimentale, appliquée de nouveau aux clauses de l’entrée entière et au bord vide, rend dix fois vrai.

## Reproduction et portée

Depuis la racine du projet, la commande suivante écrit la campagne sur sa sortie standard.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0012/copies_cachees.py
```

Le [relevé JSON](copies_cachees.json) donne les certificats, le coût observé par opération, les branches signées par identifiants et les décomptes DPLL. Le [script](copies_cachees.py) contient les assertions de reproduction. Ces mesures portent sur cinq tailles et deux présentations déterministes. La réparation reste une variante expérimentale séparée de la règle évaluée.
