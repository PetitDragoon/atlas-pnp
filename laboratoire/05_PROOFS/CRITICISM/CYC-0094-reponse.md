<!-- CYC-0094 · réponse du rédacteur à la critique · 11 décembre 2026 · modèle claude-opus-5-5 · lus : CRITICISM/CYC-0094-critique.md (en entier), DRAFTS/CYC-0094.md (v1, figée) ; Paper.tex relu sur les l. 783–790, 816, 899, 1105–1114, 1218 · version corrigée : DRAFTS/CYC-0094-v2.md · aucune opération git -->
# CYC-0094 · Réponse à la critique

## Questions et réponses

**Que retient le rédacteur de la critique ?** Toutes les objections : 12 acceptées, dont les 3 à corriger, et aucune contestée. Deux d'entre elles sont acceptées avec une précision (objections 3 et 8 b).

**Qu'est-ce qui change dans l'énoncé ?** H1★ disparaît. Elle est remplacée par H1p (la preuve des §§ 6–9 est juste pour le format du texte, ce que l'énoncé permet) et par L (la liste fermée des lignes où le format et l'algorithme par lots entrent). Le seuil 199τ/300 « sans rechoisir ρ » est retiré. Le théorème reste ε < 2τ/3, ρ pris après ε, « en supposant juste la preuve des §§ 6–9 ».

**L'expérience change-t-elle ?** Non. Aucune identité contrôlée n'est modifiée, et `experience.py` n'est pas touché. Le seul fait nouveau qui demande un contrôle, le témoin C3 de l'objection 8, est déjà contrôlé par le programme du contradicteur. Il n'y a donc pas de `complement_v2.py`.

## Réponses point par point

| Obj. | Classe | Décision | Correction et endroit dans la v2 |
|---|---|---|---|
| 1 | C | **acceptée** | H1★ remplacée par **H1p** et **L**, au § 1. L donne la liste fermée en toutes lettres : (a) exactitude du comptage, l. 854–868 et 1276–1291 ; (b) nombre de pas à travers t, aux l. 754, 857, 864, 870, 1057, 1072, 1077, 1087–1095, 1121, 1216–1218, 1226, 1246–1248 et 1271 ; (c) degré en X, l. 316, 856 et 1292. Les autres lignes sont rangées par motif : côté vif, polylogs, largeurs indépendantes de D, lemme d'époque. L est marquée « [lu], relu par le contradicteur ». La preuve de la proposition 6 (§ 5) vérifie maintenant (a), (b) et (c) au lieu d'invoquer H1★. Le titre, la première réponse et l'en-tête du théorème (§ 7) disent « en supposant juste la preuve des §§ 6–9 ». Le bilan (§ 13) range H1p comme hypothèse et L comme lu. |
| 2 | m | **acceptée** | E1 (W + λZ) est reclassé « déduit des affirmations du texte » : poste B8 et sa dérivation au § 6.2, avec les l. 802, 911–915 et 1058–1066, et l'identité t·B = Õ(rn) en D = n. Le poste B9 et la ligne 46 de l'inventaire précisent que la l. 1077 exige une longueur chargée ≤ γX₀ avec γ < 1/22, et non o(X₀), par le calcul (11/12)(1 + 2γ)X₀/R < X₀/R − rn^(0,90) ; le seuil en exposant ne change pas. La nuance sur c₁, qui dépend des données du raccourcissement par ℓ^q, est ajoutée à B9. |
| 3 | m | **acceptée, avec une précision** | B20 corrigé (V₀·n^(0,001) + O(X₀) + O(Rrn^(0,2)), seuil 0,149) et B15 corrigé (≤ V_(a_T) ≤ V₀ cellules par terme sommé), dans la table du § 6.2. E2–E4 sont marqués « linéaires par les l. 933–935 ». La remarque sur la croissance polynomiale de degré ≈ 1,1 est ajoutée à (E) au § 1. Précision : je garde à E2–E4 la marque `[Inférence d'échelle]`. La linéarité est justifiée par les l. 933–935 et 1089, mais le texte ne donne pour ces postes qu'un nombre nu, sans le calcul. Leur statut reste donc distinct de celui de B8, qui est une identité de construction. |
| 4 | C | **acceptée** | La lecture « 199τ/300 sans rechoisir ρ » est retirée du théorème (§ 7) et de la table (§ 6.2, définition de κ). B9 explique pourquoi : l'algorithme par lots modifié est nouveau, et les l. 836–838, appliquées à la construction modifiée, demandent de choisir ρ pour elle. 199τ/300 n'est plus mentionné que comme seuil obtenu en choisissant ρ pour que les polylogs de la construction modifiée soient ≤ n^(ξ/100) ; ce seuil est dominé par 2τ/3. Le seuil retenu, ε < 2τ/3 avec ρ₁(ε) = (2τ/3 − ε)/(2c₁), est justifié au § 6.2 (B9) : toutes les mentions de ρ (l. 304, 755, 825–826, 836, 839, et l. 843 par M ≪ r) sont des exigences « ρ assez petit », monotones, et aucune ne borne ρ par en dessous. |
| 5 | m | **acceptée** | Lemme 5 (§ 4) : « Õ(1) pas par nœud ». Deviner un nom de O(n^σ) bits coûte O(n^σ) choix binaires (l. 786–787), et n^σ = (log r)^(1/2) est absorbé dans Õ. Le total Õ(rD) est inchangé. |
| 6 | m | **acceptée** | Verdict O1 (§ 2) : « une condition suffisante … e = O(n^σ/log n) … Ce n'est pas un seuil ». La v1 écrivait Θ. |
| 7 | m | **acceptée** | La nuance sur c₀ (h = O(D²·s²)·poly(n), il suffit de s portes par degré) est ajoutée après la preuve du lemme 3 (§ 3). Elle est sans effet. |
| 8 | C | **acceptée, avec une précision** | Trois ajouts au § 9. (a) Le théorème porte sur a ↦ f_n(a) mod 2 aux 4ⁿ points du cube, et non sur x ↦ c_x mod 2. La justesse aux 2ⁿ points « un parmi deux » ne suffit pas, d'après le témoin C3 du contradicteur, parce que le lemme B emploie les points e_(x,T). (b) La phrase sur AC⁰[⊕] est corrigée : pour D ≥ 2n, les circuits ⊕∘∧ à ∧ d'arité ≤ 2n sont couverts, de façon triviale ; la borne de degré restreint la représentation, pas la fonction. (c) La taille se mesure en fils, ou en portes binaires après éclatement des ⊕. Précision sur (b) : j'écris « ne sont exclus de la classe que les circuits AC⁰[⊕] de degré formel > n^(1+ε) », pour ne pas laisser croire qu'AC⁰[⊕] est couvert en entier. |
| 9 | m | **acceptée** | Inventaire du § 6.1 : lignes ajoutées pour les l. 816, 899, 1112–1114 et 1218, toutes sans effet. La ligne 46 donne le seuil réel X₀/22. |
| 10 | m | **acceptée** | § 8, « Ce qui se passe au-delà » : « la majoration du texte … ne garantit plus une longueur chargée ≤ X₀/22. Ce n'est pas une minoration de la longueur chargée réelle ». Le coût 2k − 1 est dit celui d'un algorithme particulier. La phrase reprise de B sur κ′ ≥ 1/22 est réécrite avec γ < 1/22. La remarque sur la variante à ξ abaissé, que le contradicteur juge plausible, est ajoutée ; elle reste non démontrée. |
| 11 | m | **acceptée** | § 9, « Barrières » : Hakoniemi, Limaye et Tzameret 2024 (arXiv:2412.20114) sont situés, avec la mention « page de résumé lue par le contradicteur seulement » et la marque `[Inférence]`. La leçon voisine est notée : sans borne de degré, une borne fonctionnelle sur F₂ serait une borne booléenne. Le travail est ajouté aux références de la v2. |
| 12 | m | **acceptée** | Nouveau § 7.1, « Ce que vaut le résultat ». Il reprend la remarque demandée par la direction : avec des poids scalaires, la proposition 6 équivaut au théorème final ; le résultat mesure la marge de la preuve sans l'étayer indépendamment ; le gain est qualitatif (ε ≤ 6,7·10^(−8), n^ε > 2 seulement au-delà de n ≈ 2^(1,5·10^7)). Il dit aussi contre quoi le résultat bute. La seconde réponse des Questions et réponses le résume. |

## Ce qui ne change pas

- Le mécanisme : format par sommes de support, poids scalaires, coût Õ(D) absorbé dans la marge de la l. 1077.
- Le théorème 0, sa forme renforcée, et les lemmes P1–P3 et 1–5.
- La contrainte limitante, B9 (l. 1074–1078).
- La D(n) atteinte : n^(1+ε) pour tout ε < 2τ/3, ρ pris après ε.
- L'expérience : 10 097 contrôles, 0 échec, sortie inchangée.

## Pièces

- Version corrigée : `laboratoire/05_PROOFS/DRAFTS/CYC-0094-v2.md` ; la v1, `CYC-0094.md`, reste figée.
- Contrôles du contradicteur : `laboratoire/07_EXPERIMENTS/CYC-0094/contradicteur/controle.py`.
- Expérience : `laboratoire/07_EXPERIMENTS/CYC-0094/experience.py`, inchangée.
