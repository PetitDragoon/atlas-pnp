# CYC-0083 · Expérience du calculateur

Calculateur du cycle 83 (phase 6), 3 décembre 2026. Dossier de l'expérience : [`07_EXPERIMENTS/CYC-0083/`](../CYC-0083/README.md). Pièces lues : l'énoncé (`01_PROBLEM/cycle-0083/spec.md`, R3 et R5), la carte (O4, O8), la confrontation et les trois explorations, les programmes des explorateurs. Je n'ai lu ni la démonstration en cours de rédaction, ni les notes de la direction.

## Questions et réponses

**Les programmes des trois explorateurs donnent-ils le même verdict quand on les relance hors de leurs dossiers de travail ?** Oui. Copiés dans `07_EXPERIMENTS/CYC-0083/`, les trois contrôles sans solveur et les chaînes de certification de bout en bout ont réussi aux arités 23, 25, 29 et 31, et à la plus grande arité de chaque programme : 101 pour A, 63 pour B, 251 pour C. Les fichiers produits sont identiques, octet pour octet, à ceux des explorateurs.

**L'idempotence est-elle vraiment nécessaire, d'après un code qui ne doit rien aux explorateurs ?** Oui. Mon propre programme vérifie que ¬MAJ_n, qui n'est pas idempotente, est pliée, cyclique et symétrie à toutes les arités impaires de 9 à 61 : exhaustivement à 9 et 11, par 2 × 10⁵ matrices tirées au-delà. Il vérifie aussi que la majorité est une symétrie à 7 (exhaustif) et ne l'est plus à 9. À 9, il compte exactement 15 120 matrices violées et en exhibe une.

**Qu'est-ce qui est calculé, et qu'est-ce qui n'est qu'un budget ?** Tout ce qui figure dans ce rapport a été exécuté le 3 décembre 2026 sur la machine du carnet, avec la durée mesurée. Aucun budget n'a été fixé, et aucune arité n'a été annoncée sans avoir été exécutée. Le calcul ne couvre que des arités finies : l'énoncé pour toutes les arités reste l'affaire de la démonstration.

## Ce que le carnet savait déjà

- Requête par les mots `memoire.py mots "LRAT vérificateur"` : une fiche sans rapport (glace de période quatre).
- Requête par le sens « contrôle indépendant d'un certificat d'insatisfiabilité LRAT et recalcul des clauses » (`mots_sens.py`, k = 10) : retenues et lues en entier, la fiche [aucune symétrie cyclique de 9 à 23](../../../fiches/2026-12-03-aucune-symetrie-cyclique-du-cas-16-de-9-a-23.md) (programmes X et Y, LRAT, deux vérificateurs chacun, 23 par Y seul) et la fiche [un verdict juste peut cacher un certificat faux](../../../fiches/21-benchmark-certificats.md) (exiger un certificat que le correcteur contrôle seul, éprouver le correcteur par une variante fausse). Les autres résultats venaient de la veille d'OpenAI et d'un dépôt extérieur, sans rapport direct avec ce calcul.
- La confrontation (`03_EXPLORATION/CYC-0083-confrontation.md`) donnait les couvertures annoncées : A, 31 certificats de 11 à 101 (3 ∤ n) et pas de preuve contrôlés de 11 à 1 001 ; B, 28 certificats de 9 à 63 et pas de preuve contrôlés de 3 à 301 ; C, 122 certificats de 9 à 251.

Ce que ce rapport ajoute : la relance de tout cela hors des dossiers de travail, la comparaison des empreintes, une seconde vérification de tous les certificats conservés, des essais de certificats faussés et un contrôle croisé écrit sans le code des explorateurs.

## Environnement

| Élément | Version |
|---|---|
| Machine | Apple M2 Pro, 12 cœurs, 16 Go |
| Python | 3.14.8 (`/opt/homebrew/bin/python3`) |
| CaDiCaL | 3.1.0 |
| kissat | 4.0.4 |
| Compilateur | Apple clang 21.0.0, `-O2` (`c++ -std=c++17` pour le C++) |
| Vérificateur du cycle 71 | `07_EXPERIMENTS/CYC-0071/verifier_lrat.py`, appelé sans modification |
| Vérificateurs X et Y | `07_EXPERIMENTS/C2-cyclique/{x/verifier_lrat_x.cpp, y/verifier_lrat_y.cpp}`, compilés sans modification |

## Le dossier constitué

`laboratoire/07_EXPERIMENTS/CYC-0083/`, **3,2 Mo** après nettoyage des exécutables (plafond visé : 50 Mo).

| Sous-dossier | Programmes copiés | Certificats gardés | Empreintes de tous les certificats |
|---|---|---|---|
| `a/` | `preuve_uniforme.py`, `verifier_certificat.py`, `test_adverse.py` | `preuve_nN.{cnf,lrat,matrices}` pour N = 23, 25, 29, 31, 101 | 94 fichiers (31 arités de 11 à 101) |
| `b/` | `verifier_preuve.py`, `plages.cpp`, `certifier.sh`, `verifier_provenance.py`, `lrat_c71.py`, `noyau.py`, `anti_majorite.py` | `cert/nN/` (noyau, matrices, variables, LRAT) pour N = 23, 25, 29, 31, 63 | 168 fichiers (28 arités de 9 à 63) |
| `c/` | `gen4.c`, `lratcheck.c`, `witcheck.py`, `templates.py`, `run_n.sh`, `check_ni.py`, plus `extract_core.py` et `lab_lrat.py` (appelés par `run_n.sh`), `run_n2.sh`, `batch.sh`, `batch2.sh`, et les données du témoin non idempotent (`varmap_ni9.txt`, `model_ni9.txt`) | `cN.*` et `rN.{core,var}` pour N = 23, 25, 29, 31, 251 | 867 fichiers (122 arités de 9 à 251, plus des intermédiaires) |
| `croise/` | `controle_croise.py`, `force_brute_9.py`, `temoin_non_idempotent_9.py` (écrits par le calculateur) | — | — |

Plus `construire.sh` (compilation de `plages`, `verif_x`, `verif_y`, `gen4`, `lratcheck` ; `construire.sh nettoyer` les supprime), un README général et un README par sous-dossier avec les commandes exactes. Les journaux d'origine des explorateurs (`lot1.log`, `lot2.log`, `preuve_3_301.log`, `balayage_9_1001.txt`, `log_*.txt`) sont copiés à côté des programmes. Aucune formule géante et aucun exécutable n'est conservé.

**Chemins corrigés.** Trois copies appelaient le vérificateur du cycle 71 par un chemin absolu du dépôt : `a/preuve_uniforme.py`, `b/lrat_c71.py`, `c/lab_lrat.py`. Elles le trouvent maintenant par un chemin relatif au fichier (`../../CYC-0071/verifier_lrat.py`), avec un commentaire à la ligne modifiée. Aucune chaîne ne dépendait d'un chemin des dossiers de travail. `b/certifier.sh` (`./plages`, `./verif_x`, `./verif_y`) et `c/run_n.sh` (`./gen4`, `./lratcheck`) attendent des exécutables locaux, d'où `construire.sh`. Les vérificateurs `verif_x` et `verif_y` de B étaient des exécutables sans source dans son dossier. Leurs messages coïncident avec les sources du test cyclique, et je les recompile à partir de ces sources.

## Résultats

Toutes les commandes ont été lancées depuis la copie (`cd laboratoire/07_EXPERIMENTS/CYC-0083/<sous-dossier>`), sans accès aux dossiers de travail, sauf la seconde vérification des certificats conservés (dernière section), qui lit les certificats d'origine. Durées : temps réel mesuré par `/usr/bin/time`.

### 1. Contrôles sans solveur des pas qui dépendent de n

| Commande | Durée | Sortie | Résultat |
|---|---|---|---|
| `b/` `python3 -B verifier_preuve.py 3 301` | 49,6 s | 152 lignes ; pour chaque n de 3 à 11, « h(1) = 0, lemme G pour l = 2..(n−1)/2 : contrôlés », avec en plus à 9 « 3 matrices, 2 orbites inconnues, 2^2 cas tous contradictoires » et à 11 « 9 matrices, 8 orbites inconnues, 2^8 cas tous contradictoires » ; de 13 à 301, « h(1) = 0, lemme G pour l = 2..(n−1)/2, proposition F : contrôlés » | **réussi** ; sortie identique à `preuve_3_301.log` de B |
| `a/` `python3 -B preuve_uniforme.py balayage 9 1001` | 52,6 s | « contrôle réussi » pour 331 arités, « non couverts par le schéma (3 \| n ou n < 11) » pour 166 | **réussi** : les 331 arités réussies sont exactement les n impairs de 11 à 1 001 non multiples de 3 ; les 166 autres sont 9 et les multiples de 3 ; sortie identique à `balayage_9_1001.txt` |
| `c/` `python3 -B templates.py 13 501` | 5,9 s | « arites 13..501 controlees, anomalies: 0 » | **réussi** |

### 2. Chaînes de certification de bout en bout

Chaque chaîne enchaîne la génération de la formule, CaDiCaL avec trace LRAT, un ou plusieurs vérificateurs de la trace, et le recalcul des clauses par un code indépendant du générateur.

**A** : `python3 -B preuve_uniforme.py certificat N certificats` (génération de toutes les matrices de la preuve, CaDiCaL `--lrat --no-binary --factor=0`, vérificateur du cycle 71), puis `python3 -B verifier_certificat.py N certificats` (recalcul des clauses par chaînes de caractères, kissat).

| n | Matrices | Clauses | Variables | CaDiCaL | Cycle 71 | Recalcul | kissat | Durée (2 commandes) |
|---|---|---|---|---|---|---|---|---|
| 23 | 527 | 483 | 49 | UNSAT | 26 ajouts acceptés | 483 identiques | 20 | 0,08 s + 0,06 s |
| 25 | 649 | 601 | 71 | UNSAT | 28 | 601 | 20 | 0,07 s + 0,07 s |
| 29 | 839 | 783 | 66 | UNSAT | 32 | 783 | 20 | 0,09 s + 0,10 s |
| 31 | 959 | 899 | 69 | UNSAT | 34 | 899 | 20 | 0,10 s + 0,11 s |
| 101 | 10 199 | 9 999 | 246 | UNSAT | 104 | 9 999 | 20 | 2,4 s + 4,2 s |

`python3 -B test_adverse.py` (0,17 s) : à 11, 13, 25 et 29, la formule sans les cinq matrices finales est satisfiable, et la majorité ne viole qu'une matrice, qui est parmi les cinq ; sortie identique à `test_adverse.txt`.

**B** : `zsh certifier.sh N` (famille à au plus cinq plages par `plages`, CaDiCaL avec LRAT, noyau, nouvelle preuve LRAT du noyau, vérificateurs `verif_y`, `verif_x` et cycle 71, kissat, recalcul de provenance en Python).

| n | Famille : variables / clauses | Noyau | Ajouts LRAT | `verif_y`, `verif_x`, cycle 71 | kissat | Provenance | Durée | Mémoire max. |
|---|---|---|---|---|---|---|---|---|
| 23 | 397 / 392 940 | 60 | 35 | 3 × VERIFIE | UNSAT | 60 matrices, 396 variables | 5,3 s | 114 Mo |
| 25 | 519 / 578 722 | 39 | 13 | 3 × VERIFIE | UNSAT | 39, 518 | 6,4 s | 171 Mo |
| 29 | 834 / 1 138 787 | 93 | 37 | 3 × VERIFIE | UNSAT | 93, 833 | 12,2 s | 342 Mo |
| 31 | 1 031 / 1 536 861 | 91 | 47 | 3 × VERIFIE | UNSAT | 91, 1 030 | 16,5 s | 416 Mo |
| 63 | 9 487 / 33 115 081 | 106 | 40 | 3 × VERIFIE | UNSAT | 106, 9 486 | 635 s | 2,1 Go |

`python3 -B anti_majorite.py 41` (4,8 s) : « ¬MAJ symétrie » pour chaque n impair de 3 à 41.

**C** : `./run_n.sh N` (système réduit S1 à S4 par `gen4`, CaDiCaL avec LRAT, `lratcheck` et extraction du noyau, nouvelle preuve LRAT du noyau, `lratcheck`, cycle 71, `witcheck.py`, qui recalcule chaque clause depuis son mot cyclique explicite).

| n | Système : variables / clauses | Noyau (1re passe) | Noyau de la 2e preuve | Ajouts contrôlés (`lratcheck` 2e passe, cycle 71) | `witcheck` | Durée | Mémoire max. |
|---|---|---|---|---|---|---|---|
| 23 | 305 / 12 236 | 82 | 76 | 29 | 82 clauses, 60 variables | 0,61 s | — |
| 25 | 378 / 16 625 | 93 | 82 | 26 | 93, 67 | 0,17 s | — |
| 29 | 548 / 28 207 | 129 | 123 | 35 | 129, 87 | 0,21 s | — |
| 31 | 645 / 35 555 | 114 | 109 | 49 | 114, 80 | 0,25 s | — |
| 251 | 60 155 / 25 587 585 | 434 | 330 | 105 | 434, 304 | 209 s | 1,8 Go |

Les durées de C à 251 et de B à 63 ont été mesurées pendant que les deux chaînes tournaient en parallèle (B avait mis 434 s seul d'après `lot2.log`). La première passe à 251 contrôle 578 ajouts sur 25,6 millions de clauses.

`python3 -B check_ni.py` (10,5 s) : « violations: 0 » pour le témoin non idempotent d'arité 9, sur les 6⁹ matrices.

**Reproductibilité.** Pour chaque chaîne rejouée, les fichiers réécrits sont identiques, octet pour octet, à ceux des explorateurs (contrôle `shasum -a 256 -c` sur leurs empreintes). Sont concernés : les CNF, LRAT et matrices de A (23, 25, 29, 31, 101), les noyaux, matrices, variables, LRAT et sorties de CaDiCaL de B (23, 25, 29, 31, 63), les noyaux, témoins, LRAT, listes et variables de C (23, 25, 29, 31, 251). Les empreintes des familles complètes de B (`famille.cnf`) coïncident aussi avec celles de `lot1.log` et `lot2.log`.

### 3. Contrôle croisé indépendant (calculateur)

`croise/controle_croise.py` est écrit à partir de l'énoncé seul, en Python standard, sans importer ni relire le code des explorateurs. La fonction f est traitée en boîte noire, par son évaluation f(x). La recherche exhaustive des matrices violées (toutes les lignes dans f⁻¹(0)) coupe chaque matrice en un préfixe et un suffixe. Pour chaque préfixe et chaque ligne, l'ensemble des suffixes qui annulent f est une réunion de paquets, codée par un entier. Le compte est exact sur les 6ⁿ matrices. Avant usage, la méthode a été comparée à la force brute pour n = 3 à 7 et quatre fonctions (MAJ, ¬MAJ, parité, dictature) : comptes identiques.

`python3 -B controle_croise.py 83` : **49,5 s**, code de sortie 0.

| Contrôle | Méthode | Résultat |
|---|---|---|
| ¬MAJ_n non idempotente, n impair de 9 à 61 | f(0…0) et f(1…1) | f(0…0) = 1, f(1…1) = 0 aux 27 arités |
| ¬MAJ_n pliée et cyclique | exhaustif sur {0,1}ⁿ pour n ≤ 21 ; 10⁵ mots tirés pour 23 ≤ n ≤ 61 | aucun défaut |
| ¬MAJ_n symétrie, n = 9 et 11 | exhaustif : 6⁹ = 10 077 696 et 6¹¹ = 362 797 056 matrices | 0 matrice violée |
| ¬MAJ_n symétrie, n impair de 13 à 61 | 10⁵ matrices à colonnes uniformes et 10⁵ matrices à colonnes tirées selon q* = (1, 1, 3, 0, 2, 2)/9, la loi qui met les cinq lignes au poids moyen 4n/9, au plus près d'une violation | 0 violation ; dans les deux échantillons, il existe des matrices où une seule ligne a f = 1 : les échantillons approchent la frontière |
| Argument exact pour tout n | 2a₁ + a₂ + a₃ ≤ 2 pour les six colonnes de A, donc 2\|r₁\| + \|r₂\| + \|r₃\| ≤ 2n | vrai : r₁, r₂, r₃ ne sont jamais tous de poids > n/2, donc ¬MAJ_n est une symétrie à toute arité impaire. C'est l'argument de B, recalculé |
| MAJ_9 n'est pas une symétrie | exhaustif sur 6⁹ | **15 120 matrices violées**. Ce sont exactement les 9!/(1!·1!·3!·0!·2!·2!) = 15 120 arrangements des effectifs (1, 1, 3, 0, 2, 2), qui sont ceux de q* |
| MAJ_7 symétrie pliée, cyclique, idempotente | exhaustif sur {0,1}⁷ et sur les 6⁷ = 279 936 matrices | 0 matrice violée ; f(0…0) = 0, f(1…1) = 1 |

Matrice exhibée à n = 9 (colonnes, puis lignes recalculées) :

```
colonnes : 00111 01011 01100 01100 01100 10001 10001 10010 10010
ligne 1 : 000001111  poids 4  MAJ = 0
ligne 2 : 011110000  poids 4  MAJ = 0
ligne 3 : 101110000  poids 4  MAJ = 0
ligne 4 : 110000011  poids 4  MAJ = 0
ligne 5 : 110001100  poids 4  MAJ = 0
effectifs des colonnes : [1, 1, 3, 0, 2, 2]
```

Deux contrôles complémentaires :
- `croise/force_brute_9.py` (26,5 s), boucle directe sur les 6⁹ matrices, sans la méthode du préfixe et du suffixe : 15 120 violations pour MAJ_9, 0 pour ¬MAJ_9. Les deux méthodes concordent.
- `croise/temoin_non_idempotent_9.py` (0,08 s) contrôle le témoin non idempotent de C, relu sur sa définition en mots (f = 1 si |x| ≤ 3, ou si |x| = 4 hors des rotations de 100111000, ou sur les rotations de 111011000). Résultat : f(0…0) = 1, pliée et cyclique (exhaustif), 0 matrice violée sur 6⁹. Le contrôle concorde avec `check_ni.py`, par un autre code.

### 4. Seconde vérification de tous les certificats conservés

Les certificats des dossiers de travail, lus en place, ont été repassés par les vérificateurs de la copie. Pour A, j'ai ajouté le vérificateur `lratcheck` de C, que A n'avait pas utilisé. Pour C, j'ai ajouté kissat, que C n'avait pas utilisé.

| Programme | Arités | Contrôles par arité | Durée | Résultat |
|---|---|---|---|---|
| A | les 31 de 11 à 101 (3 ∤ n) | `verifier_certificat.py` (recalcul, kissat), cycle 71, `lratcheck` de C | 43 s | 31/31 |
| B | les 28 impaires de 9 à 63 | `verif_y`, `verif_x`, cycle 71, kissat, `verifier_provenance.py` | 5 s | 28/28 |
| C | les 122 impaires de 9 à 251 | `lratcheck`, cycle 71, `witcheck.py`, kissat | 26 s | 122/122 |

### 5. Essais de certificats faussés

Sur des copies jetables à n = 29, j'ai changé le signe d'un littéral d'une clause, ou tronqué la trace LRAT de moitié. Chaque vérificateur a refusé :

| Altération | Vérificateur | Refus |
|---|---|---|
| clause du noyau de B | `verifier_provenance.py` | `AssertionError` (littéraux recalculés [−13, −6] contre [13, −6]) |
| trace de B tronquée | `verif_y`, `verif_x`, cycle 71 | « clause vide jamais ajoutée », « aucune clause vide dérivée », `AssertionError` |
| clause du noyau de C | `witcheck.py` | `AssertionError` ({1, −14} contre {1, 14}) |
| trace de C tronquée | `lratcheck`, cycle 71 | « pas de clause vide », `AssertionError` |
| clause du certificat de A | `verifier_certificat.py` | `AssertionError` ([−7, −1, 8] contre [−1, 7, 8]) |

## Calcul fait et budget

Tout est calculé, rien n'est seulement budgété. Durées cumulées des commandes de ce rapport : environ 19,5 minutes, dont 10,6 pour B à 63 et 3,5 pour C à 251. Ces deux chaînes ont tourné en parallèle, d'où environ 16 minutes d'horloge.

| Couverture | Nature | Arités |
|---|---|---|
| pas de la preuve de B, sans solveur | calculé ce jour | n impair de 3 à 301 |
| pas de la preuve de A, sans solveur | calculé ce jour | n impair de 11 à 1 001, 3 ∤ n |
| gabarits de C, sans solveur | calculé ce jour | n impair de 13 à 501 |
| chaînes de certification rejouées de bout en bout | calculé ce jour | A : 23, 25, 29, 31, 101 ; B : 23, 25, 29, 31, 63 ; C : 23, 25, 29, 31, 251 |
| certificats des explorateurs, revérifiés sans régénération | calculé ce jour | A : 31 arités ; B : 28 ; C : 122 |
| ¬MAJ_n, MAJ_9, MAJ_7 | calculé ce jour (exhaustif ou échantillon, voir section 3) | 7, 9 à 61 |

Les arités non rejouées de bout en bout (par exemple 33 à 61 pour B, 33 à 249 pour C) n'ont été que revérifiées à partir des certificats conservés, sans régénérer la formule.

## Écarts et remarques

- **Aucun désaccord** entre les trois programmes, ni entre un programme et mon contrôle croisé. Les sorties rejouées concordent avec les journaux des explorateurs, et les fichiers réécrits leur sont identiques.
- **Pas d'indépendance pour A.** Le certificat de A instancie les matrices de sa propre preuve : il confirme que cette famille finie est contradictoire, pas que la preuve écrite est juste. Les certificats de B et de C viennent de générateurs de familles écrits sans la preuve.
- **Vérificateurs de B.** B utilisait deux exécutables (`verif_x`, `verif_y`) sans source dans son dossier. Je les recompile depuis les sources du test cyclique, sans modification. Les certificats de B passent avec ces recompilations.
- **Fichiers résiduels de C.** Le dossier `runs/` de C contient une formule `r225.cnf` de 432 Mo, un `r225.wit` et un `r225.full.lrat` laissés par une exécution interrompue. Le certificat de 225 utilisé est celui de `runs2/`, qui passe les contrôles. Ces fichiers figurent dans la liste des empreintes ; je ne les ai pas copiés.
- **Le modèle non idempotent de C à 11**, trouvé par le solveur et que C n'a pas contrôlé indépendamment, n'a pas été repris. Le contrôle croisé montre déjà que l'idempotence est nécessaire, par ¬MAJ_n à toute arité impaire de 9 à 61, ce qui suffit pour l'exemple limite de l'énoncé.
- **Portée de l'échantillon.** Au-delà de 11, le contrôle de ¬MAJ_n par tirage n'est pas une preuve. La preuve pour tout n est l'inégalité par colonne, recalculée par le programme.
- **Mémoire.** B à 63 a demandé 2,1 Go ici (3,3 Go d'après `lot2.log`), C à 251 environ 1,8 Go. B réécrit puis efface une famille de 33 millions de clauses dans `b/cert/n63/`, et C une formule de 25,6 millions de clauses dans `c/runs/`. Prévoir quelques gigaoctets d'espace libre pendant l'exécution.

## Coût

Calcul : environ 19,5 minutes cumulées (16 minutes d'horloge) pour les commandes du rapport (section « Calcul fait et budget »), plus quelques minutes de préparation, de copie et d'empreintes. Tokens du calculateur : environ 150 000, estimation de l'agent et non mesure.
