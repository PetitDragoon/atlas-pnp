# Programme X : symétries pliées, idempotentes et cycliques du cas nº 16

Réponse du programme X à la [question figée](../QUESTION.md) du 3 décembre 2026 (SHA-256 `46605b4d01acfc7422c06e206edffbbb614f44af5c9accdeb9e56ed468c1db90`). Écrit sans consulter le dossier `../y/`.

## Verdicts

| n | Verdict | Statut | Temps du CEGAR | Instance finale (variables, clauses) | Preuve LRAT (ajouts RUP) | Noyau (matrices) | Influences |
|---|---|---|---|---|---|---|---|
| 3 | **existe** : MAJ₃, seule solution | témoin contrôlé deux fois | 0,3 s | 1 variable | — | — | voir plus bas |
| 5 | **existe** : MAJ₅, seule solution | témoin contrôlé deux fois | 0,3 s | 3 variables | — | — | voir plus bas |
| 7 | **existe** : MAJ₇, seule solution | témoin contrôlé deux fois | 0,7 s | 9 variables | — | — | voir plus bas |
| 9 | **n'existe pas** | **certifié** | 0,15 s | 29 ; 1 752 | 87 | 7 | — |
| 11 | **n'existe pas** | **certifié** | 0,4 s | 93 ; 11 036 | 25 | 23 | — |
| 13 | **n'existe pas** | **certifié** | 1,1 s | 315 ; 49 657 | 20 | 12 | — |
| 15 | **n'existe pas** | **certifié** | 2,6 s | 1 095 ; 94 845 | 99 | 10 | — |
| 17 | **n'existe pas** | **certifié** | 5,5 s | 3 855 ; 242 828 | 121 | 13 | — |
| 19 | **n'existe pas** | **certifié** | 9,7 s | 13 797 ; 234 171 | 136 | 147 | — |
| 21 | **n'existe pas** | **certifié** | 179 s | 49 939 ; 851 229 | 13 409 | 1 510 | — |
| 23 | **non atteint** | — | 3 essais : 1 200 s, 1 200 s, 1 500 s | 182 361 ; 4 144 712 au dernier arrêt | — | — | — |

« Seule solution » : aux arités 3, 5 et 7, `compter_petits.py` énumère toutes les fonctions pliées, idempotentes et cycliques (2, 8 et 512) et n'y trouve qu'une symétrie, la majorité.

Les arités 9 et 11 confirment la mesure du cycle 82, cette fois avec certificat. Par la proposition 6 du cycle 82 (identification des coordonnées modulo m), l'absence à 9 donne aussi l'absence à 27, 45, … ; l'absence à 11, 13, … donne l'absence à leurs multiples impairs. L'existence à 3, 5, 7 n'entraîne rien pour 15 ou 21, qui sont traités directement.

## Influences des témoins (fractions exactes)

Une fonction cyclique a toutes ses influences égales : l'influence maximale vaut l'influence totale divisée par n. Inf_i^(p)[f] = Pr_{x∼μ_p}[f(x) ≠ f(x ⊕ e_i)].

| n | Totale, uniforme | Maximale, uniforme | Totale, μ_{4/9} | Maximale, μ_{4/9} |
|---|---|---|---|---|
| 3 | 3/2 | 1/2 | 40/27 ≈ 1,481481 | 40/81 ≈ 0,493827 |
| 5 | 15/8 | 3/8 | 4000/2187 ≈ 1,828989 | 800/2187 ≈ 0,365798 |
| 7 | 35/16 | 5/16 | 1120000/531441 ≈ 2,107478 | 160000/531441 ≈ 0,301068 |

Tables de vérité : `n3_temoin.txt`, `n5_temoin.txt`, `n7_temoin.txt` (caractère d'indice x = f(x), bit i de x = coordonnée i). Contrôles et calculs : `temoins_verification.txt`.

## Méthode

### Codage (cyclicité, pliage, idempotence dans les variables)

`cegar_x.cpp`, recopié et réécrit à partir de l'idée du CEGAR du cycle 82 (`CYC-0082/c/cegar.py`), sans import. Pour n impair :

- rep(x) est la plus petite rotation de x ; rep(x) ≠ rep(¬x), car x et ¬x n'ont pas le même poids ;
- on parcourt x = 1, …, 2ⁿ − 2 ; si rep(x) = x et x < rep(¬x), l'orbite de x reçoit la variable suivante ;
- lit(y) = +v(rep(y)) si rep(y) < rep(¬y), sinon −v(rep(¬y)) ; f(0…0) = 0 (littéral faux, omis) et f(1…1) = 1 (une clause qui le contiendrait serait tautologique : elle n'est jamais émise).

Une affectation des variables définit donc exactement une fonction pliée, idempotente et cyclique, et réciproquement.

### Boucle CEGAR

Un solveur CaDiCaL 3.1.0 incrémental (bibliothèque) propose f. Pour chaque matrice 5 × n à colonnes dans A, la clause « au moins une ligne r non nulle a lit(r) vrai » est ajoutée. Les matrices viennent de quatre sources :

1. **Fouille préalable de clauses courtes**, indépendante de f : recherche locale sur les matrices qui minimise le nombre de littéraux distincts de la clause, en écartant les clauses tautologiques ; on garde les clauses à au plus 3 littéraux. C'est l'ingrédient décisif (voir « Surprises »).
2. **Contre-exemples** : recherche locale (minimiser le nombre de lignes envoyées sur 1 par f), jusqu'à 2 048 par tour.
3. **Raccourcissement** : chaque contre-exemple est déplacé, tant que ses cinq lignes restent des zéros de f, vers une matrice dont la clause a moins de littéraux.
4. **Images** : chaque matrice est accompagnée de ses images par i ↦ a·i mod n, a premier avec n. Ces permutations normalisent la rotation ; chaque image est une matrice explicite à colonnes dans A, donc sa clause est valide pour la même raison.

Si la recherche locale ne trouve rien, un SAT exact (CaDiCaL, variables « la colonne i est le mot k », une clause par ligne et par point de f⁻¹(1)) décide s'il existe une matrice violée ; s'il n'en existe pas, f est un témoin. Ce contrôle exact n'est construit que pour n ≤ 19 ; il n'a servi qu'aux arités 3, 5, 7.

Commande utilisée de 3 à 19 : `./cegar_x N 1200 . 1 symcourt 2048 30000 3` (limite 1 200 s, graine 1, options `sym` et `court`, 2 048 contre-exemples par tour, 30 000 essais de fouille, longueur cible 3). Pour n = 21 : fouille de 300 000 essais. Pour n = 23 : voir le journal des essais.

Le programme est déterministe pour une graine donnée : une seconde exécution redonne les mêmes fichiers `n9.cnf` et `n13.cnf`, à l'octet près (empreintes identiques).

### Pourquoi l'insatisfiabilité du fichier CNF implique l'absence

Toutes les clauses du fichier `nN.cnf` sont des clauses de matrices explicites, listées dans le même ordre dans `nN.matrices` (une ligne par clause : n chiffres de 0 à 5, le chiffre i désigne la colonne i, dans l'ordre 00111, 01011, 01100, 01101, 10001, 10010). Il n'y a aucune autre clause : la cyclicité, le pliage et l'idempotence sont dans le codage.

Soit f une symétrie pliée, idempotente et cyclique d'arité n. Donnons à chaque variable la valeur de f sur l'orbite qu'elle nomme. La cyclicité rend f constante sur chaque orbite, le pliage donne la valeur opposée sur l'orbite complémentaire, l'idempotence fixe f(0…0) = 0 et f(1…1) = 1. Donc f(y) est la valeur de lit(y) pour tout y. Pour une matrice M dont les colonnes sont dans A, la propriété de symétrie donne une ligne r avec f(r) = 1 ; comme f(0…0) = 0, r est non nulle et lit(r) est vrai, donc la clause de M est satisfaite. Chaque clause est ainsi une conséquence de la définition, et toute symétrie de ce type satisfait le fichier entier. Si le fichier est insatisfiable, il n'en existe aucune.

Ce raisonnement ne dépend pas de la façon dont les matrices ont été trouvées (recherche locale, fouille, images) : seul compte que chacune ait ses colonnes dans A, ce que le contrôle suivant vérifie.

### Chaîne de certification (`certifier.py N`)

1. `verifier_cnf.py` reconstruit chaque clause depuis sa matrice, avec un codage des orbites réécrit en Python (rotation par chaînes de caractères, numérotation recalculée), et exige l'égalité exacte avec le fichier CNF, clause par clause, ainsi que le nombre de variables. Un test de mutation (un chiffre changé dans une matrice) est bien rejeté.
2. `cadical -q --lrat --no-binary --factor=0 nN.cnf nN.lrat`, nouvelle exécution du binaire CaDiCaL 3.1.0, code de sortie 20. `--factor=0` interdit les variables d'extension, pour une trace purement RUP.
3. `verifier_lrat_x` rejoue la trace : copie du contrôleur C++ du cycle 71 (`CYC-0071/verifier_rup.cpp`), dont seule la borne de 256 variables est levée (le nombre de variables est lu dans l'en-tête, la remise à zéro des valeurs suit les variables touchées ; le `diff` avec l'original se limite à ces lignes, la logique de contrôle est inchangée).
4. Le contrôleur Python du dépôt (`CYC-0071/verifier_lrat.py`, chargé tel quel) rejoue aussi chaque trace.

Les deux contrôleurs acceptent toutes les traces des arités 9 à 21.

**Noyaux.** `extraire_noyau.py` remonte les indications de la trace depuis la clause vide et garde les clauses d'entrée réellement utilisées (`nN_noyau.cnf`, `nN_noyau.matrices`). Chaque noyau a été recontrôlé par la même chaîne (reconstruction depuis les matrices, CaDiCaL, deux contrôleurs). Ce sont des certificats autonomes et très courts : 7 matrices suffisent pour n = 9, 13 pour n = 17.

## Fichiers

Programmes : `cegar_x.cpp` (CEGAR, compilé en `cegar_x`), `verifier_cnf.py`, `verifier_lrat_x.cpp` (compilé en `verifier_lrat_x`), `certifier.py`, `extraire_noyau.py`, `verifier_temoin.py`, `compter_petits.py`. Compilation : `clang++ -O2 -std=c++17 -I/opt/homebrew/include cegar_x.cpp /opt/homebrew/lib/libcadical.a -o cegar_x` et `clang++ -O2 -std=c++17 verifier_lrat_x.cpp -o verifier_lrat_x`.

| Arité | `nN.cnf` (SHA-256) | `nN.lrat` (SHA-256) |
|---|---|---|
| 9 | `c3f6991e9d933347671c4b7ae35d10de03baac2780c09c32a03a908471277868` | `117ab5f2f2441616e5bc23f21c2a98a643f06f0a5cb59c42a3226a2d85f72814` |
| 11 | `6737ed3c4640b46cdf6f803a0337187a46b28e053d8e5109dc186eadb09fe1e9` | `2498c75a1f5de01c404ffedee654afeb218650dca9dcb20a3f3715d5dc0a1e34` |
| 13 | `59d4d877b885e4652820e431f75369474855f58804b30a27b1205e2d92a2d10a` | `4d174afa34e63ba4322323f07d5adf325fa6d6ce3aa27dd4a05c0fbd88a6c2f0` |
| 15 | `6893f1308091a3a0a8688d52a36fdd2cd64c68ace296062f5d0f332ec6e0afd2` | `3046752f0a24d466e071f2bb3e738f9b67ff5fd6c7e10d6b0665fcfe37616104` |
| 17 | `e949007bdc4bde42f1ca2e6a39c94595880acd9b9cbd9b8d8daa735a5a9009b7` | `1ae0234a1848c86c63311337d1f9ae1f8df725c37c7a8c37db9d98e3c560c40f` |
| 19 | `104b0479ecd5a0c297d88935a1fe240f61ca2cfc33262179d5bc2b8614f7186a` | `591fb6f7d4cef9ad2e8cdf8f8f0bb1e2577b81929950eb5d0d583431ff09bee9` |
| 21 | `18d7012b0b5df47d37187678893922f4350aeebe91fe4b293e17dbe5477fbe3c` | `cbf0755314047e2919a84530e37023019973708673d5a75009b7403e5efb141f` |

Tous ces fichiers pèsent moins de 50 Mo et sont présents dans le dossier, avec `nN.matrices` (le plus gros : `n21.matrices`, 18,7 Mo). Journaux du CEGAR : `nN.journal` ; sorties avec temps et mémoire (`/usr/bin/time -l`) : `run_N.out`.

## Témoins : contrôle indépendant du CEGAR (`verifier_temoin.py`)

- pliage, idempotence et cyclicité lus directement sur la table ;
- symétrie par un SAT codé autrement : variables = bits des lignes (et non choix des colonnes), appartenance de chaque colonne à A par 26 clauses de motifs interdits, chaque ligne évite chaque point de f⁻¹(1) ; résolu par **kissat 4.0.4** (le CEGAR utilise CaDiCaL) ; UNSAT = symétrie ;
- symétrie par énumération des 6ⁿ matrices avec élagage par préfixe (aucun solveur), pour n ≤ 9.

Les trois témoins passent les trois contrôles. Test négatif : MAJ₉ est rejetée par les deux méthodes (pliée, idempotente, cyclique, mais pas une symétrie), en accord avec l'absence certifiée à 9.

## Journal des essais (coût mesuré)

Toutes les durées sont des temps de calcul mesurés (horloge murale, un cœur par exécution, plusieurs exécutions en parallèle), pas des budgets.

1. **CEGAR simple** (une matrice par contre-exemple, 64 par tour, sans images ni fouille, comme au cycle 82) : n = 9 en 0,0 s, n = 11 en 16,8 s, dont 10,5 s pour la dernière résolution (93 variables, 2 176 clauses ; trace LRAT de 127 Mo). À n = 13 et 15, une seule résolution du problème principal dépasse 10 minutes : arrêté.
2. **Avec les images multiplicatives** : n = 11 en 1,7 s ; n = 13, 15, 17 bloquent encore sur des résolutions de 50 à 85 s par tour.
3. **Avec raccourcissement et 2 048 contre-exemples par tour** : n = 9 à 15 en moins d'une seconde chacune ; n = 17 bloque au 4e tour (98 048 clauses, plus de 10 minutes de résolution, de même pour kissat et CaDiCaL en mode `--sat` ou `--unsat` sur l'instance extraite).
4. **Avec la fouille de clauses courtes (longueur ≤ 3)** : c'est la version finale, celle du tableau. n = 9 à 19 se décident au premier tour, sans contre-exemple : les clauses de la fouille suffisent. n = 21 demande une fouille de 300 000 essais (`./cegar_x 21 1200 . 1 symcourt 2048 300000 3`, 179 s dont 178,7 s de fouille, 71 450 clauses courtes, 851 229 avec les images).
5. **n = 23** : trois essais de 20 à 25 minutes. Fouille de 30 000, 300 000 puis 900 000 essais (graines 1, 1, 2). Chaque fois, le CEGAR enchaîne des tours dont la résolution principale atteint 1 à 4 minutes, et s'arrête à la limite : 55 tours et 2 503 677 clauses, 49 tours et 2 891 438 clauses, 44 tours et 4 144 712 clauses (100 464 clauses courtes, 2 207 304 avec les images, 935 s de fouille). Mémoire maximale 1,1 à 1,6 Go. Journaux : `n23_essai1.journal` à `n23_essai3.journal`, `run_23_essai*.out` ; empreintes des instances partielles, non conservées (88 à 117 Mo) : `n23_partiel.sha256`. Verdict : **non atteint**, ni existence ni absence.

**Sonde affine (mesure seulement, dossier `sonde_affine/`).** Option `affine` : on impose en plus l'invariance par i ↦ a·i mod n, donc on ne cherche que les symétries invariantes sous le groupe affine. Une absence n'y vaut que pour ces fonctions-là ; c'est une sonde d'existence rapide, sans certificat. Résultat : MAJ₃, MAJ₅, MAJ₇ retrouvées ; aucune symétrie affine-invariante pour n = 9 à 23, en particulier à 23 (8 384 variables, 55 244 clauses, 71,8 s). Les arités 3 à 19 ont été lancées avant l'ajout de la fouille (`affinesymcourt 2048`), 21 et 23 avec une fouille de 100 000 essais.

## Surprises

1. **Aux arités 3, 5 et 7, la seule symétrie pliée, idempotente et cyclique est la majorité.** Les petites arités n'offrent donc aucune autre famille à prolonger.
2. **Les certificats d'absence sont minuscules.** Le noyau extrait de la trace tient en 7 matrices pour n = 9, 23 pour n = 11, 12 pour n = 13, 10 pour n = 15, 13 pour n = 17, 147 pour n = 19 et 1 510 pour n = 21. Les clauses du noyau ont 1 à 3 littéraux, et la réfutation se réduit presque à de la propagation unitaire (de 4 à 13 ajouts RUP pour les noyaux de 9 à 17). Les matrices des noyaux sont presque périodiques (motifs de période 3 ou 4 sur les colonnes). Un argument combinatoire uniforme, valable pour tout n impair ≥ 9, paraît plausible ; ce calcul ne le fournit pas.
3. **Structure des clauses courtes.** Une matrice dont les colonnes ne prennent que les mots 00111, 01011 et 01100 a une ligne nulle, et ses trois autres lignes distinctes sont les complémentaires des trois parts X, Y, Z d'une partition des coordonnées. Avec le pliage, sa clause s'écrit ¬f(X) ∨ ¬f(Y) ∨ ¬f(Z). Ainsi f⁻¹(1) ne contient aucune partition en trois parts, et (par le pliage) la réunion de deux parties disjointes de f⁻¹(1) est encore dans f⁻¹(1). Quand 3 divise n, les partitions en trois translatés d'une même partie donnent des clauses unitaires (f = 0 sur ces orbites) : on en trouve à 9 et à 15.
4. **La difficulté venait du codage, pas du problème.** Le CEGAR du cycle 82, qui ajoute une clause par contre-exemple, s'enlise dès n = 13. Ses contre-exemples sont longs : la clause d'une matrice quelconque a 4 ou 5 littéraux. Une fouille des matrices à clause courte, indépendante de f, suffit à elle seule de 9 à 19, sans aucun tour de contre-exemple.
5. À n = 23, le problème principal redevient difficile malgré 100 464 clauses courtes. La densité de clauses courtes par variable baisse quand n grandit (182 361 variables à 23). L'ingrédient qui manque est une famille explicite de matrices à clauses courtes, construite d'après la forme des noyaux plutôt que tirée au hasard.

## Environnement

Apple M2 Pro (12 cœurs), 16 Go, macOS 27.2 ; Apple clang 21.0.0 (`clang++ -O2 -std=c++17`, liaison statique à `/opt/homebrew/lib/libcadical.a`) ; CaDiCaL 3.1.0 (bibliothèque et binaire), kissat 4.0.4, Python 3.14.8 (bibliothèque standard seule). Aucune opération git, aucun accès réseau.

## Ce que ce test ne dit pas

Comme le dit la question figée : une absence aux arités testées ne démontre pas C2, et une existence aux arités 3, 5, 7 ne réfute pas la méthode. Les certificats portent sur les arités impaires 9 à 21 (et, par la proposition 6, sur leurs multiples impairs).
