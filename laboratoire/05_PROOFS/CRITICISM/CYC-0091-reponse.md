<!-- CYC-0091 · rédacteur (phase 6), réponse à la critique · 2026-12-08 · modèle claude-opus-5-5 · même contexte que la v1 · lus : 05_PROOFS/CRITICISM/CYC-0091-critique.md (en entier), 06_LEAN/CYC-0091/formalisation.md (en entier, remarques du § 4), extraction BGIP 2001 p. 13, 14, 16, 17, 05_PROOFS/DRAFTS/CYC-0087.md § 2 (définition de K, lemme 2.3), gabarits CYC-0090-reponse.md et CYC-0090-v2.md (début) · non lus : expérience de la phase 6, confrontation, notes de la direction, memoire/evaluation/ ; dossier Médias non touché · programmes du contradicteur : noms et sorties citées seulement, non exécutés ; mes contrôles neufs dans 07_EXPERIMENTS/CYC-0091/redacteur/ -->

# CYC-0091 · Réponse du rédacteur à la critique de la démonstration

Pièces : la [critique](CYC-0091-critique.md) du contradicteur, la [formalisation](../../06_LEAN/CYC-0091/formalisation.md), la [version déposée](../DRAFTS/CYC-0091.md) (inchangée) et la [version corrigée](../DRAFTS/CYC-0091-v2.md). Mes nouveaux contrôles sont dans `laboratoire/07_EXPERIMENTS/CYC-0091/redacteur/` (noté `red/`) : `ts_ns.c` (degré NS de Tseitin sur le dual) et `faire_v2.py` (copie v1 → v2, avec contrôle des ancres).

## Questions et réponses

**La critique change-t-elle un résultat ?** Non. Aucun résultat démontré ne change de valeur. Une phrase de tête était fausse (O1 : le minorant 5 demande k ≥ 2). Une preuve avait un trou réel (O2 : le noyau peut permuter les couleurs), réparé sans changer la conclusion. Les autres points sont des corrections d'énoncé ou de description.

**Qu'est-ce qui est gagné ?** Quatre choses.
- L'atteinte des valeurs de K est démontrée pour tout r (O5).
- La description de BGIP est juste, et l'`[Inférence]` du § 6.3 est levée (O3).
- Le degré NS de Tseitin sur le dual a une caractérisation démontrée, et ses valeurs viennent de deux programmes indépendants.
- (L2) est énoncé sous la forme stricte, celle que la transitivité de BGIP demande.

**Qu'est-ce qui reste sans contre-épreuve ?** La réfutation de degré 7 de G_{4,3} (un seul programme), la valeur 20 pour Ts₂(G*_{4,3}) (un seul programme), et les faits admis du cycle 87 : (F4), (F5) et 4r + 7.

## O1 · « ≥ 5 sur tout corps de caractéristique ≠ 2 » oublie k ≥ 2 — acceptée

**Pourquoi.** Le théorème 3.1 porte bien l'hypothèse k ≥ 2, mais la phrase de tête l'omettait. Le contre-exemple G_{1,1} (degré 4 sur ℚ, d'après la fiche du cycle 87 et le contradicteur) est connu du carnet. Le degré 4 sur 𝔽₃ vient du seul contradicteur ; je le cite avec ce statut.

**Correction (v2).**
- « Questions et réponses » : « ≥ 5 pour k ≥ 2 sur tout corps de caractéristique ≠ 2 (G_{1,1} a le degré 4 sur ℚ et sur 𝔽₃) ».
- § 3 : un paragraphe « Contre-épreuve et limite » rappelle que l'hypothèse k ≥ 2 est nécessaire. Il note que B1 a été refait par un programme indépendant, ce qui le porte à [démontré + calcul fini, deux programmes].

## O2 · Proposition 7.2 — acceptée

Les trois points sont justes.

1. **Le noyau peut permuter les couleurs.** La v1 envoyait S_m dans Aut(G_{k,r}) et concluait que A_m fixe chaque variable. Or les permutations de couleurs x_{v,a} ↦ x_{v,π(a)} préservent P(G) et fixent tous les blocs.
   - *Réparation (v2), celle du contradicteur, écrite en détail.* On passe par le groupe Γ des permutations de variables qui préservent P(G). Γ envoie les blocs sur des blocs, d'où un morphisme Γ → Aut(G).
   - Le noyau induit une permutation π_v des couleurs en chaque sommet. Les axiomes (A) forcent π_u = π_v sur chaque arête, donc une seule π ∈ S₃, puisque G est connexe.
   - Γ est donc une extension d'un sous-groupe de D_n par un sous-groupe de S₃ : il est résoluble.
   - Le noyau de S_m → Γ contient A_m, et A_m fixe chaque variable. La conclusion ne change pas.
2. **Support jusqu'à s².** Selon la définition 1.4, un indice est un uplet d'au plus s parties de taille ≤ s. J'ai pris la condition m ≥ s² + 1 plutôt que s² + 2. Comme le contradicteur le note, un seul élément b hors du support suffit. Le 3-cycle (a b c) avec c quelconque, distinct de a et b, envoie une partie qui contient a sur une partie qui contient b, absente de l'indice.
3. **Petits m.** Ajouté. Si m < max(5, s² + 1), le nombre d'indices est borné par une fonction de |C| et s. Les deux cas donnent donc la conclusion.

**Corrections liées (v2).**
- L'énoncé de la proposition 7.2 précise k ≥ 2.
- Le cas k = 1 est noté [ouvert], au § 7.3 et au § 9, point 8.
- Au § 7.4, la clique de l'argument K₄ compte ⌊(N − |C|)/s²⌋ sommets.

## O3 · Description de la preuve de BGIP — acceptée

J'ai relu les p. 13, 14, 16 et 17 de l'extraction.
- Le théorème 6 (p. 13) conclut à l'absence de réfutation PC de degré d dès qu'une relation d-laurentienne contient les axiomes et que 1 n'est équivalent à aucune autre unité.
- Les lemmes 7 à 9 le démontrent par réécriture des binômes.
- Le théorème 10 en est un corollaire : la relation ≡_d (p. 16), le lemme 12 (équivalence), le lemme 13 (d-laurentienne), le lemme 14 (axiomes) et la fin de la preuve (1 ≢ −1).

Il n'y a pas d'« opérateur de réduction R » : c'était une erreur de ma part. La localisation des usages de l'expansion était juste.
- Le lemme 12 emploie la proposition 11 pour obtenir |S_i| ≤ 2d/ε < n/4.
- La fin du théorème 10 emploie la non-vacuité de E(S).
- Le lemme 13 n'emploie aucune propriété du graphe.

**Correction (v2), § 6.3.**
- La description est refaite.
- L'`[Inférence]` est levée par ma propre relecture, et non sur la seule parole du contradicteur.
- J'ajoute l'énoncé général : si toute coupe de taille ≤ 2d d'un graphe connexe H a un côté de moins de N/4 sommets, Ts₂(H) à charge impaire n'a pas de réfutation PC de degré d en caractéristique ≠ 2.

La formalisation (§ 3, point 2) mentionnait encore « l'opérateur de réduction R de BGIP » comme reste à formaliser. Avec la description corrigée, il ne reste à formaliser que deux choses : le théorème 6 et ses lemmes 7 à 9, qui ne dépendent pas du graphe, et le lemme 14.

## O4 · Énoncé de la proposition 5.3 — acceptée

L'objection est juste : avec λ = 0 et μ ≠ 0, le polynôme n'est pas constant. La preuve établissait déjà la forme « il existe μ ».

**Correction (v2).**
- Énoncé : « il existe μ tel que … si et seulement si λ est un 2-cycle ; μ est alors déterminé (μ_e = −λ_Q sur une arête cohérente, 0 sur une arête incohérente) ».
- J'ai aussi repris la remarque 3 du formaliseur. Le cycle H₀ de G*, formé des n faces du niveau 0, traverse n arêtes de base, toutes incohérentes, et n est impair. Il remplace l'argument par l'absurde sur les orientations.
- Le contrôle de dimension du contradicteur (1, 0, 0 sur 𝔽₂, 𝔽₃, 𝔽₅) est cité.

## O5 · Atteinte des valeurs de K — acceptée, et réparée par une preuve

L'objection est juste : la remarque 4.3 ne disait pas que le support de K n'induit que l'arête du pas impair. J'ai relu la définition de K au cycle 87 (§ 2, « marche de classe et K »).
- K vit sur U_K = {z} ∪ colonne m.
- Une colonne n'a pas d'arête interne : le cycle 87 le dit dans la preuve qui précède la définition.
- z n'est relié qu'au niveau r.

Donc G[U_K] n'a qu'une arête, z(m, r). Toute suite de pas qui vérifie la congruence de fermeture se réalise en coloriant le long de la marche. L'argument du lemme 4.2 donne alors toutes les valeurs.

**Correction (v2).**
- La remarque 4.3 contient cette phrase.
- La remarque 3.2 de A (calculée pour r ≤ 9) est démontrée pour tout r, sur la définition de K admise au niveau 3.
- N4 pour K est justifié.

Je n'ai pas restreint N4 à K′ : la réparation suffit. Le statut reste « démontré, sur la définition de K admise au niveau 3 ».

## O6 · Proposition 8.1, sens (⇒) — acceptée

**Correction (v2).**
- Nouveau lemme 0.3 bis, la réciproque du lemme 0.3 par dualité. Si 1 ∉ I_d, une forme L nulle sur I_d avec L(1) = 1 donne λ(α) = L(x_α). Les relations viennent de x_α(X_v − 1) ∈ I_d et des axiomes (A).
- La proposition 8.1 (⇒) y renvoie.
- J'ai posé f(m) = 0 pour m ≤ 2, et g(N) = 0 quand aucun d ne convient.

## Remarques de la formalisation

1. **(L2) avec l'inégalité stricte, sans la parité de b — acceptée.**
   - De 2·|autre côté| ≤ b(r + 1) et b ≤ k, on tire 4·|autre côté| ≤ 2k(r + 1) < N.
   - La v2 énonce (L2) avec « < N/4 » et retire la parité de la preuve ; elle reste une remarque.
   - La v1 prouvait déjà la forme stricte, mais l'énonçait avec « ≤ ». C'est la forme stricte que la transitivité demande, et le § 6.3 de la v2 le dit.
2. **« Couvrent » au § 5.3 — acceptée.** Seule la famille 𝒵 couvre toutes les arêtes ; les diagonales ne couvrent que les arêtes entre niveaux. La preuve n'emploie que Σ_D |E(S) ∩ D| ≤ b, qui tient.
3. **Preuve directe de Q1-d — acceptée** (voir O4).
4. **Charges et orientations — sans objet.** La v1 ne prétend pas que le total n(2r − 1) est indépendant des orientations. Seule sa parité sert, et elle est invariante, comme le dit le théorème 5.1.
5. **Portée des contrôles finis — notée.** La transitivité contrôlée en Lean n'a de contenu qu'en degré 1. Le § 6.4 de la v2 rappelle que le minorant 6.4 n'est éprouvé par aucun calcul au-delà de 4.

## Autres points de la critique

- **§ 2.1, portée du théorème 6.2 — acceptée.** La v2 ajoute que la preuve vaut pour toute quadrangulation d'une surface fermée.
- **§ 2.1, valeurs NS de Tseitin — vérifiées par un programme neuf.**
  - J'ai démontré la caractérisation d_NS(Ts₂(G*)) = 4 + W par l'argument des générateurs à deux termes (§ 6.4 de la v2).
  - Je l'ai programmée sans lire le code du contradicteur : `red/ts_ns.c`, sortie `red/sorties/ts_ns.txt`.
  - Résultat sur 15 couples avec N ≤ 25 : 10 pour (1, r), r ≤ 7 ; 12 pour (2,1) ; 14 pour (2,2), (2,3), (2,4), (3,1), (4,1), (5,1) ; 16 pour (3,2).
  - Les onze couples communs coïncident avec ses valeurs. Statut : [calculé, deux programmes].
  - La valeur 20 pour (4,3), et 18 pour (3,3) et (4,2), restent [calculé, un seul programme] : N > 25 dépasse mon programme.
- **§ 2.9, définition de φ_i — acceptée.** φ_i est défini comme polynôme sur toutes les colorations de son support, nul hors des colorations propres.
- **§ 2.2, β = 2 plausible — notée** au § 9, point 4, comme [ouvert] : vrai sur les 22 couples du contradicteur, ce qui doublerait le minorant 6.4.
- **§ 2.13, valeurs sur 𝔽₃ de G_{2,1}, G_{2,2}, G_{3,1}** portées à [calculé, deux programmes] dans le tableau du § 8.4, sur la foi de la contre-épreuve du contradicteur.
- **G_{4,3} = 7** : statut inchangé, ≤ 7 [calculé, un seul programme].

## Nouveau contrôle et coût

| Commande (depuis `red/`) | Résultat | Temps |
|---|---|---|
| `cc -O2 -o ts_ns ts_ns.c` puis `./ts_ns k r`, 15 couples | voir ci-dessus ; conforme au contradicteur sur 11 couples | ≈ 1,3 s au total |
| `python3 -B faire_v2.py` | 33 remplacements, chaque ancre trouvée une seule fois | < 1 s |
| `python3 -B memoire/verifier_bibliographie.py --registre … CYC-0091-v2.md` (depuis la racine) | 4 citations, 0 manquante | < 1 s |

- Appels d'outils pour cette réponse : environ 25.
- Aucun téléchargement, aucune requête réseau, aucune opération git, rien au registre.
- `CYC-0091.md` n'a pas été modifié.
- Aucune ligne de bibliographie nouvelle : le CSV d'attente `memoire/bibliographie-a-integrer/2026-12-08-cyc91-redacteur.csv` n'a pas changé.
