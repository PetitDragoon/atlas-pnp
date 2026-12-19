# Route 3-SAT · Dossier H · Concentration inverse, borne par moyenne et minrang au-delà de l’acyclique

Statut — Dossier de bibliothécaire (agent Claude Opus, contexte neuf), rendu le 8 décembre 2026 au lead de la route « Accélérer 3-SAT ». Carnet interrogé d’abord, puis web (pages de résumé et pages HTML seulement, aucun PDF ouvert, aucun téléchargement). Les déductions marquées `[déduit]` sont du bibliothécaire et ne sont pas relues. Rien ici n’a le statut d’un résultat de cycle.  
Relevé — 2026-12-08

## Questions et réponses

**La borne par moyenne sur des potentiels aléatoires est-elle juste, et est-elle publiée ?** L’argument est juste. Son principe, « la taille moyenne d’un ensemble sans cycle tiré au hasard est la somme des probabilités que chaque élément soit gardé », est celui de Caro–Wei et de ses versions orientées (Gruber, Akbari et coauteurs, Asgarli 2025). Sa forme exacte, avec des potentiels par coupes sur le cube et des paires étirées, n’a pas été trouvée publiée. Deux défauts réparables : des moitiés aléatoires équilibrées gagnent un facteur r/(r − 1) dans la variance (un facteur 2 dans l’exposant pour r = 2), et l’indépendance des ξ_t d’une position à l’autre détruit les corrélations de K.

**Peut-on faire dépendre la borne de log N et non de Q ?** Oui, au premier ordre, par le théorème de structure d’Arora, Rao et Vazirani (Arora 2009). Si la distance moyenne de K est au moins c·Q, il existe deux parties de K de taille β(c)·N à distance au moins γ(c)·Q/√ln N. Leur produit est un ensemble sans arc. D’où c_{K×K}(R) ≥ β²N² dès que R ≤ γQ/√ln N, sur tout corps, sans hypothèse d’équilibre `[déduit]`. Un exemple (le cube de dimension log₂ N recopié) montre que cette échelle est la bonne à constante près.

**Qu’est-ce qui reste à prouver ?** Une version « à toutes les échelles » : pour R = tQ au-delà de Q/√ln N, deux parties de mesures dont le produit vaut au moins N^{−κt²}, ou un potentiel qui étire une fraction N^{−κt²} des paires. Rien de publié trouvé sous cette forme. Les minorants du minrang qui dépassent l’acyclique (programmes linéaires d’entropie, comptage) s’appliquent en principe, mais aucun n’a été évalué sur un graphe défini par une distance.

## Ce que le carnet savait déjà

Requêtes tapées le 8 décembre 2026, depuis la racine du projet.

- `memoire.py mots "minrang acyclique codage d'index"` : la [fiche de codage d’index](../../../fiches/2026-12-07-resolution-codage-d-index-par-le-minrang.md) (Bar-Yossef 2011), la [fiche du cycle 89](../../../fiches/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation.md) et la [fiche de cadrage](../../../fiches/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant.md).
- `memoire.py mots "concentration potentiel lipschitz"` : seulement la famille de veille 139 (lois log-concaves), sans rapport direct.
- `mots_sens.py`, quatre questions :
  - « minorer le minrang d’un graphe orienté au-delà du plus grand sous-graphe acyclique » : les trois fiches ci-dessus, puis des familles de veille 128, 184, 170, 157, 106, 211 et la fiche Clique (négations), sans minorant nouveau du minrang ;
  - « fonction de concentration et anticoncentration sur une partie du cube de Hamming » : la section « Ce qui manque encore » du cycle 89 en tête, puis la fiche du recâblage des portes (test de densité sur la sphère), le détecteur unilatéral (boules et circuits), la fiche de fond 52 et des familles de veille 086, 119, 139 ; aucune n’énonce de concentration inverse ;
  - « nombre de mesures partagées dans le comptage par interpolation de 3-SAT » : le cycle 89, la fiche de cadrage, les fiches Kintali et Majdoddin, la fiche de fond 11 ;
  - « manuscrit OpenAI hypothèse du temps exponentiel fausse suites » : la résolution par déformation (29 novembre), la fiche O’Donnell, la fiche de fond 11 ; aucune suite nouvelle.
- Lus en entier : la fiche du cycle 89, la fiche de codage d’index, la section 7 de la [démonstration v2](../../05_PROOFS/DRAFTS/CYC-0089-v2.md) (théorèmes 16 à 19, proposition 18, obligation O1), plus la proposition 13 (plafond des ensembles indépendants par McDiarmid 1989) et le lemme 2. Lu aussi : le [dossier I](../route-3sat-2026-12-07/I-minrang-et-rigidite.md) de la veille. Lues par leurs « Questions et réponses » : les fiches d’O’Donnell 2026, de Kintali 2026 et de Majdoddin 2026.
- **Bilan.** Le carnet avait la borne acyclique (lemme 2), le potentiel H, le plafond des ensembles indépendants D·e^{−R²/Q}, le théorème 19 (même tirage de ξ que la borne par moyenne, mais exploité par la variance et Paley–Zygmund), et l’obligation O1, qui nomme l’ingrédient manquant « isopérimétrie inverse ». Il n’avait ni le théorème de structure d’Arora, Rao et Vazirani, ni la notion de diamètre observable, ni les minorants du codage d’index par programmation linéaire. Le dossier I cite Arora 2009 seulement dans la liste maîtresse, pas pour cet usage.

## Point 2 · Antériorité de la borne par moyenne, et recherche d’erreur

**L’argument, relu.** Pour (a, d) fixé avec m = dist(a, d), φ_ξ(d) − φ_ξ(a) = Σ_{t : a_t ≠ d_t} (1[d_t ∈ ξ_t] − 1[a_t ∈ ξ_t]). Pour a_t ≠ d_t, les deux appartenances sont indépendantes de probabilité ½ : l’écart vaut +1, 0, −1 avec probabilités ¼, ½, ¼. Chaque écart s’écrit B − B′ = B + (1 − B′) − 1, donc la somme suit Bin(2m, ½) − m. Les ξ_t sont indépendants, donc les écarts aussi. φ_ξ est entière et 1-lipschitzienne sur tout [r]^Q, donc le théorème 3 (et 16 iii) donne c_X(R) ≥ |S_{φ_ξ} ∩ X| pour chaque ξ ; un ξ atteint au moins la moyenne. La borne c_X(R) ≥ Σ_{(a,d)∈X} P[Bin(2m, ½) ≥ m + R] est juste, pour tout X (pas seulement K × K) et sur tout corps `[déduit, vérifié ligne à ligne]`. Les paires avec m < R contribuent zéro, comme il faut. Encadrement : P[Bin(2m, ½) ≥ m + R] ≤ e^{−R²/m} (Hoeffding) et ≥ e^{−R²/(m−R+1)}/(2√m) (théorème 4 b du cycle, Q remplacé par m).

**Aucune erreur trouvée. Trois remarques.**

1. *Moitiés équilibrées.* Avec des parties indépendantes, une position où a_t ≠ d_t a un écart de variance ½. Si ξ_t est une moitié uniforme de [r] (r pair, |ξ_t| = r/2), P[d_t ∈ ξ_t, a_t ∉ ξ_t] = r/(4(r − 1)), et la variance passe à r/(2(r − 1)). Pour r = 2, chaque position différente compte ±1 : la queue passe de e^{−R²/m} à e^{−R²/(2m)}, un facteur 2 dans l’exposant `[déduit]`. Pour X = [r]^Q × [r]^Q, la moyenne avec moitiés équilibrées redonne exactement D·ρ du théorème 3 (même loi que H), alors que la version à parties indépendantes est plus faible : elle donne e^{−R²/((1−1/r)Q)} au lieu de e^{−R²/Q} `[déduit]`. La moyenne sur ξ n’est pas le meilleur ξ.
2. *Indépendance entre positions.* C’est la vraie cause de la limite signalée. Exemple `[déduit]` : K = image de {1, 2}^q par répétition de chaque lettre Q/q fois (q = log₂ N). Des ξ_t indépendants comptent Q/2 positions différentes en moyenne et donnent e^{−Θ(t²Q)} avec t = R/Q. Des ξ constants sur chaque bloc répété retrouvent le cube de dimension q et donnent e^{−Θ(t² log N)}. Le potentiel doit suivre les corrélations de K.
3. *Ce qui est publié.* Le principe « espérance d’un ensemble sans cycle aléatoire = somme des probabilités de garder chaque élément » est la méthode de Caro et Wei pour les ensembles indépendants, et ses analogues orientés : borne de Gruber α⃗(D) ≥ Σ_v 1/(1 + d⁺_v), puis borne d’Akbari, Ghodrati, Jabalameli et Saghafian α⃗(D) ≥ Σ_v ρ_D(v) avec ρ_D(v) = 1/(1 + d⁺_v) + 1/(1 + d⁻_v) − 1/(1 + d_v), obtenue par un ordre aléatoire des sommets, et ses raffinements (Asgarli 2025) [lu : arXiv 2511.02819, version HTML, section 1 et énoncés]. Ces bornes tirent un ordre aléatoire des sommets ; la borne par moyenne tire un ordre aléatoire structuré (un potentiel par coupes) et garde les paires étirées. L’autre parent est la première étape d’Arora, Rao et Vazirani : projeter sur une direction aléatoire et garder les deux queues (Arora 2009) [résumé seulement : notice de Princeton, qui mentionne « projections » et « measure concentration » ; détail de mémoire]. Le potentiel φ_ξ est une combinaison de coupes, l’analogue pour la distance de Hamming (une métrique ℓ₁) de la projection gaussienne pour ℓ₂ [de mémoire]. En codage d’index, en complexité de communication (rang triangulaire, ensembles trompeurs) et en rigidité, je n’ai trouvé aucun énoncé de la forme « Σ_{paires} P[étirement ≥ R] ». **Énoncé publié le plus proche : la borne d’Akbari et coauteurs, citée et redémontrée par Asgarli 2025 (section 2)** [lu : énoncé ; preuve non relue].

## Point 3 · Anticoncentration et concentration inverse sur une partie du cube

La question : K ⊂ [r]^Q, |K| = N, loi uniforme, distance moyenne ≥ c·Q. Quelle est la plus grande distance possible entre deux parties de mesure μ ?

**Définitions.** Fonction de concentration d’un espace métrique mesuré de masse 1 : α(ε) = sup { μ(X \ A_ε) : μ(A) ≥ ½ }, avec A_ε le ε-voisinage ouvert ; forme équivalente : sup sur les F 1-lipschitziennes de μ(F ≥ médiane + ε). Famille de Lévy : α_n(ε) → 0 ; normale si α_n(ε) ≤ C·e^{−cnε²} [lu : Wikipédia anglais, « Concentration of measure », qui renvoie à Ledoux 2001 et Talagrand 1996]. Distance de séparation Sep(X ; κ₀, κ₁) = sup des d(A, B) sur les A, B de mesures ≥ κ₀, κ₁, et diamètre observable (Gromov 1999, chapitre 3½) [de mémoire]. Notre quantité c_{K×K}(R) majore |A|·|B| pour toute paire à distance ≥ R : c’est donc une borne inférieure de Sep qui nous sert.

**Majorations (concentration directe), pour la loi produit seulement.**
- Inégalité des différences bornées (McDiarmid 1989) et transport de Marton (Marton 1996) : sur [r]^Q uniforme, d(A, D) ≥ R entraîne μ(A)μ(D) ≤ e^{−R²/Q} [de mémoire ; c’est la proposition 13 du cycle, qui cite McDiarmid]. Talagrand 1995 et Talagrand 1996 : distance convexe dans les produits [de mémoire]. Bobkov 1999 (Bobkov et Götze) : une inégalité de transport T₁ équivaut à la concentration sous-gaussienne de toutes les fonctions lipschitziennes [de mémoire].
- Pour K quelconque, **aucune majoration de ce type n’existe** : un code de distance minimale ≥ R a Sep(1/N, 1/N) ≥ R et c_{K×K}(R) = N(N − 1)/2 (théorème 17). La question utile est donc la minoration.

**Minorations (concentration inverse) : le théorème de structure d’ARV.**
- Énoncé [lu : page HTML de démonstration au MIT, `pdos.csail.mit.edu/~petar/texinline/example.html`, qui le recopie ; formulation confirmée par le résumé arXiv de Rothvoss 2016 et la notice d’Arora 2011 ; l’article original n’est accessible qu’en PDF] : soient x₁, …, x_n des vecteurs unitaires de ℝ^d tels que tout angle ∠x_i x_j x_k soit au plus π/2 (c’est l’inégalité triangulaire pour les carrés des distances, métrique « ℓ₂² » ou de type négatif), et (1/C(n, 2))·Σ_{i<j} ‖x_i − x_j‖² ≥ ε > 0. Alors il existe S, T de tailles Ω(n) avec ‖x_i − x_j‖² ≥ Ω(1/√log n) pour tous i ∈ S, j ∈ T. Les constantes dépendent seulement de ε [de mémoire pour cette dépendance].
- Rothvoss 2016 [lu : résumé arXiv 1607.00854] : « deux grands ensembles de Θ(n) points à distance Θ(1/√log n) » au sens des carrés ℓ₂. L’échelle est atteinte par le cube [résumé seulement, d’après les extraits de recherche des notes d’Arora et de Lee ; de mémoire].
- Lee 2005 donne une version quantitativement optimale (tailles et constantes) [résumé seulement : extrait de recherche ; texte en PDF].
- Arora 2011 (Arora, Lee et Sachdeva) : reformulation équivalente en termes d’expansion de grandes parties dans des graphes géométriques [lu : résumé arXiv 1102.1456].
- Manurangsi 2018 (Manurangsi et Trevisan) : version où la séparation est Ω(1/√log m), m mesurant le « creux » de l’ensemble, et non le nombre de points [résumé seulement : extrait de recherche ; le résumé arXiv lu ne mentionne que « la structure des instances difficiles du lemme d’ARV »].
- Naor 2005 (Naor, Rabani et Sinclair) : relie l’algorithme d’ARV au diamètre observable ; minoration presque optimale du rapport entre diamètre observable et diamètre pour les espaces doublants qui se plongent quasi-symétriquement dans un espace de Hilbert [résumé seulement : notices de Hebrew University et de Princeton].

**Traduction pour notre modèle** `[déduit]`. On envoie x ∈ [r]^Q sur v_x = e(x)/√Q, où e(x) ∈ {0, 1}^{rQ} marque la lettre de chaque position. Alors ‖v_x‖ = 1 et ‖v_x − v_y‖² = 2·dist(x, y)/Q. Comme dist est une distance, l’inégalité triangulaire des carrés vaut. La condition d’étalement vaut avec ε = 2c. ARV donne S, T ⊂ K, |S|, |T| ≥ β(c)N, et dist(s, t) ≥ γ(c)·Q/√ln N pour s ∈ S, t ∈ T.

**Ce que ni le carnet ni la littérature lue ne donnent.** Une loi de compromis entre la séparation et la mesure, du type « deux parties de mesures ≥ N^{−κΔ²} à distance normalisée Δ », pour Δ entre 1/√log N et une constante. Aux deux bouts, elle est vraie : ARV pour Δ ≍ 1/√log N ; deux points diamétraux (mesure 1/N) pour Δ ≍ diamètre/Q. Le cube montre qu’on ne peut pas faire mieux que N^{−Θ(Δ²)}. Aucune « isopérimétrie inverse » ni « réciproque de Marton » de cette forme n’a été trouvée.

## Point 4 · Minorer le minrang au-delà du plus grand sous-graphe acyclique

| Minorant | Énoncé | Statut | S’applique à G_R ? |
|---|---|---|---|
| Indépendance, acyclique | α ≤ MAIS ≤ minrk sur tout corps ; MAIS minore tout code (Bar-Yossef 2011, théorème 3) | [lu dans le carnet : fiche Bar-Yossef] | Oui : c’est le lemme 2 et le théorème 3 du cycle. |
| Classes où minrk = optimum | trous impairs : minrk = n + 1 = MAIS + 1 (Bar-Yossef 2011, théorèmes 9 et 10) | [lu dans le carnet] | Gain additif seulement ; sert peut-être pour c(3, 2, 2). |
| Programmes linéaires d’entropie | le débit de diffusion β est minoré par des programmes linéaires sur des inégalités d’information (Shannon, polymatroïdes) ; écart linéaire en n avec la borne triviale sur certains graphes (Blasiak 2010) ; version longue Blasiak 2013 | Blasiak 2010 [lu : résumé arXiv 1004.1379, qui ne nomme pas MAIS] ; Blasiak 2013 [de mémoire] | En principe oui `[déduit]` : un code linéaire scalaire est un code, donc β ≤ minrk_{𝔽_q} ; sur ℚ, une matrice entière de rang k s’ajuste encore au graphe modulo p pour p grand, donc β ≤ minrk_{𝔽_p} ≤ minrk_ℚ. Mais le programme a 2^{|V|} variables : il faudrait le symétriser (le graphe sur [r]^Q × [r]^Q est invariant par permutation des positions et des lettres de chaque position ; les orbites de B′ sont les classes de dist(a, d)). Non fait, gain inconnu. |
| Dualité avec les codes à réparation locale | les codes localement réparables généralisés sont les duaux des codes d’index linéaires (Shanmugam 2014) | [lu : résumé arXiv 1402.3895, extrait de recherche] | Reformulation seulement `[déduit]` : |V| − minrk = plus grande dimension d’un espace de vecteurs où chaque coordonnée u est combinaison des coordonnées w avec dist(d_u, a_w) ≤ R − 1. Minorer c revient à majorer cette dimension. |
| Comptage, graphes aléatoires | minrk de G(n, p) ≥ Ω(√n) sur corps de taille constante (Haviv 2012) ; Θ(n/log n) (Golovnev 2018, Golovnev, Regev et Weinstein) | Haviv 2012 [lu : résumé arXiv 1107.0390] ; Golovnev 2018 [lu : version ar5iv, par l’outil de lecture, preuves non relues] | L’argument probabiliste ne s’applique pas à un graphe fixé. Leur lemme 3 est déterministe : une matrice de rang k à diagonale non nulle a au moins n²/(4k) coefficients non nuls. Pour G_R, cela donne c ≥ |V|/(4(1 + degré sortant moyen)), d’ordre au plus N `[déduit]` : faible, sauf quand R²/Q dépasse ln N. |
| Codes non linéaires | écarts non bornés entre minrk et l’optimum non linéaire (Lubetzky 2009) | [lu dans le carnet, via le dossier I] | Sens contraire : ce sont des majorations de β, pas des minorations de minrk. |
| Dimension d’orthogonalité, Kneser | bornes topologiques pour des graphes définis par une distance d’ensembles (dossier I de la route) | [résumé seulement, dossier I] | Graphes non orientés et corps réel ; G_R est orienté. Pas directement. |

Verdict : aucun minorant publié qui dépasse l’acyclique n’a été évalué sur un graphe défini par une distance de Hamming. Le seul candidat sérieux pour changer l’exposant est la famille des programmes linéaires d’entropie, symétrisée comme le programme de Delsarte pour les codes. C’est une question ouverte, pas une piste vérifiée.

## Point 5 · Suites publiques du manuscrit d’OpenAI

**Dans le carnet** (fiches relues, pas de recherche en ligne) :
- O’Donnell 2026 : réécriture par le permanent ; une seule minoration (sans correction de rang, le degré doit atteindre le nombre de points) ; ne minore pas le rang de la correction.
- Kintali 2026 : preuve complète de la décision en 2^{εn} ; ne dit rien d’une borne inférieure.
- Majdoddin 2026 : seuils de la contraction d’Anthropic et minoration de l’exposant pour la classe « réécrire et fusionner » ; ne traite pas les mesures de la voie par interpolation.
- Dias 2026 : une seule ligne de mesure, mineurs 2 × 2 ; plusieurs lignes déclarées ouvertes.

**En ligne** (requêtes sur le titre public et sur des termes génériques, 8 décembre 2026) : la recherche « The Exponential Time Hypothesis is False » OpenAI rend des prépublications de novembre 2026 déjà relevées dans le carnet (arXiv 2611.00994, 2611.01774, 2611.00517, et « ETH is dead, long live SH », arXiv 2611.02650), un titre non ouvert (arXiv 2611.02548, comptage des ensembles coupant les cycles), et une prépublication nouvelle pour le carnet : Goenka 2026, arXiv 2611.41330, 30 novembre 2026, sur des prouveurs de type sum-check pour #SAT creux [lu : résumé] ; elle reprend la machinerie de comptage des réfutations mais ne parle ni de mesures partagées ni de rang. Une seconde recherche (« interpolation measurements lower bound minrank ») ne rend rien de nouveau. **Aucun travail public trouvé ne borne le nombre de mesures partagées, ni ne propose des horaires qui ne peuplent qu’une partie des étiquettes.**

## Point 6 · Tentative de déduction pour c_{K×K}(R)/N²

Hypothèses : K ⊂ [r]^Q, |K| = N ≥ 3, distance moyenne entre deux mots distincts ≥ c·Q avec c > 0 constant ; t = R/Q.

**(D1) Régime t ≤ γ(c)/√ln N : c_{K×K}(R) ≥ β(c)²·N², sur tout corps** `[déduit d’ARV cité]`. Avec S, T du point 3, si R ≤ γQ/√ln N, chaque (a, d) ∈ S × T a dist(a, d) ≥ R, donc S × T ⊂ X ∩ B′ ; et pour u, w ∈ S × T, dist(d_u, a_w) ≥ R : aucun arc. S × T est indépendant, et le lemme 2 donne rang(I − M) ≥ |S||T|. Conséquences :
- Sous l’équilibre (r ≥ 3), la proposition 18 (v) donne déjà une distance moyenne ≥ Q(1 − 2/r) : (D1) s’applique avec c = 1 − 2/r. Il améliore le théorème 19 à la fois sur la constante (β² au lieu de (1 − 2/r)/(16Q)) et sur la plage (Q/√ln N au lieu de √Q ; comme ln N ≤ Q ln r, la nouvelle plage contient l’ancienne à constante près, et elle est bien plus large quand N ≪ r^Q).
- (D1) n’utilise ni l’équilibre, ni la structure produit, ni les ensembles acycliques : un ensemble indépendant suffit à cette échelle.
- La borne par moyenne donne ici seulement e^{−Θ(t²Q)} = e^{−Θ(Q/ln N)}, minuscule quand Q ≫ log N. ARV lève donc la limite signalée au premier ordre.

**(D2) Cette échelle est la bonne** `[déduit]`. Pour K = cube {1, 2}^q recopié (q = log₂ N, chaque lettre répétée Q/q fois), c_{K×K}(R) = c(2, q, R′) avec R′ = ⌊(R − 1)q/Q⌋ + 1 ≈ tq. Le théorème 11 (iii) du cycle donne, sur ℚ, c_{K×K}(R)/N² ≤ 2·e^{−R′²/(2q)} ≈ 2·e^{−t²·log₂ N/2}, et le théorème 3 donne une minoration en e^{−t²·log₂ N}/poly. Donc c_{K×K}/N² = e^{−Θ(t² log N)} dans cet exemple : elle tend vers 0 dès que t ≫ 1/√log N. Distance moyenne Q/2 : l’exemple satisfait les hypothèses.

**(D3) Petit argument pour les grandes distances** `[déduit, élémentaire]`. Un sous-code K′ ⊂ K de distance minimale ≥ R donne c_X ≥ c_{K′×K′} = |K′|(|K′| − 1)/2 (sous-matrice principale, puis théorème 17). Un choix glouton donne |K′| ≥ N/M_R, où M_R est le plus grand nombre de mots de K dans une boule de rayon R − 1. Pour le cube recopié, cela donne N^{2(1 − h(t))}/2 (h entropie binaire) : plus faible que N^{2 − Θ(t²)} à t petit, mais valable jusqu’à t proche de ½.

**Conjecture qui fermerait la question, et première étape à prouver.** Pour γ/√ln N ≤ t ≤ t₀(c) : c_{K×K}(tQ)/N² ≥ N^{−κ(c)t²}/poly(Q). Il suffirait d’un « ARV à toutes les échelles » pour les métriques de Hamming : deux parties S, T ⊂ K avec |S||T| ≥ N^{2 − κΔ²} et dist(S, T) ≥ ΔQ. Ou, plus faible et suffisant pour un ensemble acyclique : une fonction 1-lipschitzienne φ sur K avec P_{a,d}[φ(d) − φ(a) ≥ tQ] ≥ N^{−κt²}. **Première étape manquante :** l’argument d’ARV projette sur une direction gaussienne, ce qui donne une fonction lipschitzienne pour √dist (échelle ℓ₂) et non pour dist ; le cœur d’ARV (l’argument d’appariement et de chaînage) rattrape cet écart en perdant exactement √log N. Il faut savoir si ce rattrapage se fait à séparation Δ plus grande avec une perte N^{−O(Δ²)} sur la mesure. Une piste simple échoue `[déduit]` : sous-échantillonner O(log N/ε²) positions pour préserver toutes les distances coûte, par la borne d’union sur N² paires, un facteur N^{−Ω(1/c)} qui ne s’annule pas quand t → 0.

Lecture de l’obligation O1 : sa forme « e^{−κR²/Q} » est la mauvaise normalisation dès que N ≪ r^Q ; la bonne cible est e^{−κ(R/Q)²·ln N}, qui coïncide avec la précédente pour K = [r]^Q (ln N = Q ln r) à la constante ln r près `[déduit]`.

## Non vérifié

- L’énoncé d’ARV vient d’une page HTML de démonstration et de résumés ; l’article original (Arora 2009) et la version optimale de Lee 2005 ne sont accessibles qu’en PDF. La dépendance des constantes β, γ dans la seule constante d’étalement est de mémoire.
- La version « creuse » de Manurangsi 2018 n’est connue que par un extrait de recherche.
- Les énoncés de Marton 1996, Talagrand 1995, Talagrand 1996, Bobkov 1999, Ledoux 2001, Gromov 1999, Caro 1979, Wei 1981 sont de mémoire.
- Le lemme 3 de Golovnev 2018 (n²/(4k) coefficients non nuls) a été lu par l’outil de lecture, preuve non relue.
- Toutes les marques `[déduit]` : réduction de β à minrk sur ℚ, traduction d’ARV, (D1), (D2), (D3), remarques sur les moitiés équilibrées, conjecture. Aucune n’a été relue par un tiers.
- La borne d’Akbari et coauteurs est connue par Asgarli 2025 ; l’article original (année non relevée) n’a pas été ouvert.

## Sources

- Arora 2009 — S. Arora, S. Rao, U. Vazirani, « Expander flows, geometric embeddings and graph partitioning », Journal of the ACM 56 (2), article 5 (DOI relevé sur la notice, absent de la ligne BIB-00305) [résumé seulement : notice Princeton ; énoncé du théorème de structure lu sur une page HTML de démonstration].
- Lee 2005 — J. R. Lee, « On distance scales, embeddings, and efficient relaxations of the cut cone », SODA 2005 [résumé seulement : extrait de recherche ; PDF non ouvert].
- Arora 2011 — S. Arora, J. Lee, S. Sachdeva, « A reformulation of the Arora–Rao–Vazirani structure theorem », arXiv:1102.1456 [lu : résumé].
- Rothvoss 2016 — T. Rothvoss, « Lecture notes on the ARV algorithm for sparsest cut », arXiv:1607.00854 [lu : résumé].
- Manurangsi 2018 — P. Manurangsi, L. Trevisan, « Mildly exponential time approximation algorithms for vertex cover, uniform sparsest cut and related problems », arXiv:1807.09898, APPROX 2018 [lu : résumé ; version « creuse » : extrait de recherche].
- Naor 2005 — A. Naor, Y. Rabani, A. Sinclair, « Quasisymmetric embeddings, the observable diameter, and expansion properties of graphs », J. Funct. Anal. 227 (2), 273–303, doi:10.1016/j.jfa.2005.04.003 [résumé seulement].
- Ledoux 2001 — M. Ledoux, « The Concentration of Measure Phenomenon », AMS [de mémoire ; cité par Wikipédia, lu].
- Gromov 1999 — M. Gromov, « Metric Structures for Riemannian and Non-Riemannian Spaces », Birkhäuser, chapitre 3½ [de mémoire].
- Talagrand 1995 — « Concentration of measure and isoperimetric inequalities in product spaces » [de mémoire].
- Talagrand 1996 — « A new look at independence », Ann. Probab. 24 (1) [de mémoire ; référence relevée sur Wikipédia].
- Marton 1996 — « Bounding d̄-distance by informational divergence », Ann. Probab. 24 (2) [de mémoire].
- Bobkov 1999 — S. Bobkov, F. Götze, « Exponential integrability and transportation cost related to logarithmic Sobolev inequalities », J. Funct. Anal. 163 [de mémoire].
- McDiarmid 1989 — inégalité des différences bornées [de mémoire ; cité par le cycle 89].
- Asgarli 2025 — S. Asgarli, Falkenhagen, Hoshi, « Improved lower bounds for the maximum order of an induced acyclic subgraph », arXiv:2511.02819 [lu : version HTML, énoncés des bornes de Gruber, d’Akbari et coauteurs, théorème 2.2].
- Caro 1979, Wei 1981 — borne Σ 1/(1 + d(v)) des ensembles indépendants [de mémoire ; attribution lue dans Asgarli 2025].
- Bar-Yossef 2011 — « Index coding with side information » [lu dans le carnet : fiche dédiée].
- Blasiak 2010 — A. Blasiak, R. Kleinberg, E. Lubetzky, « Index coding via linear programming », arXiv:1004.1379 [lu : résumé].
- Blasiak 2013 — « Broadcasting with side information: bounding and approximating the broadcast rate » [de mémoire].
- Shanmugam 2014 — K. Shanmugam, A. G. Dimakis, « Bounding multiple unicasts through index coding and locally repairable codes », ISIT 2014, arXiv:1402.3895 [résumé seulement : extrait de recherche de la page arXiv].
- Haviv 2012 — I. Haviv, M. Langberg, « On linear index coding for random graphs », ISIT 2012, arXiv:1107.0390 [lu : résumé].
- Golovnev 2018 — A. Golovnev, O. Regev, O. Weinstein, « The minrank of random graphs », arXiv:1607.04842 [lu : version ar5iv, par l’outil de lecture].
- Lubetzky 2009 — « Nonlinear index coding outperforming the linear optimum » [lu dans le carnet, via le dossier I].
- O’Donnell 2026, Kintali 2026, Majdoddin 2026, Dias 2026 — [lus dans le carnet : fiches et dossier I].
- OpenAI 2026 — manuscrit « The Exponential Time Hypothesis is False » [titre seulement ici].
- Goenka 2026 — V. Goenka, M. P. Jhanwar, « Subexponential-Time Provers for Sparse #SAT », arXiv:2611.41330 [lu : résumé].
- Wikipédia anglais, « Concentration of measure » [lu : définitions].
