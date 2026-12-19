# CYC-0037 — Expérience sur les mots circulaires complets

## Objectif

Comparer sur les mêmes mots indexés le développement à 256 clés de CYC-0035, le transfert par blocs, la composition emboîtée et le transfert en trois bandes. Éprouver séparément la construction d’un modèle pour toutes les clauses à supports disjoints.

## Résultats connus

Les trois fenêtres passant autour d’une position satisfont la condition locale lorsque chacune contient les deux valeurs. L’entrée est le cercle 1 à n dans son ordre physique et des disjonctions signées de trois littéraux DIMACS sur positions distinctes. Les rotations des mots comptent à leur position. Les familles de test utilisent les ports p_i = 2i−1, numérotés à partir de 1.

## Approche

Le point d’entrée est `resoudre(n, clauses)` dans `cercle.py`. Il valide les littéraux et la disjonction des supports. Sur ce domaine, il produit toujours un mot vérifiable. Il essaie les blocs de six, les trois bandes, puis le parseur emboîté de C. Les champs `statut_compte` et `compte` donnent respectivement `EXACT` et un entier, ou `INCONNU` et `None`. En dehors des supports disjoints, le prototype s’abstient également pour la décision.

Pour les blocs, le détecteur essaie les six phases et accepte toute clause sur trois positions distinctes du même bloc, à raison d’une clause par bloc. Une table est construite pour chaque motif signé rencontré, puis lue dans l’ordre des blocs. Une puissance binaire suffit si toutes les tables proviennent du même motif signé. Pour les bandes, il essaie les deux découpages en paires, exige une clause par colonne et une seule position visitée dans chaque bande. Le choix du côté de la paire peut être différent pour chaque littéral. Un premier triplet de paires (a,b,c) est refermé sur (b,c,a). L’emboîtement se lit dans l’ordre des lampes avec une pile. Les clauses et les littéraux peuvent être saisis dans un ordre arbitraire.

## Dérivation

À n=48 et t=8, le banc inverse l’ordre des lignes et des trois littéraux. Le compteur exact de CYC-0035 est relancé sur chaque entrée en mode `fusion`. Il constate chaque fois **256 clés finales, 256 appels sur fixations et 255 transitions symboliques**.

| Câblage | Mots complets par les deux méthodes | Mesures du raccourci |
| --- | ---: | --- |
| Blocs successifs positifs | 5 123 696 419 | 4 états de bord, 16 entrées finales non nulles, 3 produits 4×4 |
| Cascade de triples emboîtés | 4 224 873 501 | profondeur 8, 96 produits 4×4 |
| Trois bandes positives | 3 438 121 159 | 56 états vivants au maximum par origine, 220 232 additions de transfert |
| Trois bandes de signes alternés | 3 714 407 768 | 56 états vivants au maximum par origine, 229 601 additions de transfert |

Les trois produits du premier cas correspondent à 192 multiplications scalaires dans le produit dense implémenté. Une table de motif parcourt 64 mots de six bits. Pour les bandes positives, 56 des 64 colonnes possibles satisfont la clause, dont 758 couples ordonnés de colonnes sont reliés par un arc admissible entre colonnes de même motif. Le banc compte 751 termes non nuls à la fermeture, en sus des additions précédentes. Un état de bord, une entrée de matrice, un terme de fermeture, une clé de fixation et un profil de satisfaction désignent des objets différents.

À t=4096, le témoin local de 24 576 lampes est reconnu après lecture de toutes les clauses. Une puissance de matrice en 12 produits, soit 768 multiplications scalaires pour ces produits, donne un entier de **16 515 bits**. Son reste modulo 1 000 000 007 vaut **998 686 732**. Le banc vérifie l’égalité entière avec une boucle scalaire indépendante par la récurrence de Cayley-Hamilton, s_k = 19 s_(k−1) − 45 s_(k−2) + 29 s_(k−3) − 2 s_(k−4), initialisée par 4, 19, 271, 4 381. Le SHA-256 de l’entier en octets non signés big-endian sans zéro de tête est conservé dans les mesures. À t=64, le banc en trois bandes traite 384 positions et effectue 2 554 872 additions de transfert.

## Hypothèses

Le modèle de décision découpe le cercle en paires alternées et en un trimère alterné si n est impair. Chaque clause possède trois variables distinctes, et des clauses différentes ne partagent aucune variable. Le graphe d’incidence a au plus 3t arêtes et un couplage saturant par Hall. Les chemins augmentants sont recherchés par parcours en largeur itératif. Le code prend O(n+t²) opérations dans le pire cas, avec O(n+t) emplacements pour le couplage et le modèle. La sortie du compteur local peut atteindre une taille linéaire en t bits. Le nombre logarithmique de produits pour le motif homogène s’ajoute à la lecture de l’entrée et au travail sur grands entiers.

## Points de rupture

Sur six lampes, les motifs de ports 111 et 100 satisfont la clause positive mais donnent respectivement un et trois prolongements. Six motifs mixtes ont trois prolongements chacun, 000 et 111 un chacun. L’exclusion de 000 laisse 19 mots complets.

Sur huit clauses positives en bandes, la lecture des huit premiers ports construit 256 profils distincts. Pour la grille d’ordre q=4, les identifiants de la bande médiane sont transposés, les deux bandes externes sont en ordre des lignes. À t=16, le banc construit effectivement 65 536 profils sur la coupe physique après la première bande et 256 sur la coupe parallèle après huit colonnes. Chaque projection est réalisable en affectant librement les ports de clauses disjointes et en choisissant les lampes voisines opposées. Les trois reconnaisseurs s’abstiennent sur cette grille. La décision fournit un modèle de 96 bits validé et archivé. Le mode exact du cycle 35 reste disponible en dehors des trois raccourcis. L’expérience n’établit aucune borne inférieure générale de comptage.

## Références

Fichiers du présent répertoire, `cercle.py`, `emboites.py`, `essai.py` et `mesures.json`. La référence est `../CYC-0035/groupes.py`, utilisée sans modification. Depuis la racine du projet, la commande suivante reconstruit les mesures sur la sortie standard et envoie les durées sur la sortie d’erreur.

    python3 -B laboratoire/07_EXPERIMENTS/CYC-0037/essai.py --temps

Le SHA-256 du JSON déterministe est `dc18ace3780c61849219da75da9d78e897e6514893dd4641c5a77d7148a3641c`. Une nouvelle exécution a reproduit les mêmes octets.

## Prochaine expérience

Les contrôles effectués couvrent 72 variantes de signes, phases ou ordre de saisie aux tailles 6, 12 et 18, avec comparaison aux mots énumérés. Ils comprennent des clauses à supports de parités variées. À cinq lampes, le cercle nu a 10 mots, la clause (1,−2,3) en garde 7 et (−1,3,−5) en garde 10. Le motif d’enveloppes incluses (1,3,6),(2,4,5) traverse la médiane et déclenche l’abstention de la pile. Une partition décalée autour de la couture conserve 271 mots. Pour les deux colonnes (−1,−5,9),(−3,7,−11), l’énumération confirme 238 mots avec la couture retenue.

La construction de modèle a réussi sur les 24 012 familles disjointes signées aux tailles 5 à 8, puis sur 2 000 familles pseudoaléatoires de tailles 5 à 150. Dans ce second lot, 130 réaffectations supplémentaires de bloc ont été effectuées le long des chemins augmentants. Des entrées mal formées et une entrée dont les supports se recoupent contrôlent les frontières d’appel.

Un passage complet avec Python a mesuré respectivement 0,203483 s, 0,537656 s, 0,216193 s et 0,189256 s pour les quatre lots `temoins_n48`, `petits`, `decision`, `grands`. Ce sont des temps ponctuels par lot comprenant leurs contrôles. Les nombres d’opérations et les valeurs sont conservés séparément dans le JSON.

## Confiance argumentée

Les deux références ponctuelles utilisent l’énumération des mots aux petites tailles et les fixations du cycle 35 aux quatre témoins de 48 lampes. Le contrôle scalaire reproduit l’entier de grande taille en entier, et le modèle est relu indépendamment par un prédicat qui teste toutes ses fenêtres et toutes ses clauses. Les affirmations concernent les familles reconnues pour le comptage et les supports disjoints pour la décision. Une généralisation à l’ensemble de 3-SAT demanderait une preuve supplémentaire.
