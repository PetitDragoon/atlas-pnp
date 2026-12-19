# CYC-0073 · Compter sur le cercle à supports disjoints : polynomial ou #P-complet ?

## Question

CYC-0037 a montré qu’on trouve toujours un modèle par couplage, et qu’on compte les modèles en temps polynomial pour trois dispositions des clauses. La fiche laisse ouvert le comptage pour tout câblage disjoint. CYC-0072 a rangé cette question dans son résidu. La recherche d’antériorité déposée en littérature propose une réponse négative : le comptage serait #P-complet, par une réduction avec interpolation qu’aucune source trouvée ne publie pour ce cercle. Ce cycle demande : cette réduction est-elle correcte, et où passe la frontière entre les câblages faciles et les câblages difficiles ?

## Modèle et conventions

- **Cercle.** n ≥ 5 positions étiquetées portant chacune un bit. Chaque fenêtre de trois positions consécutives, indices pris modulo n, doit contenir les deux valeurs (« pas tous égaux »).
- **Clauses.** t disjonctions de trois littéraux signés sur trois positions distinctes. Les supports des clauses sont deux à deux disjoints.
- **Problème de comptage.** Entrée : n et les t clauses. Sortie : le nombre de mots de n bits qui satisfont toutes les fenêtres et toutes les clauses. Taille de l’entrée : n + t.
- **Classes.** #P et la #P-complétude sous réductions de Turing polynomiales. #3-SAT : compter les modèles d’une 3-CNF.
- **Matrice de transfert.** U, de taille 4, indexée par les couples de bits consécutifs, autorise ab → bc quand a, b, c ne sont pas tous égaux. Contrôle exécuté par la direction : son polynôme caractéristique est (X² − X − 1)(X² + X + 1), ses quatre racines sont distinctes et non nulles, et trace(Uⁿ) donne 10, 20, 28, 78, 122 mots pour n = 5, 6, 7, 9, 10, comme l’énumération.

## Résultats attendus

- **R1 · Théorème.** Énoncé exact de la #P-complétude, avec l’encodage des instances et le type de réduction ; ou sa réfutation.
- **R2 · Réduction.** Depuis #3-SAT : disposition des variables et des bits forcés sur le cercle, remplacement de chaque occurrence par une position propre, écart ℓ entre copies d’une même variable, expression Z(ℓ) = Σ c_μ μ^ℓ, nombre de produits distincts, interpolation de Z(0). Chaque étape avec sa justification.
- **R3 · Points à vérifier un par un.** Les supports sont-ils disjoints et les positions distinctes pour tout ℓ ≥ 1 ? Que vaut exactement « l’écart zéro » et pourquoi Z(0) est-il le compte de la 3-CNF ? Les bits forcés le sont-ils par des clauses admissibles ? Les fenêtres aux jonctions entre groupes sont-elles satisfaites ? Les produits de racines sont-ils en nombre polynomial et le système d’interpolation inversible ? L’arithmétique reste-t-elle de taille polynomiale ?
- **R4 · Cohérence avec le carnet.** Pourquoi les trois dispositions de CYC-0037 restent polynomiales, et pourquoi trouver un modèle reste facile.
- **R5 · Frontière.** Un paramètre du câblage qui sépare le facile du difficile : largeur arborescente du graphe d’incidence, planarité, nombre de croisements. Pour chaque proposition : théorème, obstacle, ou question ouverte précise.
- **R6 · Sens de chaque maillon.** « Suffit » ou « nécessaire seulement », et l’hypothèse consommée.

## Exemples limites à traiter

- t = 0 : le compte est trace(Uⁿ).
- Une clause dont deux littéraux portent sur des copies d’une même variable.
- Une variable à une seule occurrence ; n impair ; ℓ = 1.
- Une 3-CNF insatisfaisable : Z(0) doit valoir zéro alors que chaque Z(ℓ), ℓ ≥ 1, est strictement positif d’après CYC-0037.

## Hors périmètre

Toute conclusion sur P contre NP. La #P-complétude d’un comptage ne dit rien de la décision, qui reste ici polynomiale.

## Réussite

Niveau 3 visé : théorème démontré, critiqué et audité, avec une expérience exécutable qui applique la réduction à de petites 3-CNF et retrouve leur nombre de modèles par interpolation. Nouveauté attendue : modeste, un résultat de dureté pour une famille précise ; à situer par rapport aux théorèmes de comptage connus.
