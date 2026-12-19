# Contrôle expérimental de CYC-0050, 28 novembre 2026

## Objectif

Mesurer sur les boules exactes à quatre et cinq entrées le maximum de la moyenne des parties négatives des biais triples. Vérifier le passage numérique aux supports au repère 49 et donner un exemple du déficit sur le calendrier.

## Résultats connus

L'oracle de CYC-0039 fournit la taille minimale des 65 536 tables à quatre entrées. Le pilote rappelle sa construction et vérifie de nouveau ses huit effectifs par coût. Au rayon 4, exactement 320 tables de la boule réalisent le maximum 3/4. Aux rayons 5, 6 et 7, le maximum vaut 1, réalisé respectivement par 304, 1 632 et 2 048 tables.

## Approche

À cinq entrées, une table est un mot de 32 bits. Sur chaque triple, si o de ses quatre faces sont impaires, le biais vaut 1−o/2. La moyenne sur les dix triples a donc pour numérateur Σ(o−2)₊ et pour dénominateur 20. À quatre entrées, il y a quatre triples et deux faces par triple. La même convention donne Σ(o−1)₊/4.

Le programme C++ parcourt des DAG B₂ en ordre topologique. Un programme Python distinct calcule les faces en choisissant les trois directions libres, là où le C++ choisit les deux coordonnées fixées. Il évalue de nouveau chaque instruction des témoins, puis reconstruit le profil des faces et le score. Les lignes des maxima portent sur des boules. La colonne des tables vues à g portes compte les tables distinctes rencontrées dans cette réduction partielle au niveau g, qui peut inclure des fonctions de coût inférieur.

## Dérivation

Dans un DAG minimal de sortie multivariée, élaguer les fils morts et absorber les constantes et les négations dans les consommateurs. Orienter chaque fil à zéro à l'origine laisse cinq tables essentielles binaires (ET, OU, XOR et les deux différences). Une porte produisant zéro ou une valeur déjà disponible peut disparaître. Ce raisonnement autorise plusieurs consommateurs du fil. Les constantes et sorties unaires ont un score nul.

Les permutations des entrées, leurs polarisations et la complémentation de la sortie préservent le score. Nommer les entrées primaires à leur premier emploi permet de conserver les cinq tables quand les deux entrées sont déjà nommées. Quand une entrée est inédite, sa polarisation et celle de la sortie suffisent à représenter chacune des deux différences par ET ou OU. Avec deux entrées inédites, ET et XOR suffisent. Les modifications de polarité des fils internes se transportent dans tous leurs consommateurs.

Pour réfuter une perte due à l'ordre topologique optimisé, fixer un DAG et choisir à chaque étape, parmi ses portes disponibles, une paire d'opérandes minimale dans l'ordre du plus grand indice puis du plus petit. Pour comparer, attribuer provisoirement aux entrées inédites de la paire les indices consécutifs disponibles. Après le choix d'une porte, les entrées qui viennent d'être nommées ne peuvent diminuer la paire minimale d'aucune autre candidate. Une porte nouvellement disponible utilise le fil qui vient d'être créé, d'indice supérieur aux opérandes précédents. Un représentant à clés croissantes au sens large existe donc. Une porte restante réduit d'au plus un le nombre des portes sans consommateur. Ce décompte justifie l'élagage des préfixes et impose les deux opérandes quand deux portes restent sans consommateur à la dernière étape. Les minima et maxima en sortie ne demandent aucune extrapolation de la taille des orbites.

Aux rayons 1 à 7 sur cinq entrées, les numérateurs maximaux sont 0, 2, 4, 8, 12, 16 et 16. Le témoin de rayon 5, table 0x00424200, a six triples à quatre faces impaires. La table 0x10080240, à six portes, a huit triples à quatre faces impaires, les deux autres en ont zéro. Elle réalise également le maximum sur la boule de rayon sept. Une première énumération utilisant un ordre topologique et moins de réductions de polarité a fourni les mêmes sept maxima. Au niveau sept elle a rencontré 7 781 238 tables normalisées. Son témoin 0x01088010 donne bien 16/20 dans le calcul indépendant des faces. La version livrée visite 3 072 862 tables distinctes à ce niveau.

## Hypothèses

Le transfert aux sources de taille 49 utilise la restriction de coût ≤49−k+t sur tout choix de t coordonnées essentielles, le passage à la partie négative par convexité et l'équivariance du triple. L'arithmétique vérifiée par le pilote prend les codages de la démonstration pour hypothèses. Ni la fréquence des tables locales dans les restrictions de grandes sources, ni celle des codes effectivement employés, n'entrent comme données.

## Points de rupture

Pour k=45, 46, 47, 48 et 49, les prix négatifs sont respectivement 7095/9212, 3795/4606, 69/98, 184/245 et 3/5. Le maximum sur les 50 supports possibles est 3795/4606, atteint à k=46. Avec les 81 075 codes de cette strate et la réintégration des autres supports au prix maximal 7095/9212, le prix négatif universel vaut au plus 6546375/7945448. Du côté positif, 950+11 515=12 465 codes et le prix 391/392 des supports ≤47 donnent 12465/12466. L'enveloppe obtenue pour le reste entier est donc incluse dans [−0,823915152425 ; 0,999919781807], bornes arrondies vers l’extérieur, avant intersection avec les plafonds et masses des cycles précédents. Les deux fractions sont les valeurs à utiliser pour les décisions. Les calculs portent sur les bornes numériques issues des codages prouvés et ne mesurent pas le solde de la couche.

Au calendrier, pour c=1, β=1/4 et n=256, le rayon est 72 057 594 037 927 679. Avec cinq blocs de largeur ≤52, le dictionnaire des mintermes coûte au plus 256+10·2^52 portes. Les termes de degrés 2 et 3 se préparent par une porte chacun, et une somme arbitraire, terme constant compris, s'assemble par au plus n+C(n,2)+C(n,3) XOR. Le budget cubique total est au plus n+2[C(n,2)+C(n,3)]=5 592 576. Une correction d'un point coûte au plus cinq portes. Une fonction de la couche a ainsi distance absolue aux cubiques au moins 5 404 319 551 725 978. Avec l'inégalité de CYC-0041, la borne inférieure sur le déficit moyen de module est d’environ 2,702212515881·10⁻⁶⁷. Le relevé en donne la fraction exacte. Cet exemple vérifie les conventions de taille et la normalisation par 2^n C(n,3). Le seuil 0,00308041622 et le passage entier de C-238 restent ouverts.

## Références

Les nouvelles pièces sont `laboratoire/07_EXPERIMENTS/coupes_solde_collectif.cpp`, `laboratoire/07_EXPERIMENTS/coupes_solde_collectif.py` et `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0050-coupes.txt`. Le pilote réutilise `toutes_les_tables()` de CYC-0039. L'inégalité de distance figure à la section 5 de la démonstration de CYC-0041.

## Prochaine expérience

Depuis la racine, le rejeu est `python3 -B laboratoire/07_EXPERIMENTS/coupes_solde_collectif.py`. L'option `--rayon 6` permet de vérifier l'étape intermédiaire. Le calcul complet avec compilations et vérification des 65 536 tables à quatre entrées a pris 30,42 s murales, 26,04 s utilisateur et 0,97 s système. Le binaire à cinq entrées seul a pris 23,33 s murales au rayon 7. La prochaine obligation indépendante est une borne sur le solde des incidences, avec multiplicité de fonction et de cible, à travers toute la couche restante.

## Confiance argumentée

Les deux réductions des DAG concordent sur les maxima, et le contrôle des témoins évalue littéralement leurs portes puis leurs faces. Les fractions des enveloppes sont recalculées en arithmétique rationnelle. Leur application à X dépend des arguments de restriction et de reconstruction, à soumettre à l'examen contradictoire. Aucun peuplement de S₄₉ ni comptage du flux de ses vraies corrections n'a été mesuré.
