# CYC-0097 · Réponse du rédacteur à la critique

Rédacteur du cycle (redacteur-cyc97, modèle claude-opus-5-5), 15 décembre 2026. Pièces : la [critique du contradicteur](CYC-0097-critique.md), lue en entier, et les sorties de ses programmes (`CYC-0097-temoins/sortie_t1.txt` à `sortie_t5.txt`) ; la [démonstration déposée](../DRAFTS/CYC-0097.md), version 1, non modifiée ; la [version 2](../DRAFTS/CYC-0097-v2.md) ; le rapport d'[expérience](../../07_EXPERIMENTS/CYC-0097/experience.md) ; la [formalisation](../../06_LEAN/CYC-0097/formalisation.md). Contrôle propre : `laboratoire/07_EXPERIMENTS/CYC-0097/redacteur/v2_controles.py` (sortie `sortie_v2.txt`).

## Questions et réponses

**Une objection change-t-elle les mathématiques ?** Non. Les dix objections sont acceptées, une en partie (O1). Aucune ne touche une étape de preuve. Les deux objections « à corriger » portent sur l'attribution d'une hypothèse (O1) et sur une convention de comptage (O5).

**Sur quoi la version 2 donne-t-elle tort, en partie, au contradicteur ?** Sur un point d'O1 : l'absorption par 0 sert aussi dans l'identité de 3-SAT quand F a une clause vide (P_F ⊗ 0 = 0). La critique la limitait à L0.9 et à la construction de 1.6. Ses 38 tables ne contredisent rien : elles testent « F satisfaisable ⇒ G_F ≠ H », pas l'identité G_F = H d'une formule à clause vide.

**Que dit l'expérience, et la formalisation ?** L'expérience confirme toutes les valeurs, et rend exhaustif le cas n = 3 de 𝒫(ℤ₄). Elle corrige un compte que la version 1 reprenait de A : la récurrence de A coûte 10n − 5 portes, non « environ 8n ». La formalisation démontre l'irrédondance sous une hypothèse plus faible ; le lemme 1.1 est réénoncé ainsi.

## Réponse point par point

**O1 · Absorption par 0. Acceptée en partie, corrigée.**
- *Vérifié.*
  - L0.6 : 0 ≤ 0 ⊗ 0 ≤ 0 ⊗ 1 = 0 (L0.1, L0.2), donc 0 ⊗ 0 = 0 ; les produits d'éléments de {0, 1} restent dans {0, 1}. L'absorption ne sert pas.
  - L0.8 : pour a ∉ Av(R), on bascule une coordonnée éteinte i ; par L0.2 facteur par facteur, u_a(z^R) ≤ u_b(z^R), d'où u_a² ≤ u_a u_b ≤ H(z^R) et a ∉ D(z^R). H(z^R) ≤ H(z) par L0.2. L'argument du contradicteur est juste ; il est repris.
  - L0.9 et le premier tiret de 1.6 emploient l'absorption (u_a ⊗ 0 = 0 avec les rails (1, 0)). Je n'ai pas de preuve sans elle.
- *Ajout.* L'identité 6.2 l'emploie aussi quand B_F = ∅ (clause vide) : P_F ⊗ Q_F = P_F ⊗ 0 doit valoir 0. Sans absorption, G_F = H ⊕ P_F ⊗ 0 peut différer de H. Les autres développements de 6.1 et 6.2 portent sur des sommes non vides (A_F n'est jamais vide). C'est la partie que la critique n'avait pas.
- *Version 2.* L0.6 et L0.8 réécrits sans absorption (§ 0) ; paragraphe « Où sert l'absorption par 0 » après L0.9 ; remarque dans 1.6, 6.1, 6.2 et 6.6 ; colonne « 0 absorbant » dans le tableau ; ligne dans « Ce qui n'est pas démontré » (L0.9 et ρ ≥ min(2, ν) sans absorption : ouvert). Conventions : « 0 absorbant (0 ⊗ x = 0) », avec renvoi au § 0. L0.3 est renommé « absorption par une somme » pour éviter la confusion.

**O2 · Idempotence pour les circuits de P_F et Q_F. Acceptée, corrigée.**
- *Vérifié.* Le développement de P_F rencontre chaque a ∈ A_F une fois ; les motifs « première occurrence vraie » partitionnent ceux de Q_C. L'idempotence ne sert ni à l'un ni à l'autre. Elle sert au circuit de H (2.3) et à l'extraction 6.4.
- *Version 2.* 6.1 le dit ; le tableau scinde la ligne en « circuits de P_F et Q_F », « circuit de G_F » et « 6.4 extraction ».

**O3 · Restitution sans symétrie. Acceptée, corrigée.**
- *Témoins refaits à la main.*
  - 𝔹, n = 1, 𝒵 = {(0, 1)}, q = 1. ⊥ et δ₀ donnent la même valeur, donc leurs succès somment à 1 au plus : valeur exacte 1/2. Or L₁ = 1/3 (M₁ = 1, M′₁ = 2) ; ici ε* = 1/2.
  - 𝔹, n = 2, 𝒵 = {le point cohérent de 11}, q = 2. ⊥, δ₀₀, δ₀₁, δ₁₀ ne sont jamais séparés : valeur exacte 3/4, atteinte par une réponse uniforme sur ces quatre. Or L₂ = 3/5 et ε* = 1/2. C'est le cas « N = 4, D = {1}, q = 2 » du contradicteur, réalisé dans 𝔹.
  - Les 105 cas sur 400 du contradicteur ne sont pas refaits.
- *Version 2.* Partie 4, point 1, et 4.3 : « sans symétrie, ce n'est pas la valeur en général », avec ces deux témoins ; même phrase dans « Ce qui n'est pas démontré ».

**O4 · Coût optimal en tests. Acceptée, corrigée.**
- *Vérifié.* Dans une chaîne, tester la racine puis l'enfant 0 à chaque niveau suffit : n + 1 tests, ce qui atteint la minoration. Le compte « exact » de la version 1 est celui du procédé.
- *Version 2.* Partie 2, point 2, et 2.2 : « coût de ce procédé, pas le coût optimal », avec l'exemple de la chaîne ; « pour n ≥ 2 » placé sur le compte d'opérations ; ligne dans « Ce qui n'est pas démontré ».

**O5 · Sens de v. Acceptée, corrigée.**
- *Témoin refait.* F = (x₀) avec {x₀, x₁} déclarées : deux affectations satisfaisantes, |A_F ∩ B_F| = 1. Dans 6.4, une variable sans occurrence a Φ_x^1 = Φ_x^0 = 1 (produit vide) et son test est inutile.
- *Version 2.* Partie 6 : v est le nombre de variables qui ont au moins une occurrence. 6.2 donne la convention, la bijection pour ces v variables et la correspondance 2^w pour 1 avec w variables déclarées sans occurrence. 6.4 dit qu'une telle variable reçoit une valeur quelconque sans test. La satisfaisabilité n'est pas touchée.

**O6 · Calculabilité de ρ(S). Acceptée, corrigée.**
- *Version 2.* 1.9 : on ne sait pas calculer ρ(S), même pour S fini ; une énumération à n fixé n'en donne qu'une minoration ; ν(S) se calcule pour S fini. Même ligne dans « Ce qui n'est pas démontré ». L'observation sur 𝒫(ℤ₅) est confirmée par l'expérience (ν = 3, max |D| = 2 pour n = 2 et 3 exhaustif, n = 4 réduit). Elle est rangée avec 𝒫(ℤ₆) et 𝒫(ℤ₇) comme calcul, sans énoncé général (1.7).

**O7 · Multiplicativité nécessaire à la détermination. Acceptée, corrigée.**
- *Témoin refait.* Les trois applications φ_j(∅) = 0, φ_j({j}) = 1, φ_j(x) = 2 sinon, vers la chaîne 0 < 1 < 2, respectent ⊕, séparent Π₃ et ne respectent pas ⊗ (`v2_controles.py`). La détermination échoue en z = ({0}, {1}).
- *Version 2.* Partie 2, point 5, et 2.5 : sous (b), la multiplicativité est nécessaire à la détermination, alors qu'elle ne l'est pas à la borne. Le tableau note « nécessaires ».

**O8 · Phrase de tête de la partie 7. Acceptée, corrigée.**
- *Version 2.* « Les énoncés 3.2 à 3.7, 4.3, 4.4, 5.2 et 5.3 valent pour tout prolongement ; 4.5 et 4.6 sont propres à f̂. » 7.0 ajoute que leurs analogues pour les variantes ne sont pas écrits. Ligne dans « Ce qui n'est pas démontré ».

**O9 · Portée en bits. Acceptée, corrigée.**
- *Vérifié.* Dans 7.3, les rails ont jusqu'à 2^{n−1} + 1 bits. Avec des éléments de b bits, une évaluation rend au plus b bits, d'où au moins N/b évaluations pour lire f. Dans l'exemple « ν infini », H(z) a de l'ordre de N² éléments.
- *Version 2.* Remarques dans 1.6 et 7.3 ; puce « Portée » de « Ce qui n'est pas démontré ». L'exemple ℤ_max de 7.2 (O(n) bits) n'est pas touché.

**O10 · « K pour K morphismes ». Acceptée, corrigée.**
- *Version 2.* Questions et réponses : « au plus K ».

## Formalisation et lemme 1.1

Le lemme 1.1 peut être énoncé sous l'hypothèse de `Cyc97.SAI.irredondance`, et la version 2 le fait. L'énoncé : pour tout h ∈ S et toute famille finie (u_b), si u_a² ≰ h et u_a u_b ≤ h pour tout b ≠ a (produits pris dans cet ordre, pour ce seul a), alors u_a ≰ ⊕_{b≠a} u_b.

La preuve écrite n'utilisait déjà que cela : L0.2 à gauche, la distributivité de u_a sur la somme, et L0.3. Elle n'emploie ni la commutativité, ni la forme produit des u_b, ni l'absorption par 0. L'application à D(z) prend h = H(z) et tire les hypothèses de L0.4 et L0.5. La différence avec Lean est de forme : la famille y est indexée par une liste quelconque.

## Expérience intégrée

Ces calculs sont cités comme « calculé par l'expérience », sans énoncé général tiré d'eux :
- 𝒫(ℤ₄), n = 3 : exhaustif, 16 777 216 points, aucun |D| = 3 (1.7).
- 𝒫(ℤ₅), 𝒫(ℤ₆), 𝒫(ℤ₇) : ν atteint pour m = 6 seulement, aux n calculés (1.7).
- Le compte 7n − 5, égal à H dans le semi-anneau libre pour n ≤ 7, et le compte 10n − 5 de la récurrence de A (2.3).
- Les 120 semi-anneaux à au plus 5 éléments (valeurs témoins).
- Les 9 552 extractions de 3-SAT (6.4).

## Remarque sur une sortie du contradicteur

La première ligne de `sortie_t5.txt` imprime « commutatif ? True » pour les matrices booléennes 2 × 2. Ce semi-anneau n'est pas commutatif : avec E₁₁ la matrice de seul coefficient non nul en (1, 1) et E₁₂ celle de seul coefficient non nul en (1, 2), on a E₁₁E₁₂ = E₁₂ et E₁₂E₁₁ = 0. Ses autres conclusions sur ce semi-anneau (récurrence de H fausse, circuits factorisés faux, reste juste) sont celles qu'on attend d'un produit non commutatif. Je n'ai pas lu son code ; l'indicateur imprimé est probablement fautif. Cela ne change aucune objection.

## Ce qui reste non démontré après la version 2

- Une description intrinsèque de ρ(S), et son calcul pour S fini.
- Une preuve à la main de la liste des triplets admissibles de 𝒫(ℤ₄).
- La non-atteinte de ν dans 𝒫(ℤ₅) et 𝒫(ℤ₇) pour tout n.
- Le coût optimal en tests du calcul de D(z), et l'optimalité de 7n − 5.
- Une formule fermée pour M_q ; la valeur de la restitution sans symétrie ; l'apport de l'adaptativité quand 𝒵 = S²ⁿ.
- L0.9 et ρ ≥ min(2, ν) sans absorption par 0.
- Les analogues de 4.5 et 4.6 pour les variantes de la partie 7.
- Le cas non commutatif.
- La mesurabilité au-delà de l'hypothèse posée.
- La dualité forte κ_q = 1/τ*, jamais utilisée.
