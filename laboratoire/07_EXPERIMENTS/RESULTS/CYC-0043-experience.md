# Expérience CYC-0043 du 28 novembre 2026

Le programme `laboratoire/07_EXPERIMENTS/solde_selecteur_biaise.py` se rejoue depuis la racine avec `python3 -B laboratoire/07_EXPERIMENTS/solde_selecteur_biaise.py`. Il réutilise l’énumérateur C++17 de CYC-0039 et les récurrences sur les arbres de CYC-0041. Les deux exécutions finales ont pris respectivement 2,46 et 2,34 secondes murales, compilation comprise. La comparaison octet pour octet du relevé `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0043-selecteurs.txt` a réussi. SHA-256 du programme `09550931606eb1df01969996ecec46a8ed42b1517c609698e70ca4baa32d9cf7`. SHA-256 du relevé `6084d0ee4176ae5c0a37ace739fae07406a981f9486071bcc79c9fc55a47af1f`.

## Soldes sur les 254 différences du passage 5→6

Les coûts des 65 536 tables sont recalculés. Pour chacune des 65 024 positions de différence extérieure non constante, le programme vérifie l’invariance de la taille et du degré par b↦b⊕h. Il compare deux calculs de K, l’un par tri et l’autre par les effectifs de chaque seuil de degré. La moyenne signée est aussi calculée aux quatre coins possibles du sélecteur, en décalant le représentant de h si son coin actif est 0. Pour chaque h impair, les contributions des deux parités se compensent.

Les poids du tableau sont divisés par huit. Chaque ligne doit ensuite être multipliée par ν=L/V. La colonne négative donne la valeur absolue du poids de signe moins.

| Classe | Types | Sources | Poids positif | Poids négatif | Capacité | Solde |
|---|---:|---:|---:|---:|---:|---:|
| Forte, solde positif | 108 | 9 648 | 3 176 | 1 060 | 4 236 | 2 116 |
| Forte, solde nul | 120 | 12 576 | 1 221 | 1 221 | 2 442 | 0 |
| Forte, solde négatif | 0 | 0 | 0 | 0 | 0 | 0 |
| Faible, capacité positive | 8 | 640 | 1 | 1 | 2 | 0 |
| Capacité nulle | 18 | 1 296 | 0 | 0 | 0 | 0 |

Le calcul donne 22 224 sources fortes et 24 160 sources au total par copie. Les huit différences faibles de capacité positive sont les huit mintermes. Pour h=1, les quatre octets b=104,105,150,151 atteignent M+1 à l’adresse 7. Tous ont j=1 et les 76 autres sources ont j=0. Chaque parité porte deux incidences. On obtient N=80, K=4, C=0 et a=1/4<80η. Un exemple étiqueté utilise I fixé, le produit positif des deux premières entrées extérieures, la dernière entrée fictive et, sur les 43 restantes, l’arbre ET de la première avec le OU des 42 autres. Ce fond normalisé a une seule coordonnée de contrôle.

Le passage local 4→5, étudié dans les explorations, a aussi été rejoué. Chaque minterme a N=120, K=336 et C=0. Les nombres de sources de degrés 1 à 4 sont 6, 12, 30 et 12 dans chacune des parités. Cela confirme a=21/64 dans l’exemple à huit entrées de biais absolu 1/128.

## Multiplicités et grand bloc

Le comptage des forêts sans singleton est vérifié par deux récurrences indépendantes jusqu’à 43. L’une retire les singletons par inclusion-exclusion. L’autre conditionne sur la composante de la première étiquette. Les nombres de racines ET avec un nombre fixé minimal de feuilles sont aussi comparés au dénombrement direct des tables à 2, 3 et 4 entrées, pour chaque seuil de 2 à l’arité. Pour 43 entrées et le seuil 20, on trouve e₄₃,admis=21925879356371545204470561026310854100711579136778590989589179586104. Une maquette à trois pivots et cinq variables extérieures parcourt 2 880 exemples, dont six différences paires ou impaires, toutes les paires, tous les choix de la variable fictive et toutes les polarités du sélecteur et du fond. Les signatures de faces canoniques sont distinctes. Le décodage par dérivées restitue la paire, les polarités et h. La section aux deux sélecteurs nuls restitue le fond normalisé. La généralisation à 43 entrées s’appuie sur le décodage de la démonstration.

Pour le grand bloc, les deux identités du circuit local à b=e₁ et après le basculement de e₇ sont vérifiées sur les seize adresses. Les douze sources distinctes obtenues par les symétries ont coût 3 et leurs douze partenaires distincts coût 4. Chaque partenaire a une section dans l’orbite ternaire de b★ de CYC-0041. Les octets sont publiés dans le relevé. Avec le transport des coûts de la démonstration, ce certificat donne K≥12 et 12≤N≤244 pour chaque classe. Les 32 768 adresses de chacun des sélecteurs à quinze entrées donnent respectivement 4 095 et 16 385 valeurs vraies, d’où ρ₊=12 289/16 384 et ρ₋=−1/16 384. Les coordonnées canalisantes sont les trois têtes du premier sélecteur et la tête du second. Leurs cœurs portent 18 variables, au-delà de 49^(2/3). La surcouche à 49 entrées et les exclusions de R utilisent les arguments structurels de la démonstration. L’expérience dénombre les quatre entrées compressées et les quinze entrées du sélecteur.

## Gains à budget identique hors des familles traitées

Sur les fortes du panel, le centre gagne 2 116ν et le rayon diminue de 6 678ν. Les gains des bornes basse et haute sont 8 794ν et 4 562ν. En réintégrant les faibles pour le passage entier, le tri seul en déplace le budget de 2ν et chaque extrémité demeure inchangée. Le calcul signé économise ensuite 2ν à chaque borne. Si l’évaluation antérieure avait individualisé 640ην sur ces huit faibles, passer aux capacités économise (640η−2)ν et le calcul signé économise 640ην en tout. Les dix-huit types de capacité nulle contribuent zéro.

Les deux biais du grand bloc donnent en plus les gains garantis δ₊=(3/2)ρ₊Λ/V et δ₋=(3/2)|ρ₋|Λ/V à chaque extrémité, δ₊ sur Z, δ₊+δ₋ sur le passage entier. En employant 2⁵⁰e₄₉≤V≤B(49,49), les encadrements extérieurs sont obtenus par divisions de fractions exactes avec arrondis respectivement inférieur et supérieur. Les bornes sur δ portent sur le montant certifié à partir de K≥12.

| Quantité | Borne inférieure | Borne supérieure |
|---|---:|---:|
| ν | 6,99601·10⁻¹⁷⁴ | 5,71921·10⁻¹⁰ |
| 8 794ν | 6,15229·10⁻¹⁷⁰ | 5,02948·10⁻⁶ |
| 4 562ν | 3,19158·10⁻¹⁷⁰ | 2,60911·10⁻⁶ |
| 2ν | 1,39920·10⁻¹⁷³ | 1,14385·10⁻⁹ |
| Λ/V | 2,03317·10⁻²⁰⁵ | 1,66212·10⁻⁴¹ |
| δ₊ | 2,28750·10⁻²⁰⁵ | 1,87003·10⁻⁴¹ |
| δ₋ | 1,86142·10⁻²⁰⁹ | 1,52171·10⁻⁴⁵ |

Le relevé donne aussi les deux multiplicités et les bornes de volume en entiers, les gains combinés et les budgets par η. Les calculs confirment les chiffres proposés à la confrontation. Les contributions fortes hors des familles traitées, les faibles du reste et les populations exclues conservent leurs évaluations propres. Les résultats numériques portent sur le repère 49. L’extension au calendrier, l’appartenance à R pour des fonds arbitraires admissibles et le transport des coûts relèvent de la démonstration.
