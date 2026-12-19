# CYC-0078 · PCSP(R, NAE₄) avec R = {0001, 0010, 0100, 1000, 0011} : polynomial ou NP-dur ?

## Question

Le couple à promesse booléen (R, NAE₄) n’a pas de classement publié retrouvé : ni algorithme polynomial, ni preuve de NP-dureté. Ce cycle cherche l’un ou l’autre. S’il n’obtient ni l’un ni l’autre, il doit rendre un lemme nouveau ou un contre-exemple, et la première implication qui manque.

## Modèle et conventions

- **Relations.** R = {0001, 0010, 0100, 1000, 0011} ⊆ {0,1}⁴. NAE₄ = {0,1}⁴ privé de 0000 et 1111. Les quatre positions sont ordonnées. Aucune négation de variable, aucune constante.
- **Instance.** Un ensemble fini V de variables et une liste de contraintes, chacune un quadruplet ordonné (v₁, v₂, v₃, v₄) de V⁴. **Convention fixée pour tout le cycle : une variable peut être répétée dans une contrainte** (modèle standard des homomorphismes de structures relationnelles, celui que gouvernent les polymorphismes). Toute réduction doit produire des instances de cette forme et dire si elle utilise des répétitions.
- **Décision à promesse.** OUI : il existe σ : V → {0,1} tel que (σ(v₁), σ(v₂), σ(v₃), σ(v₄)) ∈ R pour toute contrainte. NON : pour tout σ, au moins une contrainte reçoit 0000 ou 1111. Un algorithme doit accepter tout OUI et rejeter tout NON ; il est libre sur le reste. Une réduction doit envoyer OUI sur OUI et NON sur NON.
- **Polymorphismes.** f : {0,1}ⁿ → {0,1} est un polymorphisme si, pour toute matrice n × 4 dont les lignes sont des mots de R, les quatre colonnes ne reçoivent pas toutes la même valeur. Forme équivalente : en identifiant un point à l’ensemble de ses coordonnées égales à 1, aucun quadruplet (S₁, S₂, S₃, S₄) tel que S₁, S₂ et S₃ ∪ S₄ soient deux à deux disjoints et de réunion {1, …, n} n’est monochrome pour f. S₃ et S₄ peuvent se recouper ; chaque Sᵢ peut être vide.
- **Faits élémentaires, vérifiés par la direction.** Les polymorphismes sont clos par négation de la sortie ; f(0…0) ≠ f(1…1) ; on appelle normalisé un polymorphisme tel que f(0…0) = 0. Les projections et le OU de deux variables sont des polymorphismes ; le OU de trois variables, le ET de deux variables et la majorité de trois variables n’en sont pas.

## Résultats attendus

- **R1 · Statut.** Un algorithme polynomial correct sur les deux côtés de la promesse, ou une preuve de NP-dureté, ou un état partiel précis.
- **R2 · Propriété uniforme.** Un énoncé précis, portant sur un nombre borné d’arguments, vrai pour tous les polymorphismes du couple, assez précis pour qu’un contre-exemple le fasse tomber ; avec sa preuve à toute arité, ou le contre-exemple.
- **R3 · Critère.** Si la voie est la dureté : le critère publié invoqué, ses hypothèses une par une, la vérification de chacune sur le minion entier (y compris les polymorphismes non normalisés), et le sens de la réduction sur les deux côtés de la promesse.
- **R4 · Voie algorithmique.** Une exploration indépendante de la voie de dureté : relaxation, élimination, structure des instances ; ce qui marche, ce qui échoue et pourquoi.
- **R5 · Transfert.** Ce que le résultat entraîne pour les couples (R′, NAE₄) avec R ⊆ R′ ⊆ NAE₄, et pour les couples obtenus par permutation des positions ou complément de tous les bits.
- **R6 · Sens de chaque maillon.** « Suffit » ou « nécessaire seulement », et l’hypothèse consommée.

## Exemples limites à traiter

- La contrainte (x, x, y, z) : elle force x = 0 du côté R.
- Les polymorphismes d ∨ (c ∧ g(x₁, …, x_r)) pour g quelconque, en particulier g = parité.
- h(a, b, c, t) = [a + b + c > t] ; « au moins deux parmi cinq » ; la négation d’une projection.
- Une instance sans solution pour R mais satisfaisable pour NAE₄ : aucun comportement n’est exigé.

## Hors périmètre

Toute conclusion sur P contre NP. Un résultat sur ce couple est un résultat de classification d’un problème à promesse précis.

## Réussite

Niveau 3 visé : théorème ou lemme démontré, critiqué et audité, avec une expérience exécutable par énumération exhaustive des polymorphismes aux petites arités. Un résultat de dureté serait un résultat prometteur : il demanderait une relecture séparée et un lecteur extérieur avant toute annonce de nouveauté.
