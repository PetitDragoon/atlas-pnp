# Supports exacts d’une 2-CNF sur un arbre de clauses

Pour toute 2-CNF sans XOR et tout arbre binaire fourni, chaque support admet une 2-CNF de bord d’au plus \(\max(1,2b^2)\) clauses distinctes, où \(b\) est le nombre de variables du bord. Un même algorithme les construit toutes en temps polynomial en la longueur de l’entrée. Une seule clause ternaire peut déjà produire un support qui échappe à cette représentation. [Énoncé du cycle](../../../01_PROBLEM/cycle-0004/spec.md)

## Construction et exactitude

On identifie les variables par des entiers positifs. Le signe d’un littéral indique sa polarité. Le constructeur recueille les variables des occurrences de clauses **avant** de simplifier leur contenu. Deux passages sur l’arbre, d’abord des feuilles vers la racine pour les variables intérieures, puis dans l’autre sens pour les variables extérieures, donnent leur intersection \(B_t\) à chaque nœud. Chaque position de feuille appartient à la conjonction une fois, même lorsque deux clauses ont le même contenu. [Constructeur](supports.py)

À une feuille on simplifie la clause et on élimine les variables hors de \(B_t\). Ainsi la feuille isolée \((x\lor y)\) donne la formule vraie sur le bord vide. On supprime les clauses tautologiques, on ramène \((x\lor x)\) à l’unité \((x)\), et on représente une contradiction prouvée par l’unique clause vide. La conjonction de zéro clause représente le vrai. Une formule contradictoire sur un bord non vide peut aussi être conservée sous la forme de plusieurs clauses incompatibles. Les deux formes ont alors le même support vide.

Pour un parent \(t\) d’enfants \(g,d\), on conjoint leurs formules sur \(B_g\cup B_d\), puis on élimine toutes les variables de cette union hors de \(B_t\). Toute variable commune aux deux intérieurs appartient aux deux bords enfants. Toute variable privée d’un enfant, absente de son bord, est donc absente de l’autre intérieur et du bord parent. Si les formules enfants sont satisfaites sur une même affectation de \(B_g\cup B_d\), les deux témoins intérieurs sont compatibles et leur réunion convient. La restriction d’un témoin du parent donne réciproquement une telle affectation. La règle de feuille initialise cet invariant. À la racine le bord est vide, et on lit en temps constant vrai ou faux dans la forme obtenue. Une composante insatisfiable déjà isolée y contribue la clause vide.

Pour oublier \(x\), on conserve les clauses qui ne le contiennent pas. Pour **chaque** paire \((x\lor A),(\neg x\lor D)\), on ajoute \(A\lor D\), puis on enlève les clauses contenant l’une des deux polarités de \(x\). Les queues \(A,D\) sont vides ou unitaires, donc chaque nouvelle clause a largeur au plus deux. Une affectation restante interdit \(x=0\) si au moins une queue \(A\) est fausse. Elle interdit \(x=1\) si au moins une queue \(D\) est fausse. Les deux interdictions coexistent exactement lorsqu’une des résolvantes est fausse. Ceci prouve l’équivalence avec l’oubli existentiel et couvre une polarité absente, les queues vides et les résolvantes tautologiques. Une obligation unitaire dans chaque polarité engendre la clause vide.

## Taille et coût de construction

Sur \(b\) variables, on dispose de \(2b\) unités et de \(4\binom b2\) clauses binaires non tautologiques à deux variables distinctes. Leur somme vaut \(2b^2\). La simplification par la clause vide donne la borne annoncée. Le prototype conserve une liste triée de clauses distinctes, chacune contenant jusqu’à deux identifiants signés. En prenant les rangs locaux, cette liste occupe \(O((1+b^2)\log(b+2))\) bits. Une carte de présence indexée par les clauses possibles occuperait \(O(1+b^2)\) bits, une fois les coordonnées du bord fixées. Pour transmettre aussi les noms binaires parmi \(q\) variables déclarées, ajouter \(O(b\log(q+2))\) bits. Le prototype emploie directement ces noms originaux. Il conserve en plus les bords et les ensembles intérieurs pour l’instrumentation et la préparation des fusions.

Soient \(v\) le nombre de variables effectivement présentes, \(t\) le nombre de nœuds et \(N\) la longueur binaire de la formule et de l’arbre explicites. Sur une RAM à mots de \(\Theta(\log(N+2))\) bits, on peut renuméroter d’abord les identifiants distincts de 1 à \(v\). Même pour des noms binaires très longs, trier les occurrences par comparaisons de leurs chaînes puis les remplacer prend \(O((N+1)^2\log(N+2))\) opérations au plus. Les unions et intersections des ensembles de variables sur les parcours de préparation peuvent utiliser des vecteurs de \(v\) indicateurs en \(O(t(v+1))\) opérations. Une feuille ayant au plus deux variables, la projection de sa clause demande un nombre constant d’opérations une fois son bord connu.

À une fusion, soit \(s=|B_g\cup B_d|\). À chaque pivot il y a \(O((s+1)^2)\) clauses distinctes en mémoire et au plus \(1+2(s-1)\) clauses de chaque polarité pour \(s\ge1\). L’examen de **toutes** les paires produit donc \(O((s+1)^2)\) candidats de longueur constante. Les trier avec les clauses gardées puis dédoublonner les entrées consécutives coûte \(O((s+1)^2\log(s+2))\) opérations de mots. En incluant le tri de la conjonction initiale et jusqu’à \(s\) pivots, le majorant par fusion est \(O((s+1)^3\log(s+2))\). Le travail sur tout l’arbre après renumérotation est au plus \(O(t(v+1)^3\log(v+2))\), quel que soit le parenthésage. Les deux grandeurs \(v,t\) sont \(O(N+1)\). Les copies et comparaisons d’identifiants, ainsi que le tri de données de taille polynomiale, demeurent polynomiaux en coût binaire.

Le prototype Python trie les tuples de littéraux et utilise des ensembles Python pour préparer les bords. Ses compteurs mesurent les clauses conservées et les paires traitées, et le chronomètre inclut le coût concret des appels Python. L’oracle indépendant parcourt \(2^q\) affectations lorsque \(q\) variables sont déclarées. Ce travail d’oracle intervient uniquement dans la vérification expérimentale.

## Contrôle de chaque clé

L’oracle repart de l’arbre **d’entrée**, retrouve les ensembles de feuilles et leurs compléments, puis calcule son propre bord. Pour chaque groupe de feuilles, il parcourt toutes les affectations des variables originales et retient les restrictions des affectations qui satisfont les clauses du groupe. Il évalue ensuite la petite formule calculée sur **chaque** clé du bord et compare les deux réponses, y compris pour les clés sans prolongement. [Campagne](campagne.py) · [Résultats déterministes](resultats.json)

| Famille | Couples formule-arbre | Nœuds | Clés comparées | Paires de résolution |
|---|---:|---:|---:|---:|
| Toutes les paires ordonnées de clauses sur trois variables | 361 | 1 083 | 1 779 | 30 |
| Tous les triples ordonnés sur trois variables, deux parenthésages | 13 718 | 68 590 | 155 758 | 5 184 |
| Huit témoins ciblés | 8 | 44 | 145 | 9 |
| Cliques positives sur 3, 5, 8, 10 et 12 variables, arbre équilibré et peigne | 10 | 598 | 67 530 | 0 |
| **Total** | **14 097** | **70 315** | **225 212** | **5 223** |

Le répertoire exhaustif comporte 19 clauses canoniques, dont la clause vide, six unités et douze clauses binaires. Les triples couvrent \(2\cdot19^3\) couples entrée-arbre et permettent les répétitions de clauses. Les témoins supplémentaires couvrent la conjonction vide, les littéraux répétés ou opposés, une contradiction isolée sur bord vide, une feuille à variables privées et une contradiction entre les conjonctions de deux enfants. Au total, 151 209 clés sont positives, 74 003 sont négatives et aucun écart n’est observé. Parmi les 5 223 paires, 3 866 produisent une résolvante non tautologique avant dédoublonnage.

Pour exercer les deux boucles d’une élimination, l’expérience place les clauses \((h\lor a),(h\lor b)\) à gauche et \((\neg h\lor c),(\neg h\lor d)\) à droite. À l’extérieur, une tautologie par variable \(a,b,c,d\) maintient ces quatre variables au bord suivant la convention des occurrences. Les enfants transmettent deux clauses chacun. Le programme vérifie que l’oubli de \(h\) produit exactement les quatre clauses \(a\lor c,a\lor d,b\lor c,b\lor d\). Un autre témoin fait résoudre \(h\lor a\) avec \(\neg h\lor\neg a\) et vérifie le rejet de la résolvante tautologique.

La clique positive de CYC-0002 contient \(x_i\lor x_j\) pour chaque paire \(i<j\). Tous ses littéraux sont positifs, donc elle exerce la projection unipolaire. Sur les deux arbres à douze variables, l’oracle compare 52 830 clés. Le plus grand bord contient onze variables, soit 2 048 clés possibles. Le plus grand support calculé contient 33 clauses. La plus grande conjonction intermédiaire dédoublonnée en contient 36. Ces maxima portent sur l’ensemble des deux arbres et peuvent provenir de nœuds différents. [Famille de référence](../../../01_PROBLEM/cycle-0002/limite-largeur.md)

## Limite dès une clause ternaire

Placer \(x\lor y\lor z\) à une feuille et trois unités \(\neg x,\neg y,\neg z\) à l’extérieur. Son support contient toutes les clés sauf \(000\). Les trois clés \(100,010,001\) satisfont la clause et leur majorité coordonnée vaut \(000\). Toute 2-CNF est stable par majorité. Si une clause de largeur au plus deux était fausse à la majorité, chaque littéral serait faux sur au moins deux des trois points. Ces ensembles de deux points ont une intersection et au moins un des points violerait la clause. La conjonction conserve la propriété. Ce témoin exclut donc toute 2-CNF de bord pour cette feuille.

Le même support apparaît à une fusion effective. Mettre les feuilles \((x\lor y\lor h)\) et \((\neg h\lor z)\) sous le même parent et les trois unités précédentes à l’extérieur. Chacun des enfants transmet une seule clause, sur respectivement trois et deux variables de bord, avec sept et trois clés positives. L’oubli de \(h\) donne \(x\lor y\lor z\). Les huit sorties ont été vérifiées par énumération des deux valeurs de \(h\). Aucune des 19 clauses candidates sur \(x,y,z\) de largeur au plus deux, après exclusion des tautologies, n’est impliquée par ces sept clés positives. La difficulté survient dès le premier enfant ternaire. La fermeture démontrée pour les enfants tous deux bijonctifs demeure complète.

## Reproduction et temps observés

Depuis la racine du projet, exécuter la commande suivante. Ajouter l’option de mesure pour obtenir les durées de la nouvelle exécution dans un fichier séparé.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0004/deux_cnf/campagne.py \
  --verifier laboratoire/07_EXPERIMENTS/CYC-0004/deux_cnf/resultats.json \
  --temps /tmp/CYC-0004-deux-cnf-temps.json
```

Le fichier de résultats se reproduit à l’octet près. Son empreinte SHA-256 est `e5e258b5fe613a9b74f015229a88648c5823873f2e141f79998700c388cfd928`. Sur Darwin arm64 avec Python 3.14.8, le passage archivé prend 1,537 seconde pour toute la campagne. Les 28 108 fusions binaires cumulent 73,330 ms, et la plus longue prend 0,329 ms. Le chronomètre de fusion englobe la conjonction, la construction de la liste des variables à oublier et leur projection, une fois les bords connus. Le chronométrage global inclut le constructeur et l’oracle. Les durées varient d’une exécution à l’autre. [Mesures de ce passage](temps.json)
