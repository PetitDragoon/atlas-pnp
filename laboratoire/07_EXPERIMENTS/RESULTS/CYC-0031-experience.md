# CYC-0031 · Contrôle expérimental du codage et des deux mintermes

28 novembre 2026. Le programme autonome utilise les entiers et fractions de Python. Les assertions doivent être activées.

## Codage à taille exacte

Sur trois entrées, l'énumération topologique de tous les circuits de zéro à trois portes binaires générales atteint 232 tables sur 256. Les deux arguments d'une porte peuvent être pris parmi les entrées et les sorties précédentes, en conservant tout le partage. Les projections, négations, constantes et arguments répétés sont déjà représentés par les seize tables d'une paire de fils. La majorité de trois variables manque à cet ensemble. Sa formule (a ET b) OU ((a OU b) ET c) a quatre portes. Ce fond garantit des exemples aux coûts du domaine M≥n.

Sur six entrées pour p=2 puis sept pour p=3, les variables 1, 3, 5 (numérotées à partir de zéro) portent la majorité. Les autres positions portent p contrôles signés et éventuellement un contrôle supplémentaire de même verdict. Les deux verdicts et toutes les valeurs de déclenchement sont parcourus. Lorsque le contrôle supplémentaire est présent, plusieurs choix des p contrôles initiaux produisent la même fonction. La déduplication porte sur les tables entières avant de choisir les p premiers indices forçants. Pour chaque permutation, le décodage pèle p−1 enveloppes, remet leur verdict d'origine, relit les contrôles de la fonction restaurée, puis déduit le dernier indice par différence. Les tests comparent la source et l'ordre décodés aux données initiales et recherchent les collisions entre toutes les images du même univers.

| n | p | Présentations | Sources distinctes | Images distinctes et décodées | Images ayant plusieurs derniers contrôles possibles avant restauration | Paires (source, triple) pour le poids |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 2 | 72 | 40 | 80 | 32 | 800 |
| 7 | 3 | 192 | 96 | 576 | 192 | 3360 |

Chaque source et chaque image est restreinte jusqu'à la même majorité, en vérifiant que l'indice retiré est essentiel et que le résidu garde au moins deux variables essentielles. Une porte par enveloppe fournit le majorant réciproque. Les coûts exacts sont 6 ou 7 pour le premier univers et 7 ou 8 pour le second. Pour chaque triple, les huit évaluations de la face donnent son signe ; l'expérience vérifie la minoration 1−2^(1−|D hors I|) pour l'ensemble complet D des contrôles. La dernière colonne dénombre ces comparaisons, indépendamment du nombre d'images.

## Contrôle indépendant de la contre-épreuve

Le programme représente K par un symbole binaire indépendant et forme xyK XOR v(x,y,w) pour chaque octet v. Les restrictions w=0, x=1, y=1 retirent successivement des variables essentielles pour chacun des 240 octets qui dépendent de w. À chaque étape, le symbole K reste essentiel. Le dernier résidu vaut K ou son complément. Après substitution d'un fond multivarié, le dernier résidu fournit au moins deux variables essentielles tout au long de la chaîne. Les deux corrections par les mintermes x=y=1 donnent xy(K XOR ℓ(w)). Elles ont donc coût exact s(K)+3, et la source a coût s(K)+2.

L'instance à cinq entrées K=z0 XOR z1 donne une classe de 256 corrections, dont les 128 impaires appartiennent aux 240 précédentes. Son représentant a une face initiale nulle. Aucun octet impair n'offre de source au coût trois. Le poids signé des deux arêtes certifiées vaut +1. La source dépend de quatre entrées et les partenaires de cinq. Une sortie à g portes binaires dépend d'au plus g+1 entrées. Les circuits explicites à trois et quatre portes atteignent donc les minima sans recourir à l'argument par les trois restrictions.

## Repères du calendrier

Le rayon provient d'une racine quatrième entière et le plancher est revérifié entre deux puissances quatrièmes consécutives après multiplication par n. Pour le fond de coût r=M−20, le nombre (r+1)(t+r+2)[16(t+r+2)²]^r majore les descriptions sur t variables. Sa longueur en bits suffit à certifier qu'une table dépasse le rayon r. Un parcours par bascules de mintermes permet un saut de taille au plus t ; juste avant le premier dépassement, le coût est compris entre r−t+1 et r. Le nombre d'entrées neuves pour le remplissage par XOR couvre l'écart.

| n | M | d | r | t | Bits du majorant | 2^t | Coût avant remplissage | Entrées libres | Coûts source / partenaires | Incidences garanties |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| 49 | 49 | 9 | 29 | 10 | 438 | 1024 | 20 à 29 | 10 | 49 / 50 | 3420 |
| 52 | 104 | 10 | 84 | 11 | 1458 | 2048 | 74 à 84 | 11 | 104 / 105 | 3800 |

Les deux mintermes de chacun des binom(20,2)d triples suffisent pour que 36k m_min²>q². Pour les deux n, tous les couples entiers de contrôles et fictives à somme ≤n sont aussi parcourus. Dès que leur minorant b(b−1)d dépasse le plafond, b atteint au moins le seuil conservateur p*=5. À p=6, les majorants de masse et de contribution pondérée valent 1/90 et 1/720. À p=20, leurs dénominateurs respectifs sont 304112751022080000 et 2432902008176640000.

## Reproduction et portée

Depuis la racine du dépôt, exécuter `python3 -B laboratoire/07_EXPERIMENTS/masse_sources_canalisantes.py`. Une seconde exécution a été comparée octet par octet par `cmp` au relevé `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0031-masse.txt`. Son SHA-256 est `428d60fa6318335af8f2d4af2ad80f7e6888721ebd3aedc80e4ba4bb338c93ea`.

Les tables à six et sept variables constituent deux familles construites, et leur énumération ne détermine ni K_p entier ni V_M. Aux repères 49 et 52, la présence du fond et ses coûts reposent sur les bornes de descriptions, le remplissage et l'élimination des portes. Le programme ne synthétise aucune table sur 49 ou 52 variables. Ces contrôles laissent ouverte la contribution des autres sources, le solde total de C-238 et les cinq autres passages de C-208.
