<!-- CYC-0086 · audit · 6 décembre 2026 · Claude Opus 5.5 (claude-opus-5-5) · auditeur, contexte neuf, distinct des explorateurs, du bibliothécaire, du rédacteur, du contradicteur et du formaliseur · pièces lues (SHA-256) : démonstration v2 05_PROOFS/DRAFTS/CYC-0086-v2.md 8fb774518358fccd084304f4633b6e6d615cdabd13e756584cfd12317e62350a (conforme à l'empreinte attendue) ; v1 CYC-0086.md 419ab9c2cfb5… ; critique 05_PROOFS/CRITICISM/CYC-0086-critique.md d8d17d327d74… ; réponse CYC-0086-reponse.md 9c9448f05a6b47287449ba68605a93a5fd9c2317685e24c7e69ece6d189d10e2 (conforme) ; spec.md 27ceeb92dfe2… ; carte.md 183f4e0a8442… ; 03_EXPLORATION/CYC-0086-confrontation.md a911360ba288… ; RESULTS/CYC-0086-experience.md 10a0d1d2e1c1… ; experience.py 1d572b98ae76… ; complement_v2_ck.py 93ddb47ffbbe… ; complement_v2_ro_ord.py 390c1ab54557… ; sorties/complement_v2.txt 3c672bb4ad97… ; 06_LEAN/CYC-0086/formalisation.md 956e67543a47… ; Concentration.lean e438076394a6… ; registre (C-488, C-490) ; QUALITY_GATES.md 3bae03c47d39… · non lus : notes-direction.md, memoire/evaluation/, dossier Médias · aucune opération git, aucun téléchargement -->

# CYC-0086 · Audit de la démonstration v2

## Questions et réponses

**La v2 démontre-t-elle ce qu'elle annonce ?** Oui. J'ai refait à la main les preuves ajoutées ou modifiées : proposition 12 bis et sa constante c_k, corollaires 20′ et 20″, seuils du théorème 18, lemme 22, variante surjective du modèle jouet, point 5 du théorème 8. Je n'y trouve aucune faute de preuve. J'ai recalculé c₂ et c₃ avec un programme indépendant : les fractions sont identiques.

**Le cycle décide-t-il sa question au niveau m ?** Non, et la v2 le dit partout. Λₙ, Δₙ, η₂₃(Eₘ) et l'issue (c) restent ouverts au régime m/n³ → ∞. Les heuristiques (Λₙ → 1, Λ_RO → 1, conjecture H) sont marquées et ne servent à aucune preuve. Le recâblage est « réduit à une question de stabilité », et non « fermé ».

**Quel niveau ?** Niveau 3 pour le résultat partiel énoncé comme tel. La question du cycle, au niveau m, reste au niveau 2. Le niveau 4 n'est pas disponible : aucune cible Lean n'a été figée, et le Lean ne couvre que la couche abstraite.

## Ce que le carnet savait déjà

- `python3 -B memoire.py mots "circuits minimaux recâblage"` : aucune fiche ne contient tous les mots. La plus proche est la fiche du cycle 85, « Le profil sous la boule et la stabilité par formes » (C-490). Viennent ensuite la fiche 46, qui traite d'un autre recâblage (compteur de parité), et des fiches sans rapport.
- Recherche par le sens (`mots_sens.py`, k = 10) : « Le nombre de circuits minimaux d'une fonction de petite complexité est-il concentré, et un audit a-t-il déjà validé une telle borne ? ». Elle rend la magnification (fiche 07), des veilles (Hirahara 2018, Liu–Pass 2020) et des blocages du laboratoire. Aucune fiche ne porte sur r(F), sur Λ ou sur un test de densité. Cela confirme la section du même nom de la v2.
- Registre : C-488 (θₙ ≤ 2^(−Ω(n³))) sert au lemme 0, point 4. C-490 (Δₙ ≤ 1 − η₂₃(Eₘ), avec le théorème 4 de CYC-0085-v2) sert aux corollaires 20, 20′ et 20″. Les citations de la v2 concordent avec ces entrées.

## Contrôles refaits

| Contrôle | Résultat |
|---|---|
| Empreintes de la v2 et de la réponse | conformes (8fb77451…350a ; 9c9448f0…10e2) |
| `experience.py`, mode complet, copie dans le bloc-notes `cyc86-audit/` | **81,3 s** de temps réel (journal : 81,1 s ; 90,9 s au dépôt) ; code 0 ; force brute 194 + 2 930 accords, 0 désaccord ; toutes les assertions passent (identité de la proposition 10 sur chaque triplet, Σ_{normales} s = 5^(N−1)(2N − 3)!!) ; `resultats.json` identique à la copie déposée, aux durées près |
| `experience.py n5k6` | **54,8 s**, 715 Mo de mémoire maximale (dépôt : 67,3 s, 680 Mo) ; `resultats_n5k6.json` identique aux durées près ; \|E⁼₆\| = 8 430 800 |
| `complement_v2_ck.py` et `complement_v2_ro_ord.py` | 6,6 s et 0,3 s ; sortie concaténée **identique octet pour octet** à `sorties/complement_v2.txt` |
| Recalcul indépendant de c_k (`audit_ck.py`, 7ad1c396…, sans importer `experience.py` : énumération des programmes de lecture unique, classes par ensembles de triplets, recâblage par réévaluation) | c₂ = **160/399** (0,06 s) et c₃ = **75008/113085** (10,6 s), identiques à la v2 ; \|RO₃\| = 114, \|RO₄\| = 2 154, Σ r = 300 et 15 000 |
| Contrôle des corollaires 20′, 20″ et du lemme 22 à n = 4 (`audit_cor20.py`, 6c7c9a5d…, 4,7 s) | Trois parties E (poids ≤ 5 ; 3 000 tables tirées au hasard ; densité nulle sur S₃(0)), ε ∈ {1/4, 1/2} : **0 violation**. La borne 20′ est presque atteinte pour la troisième partie (η₂₃ = 0,0625 contre 0,125). Lemme 22 vérifié sur les 65 536 fonctions, à ε = 1/8 et 1/4 : 0 échec |
| Lean, `../../../.outils/lean-4.24.0-darwin_aarch64/bin/lean -DwarningAsError=true Concentration.lean` | code 0, 3,46 s ; binaire 9544be23… (le même qu'au dépôt) ; axiomes `propext`, `Quot.sound`, et `Classical.choice` pour `noyau_un` seulement ; aucune occurrence de `sorry`, `admit`, `native_decide` ni `axiom` |
| Seuils du théorème 18 à ε = 0,1 (calcul de l'auditeur) | 2^(n+1)e^(−t/50) vaut 1,79 (n = 16), 0,33 (17), 0,043 (18), 4,0·10⁻³ (19) ; avec la queue exacte, 2ⁿβ_t vaut 0,17 (16), 0,027 (17), 2,7·10⁻³ (18) |

## 1. Objections de la critique, réponse et v2

| nº | Objection | Réponse | État dans la v2 | Vérification de l'auditeur | Verdict |
|---|---|---|---|---|---|
| 1 (majeure) | (c) : une identité à Γ fixé présentée comme un minorant | acceptée | Proposition 12 bis ; « Réponse à (c) » réécrite | **Point 1** refait. Sur la tranche, Γ et Γ_{v,θ} ne lisent que V (proposition 3), et π(e) ≠ 0 ssi e a un monôme x_S avec S ⊆ V, \|S\| ∈ {2, 3}. Le renommage de V transporte R(F), le tirage et ces monômes. Les blocs RO_V sont de même taille, donc E_tranche[g] = c_k. **Point 2** : P_k(n) = (1 − q)c_k + q·E[g \| hors], g ∈ [0, 1], donc l'écart est ≤ q. La borne de q du théorème 8 est revérifiée : (20k²)^k/(2·5^k)·2(k + 1) = (2k)^(2k)(k + 1). **Point 3** : il y a 16·binom(k+1, 3) fonctions ℓ₁ℓ₂ℓ₃ ⊕ (XOR des autres) ⊕ c. Les portes de la récurrence sont XOR sur le nœud XOR et « ET » dans le nœud « ET » (lemme 5, point 3), donc il y a exactement deux portes « ET ». La plus haute a ∂ᵥF = 1, et π(Y) contient un monôme de degré 2, d'où ρᵥ ≥ 1, 4/7 et g ≥ 2/7. *Précision mineure* : à k = 2, il n'y a pas de nœud XOR, mais l'argument tient, car v est la sortie. Valeurs : c₂ et c₃ recalculés indépendamment ; c_k est identique pour n = 3, 4, 5 ; les écarts 0,019, 0,010 et 0,011 sont sous q. | **levée** |
| 2 (majeure) | « Fermé » repose sur une inférence ; profil non surjectif | acceptée ; modèle surjectif accepté en partie | « Réduit à une question de stabilité de E⁼ⱼ, sans gain démontré sur C-490 » (Q&R 2, conséquence du th. 15, prop. 16, § 9) ; th. 15, point 2 | Le mot « fermé » n'apparaît plus que dans le journal et dans « Il n'est pas fermé » (§ 9). **Variante surjective** refaite. Le noyau vaut (1/(2^q − 1))·(1/\|J(y′)\|)·min(1, \|J(y′)\|/\|J(y)\|) = min(1/\|J(y′)\|, 1/\|J(y)\|)/(2^q − 1), qui est symétrique. Chaque couple (y, j) a R états, d'où Λ = 0. TV = Σ_{y∈A}(M/Z − 2^(−q)) = M\|A\|/Z − \|A\|/2^q, avec Z = M\|A\| + 2^q − \|A\|. Juste. *Remarque* : l'acceptation y est de type Metropolis, selon la taille de fibre. Le modèle imite donc la chaîne de Metropolis de la proposition 16, point 3, plutôt que le rejet par sortie de la proposition 13, que modélise le point 1. La conclusion « aucun argument qui n'emploie que ces quatre propriétés » n'en dépend pas. | **levée** |
| 3 (majeure) | Facteur 2^(n+1) superflu pour η₂₃ ; seuils « n ≥ 19 » | acceptée | Corollaires 20′ et 20″ ; théorème 18 avec queue exacte ; seuils corrigés ; expérience à n = 7 à 10 proposée | **20′** refait. η₂₃(G) = E_q[1_{G⊕q∈E}]/\|E\| ≤ ν(G) pour toute partie finie, puis on scinde selon T. Pour F fixé, (F ⊕ q)(1_S) contient q_S en propre, donc les t valeurs sont i.i.d. uniformes. **20″** refait. E_q[(−1)^(q(x)⊕q(y))] = 1 ssi x et y ont le même vecteur de monômes de degrés 2 et 3. Si \|x\| ≥ 2, les paires du support déterminent le support, d'où au plus 2ⁿ + (n + 1)² termes non nuls, puis Tchebychev. **Théorème 18** : union sur 2ⁿ valeurs de (aᵢ), a_∅ nié globalement. Tables de la v2 recalculées : 0,24, 0,060, 2,5·10⁻³, 3,9·10⁻⁵ et 3,2, 0,47, 0,028, 6,3·10⁻⁴. *Reste mineur* : « le théorème est vide pour n ≤ 18 à ce seuil » (§ 5) est inexact. Le terme d'erreur passe sous 1 dès n = 17 (Hoeffding, 0,33) et dès n = 16 avec la queue exacte (0,17). Le compte rendu d'expérience, antérieur à la v2, garde « n ≥ 19 » et « n = 16 à 20 ». Le § 8 de la v2 le remplace. | **levée** (deux précisions de seuil) |
| 4 | Le test de C mesure une condition suffisante | acceptée | Lemme 22 ; correction du § 5 nuancée | Refait. Chaque point est dans t sphères S₃(e), donc E_e[dens_{S₃(e)}] = dens. Puis \|b\| ≤ ε + (½ − ε)P(\|D_e\| ≥ ε), et ν est invariante par translation (m ≥ 1). Contrôlé sur les 65 536 fonctions à n = 4. | **levée** |
| 5 | Convention des programmes ordonnés | acceptée, recalculée | Théorème 8, point 5 | e(Γ) = k!/∏ t_v, formule des équerres sur une arborescence. Les valeurs 0,3673 et 0,4297 et la fraction 13832/44875 sont reproduites par la relance. Le facteur k! sur q′ est revérifié : r_ord ≤ 2^k k!·r, et r_ord ≥ 2^k·r. Λ_RO^ord(N) > 0, car le peigne a e = 1 et le XOR complet a Σe > 1. | **levée** |
| 6 | Portée numérique de la borne | acceptée | Remarque après le théorème 8 ; q′ resserré | 2·3·256/(n − 2) < 0,1 ⇔ n > 15 362 ; 8·6⁶/(n − 3) < 0,1 ⇔ n ≈ 3,7·10⁶. q′ ≤ (2k²)^k·2(k + 1)/((n − k)(2k − 1)!!) est revérifié. | **levée** |
| 7 | Σ s du § 8 (facteur 2) | acceptée | § 8, point 2 : normales et RO_N distinguées | La relance donne Σ_{normales} s = 75, 1 875, 65 625 (assertion du programme), soit 150 sur RO₃. Le Lean le confirme (`somme_s` = 150). | **levée** |
| 8 | Rédaction du lemme 1 ; bascule de type | acceptée (point 1, remarque) ; en partie (point 4) | Renvoi au point 3 ; type orienté ; remarque sur la bascule (lemme 1, prop. 14) | En place. Le refus partiel est fondé : la v1 parlait déjà de triplets. Le théorème 2 et la proposition 9 n'emploient que « même classe ⇒ mêmes fonctions de portes ». | **levée** |
| 9 | Force brute à k = 3 non indépendante du lemme 1 | acceptée | Contrôle du théorème 2 précisé | En place. | **levée** |
| 10 | Coquilles | acceptée | Corrigées | En place. | **levée** |
| Barrières | H et Razborov 1997 ; sortie XOR | reprises | Q&R, § 5, § 9 | Attribuées au contradicteur. L'affaiblissement de l'heuristique est marqué `[Inférence]`. | conforme |

**Trois remarques nouvelles de l'auditeur, toutes mineures et sans effet sur une preuve :**
1. *Théorème 18 et proposition 11.* « invariante par translation […] ν⁼ⱼ et ρⱼ » ne vaut que pour j ≥ 2, puisque E⁼₁ contient ¬xᵢ et non xᵢ. Pour ν, il faut m ≥ 1. Les énoncés ne servent qu'à ces niveaux.
2. *Confrontation.* Elle écrit encore « je ferme donc le recâblage comme voie autonome ». Le bilan (`pilotage.py bilan`) et le registre doivent reprendre la formulation de la v2.
3. *Formalisation.* Elle a été faite sur la v1. Les trois pièces compilées sont inchangées dans la v2 : le lemme 0 et le théorème 8, point 1, sont identiques au diff, et le théorème 15, point 1, aussi. Le point 2 du théorème 15 n'est pas formalisé.

## 2. Énoncés et contrôles

| Énoncé (v2) | Contrôlé par le calcul | Tailles | Lean | Ce qui n'est pas contrôlé |
|---|---|---|---|---|
| Lemme 0, points 1 à 3 | indirectement : Λ en fractions | n ≤ 5 | **oui** : `tv_formule`, `tv_min`, `test_le`, `test_atteint`, `cauchy_schwarz_tv`, `markov_bas`, `markov_haut` ; mise à l'échelle N·R vérifiée par l'auditeur | — |
| Lemme 0, point 4 (transfert, C-488) | non | — | non | entièrement sur papier |
| Lemme 1 (rigidité) | par la force brute, r(¬xᵢ) = n + 10 | k ≤ 3, n = 3, 4 (r(¬xᵢ) jusqu'à n = 5) | non | indépendant du lemme 1 seulement à k ≤ 2 |
| Théorème 2 (r = 2^(k−1)s) | force brute, 194 + 2 930 fonctions | k = 2, 3 ; n = 3, 4 | facteur commun seulement (`tv_echelle`) | l'action libre en général |
| Prop. 3, lemmes 4 à 6, théorème 7 | toute la tranche ; Σ r ; `canon.py` du contradicteur (deux bases) ; `audit_ck.py` (Σ r = 300, 15 000) | N ≤ 5 | N = 3 : `RO3_card`, `RO3_essentielles`, `somme_s` | lemme 6 : contrôle exhaustif de A (657 112 produits, n = 5), non refait |
| Théorème 8, point 1 (Λ₂ = 96/475) | exact | n = 3, 4, 5 | **oui pour le calcul** (`s_un`, `s_trois`, `evenement`, `lambda2_s`, `lambda2_r`) | E⁼₂ = RO₃, s = coupures de tête, r = 2s : sur papier |
| Théorème 8, point 2 (borne en (2k)^(2k)) | non : n = 4, 5 < 3k + 2 | — | non | la borne elle-même |
| Théorème 8, points 3 et 4 (Λ_RO, base ET) | séries génératrices exactes | N ≤ 40 | non | Λ_RO → 1 (inférence) |
| Théorème 8, point 5 (programmes ordonnés) | `complement_v2_ro_ord.py`, contradicteur | N ≤ 5 | non | — |
| Proposition 9 (minorant par réassociation) | non | — | non | entièrement sur papier |
| Proposition 10 (déplacement exact) | assertée sur chaque triplet | n = 3, 4 tout k ; n = 5, k ≤ 6 | non | — |
| Proposition 11 (atténuation) | vide aux tailles calculées (\|B₃\|/2ⁿ ≥ 13/16) | — | non | sur papier |
| Proposition 12 (dim D < p + t) | dim max 6 et 13 < 20 | n = 5, k ≤ 6 | non | — |
| **Proposition 12 bis** (c_k) | c_k exact ; écart sous q ; recalcul indépendant de l'auditeur | k = 2, 3, 4, n ≤ 5 (auditeur : k = 2, 3) | non | la borne en (2k)^(2k) ; inf_k c_k |
| Propositions 13, 14 (chaîne, squelette) | taux de rejet seulement | n = 4, 5 | non | la symétrie du noyau n'est pas assertée numériquement |
| Théorème 15, point 1 (modèle jouet) | — | — | **oui** : `noyau_symetrique`, `noyau_un`, `image_omega`, `jouet_lambda_nul`, `jouet_tv` | stationnarité déduite sur papier |
| **Théorème 15, point 2** (profil surjectif) | non | — | non | vérifié à la main par l'auditeur |
| Proposition 16 (Fourier) | non | — | non | sur papier ; équivalence finale `[Inférence]` |
| Lemme 17, théorème 18 | queues exactes | n = 5 à 12 | non | inégalité vide à n ≤ 5 |
| Lemme 19 | non | — | non | élémentaire |
| Corollaires 20, **20′, 20″** | contradicteur (`cor20.py`, Eⱼ, n = 4, j ≤ 6) ; auditeur (trois parties E, n = 4) | n = 4 | non | sans contenu aux tailles calculées |
| **Lemme 22** | auditeur : toutes les fonctions | n = 4 | non | — |
| Corollaire 21 (sous H) | non | — | non | conditionnel |
| Test préalable de H | exact | n = 4, 5, k ≤ 6 | non | ne teste pas le régime |

## 3. Heuristiques et portée

- **Marquage.** Λ_RO(N) → 1 est une `[Inférence]` (théorème 8, portée exacte ; § 8, point 2, où la déduction conditionnelle par quasi-puissances est juste). Λₙ → 1 au régime m est « à démontrer », avec M1 et M2 non départagés et la conjecture L marquée `[Inférence]` (§ 8, point 1). La conjecture H est marquée « conjecture `[Inférence]` », et le corollaire 21 « démontré, sous H ». L'équivalence en difficulté avec C-490 est marquée `[Inférence]` (proposition 16). La douteuse dim D = p + t au niveau m l'est aussi (« Réponse à (c) »). On compte neuf marques au total. **Aucune ne sert de prémisse à un énoncé dit démontré.**
- **Ce que la v2 ne prétend pas.** Λₙ au niveau m : « Rien n'est démontré au niveau m » (théorème 8) ; Δₙ : « Non décidée » (§ 9) ; issue (c) au niveau m : « ouverte » (proposition 12 bis, § 8, point 4, § 9). Conforme.
- **Recâblage.** « Réduit à une question de stabilité de E⁼ⱼ, sans gain démontré sur C-490 […] Il n'est pas fermé » (§ 9 ; Q&R 2 ; proposition 16). Conforme. Seule la confrontation garde « fermé » (remarque 2 ci-dessus).
- **Critère sur l'obstacle entier (§ 8).** Le reste est déclaré inchangé en valeur, et sa forme change : Δₙ est encadré par deux quantités nommées. L'ingrédient manquant est nommé pour chacune des quatre questions ouvertes. Conforme à la consigne.

## 4. Verdict

**Conforme comme résultat partiel, niveau 3.** Aucune objection de la critique ne reste non levée. Il reste trois précisions mineures, à porter par un erratum ou au bilan, sans nouvelle version :
- le seuil « vide pour n ≤ 18 à ε = 0,1 » : non vide dès n = 17 (Hoeffding) ou dès n = 16 (queue exacte) ;
- à k = 2, la proposition 12 bis, point 3, n'a pas de nœud XOR ;
- l'invariance par translation vaut pour j ≥ 2.

Le niveau 3 couvre :
- le lemme 0 ;
- le lemme 1 et le théorème 2 ;
- la proposition 3, les lemmes 4 à 6 et le théorème 7 ;
- le théorème 8 ;
- les propositions 9 à 14, dont la 12 bis ;
- le théorème 15 ;
- la proposition 16, points 1 à 4 ;
- le lemme 17, le théorème 18 et le lemme 19 ;
- les corollaires 20, 20′, 20″ et le lemme 22.

**La question du cycle reste au niveau 2.** Il s'agit de R2 au régime m : Λₙ, l'issue (c), le transfert vers Δₙ, et η₂₃(Eₘ). La démonstration est partielle, et les obligations ouvertes sont nommées au § 8 : M1 contre M2, les quasi-puissances sur la tranche, H et inf_k c_k.

**Niveau 4 indisponible.** Aucune cible n'a été figée. Le Lean compile sans réserve et ses énoncés correspondent fidèlement aux énoncés de la v2 qu'il dit couvrir : lemme 0, points 1 à 3 ; théorème 15, point 1 ; calcul final de Λ₂ sur RO₃. Il ne contient pas le modèle de circuits.

## 5. Affirmation proposée pour le registre

**Énoncé.** À tout niveau fixé k ≥ 2, le nombre de circuits minimaux n'est pas concentré. Sur la tranche de lecture unique, r(F) = 2^(k−1)·∏(2bᵢ − 3)!!, et Λₖ(n) → Λ_RO(k + 1) > 0 à l'écart 2(k + 1)(2k)^(2k)/(n − k) près, avec Λ₂ = 96/475 exactement. Le recâblage d'une porte « ET » déplace le profil avec une probabilité qui tend vers c_k > 0 (c₂ = 160/399), et un modèle jouet montre que concentration, brassage, dimension pleine et stationnarité ne décident pas Δₙ → 0. Enfin, pour toute partie finie E de fonctions, η₂₃(E) ≤ ν_E(|dens_{S₃(0)}(F) − ½| < ε) + β_t(ε), et Δₙ ≥ ν(|dens_{S₃(0)}(F) − ½| ≥ ε) − 2ⁿβ_t(ε).

**Domaine.**
- Le modèle est celui de CYC-0085 : base B₂ (les théorèmes 2 et 8 valent aussi en base des huit types « ET »), constantes et sortie sur un fil gratuites, circuits à renumérotation et échange de fils près.
- Les bornes de convergence demandent n ≥ 3k + 2. Le test de densité vaut pour tout (c, β).
- Rien n'est décidé au niveau m : ni Λₙ, ni l'issue (c), ni Δₙ, ni η₂₃(Eₘ). Le recâblage est réduit à une question de stabilité de E⁼ⱼ, sans gain démontré sur C-490.

**Dépendances à déclarer :**
- C-490@1, par les corollaires 20, 20′ et 20″ (théorème 4 de CYC-0085-v2) ;
- C-488@1, par le lemme 0, point 4.

## 6. Hypothèse ouverte proposée : conjecture H

**Énoncé.** Pour (c, β) fixé, avec β ∈ (0, 1), et ν l'uniforme sur Eₘ, on a liminf_n ν(|dens_{S₃(0)}(F) − ½| ≥ ε) ≥ c(ε), avec c(ε) → 1 quand ε → 0. Sa forme faible (c₀ > 0 pour un ε₀ fixé) entraînerait déjà liminf Δₙ ≥ c₀ et limsup η₂₃(Eₘ) ≤ 1 − c₀. Elle découle d'un biais global constant sous ν (lemme 22).

**Domaine et test.**
- Les appuis de H sont heuristiques : ils valent sous ρ ou pour des circuits aléatoires, et une sortie XOR les affaiblit sous ν. Le test exact à n ≤ 5 n'est pas concluant.
- Test à faire : n de 7 à 10, à des niveaux j où presque toute fonction lit les n variables. La loi doit être une approximation de ν⁼ⱼ, signalée comme telle, et non ρⱼ.
- H perd son appui si la part équilibrée sur S₃ tend vers 1 quand j croît.

## Références

- Razborov 1997 : preuves naturelles, notion de propriété utile (§ 5 de la v2, d'après le contradicteur).
- Hoeffding 1963 : inégalité de concentration du théorème 18 et du corollaire 20′.
- Pièces du carnet : C-488, C-490, théorème 4 de CYC-0085-v2.
