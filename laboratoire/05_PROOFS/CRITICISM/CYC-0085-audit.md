<!-- CYC-0085, audit, 4 décembre 2026, Claude Opus 5.5 (claude-opus-5-5), auditeur, contexte neuf distinct des explorateurs, du rédacteur, du contradicteur et du formaliseur. Pièces lues (SHA-256) : démonstration v2 05_PROOFS/DRAFTS/CYC-0085-v2.md 5164486ee2663abda3e76e516f30dafebf1d048557c43a613de6e63cd3c54e7d (conforme à l'empreinte attendue) ; v1 CYC-0085.md eee38ce9f429… ; spec.md 950dd4ce2621… ; carte.md 44ec6dca884e… ; CYC-0085-confrontation.md 8a5b71a94477… ; CYC-0085-critique.md 22f49ec8d3a4… ; CYC-0085-reponse.md bb1450e6fae1… ; RESULTS/CYC-0085-experience.md 045be700abdd… ; experience.py 1aea1bd01182… ; formalisation.md a63599eb9847… ; Translation.lean 3128c6805d8d… ; registre (C-090, C-093, C-129, C-133, C-488, C-489) ; QUALITY_GATES.md. Non lus : notes-direction.md, memoire/evaluation/, dossier Médias. Aucune opération git, aucun téléchargement. -->

# CYC-0085 · Audit de la démonstration v2

## Questions et réponses

**La v2 démontre-t-elle ce qu'elle annonce ?** Oui. J'ai refait à la main les preuves modifiées : proposition 7′, remarque 7″, corollaire 5 sans ε, chaîne Bₙ ≤ TV(Φ₊ν, Φ₊η) ≤ 1 − η(Eₘ) et point 7 du théorème 4. Je n'y ai trouvé aucune faute de preuve. Il reste un glissement de sens dans une phrase du corollaire 5, point 3 (« rejettent plus » au lieu de « rejettent moins »). Il ne touche aucune inégalité démontrée et se corrige par un erratum.

**Le cycle décide-t-il R2 ?** Non, et la v2 le dit partout (Q&R 1, § 3 « Lecture », § 8, § 9). Les issues (a), (b) et (c) restent ouvertes. Les heuristiques sont marquées [Inférence], et aucune ne sert à une preuve.

**Quel niveau ?** Niveau 3 pour le résultat partiel énoncé comme tel (théorème 4, corollaire 5, propositions 6 à 17). La question du cycle, elle, reste au niveau 2 : démonstration partielle, avec les obligations ouvertes nommées (M1, M2, (S_Q), (S_K), H_rep). Le niveau 4 n'est pas disponible : aucune cible Lean n'a été figée, et le Lean ne couvre que la partie abstraite du théorème 4.

## Ce que le carnet savait déjà

- `python3 -B memoire.py mots "règles Q K témoignent seuil"` : aucune fiche ne contient tous les mots. La plus proche est le blocage « Le critère distributionnel survit-il au-delà de la longueur 49 ? » (complément du 4 décembre). Elle rappelle C-489, réfuté : une minoration du rejet ne peut pas témoigner contre C-090. Cela confirme le sens du témoignage employé ci-dessous : il faut que les règles acceptent **plus** sous ν que sous l'uniforme.
- Registre : C-090 (conjecture), C-093 (uniformité après masque), C-129 (domination par θ), C-133 (rendu vide par C-488), C-488 (θₙ ≤ 2^(−Ω(n³)) pour β < 1). Toutes les citations de la v2 concordent avec ces entrées.

## Contrôles refaits

| Contrôle | Résultat |
|---|---|
| Empreinte de la v2 | 5164486e…4e7d, conforme |
| Expérience relancée sur une copie (`python3 -I experience.py`, scratchpad `cyc85-audit/`) | **98,3 s** de temps réel (journal : 98,2 s) ; code 0 ; **0 échec de contrôle** ; **154 valeurs comparées, 0 désaccord** ; `tables.csv` identique octet pour octet à la copie déposée (39c0c780…) ; journal identique, aux durées près |
| Lean (`../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Translation.lean`) | code 0, 2,2 s ; axiomes `propext` et `Quot.sound` seulement ; aucune occurrence de `sorry`, `admit`, `native_decide` ni `axiom` |
| Relecture du calcul de TV(Φ₊ν, Φ₊η) dans `experience.py` (fonction `analyser`) | Juste. Le quotient est représenté par les coefficients de degré ≥ 2 (image linéaire injective du quotient, donc même TV). η remplace chaque groupe de 2^p syndromes par l'uniforme. Le calcul est indépendant de la formule 1 − η(E). |

## 1. Objections de la critique, réponse et v2

| nº | Objection | Réponse | État dans la v2 | Vérification de l'auditeur | Verdict |
|---|---|---|---|---|---|
| 1 (majeure) | Prop. 7 vide à la taille de Eₘ ; « cardinal et symétries » non démontré | acceptée | Prop. 7 recadrée ; prop. 7′ et rem. 7″ ajoutées | **Prop. 7′** refaite. R = RM(3, n) est 𝒢-invariant (substitutions affines, 1 ∈ R). Le noyau de π restreinte à R est l'espace des fonctions affines, de dimension n + 1, donc chaque profil est atteint 2^(n+1) fois par classe. Les orbites de classes ont au plus g₁ éléments, d'où M ≤ \|T₁\| < M + g₁, et T₁ ⊕ H = T₁. J est 𝒢-invariant, et la ligne i est nulle si xᵢ est inessentielle, d'où TV ≥ 1 − ε_n. Au régime, log₂ g₁ = O(n³) ≪ (m+3)/2 et log₂\|Eₘ\| ≤ Lₙ = o(N). **Rem. 7″** refaite : TV(θ′U + (1 − θ′)σ, U) = (1 − θ′)TV(σ, U), et J ∖ A est assez grand. Juste. *Précision* : la portée de 7″ est écrite « pour β < 2/3 », mais C-488 donne θ_d → 0 pour tout β < 1, donc la remarque vaut sur toute la plage. | **levée** |
| 2 (majeure) | Diagnostic « information propre aux circuits, 1/poly(n) » non démontré et non marqué | acceptée | Q&R 2 et § 8 réécrits avec la portée (i), (ii), (iii) ; [Inférence] posée ; inclusions de C-488 et C-129 nommées « non traitées » | Le marquage est en place (l. 11, 378). *Reste mineur* : dans la Q&R 2, le point (iii), « une injection depuis un seul niveau inférieur », omet la réserve « à la constante Q·θ_k près », que le § 8 donne. Pour k < n, la proposition 8 ne mord pas ; c'est la proposition 10 qui prend le relais, sans exclure θ₁(m) → 1. | **levée** (une réserve à recopier dans la Q&R 2) |
| 3 | Fiche 50 non citée | acceptée | Section du carnet ; th. 4, point 7 | Point 7 refait : chaque classe complète contribue Q/\|Eₘ\|, d'où η₂₃ ≥ λ_H. La relation « prolonge » dans `relations.json` est différée jusqu'à la fiche du cycle. | **levée** (relation à inscrire avec la fiche) |
| 4 | Corollaire 5 avec ε, forme non exacte | acceptée | Réécrit : W_Q ≤ Δ⁽²⁾, W_K ≤ Δ⁽³⁾, seuil strict, forme par degré, optimalité | Points 1, 2 et 4 refaits et justes. Sous η, u est uniforme (C-093) et t garde la loi π₃₊ν ; sous U, t est uniforme ; Q et K lisent des fonctions de Φ(F). σ_δ donne W_Q + W_K = (1/8 + δ)(2 − q_n − k_n) pour TV ≤ 1/8 + δ. **Erreur de sens au point 3** (énoncé, l. 177, et preuve, l. 183). Si ν(Q accepte) ≥ q_n et ν(K accepte) ≥ k_n, alors W_Q + W_K = 2 − r_Q − r_K − (q_n + k_n). Dans le cas inverse écrit dans la v2 (ν(· accepte) ≤ q_n, k_n, « rejettent plus »), on a au contraire W_Q + W_K = r_Q + r_K + q_n + k_n − 2. La formule de la v2 vaut donc du côté où les règles rejettent **moins** que l'uniforme. C'est le sens de C-090 et de C-489. Aucune inégalité démontrée n'en dépend. | **levée en partie** : erratum de sens requis |
| 5 | « Contient C-129 » ; portée hors circuits | acceptée | Point 4 ramené à Δ ≤ 1 − θ_d ; paragraphe « Portée du théorème » | Conforme. Le point 4 ne redonne pas κₙ ≥ θ_d ; la proposition 9 le redonne. | **levée** |
| 6 | Hypothèse de la prop. 14 trop forte | acceptée | Prop. 14 sous E″ | Cas j′ inessentielle refait : G invariante par e_{j′} et par e_j ⊕ e_{j′} entraîne G invariante par e_j, donc x_j inessentielle, ce qui contredit son choix. Juste. Contrôlée à n = 3, 4, 5. | **levée** |
| 7 | Bₙ à énoncer sur le quotient | acceptée | Th. 4, point 6 : Bₙ ≤ TV(Φ₊ν, Φ₊η) ≤ 1 − η(Eₘ) ; Δ⁽²⁾ ≤ TV(Φ₊ν, Φ₊η) | Chaîne refaite. Φ est linéaire, H₂ s'annule sur les pivots, et la loi η de C-090 est Φ₊η. Bₙ est un maximum sur des tests, donc au plus la TV. La TV décroît par Φ. u est une fonction de Φ(F), puisque le noyau de Φ est formé des fonctions affines. | **levée** |
| 8 | Q&R 3 trop générale ; μ_T non défini ; E₂T non prouvé | acceptée | Q&R 3 restreinte ; μ_T défini ; simulation à deux portes par pas | Simulation sur n fils refaite : au plus 2 portes par pas, sortie sur un fil gratuite. Juste. La définition des permutations simples vient de l'exploration A, sans relecture de la source par le rédacteur (la v2 le dit). | **levée** |
| 9 | « Exactement uniforme » pour S₁ | acceptée | « presque » pour S₁ ; T₁ exacte | Conforme. | **levée** |
| 10 | Détails ((S_Q), prop. 8.2, prop. 10, doublon du journal) | acceptée en partie | Trois points corrigés ; doublon contesté | Les corrections sont en place. Doublon : dans mon journal relancé, chaque ligne n = 3 à 8 de la section 6 apparaît une seule fois, et les écarts à 1 sont imprimés. Le refus est fondé. | **levée** |

## 2. Énoncés et contrôles par le calcul

« Calculé » signifie : arithmétique exacte dans `experience.py`, relancée par l'audit.

| Énoncé de la v2 | Contrôlé par le calcul ? | Longueurs | Ce qui n'est pas contrôlé |
|---|---|---|---|
| Prop. 1 (stabilité par 𝒢), prop. 2 (vue locale) | oui | n = 3, 4, tout j | n = 5 : tautologique (fermeture construite) |
| Prop. 3, points 1 à 4 | oui (point 4 par contre-exemple) | n = 3, 4 ; point 1 aussi à n = 5, j ≤ 5 | — |
| Th. 4, points 2, 3 et 6 (TV = 1 − η, Δ ≤ TV, Δ⁽²⁾ ≤ TV(Φ₊ν, Φ₊η) ≤ 1 − η, Δ⁽³⁾ ≤ 1 − η₃), point 7 | oui | n = 2 à 5, tout j calculé (n = 5 : j ≤ 5) | régime m/n³ → ∞ |
| Th. 4, point 4 (Eₘ₋d ⊕ H ⊆ Eₘ) | non pour le profil complet (d > j aux longueurs calculées) ; prop. 9 sur 1 ou 2 monômes | n = 3, 4 | profil complet |
| Th. 4, point 5 (un monôme) | indirectement (biais de u₁₂, t₁₂₃ comparés à A) | n = 4 | — |
| Cor. 5, points 1 et 2 | **non** de façon significative : Q et K acceptent tout pour n ≤ 5 (rem. 13), donc W_Q = W_K = 0 ; seule la condition nécessaire Δ⁽²⁾ + Δ⁽³⁾ > 1/4 est évaluée (échoue à n = 4, j ≥ 5) | n = 3 à 5 | toute longueur où les règles ne sont pas triviales (n ≥ 6) |
| Cor. 5, point 3 (formule en r_Q + r_K) et point 4 (optimalité de 1/8) | non (énoncés analytiques) | — | erreur de sens au point 3, repérée par relecture et non par le calcul |
| Prop. 6, point 1 | oui | n = 2 à 5 | points 2, 3 (constructions) |
| Prop. 7 | oui, toutes les orbites | n = 3, 4 | — |
| Prop. 7′ | oui pour les ingrédients : R et J stables, 2^(n+1) par profil et par classe, J ⊆ ∪Zᵢ | n = 3, 4 | assemblage des orbites au cardinal M, régime |
| Rem. 7″ | non | — | toute la construction (preuve seulement) |
| Prop. 8, point 1 | oui | n = 2, 3, 4 (et n = 5, j = 5) | — |
| Prop. 9 | oui sur 1 ou 2 monômes | n = 3, 4 | profil complet |
| Prop. 10 | constante seulement (n = 103, 200) | — | télescopage (preuve) |
| Lemme 11, prop. 12 | oui | n = 2 à 5 | — |
| Rem. 13 | preuve combinatoire ; cohérente avec le calcul | n = 4, 5 | — |
| Prop. 14 (E′ et E″) | oui | n = 3, 4, 5 | régime (vide par [Inférence]) |
| Prop. 15 | non | — | D̄ jamais calculé |
| Prop. 16 | oui, lois exactes des descriptions | n = 3, 4, j ≤ 2 | grands j |
| Prop. 17 | non | — | μ_T jamais calculé |
| Lemme 18 | non (règles triviales à n ≤ 5) | — | — |
| Valeurs des explorateurs et du contradicteur | 154 comparées, 0 désaccord | n = 3, 4, 5 | n = 5, j = 6 de B (une seule implantation) |

**Formalisation.** `Translation.lean` a été écrit sur la v1. Ses énoncés correspondent aux points de la v2 qui n'ont pas changé, sous une forme plus générale : groupe abélien fini quelconque, H liste quelconque pour les points 2, 3 et 6.
- `tv_formule`, `test_E_atteint` et `paires` correspondent au point 2. `paires_classes` le donne sous la forme par élément ; le regroupement en Σ_c |S_c|² n'est pas écrit.
- `projection_eta` et `card_H` correspondent au point 1, et `theoreme4` au point 3. J'ai vérifié qu'en divisant par 2|E||H|, avec |H| = |P|, on retrouve TV(π₊ν, U_P) ≤ 1 − η(E).
- `un_monome` correspond au point 5, et `test_le` à la forme générale du point 6.

Les nouveautés de la v2 ne sont pas formalisées : la chaîne par Φ, Δ⁽²⁾ ≤ TV(Φ₊ν, Φ₊η) et le point 7. TV(Φ₊ν, Φ₊η) ≤ TV(ν, η) est une instance de `projection_contracte`, mais Φ n'est pas défini. Ne sont pas formalisés non plus le point 4, l'instance (F₂)^N avec le vrai profil, le corollaire 5 et la proposition 7′. Aucune cible n'a été figée : la ligne « Correspondance — OK » n'est pas émise.

## 3. Heuristiques et issues de R2

- Toutes les estimations non démontrées sont entre crochets [Inférence] : l. 11, 168, 326, 353, 378, 394, 396, 399, et § 10, point 8. J'ai cherché « plausible », « probablement », « pressent », « heuristique », « ≈ » et « prévoient ». Chaque occurrence sans crochet est une valeur calculée ou un énoncé démontré.
- Aucune [Inférence] n'entre dans une preuve. Les conséquences de M1 et M2 sont écrites au conditionnel. Le recâblage par types de portes est déclaré sans énoncé qui en dépende.
- La v2 ne prétend décider ni (a), ni (b), ni (c) : « Aucune des issues (a), (b), (c) de R2 n'est démontrée » (Q&R 1) ; « R2 n'est pas décidé » (§ 8) ; « Il n'est donc établi pour aucun couple qu'elles témoignent ou ne témoignent pas » (§ 9). La proposition 12 donne une condition suffisante pour (b) et (c), sans l'établir.

## 4. Verdict

**Conforme comme résultat partiel, avec un erratum non bloquant.**
- Les preuves sont complètes, les constantes justes, et les dix objections ont reçu une réponse : neuf sont levées, une l'est en partie.
- L'expérience se reproduit à l'identique (98 s, 0 échec, 154/154).
- Le Lean compile et correspond aux points abstraits du théorème 4 qu'il annonce.

**Corrections demandées** (une v3 ou un erratum daté, sans nouvelle critique) :
1. Corollaire 5, point 3 (l. 177) : remplacer « Du côté où les deux règles rejettent plus que l'uniforme » par « Du côté où les deux règles acceptent plus sous ν que sous l'uniforme (ν(Q accepte) ≥ q_n et ν(K accepte) ≥ k_n) ». Dans la preuve (l. 183), remplacer « ≤ » par « ≥ » dans les deux conditions.
2. Q&R 2, point (iii) : ajouter « à la constante Q·θ_k près », comme au § 8.
3. Remarque 7″, portée : « pour β < 1 (C-488) » au lieu de « pour β < 2/3 ».

**Niveau recommandé.**
- **3** pour le résultat partiel principal (théorème 4 et corollaire 5), et pour les impossibilités de méthode 6, 7′ et 7″ énoncées comme telles.
- **2** pour la question du cycle (R2) : obligations ouvertes nommées M1, M2, (S_Q), (S_K) et H_rep.
- Pas de niveau 4 : aucune cible figée, et la formalisation est partielle.

Le reste au critère est inchangé : aucune borne non triviale de Δₙ, r_Q ou r_K au régime m/n³ → ∞.

## 5. Affirmation de registre proposée

- **Énoncé.** Pour tout n ≥ 2 et tout m, la distance du profil de degrés deux et trois à l'uniforme sous l'uniforme de Eₘ vérifie Δₙ ≤ TV(ν, η₂₃) = 1 − η₂₃(Eₘ), où η₂₃(Eₘ) est la probabilité que F ⊕ q reste dans Eₘ pour q forme uniforme de degrés deux et trois. En degré deux, on a aussi Bₙ ≤ TV(Φ₊ν, Φ₊η) ≤ 1 − η(Eₘ), de sorte que les règles Q et K ne peuvent témoigner de Bₙ + Rₙ > 1/4 à une longueur n que si Δₙ⁽²⁾ + Δₙ⁽³⁾ > 1/4, donc Δₙ > 1/8, seuil optimal pour cet argument.
- **Domaine.** Modèle de CYC-0011 (DAG sur B₂, constantes gratuites, uniforme sur les fonctions distinctes), toutes longueurs et tout (c, β), contrôlé exactement à n ≤ 5. La quantité η₂₃(Eₘ) reste inconnue au régime m/n³ → ∞, et R2 n'est pas décidé.
