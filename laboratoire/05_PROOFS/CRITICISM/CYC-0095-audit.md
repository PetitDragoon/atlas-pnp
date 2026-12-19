# CYC-0095 · Audit : plancher en n^{2/3} pour les schémas à produit de clauses, absorption à plusieurs lignes, schéma par horaires dans le modèle

Auditeur du cycle (agent Claude Opus), 10 décembre 2026. Intervenant distinct du rédacteur, du contradicteur et du formaliseur. Pièce auditée : [démonstration version 2](../DRAFTS/CYC-0095-v2.md), contre l’[énoncé figé](../../01_PROBLEM/cycle-0095/spec.md). Contrôles propres : `laboratoire/07_EXPERIMENTS/CYC-0095/auditeur/controles_auditeur.py`, sortie `sortie_controles_auditeur.txt`.

## Questions et réponses

**Le plancher en n^{2/3} tient-il ?** Oui. Je l’ai refait étape par étape, puis par un autre chemin : une optimisation directe sur π, sans les trois cas. Sur 𝓕(λ₀), tout schéma de type produit coûte au moins 2^{θn^{2/3}/29,1 − 1}. La chaîne a même du jeu : elle exclut tout coût sous environ 0,080·θn^{2/3}, et la constante annoncée est 1/29,1 ≈ 0,034. Je n’ai trouvé aucun jeu de paramètres qui échappe à la preuve.

**Quel niveau ?** Niveau 3 pour le cycle, et pour les questions 1, 2 (la borne) et 3. La question 4 est réussie : calcul rejoué, à l’identique, et certifié. La question 5 reste au niveau 2 : réponse partielle, obstacle nommé. Pas de niveau 4 : aucune cible Lean n’a été figée, et Lean ne couvre que l’arithmétique.

**Quelles réserves ?** Deux petites, qui demandent un erratum à côté et pas de nouvelle version. La proposition 16 donne au profil un « coût déclaré » qui n’est pas le coût du modèle. La section 0 renvoie à `experience.py` au lieu de `experience_v2.py`. Deux autres réserves portent sur l’inscription au registre : la lecture asymptotique dépend de Brito 2022, cité ; la fiche du 9 décembre doit être corrigée.

## Ce que le carnet savait déjà

La consigne d’audit limite mes lectures aux pièces du cycle ; je n’ai pas lancé de recherche dans la mémoire. Ce que les pièces disaient : le cadrage du 9 décembre (fiche `2026-12-09-blocage-hors-des-horaires-…`, ligne 12) affirme que l’inégalité de chute de rang « redonne leur plancher en √n » et « ne le dépasse pas » ; le cycle 93 avait le lemme de mélange et les planchers facturés en r·h·c ; l’explorateur C conjecturait (E8) des schémas en 2^{o(n^{2/3})} sur les expanseurs.

## Pièces examinées

| Pièce | Empreinte, version ou état |
|---|---|
| Énoncé figé `01_PROBLEM/cycle-0095/spec.md` | lu en entier ; fait foi |
| Démonstration v2 `05_PROOFS/DRAFTS/CYC-0095-v2.md` | 591 lignes, lue en entier |
| Démonstration v1 `CYC-0095.md` | consultée pour les phrases corrigées |
| Critique `CYC-0095-critique.md` (O1 à O9), réponse `CYC-0095-reponse.md` | lues en entier |
| Expérience `experience_v2.py`, `sortie_experience_v2.txt`, compte rendu `RESULTS/CYC-0095-experience-v2.md` | rejouée |
| Tests du contradicteur `contradicteur/tests_contradicteur.py`, `sortie_contradicteur.txt` | rejoués |
| Formalisation `06_LEAN/CYC-0095/Plancher.lean`, `formalisation.md` | compilée ; SHA-256 `285fd852…635c3719`, identique au rapport |
| Acquis : `CYC-0093-v2.md` (lemmes 22 à 24, théorèmes 14, 29), son errata, `CYC-0089-v2.md` | énoncés relus ; preuve du théorème 14 relue pour l’usage de la proposition 26 (ii) |
| Règles `00_GOVERNANCE/QUALITY_GATES.md` | niveaux 0 à 4 |
| Source : Dias 2026, arXiv:2611.00517v1, version HTML | sections 5, 6, 8 et 9 relues, formules lues dans leur TeX (attribut `alttext` des balises MathML), voir « Énoncés cités » |

Non lus, comme demandé : `notes-direction.md`, le dossier Médias, `memoire/evaluation/`.

## Le résultat principal, vérifié indépendamment

Je reprends la preuve du théorème 13 sans le texte, puis je compare. Tout est sur ℚ ; θ = 1 − λ₀/3 peut être irrationnel, ce qui ne change rien (seules servent les opérations d’un corps ordonné).

**Étape 1.** Lemme 1 : un changement de base constant met le noyau de N(t) dans les dernières colonnes ; chaque entrée de ces colonnes est divisible par T − t ; le déterminant est multilinéaire. Juste. Lemme 2 : N_F(0) = I parce que les variables sont distinctes. Juste. Lemme 3, forme fine : je range les colonnes par groupe ; dans le bloc h, une ligne dont la clause n’est pas en h est la restriction aux colonnes du bloc d’un vecteur de 𝓡_{t,h}, par (3) ; il reste b_h lignes libres. Rang du bloc ≤ min(m_h, d_h + b_h), et le rang est sous-additif sur les blocs de colonnes. Juste. Lemme 4 : les facteurs (T − t)^{ord}, t distincts, sont premiers entre eux et divisent det N_F, non nul de degré ≤ kR. Juste. L’inégalité Σ_t ch ≤ |F|·R vaut pour chaque tirage ; l’espérance donne Σ_t D_t ≤ πnR, car E|F_π| = πn.

**Étape 2.** Le fait 6 vient de (b) seul et de 0 ∉ X. Si q_t + 1 ≤ 3D_t/π partout, Σ_t(q_t + 1) ≤ 3nR < MR + 1. Juste ; π > 0 est nécessaire, et il l’est. Le point dépend de π ; π ne dépend que de S̄, ρ̄, n, θ. Juste. Le cas R = 0 passe aussi (Σ D_t ≤ 0 < 1).

**Étapes 3 et 4.** Une occurrence non étrangère compte dans m_h et dans b_h ; donc m_h − b_h = X_h − Y_h. X_h ne lit que les tirages des variables de S_{t,h}, Y_h ceux des autres : indépendance. Σ_h X_h = Σ_h Y_h pour chaque tirage, donc Σ_h E Z_h = −ρ_t. Z₊ = (Z + |Z|)/2 et E|Z| ≥ ½E|Z − EZ| (moyenne de deux minorants). Juste.

**Étape 5.** E W⁴ = Σ E ζ_i⁴ + 3·Σ_{i≠j} E ζ_i² E ζ_j² : le coefficient 6 des paires non ordonnées vaut 3 sur les paires ordonnées. Hölder avec (3/2, 3) : E W² ≤ (E|W|)^{2/3}(E W⁴)^{1/3}. D’où E|W| ≥ σ²/√(1 + 3σ²) ≥ ½min(σ², σ). Juste. σ_h² ≥ (1 − π)E X_h car p(1 − p) ≥ p(1 − π) pour p ≤ π. Juste.

**Lemme C, à partir du mélange acquis.** e(S, T) ≤ 3|S||T|/n + σ₂√(|S||T|) : B𝟙 = 3𝟙 et 𝟙ᵀB = 3𝟙ᵀ annulent les termes croisés, et ‖s′‖ ≤ √|S|. On somme sur les groupes : Σ|S_h||C_h| ≤ s·n, et Cauchy–Schwarz donne Σ√(|S_h||C_h|) ≤ n. Donc au plus 3s + σ₂n occurrences sont dans le groupe de leur clause, et Φ_t ≥ 3n − 3s_t − σ₂n ≥ 3θn − 3s_t, car 3θ = 3 − λ₀ ≤ 3 − σ₂. Juste. La taille bornée des groupes entre seulement par Σ|S_h||C_h| ≤ s·n.

**Étape 6.** Plus de K clauses : moins de n/K tels groupes, chacun avec E X_h ≤ πS̄. Σ_h E X_h = (π/3)Φ_t. Les groupes légers gardent π(θn − S̄) − πθn/2. Dans un groupe léger, E Y_h ≤ (π/3)·3|C_h| ≤ πK, et σ_h² ≤ π(S̄ + 2S̄/θ) ≤ 3πS̄/θ. Juste.

**Étapes 7 et 8, recalculées.** Avec π = λθ/(3S̄) : σ_h² ≤ λ, et MAD_h ≥ ½(1 − π)E X_h/max(1, √λ). Avec π ≤ ½ et S̄ ≤ θn/4 :
3D_t/π ≥ (3/8)·½·(θn/4)/max(1, √λ) − (3/(2π))·ρ̄ = A/max(1, √λ) − B/λ, avec A = 3θn/64 et B = 9S̄ρ̄/(2θ).
x = 2B/A = 192S̄ρ̄/(θ²n). Cas 1 (x < 1, λ = 1, π ≤ ⅓) : A − B > A/2 = 3θn/128. Cas 2 (λ = x²) : A/x − B/x² = A/(2x) = A²/(4B) = θ³n²/(8192·S̄ρ̄). Cas 3 : x² > 3S̄/(2θ) équivaut à 36 864·S̄²ρ̄²/(θ⁴n²) > 3S̄/(2θ), soit S̄ρ̄² > θ³n²/24 576. Je retrouve les trois constantes. Au cas 2, x ≥ 1 force ρ̄ ≥ 1, donc E ≥ 1.

**Les constantes, en entiers.** 2015³ < 8192·10⁶ ≤ 2016³ ; 2907³ < 24 576·10⁶ < 2908³ ; 24 576·10³ < 291³ ; 873³·4 ≥ 128³·10³ (seuil n ≥ 4). Donc 8192^{1/3} ≤ 20,16, 24576^{1/3} ∈ ]29,07 ; 29,08[ et 24576^{1/3} < 29,1. Pour n ≥ 4, chaque terme du minimum dépasse θn^{2/3}/29,1 − 1 : 3θn/128 ≥ θn^{2/3}/29,1 équivaut à n^{1/3} ≥ 128/87,3 ≈ 1,466, soit n ≥ 3,15. Juste.

**Un autre chemin : optimisation directe sur π.** Au lieu des trois cas, je pose g(π) = 3/π·[⅛(1 − π)π(θn/2 − S̄)/max(1, √(3πS̄/θ)) − ρ̄/2], le minorant de 3D_t/π de l’étape 7 avant toute simplification. La preuve dit : il existe un point t avec q_t + 1 > g(π), pour chaque π ∈ ]0, ½]. g décroît en S̄ et en ρ̄ ; le pire cas sous un coût E est donc S̄ = ρ̄ = q̄ = E. Pour 31 couples (n, θ), n de 10^{4,2} à 10^{24} et θ ∈ {0,054 ; 0,2 ; 0,529 ; 1}, et E juste sous θn^{2/3}/29,1 − 1, il existe toujours π avec g(π) ≥ E + 1 : contradiction. Une bissection donne le seuil exact de la chaîne : au moins 0,0802·θn^{2/3} dans tous les jeux, contre 1/29,1 ≈ 0,0344 annoncé. Quarante jeux déséquilibrés (S̄ ≪ E ou ρ̄ ≪ E, q̄ = E) sont exclus aussi [flottant, contrôle D]. **Aucun jeu (s, ρ, q, n, θ) ne satisfait toutes les inégalités démontrées avec un coût sous la borne.** La borne annoncée est prudente, d’un facteur ≈ 2,3.

**Cohérence.** Avec la majoration (proposition 21) : θn^{2/3}/29,1 est très au-dessous de 4n(log₂ log₂ n)²/√log₂ n pour n ≥ 2^{2^{16}}. Avec les petits cas : le plancher est négatif pour n < (29,1/θ)^{3/2} ; aucun petit cas ne le teste, et les minorants des petits cas sont construits à partir du lemme 4, donc le respectent. Avec le modèle affaibli ℳ₁ (coût 2^{⌈√n⌉}) : ℳ₁ retire les coefficients croisés polynomiaux, dont seule l’étape 1 se sert. Pas de conflit.

**Ce que je confirme.** Le théorème 13 est démontré, pour le coût de type produit, sur 𝓕(λ₀), sur ℚ, pour chaque formule de 𝓕(λ₀) et chaque n. Sa lecture comme plancher asymptotique 2^{Ω(n^{2/3})} sur une famille infinie demande l’existence d’une suite infinie dans 𝓕(λ₀), λ₀ > 2√2 : c’est Brito 2022, cité, preuve non lue. La version 2 le dit (« Hypothèses réellement employées », dernier point).

## Vérification par énoncé

| Énoncé (version 2) | Verdict | Comment vérifié |
|---|---|---|
| Lemmes 1, 2 (chute de rang, matrice d’une famille) | juste, tout corps | refaits ; contrôle A : 999 déterminants exacts (det(0) = 1, degré ≤ kR, ord_t det ≥ k − rang N(t), Σ ord ≤ deg) |
| Lemme 3 (rang par blocs, forme fine) | juste | refait ; contrôle A : 52 224 familles × tous les points, sur 15 vrais schémas (K4, Fano), espaces minimaux dont 14 non coordonnés, points entiers, négatifs, demis, tiers ; aucune violation |
| Lemme 4 (Σ_t ch ≤ Σ_t(k − rang) ≤ kR) | juste ; atteint | contrôle A : aucune violation, égalité pour 74 familles |
| Lemme 5, fait 6 | justes | refaits ; le lemme 5 redonne le lemme 6.2 de la source, relu sur la page |
| Lemme C (coupe à groupes de taille ≤ s) | juste | dérivé du mélange acquis (ci-dessus) ; contrôle C : σ₂² majoré par un rationnel certifié (matrice L·I − (BᵀB − 9J/n) semi-définie positive, élimination exacte) pour K4 (1), Fano (2), Petersen (4) et trois formules aléatoires ; 400 partages et 300 couples (S, T) par formule ; pire rapport 0,25 ≤ 1 |
| Théorème 7, corollaire 8 (⌊kR/(k − d)⌋ points) | juste | refait ; k = 2, d = 1 donne le mineur de la section 9 de la source, relu sur la page |
| Remarque 9 (même variable) | juste | exemple refait à la main ; la source dit aussi « at no cost » |
| Proposition 10 (borne atteinte, absorption ensemble pour d ≥ 1 ; points ajoutés) | juste | relue : chaque entrée reçoit ⌈me/k⌉ ≤ R racines ; U générique ; points ajoutés à un seul groupe, (3) vide. C3 et T5 rejoués |
| Théorème 11 (√(2θn/3) − 1, type produit) | juste | refait ; les conditions « n ≥ 2/(3θ), n ≥ 4 » sont superflues (le premier terme est toujours le plus petit), sans conséquence |
| Lemme 12, corollaire 12′ | justes ; 12′ à partir du théorème 8.1, cité | laplacien 9I − BᵀB refait ; théorème 8.1 relu sur la page, formule exacte |
| Recoupement des constantes (0,189 ; 0,190 ; 0,092 ; 0,116 ; 0,132) | juste, arrondis par défaut | recalculé : 0,1895 ; 0,1909 ; 0,0927 ; 0,1160 ; 0,1322 (contrôle D) |
| Théorème 13 | **juste** | voir la section précédente ; deux chemins |
| Corollaire 14 (paramètres, tout type de coût) | juste | les cas 1 et 2 ne parlent que de S̄, ρ̄, q_t. La conception de la section 9 (√n groupes, O(1) ou polylog lignes par groupe mesuré, ordre O(√n), coût 2^{Õ(√n)} qui facture 2^{s_t} dans les deux types) a S̄, ρ̄, q̄ = Õ(√n) : exclue sur 𝓕(λ₀) pour n grand |
| Proposition 15 (ℳ₁, coût 2^{⌈√n⌉}) | juste | schéma vérifié à la main : (3), c_o ≡ 1, coût |
| Proposition 16 (profil d’arrêt, familles produit à probabilité uniforme) | juste sur les paramètres ; **formulation du coût inexacte** (réserve N1) | Hoeffding : P(X′_v − Y_h ≥ d) ≤ e^{−2d²/(4s)} ≤ 1/N ; (Z_h)₊ ≤ X_h·1[Z_h > 0] |
| Proposition 17 (peu de partages) | juste | refaite : Σ_{t∈X_π}(θn/2 − ρ_t) ≤ nR, |X| ≤ 4pR/θ, q̄ + 1 > 3θn/(4p) |
| Proposition 18 (une ligne par groupe) | juste | refaite : paires de variables distinctes ≥ F_h²/2 − 3F_h/2 ; q̄ > 3θ²n/(32E) − 5/2 ; les deux branches 3θ²n/160 et (θ/16)√(3n log₂ n) retrouvées |
| Proposition 19 (ligne somme) | juste | relue |
| Théorème 20 (schémas statiques) et lemme de Turán | justes | refaits : R < |X|/2, au plus 2S̄ entrées non nulles par occurrence, Markov à deux tiers, Caro–Wei, 12E³ > θ²n²/64 ; constante (1/768)^{1/3} = 1/9,1577 |
| Proposition 21 (majoration) | juste à partir du théorème 29 du cycle 93, acquis | relue ; Q(⌊3nR_s/Q⌋ + 1) > 3nR_s ≥ M(R_s − 1) + 1 |
| Propositions 22, 23 (le schéma par horaires est un schéma du modèle, degré R_s − 1) | justes | refaites ; contrôle E : P(0) = e_v et degré ≤ R_s − 1 sur 120 schémas construits à M₀ admissible aléatoire |
| Proposition 24 (ρ^min_t ≤ ρ^C_t ≤ Σ_g min(|S_{t,g}|, h·c) ≤ min(n, r·h·c)) | juste | relue |
| Proposition 25 (statique, même avec plusieurs étiquettes par copie) | juste | contrôle E : valeur constante sur les points où w est hors du groupe de la clause, 120 schémas |
| Proposition 26 (i) (planchers 89 et 93 sur r·h·c, pas sur ρ_t ; pas de constante γ) | juste | ρ_t ≤ n contre r·h·c ≥ (3θ/(8e))·r·n |
| Proposition 26 (ii) (ρ^C_t ≥ c_F(R_s − 1) ≥ (θn/8)N^{−8(R_s−1)/m_s}) | juste à partir des acquis | relue avec la preuve du théorème 14 du cycle 93 : une étiquette éloignée de U(ψ) n’a pas de boucle (dist ≥ R_s), un cycle d’occurrences donne un cycle d’étiquettes ; sous-matrice triangulaire à diagonale 1 |
| Proposition 26 (iii) (ρ^min) | ouvert, dit tel quel | — |
| Proposition 30 (minorant pour toute M₀) | juste | refaite : diagonale c_o(t) = 1 (σ_o = 0), entrée hors diagonale −Σ M₀[u, w] non nulle seulement le long d’un arc, u ∉ W_κ(v_{o′}) ; indépendante du choix des copies. Contrôle E : ρ^min_t ≥ H_t en 422 points, égalité en 167 |
| Lemmes 27, 28 ; méthode de certification | justes | relus (Fredholm ; poids de Lagrange non nuls car 0 ∉ X) ; C10, C11 rejoués |
| Tableau des petits cas ; « strictement mieux, pour toute M₀, dans 10 instances sur 12 » | juste | C11 et C18 rejoués à l’identique ; logique « minorant pour toute M₀ = valeur des trois M₀ » relue. Pas de réimplémentation indépendante des douze instances (voir « Ce que je n’ai pas vérifié ») |
| Valeurs A(k, Q, R) : ⌈k(Q − R)/Q⌉, k(Q − R) ; horaires k et kQ | justes | recalculées à la main pour les huit lignes |
| Proposition 29 (mesures communes) | juste | relue |
| Exemples limites (section 7) | justes | relus ; le premier vaut pour les deux types de coût |

## Objections et réponses

| Objection | Levée ? | Où dans la v2 | Ce que j’ai vérifié moi-même |
|---|---|---|---|
| O1 · 29,07 arrondi du mauvais côté | oui | théorème 13 (24576^{1/3} gardé dans le minimum ; « ]29,07 ; 29,08[ ») ; cas 3 ; « Changements » | 2907³ < 24 576·10⁶ < 2908³ et 24 576·10³ < 291³, en entiers ; Lean `arrondi_29_07`, `temoin_29_07`, `arrondi_29_1` compilés. Les trois constantes de recoupement arrondies par excès (0,190 ; 0,191 ; 0,093) sont aussi corrigées ; recalculées : 0,1895 ; 0,1909 ; 0,0927 |
| O2 · type produit seulement | oui | titre, « Questions et réponses », section 0 « Deux types de coût », en-têtes des théorèmes 11, 13, 20 et des propositions 17, 18, réponse 2, section 6, « Portée » | relu chaque endroit. La liste « ce qui vaut aussi pour le type DP » est juste : les planchers de coût emploient ρ_t ≤ E, le corollaire 14 non. La source confirme (section 5.2) : w_t ≤ μ_t ≤ ρ_t, et le type produit implique le type DP |
| O3 · famille du théorème 8.3 | oui | théorème 13 (dernière phrase), « Ce que le théorème dit de la source », section 6 [ouvert], tableau des points ouverts | la source (théorème 8.3, relu) porte sur F⋆ (cycles de Tovey) et sur les feuilles de la sparsification ; la v2 ne prétend rien sur elles. Le lemme de coupe manquant est bien nommé |
| O4 · Fano, Petersen sans famille infinie | oui | section 0 « Familles infinies » ; seuils pour λ₀ = 2√2 + 0,01 seulement | θ = 0,05386, croisement 1,152·10^{12}, seuil 1,256·10⁴ recalculés ; borne d’Alon–Boppana : un graphe biparti 3-régulier simple (les trois variables d’une clause sont distinctes) a σ₂ ≥ 2√2 − o(1) ; 1 − 2√2/3 ≈ 0,0572. Nilli 1991 reste cité, non relu |
| O5 · petits cas contre trois M₀ | oui, par une preuve | proposition 30, méthode et tableau de la section 5, L19, C18 | preuve refaite ; contrôle E (422 points, aucune violation) ; C18 rejoué. Les colonnes ρ^C et Σρ^min restent dites « pour les trois M₀ essayées » |
| O6 · points ajoutés de la proposition 10 | oui | proposition 10, « Points ajoutés » | un seul groupe, toutes les clauses dedans, 𝓡 = 0 : (3) vide, famille non logée. T5 rejoué |
| O7 · profil : familles uniformes | oui | proposition 16 (titre et « Portée exacte »), section 3.3, points ouverts | la preuve emploie E X_h = E Y_h, qui exige la même π pour toutes les variables. Voir aussi la réserve N1, distincte |
| O8 · « S̄ ≈ √n » | oui | corollaire 14 | la phrase est retirée ; le renvoi est juste (voir le tableau précédent) |
| O9 · étapes 6, 7 et espaces non coordonnés | oui, avec la limite dite | C16, C17 ; compte rendu v2 | C16 et C17 rejoués. Limite dite par le rédacteur : le cas 2 n’est atteint par aucune conception de C16. Mes contrôles A (espaces minimaux, lois exactes des Z_h, D_t > 0 en 26 couples (point, π)) et D (cas 2 couvert par l’optimisation sur π) complètent |
| Formaliseur · constante 29,07 | oui | comme O1 | idem |
| Formaliseur · section « Ce que Lean vérifie » | oui | section de ce nom | la liste concorde avec le rapport du formaliseur et avec le fichier compilé (60 théorèmes imprimés) |
| Formaliseur · remarques sans erreur (double comptage sans variables distinctes, D_t ≥ 0, π > 0, θ ≤ S̄ au cas 1) | sans objet | réponse | π > 0 et π ≤ ⅓ au cas 1 sont dans la preuve. Rien à corriger |
| Formaliseur · étapes 6 à 8 sur ℚ, θ réel | sans objet | réponse | les calculs n’emploient que les opérations d’un corps ordonné ; ils valent sur ℝ. On peut aussi prendre λ₀ rationnel ≥ σ₂ |

**La portée est-elle dite partout ?** Oui. « Type produit » : titre, réponses, énoncés des planchers, section 6, portée. « 𝓕(λ₀) et non la famille du plancher publié » : théorème 13, section 3.2, section 6, réponse 2. « Petits cas » : section 5, « Lecture » (« rien d’asymptotique »), portée. Je n’ai trouvé aucune phrase qui dise « tout schéma du modèle » sans « de type produit » à propos d’un plancher de coût. Les exemples limites de la section 7 renvoient aux énoncés et héritent de la convention de la section 0.

## Énoncés cités

Source relue par moi le 10 décembre 2026 : Dias 2026, arXiv:2611.00517v1, version HTML, dans le panneau de navigation ; j’ai extrait le texte des sections avec, à la place de chaque formule, son TeX (attribut `alttext` des balises MathML). Aucune donnée du carnet n’a été envoyée.

| Énoncé de la source | Ce que dit la page | Fidélité de l’énoncé du cycle et de l’usage de la v2 |
|---|---|---|
| Définition 5.1 (a) | P_o(T) ∈ ℚ[T]^n de degré ≤ R, P_o(0) = e_v ; c_o = (P_o)_v ; deg H ≤ MR | fidèle. Le degré porte sur tout le vecteur, coefficients croisés compris : c’est ce qu’emploie l’étape 1 |
| Définition 5.1 (b) | X ⊂ ℚ ∖ {0} fini, ordres q_t, Λ linéaire sur les données de Hermite, Λ(f) = f(0) pour tout f ∈ ℚ[T] de degré ≤ MR | fidèle ; fait 6 |
| Définition 5.1 (c), condition (3) | partage, α_t(e), 𝓡_{t,h} ⊆ ℚ^{S_{t,h}} ; P_{e,v}(t)|_{S_{t,h}} ∈ 𝓡_{t,h} pour tout h ≠ α_t(e) ; s_t, ρ_t = Σ dim, μ_t, graphe I_t, w_t = tw(I_t) | fidèle. La source admet des clauses de k littéraux ; l’énoncé fixe k ≤ 3, ce qui est un cas particulier |
| Section 5.2 | κ(t) ≥ max(2^{s_t}, 2^{w_t}, C(n, min(q_t, ⌊n/2⌋))) (type DP) ; en plus 2^{ρ_t} (type produit) ; temps ≤ T si max_t κ(t) ≤ T ; w_t ≤ μ_t ≤ ρ_t | fidèle pour le type produit ; omettre 2^{w_t} est licite car w_t ≤ ρ_t. La v2 distingue les deux types |
| Section 5.1 | la forme parité casse la borne de degré ; la contraction viole (b) | la v2 le reprend en portée, sans plus |
| Lemme 6.1 | si h n’est pas mesuré, o perd sa variable ; sinon h est mesuré et adjacent à α_t(e) dans I_t | seule la première moitié sert ; redémontrée |
| Lemme 6.2 | il existe t avec |Z_t| ≤ q_t ; preuve par G = Π c_o | fidèle ; cas particulier du lemme 5 |
| Théorème 8.1 | tout schéma DP (donc produit) coûte au moins 2^{min(√((tw(Pr F)+1)/2) − 1, (tw(Pr F)+1)/2, ⌊n/2⌋)} | formule lue dans son TeX : identique à l’énoncé. Corollaire 12′ fidèle |
| Théorème 8.3 | 3-CNF uniforme, m = Δn, Δ > 3, avec forte probabilité, coût 2^{Ω_Δ(√n)} : (a) sur F⋆, (b) sur les feuilles de la sparsification | l’énoncé du cycle omet F⋆ et les feuilles ; la v2 les nomme (section 6) et ne prétend rien sur cette famille |
| Section 9 | l’écart va de 2^{Ω(√n)} (théorème 8.3) à 2^{O(ρ(n))} ; « Our lower-bound technique cannot exceed » 2^{Õ(√n)} ; une conception sur un expanseur (√n groupes, largeur O(√n), ordre O(√n), O(1) ou polylog lignes par groupe mesuré) « would bring the scheme » à 2^{Õ(√n)} ; mineur 2 × 2, au plus 2R points ; l’extension à plusieurs lignes « is open » | fidèle. Les phrases portent sur *leur technique* et sur une conception *hypothétique*. Le théorème 13 et le corollaire 14 tranchent, sur 𝓕(λ₀), une question laissée ouverte ; ils ne contredisent rien. La v2 le dit avec ce ton (section 3.2, « Ce que le théorème dit de la source ») |

**Démontré, cité, ouvert.** La v2 tient ses marques. Démontrés ici : lemmes 1 à 5, fait 6, lemmes 6.1 et 6.2 de la source (redémontrés), lemme C (à partir du mélange, dont la preuve est relue), théorèmes 7, 11, 13, 20, propositions 10, 15 à 19, 22 à 25, 29, 30, lemmes 12, 27, 28. Démontrés à partir d’un énoncé cité ou acquis : corollaire 12′ (théorème 8.1, cité), proposition 16 (Hoeffding 1963, cité), proposition 21 et proposition 26 (i), (ii) (acquis des cycles 89 et 93). Cités sans usage porteur : Nilli 1991 (finitude de 𝓕(λ₀) pour λ₀ < 2√2), Brito 2022 (existence d’une suite infinie). Ouverts : section 6 et tableau final. L’étiquette de Brito 2022 pèse sur la lecture asymptotique, pas sur l’énoncé par formule (réserve N3).

## Calculs indépendants

Programme : `laboratoire/07_EXPERIMENTS/CYC-0095/auditeur/controles_auditeur.py` (bibliothèque standard ; fractions exactes, sauf le contrôle D en flottants). Sortie : `sortie_controles_auditeur.txt`. Commande, depuis la racine : `python3 -B laboratoire/07_EXPERIMENTS/CYC-0095/auditeur/controles_auditeur.py`. Durée mesurée : 35 s. Graines fixes. Aucun code d’un autre intervenant n’est importé ni recopié. Résultat : « SUCCÈS : aucun échec ».

| Contrôle | Ce qu’il fait | Résultat |
|---|---|---|
| A · vrais schémas | Autre générateur que ceux du rédacteur et du contradicteur : chaque forme P_o est interpolée en degré ≤ R par les nœuds {0} ∪ (R points spéciaux), avec P_o(0) = e_v et, aux points spéciaux, des restrictions hors du groupe de la clause prises dans des sous-espaces aléatoires ; une part des formes est libre. Les espaces sont les **espaces minimaux** (lignes des blocs), donc (3) est vraie par construction et ρ_t = ρ^min_t. Quinze schémas (K4 et Fano ; R = 1, 2, 3 ; points 1, 2, 3, −1, −2, ½, ⅓). Toutes les familles de variables distinctes, en tous les points ; espérances exactes pour π = ⅓ et ½ | lemme 3, lemme 4 : aucune violation, égalité 74 fois ; 999 déterminants exacts (lemme 1, det(0) = 1, degré ≤ kR) ; étape 1 : Σ_t E ch ≤ Σ_t E(k − rang) ≤ πnR ; m_h − b_h = X_h − Y_h pour chaque famille ; loi jointe (X_h, Y_h) = produit des marges ; Var Z_h = Σ p(1 − p) ; σ_h² ≥ (1 − π)E X_h ; MAD_h ≥ σ_h²/√(1 + 3σ_h²) et ≥ ½min(σ_h², σ_h) ; Σ_h E Z_h = −ρ_t ; D_t ≥ ¼ΣMAD_h − ρ_t/2 |
| B · inégalités probabilistes | 800 lois exactes de sommes signées de Bernoulli (jusqu’à 18 termes, paramètres en douzièmes), neuf décalages | E W⁴ égal à Σ E ζ⁴ + 3Σ_{i≠j} (identité exacte) et ≤ σ² + 3σ⁴ ; E|W| ≥ σ²/√(1 + 3σ²) ≥ ½min(σ², σ) (par carrés) ; E Z₊ ≥ ½EZ + ¼E|Z − EZ|, marge minimale non nulle 1/288 |
| C · mélange et lemme C | σ₂² majoré par un rationnel L certifié (L·I − (BᵀB − 9J/n) semi-définie positive, élimination exacte) ; K4 (L = 1), Fano (2), Petersen (4), trois formules (3, 3)-régulières aléatoires (n = 9, 12, 15) ; mélange sur 300 couples (S, T), coupe sur 400 partages tirés, chaque clause dans son meilleur groupe | aucune violation ; rapport (dedans − 3s)²/(L·n²) ≤ 0,25 |
| D · chaîne finale par l’optimisation sur π | voir « Le résultat principal » ; plus les identités des trois cas sur 2 000 tirages exacts et les constantes en entiers | aucun jeu sous la borne n’échappe ; seuil réel de la chaîne ≥ 0,0802·θn^{2/3} ; constantes de la v2 retrouvées [flottant pour l’optimisation] |
| E · schéma par horaires | 120 schémas construits selon l’énoncé (K4, Fano ; r ∈ {2, 3}, Q ∈ {3, 4}, R_s ∈ {2, 3} ; horaires et M₀ admissible tirés ; copies attribuées dans l’ordre) ; formes par la proposition 22 | P(0) = e_v, degré ≤ R_s − 1, caractère statique ; ρ^min_t ≥ H_t (proposition 30) en 422 points, égalité en 167 |

## Rejeu des pièces

| Pièce | Commande | Résultat | Comparaison |
|---|---|---|---|
| `experience_v2.py` | `python3 -B laboratoire/07_EXPERIMENTS/CYC-0095/experience_v2.py`, depuis la racine | code 0, « SUCCÈS : tous les contrôles passent. », 18,3 s | sortie identique à `sortie_experience_v2.txt` à la ligne près, hors durées (7 lignes de temps) |
| `tests_contradicteur.py` | `python3 -B tests_contradicteur.py`, depuis `contradicteur/` | code 0, « SUCCÈS : aucun échec. », 12 s | identique à `sortie_contradicteur.txt`, hors deux lignes de temps |
| `Plancher.lean` | `../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Plancher.lean`, depuis `laboratoire/06_LEAN/CYC-0095/` | code 0, 5,1 s ; sortie limitée aux 60 lignes de `#print axioms` | SHA-256 du fichier `285fd8526af6d2864143320843c07be125cef9e9b035f92b43179cee635c3719` et du binaire `9544be23…bcb437` : identiques au rapport. Axiomes : `propext`, `Quot.sound`, `Classical.choice` seulement. `grep` de `sorry`, `admit`, `native_decide`, `decide +kernel`, `axiom` : aucune occurrence |

`labo.py controler-lean` n’a pas été lancé (commande qui écrit ; pas de cible figée).

## Portée exacte

**Ce que le cycle établit.** Dans le modèle des schémas à produit de clauses de Dias 2026 (définition 5.1), sur ℚ, avec le coût de type produit (2^{s_t}, 2^{ρ_t} et C(n, min(q_t, ⌊n/2⌋)) facturés, nombre de points non facturé) :
1. pour toute famille de k occurrences de variables distinctes, Σ_t Σ_h (m_h − d_{t,h} − b_h)₊ ≤ kR ; un groupe de dimension ≤ d < k loge la famille en au plus ⌊kR/(k − d)⌋ points, borne atteinte, par une vraie absorption si d ≥ 1 (tout type de coût ; tout corps) ;
2. pour toute formule F ∈ 𝓕(λ₀) : E_DL(F) ≥ θn^{2/3}/29,1 − 1 (théorème 13) et E_DL(F) ≥ min(√(2θn/3) − 1, ⌈θn⌉, ⌊n/2⌋) (théorème 11) ; sur les paramètres, quel que soit le type de coût, aucun schéma n’a s_t, ρ_t, q_t tous O(n^{2/3 − δ}) (corollaire 14) ;
3. le schéma par horaires du manuscrit est un schéma du modèle, de degré R_s − 1, statique ; ρ_t ≤ Σ_g min(|S_{t,g}|, h·c) ≤ min(n, r·h·c) ; les planchers des cycles 89 et 93 portent sur r·h·c et non sur ρ_t ;
4. sur des instances de dix variables au plus, des valeurs exactes certifiées, et un écart strict avec le schéma par horaires pour toute M₀ admissible (dix instances sur douze).

**Ce qu’il n’établit pas.** Aucun plancher de coût au-delà de √n pour le type « programmation dynamique ». Rien sur la 3-CNF aléatoire du théorème 8.3 de la source (F⋆, feuilles). Rien sur un algorithme qui ne suit pas le modèle : ni une évaluation qui compterait dans les groupes autrement qu’en 2^{s_t}, ni la forme parité, ni la contraction du manuscrit. Rien sur l’hypothèse du temps exponentiel ni sur P contre NP. Rien d’asymptotique à partir des petits cas. La lecture « plancher 2^{Ω(n^{2/3})} sur une famille infinie » dépend de Brito 2022, cité.

**Phrases relues pour l’excès.** Aucune phrase de la v2 n’affirme davantage que ce qui précède. Le ton envers la source est juste : « tranche une question que les auteurs laissent ouverte », « ne contredit aucune de leurs affirmations ». La seule formulation inexacte que j’aie trouvée est le « coût déclaré » de la proposition 16 (réserve N1), qui ne touche pas un énoncé porteur.

## Affirmations à inscrire au registre

| # | Énoncé court et autonome | Domaine de validité | Statut proposé | Pièces |
|---|---|---|---|---|
| 1 | Pour tout schéma à produit de clauses, toute famille de k occurrences de variables distinctes et toute partie Θ des points : Σ_{t∈Θ} Σ_h (m_h − d_{t,h} − b_h)₊ ≤ Σ_{t∈Θ}(k − rang N_F(t)) ≤ kR | modèle de Dias 2026, tout corps, tout type de coût | démontrée | v2 lemmes 1 à 4, théorème 7 ; C1, C2, C17 ; T1 ; auditeur A |
| 2 | Pour des familles disjointes F_j et des occurrences O′ hors d’elles, il existe t ∈ X avec Σ_j(|F_j| − rang N_{F_j}(t)) + #{o ∈ O′ : c_o(t) = 0} ≤ q_t ; et Σ_t(q_t + 1) ≥ MR + 1 | idem | démontrée | v2 lemme 5, fait 6 ; C4 |
| 3 | Un groupe de dimension ≤ d < k loge une famille de k occurrences de variables distinctes en au plus ⌊kR/(k − d)⌋ points ; la borne est atteinte, et pour d ≥ 1 sans qu’aucune occurrence perde sa variable | idem ; pour k = 2, d = 1, c’est la borne de 2R points de la source | démontrée | v2 corollaire 8, proposition 10 ; C3 ; T5 |
| 4 | Pour des occurrences d’une même variable, aucune borne d’absorption en fonction du nombre d’occurrences n’est possible | idem | démontrée (exemple) | v2 remarque 9 ; C3 |
| 5 | Lemme C : pour F ∈ 𝓕(λ₀), tout partage en groupes de taille ≤ s et toute affectation, au plus 3s + σ₂n occurrences sont dans le groupe de leur clause ; donc Φ_t ≥ 3θn − 3s_t | 𝓕(λ₀) | démontrée (à partir du lemme de mélange, preuve relue) | v2 section 0 ; C7 ; auditeur C |
| 6 | Pour F ∈ 𝓕(λ₀), tout schéma de type produit vérifie E ≥ min(√(2θn/3) − 1, ⌈θn⌉, ⌊n/2⌋) | 𝓕(λ₀), type produit, ℚ | démontrée | v2 théorème 11 |
| 7 | Le graphe primal de F ∈ 𝓕(λ₀) a tw + 1 ≥ γ₀n/(12 + γ₀), γ₀ = 9 − σ₂² ; d’où E ≥ min(√(γ₀n/(2(12 + γ₀))) − 1, γ₀n/(2(12 + γ₀)), ⌊n/2⌋) | 𝓕(λ₀) ; le plancher vaut pour les deux types de coût | lemme : démontrée ; plancher : démontrée à partir d’un énoncé cité (Dias 2026, théorème 8.1, relu sur la page) | v2 lemme 12, corollaire 12′ ; C8 |
| 8 | **Pour F ∈ 𝓕(λ₀), tout schéma de type produit vérifie E_DL(F) ≥ min(⌊n/2⌋, 3θn/128 − 1, θn^{2/3}/8192^{1/3} − 1, θn^{2/3}/24576^{1/3}) ≥ θn^{2/3}/29,1 − 1** | 𝓕(λ₀), chaque formule et chaque n, type produit, ℚ ; pas le type DP, pas la famille du théorème 8.3 de la source | démontrée | v2 théorème 13 ; C5, C6, C14 à C17 ; T1 à T4 ; Lean (arithmétique) ; auditeur A, B, D |
| 8′ | Le plancher 8 donne 2^{Ω(n^{2/3})} sur une famille infinie de formules (presque toutes les formules biparties (3, 3)-régulières, λ₀ > 2√2) | λ₀ > 2√2 | démontrée à partir d’un énoncé cité (Brito 2022, théorème 4, preuve non lue) | v2 section 0 |
| 9 | Sur F ∈ 𝓕(λ₀), tout schéma avec S̄ ≤ θn/4 et S̄ρ̄² ≤ θ³n²/24 576 a q̄ + 1 > min(3θn/128, θ³n²/(8192·S̄ρ̄)) ; en particulier la conception de la section 9 de la source (√n groupes, O(1) ou polylog lignes par groupe mesuré, ordre O(√n)) n’existe pas sur 𝓕(λ₀) pour n grand | 𝓕(λ₀), paramètres, tout type de coût | démontrée | v2 corollaire 14 |
| 10 | Dans le modèle affaibli ℳ₁ (seuls les coefficients propres sont polynomiaux), toute CNF a un schéma de coût 2^{⌈√n⌉} ; tout argument qui n’emploie des coefficients croisés que leurs valeurs point par point s’arrête à √n | ℳ₁ | démontrée | v2 proposition 15 |
| 11 | L’argument du théorème 13, avec des familles produit à probabilité uniforme, ne peut pas minorer max(S̄, ρ̄, q̄) au-delà de l’ordre n^{2/3}√log n (profil de dimensions, sans formes) | familles produit uniformes ; à lire sur les paramètres (réserve N1) | démontrée à partir d’un énoncé cité (Hoeffding 1963) | v2 proposition 16 ; C13 |
| 12 | Planchers par classe, type produit, sur 𝓕(λ₀) : p partages distincts : E ≥ min(θn/4, ⌊n/2⌋, 3θn/(4p) − 1) ; au plus une ligne par groupe : E ≥ min(θn/2, ⌊n/2⌋, 3θn/4 − 1, n^{3/4}, 3θ²n/160, (θ/16)√(3n log₂ n)) ; schémas statiques : E ≥ min(θn/8, θn/4 − 1, ⌊n/2⌋, (θ²n²/768)^{1/3}) | 𝓕(λ₀), type produit | démontrées | v2 propositions 17, 18, théorème 20, lemme de Turán ; C12 |
| 13 | Une ligne égale à la somme du groupe : deux variables ne restent ensemble hors du groupe de la clause qu’en au plus R points | modèle | démontrée | v2 proposition 19 ; C10 |
| 14 | Pour toute formule à clauses d’au plus trois littéraux et au plus trois occurrences par variable, n ≥ 2^{2^{16}} : E_DL(F) ≤ 4n(log₂ log₂ n)²/√(log₂ n) | ℚ ; les deux types de coût | démontrée à partir des acquis (cycle 93, théorème 29 ; cycle 89, théorèmes 11 (iii) et 15) | v2 proposition 21 |
| 15 | Le schéma par horaires du manuscrit est un schéma du modèle, de degré R_s − 1, statique ; ρ^min_t ≤ ρ^C_t ≤ Σ_g min(|S_{t,g}|, h·c) ≤ min(n, r·h·c) | modèle ; c = rang(I − M₀) | démontrée | v2 propositions 22 à 25 ; C9 ; auditeur E |
| 16 | Les planchers des cycles 89 et 93 minorent r·h·c, pas ρ_t ; aucune constante γ ne donne ρ^C_t ≥ γ·r·h·c_X(R_s) en général ; mais ρ^C_t ≥ c_F(R_s − 1) ≥ (θn/8)·N(X)^{−8(R_s−1)/m_s} sur 𝓕(λ₀) (horaires de variables équilibrés, r ≥ 4/θ, R_s ≤ 1 + m_s/4) | schéma par horaires, mesures du manuscrit | démontrée à partir des acquis (cycle 93, théorème 14, lemmes 23, 24) | v2 proposition 26 (i), (ii) |
| 17 | Pour toute M₀ admissible, ρ^min_t ≥ Σ_g max |U| (ensembles sans cycle d’occurrences éloignées et étrangères, variables distinctes) | schéma par horaires | démontrée | v2 proposition 30 ; C18 ; auditeur E |
| 18 | Critère linéaire : une occurrence admet une forme si et seulement s’il n’existe pas de certificat dual (λ_t ∈ W_t(o)^⊥, Σ_t t^jλ_t = 0 pour 1 ≤ j ≤ R, (Σ_tλ_t)_v ≠ 0) ; schémas par perte : forme si et seulement si au plus R points étrangers non mesurés | modèle, groupes et espaces fixés | démontrée | v2 lemmes 27, 28 ; C10, C11 |
| 19 | Sur les instances I1 à I12 et A(k, Q, R), les valeurs du tableau de la section 5 (minimum certifié de max_t ρ_t sauf I11, encadré [2, 3]) ; le modèle fait strictement mieux que le schéma par horaires, pour toute M₀ admissible, sur I1, I2, I3, I5, I6, I7, I8, I10, I11, I12 et sur toutes les A(k, Q, R) | ces instances finies, degré R, groupes et affectations fixés | démontrée par calcul exact (certificats rejoués) | v2 section 5 ; C11, C18 |
| 20 | « L’inégalité de chute de rang redonne le plancher en √n et ne le dépasse pas » (cadrage du 9 décembre, fiche `2026-12-09-blocage-hors-des-horaires-…`) | type produit, 𝓕(λ₀) | **réfutée** ; témoin : affirmation 8 (la forme fine, appliquée à des familles aléatoires et sommée sur les points, donne n^{2/3}) | v2 théorème 13 et « Erreurs et écarts réglés » |
| 21 | Conjecture E8 de l’explorateur C : il existe sur les expanseurs des schémas (non statiques) de coût 2^{o(n^{2/3})} ; la vraie valeur est Θ̃(√n) ou Θ̃(n^{2/3}) | sur 𝓕(λ₀), type produit | première partie et alternative Θ̃(√n) **réfutées** (témoin : affirmation 8) ; alternative Θ̃(n^{2/3}) **ouverte** ; pour le type DP, la conjecture reste **ouverte** | CYC-0095-C, E8 ; v2 section 6 |
| 22 | « Pour battre le schéma par horaires, E5 impose de sortir des schémas statiques » (explorateur C) | — | **réfutée** : le théorème 20 ne minore les schémas statiques que par n^{2/3}, bien au-dessous du coût du schéma par horaires ; l’inférence est sans fondement | v2 « Erreurs et trous » |
| 23 | Version 1, tableau de recoupement : constantes devant √n 0,190 (théorème 11), 0,191 (corollaire 12′), 0,093 (A) présentées comme constantes de minorants | λ₀ = 2√2 + 0,01 | **réfutée** ; témoin : valeurs exactes 0,18949… ; 0,19090… ; 0,09265… (√(2θ/3) < 0,190) | v1 section 3.1 ; v2 « Changements » ; auditeur D |
| 24 | Version 1 : « E_DL(F) ≥ … θn^{2/3}/29,07 » (terme du minimum) | — | **non démontrée, retirée** (la preuve donne θn^{2/3}/24576^{1/3} et 24576^{1/3} > 29,07 ; l’énoncé lui-même n’est pas réfuté) | v1 théorème 13 ; Lean `temoin_29_07` |
| 25 | Écart sur 𝓕(λ₀), type produit : entre θn^{2/3}/29,1 − 1 et 4n(log₂ log₂ n)²/√(log₂ n) ; question de rigidité de la section 6 | 𝓕(λ₀) | **ouverte** ; ingrédient manquant nommé (inégalité de rang conjointe ; ou formes réalisant le profil de la proposition 16) | v2 section 6 |
| 26 | Plancher au-delà de √n pour le coût de type DP ; plancher au-delà de √n sur la famille du théorème 8.3 de la source (lemme de coupe pour F⋆ manquant) ; minorant de ρ^min pour le schéma par horaires ; familles produit non uniformes ; ρ^C_t = O(c) | — | **ouvertes** | v2 tableau « Ce qui reste ouvert » |
| 27 | Plancher d’ordre n(log log n)²/log n pour le schéma par horaires facturé avec les mesures du manuscrit (ρ^C) | schéma par horaires | **conjecturée** (B ; chaîne non réécrite) | v2 proposition 26 (ii), dernière phrase |

Les affirmations 8 et 9 s’appuient sur 1, 2 et 5 ; 6 sur 2 et 5 ; 12 sur 1, 2, 5 ; 16 et 17 sur 15 ; 20 et 21 sur 8. À déclarer avec `affirmations.py dependre`.

## Objections résiduelles

- **N1 · Proposition 16 : « coût déclaré » qui n’est pas le coût du modèle.** La v2 écrit que le profil a un « coût déclaré max(s, (n/s)·d, q) », puis prend N = 3n^{1/3} et q ≈ n^{2/3}. Dans le modèle, le terme C(n, min(q, ⌊n/2⌋)) vaut alors environ 2^{(1/3)n^{2/3}log₂ n}, au-dessus de n^{2/3}√log n. La conclusion « la chaîne du théorème 13 ne peut pas dépasser n^{2/3}√log n » reste juste, car la chaîne ne minore que max(S̄, ρ̄, q̄) (elle n’emploie que E ≥ q_t). Elle vaut aussi pour le coût du modèle si l’on prend N ≈ n^{1/3}·log n points : q ≈ n^{2/3}/log n, log₂ C(n, q) ≈ n^{2/3}/3, d garde l’ordre √(s·log n). Ce que la réserve demande : **un erratum à côté**, qui dit « sur les paramètres » ou donne ce choix de N. Aucun énoncé porteur n’en dépend.
- **N2 · Renvoi au mauvais programme.** Section 0, « Marques » : « [calculé, Cx] contrôle exact du programme `experience.py` ». Les contrôles C16 à C18, et la version qui fait foi, sont dans `experience_v2.py`. Ce que la réserve demande : **une ligne dans l’erratum**.
- **N3 · Lecture asymptotique.** Le théorème 13 est démontré pour chaque formule de 𝓕(λ₀). Sa lecture « 2^{Ω(n^{2/3})} sur une famille infinie » dépend de Brito 2022 (cité, preuve non lue) ; pour λ₀ < 2√2 la famille est finie (Nilli 1991, cité, non relu). La v2 le dit. Ce que la réserve demande : **rien dans la pièce** ; au registre, inscrire 8 et 8′ séparément, avec leurs statuts.
- **N4 · Fiche du carnet à corriger.** Le cadrage du 9 décembre affirme que la chute de rang « ne dépasse pas » √n. Ce que la réserve demande : **rien dans la pièce** ; la direction corrige la fiche (affirmation 20 réfutée) et inscrit la mémoire de l’échec.

Aucune réserve ne touche une preuve.

## Ce que je n’ai pas vérifié

- Les douze instances de B par une réimplémentation indépendante : j’ai rejoué C11 et C18 (sortie identique) et relu leur logique ; mon contrôle E teste la proposition 30 sur 120 autres schémas, pas sur ces instances. Les témoins de somme de B (I6, I8, I11, I12) ne sont rejoués par personne.
- Les preuves des théorèmes 8.1 et 8.3 de la source ; Brito 2022 ; Nilli 1991 ; Hoeffding 1963 (classique). Le manuscrit d’OpenAI, seulement à travers l’énoncé.
- La proposition 26 (ii) au-delà de la preuve du théorème 14 du cycle 93 (le lemme 13 de ce cycle, partition à faible diamètre, n’est pas relu).
- Les sorties de A (46 instances, « ρ^C_t entre 0,8c et 2c ») : non rejouées, marquées [ouvert] dans la v2.

## Références

- Dias 2026 — F. Dias, Y. Lima, « Limits and Constants of OpenAI’s Claimed ETH Refutation », arXiv:2611.00517v1 (31 octobre 2026). Sections 5, 5.1, 5.2, 6, 8, 9 relues par l’auditeur sur la version HTML, formules dans leur TeX. Prépublication.
- Brito 2022 — G. Brito, I. Dumitriu, K. D. Harris, « Spectral gap in random bipartite biregular graphs and applications », Combinatorics, Probability and Computing 31 (2022). Non relu.
- Nilli 1991 — A. Nilli, « On the second eigenvalue of a graph », Discrete Mathematics 91 (1991). Non relu.
- Hoeffding 1963 — W. Hoeffding, « Probability inequalities for sums of bounded random variables ». Non relu.
- OpenAI 2026 — « The Exponential Time Hypothesis is False », révision du 25 octobre 2026, à travers l’énoncé seulement.
- Carnet : [v2](../DRAFTS/CYC-0095-v2.md), [v1](../DRAFTS/CYC-0095.md), [critique](CYC-0095-critique.md), [réponse](CYC-0095-reponse.md), [formalisation](../../06_LEAN/CYC-0095/formalisation.md), [CYC-0093 v2](../DRAFTS/CYC-0093-v2.md) et son [errata](../DRAFTS/CYC-0093-v2-errata.md), [CYC-0089 v2](../DRAFTS/CYC-0089-v2.md), l’[énoncé figé](../../01_PROBLEM/cycle-0095/spec.md).

Verdict — accepté avec réserves (N1 et N2 : un erratum à côté ; N3 et N4 : rien dans la pièce, à traiter au registre et dans la fiche du 9 décembre). Le plancher θn^{2/3}/29,1 − 1 du théorème 13 est démontré pour le coût de type produit, sur 𝓕(λ₀), sur ℚ.

Niveau proposé — 3 pour le cycle. Question 1 : 3. Question 2 (la borne, théorèmes 11 et 13) : 3 ; la lecture asymptotique s’appuie sur Brito 2022, cité. Question 3 : 3. Question 4 : réussie, calcul rejoué et certifié (fait fini, exhaustivité établie par le minorant du lemme 4 et des témoins exacts). Question 5 : 2 (réponse partielle, obstacle nommé). Pas de niveau 4 : aucune cible Lean figée, et Lean ne couvre que l’arithmétique.
