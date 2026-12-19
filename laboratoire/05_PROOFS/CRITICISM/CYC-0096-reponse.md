# CYC-0096 · Réponse du rédacteur à la critique

Rédacteur du cycle (redacteur-cyc96, modèle claude-opus-5-5), 12 décembre 2026. Pièces : la [critique du contradicteur](CYC-0096-critique.md), lue en entier ; la [démonstration déposée](../DRAFTS/CYC-0096.md), version 1, non modifiée ; la [version 2](../DRAFTS/CYC-0096-v2.md) ; le compte rendu de l'[expérience](../../07_EXPERIMENTS/CYC-0096/experience.md).

## Questions et réponses

**Une objection change-t-elle les mathématiques ?** Non. Les cinq objections sont acceptées, et aucune ne touche une étape de la preuve. La plus importante, l'objection 1, porte sur ce qui est attribué à Xie 2026. Elle est corrigée en quatre endroits.

**Qu'est-ce qui est réfuté, au juste ?** Seulement l'extension à 𝔽₂ que posait la question 1 de l'énoncé figé. Le théorème 5.1 de Xie porte sur ℂ ; il est confirmé, et redémontré sans aucun import de caractéristique 0. Son lemme A.1 est juste sur ℂ et cesse d'être valable en caractéristique 2.

**Qu'ajoute la version 2 ?** Les corrections des objections 1 à 5, deux exemples de retrait d'hypothèse tirés de la critique, et les données de l'expérience sur r ≥ 3 : D_{𝔽₂}(I₅) = 8 à quatre termes, 6 sur 𝔽₃, et au moins 10 sur 𝔽₅ et 𝔽₇.

## Réponse point par point

**Objection 1 · Attribution à Xie. Acceptée, corrigée.**
- **Pièce relue.** La critique cite le théorème 5.1 (« complex tensor rank »), le §5.1 (espaces complexes) et l'annexe A (« All polynomial rings are over ℂ »). La version 1 attribuait donc à Xie une extension qu'il n'énonce pas.
- **Corrections dans la version 2.**
  - *Questions et réponses, première réponse.* « L'annonce de Xie 2026 est […] fausse sur 𝔽₂ » devient : le théorème 5.1, énoncé et démontré sur ℂ, est confirmé par une preuve indépendante ; il s'étend à ℚ et à 𝔽_p impair ; son extension à 𝔽₂, posée par l'énoncé figé, est fausse.
  - *§2, deuxième remarque.* « Xie ne nomme pas de corps » est supprimé. Le texte dit maintenant que Xie travaille sur ℂ, où le lemme A.1 est juste, et que la division par 2 est la seule étape **du minorant** qui exige car ≠ 2. Il ajoute que le reste de la preuve de Xie utilise aussi la caractéristique 0 : au cas B (Landsberg et Manivel 2004, Raicu 2012, Ballico et Bernardi 2013), et de façon facultative dans le lemme A.3.
  - *§8, « Ce que cela dit… ».* La rubrique s'intitule « Ce que cela dit du théorème de Xie 2026 et de la question 1 ». Elle sépare trois cas : ℂ (confirmé), ℚ et 𝔽_p impair (extension vraie), 𝔽₂ (extension fausse, « ce n'est pas une erreur de Xie »). « L'étape fautive » devient « l'étape qui ne passe pas en caractéristique 2 », avec la phrase : « Ce lemme est correct sur ℂ et sur tout corps où 2 est inversible ; il cesse d'être valable en caractéristique 2. »
- **Point vérifié par le contradicteur et conservé.** Pour R = 2, la forme A.1 est exactement le témoin L du §2.

**Objection 2 · Lemme 3.1, passage au minimum. Acceptée, corrigée.**
- La conclusion « D(T)/d ≤ D(T′)/m » cite maintenant le corollaire 1.4 appliqué à T′ : D(T′) est un multiple de m, D(T′) = k·m avec k ≥ 2.
- Le cas D(T′) = +∞ est traité : il n'y a rien à montrer.

**Objection 3 · Définition de D_F, réciproque. Acceptée, corrigée.**
- La définition dit maintenant les deux sens. Un zéro commun interdit tout certificat. Réciproquement, le Nullstellensatz faible de Hilbert donne un certificat quand T est de rang > 2 sur K.
- Elle précise que le théorème redémontre ce sens de façon constructive (§5 et §8), sans appel au Nullstellensatz.

**Objection 4 · Lemme 7.1, formes « 0–1 ». Acceptée, corrigée.**
- L'énoncé dit maintenant que les formes sont ℓ_k ∘ λ_k. Ici λ_k est l'application de l'étape 0, et ℓ_k a ses coefficients dans {0, 1} dans la base duale de (v_k, w_k), base de K² construite à l'étape 3.
- Pour un mode de dimension 1, la forme est λ_k elle-même.
- Il ajoute que le caractère 0–1 sert la preuve et non l'énoncé, puisque le corollaire 3.2 (b) accepte des formes quelconques. C'est la remarque du contradicteur, dont la recherche trouve en général une forme quelconque.

**Objection 5 · Étape 1, cas u = 1, argument plus court. Acceptée, adoptée.**
- L'argument du contradicteur, refait, est le suivant.
  - L'aplatissement par mode s de T est C^{(s)} ⊗ vec(M)ᵀ, de rang rang C^{(s)}, qui vaut 2 par concision.
  - L'aplatissement ({1, s} | …) est M ⊗ C^{(s)}, de rang 2 · 2 = 4 > 2.
  - La contradiction est donc immédiate.
- La version 2 l'adopte, et signale que l'argument de la version 1 (C de rang un, puis T de rang ≤ 2) était juste.

**Tableau des hypothèses.** Accepté sans réserve. Deux retraits éprouvés par le contradicteur sont repris dans la section « Hypothèses de la construction utilisées » de la version 2.
- **Hypothèse 1.** Avec les axiomes x² = x, l'existence même d'un certificat change. Le tenseur B₂ sur 𝔽₂ reçoit un certificat de degré 5, qui n'est pas un multiple de d = 3.
- **Hypothèse 4.** B₂ est de rang ≥ 3 sur 𝔽₂ et de rang 2 sur 𝔽₄, et n'a aucun certificat.

Le contradicteur juge « superflue » l'infinité de K. La version 1 le disait déjà (§7, « Où servent les propriétés de K ») ; rien n'est changé.

**Données de l'expérience, ajoutées à « Ce qui reste ouvert ».**
- D_{𝔽₂}(I₅) = 8, à quatre termes : certificat de 1 809 termes, témoin dual au degré 7 contrôlé sur 30 543 975 produits. L'intervalle {8, 10} de la version 1 est fermé. La phrase « une valeur 10 réfuterait… » est retirée.
- I₅ vaut 6 sur 𝔽₃, et au moins 10 sur 𝔽₅ et sur 𝔽₇ (témoin dual vérifié).
- Le majorant 10, que l'expérience n'a pas recalculé, est démontré dans la version 2 par l'argument du §4.1 appliqué à I₅ : det(I₅ + F) = 0, car la matrice est un produit 5 × 4 · 4 × 5. D'où D = 10 sur 𝔽₅ et 𝔽₇.
- La conjecture « chute si et seulement si 0 < car F ≤ r » reste une conjecture. Toutes les données lui sont conformes ; la chute n'est pas monotone en p.
- Le §9.3 mentionne aussi que l'expérience retrouve les 42 cases des témoins, W₅ compris, sans écart.

## Ce qui n'a pas changé

- Les énoncés du théorème et des deux corollaires, toutes les preuves (hors l'étape 1, cas u = 1, remplacée par un argument plus court) et les trois blocs de certificats sont identiques.
- Contrôle : `verif_redacteur.py certificats` et `verif_redacteur.py transport` relancés sur la version 2, verdict OK. Les commandes des §4.2 et §10 pointent maintenant vers `CYC-0096-v2.md`.
- Le fichier déposé `CYC-0096.md` n'est pas modifié. Son empreinte sha256 reste ed56770e…5af0.
