# Exploration B · Coupures à deux côtés connexes

## Objectif

Décider si sept flèches initiales peuvent porter une obstruction invisible après propagation dans le réseau entier de période quatre.

## Résultats connus

L’énoncé désigne le témoin à huit du cycle 26. Ses huit flèches sortent d’un ensemble de bord 14. L’expérience antérieure donne zéro déduction et vérifie les projections.

## Approche

Une obstruction est portée par une coupure orientée en excès. Une recherche exacte sur les coupures dont les deux côtés sont connexes constate que, pour un bord de taille au plus douze, un des deux côtés comporte au plus six sommets. La fermeture locale détecte tout excès sur un tel côté.

## Dérivation

Pour une prescription P, l’extension impose à chaque région autant d’entrées que de sorties sur son bord. Réciproquement, apparier chaque arête à un des deux emplacements d’entrée de sa tête, en limitant les arêtes prescrites à leur tête, ramène le problème au théorème de Hall. Pour un ensemble S de sites, les arêtes dont tous les choix de tête sont dans S sont exactement ses arêtes internes et ses entrantes imposées de bord. Il en faut au plus 2|S|. Ces conditions sont aussi suffisantes car tout ensemble d’arêtes de Hall a pour voisinage les deux places de chaque site accessible. En utilisant la régularité quatre, l’inégalité équivaut à au plus |δS|/2 entrantes imposées de bord. Un échec initial à sept lectures livre donc une coupure de taille paire au plus douze.

Choisir une coupure déficitaire de bord minimum, en autorisant l’excès dans chaque sens. Si un côté est déconnecté, l’excès algébrique « nombre de flèches imposées dans ce sens moins le demi-bord » se somme sur ses composantes, avec inversion du sens si l’on a choisi le complément. Une composante donne un excès positif pour un bord strictement moindre, chaque composante ayant un bord non vide dans le graphe connexe. Les deux côtés d’une coupure minimale sont donc connexes.

Pour chercher un bord de taille au plus 12 avec les deux côtés de taille au moins 7, prendre le plus petit côté S, donc 7 ≤ |S| ≤ 64. Fixer une arête du bord. La permutation (x,y,k,s) ↦ ((−1)^c x+a,(−1)^c y+b,k+c,s), avec calcul modulo quatre, conserve le numéro de type de liaison car le déplacement horizontal de la couche change de signe exactement si c est impair. Elle amène son extrémité A à l’origine. Il reste quatre types de liaison et deux choix du côté contenant A. Aucun quotient supplémentaire.

À chaque nœud, deux ensembles disjoints de sommets déjà colorés contraignent la recherche. Les sommets inaccessibles depuis la racine d’une couleur sans traverser l’autre couleur doivent porter l’autre couleur. Rejeter si cela contredit une couleur connue, si |S fixé| > 64 ou si |complément fixé| > 121. Si une couleur n’a aucune frontière inconnue, le reste est forcé dans l’autre couleur. Contracter chaque ensemble fixé sur sa racine et calculer le flot unitaire non orienté entre les deux racines. Un flot supérieur à douze exclut toutes les complétions. Sinon, choisir un sommet de frontière et le placer successivement dans chaque couleur. À chaque feuille vérifier le bord et la taille. Les deux branches couvrent toutes les affectations compatibles. La priorité utilisée pour le choix, par ordre décroissant, est le score 100 si le sommet touche les deux couleurs, augmenté de dix fois le nombre de voisins de la couleur actuellement la moins nombreuse (S en cas d’égalité), puis du nombre total de voisins connus. Le plus petit numéro départage les égalités.

| Type à l’origine | Nœuds visités, A dans S | Nœuds visités, B dans S | Coupures cherchées trouvées |
|---|---:|---:|---:|
| 0, intracellulaire | 7 577 | 7 589 | 0 |
| 1, déplacement x | 7 577 | 7 587 | 0 |
| 2, déplacement y | 7 575 | 7 593 | 0 |
| 3, entre couches | 7 369 | 7 347 | 0 |

Le petit côté de la coupure déficitaire a donc au plus six sommets. Le graphe est biparti et aucune paire de sommets de la même couleur ne partage deux voisins. Sa maille est au moins six. Sur au plus six sommets, tout sous-graphe induit est une pseudoforêt : un cycle doit déjà occuper six sommets et toute corde créerait un cycle plus court.

Supposons la fermeture réussie. Les lectures d’origine sont conservées, donc leur excès persiste sur le bord initial. Dans son petit côté S, ôter les sites dont les quatre flèches sont fixées. La quantité « flux sortant connu moins nombre d’arêtes libres de bord », ou l’analogue entrant, est inchangée. En effet chaque site enlevé a un flux connu nul et ne touche aucune arête libre. Cette quantité est le double de l’excès initialement considéré, évalué après fermeture. Sur les sites restants U, chaque site est incident à au plus une sortie connue et une entrée connue, car deux du même sens auraient fixé les quatre orientations. Les flèches connues de bord dans chaque sens sont donc au plus |U|. La pseudoforêt a |E(U)| ≤ |U|, d’où |δU|/2 = 2|U| − |E(U)| ≥ |U|. Un excès positif est impossible. Ceci traite aussi les cascades non vides et toute dispersion des lectures d’origine. Les projections supplémentaires peuvent seulement rejeter davantage de prescriptions.

## Hypothèses

Réseau fini non pondéré exactement conforme à reseau(4), flèches cohérentes sur des liaisons distinctes et propagation au point fixe.

## Points de rupture

La borne du bord douze porte sur la prescription initiale. Après stabilisation on transporte la même coupure et on enlève ses sites saturés ; on ne borne pas le nombre de flèches déduites. Les deux couleurs d’une branche de recherche peuvent être temporairement non connexes. L’élagage teste l’accessibilité en autorisant les sites encore libres.

## Références

Énoncé gelé du cycle 46, carte des obligations, définition de reseau et fermeture, certificat numérique CYC-0026-glace.json. Programme indépendant de session : /private/tmp/pnp46b.cc.

## Prochaine expérience

Rejouer en contradiction le contrôle géométrique avec un ordre de branchement ou un élagage différent et compter les hexagones de bord douze en relâchant le seuil de taille à six.

## Confiance argumentée

L’argument donne huit comme valeur exacte si l’audit confirme la propriété exhaustive des petites coupures. Il établit même que la fermeture seule exclut le faux positif à sept dans cette période. La recherche sur les huit racines et le critère de Hall ne font aucune hypothèse sur les directions prescrites.
