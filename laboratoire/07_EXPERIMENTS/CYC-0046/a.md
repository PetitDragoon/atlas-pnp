# Exploration A — le plus petit témoin possède huit lectures

## Objectif

Sur le graphe de période quatre, décider si sept lectures initiales peuvent passer la fermeture et cacher une obstruction au prolongement. Ce rapport établit le minimum huit à l’aide d’un calcul fini des petits bords.

## Résultats connus

Le témoin de CYC-0026 se compose de huit flèches sortant d’une région de huit sites dont le bord comporte quatorze liaisons. Son existence borne le minimum par huit. L’expérience du cycle antérieur a été rejouée à la période quatre.

## Approche

Pour établir la borne inférieure, on classe les petits côtés connexes des coupes dans le graphe complet, avant les déductions. Un anneau horizontal de huit sites extérieur à la composante sert de puits à un calcul de flot. Quand treize chemins de liaison disjoints vont d’un noyau à cet anneau, on écarte en une fois tous les agrandissements du noyau qui évitent l’anneau.

## Dérivation

1. Soit P un ensemble d’au plus sept lectures distinctes. Si aucune contradiction de site n’est déjà connue et si P est improlongeable, il existe une coupe de bord b avec strictement plus de b/2 flèches connues dans un même sens. Pour le voir, affecter chaque arête libre à une place entrante d’une de ses extrémités, le quota d’un site étant deux moins ses entrées connues. Les places restantes comptent autant d’unités que les arêtes libres. Un défaut de Hall fournit un ensemble T de sites contenant plus d’arêtes libres intérieures que son nombre de places. En ajoutant les arêtes fixées intérieures des deux côtés, on obtient e(T) > 2|T| − I(T), où I(T) compte les flèches connues entrantes du bord. Puisque b = 4|T| − 2e(T), on obtient I(T) > b/2. Le même excès est sortant sur le complément.
2. Le petit côté a au plus 64 sites. Ses composantes ont des bords disjoints et des comptes de flèches additifs. Au moins une composante C est donc en excès dans le même sens. Son bord est pair et vaut au plus douze, car au plus sept flèches le franchissent dans ce sens.
3. Les liaisons intracellulaires et celles décalées en x partagent les 128 sites en seize cycles disjoints de huit sites, un pour chaque paire (y,k). Un cycle rencontré des deux côtés coûte au moins deux liaisons au bord de C. Il y a donc au plus six cycles mixtes. Le complément de C contenant au moins 64 sites, il contient un cycle entier, puisque les six cycles mixtes y apportent au plus 42 sites. On transporte cet anneau sur Y, l’ensemble des sites d’identifiants 0 à 7. Une translation en y transporte les rangées. L’application (x,y,k,s) ↦ (−x,−y,k+1,s) transporte les étages et préserve toutes les liaisons, car elle renverse simultanément le décalage horizontal et la parité de l’étage. La verticale est préservée. Des compositions de ces applications suffisent. Aucune autre identification de noyaux n’est effectuée.
4. L’énumération exhaustive suivante utilise les masques de sites effectifs et élimine les doublons par stricte égalité. F est initialisé avec les 120 singletons hors de Y. Pour chaque taille, compter et filtrer les éléments S de F. Si le bord de S vaut au plus douze, conserver S. Sinon, sur les liaisons non orientées de capacité unité, chercher treize unités de flot de S à Y. Si ce seuil est atteint, supprimer S, sinon le conserver. Pour le tour suivant, ajouter à chaque S conservé un de ses voisins hors S et hors Y. Un vrai C disjoint de Y et de bord au plus douze conserve **tous** ses noyaux connexes. En effet, son propre bord sépare chacun de ces noyaux de Y. Toute partie connexe possède une suite de noyaux connexes emboîtés en parcourant un arbre couvrant. Ceci justifie les éliminations intermédiaires, y compris si le bord d’un noyau diminue lors d’un agrandissement.

| Taille | Noyaux distincts proposés | Recherches de flot | Noyaux conservés | Conservés avec e(S) > taille |
|---:|---:|---:|---:|---:|
| 1 | 120 | 0 | 120 | 0 |
| 2 | 232 | 0 | 232 | 0 |
| 3 | 672 | 0 | 672 | 0 |
| 4 | 2 376 | 0 | 2 376 | 0 |
| 5 | 9 480 | 0 | 9 480 | 0 |
| 6 | 39 968 | 39 760 | 208 | 0 |
| 7 | 2 400 | 2 400 | 0 | 0 |

Le graphe du calcul porte les indices i = 2(16k+4y+x)+s et les quatre voisins B indiqués dans la spécification du dépôt. Pour chaque requête, le flot est initialisé à zéro. Une recherche en largeur part de tous les sommets de S et s’arrête en touchant Y. Chaque augmentation retranche une capacité au sens parcouru et en ajoute une au sens inverse, avec capacité initiale un dans les deux sens de chaque liaison. Les augmentations s’arrêtent après treize chemins ou dès que Y devient inaccessible. Le contrôle e(S) > |S| utilise l’expression entière b(S) < 2|S|. Ces règles suffisent à réimplémenter le calcul. Son exécution a trouvé que toute composante C recherchée a au plus six sites et vérifie e(C) ≤ |C|. Comme C est connexe, son graphe induit est un arbre ou possède un seul cycle.

5. Supposons que la fermeture atteigne un point fixe cohérent. L’excès strict de C subsiste, puisque les flèches initiales sont conservées. Écrivons cette inégalité comme « valeur absolue du flux connu strictement supérieure au nombre de liaisons libres du bord ». Retirons de C tous les sites dont les quatre liaisons sont orientées et appelons U le reste. Les sites retirés ont un flux total nul. Les liaisons libres du bord restent exactement les mêmes, car les sites retirés ne touchent aucune liaison libre. L’excès persiste donc sur U. Or chaque site de U connaît au plus une entrée et une sortie, car deux dans un sens auraient forcé toutes ses liaisons. Le graphe induit sur U, sous-graphe d’un graphe à au plus un cycle, satisfait e(U) ≤ |U|. Son demi-bord vaut 2|U|−e(U) ≥ |U|. Dans chaque sens, le nombre de flèches connues qui franchissent le bord vaut au plus |U|. Cette contradiction couvre les cascades de toute longueur. Les tests de tranches et de parité sont ainsi superflus pour la borne inférieure.
6. Avec l’indexation du dépôt, le témoin supérieur a pour couples (liaison,bit) les valeurs (4,0), (16,0), (23,1), (25,0), (68,1), (80,1), (85,1), (151,0). La région est {3,9,10,11,34,40,42,43}. Le flot du dépôt refuse ces huit lectures. La fermeture ajoute zéro flèche, les douze tranches en x,y,k et les quatre fibres de j passent, ainsi que la coupe de parité (quatre entrées, zéro sortie et soixante libres sur le côté impair). Chacune des huit suppressions unitaires admet une orientation complète vérifiée.

## Hypothèses

Graphe simple à 128 sites et 256 liaisons défini par reseau(4), quatre voisins par site, orientations à deux entrées et deux sorties. La preuve de la petite coupe utilise le nombre de sites et la décomposition en seize anneaux propre à cette période.

## Points de rupture

La borne avant fermeture ne pourrait pas être reportée telle quelle sur le nombre de lectures après déduction. L’argument de flux sur les sites saturés effectue précisément ce passage. L’étape dépendante du calcul est l’exclusion exhaustive des noyaux de sept sites, avec contrôle des noyaux retenus plus petits. Une erreur de graphe ou d’orientation des capacités résiduelles à cette étape affecterait le minimum.

## Références

CYC-0026, preuve du témoin à huit dans laboratoire/05_PROOFS/DRAFTS/CYC-0026.md. Construction et vérification du témoin dans experiences/glace_motif_transportable.py. Graphe et convention des bits dans experiences/reseau_glace.py et experiences/flot_glace.py. La classification a été programmée séparément en C++ à partir de la règle des quatre voisins. Les rapports contemporains des équipes B et C n’ont pas été consultés.

## Prochaine expérience

Rejouer l’énumération avec le graphe directement renvoyé par reseau(4) et un autre calcul de flot, ou chercher une démonstration géométrique que toutes les régions connexes de sept à 64 sites ont au moins quatorze liaisons au bord. Les effectifs du tableau permettent de localiser tout écart.

## Confiance argumentée

La réduction de Hall et la conservation du flux durant la suppression des sites saturés donnent des arguments généraux. Le témoin positif et ses huit suppressions ont été revérifiés par le logiciel du dépôt. Le minimum huit est établi sous réserve de l’audit du calcul fini de l’étape 4, qui a traité 42 160 requêtes de flot et toutes les tailles requises.
