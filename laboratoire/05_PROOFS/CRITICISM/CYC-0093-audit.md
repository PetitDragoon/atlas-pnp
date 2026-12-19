# CYC-0093 · Audit de la démonstration, version 2

Auditeur (agent Claude Opus, contexte neuf, distinct du rédacteur, du contradicteur et du formaliseur), 8 décembre 2026. Pièce auditée : [CYC-0093-v2](../DRAFTS/CYC-0093-v2.md). Énoncé de référence : [spec.md](../../01_PROBLEM/cycle-0093/spec.md). Les notes de la direction n’ont pas été lues.

## Questions et réponses

**Le résultat tient-il ?** Oui. J’ai relu chaque preuve de la version 2 et refait les constantes. Je n’ai trouvé aucune erreur. Mes contrôles exacts (rang minimal sur 𝔽₂ et 𝔽₃, probabilités exactes de la partition) ne trouvent aucune violation. Les trois énoncés cités sont conformes aux sources, relues par moi sur des pages HTML.

**Quel niveau ?** Niveau 3 pour le cycle et pour chacune des quatre questions. Le niveau 4 est exclu : aucune cible Lean n’a été figée, et Lean ne couvre que le cœur combinatoire du lemme 1 et la partie déterministe du lemme 13.

**Quelles réserves ?** Quatre, aucune bloquante (N1 à N4). Le statut « publié » d’Arora 2008 repose sur la ligne de bibliographie, pas sur la notice arXiv. Les résumés de tête omettent les seuils en n. Les théorèmes 16 et 27 n’ont aucune constante chiffrée. Le plancher « sans source » emprunte Brito 2022 pour l’existence d’une famille infinie. Aucune ne demande de nouvelle version.

## Pièces examinées

- Énoncé figé, en entier.
- Démonstration v2, en entier (617 lignes). Version 1 consultée pour les phrases corrigées.
- Critique (O1 à O8) et réponse du rédacteur, en entier.
- Rapport du formaliseur et `SansCycle.lean` (SHA-256 `af027cb44659bf78d6029eab28e37967122c54ecde79c13449f7cb06cd1ca62b`, identique à celui du rapport).
- Expériences : `experience_v2.py` et sa sortie, compte rendu `CYC-0093-experience-v2.md`, `contradicteur/tests_adverses.py` et sa sortie.
- Cycle 89 : démonstration v2 (théorèmes 3, 4, 11, 12, 14, 15), errata.
- `QUALITY_GATES.md`.
- Sources, relues par moi : ar5iv de math/0508154 (Arora 2008, théorème 3.1), ar5iv de 1804.07808 (Brito 2022, théorème 4), arXiv HTML de 2410.21931v3 (Chang 2024, définition 2 et théorème 3), notices arXiv de math/0508154 et 2410.21931.

## Vérification par énoncé

| Énoncé de la v2 | Verdict | Comment vérifié |
|---|---|---|
| Lemme 1 (ensemble sans cycle élargi) et remarques (a) à (c) | juste | Relu. Un arc u → w dans U(ψ) force ψ(a_w) > ψ(a_u). La diagonale est nulle sur U(ψ), et la condition d’ordre en w = u donne dist ≥ R. Lean recompilé : `arc_croit`, `sans_cycle`, `diagonale_exclue`, `colonnes_U`. Contrôle A1 : plus grand ensemble sans cycle ≤ rang minimal exact sur 𝔽₂ et 𝔽₃, 661 cas. |
| Corollaire 2 (potentiel lipschitzien sur S(X)) | juste | Relu ; `potentiel_dans_U`. |
| Lemme 3 (identité de la moyenne, tirages I et E) | juste | Relu : C(r − 2, k − 1)/C(r, k) = k(r − k)/(r(r − 1)) = π_r. |
| Théorème 4 (borne additive, tout corps) | juste | Relu. A1 : ⌈max des deux sommes⌉ ≤ rang minimal exact sur 𝔽₂ et 𝔽₃. |
| Lemme 5 (monotonie de ρ₂) | juste | Identité ρ₂(m + 1, R) − ρ₂(m, R) = ¼(P[S = m + R − 1] − P[S = m + R]) refaite à la main. |
| Lemme 6 (queue) | juste | (a) et (c) : théorème 4 (b), (c) du cycle 89 avec Q = m, relus ; majorant par KL ≥ 2(q − ½)². |
| Proposition 7 (seuil 8R², 9/104) | juste | E Z⁴ = pδ + 3p²δ(δ − 1), p ≥ ½ pour les deux tirages, Paley–Zygmund ; A3 en fractions. |
| Lemme 8, corollaire 9 | juste | Σ_g p² ≤ max p ≤ 2/r ; m − R + 1 > m/2 ≥ Q/12 ; ⌈91/6⌉ = 16 (A3). |
| Proposition 10 (ordre uniforme) | juste | Probabilité 1/(1 + |B ∩ A|), car a_u ∉ B(d_u, R − 1). Égalité sur les codes. A1. |
| Proposition 11 (i) à (iv) | juste | (ii) : dist(d_S, a_{S′}) = R − 2|S′ ∖ S|. (iii) : motif interdit 3(R − 1) < 3R − 2, glouton, x(2x + 1) = |U|. (iv) : rayons ⌊(R − 1)/2⌋ et rang de [[I, I], [I, I]]. |
| Lemme 12 (type négatif) | juste | ‖ψ(x) − ψ(y)‖² = dist(x, y). |
| Lemme 13 (protection) | juste | (ii) : premier point de B(x, β + ρ), uniforme à β fixé. (iii) : identité intégrale, Jensen, croissance de f ; β − ρ ≥ 0. A2, méthode distincte de C5, C15 et T1 : 284 cas exacts, rapport minimal 2,41. |
| Théorème 14 et corollaire 14′ | juste | Séparation presque sûre (diamètre ≤ 2β < Δ), ordre indépendant (facteur ½), m_s ≥ R. A2 : espérance exacte de |U(ψ)| ≥ la borne, 120 cas, rapport minimal 1,000. A1 : borne ≤ rang minimal exact. 14′ : R ≤ sQ/4 ≤ m_s/4 et (R − 1)/m_s ≤ t/s ; s/(8 ln N) ≤ s/4 pour N ≥ 2. |
| Remarque 15 (partition de Miller, réparée) | juste | Conditionnement par les décalages des autres centres, absence de mémoire, deux cas t_c ≥ 0 et t_c < 0. Constantes : ½((2N)^{−8(R−1)/(sQ)} − 1/(4N)) ≥ ¼(2N)^{−8(R−1)/(sQ)} si 8(R − 1) ≤ sQ. Le contradicteur l’avait relue vite ; je la confirme. |
| Théorème 16 [à partir d’Arora 2008] | juste | Énoncé relu (section suivante). y = a_u, x = d_u, Δ = 16sQ ; φ_U = min(dist(·, U), R) entière et 1-lipschitzienne sur S(X) ; base absorbée dans C_e. |
| Théorème 17 [conditionnel à Chang 2024] | déduction juste ; statut conditionnel correct | Quasi-symétrie (¼, ½) vérifiée ; β = 4^{−2α} ; λβτ = R ; rapport de boules ≤ N ; P^τ indépendante de λ et de la paire, comme dans la source. |
| Proposition 18 | juste, sur ℚ, pour s ≤ ½ | (i) : A7 (1 120 couples). (ii) : théorème 12 (iii) du cycle 89 avec Q = k, √k ≤ R′ ≤ k. (iii) : symétrie de Bin(k, ½). |
| Propositions 19, 20, 21 | justes | E cosh(ηY) ≤ cosh η ≤ e^{η²/2} ; clique à R = Q pair, N = C(R, R/2) ; sous-code R-séparé (A1, cas R-séparés). |
| Lemme 22 (mélange et coupe) | juste | B𝟙 = 3𝟙, 𝟙ᵀB = 3𝟙ᵀ, B(𝟙^⊥) ⊂ 𝟙^⊥, Cauchy–Schwarz. A4 : Heawood, BᵀB = 2I + J exact, accord maximal exhaustif pour r = 2 à 7. |
| Lemmes 23, 24, 25 | justes | Somme sur t ; tiroirs ; h se simplifie ; (S2) avec q = 0, q ≥ n et l’arrondi y > 3t − 1/n. |
| Théorème 26 (plancher sans théorème de séparation) | juste | Refait étape par étape. c_θ/κ² = 584,8/θ > 584 ; max (ln Λ)⁴/Λ = 256/e⁴ = 4,689 ; Λ_ε ≤ 2 ln n < 2Λ ; marge (3/32 − 2/32)θ ln Λ/Λ ≥ 1/n ; √Λ ≥ ln Λ. Seuil : log₂ n ≥ 12 pour θ ≈ 0,0539, ≥ 8 pour θ = 1 − √2/3 (A3, et monotone jusqu’à 299). |
| Théorème 27 [à partir d’Arora 2008] | juste | (3/2)·log₂ 3 = 2,3774 ≥ 2,377 ; y₀ = 10θ/(C_e√Λ) ; g(y₀) = y₀ log₂(C_e√Λ/(5θ)) ≥ y₀·¼ log₂ Λ si Λ ≥ (5θ/C_e)⁴. Seuil n_A non chiffré. |
| Théorème 28 [conditionnel à Chang 2024] | déduction juste | Troisième hypothèse ⇒ ln(K/ε²) > ½ ln Λ ; 1/34 = 0,02941 < 0,03033 (marge 9,2·10⁻⁴) ; ε_C = (βθ/(8 ln 2))(ln Λ)^{3/2}/√Λ. |
| Théorème 29 (majoration, toute formule) | juste, sur ℚ (ou 𝔽_p, p impair ≥ R) | Tourniquet : (N₀/r)⌈n/N₀⌉ ≤ 2n/r car N₀ ≤ D ≤ n. Glouton : 3W/T < N₀, h ≤ T + 2. 9/N₀ + 3 ≤ 7,5 ≤ 0,03·256. Restriction principale et |X| ≤ D. (Q6) du cycle 89 relu : 4 = 1 + 2 + 1, devient 4,505. κ₁ = 7,93049, κ₁/2 + 4,505/256 = 3,98284 (A3). A6 : construction rejouée, h = T + 2 atteint deux fois. |
| Proposition 30 (clauses disjointes) | juste | r = max(2, ⌊n/3⌋) ; charge ≤ n/r + 3 ≤ 2n/r pour n ≥ 6 ; q = 0, c = 0. A5 : n = 1 à 80. |
| Proposition 31 (un seul horaire de clause) | juste | c_X = |B′| exactement (A1, cas à horaire unique, sur 𝔽₂ et 𝔽₃). Coût : 2√(log₂3/3) = 1,4537 ; ⌊3nt⌋ ≥ ⌊n/2⌋ si t > 1/6. |
| Proposition 32 (cas peuplé retrouvé) | juste | Le contradicteur n’avait pas rejoué (P5), (P6). Je les ai relus dans le cycle 89 : ils n’emploient que r ≥ 2/ε, R/Q < (ε + 1/n)/3 et n ≥ 2^16, qui tiennent ici ((S2) donne y ≤ ε). (P2) devient 1/Q ≥ 2 log₂ r/(ℓ + log₂ 3) ; q ≥ 1 vient de Q ≤ (ℓ + log₂ 3)/2. Constantes 5,2097 ; 6,8474 ; 9,873 ; 1,177 (A3). |

## Objections et réponses

| | Objection | Levée ? | Ce que j’ai vérifié |
|---|---|---|---|
| O1 | Chang 2024 est une prépublication | oui | Notice arXiv relue : v3 du 11 mars 2025, aucun champ « Journal-ref ». Les théorèmes 17 et 28 portent la marque « conditionnel » (§ 3.4, § 4.5). Ils sont exclus des réponses R2 (b) et Q3. « Questions et réponses », § 4.6, § 5, « Portée » : écart démontré log log n, écart √(log log n) sous condition seulement. |
| O2 | Lemme 13 ≠ lemme 3.1 de Mendel 2007 | oui | Paragraphe « Attribution » réécrit ; identifiant cs/0511084 ; aucun emploi logique. Le lemme 13 est démontré à part ; je l’ai relu et testé (A2). |
| O3 | C13 confond log₂ n et log₂ log₂ n | oui | `experience_v2.py` rejoué : grille en ℓ = log₂ n, seuil 12 (θ ≈ 0,0539) et 8 (θ = 1 − √2/3). A3 recalcule les mêmes seuils et ε_T = 1,254·10⁻³ (log₂ n = 16), 6,15·10⁻⁶ (log₂ log₂ n = 16). Les deux phrases du § 4.3 et de « Portée » sont corrigées. |
| O4 | Proposition 30 hors du modèle pour n = 3, 4, 5 | oui | r = max(2, ⌊n/3⌋) ; A5, n = 1 à 80. |
| O5 | Conséquence de la proposition 18 pour s ≤ ½ seulement | oui | (iii) énoncé pour s ≤ ½ ; « Conséquences » restreintes ; s > ½ classé ouvert (point 4). |
| O6 | Marge du théorème 28 | oui | n ≥ 34/(…) ; marge recalculée 9,18·10⁻⁴ (A3). |
| O7 | Forme en t = R/Q | oui | Corollaire 14′, preuve relue. |
| O8 | Phrase de portée ambiguë | oui | « Portée » : « dans le modèle déclaré, aucun choix d’horaires ne donne E\*_libre = O(n^{1−δ}) […] sur 𝓕(λ₀) ; cela ne dit rien des algorithmes de comptage hors de ce modèle ». |
| F1 | Condition dist ≥ R redondante | oui | Lemme 1 (a) ; `diagonale_exclue` recompilé. |
| F2 | Ordre strict quelconque | oui | Lemme 1 (b). |
| F3 | Lemme 13 (ii) : seules l’inégalité triangulaire et la symétrie servent | oui | Dit au § 3.2 et au § 7 ; Lean (`protection`) est en distances entières, ce qui suffit au théorème 14 (distances de Hamming entières, ρ = R − 1 entier). |
| F4 | Dire ce que Lean vérifie | oui | § 7 conforme à la sortie que j’ai obtenue (même liste d’axiomes, déclaration par déclaration). |
| R1 | « r = 2 seul r » (trouvée par le rédacteur) | oui | Exemple limite « r = 2 » restreint à r ≤ 8, m ≤ 30. |

## Énoncés cités

| Source | Relu par moi | Forme employée | Conformité |
|---|---|---|---|
| Arora 2008, théorème 3.1 (ar5iv math/0508154) | Il existe C ≥ 1 et 0 < p < ½ ; pour tout espace métrique de type négatif (Y, d) à n points et tout Δ > 0, il existe une loi μ sur les parties U ⊆ Y telle que, pour tous x, y avec d(x, y) ≥ Δ/16, μ{U : y ∈ U et d(x, U) ≥ Δ/(C√log n)} ≥ p. Type négatif : (X, √d) isométrique à une partie d’un espace euclidien. Preuve intitulée « Proof (sketch) », détails renvoyés à la version longue de Lee. Base du logarithme non précisée. | Théorème 16 (et 27) : (S(X), dist), n = N, Δ = 16sQ, y = a_u, x = d_u, C_e = C/√ln b | Conforme, quantificateurs compris : C, p universels ; μ dépend de Y et de Δ, pas de la paire. Statut : la notice arXiv n’a pas de « Journal-ref » ; la parution (J. Amer. Math. Soc. 21, 2008) vient de la bibliographie du carnet et n’est pas vérifiée ici (réserve N1). |
| Brito 2022, théorème 4 (ar5iv 1804.07808) | 𝒢(n, m, d₁, d₂) : loi uniforme sur les graphes bipartis birégulières **simples**. (i) : η = λ₂(A) ≤ √(d₁ − 1) + √(d₂ − 1) + ε′_n asymptotiquement presque sûrement, ε′_n → 0. Convention d₁ ≥ d₂, qui n’exclut pas d₁ = d₂ ; degrés fixés, n → ∞ dans le texte. | Existence, pour tout n assez grand, de formules de 𝓕(λ₀), λ₀ > 2√2 | Conforme. λ₂ de l’adjacence du graphe biparti est σ₂(B). La simplicité correspond à trois variables distinctes par clause. Référence de revue non vérifiée ici (absente de la page ar5iv). |
| Chang 2024, définition 2 et théorème 3 (arXiv HTML 2410.21931v3) | α > 1 universel ; 0 < s, ε ≤ ½, β = s^{α/ε} ; espace fini (s, ε)-quasi-symétriquement hilbertien, μ non dégénérée (0 < μ(B(x, r)) < ∞ pour r > 0), boules fermées ; pour tout τ > 0, une loi ℙ^τ sur les parties non vides ; pour tout 0 < λ ≤ ½ et tous x, y avec d(x, y) ≥ τ : ℙ^τ[d(y, Z) ≥ λβτ et x ∈ Z] ≳ (μ(B(y, 19βτ))/μ(B(y, βτ)))^{−λ²}, constante universelle. | Théorème 17 (et 28), x = a_u, y = d_u, τ = sQ, mesure de comptage | Conforme. Prépublication : aucune référence de revue. Preuve non lue (ni par moi, ni par personne dans le cycle). |

**Les trois statuts sont bien distingués dans la v2.** Démontrés sans source : lemmes 1 à 13, théorèmes 4 et 14, corollaire 14′, propositions 7 à 11 et 18 à 21, lemmes 22 à 25, théorèmes 26 (par formule) et 29, propositions 30 à 32. Démontrés à partir d’un théorème publié cité : théorèmes 16 et 27 (Arora 2008), et l’existence d’une suite infinie dans 𝓕(λ₀) (Brito 2022). Conditionnels à une prépublication : théorèmes 17 et 28 seulement. Aucun énoncé démontré ne dépend de Chang 2024 : j’ai vérifié que les théorèmes 26, 27 et 29 et la proposition 32 n’invoquent ni le théorème 17 ni le théorème 28.

## Calculs indépendants

Programme : `laboratoire/07_EXPERIMENTS/CYC-0093/auditeur/controles_auditeur.py` (bibliothèque standard, graines fixes 93001 à 93006). Sortie : `sortie_controles_auditeur.txt`. Écrit sans lire le code du rédacteur ni celui du contradicteur. 28 vérifications, aucun échec, 13,5 s, Python 3.14.8.

| | Contrôle | Nature | Résultat |
|---|---|---|---|
| A1 | **Rang minimal exact sur 𝔽₂ et sur 𝔽₃**, par énumération de toutes les matrices admissibles (support ≤ 13 sur 𝔽₂, ≤ 8 sur 𝔽₃), sur des X aléatoires, à peu d’horaires, ou à horaire de clause unique (r = 2, 3 ; Q = 3 à 5 ; R = 1 à 3) | exact (borne du théorème 14 en flottant) | 661 cas. Théorème 4, proposition 10, théorème 14 (tous les s = j/Q de la plage), proposition 21 ≤ plus grand ensemble sans cycle ≤ rang minimal exact. Proposition 31 exacte. Le plus grand ensemble sans cycle égale le rang minimal dans les 661 cas. Ce contrôle teste directement « sur tout corps » en caractéristique positive, ce que ni C4 ni T2 ne faisaient. |
| A2 | Lemme 13 (iii) et théorème 14 par une méthode distincte : β intégré entre ses points de rupture, toutes les permutations ; pour le théorème 14, espérance exacte de \|U(ψ)\| avec la loi exacte de l’ordre des morceaux (1/(k + 1) si la boule touche k morceaux distincts de celui de a) | exact, comparaison finale en flottant | 284 cas pour le lemme 13, rapport minimal 2,41 ; 120 cas pour le théorème 14, rapport minimal 1,000 (atteint à R = 1). |
| A3 | Constantes des théorèmes 26 à 29, propositions 7, 31, 32, corollaire 9 ; seuils du théorème 26 pour trois valeurs de θ | flottant ; fractions pour la proposition 7 | Toutes justes. Seuils : log₂ n ≥ 12 (θ ≈ 0,0539), ≥ 8 (θ = 1 − √2/3), ≥ 9 (θ = ⅓, Petersen). |
| A4 | Lemme 22 sur Heawood, accord maximal exhaustif, r = 2 à 7 | exact | Aucune violation. Peu discriminant à r petit (borne > M). |
| A5 | Proposition 30, n = 1 à 80, partages aléatoires en groupes de 1 à 3 | exact | r ≥ 2, équilibre, q = 0, 2n/r ≤ 8. |
| A6 | Théorème 29, construction rejouée avec le premier d admissible, formules aléatoires et adverses (trois variables de même horaire) | exact | Équilibre tenu ; h ≤ T + 2 partout, avec égalité dans deux cas. |
| A7 | Proposition 18 (i), renumérotation | exact | 1 120 couples, aucun écart. |

Recalcul à la main du témoin d’O3 : à log₂ n = 10, θ ≈ 0,05387, Λ = ln 2048 = 7,625, 32Λ/(θ ln Λ) ≈ 2 230 > 1 024. L’hypothèse de la v1 était donc fausse en ce point.

## Rejeu des pièces

- `experience_v2.py` : relancé ; 39 vérifications « OK », aucun échec, 42,5 s (70 s annoncées, machine différente). Sortie identique à `sortie_experience_v2.txt` hors lignes de durée (`diff` vide).
- `contradicteur/tests_adverses.py` : relancé ; 26 s ; sortie identique à `sortie_tests_adverses.txt` hors durée. Ses deux « échecs » sont les témoins voulus d’O3 et d’O4, qui portent sur la version 1.
- `SansCycle.lean` : compilé depuis `laboratoire/06_LEAN/CYC-0093/` avec `../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true SansCycle.lean`. Binaire : Lean 4.24.0, commit 797c613e, SHA-256 `9544be237d91099efe1db8cb97d0c359fa13aa94f565e9972bfb8b63abbcb437`. Code de sortie 0, 2,7 s. Recherche `sorry|admit|native_decide|decide +kernel|axiom|unsafe|implemented_by|extern` : aucune occurrence. 26 `#print axioms` : la sortie est mot pour mot celle du rapport. Neuf déclarations sans axiome ; les autres emploient au plus `propext`, `Quot.sound`, `Classical.choice`.
- Correspondance Lean (lue, non figée) : `colonnes_independantes` montre que la sous-matrice principale de I − M sur une liste sans répétition a un noyau nul, sur tout anneau commutatif ; c’est plus fort que « colonnes libres » et donne rang ≥ |l| sur un corps, pas sur un anneau quelconque (le rang n’est pas défini en Lean). `protection_donne_U` conclut à la forme forte de C (tout horaire proche), qui entraîne la forme du lemme 1 (`fort_dans_U`). Aucune hypothèse du texte n’est omise dans les déclarations formalisées ; toute la partie probabiliste et la question 3 sont hors de Lean, comme le dit le § 7.

## Portée exacte

**Ce que le cycle établit.**

1. Sur tout corps, pour tout ensemble fini X d’étiquettes : une borne additive par les distances propres (théorème 4), une borne par le nombre d’horaires sans source, ½·N^{−8t/s}·|Far_s(X)| pour t = R/Q ≤ s/4 (corollaire 14′), et, à partir d’Arora 2008, une fraction p de |Far_s(X)| jusqu’à t = 16s/(C_e√ln N), avec C_e et p non chiffrés (théorème 16).
2. Sur ℚ (ou 𝔽_p, p impair ≥ ⌈R/b⌉) et pour s ≤ ½ : l’échelle 1/√log N ne peut pas être dépassée d’un ordre (proposition 18).
3. Dans le modèle de coût à horaires libres de l’énoncé, pris tel quel, avec le terme (2|X| + 1)^{r·h·c} appliqué à toute M₀ admissible : pour chaque formule F ∈ 𝓕(λ₀) avec n ≥ 32Λ/(θ ln Λ), E\*_libre(F) ≥ (θ/(32 ln 2))·n·(ln ln 2n)²/ln 2n (théorème 26) ; avec Arora 2008 et n ≥ n_A, E\*_libre(F) ≥ (5θ/(2C_e ln 2))·n·ln ln 2n/√ln 2n (théorème 27) ; pour toute formule du modèle et n ≥ 2^{2^16}, E\*_libre(F) ≤ 4n(log₂ log₂ n)²/√(log₂ n), sur ℚ (théorème 29).
4. L’existence d’une infinité de formules dans 𝓕(λ₀) vient de Brito 2022 (publié, preuve non lue) pour λ₀ > 2√2. Sans lui, la famille contient Heawood (n = 7) et le double revêtement de Petersen (n = 10), sur lesquels les planchers asymptotiques sont vides.

**Ce qu’il n’établit pas.** Il ne dit rien des algorithmes réels, ni des schémas hors du modèle de coût (autre loi de coût, autre nombre de lignes que r·h·c, mesures non partagées). Il ne dit rien des formules sans expansion : la proposition 30 en donne de faciles. Il ne dit rien de l’hypothèse du temps exponentiel ni de P contre NP. Les théorèmes 16 et 27 n’ont pas de seuil numérique. L’écart √(log log n) n’est obtenu que sous la condition Chang 2024. Les majorants valent sur ℚ, pas sur 𝔽₂.

**Phrases qui affirment davantage.** Je n’en ai trouvé aucune sur un algorithme réel, sur P contre NP ni sur l’ETH. Deux formulations des résumés sont plus larges que les théorèmes, faute de seuil (réserve N2) :
- les « Questions et réponses » et la « Comparaison » (§ 4.6) énoncent les planchers et le majorant sans leurs seuils en n ;
- la « Comparaison » écrit « E\*_libre ≤ … » sur 𝓕(λ₀) sans rappeler que le majorant est sur ℚ.

Le corps du texte les donne partout correctement.

## Affirmations à inscrire au registre

| | Énoncé court | Domaine | Statut proposé | Pièces |
|---|---|---|---|---|
| A-1 | Si ψ est une clé et U(ψ) = { u : dist(a_u, d_u) ≥ R, ψ(a_u) < ψ(y) pour tout y ∈ B(d_u, R − 1) ∩ A(X) }, alors c_X(R) ≥ \|U(ψ)\|. | tout X fini, tout corps ; ψ dans un ordre strict quelconque | démontrée (cœur combinatoire compilé en Lean, sans le pas « rang ») | v2 lemme 1 ; `SansCycle.lean` ; C2 ; A1 |
| A-2 | c_X(R) ≥ ⌈max(Σ_u ρ₂(m_u, R), Σ_u ρ_{π_r}(m_u, R))⌉, m_u = dist(a_u, d_u). | tout X, tout corps | démontrée | théorème 4 ; C1, C4 ; A1 |
| A-3 | c_X(R) ≥ (1/12)·#{u : dist(a_u, d_u) ≥ 8R²} ; queue e^{−R²/(m−R+1)}/(2√m) ≤ ρ₂(m, R) ≤ e^{−R²/m}. | tout X, tout corps ; 1 ≤ R ≤ m | démontrée | lemme 6, proposition 7 ; C3 ; A3 |
| A-4 | K équilibré, r ≥ 3, 1 ≤ R ≤ ⌈Q/6⌉/2 : c_{K×K}(R) ≥ \|K\|²·e^{−12R²/Q}/(10√⌈Q/6⌉) (réponse à l’obligation O1 du cycle 89). | tout corps | démontrée | lemme 8, corollaire 9 ; C14 |
| A-5 | Aucune borne fonction de R et des distances propres ne dépasse ⌈\|X\|/C(R, ⌊R/2⌋)⌉ quand toutes les distances valent R ; au-delà de 3R − 2, c_X ≥ √(\|U\|/2) − ¼. | tout corps | démontrée | proposition 11 ; C7 |
| A-6 | Sans source : pour t = R/Q ≤ s/4, c_X(R) ≥ ½·N(X)^{−8t/s}·\|Far_s(X)\| ; fraction ≥ 1/(2e) tant que t ≤ s/(8 ln N). | tout X, tout corps, toute métrique pour le lemme 13 | démontrée | lemme 13, théorème 14, corollaire 14′ ; C5, C6, C15, T1, T2 ; A1, A2 |
| A-7 | c_X(R) ≥ p·\|Far_s(X)\| pour 1 ≤ R ≤ 16sQ/(C_e√ln N), avec C_e, p universels non chiffrés. | tout X, tout corps | démontrée à partir d’un théorème publié cité (Arora 2008, th. 3.1 ; preuve esquissée dans l’article ; parution relevée dans la bibliographie, non sur arXiv) | théorème 16 ; énoncé relu par l’auditeur |
| A-8 | c_X(R) ≥ κ₀·N^{−(R/(βsQ))²}·\|Far_s(X)\| pour R ≤ βsQ/2, β = 4^{−2α}. | tout X, tout corps | conditionnelle à une prépublication (Chang 2024, th. 3) | théorème 17 |
| A-9 | Sur le cube binaire recopié, pour s ≤ ½ et √k ≤ ⌈R/b⌉ ≤ k : c_X(tQ)/\|Far_s\| ≤ 2·N^{−t²/(4 ln 2)} ; donc l’échelle 1/√log N est optimale à constante près. | ℚ, ou 𝔽_p p impair ≥ ⌈R/b⌉ ; s ≤ ½ | démontrée | proposition 18 ; C8 ; A7 |
| A-10 | Tout tirage aveugle symétrique par positions donne au plus N²·e^{−t²Q/2} sur le cube recopié : la borne additive ne répond pas à la question 2. | — | démontrée | proposition 19 ; C8 |
| A-11 | Lemme de coupe : pour F ∈ 𝓕(λ₀) et des horaires de variables équilibrés, au moins (1 − 2/r − σ₂/3)·M occurrences sont en désaccord à chaque position. | formules (3, 3)-birégulières, σ₂ ≤ λ₀ < 3 | démontrée | lemmes 22 à 24 ; C9, C10 ; A4 |
| A-12 | Pour F ∈ 𝓕(λ₀), n ≥ 2 et n ≥ 32Λ/(θ ln Λ) : E\*_libre(F) ≥ (θ/(32 ln 2))·n·(ln ln 2n)²/ln 2n. | modèle de coût de l’énoncé, tout corps, toute M₀ admissible | démontrée (par formule) ; l’infinité de la famille est démontrée à partir de Brito 2022 (publié) | théorème 26 ; C13 ; A3 |
| A-13 | Pour F ∈ 𝓕(λ₀) et n ≥ n_A(C_e, p, θ) : E\*_libre(F) ≥ (5θ/(2C_e ln 2))·n·ln ln 2n/√ln 2n. | même modèle | démontrée à partir d’un théorème publié cité (Arora 2008 ; Brito 2022 pour la famille) | théorème 27 |
| A-14 | Pour F ∈ 𝓕(λ₀) et n ≥ n_C : E\*_libre(F) ≥ (βθ/(8 ln 2))·n·(ln ln 2n)^{3/2}/√ln 2n. | même modèle | conditionnelle à une prépublication (Chang 2024) | théorème 28 |
| A-15 | Pour toute formule du modèle et n ≥ 2^{2^16} : E\*_libre(F) ≤ 4n(log₂ log₂ n)²/√(log₂ n), par une construction (tourniquet, glouton, h ≤ 9,03·n/D) sans peupler toutes les étiquettes. | sur ℚ (ou 𝔽_p, p impair ≥ R) | démontrée | théorème 29 ; C12, C13, T4 ; A3, A6 |
| A-16 | Écart démontré au sens de l’énoncé sur 𝓕(λ₀) entre plancher et majorant : facteur d’ordre log log n (√log n sans théorème de séparation). | même modèle, n assez grand, seuil non chiffré | démontrée à partir d’un théorème publié cité (A-13 et A-15) | § 4.6, § 5 |
| A-17 | Clauses deux à deux disjointes : E\*_libre(F) ≤ log₂(2(3n + 1)·max(2, ⌊n/3⌋)) + 8 ; aucun plancher en n^{1−o(1)} ne vaut pour toute formule. | tout n ≥ 1 | démontrée | proposition 30 (v2) ; C11 ; A5 |
| A-18 | Si toutes les clauses ont le même horaire d : c_X(R) = #{u : dist(a_u, d) ≥ R} ; et E ≥ n − log₂(n + 1) si chaque variable a une occurrence. | tout corps | démontrée | proposition 31 ; C11 ; A1 |
| A-19 | Si le choix libre peuple toutes les étiquettes, E ≥ n·min(1/50, ε₀′(ℓ)), ε₀′ ≈ 1,18·λ²/√ℓ : l’ordre n(log log n)²/√log n est retrouvé. | n ≥ 2^16, tout corps | démontrée (reprise du théorème 14 du cycle 89) | proposition 32 ; A3 |
| Réf-1 | (v1) « r = ⌊n/3⌋ convient pour tout n ≥ 3 » dans la proposition 30. | — | réfutée ; témoin n = 3 (r = 1 sort du modèle) | critique O4, T6 |
| Réf-2 | (v1) « l’hypothèse du théorème 26 tient pour log₂ n ≥ 10 » (θ ≈ 0,0539). | — | réfutée ; témoin log₂ n = 10 : il faut n ≥ 2 230 > 1 024 | critique O3, T5 ; A3 |
| Réf-3 | (v1) « ε_T ≈ 6·10⁻⁶ à log₂ n = 16 ». | — | réfutée ; témoin : ε_T = 1,254·10⁻³ à log₂ n = 16 (6·10⁻⁶ correspond à log₂ log₂ n = 16) | O3 ; A3 |
| Réf-4 | (v1) « le lemme 13 est le lemme 3.1 de Mendel 2007, preuve comprise ». | — | réfutée ; témoin : la source a t ≤ Δ/8, exposant 16t/Δ, rapport \|B(x, Δ/8)\|/\|B(x, Δ)\| | O2 |
| Ouv-1 | Une fraction N^{−O(t²/(s² log r))} de \|Far_s\| pour des horaires de variables équilibrés (ou une construction de rang N^{−Θ(t²)}), qui fermerait l’écart. | — | ouverte | § 5 point 1 |
| Ouv-2 | Une décroissance N^{−O(t²)} au-delà de t ≍ 1/√log N, publiée ou démontrée ici. | — | ouverte (Chang 2024 la donnerait) | § 5 points 1, 3 |
| Ouv-3 | Optimalité de l’échelle 1/√log N pour s > ½. | — | ouverte | proposition 18, O5 |
| Ouv-4 | Question 1 au-delà de 3R − 2 : entre √(\|U\|/2) et \|U\|/2. | — | ouverte | proposition 11 (iii), (iv) |
| Ouv-5 | Domination du tirage équilibré sur le tirage indépendant pour r ≥ 3. | calculée pour r ≤ 8, m ≤ 30 | ouverte | C3 |
| Ouv-6 | Majorants et plafonds en caractéristique 2. | — | ouverte | § 5 point 6 |
| Ouv-7 | Une borne uniforme en N^{−O(t²/s²)}·\|Far_s\| entre t = βs/2 et t = s. | — | ouverte | proposition 20 |

## Objections résiduelles

- **N1 — Statut « publié » d’Arora 2008.** La notice arXiv de math/0508154 n’a pas de « Journal-ref ». La parution en revue vient de la ligne de bibliographie du carnet, et je ne l’ai pas vérifiée sur une page de l’éditeur. De plus, la preuve du théorème 3.1 n’est qu’esquissée dans l’article ; les détails sont renvoyés à la version longue de Lee 2005, en PDF, non ouverte. La v2 le dit. *Demande :* rien dans la démonstration. Au registre, inscrire A-7, A-13 et A-16 avec la mention « parution relevée dans la bibliographie ; preuve esquissée ». Vérifier la parution sur une page HTML de l’éditeur à la prochaine occasion.
- **N2 — Seuils absents des résumés.** Les « Questions et réponses » et la « Comparaison » (§ 4.6) citent les théorèmes 26, 27 et 29 sans leurs seuils : n ≥ 32Λ/(θ ln Λ) ; n ≥ n_A, non chiffré ; n ≥ 2^{2^16}. Ils ne rappellent pas non plus que le majorant est sur ℚ. *Demande :* un erratum à côté, d’une ligne ; pas de nouvelle version.
- **N3 — Constantes non chiffrées.** Les théorèmes 16 et 27 dépendent de C et p, non chiffrés ; l’« écart démontré log log n » vaut à partir d’un n_A inconnu. Seul le théorème 26 est entièrement chiffré. *Demande :* rien ; le dire au bilan (déjà au § 5, point 2).
- **N4 — Dépendance du plancher sans source à Brito 2022.** Pour chaque formule, le théorème 26 est démontré sans source. En revanche, la phrase de portée « aucun choix d’horaires ne donne E\*_libre = O(n^{1−δ}) sur 𝓕(λ₀) » demande une suite infinie de formules, donc Brito 2022 (publié, preuve non lue) ou une autre famille d’expanseurs bipartis 3-réguliers. La v2 le dit au § 4.3. *Demande :* rien ; à l’inscription, A-12 porte la double mention.

Verdict — accepté avec réserves (N1 à N4 ; aucune ne demande de nouvelle version ; N2 demande un erratum à côté).

Niveau proposé — 3 pour le cycle. Question 1 : 3. Question 2 : 3 (sans source, et à partir d’Arora 2008, publié). Question 3 : 3 (théorème 26 sans théorème de séparation, théorème 27 à partir d’Arora 2008, théorème 29). Question 4 : 3 (reste et ingrédient nommés). Les théorèmes 17 et 28 sont des déductions justes mais conditionnelles ; ils ne comptent pas pour le niveau. Niveau 4 exclu : aucune cible figée, et Lean ne couvre que le cœur combinatoire.

## Ce que je n’ai pas vérifié

- Les preuves d’Arora 2008 (esquissée ; Lee 2005 en PDF seulement), de Chang 2024 et de Brito 2022.
- La parution en revue d’Arora 2008 et de Brito 2022 (notices arXiv et ar5iv sans référence de revue pour le premier, page ar5iv sans référence pour le second).
- L’asymptotique de la proposition 32 et des théorèmes 26 à 29 au-delà des grilles calculées : elle repose sur ma relecture.
- Les explorations A, B, C et la confrontation, dont la v2 corrige des erreurs : je ne les ai pas ouvertes. Mon jugement porte sur la v2, qui se lit seule.
- Le lemme 22 sur le double revêtement de Petersen : je ne l’ai pas rejoué (C9 le fait).

## Références

- Arora 2008 — S. Arora, J. R. Lee, A. Naor, « Euclidean distortion and the sparsest cut », arXiv:math/0508154 ; théorème 3.1 relu sur ar5iv.
- Brito 2022 — G. Brito, I. Dumitriu, K. D. Harris, « Spectral gap in random bipartite biregular graphs and applications », arXiv:1804.07808 ; théorème 4 relu sur ar5iv.
- Chang 2024 — A. Chang, A. Naor, K. Ren, « Random zero sets with local growth guarantees », arXiv:2410.21931 v3 ; définition 2 et théorème 3 relus sur arXiv HTML ; prépublication.
- Mendel 2007 — M. Mendel, A. Naor, arXiv:cs/0511084 ; attribution, non relue par l’auditeur.
- Lee 2005 — version longue citée par Arora 2008 ; non lue.
- Pièces du carnet : [énoncé](../../01_PROBLEM/cycle-0093/spec.md), [démonstration v2](../DRAFTS/CYC-0093-v2.md), [critique](CYC-0093-critique.md), [réponse](CYC-0093-reponse.md), [formalisation](../../06_LEAN/CYC-0093/formalisation.md), [démonstration v2 du cycle 89](../DRAFTS/CYC-0089-v2.md) et [errata](../DRAFTS/CYC-0089-v2-errata.md).
