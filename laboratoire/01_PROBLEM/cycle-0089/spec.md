# CYC-0089 · Quel est le plus petit rang de I − M quand M est portée par les paires d’horaires proches, et quel plancher en découle pour l’exposant du comptage par interpolation ?

## Question

Avec les objets définis plus bas :

1. **Encadrement.** Pour r ≥ 2, Q ≥ 1 et 1 ≤ R ≤ Q, encadrer le nombre c(r, Q, R), plus petit rang de I − M sur les matrices admissibles M. Donner une borne inférieure et une borne supérieure explicites, et dire comment log(D/c) dépend de R²/Q. En particulier : peut-on avoir c ≤ εD avec R nettement plus petit que √Q ?
2. **Plancher du schéma.** Dans le modèle de coût ci-dessous, donner l’ordre du plus petit exposant E*(n) accessible quand on choisit librement r, Q, R et la matrice admissible M₀, sous les contraintes du modèle.
3. **Étiquettes partielles.** Dire ce qui subsiste de la réponse à la question 1 quand les étiquettes employées forment seulement un sous-ensemble X = K × K, où K est un ensemble de mots équilibré en chaque position. Cette troisième question peut rester ouverte ; on attend au moins un énoncé partiel, un exemple ou un contre-exemple.

## Objets et conventions

**Horaires et étiquettes**

- r ≥ 2, Q ≥ 1, 1 ≤ R ≤ Q sont des entiers. [r] = {1, …, r}, [Q] = {1, …, Q}.
- Un **horaire** est un mot de [r]^Q.
- Une **étiquette** est un couple u = (a_u, d_u) de deux horaires. B = [r]^Q × [r]^Q est l’ensemble des étiquettes, et D = |B| = r^{2Q}.
- Pour deux étiquettes u et w, **E(u, w)** = { t ∈ [Q] : a_w(t) ≠ d_u(t) }. C’est l’ensemble des positions où le premier horaire de w diffère du second horaire de u. La définition n’est pas symétrique, et E(u, u) peut être non vide.

**Matrices admissibles et rang**

- Une matrice M à coefficients rationnels, indexée par B × B, est **admissible** pour R si M[u, w] ≠ 0 entraîne |E(u, w)| ≤ R − 1.
- **c(r, Q, R)** est le plus petit rang de I − M quand M parcourt les matrices admissibles, I étant l’identité indexée par B.
- Pour une partie X de B, **c_X(R)** est le plus petit rang de I_X − M quand M parcourt les matrices indexées par X × X et admissibles.
- Le rang est pris sur les rationnels. Une réponse peut traiter un autre corps ; elle dit alors si le résultat en dépend.

**Ensemble de mots équilibré.** K ⊂ [r]^Q est équilibré si, pour chaque position t et chaque lettre g, au plus 2|K|/r mots de K ont la lettre g en position t.

## Ce qui est acquis

Ces faits viennent du manuscrit d’OpenAI « The Exponential Time Hypothesis is False », révision du 25 octobre 2026, section 2.7, lu dans son TeX public par la direction le 7 décembre 2026.

- **Une matrice admissible connue.** Soit Π_s la matrice de permutation qui échange, dans chaque étiquette, les deux lettres de la position s. Les Π_s commutent et sont des involutions. On pose V₀ = Π₁ ⋯ Π_Q et W₀ = ½ Σ_s (I − Π_s). Pour tout polynôme f de degré au plus R − 1, la matrice M₀ = V₀ f(W₀) est admissible.
- **Son rang.** Les valeurs propres de W₀ sont les entiers j de 0 à Q, avec la multiplicité C(Q, j)·(r(r−1)/2)^j·(r(r+1)/2)^{Q−j}. Si f(j) = (−1)^j sur un intervalle 𝓘 de R entiers consécutifs, alors I − M₀ s’annule sur les espaces propres de W₀ dont la valeur propre est dans 𝓘. Donc

  c(r, Q, R) ≤ D · Pr[W ∉ 𝓘], où W suit la loi binomiale de paramètres Q et p = (r − 1)/(2r).
- **La borne du manuscrit.** Si R ≥ 32 et 6R ≤ Q, avec 𝓘 centré sur Qp, alors c(r, Q, R) ≤ 2D·exp(−R²/(8Q)).

Aucune borne inférieure sur c(r, Q, R) n’est connue de la direction à l’ouverture.

## Modèle de coût pour la question 2

Le modèle reprend le schéma de comptage du manuscrit (sections 2.6 et 2.7 ; proposition « Common counting routine »). Il est une hypothèse du cycle : on ne demande pas de le justifier, seulement de l’employer tel quel.

- **Données.** n variables et M occurrences, avec n ≤ M ≤ 3n.
- **Choix libres.** Des entiers r ≥ 2, Q ≥ 1, 1 ≤ R ≤ Q, et une matrice M₀ admissible pour R, de rang résiduel c = rang(I − M₀).
- **Contraintes.** 12·D² ≤ M et 2·Q·r² ≤ n, avec D = r^{2Q}. Sous ces contraintes, chaque étiquette de B est portée par h occurrences au plus, avec M/D ≤ h ≤ 2M/D.
- **Coût.** Le nombre de vecteurs examinés est, à un facteur polynomial près,

  C_q · (2D + 1)^{L} · 2^{2n/r},

  où q = ⌊3nR/Q⌋, C_q = Σ_{s=0}^{min(q, n)} 2^s·C(n, s), et L = r·h·c est le nombre de lignes de mesure. Le manuscrit borne L par 2τn et écrit le logarithme du coût sous la forme O(n·[(R/Q)·log(2Q/R) + τ·log(2D + 1) + 1/r]).
- **Exposant.** E(n ; r, Q, R, M₀) est le logarithme en base 2 de ce coût, et **E*(n)** son minimum sur les choix libres qui respectent les contraintes.
- **Référence.** Avec r ≈ √log n/(log log n)², Q ≈ log n/log log n, R ≈ √log n et la matrice M₀ ci-dessus, le manuscrit obtient E(n) = O(n·(log log n)²/√log n).

## Résultats attendus

- **R1 · Antériorité.** Un résultat publié qui donne ou encadre c(r, Q, R), ou le plus petit rang d’une matrice « identité moins M » à support prescrit sur un objet voisin, ou une limite du schéma de comptage. Donner la source exacte, ses hypothèses et leur traduction dans ce modèle. Sinon, les références examinées et pourquoi elles ne s’appliquent pas.
- **R2 · Énoncés.** Au moins les deux premiers points, démontrés avec constantes explicites :
  - (a) une borne inférieure sur c(r, Q, R), valable pour une plage explicite de (r, Q, R), et sa comparaison à la borne supérieure acquise ;
  - (b) l’ordre de E*(n), ou un encadrement de E*(n) entre deux fonctions explicites de n ;
  - (c) pour les étiquettes partielles : une borne sur c_{K×K}(R) pour K équilibré, ou une famille K qui montre que la borne de (a) ne s’y transporte pas, ou l’obligation précise qui reste ouverte.

  Un résultat partiel est recevable s’il est énoncé comme tel, par exemple pour r pair seulement.
- **R3 · Expérience.** Un programme exécutable, en Python avec la bibliothèque standard, qui :
  - calcule exactement, pour une grille de (r, Q, R), la borne supérieure acquise et toute borne inférieure démontrée ;
  - contrôle par énumération, sur les plus petits cas, toute identité finie sur laquelle repose R2 ;
  - calcule exactement c(r, Q, R) sur au moins un cas non trivial si c’est faisable, en disant comment l’optimalité est certifiée.

  Distinguer ce qui est calculé de ce qui est extrapolé.
- **R4 · Portée.** Ce que le résultat change pour l’exposant du schéma, et ce qu’il ne dit pas des schémas qui sortent du modèle.

## Exemples limites à traiter

- R = 1 : M[u, w] ≠ 0 seulement si a_w = d_u.
- R = Q : seules les paires en désaccord à toutes les positions sont interdites.
- Les étiquettes u pour lesquelles |E(u, u)| ≤ R − 1 : le coefficient diagonal de M y est libre.
- r = 2, puis r impair.
- R de l’ordre de √Q, au-dessous et au-dessus.

## Hors périmètre

Toute conclusion sur P contre NP, sur l’hypothèse du temps exponentiel elle-même, ou sur les algorithmes qui ne suivent pas le modèle de coût ci-dessus. Le résultat visé porte sur un rang à support prescrit et sur l’exposant d’un schéma déclaré.

## Réussite

Niveau 3 visé : un énoncé démontré avec ses constantes, critiqué et audité, et une expérience exécutable qui contrôle les cas finis. Si seul un résultat partiel est obtenu, le cycle donne :

- l’énoncé démontré ;
- ce qui reste ouvert au même critère ;
- l’ingrédient qui manque.
