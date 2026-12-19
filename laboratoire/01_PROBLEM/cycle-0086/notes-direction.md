# CYC-0086 · Notes de la direction (transmises à aucun explorateur)

## Origine de la piste

Le bilan du cycle 85 ([fiche](../../../fiches/2026-12-04-le-profil-sous-la-boule-et-la-stabilite-par-formes.md)) aboutit à un constat commun aux trois explorateurs : il manque une information sur Eₘ **propre aux circuits**. La seule opération nouvelle de la confrontation est le recâblage par types de portes de l'explorateur C, non retrouvé après la seconde recherche ([recherche-c](../../02_LITERATURE/CYC-0085-recherche-c.md), verdict « non retrouvée »). La ligne « Test — » de cette recherche fixe le premier jugement : mesurer la dispersion de r(F) à n = 4 et 5, et vérifier que recâbler une porte interne déplace le profil sur une part fixe de Eⱼ.

Ouverture demandée par l'auteur le 6 décembre 2026 : « Tu prends le lead du cycle 86. »

## Transformation qui ouvre la piste (orientation du 1er décembre 2026)

On passe de la loi ν sur les **fonctions** distinctes à une mesure sur les **descriptions** (circuits minimaux), munie d'une action de groupe : (ℤ/2)³ sur chaque porte de type « ET ». Dans cette sphère, celle des chaînes de Markov, des marches sur les groupes et des couplages, la question devient : la marche de recâblage mélange-t-elle le profil, et la mesure des descriptions a-t-elle ν pour marge, à o(1) près ? Fiche de la transformation : celle du cycle 85 (analyse de Fourier sur le cube, puis stabilité par formes), que ce cycle prolonge par l'emprunt de l'outil de C.

## Méthodes pressenties (hors de spec)

**Jauge des négations.** Pour chaque porte interne, on peut inverser sa sortie et compenser chez tous ses lecteurs, puisque B₂ est stable par négation d'une entrée. Le groupe (ℤ/2)^(k−1) agit ainsi sur R(F) sans changer F. Il apporte un facteur à peu près commun à toutes les fonctions, à corriger seulement par les automorphismes. Il faudrait compter les classes de jauge, r̄(F), plutôt que r(F).

**Associativité, pronostic contre H_rep.** [Inférence] Un motif (y ∧ z) ∧ w, dont la porte intermédiaire n'a qu'un lecteur et dont les polarités concordent, admet trois parenthésages. Dans un circuit minimal typique de taille k, le nombre X de tels motifs devrait avoir une moyenne d'ordre k et un écart-type d'ordre √k. On aurait alors r̄(F) ≳ 3^X et une variance de log r(F) d'ordre k. Ce serait une loi log-normale, pas une concentration, et Λₙ → 1.
- Si c'est vrai, H_rep tombe au sens fort, et l'idée de C ne porte pas telle quelle.
- Les parités x₁ ⊕ … ⊕ x_{k+1}, qui ont un nombre catalan d'arbres, sont l'exemple extrême.
- Je ne mets ni l'une ni l'autre dans l'énoncé, pour ne pas orienter C.

**Ce qui resterait du recâblage si H_rep tombe.** Trois issues possibles :

1. **Repondérer par 1/r(F).** La mesure « F uniforme, puis Γ uniforme dans R(F) » a exactement ν pour marge. Mais le recâblage sort de R(F′), puisque Γ_{v,θ} n'est pas toujours minimal : il faut le restreindre aux recâblages qui gardent la minimalité.
2. **Passer par la mesure μ_k.** μ_k est l'uniforme sur tous les circuits de taille k à types non dégénérés. Elle est exactement invariante par recâblage. On aurait alors Δₙ ≤ TV(ν_π, μ_π) + TV(μ_π, U_π).
   - Le second terme est une question de quasi-indépendance d'ordre ≈ n³/6 des sorties d'un circuit aléatoire sur la boule de rayon 3, déjà étudiée pour les circuits réversibles (Gowers 1996, Brodsky 2008).
   - Le premier terme est un H_rep avec rembourrage, donc probablement pire.
3. **Théorème de codage.** En théorie algorithmique de l'information, le nombre de programmes courts d'un objet est borné en fonction de sa complexité. [Inférence] Un analogue pour les circuits, s'il existe, réglerait la dispersion de r. Le bibliothécaire devrait le trouver s'il existe.

**Atténuation à travers les portes « ET »** (point de rupture 6 de C au cycle 85). Le déplacement de sortie dû à une porte interne vaut π(D_vF · L), où D_vF est la dérivée de F par rapport à la valeur de v. Il peut s'annuler souvent si D_vF est creuse.

## Ce que le carnet savait déjà (requêtes de la direction avant ouverture)

**Par les mots** : « nombre de circuits minimaux », « représentations minimales », « chaîne de Markov », « couplage », « Savický ». Rien sur la multiplicité des circuits minimaux :
- la fiche « orientations 49-50 » est hors sujet ;
- quelques familles OpenAI portent sur des marches, hors sujet ;
- la fiche du cycle 85 est la seule à citer Savický.

**Par le sens**, trois questions :
- le nombre de circuits minimaux varie-t-il beaucoup entre fonctions de même complexité ?
- une opération locale qui conserve la taille peut-elle mélanger les coefficients ?
- quelle mesure sur les circuits a pour marge l'uniforme des fonctions distinctes ?

Rendu :
- la veille Hirahara 2018 et la fiche 54 (cycle 17), qui butait sur le même ingrédient ;
- les familles OpenAI 099, 283, 263 et 374 (échange dans le cycle 22) ;
- la veille Liu–Pass 2020, et le dépôt de Breuker sur le comptage de Shannon ;
- la fiche du cycle 85.

Aucune ne traite d'une opération sur les types de portes ni d'une mesure sur les descriptions de marge ν. Le carnet ignore le sujet, et l'idée reste non retrouvée.

## Plafond et priorité

**Priorité : moyenne-haute.** C'est la seule opération nouvelle sortie de la confrontation du cycle 85, et elle vise directement l'ingrédient qui manque aux cycles 15, 17, 22, 27 et 85.

**Plafond cumulé : 9 appels d'agents**, dans cet ordre : C, bibliothécaire, A, B, seconde recherche si l'idée de C n'est pas retrouvée, rédacteur, contradicteur, formaliseur, auditeur.

**Progrès attendu :**
- l'issue (a) ou (b) de R2, avec les valeurs exactes à n = 4 et 5 ;
- si possible (c) ;
- (d) seulement si (a) tient.

Pièces qui le constateraient : `experience`, puis `demonstration` et `audit`.

**Critère d'arrêt de la voie.** Si Λₙ → 1 est démontré et qu'aucune repondération explicite ne rend une mesure sur les descriptions invariante par recâblage avec une marge proche de ν, fermer le recâblage comme voie vers Δₙ → 0. Consigner alors le témoin et la cause dans la mémoire des échecs.

## Pronostic de la direction (non transmis)

[Inférence] L'issue (b) est attendue, avec Λₙ → 1 par l'associativité. Le brassage (c) devrait être vrai pour la porte de sortie, avec deux bits uniformes, et rare pour les portes profondes. Le transfert (d) devrait échouer sous la forme proposée par C. Le gain probable est un outil : une mesure exacte de la dispersion de r(F) et la jauge des négations, réutilisables par toute reprise de la loi d'un profil sous ν.
