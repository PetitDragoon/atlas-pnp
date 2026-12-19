# CYC-0096 · Audit

Auditeur du cycle (auditeur-cyc96, modèle claude-opus-5-5, contexte neuf), 12 décembre 2026. Je n'ai écrit aucune autre pièce du cycle : ni exploration, ni démonstration, ni expérience, ni critique, ni formalisation.
- **Lu en entier :** `QUALITY_GATES.md`, l'énoncé figé, les notes de la direction, la démonstration déposée (v1), la critique, la réponse du rédacteur, la version 2, le rapport d'expérience et la formalisation. J'ai comparé v1 et v2 par `diff`.
- **Consulté pour la correspondance :** la confrontation, le dossier de littérature et le relevé des énoncés des deux fichiers Lean.
- **Mon code :** il est neuf, en Python 3 standard, dans [`07_EXPERIMENTS/CYC-0096/audit/`](../../07_EXPERIMENTS/CYC-0096/audit/). J'ai recompilé les deux fichiers Lean sur une copie hors du dépôt, avec le noyau fixé.
- **Rejoué sans le modifier :** le programme du rédacteur, sur la v2.
- **Aucune** opération git, aucun téléchargement, aucune requête réseau, aucun code tiers, aucune écriture dans `memoire/` ni au registre.

## Questions et réponses

**Le théorème « D_F(T) = 3d hors de la caractéristique 2, 2d en caractéristique 2 » tient-il ?** Oui. J'ai relu à la main chaque étape de la v2 : graduation, minorant (deux preuves), transport, certificats de base, lemme de la quadrique, faisceaux 2 × 2 × 2, lemme de contraction et fin de la preuve. Aucune ne contient d'erreur. Mon propre code confirme les pièces finies :
- les trois certificats recopiés dans la v2 ;
- le témoin T/2 sur ℚ, contrôlé sur tous les monômes ;
- 923 contractions du lemme 7.1 sur six corps ;
- le parcours exhaustif des 2¹⁶ tenseurs 2⁴ de 𝔽₂, où chaque issue « rang ≤ 2 » reçoit une décomposition explicite sur 𝔽₄.

**Les cinq objections sont-elles traitées ?** Oui. L'objection 1 est correctement corrigée aux trois endroits indiqués :
- le théorème 5.1 de Xie 2026, énoncé sur ℂ, est **confirmé** ;
- seule l'extension à 𝔽₂, posée par l'énoncé figé, est réfutée ;
- le lemme A.1 « cesse d'être valable » en caractéristique 2 sans être faux dans son cadre.

Les mathématiques de la v1 sont justes. La v2 les complète sur deux points (lemme 3.1, énoncé du lemme 7.1) et remplace un argument juste par un argument plus court.

**Quel niveau ?** Niveau 3 pour le théorème, ses deux corollaires et le lemme de contraction, avec la v2 pour texte validé (SHA-256 `f6a28fd1…20a0`) et l'errata de cet audit. Le niveau 4 est exclu : aucune cible Lean n'a été figée. Lean vérifie les identités finies et le cœur algébrique du minorant, pas la chaîne entière. C'est un résultat local sur un système polynomial précis, et non un pas sur P contre NP.

## Ce que le carnet savait déjà

Requêtes du 12 décembre 2026, depuis la racine du projet :
- `memoire.py mots "tenseur W contraction aplatissements"` : une seule fiche contient tous les mots, le blocage 3-SAT du 7 décembre (piste T3, dégénérescences), sans rapport avec la classification.
- `mots_sens.py -k 10 "Le degré du Nullstellensatz des équations de décomposition tensorielle en deux termes vaut-il 3d, et tombe-t-il en caractéristique 2 ?"`.
  - Résultats, dans l'ordre : le cadrage T2 (« Corrections après l'étape 0 »), la fiche de Kunisky et Yu, le cadrage T1, la veille OpenAI 193, la fiche des Mycielski généralisés, le blocage « une borne qui tombe », la fiche de fond 69, le blocage des blocs écart, la méthode polynomiale, la veille 299.
  - **Le carnet savait :** l'ordre 2 au degré 6 (Kunisky et Yu 2026, degré 2r + 2) ; le passage du minorant à 𝔽_p pour p > 2, donné comme inférence du lecteur ; le degré 8 avec axiomes booléens (remarque 1.9 de Kunisky).
- `mots_sens.py -k 10 "Un tenseur dont tous les aplatissements sont de rang au plus 2 mais de rang 3 est-il un tenseur tangent W, en caractéristique positive ?"`.
  - Résultats : le cadrage T2, la piste T3, Kunisky et Yu, les méta-mathématiques des bornes de circuits algébriques, le tenseur de clause, les veilles 348, 067 et 379, la fiche de fond 16, les seuils de la contraction pour 3-SAT.
  - **Aucune fiche** n'énonce la classification des tenseurs à aplatissements de rang ≤ 2 en caractéristique p, ni la valeur 2d en caractéristique 2.

Lues : la section « Corrections après l'étape 0 » du cadrage T2, et la section « Questions et réponses » de la fiche de Kunisky et Yu. Elles ne contredisent rien de la v2. Le degré 2r + 2 de Kunisky et Yu pour les matrices redonne 6 pour r = 2 et 10 pour I₅ à quatre termes, conformément au § « Ce qui reste ouvert » de la v2.

## Pièces examinées

Empreintes recalculées le 12 décembre 2026 et comparées au journal (`labo.py journal CYC-0096`). Toutes les pièces déposées coïncident avec leur événement.

| Pièce | SHA-256 | Journal |
|---|---|---|
| `01_PROBLEM/cycle-0096/spec.md` | `6512ba256cf3158d267d696ec28a88384f04211d12fabc8e976476cf092c5e2e` | 3060, identique |
| `01_PROBLEM/cycle-0096/carte.md` | `9bdec36764577890a63cf343058d933f7cdf048a7ea948964248df939884af27` | 3065, identique |
| `02_LITERATURE/CYC-0096-litterature.md` | `9a62cb2e407b9fffae7c76d33803d54338b52ef7a5d226d062c474190d331344` | 3063, identique |
| `03_EXPLORATION/CYC-0096-confrontation.md` | `18b1c7144bbd24356fd6934920d68becb5e7897197d8cd55cd45dab907d17788` | 3072, identique |
| `05_PROOFS/DRAFTS/CYC-0096.md` (v1, déposée) | `ed56770e739f530042fc23daf0fd5a32c000fbc3a799143bce9bc5ec90da5af0` | 3078, identique |
| `05_PROOFS/DRAFTS/CYC-0096-v2.md` (**texte validé**, avec l'errata) | `f6a28fd1d80e823e8de1dba935713a426b526514b02cb4a2541a90a2c15220a0` | non déposé |
| `05_PROOFS/CRITICISM/CYC-0096-critique.md` | `f585f52492c006986cb2c8d11de4880654c1705c34b9467462116df967785485` | 3081, identique |
| `05_PROOFS/CRITICISM/CYC-0096-reponse.md` | `03d10f2b34530c60fa28d0b03cb3d7a889decbcf572889dfcb7c8d9c007d9ad8` | non déposé |
| `07_EXPERIMENTS/CYC-0096/experience.md` | `f9b6aa2657c91400b320d8c8f130f9d899415d5a1b4356e78f565718b960a16d` | 3079, identique |
| `06_LEAN/CYC-0096/Degre.lean` | `73c23a207d0e322228c3e548889ec453cf8dd9ae66ace733127ba544b36e2a23` | 3082, identique |
| `06_LEAN/CYC-0096/Temoins.lean` | `f977856170b4e107fd0a1e43d52fbca068eff7b454800585178298b0dc20cd54` | non déposé |
| `06_LEAN/CYC-0096/formalisation.md` | `9dd54e343c86b10fd692f1fb039b3c912f80a12606a1c71e368d211a93971f61` | 3084, identique |
| `audit/audit96.py` (auditeur) | `b685876644bf4c0908d00a8af9225701b2c7b2f0fcb8f95c3c6d67c2cb719797` | — |
| `audit/sortie_audit.txt` (auditeur) | `1472d654c3003374ae9b818b5b444d5d4046aba46c58b4a11433f5d49ce0d46d` | — |
| `audit/lean_recompilation.txt` (auditeur) | `3f17448c41d5137500c24c11da21cfe7b97c3134e5f238369e067b13988dec3f` | — |

## 1. Hypothèses et correspondance avec l'énoncé figé

**Conventions.** La v2 recopie celles de l'énoncé, sans en ajouter.
- Les variables V^{(t)}_{a,i}, i ∈ {1, 2}, sont libres, sans axiome booléen ni axiome de corps.
- f_J = Q_{1,J} + Q_{2,J} − T_J.
- Le degré d'un certificat est max deg(g_J f_J), **multiplicateurs compris** ; le degré des seuls multiplicateurs est donné à part (D − d).
- Le rang et le rang limite sont pris sur F̄.
- Il y a exactement deux termes.

Mon code construit les f_J depuis la définition de l'énoncé, et non depuis les programmes du cycle. Lean fait de même (`eqn`, `eqns`).

**Réponses aux questions.**
- *Question 1.* La réponse est complète.
  - Vrai sur ℚ et sur 𝔽_p pour tout p impair, avec une preuve indépendante.
  - Faux sur 𝔽₂ : D_{𝔽₂}(W) = 6 ≠ 9, avec certificat exact et minorant justifié (corollaire 1.4).
  - L'étape de Xie qui ne passe pas en caractéristique 2 est nommée (lemme A.1, division par 2). C'est la « réponse partielle » prévue par l'énoncé, formulée sans attribuer l'erreur à Xie.
- *Question 2.* La v2 donne des valeurs exactes sur W complété et sur S, au même format, et un énoncé général démontré : le corollaire 1, sur tout corps.
- *Question 3.* Les six témoins ont leur valeur sur les six corps. Le premier p > 10⁶ retenu est 1 000 003 ; je l'ai contrôlé premier par divisions d'essai. Pour chaque case :
  - un certificat exact : les blocs du § 4, et des certificats transportés, vérifiés par programme et par Lean pour W complété, S, ⟨3⟩ et W₄ ;
  - un minorant : le témoin rationnel T/2, de dénominateur 2, qui est exactement le « témoin dual rationnel » demandé pour ℚ ; sur 𝔽₂, le corollaire 1.4.
- *Question 4 (facultative).* Une conjecture appuyée sur des données, sans preuve.

**Valeurs du tableau du corollaire 2 et de l'expérience.** Les 36 cases du tableau coïncident avec le tableau de l'expérience :
- 6, 9, 9, 9, 9 et 12 sur ℚ, 𝔽₃, 𝔽₅, 𝔽₇ et 𝔽₁₀₀₀₀₀₃ ;
- 4, 6, 6, 6, 6 et 8 sur 𝔽₂.

Les nombres de couples du § 2 (4 095 pour I₃, 49 504 pour W) sont ceux de l'expérience et ceux de mon rejeu. Les données r ≥ 3 du § « Ce qui reste ouvert » sont celles du tableau facultatif de l'expérience : I₄ vaut 6, 6, 8, 8, 8 et 8 ; I₅ vaut 8 sur 𝔽₂, 6 sur 𝔽₃, et au moins 10 sur 𝔽₅ et 𝔽₇.

Une différence de statut, sans écart de valeur, concerne le majorant 10 de I₅ sur 𝔽₅ et 𝔽₇.
- L'expérience le **cite** (Kunisky et Yu 2026).
- La v2 le **démontre** par l'argument du § 4.1 : la matrice des Q_{1,J} + ⋯ + Q_{4,J} est un produit 5 × 4 · 4 × 5, donc det(I₅ + F) = 0 dans ℤ[V], et le développement donne un certificat entier de degré 10.

J'ai refait cet argument : il est juste.

**Certificats recopiés, programmes et Lean.** Mon programme lit les trois blocs « CERTIFICAT … FIN » **dans le fichier de la v2**. Il les compare ensuite multiplicateur par multiplicateur :
- aux fichiers de C (`W_p0_K2.json`, `W_p2_K1.json`, `I3_p2_K1.json`) : identité exacte, sur ℤ pour le bloc de degré 9 et modulo 2 pour les deux autres ;
- aux listes `gW9`, `gW6` et `gI4` de `Degre.lean` : mêmes termes, et commentaires identiques caractère pour caractère aux lignes de la v2.

Le formaliseur a lu la v1. Les blocs n'ont pas changé en v2 (`diff`), et le contrôle porte sur la v2. Un fait de plus, vérifié ici : le bloc « W F2 6 » est **exactement** la réduction modulo 2 du bloc « W Z 9 ». Les deux certificats de W sur 𝔽₂ cités par la v2 n'en font donc qu'un.

**Hypothèses ajoutées.** Aucune. Les résultats de caractéristique 0 cités par Xie (Landsberg et Manivel 2004, Raicu 2012, Ballico et Bernardi 2013) ne servent pas à la preuve. Le rang exact de W_d sur ℂ est cité, non lu, et n'intervient pas.

## 2. Relecture de la v2

### 2.1 Lemmes 1.1 à 1.3 et corollaire 1.4 (graduation) : justes
- **Lemme 1.1.** Les inconnues sont les coefficients des g_J sur les monômes de degré ≤ D − d, puisque deg f_J = d exactement. Le système est à coefficients dans F, et la solvabilité se lit sur des rangs, invariants par extension.
- **Lemme 1.2.**
  - Q_{i,J} a pour classe E_i, nulle dans Γ ; 1 est de classe 0. Chaque f_J est donc homogène de classe 0.
  - La composante de classe 0 de Σ g_J f_J est Σ g_J⁰ f_J.
  - « Classe nulle ⟺ δ_{t,i} = k_i pour tout t » est exact.
  - La factorisation en k₁ facteurs Q_{1,·} et k₂ facteurs Q_{2,·} se fait mode par mode.
- **Lemme 1.3 et corollaire 1.4.** Un multiplicateur équilibré de degré ≤ d − 1 est constant. Les monômes Q_{1,J} et Q_{2,J′} sont deux à deux distincts. Le degré minimal est donc un multiple de d, au moins 2d.

### 2.2 Proposition 2.1 (minorant 3d, car ≠ 2) : juste, deux preuves
- **Première preuve (niveau 1).** Les monômes équilibrés de bidegré (1, 0) sont exactement les Q_{1,K}. J'ai refait les identifications :
  - Q_{1,K}Q_{2,J} provient de C[J,K] et de C′[K,J], d'où C′ = −Cᵀ ;
  - Q_{1,K} donne c = CᵀT ; Q_{2,K} donne c = C′ᵀT = −CT ;
  - le terme constant donne −Tᵀc = 1.

  D'où Tᵀ(C + Cᵀ)T = 2TᵀCT = 0 et TᵀCT = −1, donc 2 = 0. Les monômes Q_{1,K}Q_{1,J}, dont l'écriture n'est pas unique, ne servent pas, à raison. `obstruction_niveau1` (Lean) vérifie ce cœur algébrique sur tout anneau commutatif où 2 ≠ 0.
- **Seconde preuve (témoin L).** L est bien définie : un monôme Q_{1,K}Q_{2,J} détermine K et J. L'analyse des cas couvre tous les monômes m de degré ≤ 2d − 1, **sans graduation**. Un terme de m·f_J tombe dans le support seulement si m = 1 ou m = Q_{i,K}, et les trois cas restants s'annulent. Rejoué ici exhaustivement (§ 4).

### 2.3 Lemme 3.1 (transport) et corollaire 3.2 : justes
- φ(Q′_{i,b}) = Σ_α A[b,α] Q_{i,J(α)}, donc φ(f′_b) = Σ_α A[b,α] f_{J(α)}.
- Le compte des degrés est exact : un monôme équilibré de bidegré (k₁, k₂) porte k₁ + k₂ variables X^{(s)} dans chaque bloc, et son image est de degré (k₁ + k₂)·Σ_s |P_s| = (k₁ + k₂)d.
- La v2 cite maintenant le corollaire 1.4 pour passer au minimum, et traite D(T′) = ∞ (objection 2).
- La nécessité de l'équilibre, signalée au § 3, est éprouvée par le contradicteur : un certificat déséquilibré, transporté, atteint le degré 14 au lieu de 12.

C'est exactement la fragilité que les notes de la direction relevaient chez Xie (« δ(T) ≤ (n/k) δ(S) quand k ne divise pas n »). La graduation la lève.

### 2.4 Certificats de base et lemme de la quadrique (§ 4) : justes
- **§ 4.1.** M = U′V′ᵀ est de rang ≤ 2, donc det M = 0 dans ℤ[V]. det(I + F) = Σ_S det F_{S,S} vaut dans tout anneau commutatif. Les produits sont de degré 2|S| ≤ 6. Lean vérifie le certificat obtenu (`I3_det_egal`, `I3_Z_degre6`).
- **§ 4.3, identité (∗).** Je l'ai refaite :
  - q(M) = B(U, W′), puisque q(U) = q(W′) = 0 ;
  - B(U, W′) = B(U, T) + B(U, F) − 2q(U) ;
  - d'où q(T) = B(U, T) + B(U, F) − q(F) − B(T, F), en toute caractéristique.
- **§ 4.4, I₃.** B(I₃, y) = Σ_{a<b}(y_aa + y_bb) = 2 tr y, et q(I₃) = 3.
- **§ 4.4, W.** Chaque terme x_{ε_s}x_{ε_t} − x_{111}x_{ε_st} est l'opposé du mineur de l'aplatissement ({s} | reste), sur les lignes J_s = 1, 2 et les colonnes « tout à 1 » et « 2 en t ». B(W, y) = 2(y_{ε₁} + y_{ε₂} + y_{ε₃}) et q(W) = 3.
- **Remarque B(T, T) = 2q(T).** Elle explique pourquoi la construction n'existe qu'en caractéristique 2. C'est cohérent avec la proposition 2.1.

### 2.5 Proposition 5.1 (cas A) : juste
(A₁ ⊗ A₂)(T^♭) = M₀⁻¹ S_R M S_Cᵀ = M₀⁻¹ M_{R,C} = I₃. Le lemme 3.1 avec m = 2 transporte le certificat de degré 6 = 3·2, ou 4 = 2·2 sur 𝔽₂. Le rang d'un aplatissement est le même sur F et sur F̄.

### 2.6 Lemmes 6.1 à 6.3 : justes
- **6.1 (d).** J'ai recalculé N · [[0, I_s], [I_r, −X″]] = I_{r+s}, tailles comprises. `rang_blocs` (Lean) le vérifie sur tout anneau commutatif.
- **6.2 (a).** p ≡ 0 force M₁, M₂ et M₁ + M₂ de rang 1, puis x₂ ∥ x₁ ou y₂ ∥ y₁. Cela contredit la concision.
- **6.2 (b).** Le changement de tranche est correct : A au mode 1 et B au mode 2 donnent AMBᵀ. Valeurs propres distinctes : T est de rang ≤ 2. Valeur propre double : Z² = 0, Z ≠ 0 ; la base (Zv, v) donne E₁₂, puis W après l'échange e₁ ↔ e₂ au mode 2.
- **6.3.** E₁₂ serait diagonalisable. L'argument vaut sur tout corps.

Mon programme suit ces étapes à la lettre et vérifie (G₁ ⊗ G₂ ⊗ G₃)T = W à chaque appel.

### 2.7 Lemme 7.1 (contraction, toute caractéristique) : juste
- **Étape 0.**
  - T = (⊗ι_t)T̃, et T et T̃ sont chacun image de l'autre.
  - Un mode de dimension 1 se supprime sans changer le rang ni les aplatissements.
  - La récurrence n'atteint jamais l'ordre 2, car une matrice dont l'aplatissement est de rang ≤ 2 est de rang ≤ 2.
- **Étape 1, u = 1.**
  - L'aplatissement par mode s vaut C^{(s)} ⊗ vec(M)ᵀ, de rang rang C^{(s)} = 2.
  - L'aplatissement ({1, s} | …) vaut M ⊗ C^{(s)}, de rang 4.
  - Contradiction. C'est l'argument du contradicteur ; celui de la v1 était juste aussi.
- **Étape 2.** Après changement de base aux modes 1 et 2, l'aplatissement ({1, s} | …) devient diag(C₁^{(s)}, C₂^{(s)}). Chaque bloc est de rang 1 : les C_k sont de rang un, et T est de rang ≤ 2.
- **Étape 3.**
  - Le bloc [[C₁^{(s)}, C₀^{(s)}], [C₀^{(s)}, 0]] et le lemme 6.1 (d) donnent rang C₀^{(s)} = 1, donc C₀ = ⊗v_t.
  - Les formes ℓ_k donnent Λ(C₀) = v_j.
  - La coordonnée de Λ(C₁) sur w_j vaut Σ_{R′⊂R₀} γ_{R′∪{j}} = γ_{R₀∪{j}} ≠ 0, par minimalité.
  - La contraction obtenue est bien de la forme du corollaire 3.2 (b).
- **Objection 4.** L'énoncé dit maintenant ℓ_k ∘ λ_k, et λ_k pour un mode de dimension 1. C'est exact.
- **Remarque sur F au lieu de K.** Elle est juste. En caractéristique 2, λ² = det N, et λ = √det N si F est parfait.

**Remarque de l'auditeur, sans effet sur la preuve.** Sous les hypothèses du lemme, R₀ est toujours vide.
- *Dans les données.* Sur les 795 passages par l'étape 3 de mon rejeu (633 parmi les tirages, 162 dans le parcours de 𝔽₂), les coordonnées γ_R non nulles avec R ≠ ∅ ont toujours |R| = 1, et R₀ = ∅.
- *Raison* `[inférence de l'auditeur]`. On écrit le bloc C₀^{(s)} = v_s cᵀ dans la base (v, w), avec c = ⊗_{t≠s} v_t. Alors rang [[C₁^{(s)}, C₀^{(s)}], [C₀^{(s)}, 0]] = 2 + rang du mineur de C₁^{(s)} sur la ligne w_s et les colonnes β_{R′}, R′ ≠ ∅. Le rang ≤ 2 force γ_R = 0 dès que s ∈ R et |R| ≥ 2. C₁ est donc dans K·C₀ + Σ_s v ⊗ ⋯ ⊗ w_s ⊗ ⋯ ⊗ v : c'est la forme tangente de Xie, retrouvée en toute caractéristique.
- *Conséquence.* La minimalité est juste mais superflue : ℓ_k = v_k* et un j avec γ_{{j}} ≠ 0 suffisent. Une simplification possible, pas une correction.

### 2.8 Fin de la preuve et corollaires : justes
- **§ 8.** Le cas A et le cas B épuisent les tenseurs de rang > 2. Au cas B, le lemme 3.1 est appliqué sur K avec m = 3 au certificat entier de W, puis le lemme 1.1 redescend à F.
- **§ 9.1.**
  - Le mineur 3 × 3 de S vaut 1 en toute caractéristique.
  - La courbe ε⁻¹((e₁ + εe₂)^{⊗d} − e₁^{⊗d}) est polynomiale. L'argument par adhérence de Zariski, sur une droite privée d'un point, est correct sur tout corps algébriquement clos.
  - W_d se contracte sur W par e₁* sur les modes 4 à d.
- **Corollaire 1.** Il découle du théorème, puisque la valeur ne dépend que de d et de car F.

### 2.9 Objections du contradicteur
| Objection | Traitement en v2 | Avis |
|---|---|---|
| 1. Attribution à Xie | Questions et réponses, § 2 (remarque), § 8 réécrits. « Confirmé » sur ℂ ; extension vraie sur ℚ et 𝔽_p impair ; extension à 𝔽₂ fausse, « ce n'est pas une erreur de Xie ». « La seule étape **du minorant** qui exige car ≠ 2 ». Le cas B et le lemme A.3 de Xie sont cités comme usages de la caractéristique 0. | **Correct et complet.** L'annexe A (« All polynomial rings are over ℂ ») est recopiée dans le dossier de littérature et dans la critique ; je ne l'ai pas relue sur la source (pas de réseau). Reste un écho non corrigé dans une pièce déposée, la confrontation (errata 3). |
| 2. Passage au minimum, lemme 3.1 | Corollaire 1.4 cité ; cas D(T′) = ∞ traité | Correct. |
| 3. Réciproque « pas de certificat ⟹ rang ≤ 2 » | Nullstellensatz faible cité ; redémontré constructivement par le théorème | Correct. |
| 4. Formes « 0–1 » | ℓ_k ∘ λ_k, base (v_k, w_k) ; λ_k pour un mode de dimension 1 | Correct. |
| 5. Étape 1, u = 1 | Argument court adopté ; l'ancien signalé juste | Correct. |

### 2.10 Différences entre la v1 et la v2
Le `diff` relu ne contient aucune autre modification que celles-ci.
- **Mathématiques.**
  - Étape 1 (u = 1) : un argument remplacé par un autre, les deux justes.
  - Lemme 3.1 : la conclusion « D(T)/d ≤ D(T′)/m » est maintenant justifiée (corollaire 1.4, cas ∞). Dans la v1, ce passage était incomplet mais vrai.
  - Lemme 7.1 : l'énoncé précise les formes (ℓ_k ∘ λ_k). La v1 était inexacte sur ce détail, sans effet sur la preuve.
  - Définition de D_F : la réciproque est ajoutée.
  - « Ce qui reste ouvert » : le majorant 10 de I₅ sur 𝔽₅ et 𝔽₇ est ajouté comme résultat démontré. C'est un énoncé nouveau, juste.
- **Hors mathématiques.**
  - L'attribution à Xie (trois endroits).
  - Les données de l'expérience (I₅ sur 𝔽₂ = 8 au lieu de « 8 ou 10 »).
  - Deux exemples de retrait d'hypothèse (B₂).
  - Les chemins des commandes vers `CYC-0096-v2.md`.

Le théorème, les deux corollaires et les trois blocs de certificats sont identiques.

## 3. Rejeu de l'auditeur

Code : [`audit/audit96.py`](../../07_EXPERIMENTS/CYC-0096/audit/audit96.py), Python 3 standard, arithmétique exacte (entiers, `Fraction`, résidus modulo p, 𝔽₄ par table). Aucun import du code du cycle : les fichiers de C, la v2 et `Degre.lean` sont lus comme des données. Sortie complète : [`audit/sortie_audit.txt`](../../07_EXPERIMENTS/CYC-0096/audit/sortie_audit.txt).

```text
$ python3 -I -B laboratoire/07_EXPERIMENTS/CYC-0096/audit/audit96.py tout     # 5,0 s de temps réel
```

**(a) Certificats, par développement formel** (aucune évaluation en un point ; sur 𝔽₂, x² et x sont deux monômes distincts).

```text
OK bloc W Z 9 sur Z : somme = 1 ; degré max des g_J·f_J = 9 ; 28 termes ; multiplicateurs équilibrés
OK bloc W Z 9 sur F3, F5, F7, F1000003 : idem
OK bloc W Z 9 réduit mod 2 sur F2 : somme = 1 ; degré 6 ; 13 termes ; équilibré
OK bloc W F2 6 sur F2 : somme = 1 ; degré 6 ; 13 termes ; équilibré
OK bloc I3 F2 4 sur F2 : somme = 1 ; degré 4 ; 13 termes ; équilibré
OK contrôles négatifs : −2 au lieu de −4 dans g[2,2,2] → somme ≠ 1 ; bloc F2 lu sur ℤ → constante −1 ;
   x1*y1*z1 → x1²*y1*z1 dans g[1,2,2] (même fonction sur 𝔽₂) → somme ≠ 1 dans 𝔽₂[V]
OK blocs = C/certificats/W_p0_K2.json (ℤ), W_p2_K1.json et I3_p2_K1.json (mod 2)
OK gW9, gW6, gI4 de Degre.lean = blocs de la v2 (termes, et commentaires caractère pour caractère)
```

En plus : le bloc W F2 6 est égal, multiplicateur par multiplicateur, à la réduction modulo 2 du bloc W Z 9.

**(b) Témoin T/2 au degré 3d − 1, sur ℚ, sans graduation.** L(1) = 1, L(Q_{i,J}) = T_J/2, L(Q_{1,K}Q_{2,J}) = T_KT_J/2, 0 ailleurs. Tous les monômes m de degré ≤ 2d − 1 en toutes les variables, toutes les équations.

```text
OK I3 (d = 2) : 4095 couples (m, J), deg m ≤ 3, 0 violation ; exclut tout certificat de degré ≤ 5
OK I3 : à deg m ≤ 4, 27 violations (le témoin s'arrête là)
OK W (d = 3) : 49504 couples, deg m ≤ 5, 0 violation ; exclut tout certificat de degré ≤ 8
OK W : à deg m ≤ 6, 27 violations
OK même témoin réduit dans 𝔽₃ (1/2 = 2) : 0 violation pour I3 et pour W
```

Les 27 violations du cran suivant coïncident avec les « 27 échecs » du contrôle négatif de l'expérience pour W.

**(c) Lemme 7.1, programmé à neuf et appliqué à des tenseurs 2⁴ tirés au hasard** (graine 20261212).
- **Ce que suit le programme.** Il suit les étapes 0 à 3 et le lemme 6.2 tels qu'écrits : concision, suppression récursive des modes de dimension 1, regroupement, faisceau, rang un de C₀, coordonnées γ_R, R₀ minimal tiré au hasard. Il travaille dans le corps de départ, comme le permet la remarque du § 7. Il rend trois modes retenus et des formes sur les autres.
- **Contrôle.** Φ(T) = W est vérifié **sur le tenseur d'origine**.
- **Familles tirées, sur chaque corps :**
  - 40 points de l'orbite de W₄ sous GL₂⁴ ;
  - 40 de l'orbite de W ⊗ e₁, avec le mode dégénéré tiré au hasard ;
  - 40 W₄ plongés par des injections aléatoires dans le format 3 × 2 × 3 × 2 ;
  - 8 points de l'orbite de W₅ ;
  - 40 tenseurs tangents aléatoires ;
  - 40 sommes aléatoires de deux tenseurs de rang un.

```text
Q        : W4 40/40, W⊗e1 40/40, plongés 40/40, W5 8/8, tangents → W 32, → rang≤2 7 ; rang 2 → rang≤2 40/40
F2       : W4 40/40, W⊗e1 40/40, plongés 40/40, W5 8/8, tangents → W 2, → rang≤2 15 ; rang 2 → rang≤2 14/14
F3       : W4 40/40, W⊗e1 40/40, plongés 40/40, W5 8/8, tangents → W 13, → rang≤2 21 ; rang 2 → rang≤2 38/38
F5       : … tangents → W 32, → rang≤2 7 ; rang 2 → rang≤2 38/38
F7       : … tangents → W 36, → rang≤2 4 ; rang 2 → rang≤2 40/40
F1000003 : … tangents → W 40 ; rang 2 → rang≤2 40/40
OK 923 contractions Φ(T) = W vérifiées exactement sur le tenseur d'origine, 0 échec
```

Les tenseurs nuls tirés sur les petits corps sont écartés. Aucun tenseur de rang ≤ 2 n'a donné W, et aucun point d'orbite n'a conclu « rang ≤ 2 ».

**(d) Parcours exhaustif des 2¹⁶ tenseurs 2⁴ de 𝔽₂, avec la construction précédente.**
- Pour chaque issue « rang ≤ 2 », le programme cherche une décomposition explicite en deux termes sur 𝔽₄ ⊂ 𝔽̄₂.
- Les 1 876 tenseurs de rang ≤ 1 sur 𝔽₄ sont codés sur 32 bits, et leurs sommes deux à deux calculées par ou exclusif.

```text
1876 tenseurs de rang ≤ 1 sur 𝔽₄ ; 2518 tenseurs de 𝔽₂ somme de deux d'entre eux
tous les aplatissements ≤ 2 : 3328 ; contraction Φ(T) = W : 810 ; « rang ≤ 2 » : 2518 ; échecs : 0
OK chaque issue « rang ≤ 2 » a une décomposition sur 𝔽₄ (0 sans décomposition)
OK effectifs 3328 / 810 / 2518, ceux de la v2, de A, de B et de l'expérience
```

Les 2 518 tenseurs de 𝔽₂ de rang ≤ 2 sur 𝔽₄ sont **exactement** les issues « rang ≤ 2 » de la construction. Sur ce format et ce corps, la dichotomie du lemme est donc **certifiée des deux côtés** :
- d'un côté par Φ(T) = W, puisque W est de rang 3 (lemme 6.3) ;
- de l'autre par une décomposition explicite.

**(e) Programme du rédacteur, rejoué sur la v2.** La réponse du rédacteur annonçait ce rejeu ; je le confirme.

```text
$ python3 -B laboratoire/07_EXPERIMENTS/CYC-0096/redacteur/verif_redacteur.py tout laboratoire/05_PROOFS/DRAFTS/CYC-0096-v2.md
VERDICT GLOBAL : OK        (6,7 s)
```

**(f) Lean, recompilé** sur une copie hors du dépôt. Journal : [`audit/lean_recompilation.txt`](../../07_EXPERIMENTS/CYC-0096/audit/lean_recompilation.txt).

```text
$ ../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Degre.lean     # code 0, 17,8 s, 1,68 Go
$ ../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Temoins.lean   # code 0, 25,8 s, 1,79 Go
```

- **Empreintes.** Les copies ont les SHA-256 du dépôt (`73c23a20…`, `f9778561…`). Le noyau a le SHA-256 `9544be23…cbb437`, celui de `noyaux.json`.
- **Sorties.** Elles comptent 41 et 18 lignes `#print axioms`, et rien d'autre.
- **Axiomes.** Les 41 lignes de `Degre.lean` sont identiques, au caractère près, à celles de la formalisation, et les huit certificats de `Temoins.lean` aussi. Ils sont tous dans l'ensemble admis (`propext`, `Classical.choice`, `Quot.sound`) ; `sumF_zero` et `sumF_succ` n'en utilisent aucun.
- **Interdits.** Aucune occurrence de `sorry`, `admit`, `native_decide`, `decide +kernel`, `axiom`, `import`, `implemented_by`, `extern`, `unsafe` ni `opaque`.

**Correspondance Lean ↔ v2** (lue sur le source).

| Déclaration | Ce qu'elle établit | Rapport à la v2 |
|---|---|---|
| `W_Z_degre9`, `W_F2_degre6`, `W9_reduit_F2_degre6`, `I3_F2_degre4`, `I3_det_egal` + `I3_Z_degre6` | identités formelles Σ g_J f_J = 1 (coefficient par coefficient), degré exactement D ; f_J tirées de la définition | §§ 4.1, 4.2 et 4.4 : exact pour ces faits finis |
| `Wc_*`, `S_*`, `U3_*`, `W4_*` | certificats de W complété, S, ⟨3⟩ et W₄, de degré exactement 3d sur ℤ et 2d sur 𝔽₂ ; tenseurs définis d'après l'énoncé (`TS`, `TU3`, `TW4` relus) | majorants du corollaire 2, indépendamment du lemme 3.1 |
| `obstruction_niveau1` | les quatre familles d'équations du niveau 1 sont contradictoires sur tout anneau commutatif où 2 ≠ 0 | cœur algébrique de la proposition 2.1 ; le passage par la graduation est hors de Lean |
| `rang_blocs` | P M Q = I_{r+s} pour [[X, Y], [Z, 0]] | lemme 6.1 (d), avec « rang ≥ k » écrit par P M Q = I_k |

**Correspondance au sens du niveau 4 : sans objet.**
- Aucune cible n'a été figée par `figer-cible`.
- Le reçu de `controler-lean` porte sur `Cyc96.W_Z_degre9`, un fait fini.
- La graduation, le transport, la quadrique, les lemmes 6.2 et 7.1, et le passage de ℤ à F sont hors de Lean.

## 4. Errata à joindre à la v2

1. **« Ce qui reste ouvert », point 3 (Formalisation).** Il est périmé : la formalisation a été déposée avant la v2. Remplacer par :
   > « Aucune cible n'a été figée. `Degre.lean` et `Temoins.lean` (Lean 4.24.0, sans Mathlib) vérifient formellement :
   > - les trois blocs du § 4, le bloc ℤ réduit modulo 2, et I₃ sur ℤ par det(I + F) ;
   > - les certificats de W complété, de S, de ⟨3⟩ et de W₄, de degré exactement 3d sur ℤ et 2d sur 𝔽₂ ;
   > - l'obstruction de niveau 1 sur tout anneau où 2 ≠ 0 ;
   > - le lemme 6.1 (d).
   >
   > Restent hors de Lean : la graduation, les lemmes 3.1, 4.3, 6.2 et 7.1, et la fin de la preuve. »
2. **§ 10, dernier paragraphe.** Ajouter `Cyc96.W_Z_degre9` (Lean) aux vérifications de l'identité finie du § 4.2, et `W_F2_degre6` et `I3_F2_degre4` à celles des blocs du § 4.4. Ajouter aussi que le bloc « W F2 6 » est la réduction modulo 2 du bloc « W Z 9 ».
3. **Confrontation (pièce déposée, non modifiable).** Sa réponse « L'annonce de Xie 2026 tient-elle ? … Non sur 𝔽₂ » garde l'attribution que l'objection 1 a corrigée. La fiche, le registre et le bilan doivent reprendre la formulation de la v2 : le théorème de Xie, énoncé sur ℂ, est confirmé ; son extension à 𝔽₂, posée par l'énoncé figé, est fausse.
4. **Bibliographie.**
   - La référence sur les quadriques de la variété de Segre en caractéristique 2, la dernière citée par la v2 avant Bürgisser, Clausen et Shokrollahi, n'a de ligne ni dans `memoire/bibliographie.csv` ni dans `bibliographie-a-integrer/2026-12-11-cyc96-litterature.csv`. `verifier_bibliographie.py` la signale sur la v2. À ajouter par la direction.
   - Les trois références de caractéristique 0 sont dans le registre en attente. Avec `--registre`, il ne reste que celle-ci.
5. **Remarque facultative au § 7** (§ 2.7 ci-dessus). Sous les hypothèses, R₀ = ∅ : la minimalité est superflue. Ce n'est pas une correction.

## Texte validé

La **v2**, `05_PROOFS/DRAFTS/CYC-0096-v2.md`, SHA-256 `f6a28fd1d80e823e8de1dba935713a426b526514b02cb4a2541a90a2c15220a0`, avec l'errata de la section 4.

La v1 (`ed56770e739f530042fc23daf0fd5a32c000fbc3a799143bce9bc5ec90da5af0`) a les mêmes mathématiques. Elle ne doit pas servir de référence pour deux raisons :
- l'attribution à Xie ;
- le passage incomplet du lemme 3.1 (objection 2).

## Niveau proposé

**Niveau 3**, pour l'énoncé du cycle. C'est une démonstration complète en langage mathématique, revue par le contradicteur et par cet audit, avec sa portée précisée.
- Chaque étape a été relue. Le seul fait de calcul dont dépend la preuve est le certificat entier de W en degré 9. Il est vérifié par quatre programmes indépendants (C, rédacteur, contradicteur, auditeur) et par Lean. Celui de I₃ est démontré à la main (§ 4.1) et vérifié par le rédacteur, le contradicteur et Lean.
- Le minorant a deux preuves, dont une sans graduation, rejouée exhaustivement.
- Le lemme de contraction est démontré en toute caractéristique. Il est éprouvé par trois constructions programmées indépendamment (rédacteur, contradicteur par recherche, auditeur) et par les parcours exhaustifs de A, B, de l'expérience et de l'audit.
- **Le niveau 4 est exclu** : pas de cible figée, et la chaîne n'est formalisée qu'en partie.

**Portée.** Le théorème porte sur un système polynomial fixé : deux termes, variables libres, degré multiplicateurs compris. Il dit que, pour ce système, le degré ne voit ni le format, ni le tenseur, ni le rang limite, mais seulement d et la parité de la caractéristique.
- Il ferme la piste « le degré voit le rang limite » au sens du critère d'arrêt déclaré : D = 3d sur ℚ et 𝔽_p impair, W_d et S au même degré.
- Il ne touche ni à la taille des certificats, ni aux codages booléens, ni au cas r ≥ 3, ni à P contre NP.
- Pour la route, la suite annoncée par les notes de la direction est la taille en caractéristique impaire, questions (b1) et (b2) du cadrage T2.

## Affirmations proposées

À inscrire par la direction ; je n'ai rien écrit au registre.
- **Pièces communes :** v2 (`f6a28fd1…`), `depot:CYC-0096/critique`, `depot:CYC-0096/experience`, `depot:CYC-0096/audit`, et Lean (`depot:CYC-0096/source-lean`, plus `Temoins.lean`, `f9778561…`).
- **Relectures :** origine `interne`.

| # | Énoncé | Domaine | Statut | Pièces propres |
|---|---|---|---|---|
| A1 | **Théorème.** Pour tout corps F, tout d ≥ 2 et tout tenseur T d'ordre d à coefficients dans F, de format quelconque et de rang > 2 sur F̄, le degré minimal D_F(T) d'un certificat du Nullstellensatz des équations à deux termes (variables libres, degré max deg(g_J f_J)) vaut 3d si car F ≠ 2 et 2d si car F = 2. Le degré des multiplicateurs vaut D − d. | complexité algébrique des preuves, géométrie des tenseurs ; sous-problème local | `candidat` (résultat nouveau candidat) pour la caractéristique p, 2 compris. Sur ℂ, et donc sur ℚ par le lemme 1.1, c'est le théorème 5.1 de Xie 2026, **reproduit** par une preuve indépendante. Une affirmation `reproduit` séparée pour ℂ et ℚ est possible. | v2 §§ 1 à 8 ; audit § 2 |
| A2 | **Minorant.** Si car F ≠ 2, aucun tenseur d'ordre d, de rang quelconque, n'a de certificat de degré ≤ 3d − 1. Le témoin T/2 est rationnel, de dénominateur 2. | idem | `reproduit` : forme A.1 de Xie pour deux termes, étendue à car ≠ 2 ; cœur algébrique en Lean | v2 § 2 ; `obstruction_niveau1` ; audit § 3 (b) |
| A3 | **Lemme de contraction, toute caractéristique.** Sur K algébriquement clos de caractéristique quelconque, un tenseur d'ordre d ≥ 3 de rang > 2 dont tous les aplatissements sont de rang ≤ 2 se contracte sur W : trois modes retenus, des formes linéaires sur les autres. | géométrie des tenseurs | `candidat`. La nouveauté en caractéristique p n'est pas établie : le carnet n'a pas d'antécédent, et les sources de Xie sont de caractéristique 0. À contrôler sur les textes avant toute annonce. | v2 § 6 et § 7 ; audit § 2.7 et § 3 (c), (d) ; expérience (contraction) |
| A4 | **Lemme de transport équilibré.** D(T)/d ≤ D(T′)/m pour T′ = (A₁ ⊗ ⋯ ⊗ A_m)(T^♭), toute partition des modes, tout corps. | complexité algébrique des preuves | `candidat` (outil) | v2 § 3 ; critique (transport déséquilibré, degré 14 > 12) |
| A5 | **Lemme de la quadrique.** En toute caractéristique, une quadrique q nulle sur les tenseurs de rang un, avec B(T, ·) = 0 et q(T) ≠ 0, donne un certificat de degré 2d. Applicable seulement en caractéristique 2. | idem | `candidat` | v2 § 4.3 et § 4.4 ; Lean (`W_F2_degre6`, `I3_F2_degre4`) |
| A6 | **Corollaire 1.** Sur tout corps, D_F ne distingue pas le rang limite. Au format 2 × 2 × 3, D(W complété) = D(S) = 9, ou 6 en caractéristique 2. | idem | `candidat`, dépend de A1 | v2 § 9 ; expérience ; Lean (`Wc_*`, `S_*`) |
| A7 | **Valeurs exactes des témoins (fait fini).** I₃, W, W complété, S, ⟨3⟩, W₄ (et W₅) : 3d sur ℚ, 𝔽₃, 𝔽₅, 𝔽₇, 𝔽₁₀₀₀₀₀₃ ; 2d sur 𝔽₂. | idem | `etabli` (fait fini : certificats exacts et minorants vérifiés par plusieurs programmes et par Lean) | corollaire 2 ; expérience ; Lean |
| A8 | **Réfuté.** « D_F(T) = 3d pour tout tenseur de rang > 2 sur F̄ » étendu à F = 𝔽₂ (question 1 de l'énoncé figé ; **pas** un énoncé de Xie). | idem | `refute`, cause `contre-exemple`. Témoin : W sur 𝔽₂, D = 6 (certificat de 13 termes, vérifié par plusieurs programmes, dont celui de l'audit, et par Lean), minorant par le corollaire 1.4. Aussi I₃ : 4 ≠ 6. Faux pour **tout** T. | v2 § 4.4 et § 8 ; audit § 3 (a) |
| A9 | **Conjecture (r ≥ 3).** Pour r ≥ 3 et T ayant un aplatissement de rang ≥ r + 1, D_F^{(r)}(T) < d(r + 1) si et seulement si 0 < car F ≤ r. | idem | `conjecture` | **Données conformes :** I₄ (r = 3) vaut 6 sur 𝔽₂ et 𝔽₃, et 8 sur ℚ, 𝔽₅, 𝔽₇ et 𝔽₁₀₀₀₀₀₃. M₂₂₄ (r = 3) vaut 9 sur 𝔽₂ et 𝔽₃, et 12 sur ℚ, 𝔽₅ et 𝔽₁₀₀₀₀₀₃. I₅ (r = 4) vaut 8 sur 𝔽₂, 6 sur 𝔽₃, et 10 sur 𝔽₅ et 𝔽₇. **Non rejouées par l'audit.** **Autour :** D^{(r)} ≥ 3d en toute caractéristique est esquissé dans la v2 (démontré par C ; niveau 2 au plus ici). D^{(r)} = d(r + 1) si car F = 0 ou car F > r : le minorant est cité (lemme A.1 de Xie), le majorant vient du mineur entier. |

**Dépendances à déclarer** (`affirmations.py dependre`) :
- A1 dépend de A2, A3, A4 et A5 ;
- A6 et A7 dépendent de A1 ;
- A8 s'appuie sur A5 et sur le corollaire 1.4 (dans A1).

**Mémoire des échecs, pour A8.**
- *Cause :* `contre-exemple`.
- *Ce qui reste utilisable :* 3d tient pour toute caractéristique ≠ 2. Seule la division par 2 du témoin manque en caractéristique 2.
- *Réexamen :* seulement si la convention change (axiomes booléens, degré des seuls multiplicateurs), ou pour r ≥ 3, où la chute en caractéristique ≤ r est la conjecture A9.

## Faiblesses de procédure

1. **Pièces non déposées.** La v2, la réponse et `Temoins.lean` ne sont pas figées au registre. Leurs empreintes, ci-dessus, sont le seul lien avec le cycle.
2. **Appels d'agents.** Le journal compte bibliothécaire, A, B, C, seconde recherche, rédacteur, expérimentateur, contradicteur et formaliseur. S'y ajoutent la reprise du rédacteur (réponse et v2) et l'auditeur : 11 appels pour un plafond de 12. Le formaliseur n'était pas dans la liste prévue des notes. Son motif reste à écrire au bilan.
3. **Une seule famille de modèles.** Tous les intervenants sont des agents Claude. Les concordances sont indépendantes par le code et le contexte, pas par la famille. Pour une communication extérieure, une relecture d'une autre famille devrait porter d'abord sur le lemme 7.1, et sur la nouveauté de A3 en caractéristique p.
4. **Source de Xie non relue par l'audit.** Le cadre ℂ (annexe A) est attesté par deux lectures du cycle (bibliothécaire, contradicteur), pas par moi.
5. **La v2 n'a pas reçu la formalisation** (errata 1). La règle de séparation est respectée, mais une mise à jour est nécessaire avant la fiche.

## Coût mesuré

Temps réels mesurés avec `/usr/bin/time` sur la machine du carnet (12 cœurs, charge moyenne ≈ 3).

| Commande | Temps réel | Mémoire max |
|---|---|---|
| `audit96.py tout` (blocs, témoin, 923 contractions, 2¹⁶ tenseurs de 𝔽₂) | 5,0 s | — |
| `verif_redacteur.py tout …-v2.md` | 6,7 s | — |
| `lean Degre.lean` (copie) | 17,8 s | 1,68 Go |
| `lean Temoins.lean` (copie) | 25,8 s | 1,79 Go |

- Appels d'outils : environ 40. Tokens : **non mesurés**.
- Aucun téléchargement, aucune requête réseau, aucune opération git, aucune écriture dans `memoire/` ni au registre.
- Seuls `labo.py journal` et `labo.py provenance` ont été appelés, en lecture, avant le dépôt de ce rapport.

## Références

- Xie 2026 (arXiv:2611.02186v1) : théorème 5.1, lemmes A.1 à A.5, d'après le dossier de littérature et la critique ; non relu par l'audit.
- Kunisky et Yu 2026 : section « Questions et réponses » de la fiche du carnet.
- Landsberg et Manivel 2004, Raicu 2012, Ballico et Bernardi 2013 : cités par Xie et par la v2, non utilisés par la preuve, non lus.
- Bürgisser, Clausen et Shokrollahi 1997 : classement des faisceaux, cité par la v2, non relu.
