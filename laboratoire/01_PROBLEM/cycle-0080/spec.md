# CYC-0080 · Grilles de parités sans ordre : à quel niveau de Weisfeiler–Leman sépare-t-on la grille sans solution de sa jumelle ?

## Question

La reconnaissance du 29 novembre 2026 montre que, sur les cercles de lampes, la technique de la paire indiscernable n’a de prise qu’au premier niveau : le cercle joue le rôle d’un ordre. Ce cycle porte la même technique sur des objets **sans ordre** : les systèmes de parités posés sur un graphe. Il demande à quel niveau du raffinement de Weisfeiler et Leman (k-WL) on sépare un système sans solution de son jumeau qui en a une, comment ce niveau dépend du graphe, et ce que cela exclut exactement.

## Modèle et conventions

- **Système de parités.** G est un graphe fini connexe, c une charge sur ses sommets, à valeurs 0 ou 1. Le système P(G, c) a une inconnue x_e par arête et, pour chaque sommet v, l’équation « la somme des x_e sur les arêtes touchant v vaut c(v) modulo 2 ». Fait élémentaire : P(G, c) a une solution si et seulement si la somme des charges est paire.
- **Jumeaux.** P(G, 0), qui a une solution, et P(G, 1_v), où un seul sommet v porte la charge 1, qui n’en a pas.
- **Structure sans ordre.** Une instance est donnée comme une structure relationnelle finie : des éléments et des relations, sans numérotation. Deux instances isomorphes sont la même entrée.
- **Trois codages, à traiter séparément.**
  - *A, charges lisibles* : un élément par inconnue, un élément par équation, coloré par son second membre.
  - *B, charges cachées* : deux éléments par inconnue (ses deux valeurs, sans étiquette qui dise laquelle est 0) ; pour chaque sommet v, un élément par affectation locale admise des arêtes touchant v, relié aux éléments-valeurs qu’elle emploie. Une solution est un choix cohérent d’un élément-valeur par arête et d’une affectation locale par sommet.
  - *C, clauses* : pour G de degré au plus 3, chaque équation est écrite en clauses de largeur au plus 3 ; un élément par inconnue, un par clause, incidence signée.
- **k-WL.** 1-WL colore les éléments, 2-WL les couples, 3-WL les triplets. Convention du cycle : k-WL correspond à la logique à comptage à k + 1 variables. Deux structures sont confondues par k-WL si elles ont les mêmes histogrammes de couleurs à tous les tours. Tout énoncé de la littérature doit être ramené à cette convention, en disant laquelle la source emploie.
- **Graphes à traiter.** L’anneau à m sommets ; la grille carrée L × L ; le tore L × L ; au choix de l’explorateur, un graphe cubique.

## Résultats attendus

- **R1 · Antériorité.** Le théorème connu le plus général qui donne, pour le codage B ou un codage équivalent, le plus petit k séparant les jumeaux en fonction de G. Source, hypothèses une par une, traduction dans le modèle ci-dessus, puis la déduction ou la première étape qui manque.
- **R2 · Énoncé pour le carnet.** Un énoncé précis du type : « sur la grille (ou le tore) L × L, codage B, k-WL confond les jumeaux pour tout k < f(L), et les sépare pour k ≥ g(L) », avec sa preuve ou sa déduction d’un théorème cité.
- **R3 · Codages.** Pour A et C : le niveau qui sépare les jumeaux, et pourquoi. Dire ce qui, dans un codage, rend la charge lisible.
- **R4 · Portée.** La classe de procédés exclue par R2 (logique du point fixe avec comptage, ou autre), et ce qu’elle n’exclut pas : l’élimination de Gauss décide ces systèmes en temps polynomial. Le résultat sépare-t-il une classe de procédés de P, ou dit-il quelque chose de NP ?
- **R5 · Retour aux cercles.** Si l’on ajoute au codage B un cercle passant par toutes les inconnues (un ordre circulaire fourni), les jumeaux restent-ils confondus à un niveau k ≥ 2 ? Lien avec la reconnaissance sur les cercles.
- **R6 · Expérience.** Un programme exécutable, bibliothèque standard, qui construit les codages, calcule 1-WL, 2-WL et si possible 3-WL sur de petits graphes, et rend le premier niveau séparant les jumeaux. Il doit redonner le fait élémentaire sur les solutions par énumération.

## Exemples limites à traiter

- L’arbre : les jumeaux y sont-ils séparés dès 1-WL dans le codage B ?
- L’anneau : niveau exact.
- La grille 2 × 2, qui est un anneau à quatre sommets.
- Un graphe non connexe : la condition de solution porte sur chaque composante.
- Deux charges unité sur deux sommets : le système a une solution ; la structure du codage B est-elle isomorphe à celle de la charge nulle ?

## Hors périmètre

Toute conclusion sur P contre NP. Les systèmes de parités sont décidables en temps polynomial : un résultat d’indiscernabilité borne une classe de procédés, pas la difficulté du problème.

## Réussite

Niveau 3 visé : un énoncé déduit d’un théorème publié ou démontré, critiqué et audité, avec une expérience exécutable. Si le théorème publié donne tout, le cycle le dit et se limite à la traduction, au contrôle des hypothèses et à l’expérience.
