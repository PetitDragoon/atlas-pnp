<!-- CYC-0082, auditeur (n'a écrit aucune autre pièce du cycle). Session Claude (Opus 5.5), 2 décembre 2026. Pièces relues : démonstration SHA-256 de9859ea7d21bfcc52e76c766b151ff39442ca39b7326aea94646d2f1031e673 (numéros de ligne « D l. ») ; critique SHA-256 1729787e72b026f2ed2a08426f50564a5eb25615a87f471204e19bb3ace8c343. Calculs : laboratoire/07_EXPERIMENTS/CYC-0082/audit/audit.py (SHA-256 7fe33951…4020), relevé releve-complet.txt, 20 s sur un cœur. Rien déposé au registre. -->

# CYC-0082 · Audit

## Questions et réponses

**La constante 97/32 tient-elle ?** Non. La fonction F₆,₁ de la critique est une symétrie d'arité 9 d'influence totale uniforme 393/128 > 97/32. Je l'ai redémontrée pour tout k et recontrôlée par un programme écrit pour l'audit, sur toutes les matrices, jusqu'à l'arité 13. La conjecture C2 ne garde que sa forme « il existe une borne finie K », avec K ≥ 393/128.

**Le théorème 9 reste-t-il démontré ?** Oui. Son énoncé ne fixe pas K. Chaque maillon est vérifié sur la source : KKL (O'Donnell, p. 267), lemme 3.6 et corollaire 3.8 de Banakh et Michno (p. 18 et 20), preuve de leur proposition 4.5 (p. 22 et 23), théorème 3.4 (p. 16). Les quantificateurs sont dans le bon ordre. Seuls des passages annexes et des chiffres sont à corriger.

**Que reste-t-il d'ouvert ?** La conjecture C2 elle-même, la variante de Shapley (une lacune réelle pour les symétries non croissantes), et l'optimalité des valeurs extrêmes dès l'arité 7. Le cas nº 16 n'est pas classé.

## Verdict

**Niveau recommandé : 3** pour le théorème 9 (implication conditionnelle « C2 ⇒ condition 2-à-1 aléatoire ⇒ NP-dureté sous Rich 2-to-1 ») et pour les énoncés locaux (lemmes 1 et 2, propositions 3, 4, 5 corrigée, 6, théorèmes 7 et 8), avec le nouveau fait F_{k,1}. La question du cycle (les symétries vérifient-elles les hypothèses de Banakh et Michno ?) reste au **niveau 2** : les obligations O3, O5 et O6 de la carte sont ouvertes, réduites à C2 sous μ_{1/2}. R4 est rempli par sa troisième branche (« énoncé le plus fort démontré »). Le niveau 4 est hors d'atteinte : aucune cible Lean figée, et ni les influences ni KKL n'existent dans Mathlib.

**Décision recommandée : corriger**, puis valider au niveau 3 et clore. Corrections indispensables :

1. **C2** (D l. 11, 181, 183, 209, 212, 213) : supprimer la forme forte K = 97/32, la déclarer réfutée par F₆,₁ (arité 9), écrire « il existe K », avec K ≥ 393/128 démontré. Les X_k ne sont plus « les maximiseurs » au-delà de l'arité 8 (D l. 213).
2. **Constante** (D l. 140 et 183) : 9K⁻²9⁻ᴷ vaut 1,2544·10⁻³ pour K = 97/32 ; écrire « ≈ 1,25·10⁻³ » ou une borne exacte, et ne plus prendre 97/32 comme exemple de K. Pour K = 393/128, la valeur est 1,1222·10⁻³. Mêmes arrondis vers le haut dans l'expérience pour K = 4 et 5 (8,57·10⁻⁵ et 6,10·10⁻⁶ ; « ≥ 6,1·10⁻⁶ » est faux de peu).
3. **Proposition 5 (a)** (D l. 93 et l. 231) : remplacer « pour toute loi dont le support n'est pas contenu dans {a3, a4} » par « pour toute loi dont le support contient deux mots de préfixes de longueur 4 distincts, c'est-à-dire |supp q| ≥ 2 et supp q ≠ {a3, a4} ». Définir ρ (corrélation maximale de Mossel).
4. **Variante de Shapley** (D l. 160) : dire que la minoration Var_p(f) ≥ 4/25 n'est établie que pour les symétries croissantes ; pour les autres, la borne μ_p(f) ≤ 4/5 au même p manque (voir « Objections », point d).
5. **Portée** : « croissant » → « unate (cinq coordonnées croissantes, trois décroissantes) » (D l. 179) ; intervalle de Shapley 0,26 à 0,48, avec M(4,5) et M(5,6) (D l. 179) ; retirer l'attribution à B d'une comparaison de tables à l'arité 11 (D l. 181) ; statut « conditionnel à une mesure » pour BLP+AIP (D l. 191) ; reformuler D l. 244 et 245 (voir point e).
6. **Statuts** : une seule règle (voir point f), appliquée à D l. 15, 69, 199 et 212.

**Effet sur l'obstacle.** Sur ce sous-problème (fiPCSP du cas nº 16), le blocage « point d'appui qui grandit » est **réduit** pour la méthode par l'influence uniforme : trois hypothèses (H1, H2, H3) se ramènent à une seule conjecture, C2. Le cas n'est pas classé. L'obstacle général du [tableau du projet](../../../README.md#où-la-recherche-bute) est **inchangé** : le résultat visé est une dureté conditionnelle d'un problème à promesse, et aucune ligne du tableau ne porte sur ces symétries. Question qui réorientera la suite : **existe-t-il une suite de symétries d'influence totale uniforme non bornée ?** À défaut d'une preuve de C2, chercher (H1) et (H3) séparément, car C2 n'est pas nécessaire à la sélection.

## Maillons

| Maillon | Statut | Raison |
|---|---|---|
| Fait 0.1 (gabarit) | redémontré par moi | ≠ donne le pliage, {0} et {1} l'idempotence. L'identification avec le fiPCSP d'AHM (§2) n'est pas lue ; seul le nom en dépend. |
| Fait 0.2 (mineurs, fictives) | redémontré par moi | Recopie des colonnes. Nuance de la critique vérifiée : une identification surjective peut rendre une coordonnée fictive ; le §2.2 des sources dit le contraire. Sans effet sur le théorème 9. |
| Lemme 1 | redémontré par moi | Lignes ∅, S₂∪S₃, S₁∪S₃, S₁∪S₂, S₁∪S₂ pour a1, a2, a3. |
| Lemme 2 et certificat dual | redémontré par moi | R₁ à R₅ = k et somme n recalculées à la main ; y·a = (4, 4, 4, 5, 4, 4)/9. |
| Proposition 3 | redémontré par moi | Tailles (1, 1, 3, h, 2, 2+h) : cinq lignes de poids 4+h. |
| Proposition 4 (X_k) | recalculé (k ≤ 4) ; preuve relue | Contrôle direct de X₁ à X₄ ; F_{k,0} = X_k (k ≤ 7). |
| Proposition 5 (a) | **à corriger** ; (b), (c) relus | Lois de Dirac en a1, a2, a5, a6 : support hors de {a3, a4}, cinq lignes constantes, ρ ≠ 1. Recalcul : effacer la position 5 laisse 5 mots, les autres 6. |
| Proposition 6 | redémontré par moi | Borne de réunion 2C²/m, sans équivariance de Sel. |
| Théorème 7 (63) | redémontré par moi | Lignes 4 et 5 : trois types actifs ; excès 3,5·w_max < W_P/18. |
| Théorème 8 | recalculé | Cas (iv) : 18 couples, mon énumération par compositions ; matrices (i) à (iii) contrôlées pour a < 40, b < 60. |
| Th. 9, étape 1 (KKL) | vérifié sur la source | O'Donnell p. 267 : f non constante, 𝐈 = I/Var ≥ 1 ⇒ MaxInf ≥ 9𝐈⁻²9^{−𝐈} ; la preuve écrite traite le cas sans biais, le nôtre. Poincaré p. 52, définition 2.13 p. 46 (probabilité de pivot, sans facteur). |
| Th. 9, variante Friedgut | vérifié sur la source ; redémontré | Théorème 9.28 p. 268 et proposition 3.2 p. 69 ; l'argument de Parseval (1 ≤ 3/4) est juste. |
| Th. 9, étape 2 | vérifié sur la source | Corollaire 3.8 p. 20, constantes N(λ, δ), γ, τ. Plus simple : le lemme 3.6 (p. 18) avec Ω = μ_{1/2}, raisonnable par la proposition 3.7, suffit et évite la dépendance uniforme en λ, que BM tirent d'une « inspection plus fine » de leur preuve. |
| Th. 9, étape 3 | redémontré ; preuve de BM vérifiée | Preuve de la proposition 4.5 (p. 22 et 23) : seules la borne γ·arité, la borne du nombre de coordonnées au seuil et le corollaire 3.8 servent. L'énoncé de 4.5 porte sur PTF_k : seule sa preuve se transporte, comme le dit la critique. Ordre : K → δ₀(K) → N, γ, τ (λ = 1/4, δ₀) → N', τ', C. |
| Th. 9, étape 4 | vérifié sur la source (énoncé) | Théorème 3.4 p. 16 et conjecture 1 p. 69. Sa preuve (annexe E) n'est pas relue. |
| Constante δ₀ | recalculé | 1,254444·10⁻³ pour 97/32 : « ≥ 1,3·10⁻³ » est faux. |
| Variante de Shapley | lacune confirmée | Voir point d. |
| C2 forte (97/32) | **réfutée** | F₆,₁, arité 9, I = 393/128 ; voir point a. |
| Tableaux, arité 7 | mesuré | Verdicts UNSAT sans certificat. |
| Point 4 (BLP+AIP) | vérifié sur la source ; prémisse mesurée | BGWŽ théorème 4 p. 9 exact ; l'absence de (8, 9) n'est pas certifiée. |

## Objections et expériences

**a) Contre-exemple de GPT. Confirmé.**
- *Preuve relue pour tout k ≥ 1 et redémontrée.* Pliage : (u, v) ↦ (3−u, k−v) échange [v ≥ 2] et [v ≤ 1]. Une ligne de type u = 2 vaut 1, donc le premier bloc est (a, a, a) ou (a3, a3, a4) (décompte de la proposition 4, refait par trois programmes). Avec c_i colonnes a_i dans le second bloc, j'ai refait les sept cas : a1 donne c₂ = 1, c₃ = c₄ = 0, puis la ligne 4 n'a qu'un zéro au plus ; a2 de même avec la ligne 4 ; a3, a4 et (a3, a3, a4) forcent c₁, c₂ ≥ 1 contre la ligne 4 de type u = 0 ; a5 force c₁, c₂ ≥ 1 contre la ligne 4 ; a6 contre la ligne 5. L'argument n'utilise pas la valeur de k.
- *Influences.* Bit du premier bloc : 1 − (k+1)/2^{k+1} ; bit du second : (k−1)/2^{k+1} ; total 3 + (k² − 4k − 3)/2^{k+1}, maximal en k = 6 et 7 : 393/128 ≈ 3,0703 > 97/32 ≈ 3,0313. À l'arité 8, F₅,₁ égale 97/32 : aucun désaccord avec les mesures des arités 5 à 8.
- *Recalcul indépendant* (`audit.py`, code propre à l'audit) : rencontre au milieu par ensembles de bits sur **toutes** les matrices 5 × n, sans passer par les poids de blocs : F_{k,1} est une symétrie pour k = 1 à 10 (arités 4 à 13), influences exactes égales à la formule. Par les poids de blocs : aucune matrice violante pour k ≤ 22. Cela rejoint l'énumération directe de la direction (0 matrice violante, 393/128).
- *Rayons 2 ≤ t ≤ k−2.* La matrice de la critique (a3, a3, a4 | a1, a2, t·a5, (k−t−2)·a3) donne u = (0, 3, 3, 0, 1), v = (t, k−t−1, k−t−1, 2, t+2) : redémontré à la main et contrôlé pour k ≤ 40. La variante centrale, d'influence divergente, n'est donc pas une symétrie dès k = 5.
- *Mesure ajoutée (exhaustive dans une classe, un seul programme).* Parmi toutes les symétries fonctions des poids de deux blocs, le maximum de I vaut 97/32 aux arités 7 et 8, **393/128 aux arités 9 et 10** (tous les découpages possibles), 1565/512 pour les blocs (3, 8). F_{k,1} est donc optimale parmi les symétries à deux blocs d'arité 9 et 10. L'optimalité parmi toutes les symétries d'arité 9 reste inconnue.
- *Conséquences.* C2 doit être reformulée en « il existe une borne finie K », sans valeur ; tout K valable vérifie K ≥ 393/128 (fictives ajoutées). L'énoncé principal (théorème 9) est intact. Doivent changer : la question-réponse D l. 11, D l. 181 (« sous le maximum 97/32 »), D l. 183, la « forme forte » D l. 209, l'appui D l. 213 (les X_k ne sont plus maximiseurs dès l'arité 9).

**b) Théorème 9. Valide.** Chaque maillon est dans le tableau. Trois remarques. (1) δ₀ = 9K⁻²9⁻ᴷ = 1,2544·10⁻³ pour K = 97/32 (la formalisation l'avait relevé) ; 1,1222·10⁻³ pour K = 393/128. (2) L'étape 1 est ponctuelle : MaxInf[f] ≥ 9I⁻²9⁻ᴵ pour toute symétrie, sans C2 (écart 2 de la formalisation, juste). (3) BM est une prépublication (v2 du 29 octobre 2026) ; les preuves du lemme 3.6 (annexe A) et du théorème 3.4 (annexe E) ne sont relues par aucun intervenant du cycle. La validité du théorème 9 est relative à ces deux énoncés.

**c) Proposition 5 (a). Objection confirmée** (critique, formalisation, écart 7). La correction juste : « une des lignes 1 à 4 varie ⇔ le support contient deux préfixes de longueur 4 distincts ⇔ |supp q| ≥ 2 et supp q ≠ {a3, a4} ». Les deux formulations proposées sont équivalentes : seuls a3 et a4 partagent leur préfixe 0110 (recalculé). La conclusion utile (ρ = 1 pour les lois s(q), Mossel inapplicable) est intacte.

**d) Variante de Shapley. Lacune confirmée**, et elle porte sur les symétries non croissantes, unates comprises. Le lemme 2 minore μ_p(f) par 1/5 pour p ∈ [4/9, 1/2] ; par le pliage, la majoration μ_p(f) ≤ 4/5 en ces mêmes p équivaut à μ_{1−p}(f) ≥ 1/5, avec 1−p ∈ [1/2, 5/9], hors du lemme. Le lemme ne s'étend pas : la loi s(q) qui donne cinq lignes de biais q est unique (déterminant −1) et a une masse 1−2q < 0 pour q > 1/2. Pour une symétrie croissante, μ_p ≤ μ_{1/2} = 1/2 ferme la lacune. Mesure : à l'arité 5, cinq symétries non croissantes ont μ_p > 1/2 pour un p < 1/2, et μ_p atteint 0,52 sur [4/9, 1/2] ; la borne 4/5 n'est pas mise en défaut aux arités ≤ 5, mais l'argument par la monotonie y échoue déjà. La fermeture pour les symétries croissantes n'aide pas le cas nº 16, dont les symétries ne sont pas toutes croissantes, ni même unates. Les deux autres trous (KKL p-biaisé non relu ; même coordonnée sur un ensemble de p de mesure positive) restent. Le 36K est valable mais lâche (18K suffit, écart 11).

**e) Corrections de portée.**
- *Témoin d'arité 8 (D l. 179).* Recalculé : sens des coordonnées +++++−−−, influences (1, 19, 19, 19, 19, 17, 17, 17)/64, symétrie confirmée. Il est unate, pas croissant. L'expérience le disait déjà (« unate oui ») ; seule D l. 179 se trompe.
- *Intervalle de Shapley (D l. 179).* Recalculé : M(4,5) 0,4802, M(5,6) 0,4251, M(6,7) 0,3850. L'intervalle est 0,26 à 0,48.
- *D l. 181.* Le rapport de B (`TEAM_B/CYC-0082.md`, l. 84) et son relevé (`CYC-0082-b.txt`, l. 329) donnent L(6,5) construite par formule, sans table SAT d'arité 11 ni comparaison. Pour l'arité 9, j'ai vérifié que le témoin de fixation SAT de B est Maj₉ après inversion des bits 6, 7, 8, donc L(6,3) ; à l'arité 7, inversion des bits 1, 2, 7, donc L(4,3). La table (6, 7) de B n'est pas recalculée par moi. Il faut écrire : « identifiés à M(6,3) (arité 9, comparaison de tables), construit par formule à l'arité 11, M(6,7) à l'arité 13 ».
- *BLP+AIP (D l. 191).* L'énoncé recopié est exact (BGWŽ, théorème 4, p. 9 : pour tout L, un polymorphisme bloc-symétrique d'arité 2L+1 à blocs L et L+1). L'absence pour L = 8 suffit. Mais elle repose sur deux procédures non certifiées qui partagent l'encodage : statut « conditionnel à une mesure ». AHM, annexe A.1, donnerait la même conclusion ; non lu.
- *Point d'appui (D l. 245).* Le témoin de fixation de B à l'arité 5 a le sens xx++x, influences (7, 7, 1, 1, 7)/8 : c'est X₂ à permutation près, non unate. Maj₅ demande aussi 3 entrées (relevé de B, l. 39). Les majorités signées *réalisent* la croissance 3, 3, 4, 4, 5 (avec des fictives aux arités paires), sans l'épuiser. Leur finitude ne dit rien de la taille fixante au-delà de l'arité 13. « Le blocage se ramène à C2 » ne vaut que pour la méthode par l'influence uniforme, pas pour le critère d'AHM.
- *D l. 244.* L'objection est juste. Une famille d'influence totale non bornée réfuterait C2 et la voie par KKL, mais pas la sélection par l'influence uniforme : (H1) avec δ commun, une influence totale o(arité) et un nombre borné de coordonnées au seuil s = min(δ, τ) suffiraient séparément (même preuve de la proposition 4.5). La majorité montre que o(arité) seule ne donne pas (H1). Reformuler : « réfuterait la voie par KKL seulement ; la sélection par (H1), (H2), (H3) séparées et la variante sous Φ resteraient possibles ».

**f) Écarts de la formalisation.**
- *KKL et BGWŽ absents du dossier de sources.* Confirmé : le rapport du bibliothécaire cite O'Donnell « de mémoire » et ne cite pas BGWŽ. Je les ai lus (voir « Prémisses externes »). Il faut un addendum au dossier de sources et des lignes de bibliographie.
- *Convention démontré/mesuré.* Confirmé. Règle proposée, conforme à QUALITY_GATES (« une expérience finie peut prouver un fait fini si l'exhaustivité est établie ») : (i) énumération exhaustive par un programme du cycle, reproduite par un second programme indépendant ⇒ fait fini démontré ; (ii) énumération exhaustive par un seul programme ⇒ mesure exhaustive, à reproduire ; (iii) verdict UNSAT sans preuve vérifiée ⇒ mesure. Effets : théorème 8 (iv) (démonstrateur, critique, formalisation, audit) et décomptes des arités 3 à 5 (démonstrateur, critique, audit) passent en (i) ; fonctions du poids aux arités 9 à 29 en (ii) ; arité 7 « exacte » (D l. 212) et blocs (8, 9) en (iii).
- *Seule μ_{1/2} traitée.* Confirmé ; l'énoncé principal doit le dire dans son titre. R3 (lois biaisées et Shapley) n'est rempli qu'aux arités 5 et 6.
- *Niveau 4.* D'accord : pas de cible figée, et la formalisation de KKL demanderait Walsh, Bonami et KKL dans Mathlib. Une cible « jusqu'à R2A », avec KKL et le corollaire 3.8 en hypothèses, serait un autre cycle.
- *Écarts 8 à 15.* Justes et mineurs (proposition 6 sans « impaires » ; notation M(a,b)(0,0) ; M(0,1) est la projection ; formules de X_k vraies pour k = 1 ; Sym₀ vide).

**g) Verdicts SAT sans certificat.** Comptés comme mesures : minimum de l'influence maximale (10/32) et maximum de l'influence totale (97/32) à l'arité 7 ; absence de blocs (t, t+1) pour 8 ≤ t ≤ 30 ; fonctions du poids de 31 à 59 ; symétries cycliques à l'arité 11. Aucun énoncé démontré du brouillon n'en dépend, sauf le point 4 (BLP+AIP), à requalifier.

**Objections de La Faucheuse.** Point 1 (distinguer « dépasser 97/32 » de « réfuter toute constante ») : juste, et c'est ce qui est arrivé. Point 2 (variance au même p) : juste, voir d.

## Prémisses externes

Lues par moi sur le texte extrait des PDF d'arXiv (PDFKit). Les formules sont parfois brouillées par l'extraction.

- **[BM]** D. Banakh, K. Michno, arXiv 2604.22742 v2 : définition de l'influence p. 9 (E[(f(x) − f(x⊕i))²], probabilité de pivot pour f booléenne) ; loi de Shapley et proposition 2.3 p. 10 ; condition 2-à-1 aléatoire et théorème 3.4 p. 16 ; lois raisonnables p. 17 ; lemme 3.6 p. 18 ; corollaire 3.8 p. 20 ; propositions 4.3, 4.4 p. 21–22 ; proposition 4.5 et sa preuve p. 22–23 ; conjecture 1 p. 69. **Non lus** : preuve du lemme 3.6 (annexe A), preuve du théorème 3.4 (annexe E). Lemme 5.15 (p. 33) : la valeur absolue signalée par la critique n'est pas lisible dans l'extraction ; non vérifié.
- **[OD]** R. O'Donnell, *Analysis of Boolean Functions*, arXiv 2105.10386 : définition 2.13 p. 46 ; Poincaré p. 52 ; proposition 3.2 p. 69 ; « KKL Edge-Isoperimetric Theorem » p. 267 (preuve du cas sans biais p. 267–268) ; théorème 9.28 p. 268 ; « Friedgut's Junta Theorem » p. 269. Lus.
- **[BGWŽ]** J. Brakensiek, V. Guruswami, M. Wrochna, S. Živný, arXiv 1907.04383 v3 : théorème 4, p. 9. Lu (énoncé seulement).
- **[AHM]** Austrin, Håstad et Martinsson, arXiv 2511.21450 : identification du fiPCSP (§2), annexe A.1, tableau 19. **Non lus** par moi.
- **[BGS23]**, **[BKM21]** (conjecture Rich 2-to-1), Barto, Bulín, Krokhin et Opršal (BBKO), formule de Russo–Margulis, invariance de Mossel : **non lus**.

## Ce que le carnet savait déjà

Requêtes lancées le 2 décembre 2026 depuis la racine du projet :

| Requête | Ce qu'elle a rendu |
|---|---|
| `memoire.py mots --origine laboratoire "influence totale bornée symétries"` | Aucune fiche avec tous les mots. Les plus proches : la fiche de blocage du point d'appui, l'état de l'art des promesses, des fiches sans rapport. |
| `memoire.py sens "Une influence totale bornée force-t-elle une coordonnée influente ?"` | Familles 357 et 127. |
| `memoire.py sens "Une famille de polymorphismes peut-elle avoir une influence totale non bornée ?"` | Les mêmes familles 357 et 127. |
| `memoire.py sens "dureté d'un problème à promesse sous la conjecture Rich 2-to-1 par la préservation de l'influence"` | La fiche du cycle 78, la magnification, la fiche pequalnp, puis des familles de la veille. |
| `memoire.py mots "KKL"`, `mots "Friedgut"`, `mots "Banakh"` | Rien pour KKL et Friedgut ; l'état de l'art des promesses pour Banakh. |

Fiches lues en entier : `fiches/2026-11-29-blocage-point-d-appui-qui-grandit.md`, `fiches/2026-11-29-problemes-a-promesse-booleens-etat-de-l-art.md`, `fiches/openai-math-127/README.md`, `fiches/openai-math-357/README.md`.

Ce que le carnet savait : le blocage (tailles fixantes 3, 3, 4, 4, 5, mesurées par solveurs, non auditées) ; l'existence de Banakh et Michno et de la dichotomie unate annoncée ; l'identité spectrale I = Σ|S| f̂(S)² (famille 357) ; et, par la famille 127, I(sgn p) ≤ 8d√n pour un seuil polynomial de degré d. Ce dernier point se relie au cycle : si toutes les symétries étaient des seuils de degré borné, leur influence totale serait O(√n), ce qui donne (H2) mais ni (H1) ni (H3). Le carnet ne contenait ni KKL, ni Friedgut, ni la famille F_{k,1}.

## Énoncés pour le registre

1. **Théorème 9.** « S'il existe K tel que toute symétrie pliée et idempotente f de (A, OU₅) vérifie I^{(1/2)}[f] ≤ K, alors leur minion vérifie la condition 2-à-1 aléatoire de BM, et PCSP(𝔸, 𝔹) est NP-difficile sous la conjecture Rich 2-to-1. » **Démontré, niveau 3**, sous les prémisses OD p. 267 (ou théorème 9.28), BM lemme 3.6 ou corollaire 3.8, BM théorème 3.4. Dépend des faits 0.1 et 0.2 et de l'énoncé 2. Le nom fiPCSP(A, OU₅) dépend d'AHM §2, non relu.
2. « Toute symétrie vérifie MaxInf[f] ≥ 9·I[f]⁻²·9^{−I[f]} (loi uniforme). » **Démontré** (OD p. 267, pliage, Poincaré).
3. « Pour tout k ≥ 1, F_{k,1} est une symétrie d'arité k+3, d'influence totale uniforme 3 + (k² − 4k − 3)/2^{k+1}. » **Démontré** (preuve de la critique, redémontrée par l'audit ; contrôle direct k ≤ 10).
4. « La forme forte de C2 (K = 97/32) est fausse : F₆,₁ (arité 9) a I = 393/128. » **Réfuté.** Dépend de 3.
5. « À toute arité n ≥ 9, le maximum de I^{(1/2)} sur les symétries est au moins 393/128 ; tout K de C2 vérifie K ≥ 393/128. » **Démontré** (3 et fait 0.2).
6. « Parmi les symétries fonctions des poids de deux blocs, le maximum de I^{(1/2)} vaut 393/128 aux arités 9 et 10. » **Mesuré** (énumération exhaustive dans la classe, un seul programme, `audit.py`).
7. « Pour 2 ≤ t ≤ k−2, F_{k,t} n'est pas une symétrie. » **Démontré** (matrice explicite).
8. **C2** : « il existe K tel que I^{(1/2)}[f] ≤ K pour toute symétrie ». **Conjecture**, avec K ≥ 393/128.
9. Lemmes 1 et 2, proposition 3, proposition 4, proposition 5 (corrigée), proposition 6, théorèmes 7 et 8 : **démontrés, niveau 3** après correction de 5 (a).
10. « BLP+AIP ne résout pas fiPCSP(A, OU₅). » **Conditionnel à une mesure** (absence de symétrie bloc-symétrique (8, 9) sans certificat), plus BGWŽ théorème 4.
11. « À l'arité 7 : plus petite influence maximale 10/32, plus grande influence totale 97/32. » **Mesuré** (UNSAT non certifiés ; les témoins sont des faits vérifiés).
12. « Sous Φ, une borne de I^Φ suffirait. » **Piste** ; lacune démontrée pour les symétries non croissantes (point d).

## Limites

- L'auditeur appartient à la même famille de modèles que les auteurs. La critique de GPT est la seule relecture `autre-famille`.
- Sources lues par extraction de texte, non par lecture visuelle des pages. Annexes A et E de BM, AHM, BGS23, BKM21 non lus.
- Je n'ai relancé ni le programme du démonstrateur ni les solveurs. Mes recalculs sont dans un programme unique de l'audit (`audit.py`, 20 s), testé sur Maj₇, Maj₉ et X₁ à X₄. La mesure à deux blocs n'est pas reproduite par un second programme.
- Aucune recherche d'une famille d'influence totale non bornée au-delà des fonctions à deux blocs.

## Travaux cités

- D. Banakh, K. Michno (2026), « Boolean PCSPs through the lens of Fourier Analysis », arXiv:2604.22742 (v2).
- R. O'Donnell (2014), *Analysis of Boolean Functions*, Cambridge University Press ; édition arXiv 2021, arXiv:2105.10386.
- J. Brakensiek, V. Guruswami, M. Wrochna, S. Živný (2020), « The Power of the Combined Basic Linear Programming and Affine Relaxation for Promise Constraint Satisfaction Problems », SIAM J. Comput., DOI 10.1137/20M1312745 ; arXiv:1907.04383.
- P. Austrin, J. Håstad, B. Martinsson (2025), « On the Usefulness of Promises », SODA 2026, arXiv:2511.21450.
- J. Brakensiek, V. Guruswami, S. Sandeep (2023), « Conditional Dichotomy of Boolean Ordered Promise CSPs », TheoretiCS (version ICALP 2021).
- M. Braverman, S. Khot, D. Minzer (2021), « On Rich 2-to-1 Games », ITCS 2021.
- J. Kahn, G. Kalai, N. Linial (1988), « The influence of variables on Boolean functions », FOCS 1988.
- E. Friedgut (1998), « Boolean functions with low average sensitivity depend on few coordinates », Combinatorica 18.
- L. Barto, J. Bulín, A. Krokhin, J. Opršal (2021), « Algebraic approach to promise constraint satisfaction », J. ACM 68 (4), DOI 10.1145/3457606 ; seulement cité.
- E. Mossel (2010), « Gaussian bounds for noise correlation of functions », GAFA 19.

Contrôle `python3 -B memoire/verifier_bibliographie.py laboratoire/05_PROOFS/CRITICISM/CYC-0082-audit.md` : 14 citations repérées, toutes manquantes, car le registre `memoire/bibliographie.csv` est encore vide. C'est attendu ; le registre n'a pas été rempli.
