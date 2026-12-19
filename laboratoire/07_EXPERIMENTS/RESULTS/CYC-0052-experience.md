# CYC-0052 · Contrôle des arrivées sur une même table

28 novembre 2026

## Objectif

Calculer les masses de signes opposés au niveau de chaque cible. Vérifier les noyaux du repère 49 et du calendrier, ainsi que le volume utilisé pour normaliser le certificat.

## Résultats connus

L'oracle exhaustif de CYC-0039 donne les 65 536 coûts exacts à quatre entrées, partage libre et constantes gratuites. Leurs effectifs pour les coûts 0 à 7 sont 6, 64, 456, 2 474, 10 624, 24 184, 25 008 et 2 720. La preuve de CYC-0043 §1 transporte ces coûts par XOR avec un arbre ET/OU disjoint pour les noyaux multivariés. CYC-0041 fournit le surcoût du type ternaire b★. Ces deux résultats de transport servent à interpréter le calcul local.

## Approche

Pour chacun des quatre triples, le programme plonge séparément les deux tranches dans le mot à seize bits. Le bit de poids faible de l'adresse porte la première variable du triple, dans l'ordre croissant des indices. Pour une classe d={tranche 0}⊕{tranche 1} et pour les 256 choix de la première tranche a, il reconstruit la table et le degré de la source. Les 256 degrés comprennent les zéros hors de la population et les positions admissibles à degré nul. La somme des 128 degrés supérieurs moins celle des 128 inférieurs donne K. Lorsque d est de poids pair, la classe passe si 36kK²>N². Lorsque le poids est impair la dérivée moyenne est nulle.

Le programme parcourt ensuite les cibles admissibles de cette classe. Il retourne successivement chacun des huit bits dans les deux tranches pour trouver les sources de coût voulu. Il cumule les masses sur la table cible dans ses coordonnées d'origine, tous triples réunis. Le minimum est pris table par table. Le signe est calculé depuis la parité de la cible et confronté à la parité de la source. Les signes des témoins sont recalculés par l'opérateur de différence booléenne. La connexité signifie que la partition canonique de l'ANF compte un seul bloc de taille quatre.

## Dérivation

**Contrôle exact à quatre entrées.** Pour n=M=4 et p=2, l'énumération des contrôles directs et de toutes les décompositions additives masquées de CYC-0034 ne retire aucune des 10 624 sources. V=13 624. Toutes les 256 classes par triple sont prises en compte avant le test de force, y compris les différences constantes. Les 114 fortes par triple redonnent les 14 048 incidences positives et 3 552 négatives de CYC-0039 par triple. Sur les quatre triples, P=56 192, N=14 208, C=9 216 et D=70 400. Parmi les 10 416 cibles touchées, 5 120 reçoivent les deux signes. Le dénominateur vaut 435 968. C/A=36/1703 et X=164/1703. La variation après annulation interne vaut 51 968. L'annulation supplémentaire entre les soldes de cibles retire 9 984 et laisse 41 984. Ce contrôle concerne la population forte au petit rayon, avant tout retrait spécialisé du repère 49.

**Noyaux du repère 49.** Le calcul retient d pair non constant, k=23 et les cibles connexes sur le quadruple. Toutes les positions des classes inspectées ont une table multivariée. Les comptes ci-dessous portent sur un quadruple étiqueté et sur une greffe fixée. La colonne pc compte seulement les arêtes positives dont le noyau source est lui aussi connexe sur les quatre variables.

| r | Classes fortes par triple | Cibles touchées | Cibles mixtes | P | N | C | pc |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4 | 114 | 10 416 | 5 120 | 56 192 | 14 208 | 9 216 | 50 432 |
| 5 | 108 | 12 416 | 8 384 | 101 632 | 33 920 | 29 952 | 100 480 |
| 6 | 72 | 1 184 | 768 | 19 328 | 5 760 | 5 376 | 19 328 |

Les témoins de coexistence des deux signes sont respectivement 0x012c, 0x016b et 0x169b. Le relevé fournit les deux triples, les adresses, les tables sources et les deux couples (N,K) pour chaque témoin.

**Multiplicités et volume.** Pour t=49−r, une récurrence de partition étiquetée compte les forêts d'enfants non singletons, puis ajoute j<20 enfants feuilles choisis parmi t. Pour j=0 elle soustrait la forêt au seul enfant, qui ne donnerait aucune racine binaire. Le résultat égale celui de la formule d'inclusion-exclusion de CYC-0043 aux trois valeurs de t. Pour t=43, on retranche précisément les arbres en couches à première couche de 1 à 19 feuilles. Les trois multiplicités B_r et les agrégats entiers sont donnés dans le relevé. Chacun des numérateurs y est présenté avant et après division par 8T=147 392. Le dernier dénominateur reste V.

Le majorant du volume utilise le parcours en profondeur des DAG minimaux élagués à fils normalisés et sorties multivariées. Si k portes sont déjà sorties et que le nouvel arbre doit en sortir j, une feuille dispose de n+k références. Si le sous-arbre gauche crée i portes, le sous-arbre droit démarre avec k+i portes disponibles. Un fils droit réduit à une référence dispose de n+k+i−1 choix, car les deux entrées d'une porte minimale sont distinctes. On somme sur les i possibles. Le facteur au coût j est 2·5^j/2^j. La sortie a deux polarités, chaque table porte cinq choix, et les deux ordres des entrées donnent deux descriptions par porte. Au décodage, un circuit minimal n'a jamais deux fils de même fonction normalisée, car on pourrait réutiliser le premier. Le choix de l'ordre pour chaque porte peut donc être retrouvé en identifiant ses fils par leurs fonctions. Deux ordres distincts ne codent pas le même parcours ordonné. Les 2+2n constantes et littéraux sont ajoutés séparément.

La borne supérieure ainsi recalculée a logarithme binaire 457,261460559 environ. Elle contient chacune des sept boules exactes sur quatre variables et coïncide avec le volume au rayon 1. À 49, la borne inférieure sur V est 2^50 fois le nombre d'arbres monotones étiquetés à racine ET. Les intervalles ci-dessous sont arrondis vers l'extérieur aux deux extrémités.

| Masse certifiée, après division par 8VT | Minimum | Maximum |
|---|---:|---:|
| c (recouvrement des greffes) | 4,71483·10⁻⁴⁹ | 3,42388·10⁻⁶ |
| p (positives) | 2,36803·10⁻⁴⁸ | 1,71966·10⁻⁵ |
| n (négatives) | 6,49891·10⁻⁴⁹ | 4,71946·10⁻⁶ |
| pc (positives connexes) | 2,18354·10⁻⁴⁸ | 1,58568·10⁻⁵ |

**Noyaux du calendrier.** Sur les 10 208 tables connexes de coût quatre, 7 392 ont au moins une tranche dans l'orbite NPN de b★, de cardinal 48. En exigeant que chaque source voisine ait coût trois et quatre variables essentielles, ainsi que d pair non constant, on trouve 1 920 cibles mixtes. Parmi elles, 1 152 ont le profil (1,1) et 768 le profil (2,1). Le minimum vaut toujours 1. Pour 0x0198, la section x3=0 est 0x98. La source 0x0990 a signe +1 sur (0,1,2), la source 0x0110 signe −1 sur (0,1,3). Le minterme est d'adresse 3 dans les deux cas. Le test suffisant 8η·256<1 pour la force vaut dès n=3 644. Le contrôle ne fixe pas à cette valeur le début de validité des autres conditions asymptotiques.

## Hypothèses

La conversion des nombres locaux en incidences sur la couche 49 emploie les coûts exacts par greffe, l'absence de composante à 20 contrôles dans les sources, l'exclusion des familles historiques pour toutes les positions d'une classe et l'identifiabilité des deux blocs de la cible. Elle utilise aussi le poids un pour tous les ordres de rôles de ces arêtes. Sur le calendrier, le relèvement des 1 920 noyaux demande la preuve de coût pour le fond multivarié, sa reconnaissance avec les marqueurs et le contrôle du masque. Aucune boule à 49 variables ni à rayon exponentiel n'a été énumérée.

## Points de rupture

Au dénominateur 8VT et après addition de toutes les arêtes inconnues, la monotonie garantit C/(8VT)≥c. Écrire U=1495800/1495921, L=836797500/1015635527 et τ=0,00308041622. Les autres arêtes ont masse au plus U−p−n. Cela donne X≤U−2n et X≥max(P_D+pc−L,2·max(p,P_D+pc)−U), après intersection avec les bornes déjà disponibles. Le seuil suffisant pour contrôler le module par le seul recouvrement et U est (U−τ)/2. Le manque de c relativement à ce seuil se trouve dans [0,498415 ; 0,498420]. Le dépassement de τ par U−2n se trouve dans [0,996829 ; 0,996839]. Le plafond de c ne majore que le certificat des greffes énumérées. Les autres cibles et l'annulation entre leurs soldes demeurent non mesurées à 49.

## Références

Programme `laboratoire/07_EXPERIMENTS/annulation_cibles.py`, relevé `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0052-cibles.txt`. Définition de R et tests au petit rayon dans les démonstrations de CYC-0034 et CYC-0039 §2. Coûts additifs, populations de référence et comptage des arbres dans CYC-0041 et CYC-0043. Enveloppe et variation par cibles dans CYC-0050 avec les constantes précisées dans l'énoncé de CYC-0052.

## Prochaine expérience

Rejeu depuis la racine avec `python3 -B laboratoire/07_EXPERIMENTS/annulation_cibles.py` et un compilateur C++17 disponible pour l'oracle des coûts. Le rejeu intégral qui a produit le relevé a pris 4,03 secondes murales, 3,07 secondes utilisateur et 0,42 seconde système. Au-delà de ces greffes, le calcul demanderait d'identifier les arrivées opposées sur une population dont la masse soit comparable à celle de la boule, ou de mesurer directement le déséquilibre des autres cibles.

## Confiance argumentée

Le calcul utilise les coûts exhaustifs, évalue les signes des témoins par différences booléennes et réconcilie les masses par triple avec les marges publiées à quatre variables. Il reproduit les quatre colonnes de la confrontation et le nombre de noyaux mixtes du calendrier avec un parcours depuis les cibles. Le calcul de volume et les encadrements utilisent l'arithmétique rationnelle avant arrondi. Le relèvement structurel et la portée scientifique sont soumis à la contradiction du cycle.
