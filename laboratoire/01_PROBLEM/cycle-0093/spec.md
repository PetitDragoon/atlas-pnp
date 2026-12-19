# CYC-0093 · Horaires libres : le plancher du comptage par interpolation tient-il quand les étiquettes ne sont pas toutes peuplées ?

## Question

Avec les objets définis plus bas :

1. **Borne par les distances.** Pour un ensemble fini X d’étiquettes quelconque, donner une borne inférieure explicite de c_X(R) qui ne dépende que de R et des distances dist(a, d) des étiquettes (a, d) de X.
2. **Borne par le nombre d’horaires.** Donner une borne inférieure de c_X(R) qui ne dépende que du rapport R/Q, du nombre N(X) d’horaires distincts et du nombre d’étiquettes éloignées de X. Dire en particulier jusqu’à quelle valeur de R/Q, en fonction de N(X), c_X(R) reste au moins une fraction constante du nombre d’étiquettes éloignées. Dire ce qu’on sait au-delà de cette valeur.
3. **Plancher du schéma.** Dans le modèle de coût à horaires libres ci-dessous, donner une famille de formules et une borne inférieure du plus petit exposant E*_libre accessible sur cette famille. La comparer à l’ordre n·(log log n)²/√log n, acquis quand toutes les étiquettes sont peuplées.
4. **Reste.** Dire ce qui reste ouvert au même critère, et l’ingrédient qui manque.

Les questions 2 et 3 peuvent recevoir une réponse partielle, énoncée comme telle.

## Objets et conventions

**Horaires, étiquettes, distances**

- r ≥ 2, Q ≥ 1, 1 ≤ R ≤ Q sont des entiers. [r] = {1, …, r}.
- Un **horaire** est un mot de [r]^Q. dist(x, y) est la distance de Hamming : le nombre de positions t ∈ {1, …, Q} où x(t) ≠ y(t).
- Une **étiquette** est un couple u = (a_u, d_u) de deux horaires.
- X désigne un ensemble fini d’étiquettes, c’est-à-dire une partie de [r]^Q × [r]^Q. **N(X)** est le nombre d’horaires distincts qui apparaissent comme première ou comme seconde composante d’une étiquette de X.
- Pour un réel s ∈ ]0, 1], une étiquette (a, d) est **éloignée au seuil s** si dist(a, d) ≥ s·Q.

**Matrices admissibles et rang**

- Une matrice M à coefficients rationnels, indexée par X × X, est **admissible** pour R si M[u, w] ≠ 0 entraîne dist(d_u, a_w) ≤ R − 1. La condition vaut aussi pour u = w : le coefficient diagonal M[u, u] ne peut être non nul que si dist(d_u, a_u) ≤ R − 1.
- **c_X(R)** est le plus petit rang de I_X − M quand M parcourt les matrices admissibles, I_X étant l’identité indexée par X.
- Le rang est pris sur les rationnels. Une réponse peut traiter un autre corps ; elle dit alors si le résultat en dépend.

## Ce qui est acquis

Ces faits viennent du cycle CYC-0089 (démonstration version 2, audit accepté avec réserves, niveau 3). Ils peuvent être employés sans être redémontrés.

- **Ensemble sans cycle.** Sur X, on trace un arc u → w, pour u ≠ w, quand dist(d_u, a_w) ≤ R − 1. Soit U ⊂ X tel que dist(a_u, d_u) ≥ R pour tout u de U, et tel que le graphe orienté induit sur U n’ait aucun cycle orienté. Alors rang(I_X − M) ≥ |U| pour toute M admissible, sur tout corps. Donc c_X(R) ≥ |U|.
- **Potentiel.** Soit φ une fonction des horaires dans les entiers telle que |φ(x) − φ(y)| ≤ dist(x, y) pour tous x, y. Alors U = { u ∈ X : φ(d_u) − φ(a_u) ≥ R } vérifie les deux hypothèses ci-dessus. Donc c_X(R) ≥ #{ u ∈ X : φ(d_u) − φ(a_u) ≥ R }.
- **Toutes les étiquettes.** Pour X = [r]^Q × [r]^Q, de cardinal D = r^{2Q} : c_X(R) ≥ D·P[Y − Y′ ≥ R], où Y et Y′ sont indépendantes de loi binomiale de paramètres Q et ⌊r/2⌋/r ; et ln(D/c_X(R)) est d’ordre R²/Q dès que √Q ≤ R ≤ Q.
- **Plancher quand toutes les étiquettes sont peuplées.** Dans le modèle de coût ci-dessous, avec en plus X = [r]^Q × [r]^Q et les contraintes 12·D² ≤ M et 2·Q·r² ≤ n, le plus petit exposant est d’ordre n·(log log n)²/√log n : au moins n·(log₂ log₂ n)²/(4·√(log₂ n)) pour n ≥ 2^{2^{27}}, au plus 4·n·(log₂ log₂ n)²/√(log₂ n) pour n ≥ 2^{2^{16}}. La contrainte 12·D² ≤ M y impose 4·Q·log₂ r < log₂ n.
- **Produits.** Pour X = K × K avec K ⊂ [r]^Q : si deux mots distincts de K sont toujours à distance ≥ R, alors c_X(R) = |K|·(|K| − 1)/2. Si K est équilibré (chaque lettre occupe chaque position dans au plus 2|K|/r mots), r ≥ 3 et R ≤ ½·√(Q·(1 − 2/r)), alors c_X(R) ≥ (1 − 2/r)·|K|²/(16·Q). Rien n’est acquis pour K équilibré et R plus grand, sauf des exemples isolés où c_X(R) = 0 parce que tous les mots de K sont à distance < R.

## Modèle de coût à horaires libres pour la question 3

Le modèle reprend le schéma de comptage du manuscrit d’OpenAI « The Exponential Time Hypothesis is False », révision du 25 octobre 2026, section 2.7 (étapes 1 à 4) et proposition « Common counting routine », lus dans le TeX public par la direction les 7 et 8 décembre 2026. Il retire l’exigence que toutes les étiquettes soient portées. Il est une hypothèse du cycle : on ne demande pas de le justifier, seulement de l’employer tel quel.

- **Données.** Une formule F où chaque clause a au plus trois littéraux et chaque variable au plus trois occurrences. n est le nombre de variables, M le nombre d’occurrences (couples (e, v) où la variable v figure dans la clause e), avec n ≤ M ≤ 3n.
- **Choix libres.** Des entiers r ≥ 2, Q ≥ 1, 1 ≤ R ≤ Q ; un horaire a_v ∈ [r]^Q pour chaque variable v ; un horaire d_e ∈ [r]^Q pour chaque clause e ; une matrice M₀ admissible pour R, indexée par l’ensemble X ci-dessous.
- **Contrainte d’équilibre.** Pour chaque position t et chaque lettre g, au plus 2n/r variables v vérifient a_v(t) = g. Aucune contrainte ne porte sur les horaires des clauses. Les contraintes 12·D² ≤ M et 2·Q·r² ≤ n du manuscrit ne sont pas exigées.
- **Étiquettes portées.** L’occurrence (e, v) porte l’étiquette (a_v, d_e). X est l’ensemble des étiquettes portées par au moins une occurrence, et h est le plus grand nombre d’occurrences portant une même étiquette. Donc |X| ≤ M ≤ h·|X|, et N(X) ≤ n + M.
- **Coût.** Avec c = rang(I_X − M₀) et L = r·h·c lignes de mesure, le nombre de vecteurs examinés est

  2·Q·r · C_q · (2·|X| + 1)^{L} · 2^{2n/r},

  où q = ⌊3nR/Q⌋ et C_q = Σ_{s=0}^{min(q, n)} 2^s·C(n, s).
- **Exposant.** E_libre(F ; r, Q, R, horaires, M₀) est le logarithme en base 2 de ce coût, et **E*_libre(F)** son minimum sur les choix libres qui respectent la contrainte d’équilibre.

## Résultats attendus

- **R1 · Antériorité.** Un résultat publié qui donne ou encadre c_X(R) pour un ensemble X qui n’est pas tout [r]^Q × [r]^Q, ou qui minore un rang « identité moins M » à support prescrit par une distance sur un ensemble de points quelconque, ou une limite du schéma de comptage sans étiquettes toutes peuplées. Donner la source exacte, ses hypothèses et leur traduction dans ce modèle. Sinon, les références examinées et pourquoi elles ne s’appliquent pas.
- **R2 · Énoncés.**
  - (a) Question 1, démontrée avec constantes explicites.
  - (b) Question 2 : un énoncé démontré. Un théorème publié peut être cité sans être redémontré, à condition de donner sa source exacte, son énoncé tel que publié, et la vérification de chacune de ses hypothèses dans ce modèle. Ses constantes peuvent rester non chiffrées, si on le dit.
  - (c) Question 3 : la famille de formules, la propriété employée, et la borne sur E*_libre, avec ce qui dépend d’un théorème cité.
  - (d) Question 4.
- **R3 · Expérience.** Un programme exécutable, en Python avec la bibliothèque standard, qui contrôle par énumération exacte, sur de petits cas, toute identité finie sur laquelle repose R2, et qui calcule les bornes de (a) sur une grille. Distinguer ce qui est calculé de ce qui est extrapolé.
- **R4 · Portée.** Ce que le résultat change pour l’exposant du schéma, et ce qu’il ne dit pas des schémas qui sortent du modèle.

## Exemples limites à traiter

- X = [r]^Q × [r]^Q : retrouver l’ordre acquis.
- X = K × K où K est un cube binaire recopié : K est l’image de {1, 2}^k par la répétition de chaque lettre Q/k fois (Q multiple de k). Il y a 2^k horaires pour Q positions.
- X = K × K où deux mots distincts de K sont toujours à distance ≥ R.
- Toutes les clauses ont le même horaire.
- Une formule dont les clauses n’ont aucune variable commune : dire ce que vaut E*_libre, et pourquoi un plancher ne peut pas valoir pour toute formule.
- r = 2.
- R/Q proche de 0, puis R/Q constant.

## Hors périmètre

Toute conclusion sur P contre NP, sur l’hypothèse du temps exponentiel elle-même, ou sur les algorithmes qui ne suivent pas le modèle de coût ci-dessus. Le résultat visé porte sur un rang à support prescrit et sur l’exposant d’un schéma déclaré.

## Réussite

Niveau 3 visé : des énoncés démontrés, critiqués et audités, et une expérience exécutable qui contrôle les cas finis. Si une partie repose sur un théorème publié cité, le rapport le dit et l’audit en vérifie l’énoncé sur la source. Si seul un résultat partiel est obtenu, le cycle donne :

- l’énoncé démontré ;
- ce qui reste ouvert au même critère ;
- l’ingrédient qui manque.
