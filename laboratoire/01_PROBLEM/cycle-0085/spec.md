# CYC-0085 · Le profil des coefficients de degrés deux et trois d'une fonction tirée dans Eₘ est-il proche de l'uniforme ?

## Question

Pour tout couple fixé de réels c ≥ 1 et β ∈ (0, 1), et en particulier pour (c, β) = (1, 1/4), avec le modèle ci-dessous, décider le comportement, quand n tend vers l'infini, de la distance en variation totale

  Δₙ = TV(ν_π, U_π)

entre la loi ν_π du profil π(F) des coefficients de degrés deux et trois d'une fonction F tirée uniformément dans Eₘ, et la loi uniforme U_π de ce profil. Donner une borne explicite en fonction de n, c et β.

À défaut d'une décision sur Δₙ, décider les deux quantités plus faibles r_Q et r_K définies plus bas : soit montrer que r_Q + r_K reste sous 7/4 − ε à toutes les longueurs d'une queue, soit montrer que r_Q + r_K dépasse 7/4 à des longueurs arbitrairement grandes (en particulier si r_Q et r_K tendent vers 1).

## Modèle et conventions (ceux de CYC-0011)

- n ≥ 2 entier, N = 2ⁿ, [n] = {1, …, n}.
- **Eⱼ** contient une fois chaque fonction distincte F : {0,1}ⁿ → {0,1} calculable par un DAG d'au plus j portes de la base B₂ (les seize fonctions binaires). Les sources constantes 0 et 1 et la sortie directement sur un fil sont gratuites. Profondeur et partage sont libres.
- **Paramètres.** a = ⌊2^(βn)/(cn)⌋, m = a − n − 1, p = binom(n, 2), t = binom(n, 3), d = 2p + 3t. Pour c, β fixés, m/n³ tend vers l'infini.
- **Coefficients.** Toute F s'écrit de façon unique F(x) = ⊕_S a_S(F) ∏_{i∈S} x_i (forme normale algébrique sur le corps à deux éléments), avec a_S(F) = ⊕_{T⊆S} F(1_T), où 1_T est l'indicatrice de T. Le profil est π(F) = (a_S(F))_{|S|∈{2,3}}, vecteur de p + t bits. On note u_{ij} = a_{{i,j}} et t_{iℓs} = a_{{i,ℓ,s}}.
- **Lois.** ν est la loi de F uniforme sur Eₘ (chaque fonction distincte comptée une fois), ν_π l'image de ν par π, U_π l'uniforme sur {0,1}^(p+t). On note aussi κₙ = 2^(p+t) · min_y ν_π(y), la plus grande constante telle que ν_π ≥ κₙ U_π.

## Les deux règles prolongées (définies à toute longueur n ≥ 5)

- **Règle quadratique Q.** Dans le graphe G_u sur [n] dont les arêtes sont les paires {i, j} avec u_{ij} = 1, Q accepte si un sommet a degré au plus deux, ou s'il existe deux sommets i ≠ j dont les lignes (u_{iℓ})_{ℓ∉{i,j}} et (u_{jℓ})_{ℓ∉{i,j}} diffèrent en au plus une position.
- **Règle cubique K.** Pour i < j et k ∉ {i, j}, soient M = binom(n − 3, 2) et, pour chaque paire {ℓ, s} ⊆ [n] ∖ {i, j, k}, A_{ℓs} = t_{iℓs} et B_{ℓs} = t_{jℓs}. K accepte s'il existe un tel triplet (i, j, k) pour lequel A = 0, B = 0 ou A = B.
- **Masses rejetées.** r_Q = ν(Q rejette) et r_K = ν(K rejette).
- Sous U_π, Q accepte avec probabilité au plus n·(1 + (n−1) + binom(n−1, 2))·2^(−(n−1)) + binom(n, 2)·(n − 1)·2^(−(n−2)), et K avec probabilité au plus 3·binom(n, 2)·(n − 2)·2^(−M). Les deux tendent vers zéro.

## Ce qui est acquis (registre du laboratoire)

- **C-129, résultat reproduit.** ν_π ≥ θₙ U_π avec θₙ = |Eₘ₋d|/|Eₘ|, d'où Δₙ ≤ 1 − θₙ.
- **C-488, résultat reproduit (cycle 84).** θₙ ≤ 2^(−Ω(n³)) pour β < 1 ; pour (1, 1/4), θ₁₀₃ ≤ 2^(−412 571). La borne de C-129 ne dit donc rien : on sait seulement κₙ ≥ θₙ.
- **Lien avec le critère C-090 (cycle 84, réponse à la critique).** Avec les lois η (translation de ν par une forme quadratique homogène uniforme indépendante) et U (uniforme sur le quotient des fonctions par les fonctions affines), et Bₙ, Rₙ les maxima de distinction de C-090 pour des DAG de taille au plus nN, on a Bₙ ≥ 1 − r_Q − o(1) et Rₙ ≥ 1 − r_K − o(1). Les deux règles témoignent donc de Bₙ + Rₙ > 1/4 dès que r_Q + r_K < 7/4 − o(1). Si la masse rejetée en commun dépasse 7/8 + o(1), elles ne peuvent pas en témoigner.
- À n = 49, pour (1, 1/4), m = 49 et les deux règles acceptent toutes les fonctions de Eₘ (ν(Q) = ν(K) = 1). Le régime visé est celui où m/n³ → ∞.
- Valeur exacte connue à n = 4, j = 6 : κ vaut 1 600/1 963 pour la projection sur les coefficients quadratiques et cubiques, alors que θ = 0 à ces paramètres (expérience du cycle 84).

## Résultats attendus

- **R1 · Antériorité.** Un résultat publié sur la loi des coefficients de bas degré, ou des valeurs sur un petit ensemble fixé de points, d'une fonction tirée uniformément parmi les fonctions de complexité de circuit au plus s (ou d'une quantité qui la commande), avec sa source exacte, ses hypothèses et leur traduction dans ce modèle. Sinon, les références examinées et pourquoi elles ne s'appliquent pas.
- **R2 · Énoncé.** L'une des issues suivantes, démontrée avec constantes explicites :
  - (a) Δₙ → 0, avec une borne explicite et le premier n d'application, ou au moins r_Q → 1 et r_K → 1 ;
  - (b) une queue de longueurs où r_Q + r_K ≤ 7/4 − ε pour un ε > 0 fixé ;
  - (c) un minorant Δₙ ≥ δ > 0 sur une suite infinie de longueurs, avec l'événement du profil qui le réalise.
  Un résultat partiel (par exemple sur les seuls coefficients quadratiques, ou sur la seule règle Q) est recevable s'il est énoncé comme tel.
- **R3 · Expérience.** Un programme exécutable (Python, bibliothèque standard) qui calcule exactement, aux petites longueurs (n = 4 au moins, n = 5 si c'est faisable), pour chaque j, la loi du profil de degrés deux et trois sous l'uniforme de Eⱼ, sa distance à l'uniforme et la constante κ. Contrôler sur ces cas finis toute inégalité ou identité finie sur laquelle repose R2. Distinguer ce qui est calculé de ce qui est extrapolé. Si une simulation par circuits tirés au hasard est employée, dire en quoi sa loi diffère de ν.
- **R4 · Portée.** Ce que le résultat change pour C-090, C-129 et C-133, et ce qu'il laisse ouvert. Dire en particulier si les deux règles Q et K témoignent ou non de Bₙ + Rₙ > 1/4 sur une queue de longueurs, pour quels couples (c, β).

## Exemples limites à traiter

- β petit, c très grand : m reste-t-il assez grand devant n pour que la réponse ne change pas ?
- Les seuls coefficients quadratiques (p bits) : la réponse est-elle la même que pour le profil complet ?
- Un sous-ensemble fixé de coefficients de taille bornée (par exemple un seul u_{ij}, ou une seule ligne cubique) : sa loi sous ν est-elle exactement ou approximativement uniforme ?

## Hors périmètre

Toute conclusion sur P contre NP, sur Gap-MCSP en général ou sur la valeur exacte de Bₙ + Rₙ. Le résultat visé porte sur la loi d'un profil de coefficients sous l'uniforme des fonctions de complexité bornée, et sur deux règles particulières.

## Réussite

Niveau 3 visé : un énoncé démontré avec ses constantes, critiqué et audité, et une expérience exécutable qui contrôle les cas finis. Si seul un résultat partiel est obtenu, le cycle donne l'énoncé démontré, ce qui reste ouvert au même critère, et l'ingrédient qui manque.
