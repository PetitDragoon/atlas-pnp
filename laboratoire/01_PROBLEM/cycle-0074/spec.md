# CYC-0074 · Compter sur le cercle quand les clauses ne se croisent pas : polynomial ou #P-complet ?

## Question

CYC-0073 a montré que compter les mots du cercle à supports disjoints est #P-complet pour un câblage quelconque, et polynomial quand la largeur arborescente de l’incidence est bornée. Il a laissé ouvert le cas où le graphe d’incidence est planaire. Ce cycle demande : sous la promesse planaire, le comptage reste-t-il #P-complet, ou devient-il polynomial ? Et où passe alors la frontière entre câblages faciles et difficiles ?

## Modèle et conventions

- **Cercle.** n ≥ 5 positions étiquetées de 0 à n − 1, un bit par position. Chaque fenêtre de trois positions consécutives, indices modulo n, doit contenir les deux valeurs (« pas tous égaux »).
- **Clauses.** t disjonctions de trois littéraux signés sur trois positions distinctes. Les supports sont deux à deux disjoints.
- **Comptage.** Entrée : n en unaire et les t clauses. Sortie : le nombre de mots qui satisfont fenêtres et clauses.
- **Promesse (A), deux pages.** Les positions sont placées sur un cercle du plan. Chaque clause est dessinée comme un triangle, soit à l’intérieur soit à l’extérieur du cercle. Deux clauses du même côté ne se croisent pas.
- **Promesse (B), incidence planaire stricte.** Le graphe biparti positions–contraintes, fenêtres comprises, est planaire. Acquis de CYC-0073 (critique, redémontré par l’audit) : (B) équivaut à « n pair ; chaque clause n’utilise que des positions d’une même parité ; les clauses de positions paires ne se croisent pas entre elles, celles de positions impaires non plus ». Toute instance de (B) est une instance de (A).
- **Une page.** Toutes les clauses du même côté sans croisement : largeur arborescente bornée, comptage polynomial (CYC-0073).
- **Matrice de transfert.** U, de taille 4, indexée par les couples de bits consécutifs, autorise ab → bc quand a, b, c ne sont pas tous égaux. Polynôme caractéristique (X² − X − 1)(X² + X + 1), quatre racines distinctes non nulles.
- **Classes.** #P, #P-complétude sous réductions de Turing polynomiales. #3-SAT planaire : compter les modèles d’une 3-CNF dont le graphe d’incidence variables–clauses est planaire.

## Résultats attendus

- **R1 · Théorème.** Le statut exact du comptage sous (B), puis sous (A) : #P-complet ou polynomial, avec l’encodage et le type de réduction ; ou un obstacle précis.
- **R2 · Problème source.** Si la réponse est la dureté : de quel problème de comptage planaire part-on, quelle source l’établit, et comment passe-t-on d’une 3-CNF planaire à une forme « à deux faces » où les variables sont rangées le long d’une courbe fermée et où chaque clause est d’un seul côté ? Ce passage conserve-t-il le nombre de modèles ? Combien de variables ajoute-t-il ?
- **R3 · Points à vérifier un par un.** (a) La parité de chaque groupe de copies et de n. (b) L’absence de croisement à tout écart utilisé, y compris pour les clauses qui forcent des bits. (c) Ce que vaut l’écart formel zéro quand certains pas restent réels, et pourquoi la valeur obtenue est le compte de la formule source. (d) Les clauses dont deux littéraux lisent la même variable. (e) L’ordre des copies d’une variable le long du cercle par rapport au dessin planaire de la formule. (f) Le nombre de produits de racines, l’inversibilité du système d’interpolation, la taille de l’arithmétique. (g) Le caractère polynomial du nombre d’appels et de la taille des cercles construits.
- **R4 · Frontière.** Entre « une page » (polynomial) et « deux pages » : un paramètre qui sépare, par exemple le nombre de clauses du second côté, avec théorème, obstacle ou question ouverte précise.
- **R5 · Cohérence.** Avec CYC-0073 (réduction non planaire) et CYC-0037 (trouver un mot reste polynomial).
- **R6 · Sens de chaque maillon.** « Suffit » ou « nécessaire seulement », et l’hypothèse consommée.

## Exemples limites à traiter

- t = 0, n pair et n impair.
- Une variable lue d’un seul côté ; une variable lue des deux côtés.
- Une clause dont les trois positions sont dans un même groupe de copies.
- Une formule source insatisfaisable : la valeur à l’écart formel zéro doit être nulle alors que tout cercle réel a des mots.
- Le plus petit écart réel compatible avec (B).

## Hors périmètre

Toute conclusion sur P contre NP. La dureté d’un comptage ne dit rien de la décision, qui reste ici polynomiale.

## Réussite

Niveau 3 visé : théorème démontré, critiqué et audité, avec une expérience exécutable qui construit des cercles respectant (B), contrôle la promesse par un test indépendant de la construction et retrouve par interpolation le nombre de modèles de petites formules. Nouveauté attendue : modeste, un résultat de frontière pour une famille précise.
