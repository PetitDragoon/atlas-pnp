# Audit indépendant de CYC-0003 · 27 novembre 2026

**Avis.** Je recommande le niveau 3 pour le lemme de largeur, de support et de comptage sur la famille promise, avec la quantification d’uniformité explicitée dans la réponse de l’auteur. Il existe un même algorithme déterministe pour toutes les tailles et tous les arbres. L’unicité logique d’un tel programme serait fausse. La démonstration, sa contradiction et la réponse forment ensemble la version auditée.

## Ce que j’ai vérifié dans la preuve

Chaque espace de littéraux est engendré par des coordonnées d’une base libre. Son intersection avec l’espace opposé a pour base les coordonnées communes. Leur nombre est celui des sommets dont les paires incidentes sont présentes des deux côtés. Chaque sous-arbre minimal reliant les feuilles portant un sommet utilise exactement les arêtes qui séparent deux de ses marques. Les sous-arbres se rencontrent deux à deux à des feuilles. La preuve de leur intersection commune par le nœud le moins profond de chacun est valide. Le nœud commun est interne pour n ≥ 3 et appartient à au moins deux arêtes de chaque sous-arbre minimal. Ainsi la somme des dimensions incidentes est au moins 2n, répartie sur au plus trois arêtes. Si la racine est le nœud commun, les deux liens ont dimension n.

Dans l’autre sens, les trois lots partitionnent bien les paires, y compris leurs paires internes. Chaque coupure a un côté inclus dans un lot, donc ses coordonnées de frontière appartiennent à deux groupes équilibrés au plus. Subdiviser une arête pour enraciner l’arbre préserve les bipartitions. Les trois restes de n modulo trois donnent le plafond annoncé. Les deux preuves réunies établissent le minimum sur tous les arbres.

Pour chacun des deux côtés d’une coupure, donner la valeur un aux variables privées satisfait toutes les clauses pour chaque prescription des bits de frontière. Un seul côté descendant de largeur maximale impose donc au moins 2^⌈2n/3⌉ enregistrements si l’évaluateur écrit un enregistrement distinct par clé positive. Partager la valeur de plusieurs clés maintient cette borne lorsque les enregistrements individuels existent. Le codage de longueur L = Θ(n² log n) donne 2^Ω(√(L/log L)) bits écrits. Cette quantité mesure une exigence de sortie.

Avec k variables principales nulles, les C(k,2) clauses joignant deux zéros forcent exactement autant de variables privées. Les choix restants donnent la puissance de deux, et les C(n,k) sous-ensembles de zéros expliquent toute la multiplicité. La ligne de Pascal coûte O(n³) opérations sur bits. Le cumul positif est majoré par 2^(m+n) et ses n+1 termes décalés se traitent en O(n(m+n)) opérations. Le coût binaire O(L+n³) comprend lecture séquentielle et écriture du total. C’est une majoration mathématique sur la promesse.

## Rejeu et confrontation aux objections

J’ai lu le programme, puis exécuté depuis la racine du projet `python3 -B laboratoire/07_EXPERIMENTS/clique_privee.py`. La commande a terminé avec le code zéro. Les valeurs de sa sortie correspondent au JSON de référence.

| n | Minimum de largeur | Compte par énumération et par symétrie | Côtés dont toutes les clés ont été contrôlées | Clés positives au total |
|---:|---:|---:|---:|---:|
| 3 | 2 | 45 | 6 | 24 |
| 4 | 3 | 545 | 62 | 592 |
| 5 | 4 | 12 625 | 1 022 | 23 664 |
| 6 | 4 | 564 929 | — | — |

La récurrence expérimentale parcourt chaque bipartition non triviale une fois en distinguant la première feuille, avec une frontière calculée dans la formule entière. La valeur à la racine minimise donc bien la largeur sur tous les arbres. Les comptes directs évaluent les disjonctions sur le support local, ce qui évite d’ajouter des choix de variables absentes. Pour le triangle, les vecteurs reproduits sont (1,2,2,2) et (5,6,6,8), de produit scalaire 45. Lorsque la clause isolée perd son littéral privé, la clé 00 disparaît.

J’ai aussi écrit et exécuté deux énumérations ponctuelles indépendantes du programme du cycle. Sur K₄, la première attribue directement les bits aux variables de chaque lot. Les couples de comptes du triangle et de l’étoile, par nombre croissant de zéros dans la clé, valent (8,16), (8,12), (4,10), (1,9). Pondérés par 1,3,3,1, leurs produits totalisent 545, également obtenu en énumérant toutes les affectations globales. Une coupure isolant deux paires disjointes admet 16 clés de chaque côté. La seconde énumération distingue les arbres binaires pleins enracinés aux six feuilles étiquetées, à l’échange des enfants près. En imposant à la première feuille d’un ensemble d’appartenir au premier fils, j’ai compté 396 arbres de largeur trois et 549 de largeur quatre, soit 945 au total. Ces témoins répondent à l’objection sur la distinction entre arbre fourni et arbre optimal.

J’ai contrôlé l’attribution historique dans la fiche 22. CYC-0002 y propose un majorant en 4^w fois un polynôme pour un arbre fourni et une récurrence candidate. La fiche consigne trois comptes finis et réserve la vérification générale. La rectification de l’auteur est justifiée. CYC-0003 démontre son lemme directement à partir de ses définitions.

## Limites et réexamen

La preuve prend en charge les tailles arbitraires. Les calculs de largeur et de multiplicité s’arrêtent à n = 6, et le contrôle exhaustif de support à n = 5. Aucun chronométrage du compteur uniforme ni certificat Lean n’a été produit dans cet audit. Les évaluateurs implicites qui omettent des enregistrements individuels sortent du modèle. L’existence du compteur polynomial sur la famille et du témoin satisfaisant qui fixe tous les bits privés à un rend particulièrement visible la portée de l’obstruction.

Je rouvrirais le lemme pour un arbre contredisant le minimum, une clé valide sans prolongement, une erreur de multiplicité ou un défaut du modèle binaire annoncé. Le passage à un langage total de NP difficile pour tout décideur polynomial ou toute famille de circuits généraux demanderait une preuve distincte. Le statut de P contre NP demeure ouvert.
