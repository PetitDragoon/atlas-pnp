# Confrontation du 27 novembre 2026

Les explorations A (énoncé et littérature), B (énoncé et carte) et C (énoncé seul) ont été réservées avant lancement, dans trois contextes internes neufs de la même famille de modèles. Les trois rapports à neuf rubriques ont été gelés dans le registre avant l’ouverture de la phase 5. Pour les relire, utiliser `python3 -B laboratoire/labo.py lire CYC-0003 exploration-a`, avec le suffixe b ou c pour les deux autres.

| Rapport | Mécanisme de la minoration de largeur | Contrôle apporté |
|---|---|---|
| A | À chaque petite coupure, les sommets dont toutes les occurrences sont sur un seul côté désignent la même direction. Au puits de l’orientation, les frontières des branches portent au total au moins 2n incidences. | Une feuille du triangle ne peut être un puits. L’article de Robertson et Seymour donne une vérification externe du minimum exact. |
| B | Les sous-arbres minimaux reliant les occurrences de deux sommets se rencontrent à la feuille de leur paire. La propriété de Helly donne un sommet commun où compter les incidences. | Si ce sommet est la racine de degré deux, chacune des deux arêtes porte les n sommets. |
| C | Même preuve par Helly, obtenue à partir du seul énoncé. | Un test d’appartenance à un sous-arbre consiste à compter les feuilles marquées de part et d’autre. C propose une récurrence exhaustive sur les parties pour contrôler le minimum. |

**Prémisses communes.** L’absence de parités laisse une base de coordonnées libres. Une variable privée ne traverse aucune coupure et permet de satisfaire sa clause pour toute clé. La clique assure une rencontre pour chaque paire de sommets. La borne trois sur le degré des nœuds est indispensable au facteur 2/3. Tous les rapports construisent la même majoration par trois groupes équilibrés et regroupent les affectations selon le nombre de x nuls.

**Choix.** Deux mécanismes pour trouver le nœud central, un même double comptage final. B et C ne constituent donc pas deux corroborations mathématiques distinctes. Retenir la preuve de B par Helly, avec sa majoration constructive, l’algorithme de comptage uniforme et le produit scalaire manuel du triangle. La preuve d’A et le résultat (4.4) de Robertson et Seymour servent de contrôles. La rédaction est déléguée à un nouvel intervenant pour séparer la confrontation, la démonstration, la critique, la formalisation et l’audit. Le plafond initial reste suffisant.

**Décision d’étape.** Poursuivre vers une revue de niveau 3 du lemme figé. Exprimer la mesure en bits d’entrée et la borne en enregistrements écrits. L’obligation d’écriture propre à l’algorithme est la question décisive pour toute tentative de transfert vers des circuits ou des décideurs arbitraires.
