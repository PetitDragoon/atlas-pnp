# CYC-0047 · Relecture contradictoire

Le 28 novembre 2026, sur la base du [seul énoncé figé](../../01_PROBLEM/cycle-0047/spec.md) et de la [démonstration soumise](../DRAFTS/CYC-0047.md). La correspondance avec les exécutables et les mesures relève des contrôles ci-dessous.

| Pièce relue | Empreinte SHA-256 |
|---|---|
| Énoncé | `f49882d937b6452824326ece95a1fb359700fa3f2a6882a7f6543dfb0a337d82` |
| Démonstration | `4916704f5d560f490fc371406f4718515972b5ebcda1bc29ad241c054ef1ca92` |

## Relation obtenue

Dans une composante privée connexe, chacune des deux valeurs d’un privé couvre exactement une extrémité de son arête. Une arête ne peut donc couvrir deux sommets non marqués. Dans un arbre, le décompte impose un sommet satisfait par le mot, et l’orientation depuis ce sommet suffit. Deux arêtes parallèles forment bien un cycle utilisable par D. Pour P, la contraction conserve la projection parce que le pivot possède exactement deux occurrences, toutes deux dans les clauses contractées. Ces arguments s’appliquent encore lorsque deux composantes utilisent le même public, puisque le mot fixe une valeur commune avant le choix des privés.

Sur T(r,h), chaque feuille apporte l’un de deux publics et les deux apparaissent pour h ≥ 1. Les deux calculs donnent donc la même conjonction. Pour r = 9, le contrôle indépendant par récurrence sur les mots sans deux zéros consécutifs donne 144 OUI et 880 NON. Ce décompte suppose que les bits expriment la vérité des ports ordonnés de la présentation transportée. L’égalité porte sur les réponses et l’ordre asymptotique des deux procédures figées sur cette famille. Elle laisse les constantes de temps et de mémoire à mesurer. D a un domaine plus large grâce au traitement des cycles.

## Objection principale sur le coût

Une sortie mathématique est un ensemble de clauses. Une implémentation qui impose un ordre canonique à ces clauses par un tri comparatif global peut dépenser Ω(r log r) comparaisons sur un ordre de découverte permuté, pour h = 1 et des clauses distinctes. L’entrée ne contient alors que Θ(r) unités décodées. Trier les deux littéraux de chacune des r clauses reste linéaire. Le sort réservé à l’ordre *entre* les clauses et aux r+1 ports est donc décisif. La preuve du théorème ne suffit pas à établir le coût du programme livré.

L’auditeur vérifiera où interviennent la numérotation des ports, l’ordonnancement des sorties et les éventuelles comparaisons entre les deux plans. Une normalisation réservée à l’oracle de test peut rester hors des préparations. Toute normalisation nécessaire à l’exécution doit entrer dans leur coût. Il vérifiera aussi que P transfère seulement les littéraux publics accumulés, que le pivot représente l’arête privée encore active et que chaque liste de voisins est parcourue un nombre borné de fois. Si l’un de ces contrôles échoue, la borne de la version exécutée devra être corrigée avant d’invoquer l’arrêt pour équivalence de coût.

## Modèle et portée

Pour des identifiants décimaux denses et la présentation usuelle sans remplissage, posons N = r·2^h. Les Θ(N) privés distincts apparaissent deux fois. La longueur totale de leur écriture décimale est Θ(N log(N+1)). Un parcours des octets a donc un coût Ω(N log(N+1)) sur ces fichiers, même si les parcours qui suivent leur décodage sont linéaires en N. Les blancs, commentaires et renommages vers de grands identifiants peuvent encore modifier la longueur du texte. Vérifier l’unité des tableaux et préciser si les allocations sont indexées par les noms présents ou par le maximum déclaré. Pour le lot, la validation de chaque mot explicite justifie la part Θ(Qr) si tous les bits sont effectivement contrôlés, y compris sur un NON précoce. Mesurer la préparation une seule fois.

Sur une chaîne de t clauses portant chacune un port distinct, une contraction depuis une extrémité peut transférer 1 + … + (t−1) littéraux. La preuve ne permet pas d’étendre la borne de P à toutes les forêts. L’affirmation plus générale de linéarité de D reste soumise au mode de représentation des ensembles de sortie et au coût moyen amorti du hachage.

## Témoins à rapprocher des expériences

| Entrée ou manipulation | Réponse attendue et défaut détecté |
|---|---|
| Aucune clause, aucun port, mot vide. Puis une seule occurrence de clause vide. | OUI pour la première entrée, NON pour la seconde. Distingue les conventions de conjonction et de disjonction vides. |
| Deux clauses publiques isolées (p) et (¬p), avec p partagé | NON pour les deux mots. Teste la conjonction des obligations portant sur un même port. |
| Clauses (p ∨ z) et (¬p ∨ ¬z), seul z privé | OUI pour les deux mots. Les signes publics contraires n’apparaissent ensemble qu’après résolution. |
| Clauses (z ∨ w) et (¬z ∨ ¬w), sans port | D accepte le mot vide, P indique hors domaine. Teste le cycle de longueur deux et la distinction entre refus de présentation et décision NON. |
| Clauses (z), (z), puis une instance séparée formée de la seule clause (z ∨ ¬z), sans port | P et D signalent hors domaine dans les deux présentations. Dans la seconde, les signes sont opposés mais appartiennent à la même occurrence de clause. |
| T(2,1), renommage avec inversion de polarité d’un port et d’un privé, permutations des clauses et des littéraux | L’énumération des quatre privés pour chacun des huit mots donne cinq OUI. Vérifier mot par mot avant et après transport du port signé. Le nombre total seul laisserait passer une permutation incorrecte des réponses. |

La conclusion mathématique tient sur la famille principale. Le contrôle prioritaire pour le verdict de coût est la lecture des opérations réelles dans les deux préparations et dans l’évaluateur commun.
