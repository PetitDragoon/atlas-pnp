# CYC-0085 · Carte des obligations

Rédigée par la direction à partir de l'énoncé et du rapport du bibliothécaire (`02_LITERATURE/CYC-0085-litterature.md`). Notations de l'énoncé : π le profil des coefficients de degrés 2 et 3, ν l'uniforme sur Eₘ, Δₙ = TV(ν_π, U_π), r_Q, r_K les masses rejetées par les deux règles, κₙ la constante de domination.

## Ce que le carnet savait déjà et qui touche les obligations

- **Même ingrédient manquant dans quatre cycles.** CYC-0015 (C-145), CYC-0017 (C-169, fiche 54), CYC-0022 (C-208 : un seul coefficient cubique est déjà ouvert), CYC-0027 (C-238). Chaque fois, il manque la pondération que l'uniforme sur Eₘ donne aux familles construites.
- **Outils acquis.** Invariance de Eₘ par translation des entrées et par permutation des variables pour m ≥ 1 (fiches 52, 54) ; involutions locales (fiche 48) ; classes complètes de corrections (fiche 50) ; domination par θ (C-129), rendue vide par C-488.
- **Valeurs exactes.** κ = 1600/1963 à n = 4, j = 6, alors que θ = 0 (cycle 84, exploration B).
- **Bibliothécaire** (déductions `[Inférence]`, non auditées) :
  - aucun antécédent ne donne la loi sous ν ;
  - pour la loi μ_T d'un circuit réversible tiré au hasard, Brodsky 2008 (corollaire 4) donne TV(π₊μ_T, U_π) ≤ ε + binom(k,2)·2^(−n), avec k = 1 + n + p + t, et un support dans E₂T, avec 2T = O(n⁹) ;
  - toute domination ν_π ≥ θ_k U_π tirée d'une injection Eₘ₋ₖ → Eₘ est vide pour k ≥ n·ω(1) ;
  - l'événement « une variable inessentielle » fait accepter Q et K.

## Obligations

| nº | Obligation | Dépend de | Statut à l'ouverture | Ce qui la ferait tomber |
|---|---|---|---|---|
| O1 | **Concordance avec C-090.** Vérifier, sur les pièces de CYC-0011 et la réponse du cycle 84, que Bₙ ≥ 1 − r_Q − o(1) et Rₙ ≥ 1 − r_K − o(1). Vérifier la taille des DAG de Q et K (≤ nN), le sens exact de « r_Q + r_K < 7/4 − ε à toutes les longueurs d'une queue » pour nier C-090, et le rôle du quotient par les fonctions affines. | — | énoncé dans la réponse du cycle 84, non réaudité | une loi η ou U qui ne correspond pas à C-090, ou un terme o(1) non uniforme |
| O2 | **Règles prolongées.** Q et K de l'énoncé coïncident-ils avec les règles de CYC-0011 (y compris le rôle de k exclu) ? Bornes sous U_π exactes. | — | définitions reprises | un écart de définition |
| O3 | **Antécédent μ_T.** Vérifier la déduction du bibliothécaire (Brodsky 2008, cor. 4), la constante absolue, la traduction « porte simple = deux portes de B₂ », et le premier n où 2T ≤ m. | — | lue sur ar5iv, constante non lue | une hypothèse de la source non satisfaite |
| O4 | **Le mur des injections.** Démontrer ou réfuter : toute domination tirée d'une injection Eₘ₋ₖ → Eₘ vaut au plus (Lₙ/N)^⌊k/n⌋. Dire ce qui y échappe : bijections de Eₘ à coût conservé, décalages k < n. | C-488 | inférence du bibliothécaire | une injection qui contourne le mécanisme |
| O5 | **Masse des variables inessentielles.** Soit ρₙ = |Eₘ(n−1)|/|Eₘ(n)|, masse sous ν de « x₁ inessentielle ». Décider si ν(∃ i inessentielle) tend vers zéro ou reste minorée sur une queue. Vérifier que Q et K acceptent sur cet événement, et la conséquence : r_Q + r_K ≤ 2 − 2δ, d'où l'issue (b) si δ > 1/8. Le bibliothécaire n'a qu'un majorant, ρₙ ≤ 1/(1 + (N/2)·σₙ), qui exige un minorant de rapport. | O1, O2 | ouvert ; aucune source sur la proportion des fonctions de complexité ≤ s qui dépendent de toutes leurs variables | un argument qui force la dépendance en toutes les variables pour presque toute F de Eₘ |
| O6 | **Multiplicité.** Relier μ (descriptions) et ν (fonctions distinctes) : majorer la variation de la multiplicité d'une fonction avec son profil, ou montrer qu'elle peut biaiser massivement la loi du profil. | O3 | ouvert (Kozik 2008 : le biais peut être énorme dans les arbres ET/OU) | — |
| O7 | **Sous-ensembles bornés de coefficients.** Pour s coefficients avec 3s < n, la domination devient un minorant de |Eₘ₋₃ₛ|/|Eₘ|. Décider si un tel minorant est accessible, ou s'il existe un autre argument (involution, couplage) pour un seul u_{ij}. | O4 | ouvert (C-208 pour un seul cubique) | — |
| O8 | **Expérience exacte (R3).** Aux longueurs n = 4 (et n = 5 pour les petits j), pour chaque j : loi du profil sous l'uniforme de Eⱼ, Δ, κ, et la part des fonctions de Eⱼ qui dépendent de toutes leurs variables, comparée à celle des descriptions (circuits) de taille j. Q a un sens à n ≥ 4, K à n ≥ 5. | — | à écrire (programmes du cycle 84 réutilisables) | désaccord entre deux implantations |
| O9 | **Portée (R4).** Ce que le résultat fait de C-090, C-129, C-133, et des conjectures de la même famille (C-145, C-169, C-208). | O1, O5 | à rédiger | — |

## Points durs

- **O5 peut renverser le cycle.** Si une part fixe de Eₘ ignore une variable, les deux règles témoignent et C-090 tombe pour ce couple. Si presque toutes les fonctions dépendent de toutes leurs variables, il faut repartir de O4 à O7.
- **Le passage de μ à ν** (O3, O6) est le seul pont entre la littérature et la cible.
- **Les comptages ne sont connus qu'à 2^(O(m)) près.** Un rapport comme ρₙ ne se lit pas sur log|Eₘ|.

## Cas à traiter en priorité

O5 et O1 d'abord ; (c, β) = (1, 1/4) comme cas témoin ; n = 4 et n = 5 pour l'expérience.
