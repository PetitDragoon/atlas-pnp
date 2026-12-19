# CYC-0060 · Contrôle de correspondance

Contrôle interne du 28 novembre 2026 par Controle60. L'énoncé gelé vise le niveau 3. La correspondance examinée ici concerne la preuve mathématique et le programme Python. Le cycle ne dispose d'aucune cible Lean gelée, compilation de théorème ou liste d'axiomes contrôlée par le noyau.

Les pièces relues sont la [démonstration](../../05_PROOFS/DRAFTS/CYC-0060.md), d'empreinte SHA-256 `6a6683ba2fc5b0e3ef1f05eaa2349cd6e8326c2ebb74d469c603d755aa88cf9e`, et le [compteur](compter.py), d'empreinte `9333ac1c267bfd678c2ba0cdd0328e4decdbf9a746a1b82b62bebbbae459f490`. La commande sur le [témoin mélangé](temoin-44.cnf), d'empreinte `d8aa912f6472d2d0b70ce3803f84ad505397b19d5331ce0f026af4872b1517de`, retourne les littéraux centraux +10 et +15 dans les noms du fichier.

## Entrée, reconnaissance et quantificateurs

Pour tout DIMACS valide, le mode strict cherche une permutation circulaire de **tous** les noms déclarés et une seule paire de littéraux signés commune à **toutes** les clauses restantes. L'entrée est lue en entier, avec en-tête, clauses terminées par zéro et contrôle des noms. Les répétitions de littéraux et de clauses sont contractées et les clauses tautologiques sont écartées. La relation examinée porte sur cet ensemble normalisé. Les mots booléens comptés sont des affectations aux noms étiquetés. Une renumérotation préserve leur nombre. Aucun quotient par rotation ou réflexion des mots n'intervient.

Un support extérieur au cercle qui porterait à la fois le triple tout positif et le triple tout négatif imposerait deux règles résiduelles sans littéral signé en commun. Par conséquent, dans chaque décomposition admissible, la collection des supports portant les deux triples uniformes est exactement celle des fenêtres. Une règle identique à une clause obligatoire a disparu comme doublon. Une clause mixte sur le même support reste à vérifier. Le centre est cherché dans l'intersection **signée** du résidu. Toute paire de cette intersection convient, ses deux noms étant distincts par la normalisation et le contrôle d'arité. Pour un résidu vide, toute paire est un témoin possible.

Dans un cercle de cinq noms, chaque paire adjacente apparaît dans deux fenêtres et chacune des cinq autres dans une seule. Dès six noms, les paires à distance deux apparaissent une fois et celles à distance au moins trois n'apparaissent jamais. Le graphe des paires de multiplicité deux détermine ainsi le cercle à rotation et réflexion près. Le programme vérifie les degrés, le parcours couvrant, sa fermeture et l'égalité de toutes les fenêtres reconstruites avec celles extraites. La comparaison exclut aussi un ensemble de fenêtres parasite qui passerait le seul test des degrés.

## Signes et compteur

Écrivons `F(U)` pour le nombre de mots du cercle qui rendent faux tous les littéraux de `U`. Une fixation incohérente donne immédiatement zéro. Pour une paire `P` et les derniers littéraux `rᵢ` des clauses résiduelles, le total est `F(∅) − F(P) + F(P ∪ {−rᵢ})`. L'opposé du pétale dans le troisième terme lui impose d'être **vrai**. Les pétales contradictoires annulent ce terme. Le cas sans règle donne directement `F(∅)`. Si le mode élargi isole une clause exceptionnelle `E`, il retranche le même calcul conditionné à la fausseté de tous les littéraux de `E`. Sa portée dépend de la reconstruction préalable du cercle. Les plafonds sont respectivement trois et six transferts.

Le transfert conserve les deux premiers bits `a,b` et les deux derniers `x,y`, soit au plus seize états. Chaque entrée compte les préfixes admissibles avec ces quatre bits. L'initialisation donne une unité pour `(a,b,a,b)` compatible avec les deux premières fixations. Prolonger par `z` exige la fixation locale et exclut `x=y=z`. À la fermeture, les deux fenêtres restantes excluent `x=y=a` et `y=a=b`. Tout mot étiqueté admis suit exactement un chemin depuis ses deux premiers bits.

## Taille binaire

Avec les notations du § 5 de la preuve, un champ de littéral valide représente un nom de taille au plus `b = ⌈log₂(n+s+2)⌉` bits. Les zéros initiaux participent à la longueur `L` du texte. La lecture séquentielle chiffre par chiffre coûte au plus `O(Lb)` dans le modèle indiqué. La normalisation trie les occurrences de chaque clause, élimine les tautologies et rejette une largeur normalisée supérieure à trois **avant** le tri global. Les tris restants comparent des enregistrements de taille bornée en nombre de noms. Leur coût total est `O(s log(s+2) b)`. Le programme exige autant de supports opposés que de noms déclarés avant de construire la table indexée par les noms. Après ce filtre, `n ≤ s`.

Un passage comporte au plus 32 prolongements par position, sur des comptes de préfixes de `n+1` bits au plus. Les sommes signées finales tiennent sur `O(n)` bits. Les trois passages et la préparation des fixations coûtent donc `O(n²+(n+t)b)` opérations binaires après reconnaissance, y compris quand le nombre `t` de règles augmente. Le mode élargi multiplie les plafonds par une constante. Ces majorants portent sur l'algorithme à adressage de tableaux décrit au § 5. Les temps d'exécution en secondes dépendent de l'interpréteur.

J'ai également exercé la commande sur un cercle de cinq noms avec des champs précédés de 5 000 zéros et une clause coupée sur deux lignes. Elle retrouve ses dix modèles. Un fichier valide sans clause dont l'en-tête déclare un nombre de variables de 5 000 chiffres reçoit un refus de décomposition. Une occurrence du nom 6 sous un en-tête de cinq noms déclenche une erreur de lecture.

## Recalcul indépendant

J'ai utilisé une matrice de dimension quatre, indexée par les couples de bits. Pour chaque position `i`, son coefficient de `(a,b)` à `(c,d)` vaut un si `b=c`, si `a,b,d` ne sont pas tous égaux et si `b` satisfait la fixation à cette position. Il vaut zéro sinon. La trace du produit de ces matrices compte les marches fermées avec une origine fixée, en bijection avec les mots du cercle. Sur les **243** fixations partielles à cinq positions et les **729** à six positions, l'énumération directe, cette trace et le transfert du programme ont donné le même entier. Les cercles libres ont respectivement 10 et 20 mots.

Pour le témoin de 44 lampes, les règles positives portent sur `1,3,i` pour tous les indices impairs de 5 à 43. Dans la classe `00`, j'ai fixé les vingt autres positions impaires à un. Pour chaque autre valeur de la paire, j'ai laissé ces positions libres.

| Valeur des positions 1 et 3 | Cercle seul | Avec les vingt règles |
|---|---:|---:|
| 00 | 350 704 367 | 4 |
| 01 | 433 494 436 | 433 494 436 |
| 10 | 433 494 436 | 433 494 436 |
| 11 | 350 704 367 | 350 704 367 |
| **Total** | **1 568 397 606** | **1 217 693 243** |

J'ai également comparé le mode strict aux douze ordres non orientés sur cinq noms pour un cercle fixé enrichi par zéro, une ou deux des 70 clauses ternaires distinctes disponibles hors de ses dix clauses obligatoires. Sur les 2 486 ensembles, 531 ont un certificat et 1 955 sont refusés. Chacun des 531 entiers concorde avec une table de vérité à 32 affectations. Ce test couvre exactement cet univers fini.

Enfin, l'énumération des 256 affectations pour chacune des quatre mutations à huit noms de la démonstration redonne successivement 43, 35, 30 et 27 modèles, pour 46 sur le cercle seul. Les deux premiers certificats stricts donnent les paires respectives `(1,2)` et `(1,4)`. Dans les deux derniers cas, les refus stricts indiquent respectivement l'absence de paire et l'arité de la règle. Le mode à une exception retrouve exactement les totaux 30 et 27 en six transferts.
