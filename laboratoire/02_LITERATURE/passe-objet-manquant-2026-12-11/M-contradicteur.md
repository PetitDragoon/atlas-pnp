# Passe ciblée sur l'objet manquant · M, le contradicteur des explorations G-B et G-C

Statut — Remise de l'agent M (contradicteur, Claude Opus, contexte neuf), 11 décembre 2026. Je n'ai écrit aucun des textes relus. Lus en entier : [GB-exploration.md](GB-exploration.md), [GC-sans-carnet.md](GC-sans-carnet.md), [L-contre-les-trois-lois.md](L-contre-les-trois-lois.md), les notes de la direction, et les scripts de G-B. Pas de recherche web. Six contrôles par script sur de petits cas. Ce qui n'est ni démontré ici ni lu dans les rapports est marqué `[de mémoire]` ou `[Inférence]`. Rien n'est inscrit au registre, aucun rapport n'a été modifié.  
Relevé — 2026-12-11  
Mots-clés — contradicteur, semi-anneau, idempotence, quotient de ℕ, semi-anneau à seuil, chaîne, treillis distributif, Birkhoff, Stone, Lubell, Reed–Muller idempotent, tropical, Viterbi, simplification, polytope de Newton, complexité d'extension, flot sur un circuit, représentant canonique, cône tangent, sensibilité, circuits réversibles, relativisation, algébrisation, preuves naturelles  
Concepts — barriere, meta, verification, modele

## Questions et réponses

**Les preuves de G-B et de G-C tiennent-elles ?** Presque toutes, mais plusieurs sont courtes et déjà connues pour l'essentiel. Quatre points sont faux tels qu'écrits.
- L'équivalence « NP ⊄ NC¹ si et seulement si… » de K-N2 : elle vaut pour P/poly, et je démontre ici la direction des circuits que G-B laissait de mémoire.
- La partie « donc » de la proposition 1(e) de G-C : la lecture K-N elle-même la contredit.
- L'égalité « sensibilité du langage = intersection des sensibilités des témoins » du lemme 5.4 : seule l'inclusion est vraie.
- La conjecture 2.4 : je la réfute dans le semi-anneau tropical tronqué.

**Les deux rapports ont-ils trouvé la même chose ?** Oui, pour l'essentiel. La somme sur le cube ne lit qu'un compte. Garder ∃ *exactement* équivaut à 1 ⊕ 1 = 1. Dans les treillis distributifs, il n'y a pas d'amplification. G-B est plus fort sur le premier point (A classe aussi les lectures qui gardent ∃ par décodage). G-C est plus fort sur le troisième (2.2 vaut pour toute paire et tout treillis fini). Aucune prémisse commune n'est fausse. Mais l'une restreint la portée : elles lisent toutes deux ∃ par une addition sur les points booléens et exigent de garder ∃ exactement. Le semi-anneau à seuil ℕ_{t,1} garde ∃ sans être idempotent, et c'est là que vit la proposition 5 de G-C.

**Que vaut « pas de Reed–Muller idempotent » ?** Sous la forme de G-C, rien : elle est fausse. Sous la bonne forme, c'est un théorème simple, démontré ici (proposition M) : dans tout semi-anneau que séparent K morphismes vers des chaînes, et pour toute loi de tirage, une paire de fonctions monotones qui ne diffèrent qu'en un point a une distance d'au plus K/C(n, n/2). Les polytopes et les idéaux y échappent, mais seulement parce que la question y devient une question de taille de description : c'est la loi 2 sous une autre forme.

## Tableau des verdicts

Liste fermée : juste ; juste après correction ; faux ; vrai mais trivial ou déjà connu. La dernière colonne dit si l'énoncé est, à ma connaissance, déjà connu (`[de mémoire]`).

| Énoncé | Verdict | Correction ou contre-exemple | Déjà connu ? |
|---|---|---|---|
| G-B, A1 (identité Ẑ = ι(N)) | vrai mais trivial ou déjà connu | — | trivial : sur le cube, la lecture est booléenne |
| G-B, A2 (quotients ℕ_{t,q}) | vrai mais trivial ou déjà connu | — | oui : indice et période d'un monoïde monogène `[de mémoire]` |
| G-B, A3 | juste après correction | remplacer « vaut toujours 0 ou 1 » (D3, preuve) par « ι(n) = ι(1) pour tout n ≥ 1 » ; contre-exemple à la formulation : 𝔽₂ | la partie « exacte » coïncide avec G-C 1(b) |
| G-B, A4 | juste après correction | l'image est ℤ ou ℤ/n, n quelconque, pas seulement ℤ/p | élémentaire |
| G-B, A5 | juste | — | élémentaire |
| G-B, B | juste | ni l'additivité ni ⊗ ne servent : seule la monotonie et ⊕ = max | élémentaire |
| G-B, B′ | juste | idem | élémentaire |
| G-B, T | juste | la conclusion « l'épreuve tropicale n'est pas sûre » n'est pas démontrée (voir § 1.3) | probablement folklore ; voir Grigoriev–Podolskii `[de mémoire]` |
| G-B, C1 | juste après correction | « extensionnelle » seulement au sens des 2n littéraux pris comme entrées indépendantes ; au sens des n variables, seulement pour une algèbre de Boole | Stone, Birkhoff |
| G-B, C2 | vrai mais trivial ou déjà connu | — | trivial |
| G-B, C3 | juste | portée : points d'une algèbre de Boole ; avec des littéraux indépendants, l'épreuve change | élémentaire |
| G-B, C4 | juste | — | même lemme que la fin de G-C 2.2 |
| G-B, E | juste après correction | (ii) exige que les sommes de 2^m éléments restent de taille polynomiale : faux pour 𝒫, 𝔹[X], les idéaux | oui : Baker–Gill–Solovay appliqué à l'oracle Ã, qui est PSPACE-complet ; Aaronson–Wigderson pour l'extension multilinéaire |
| G-B, K-N1 (ev_x morphisme) | juste | — | élémentaire |
| G-B, K-N, propriétés (intensionnelle, opaque, mélange fidèle) | juste | « opaque » se démontre en une ligne : P + P ≠ P, alors que ∧ est idempotent dans 𝔹^X | — |
| G-B, K-N2 (⇐) | juste | — | programmation linéaire |
| G-B, K-N2 (⇒, formules) | juste | — | Balas `[de mémoire]` |
| G-B, K-N2 (⇒, circuits) | juste | démontré ici, sans Martin–Rardin–Campbell : formulation par flot, O(s) inégalités à coefficients 0, ±1 (§ 1.5) | probablement connu `[Inférence]` |
| G-B, K-N2 (« NP ⊄ NC¹ ssi… ») | faux | (⇐) donne P/poly, pas NC¹. Forme juste : NP ⊆ P/poly ⟺ SAT a des représentants de formulation étendue de taille binaire polynomiale | tautologie de la loi 2 |
| G-C, 1(a) | vrai mais trivial ou déjà connu | — | Green–Karvounarakis–Tannen |
| G-C, 1(b) | juste | — | = G-B A3, partie exacte |
| G-C, 1(c) | juste | — | probablement connu (éléments complémentés d'un semi-anneau idempotent) `[de mémoire]` |
| G-C, 1(d) | vrai mais trivial ou déjà connu | — | semi-anneau idempotent libre |
| G-C, 1(e) | faux (la partie « donc ») | l'identité xA ⊕ x̄A = A est juste ; mais les quotients x² = x, x x̄ = 0, et l'enveloppe convexe (K-N) sont intermédiaires sans contenir aucune résolution | — |
| G-C, 2.1 | juste | — | argument de Lubell |
| G-C, 2.2 | juste | vaut pour toute loi i.i.d., pas seulement uniforme | — |
| G-C, 2.3 | vrai mais trivial ou déjà connu | — | Schwartz–Zippel |
| G-C, conjecture 2.4 | faux | contre-exemple tropical : distance 1/(n/2 + 1) pour Δ(D) ≈ 2^{−n} (§ 3.3, script M1) | — |
| G-C, 3.1 à 3.3 | vrai mais trivial ou déjà connu | 3.1 suppose que la borne porte sur les circuits de *toute* base ; sur une base fixe, le compte des portes est aveugle à l'arité et donne des bornes | trivial |
| G-C, 4 (i) et (iii) | vrai mais trivial ou déjà connu | — | standard |
| G-C, 4 (ii) | vrai mais trivial ou déjà connu | — | Megiddo–Papadimitriou `[de mémoire]` |
| G-C, 5.1, 5.2 | juste | — | élémentaire |
| G-C, 5.3 | juste après correction | ajouter W(a) ≠ ∅ ; sinon dQ(a) ≠ 0 est possible sans témoin (script M5) | Valiant–Vazirani, par analogie |
| G-C, 5.4, gradients et ordre | juste | — | — |
| G-C, 5.4, sensibilité du langage | faux | contre-exemple C(x, w) = [x = w] (script M3) ; seule l'inclusion « sensible ⟹ dans l'intersection » vaut | — |
| G-C, 5.5 | juste | — | — |
| G-C, 5, dictionnaire « P ≠ NP ⟺ champ non ramifié » | non démontré | un circuit déterministe peut avoir des points acceptés dégénérés (ordre > 1) | — |
| G-C, 6.1 | juste | — | Bennett ; Coppersmith–Grossman `[de mémoire]` |
| G-C, 6.2, 6.3 | vrai mais trivial ou déjà connu | — | trivial |

## 1. Les preuves, ligne à ligne

### 1.1 Théorème A de G-B

*Identité (A1).* Juste et triviale. Seul sert le fait que chaque ĝ vaut g sur {0,1}^k. La commutativité de ⊗ et la distributivité n'y servent pas : la somme porte sur des valeurs 0 et 1. L'énoncé vaut donc aussi pour un produit non commutatif. C'est important pour la proposition 6 de G-C (§ 3.1).

*(A2).* Je refais la preuve. Le plus petit t qui a un équivalent distinct n'a que des équivalents plus grands, sinon un entier plus petit en aurait un. Donc q existe. Le reste est juste. C'est la classification classique des monoïdes monogènes par indice et période `[de mémoire]`. La compatibilité avec le produit est vérifiée.

*(A3).* La première équivalence est juste. La seconde a une faille de rédaction. D3 dit « ne dépend que de ce bit, c'est-à-dire vaut toujours 0 ou 1 », et la preuve dit « garder ∃ exactement revient à ι(ℕ) = {0, 1} ». Ces deux formulations sont fausses : dans 𝔽₂, Ẑ vaut toujours 0 ou 1, mais ι(2) = 0 et ∃ est perdu. La bonne condition est ι(n) = ι(1) pour tout n ≥ 1, c'est-à-dire ι(2) = ι(1), c'est-à-dire 1 ⊕ 1 = 1. La conclusion (exactement ⟺ idempotent) est juste.

*(A4).* L'image d'un anneau est ℤ ou ℤ/n, avec n quelconque (ℤ/6 est un anneau). La conclusion ne change pas : t = 0.

*(A5).* Le calcul est juste : q·1 = (t + q)·1 ⊕ t·u = t·(1 ⊕ u) = 0, donc 0 ≡ q, donc t = 0. Le plongement n ↦ (min(n, t), n mod q) est un morphisme injectif.

**Remarque sur la « trichotomie ».** La section Q&R de G-B annonce trois issues : compter exactement, compter modulo q, être idempotent. (A5) en ajoute une quatrième, que G-B nomme « mixte » sans l'étudier : t ≥ 2 et q = 1. C'est le semi-anneau à seuil ℕ_{t,1}, où la somme lit min(N, t). Il garde ∃ par décodage sans être idempotent (script M6). Pour t polynomial, « au moins t témoins » est dans NP. Ce cas ne lit pas trop et ne perd pas ∃. C'est exactement celui de la proposition 5 de G-C (§ 2).

### 1.2 Théorème B et corollaire B′

Juste. La preuve n'utilise que trois choses : ⊕ est le maximum d'une chaîne, A(u₁) ≤ A(u₂) et la fidélité au seul coin (u₂, v₂). Pour B′, l'additivité de φ ∘ A ne sert pas non plus. Deux valeurs distinctes d'une chaîne sont comparables, on les renomme, et le même argument conclut. L'énoncé dit en fait ceci : le maximum de deux fonctions sur une chaîne n'est jamais injectif dans les deux arguments à la fois. C'est vrai mais trivial. Il ne dit rien des lectures *vectorielles* (plusieurs morphismes vers des chaînes), qui sont le cas utile (§ 3.3).

### 1.3 Proposition T

La proposition est juste. Je l'ai vérifiée, et le test 3 de G-B est fidèle à l'énoncé. Deux réserves portent sur la lecture que G-B en tire.
- **T ne démontre pas que l'épreuve tropicale n'est pas sûre.** T donne une tricherie qui réussit avec une probabilité d'au moins 1/2 − 1/|D|, pour un polynôme vrai g = X. Une erreur de 1/2 par exécution se réduit en répétant l'épreuve. Pour conclure, il faudrait une tricherie à chaque tour, contre le polynôme vrai de ce tour, quel qu'il soit. Alors un tricheur qui revient sur une affirmation vraie dès qu'un tour coïncide gagnerait avec une probabilité d'au moins 1 − 2^{−n}. Ce n'est pas démontré.
- **La tricherie est asymétrique.** Pour une affirmation *au-dessous* de la vérité, elle échoue. Si max(h(0_S), h(1_S)) = v < 0, alors h(0) < 0, et h, croissant, coïncide avec X en au plus deux points. Pour ∃, le mensonge dangereux est au-dessus (annoncer 0 = 1_S quand la vérité est −∞), donc T vise le bon sens.

La proposition M (§ 3.3) remplace T par un énoncé plus fort et sans réserve : dans une chaîne, pour toute loi, une paire est à distance ≤ 1/C(n, n/2).

### 1.4 Théorème C

*(C1).* La preuve accepte des coefficients dans S. Si ĝ prolonge g, alors χ_p(ĝ) prolonge g sur 𝔹, car χ_p(g(b)) = g(b). Le mot « extensionnelle » est à préciser. En forme normale négative avec x̄ᵢ comme entrée indépendante, la lecture d'un treillis distributif non booléen dépend de la fonction *monotone de 2n littéraux*, pas de la fonction de n variables : x ∧ x̄ et 0 ont des lectures différentes. Elle n'est extensionnelle au sens des n variables que dans une algèbre de Boole, avec le complément. C'est la proposition 1(c) de G-C.

*(C2).* Trivial.

*(C3).* Juste. L'argument par moyenne sur x* vaut pour *toute* loi du vérifieur, même corrélée d'un tour à l'autre, puisque ses points ne dépendent pas de x*. La portée est celle de l'énoncé : des points dans une algèbre de Boole 𝔹^k. Avec des littéraux indépendants (x et x̄ tirés séparément), un vérifieur qui pose (1, 1) en une coordonnée démasque le prouveur nul à coup sûr. C'est alors une autre épreuve, monotone, qui relève de la branche 1(d) de G-C. Le test 4 est fidèle. Mais le script enregistré lance 400 essais pour n = 10, et le fichier de sortie mêle deux exécutions (0,0725 puis 0,0629). Les chiffres « 20 000 essais, n = 12 » du rapport ne sont pas reproduits par le script tel qu'il est.

*(C4).* Juste. Le passage de « A_i(e) ≰ ⋁_{j≠i} A_j(e) » à un sup-irréductible p_i est correct, et l'antichaîne aussi. C'est mot pour mot le dernier pas de G-C 2.2 (w ≤ log₂|L|). Sa portée est faible : « |S| ≥ 2^N » veut dire N bits par élément. L'épreuve de somme ne mélange que deux branches par tour, et C4 ne la gêne pas. C'est C3 qui porte.

### 1.5 Théorème E et construction K-N

*Théorème E.* La chaîne d'inclusions est juste. Elle donne même la forme asymétrique d'Aaronson–Wigderson, NP^Ã ⊆ P^A. Mais l'énoncé se réduit à la moitié facile de Baker–Gill–Solovay. Ã prolonge A, qui est PSPACE-complet, et Ã se calcule en espace polynomial. Ã est donc lui-même un oracle PSPACE-complet, et P^Ã = NP^Ã. La structure de semi-anneau ne sert à rien. Je donne donc le verdict « juste après correction », avec une correction : la phrase « (ii) est remplie par toute convention sommatoire » exige que la somme de 2^m éléments reste de taille polynomiale. C'est vrai pour ℤ, 𝔽_q, max-plus rationnel et une algèbre de Heyting finie. C'est faux pour 𝒫 (une enveloppe de 2^m points a jusqu'à 2^m sommets), pour 𝔹[X] et pour les idéaux. Pour K-N, E ne s'applique qu'à l'accès par optimisation linéaire, qui est un scalaire max-plus. G-B le dit, mais son tableau de la page E le généralise trop.

*K-N1.* Juste. ev_x ne dépend que des sommets, d'où la validité du test 6 sur les ensembles d'exposants.

*Structure.* La distributivité conv(P ∪ Q) + R = conv((P + R) ∪ (Q + R)) est juste, comme le reste. Le polytope P_C est conv(Mon(C)), où Mon(C) est l'ensemble des monômes de G-C 1(d). L'application 𝔹[X] → 𝒫, M ↦ conv(M), est un morphisme de semi-anneaux, car conv(M + M′) = conv M + conv M′ (Ostrowski `[de mémoire]`). **K-N est donc un quotient de la branche monotone 1(d) de G-C.**

*Opacité.* G-B l'affirme sans preuve. En voici une : dans 𝔹^X, ∧ est idempotent, alors que dans 𝒫, {e₁} + {e₁} = {2e₁} ≠ {e₁}. Aucun plongement de semi-anneaux de 𝒫 dans une puissance de 𝔹 n'existe.

*K-N2 (⇒, circuits) : démonstration.* Soit C un circuit monotone (OU, ET) de taille s sur des littéraux, avec partage. On prend une variable de flot par fil sortant d'une porte OU, toutes ≥ 0. Le flot vaut 1 à la sortie. Une porte ET transmet tout son flot à chacun de ses fils (deux fois au même fils si x ∧ x). Une porte OU répartit le sien entre ses fils. On pose y = Σ_{feuilles i} f(i)·e_i. Ce polytope F est borné, car le graphe est sans cycle. Il a au plus s inégalités, toutes à coefficients 0 ou ±1. J'affirme que la projection de F est conv(Mon(C)).
- ⊇ : un arbre d'analyse, déplié avec ses multiplicités, est un flot entier, et son vecteur de feuilles est son monôme.
- ⊆ : soit f ∈ F. On tire un arbre d'analyse au hasard, de la sortie vers les feuilles. Chaque occurrence d'une porte OU v choisit le fils c avec la probabilité f(v→c)/f(v), indépendamment. Par récurrence descendante et par linéarité (identité de Wald), l'espérance du nombre d'occurrences de chaque porte u vaut f(u). Donc y = E[vecteur de l'arbre], qui est dans conv(Mon(C)). ∎

Le script M4 éprouve ce lemme sur 60 circuits. Chaque arbre tiré est un monôme de Mon(C), et la moyenne approche y_f à 3 % près (Monte-Carlo, 4 000 tirages). Les sommets peuvent avoir des coordonnées de taille 2^s (élévations au carré répétées). Mais la formulation étendue a des coefficients 0 ou ±1, et décider P ∩ F_x ≠ ∅ reste un programme linéaire de taille polynomiale. Cette construction est sans doute celle de Martin, Rardin et Campbell sans leur condition de disjonction, inutile ici `[Inférence]`.

*Conséquence, et correction de K-N2.* Les deux directions donnent ceci. NP ⊆ P/poly si et seulement si SAT_n a un représentant de complexité d'extension polynomiale, avec une formulation à coefficients de taille polynomiale. L'énoncé de G-B, « NP ⊄ NC¹ si et seulement si… », est faux comme équivalence : la direction (⇐) donne P/poly, pas NC¹. Une fois corrigée, l'équivalence confirme le diagnostic de G-B. La complexité minimale d'un représentant est la taille de circuit, à un polynôme près : c'est la tautologie de la loi 2, et elle est démontrée.

*Question 1 de G-B (représentant canonique).* Elle est bien posée, et la réponse est **non**, sous l'hypothèse NP ⊄ P/poly. Prenons f = STCON sur le graphe orienté complet. Elle a des circuits monotones de taille polynomiale, par élévations au carré, donc un représentant sans littéral négatif P_C, de complexité d'extension polynomiale. Ses mintermes sont les chemins simples de s à t, et D_f = conv{χ_chemin}. Optimiser sur D_f décide le chemin hamiltonien : on maximise le nombre d'arêtes, avec un poids très négatif hors du graphe donné. Une formulation polynomiale de D_f mettrait donc le chemin hamiltonien dans P/poly. Sous NP ⊄ P/poly, le polytope des mintermes ne minore pas les représentants. Une borne inconditionnelle demanderait de transporter Fiorini et al. au polytope des chemins hamiltoniens orientés `[de mémoire, non vérifié]`. Inversement, D_f est lui-même un représentant. Le minimum sur les représentants est donc au plus le minimum de xc(D_f) et de la taille de circuit monotone. Pour le couplage parfait biparti, xc(D_f) est polynomial, alors que Razborov donne une complexité monotone superpolynomiale `[de mémoire]`. Rothvoss et Razborov ne parlent donc pas du même objet.

### 1.6 Proposition 1 de G-C

*(a), (b), (d).* Justes et triviales. (b) coïncide avec G-B A3, partie exacte. La définition de G-C (invariance par rembourrage) équivaut à la version exacte de G-B.

*(c).* Je l'ai refaite pas à pas. L'idempotence multiplicative, la stabilité par produit (complément ā ⊕ ab̄) et la stabilité par somme (complément āȳ avec y = āb) sont justes. L'étape la plus exposée est « ⊗ est l'inf ». Elle est juste, à une précision près : « z ⊕ 1 = 1 » n'est démontré que pour z ∈ B(S), car il emploie z̄. Cela suffit, puisqu'on cherche l'inf dans B(S). Dans max-plus, z ⊕ 1 = 1 est faux pour z > 0. Le reste (Stone, compléments préservés par χ) est juste. La commutativité sert bien partout, comme G-C le dit en 6.2.

*(e).* L'identité xA ⊕ x̄A = A est juste. La conclusion « les quotients intermédiaires sont donc engendrés par des fragments de la règle de résolution » est fausse. Trois quotients de 𝔹[X] sont strictement entre 𝔹[X] et l'algèbre de Boole sans contenir aucune instance de résolution.
- Le quotient par a² = a et a ⊕ ab = a : le treillis distributif libre, où x ⊕ x̄ ≠ 1.
- Le quotient par x x̄ = 0 seul.
- L'enveloppe convexe M ↦ conv M de K-N : elle identifie {1, x²} et {1, x, x²}, ce qui n'est pas une résolution.

La phrase « dans le monde commutatif, l'objet manquant ne peut vivre que dans un quotient de 𝔹[X] par un fragment de la résolution » tombe donc. La forme juste : toute lecture idempotente commutative est un quotient de 𝔹[X] (sur 2n littéraux). Si ce quotient contient x ⊕ x̄ = 1 *et* x x̄ = 0, la lecture est booléenne en coulisse (c). Sinon, la lecture est intensionnelle, et la proposition 1 n'en dit rien de plus.

### 1.7 Proposition 2 de G-C

*2.1.* Juste. Les seuils commutent avec f par monotonie. La valeur f^♯(x) est x_{σ(k_f)}, et les valeurs de x sont distinctes et dans (0, 1) presque sûrement, d'où l'équivalence avec « la chaîne évite D ». L'encadrement par le mode de la loi binomiale est juste. Le script M1 retrouve 1/C(n, n/2) dans le cas treillis.

*2.2.* Juste. Les h_j sont des morphismes bornés, car j ≠ 0 et j est premier pour le sup. Les A_t d'une chaîne sont emboîtés, et l'échangeabilité rend uniforme l'unique A_t de taille k. La borne d'union porte sur les couches puis sur les chaînes de Dilworth. La preuve n'utilise que l'échangeabilité. L'énoncé vaut donc pour toute loi i.i.d. sur L, pas seulement uniforme.

*2.3.* Schwartz–Zippel en degré n. Standard.

### 1.8 Propositions 3 et 4 de G-C

*3.1 à 3.3.* Vrais mais tautologiques, et 3.1 dépend d'un choix de définition. La « borne inférieure par L » porte sur tout circuit, *sur toute base*, qui calcule f_n. La porte f_n elle-même est alors admise, et aucune borne n'est possible : c'est 3.1. Si la borne porte sur une base fixe 𝒢₀, un critère aveugle à l'arité peut donner des bornes. Le contre-exemple est L(C) = C et Φ_s = {circuits d'au plus s portes, chaque porte comptant 1} : (I1) et (I2) tiennent pour toute porte, et « tout circuit sur 𝒢₀ qui calcule f_n a plus de s(n) portes » est une borne de circuit ordinaire. En 3.2, une base relativisée ne contient qu'une fonction par arité. On obtient donc (I1) pour chaque h, pas (I2) pour la base de toutes les fonctions. Cela suffit à 3.1. Enfin, la « relativisation » de G-C n'est pas la notion usuelle. Celle-ci porte sur les énoncés P^A contre NP^A, où la fonction difficile est SAT^A et non l'oracle. La carte heuristique qui suit reste utile, mais ce n'est pas un théorème.

*4.* (i) et (iii) : trois lignes justes. (ii) : l'appartenance à TFNP est immédiate, et le reste est Megiddo–Papadimitriou `[de mémoire]`.

### 1.9 Proposition 5 de G-C

*Cadre.* J = (xᵢ² − xᵢ) est l'idéal du cube, et le produit d'idéaux comaximaux est leur intersection. J^k = ∩ m_a^k est juste.

*5.1 et 5.2.* Justes. Les facteurs w ∉ W(a) sont des unités en a, de forme initiale 1.

*5.3.* « dQ_C(a) ≠ 0 si et seulement si |W(a)| = 1 et le témoin est non dégénéré » est faux sans l'hypothèse W(a) ≠ ∅. Avec C = x ∧ w, n = m = 1 et a = 0, on a W(0) = ∅, Q = 1 − x et dQ(0) = −1 (script M5). Correction : ord_a Q_C = 1 si et seulement si |W(a)| = 1 et le témoin est non dégénéré.

*5.4.* La formule ∂ᵢP_w(a) = εᵢ(C(a ⊕ eᵢ, w) − C(a, w)) est juste, comme la borne ord_a(1 − P_w) ≥ dist(a, {C(·, w) = 0}), par les sommes de Möbius. La phrase sur la sensibilité du langage est fausse. a ⊕ eᵢ peut avoir un témoin *nouveau*, qui n'est pas dans W(a). Contre-exemple : C(x, w) = [x = w], n = m = 1, a = 0. Alors W(0) = {0}, et l'intersection des Sens vaut {1}. Mais 1 ∈ L_C, donc la coordonnée n'est pas sensible (script M3). La preuve de G-C dit « tous les témoins meurent » et oublie les nouveaux. Seule l'inclusion vaut : sensible ⟹ dans l'intersection.

*5.5.* Juste. Pour k constant, les coefficients de Taylor tronqués ont une taille binaire O(s·k), car les valeurs aux sommets sont booléennes. Pour k polynomial, le test sur une droite aléatoire accepte toujours si l'ordre est ≥ r, et rejette avec bonne probabilité sinon. Cela met le prédicat dans ∃·coRP, qui est MA avec complétude parfaite.

*Dictionnaire de 5.* « P ≠ NP équivaut à l'absence de champ non ramifié » n'est pas démontré. Un circuit déterministe D peut avoir un point accepté où dP_D(a) = 0, par exemple à l'intérieur d'une région où D vaut 1 pour l'extension multilinéaire. Son ordre y est alors ≥ 2, et il n'est pas « non ramifié ». L'équivalence demande une convention de non-dégénérescence qui n'est pas posée.

### 1.10 Proposition 6 de G-C

*6.1.* Juste. Toffoli, CNOT et NOT sur N ≥ 4 fils agissent par 2^{N−3}, 2^{N−2} et 2^{N−1} transpositions, donc sont pairs. Bennett donne R(x, z, 0, b) = (x, z, 0, b ⊕ V(x, z)) avec O(s) portes. Pour (iii), NP ⊆ P/poly entraîne NP/poly ⊆ P/poly : on met l'avis dans l'entrée. Les deux directions sont justes. La génération de Alt(2^N) est de mémoire chez G-C comme chez moi ; elle ne sert pas au dictionnaire.

*6.2 et 6.3.* Triviaux et justes.

## 2. Les convergences

**Même énoncé ?** Oui, pour trois des quatre points.

| Point | G-B | G-C | Le plus fort |
|---|---|---|---|
| La somme sur le cube lit un compte | A : Ẑ = ι(N), image dans ℕ_{t,q} | 1(a) : factorisation par ℕ[X], avant toute évaluation | G-B pour les décodages (il classe aussi t ≥ 1, q quelconque) ; G-C pour la structure (il dit ce que vaut la lecture hors du cube) |
| Garder ∃ exactement ⟺ 1 ⊕ 1 = 1 | A3, partie exacte | 1(b) | même énoncé, même preuve (a ⊕ a = a(1 ⊕ 1)) |
| Pas d'amplification dans les treillis distributifs | C3 (épreuve de somme, prouveur nul, toute loi du vérifieur, algèbres de Boole) ; C4 | 2.1, 2.2 (toute paire monotone, tout treillis fini, loi i.i.d.) | G-C, sauf pour la loi du vérifieur, où C3 est plus général. Les deux finissent par le même lemme d'antichaîne |
| Pas d'amplification dans les chaînes | B, T (une paire, une variable) | conjecture 2.4 | ni l'un ni l'autre : la proposition M ci-dessous les remplace |

Un point diffère sous le même mot. Chez G-B, les portes sont lues par des extensions de leur table : une porte OU peut devenir u + v − uv dans un anneau. Chez G-C, la lecture est homomorphe : OU devient ⊕. Dans ℕ, G-B somme des 0 et des 1 et lit N, le nombre de témoins. G-C somme des comptes d'arbres d'acceptation et lit autre chose que N. Les deux cadres coïncident quand S est idempotent, et c'est le seul cas où « garder ∃ » se pose.

**Prémisses communes.**
1. ∃ se lit par l'addition du semi-anneau, sur les seuls points booléens du témoin.
2. L'addition est commutative et distribue sous le produit. Ce sont les axiomes d'un semi-anneau : ils servent à a ⊕ a = a(1 ⊕ 1).
3. « Garder ∃ » veut dire le garder *exactement*, par invariance au rembourrage chez G-C et par D3 chez G-B.
4. L'amplification se mesure par des morphismes vers des chaînes ou vers 𝔹 (Birkhoff, Stone, B′).
5. Les deux rapports supposent que la force de l'épreuve de somme vient de la distance des extensions, hors du cube. L le dit aussi.

**Une prémisse fausse ferait-elle tomber les deux ?** Aucune des cinq n'est fausse. Ce sont des choix de cadre, et les théorèmes sont justes dans ce cadre. Mais la prémisse 3 en restreint la portée plus que les rapports ne le disent. Si l'on garde ∃ *par décodage* (un décodeur qui sépare « aucun témoin » de « au moins un »), les semi-anneaux à seuil ℕ_{t,1} le gardent sans être idempotents (A5, script M6). Pour t polynomial, leur somme est calculable dans NP. Le titre commun « garder ∃ exige l'idempotence » n'est donc vrai que pour la version exacte. La proposition 5 de G-C vit dans ce cas à seuil, sans le dire : l'ordre d'annulation est un compte tronqué. Le compte des témoins y est majoré par la hauteur k de la troncature (5.5). `[Inférence]` Un semi-anneau à seuil n'amplifie pas non plus, car ses valeurs saturent presque partout. Je ne l'ai pas démontré.

## 3. La portée des impossibilités

### 3.1 Ce que chaque preuve utilise vraiment

| Énoncé | Commutativité de ⊗ | Distributivité | Lecture homomorphe | Finitude de S | Lecture porte par porte | Ce qui y échappe |
|---|---|---|---|---|---|---|
| G-B A (identité) | non | non | non : il suffit que ĝ prolonge g | non | non : il suffit que la lecture vaille C sur le cube | une lecture où ∃ n'est pas une somme sur les points booléens (somme hors du cube, autre opération) |
| G-B A3, G-C 1(b) | non | oui (a ⊕ a = a(1 ⊕ 1)) | non chez G-B, oui chez G-C | non | non | la garde par décodage (ℕ_{t,1}) |
| G-C 1(c) | **oui** | oui | oui | non (Stone, avec le lemme de l'ultrafiltre) | oui | non commutatif (relations : 6.2) ; lectures sans x x̄ = 0 ou sans x ⊕ x̄ = 1 |
| G-B B, B′ | non | non | non | non | non | lectures vectorielles (plusieurs morphismes vers des chaînes) |
| G-B C, G-C 2.2 | oui (treillis) | oui | oui | oui pour C4 et 2.2 ; non pour C1 | oui | ⊗ non idempotent : tropical, Viterbi, 𝒫, idéaux |
| G-B E | sans objet | sans objet | sans objet | non | sans objet | des sommes de taille non polynomiale (𝒫 ou idéaux pris comme objets), ou un argument qui n'est pas uniforme en (A, Ã) |
| G-C 4 | sans objet | sans objet | sans objet | sans objet | sans objet | théorèmes de structure sur l'image de P (G-C le dit) |

Ce qu'on ne peut pas retirer : la lecture de ∃ par une addition, et la distributivité pour l'idempotence. Ce qu'on peut retirer sans rien perdre : la commutativité de ⊗ (sauf en 1(c)), et la finitude (sauf en C4 et 2.2).

### 3.2 Les constructions face aux impossibilités

**Ombres et tranches (G-C, proposition 6).** La construction échappe à 1(c), qui exige la commutativité, et aux théorèmes B et C : le quantale des relations n'est ni une chaîne ni un treillis où ⊗ = ∧. Mais elle n'échappe pas au mécanisme du théorème A. L'ombre est la projection Om(g) = ⋃_z, c'est-à-dire la somme idempotente (réunion) du quantale des relations sur les témoins z. A, qui ne demande pas la commutativité de ⊗, s'applique : ∃ y est gardé exactement parce que la réunion est idempotente. Elle n'est pas « sans somme », comme le dit G-C. La somme est idempotente, et G-C le reconnaît à demi en 6.3. Surtout, la lecture est *transparente* au sens de G-B (D5). L'action d'un mot sur un état se calcule état par état, en exécutant les portes, avec une requête par porte d'oracle. Le dictionnaire 6.1 est une reformulation exacte de NP contre P/poly par les circuits réversibles, et il passe tel quel aux générateurs d'oracle. Ce qui échappe aux impossibilités, c'est la longueur de mot comme mesure, rien d'autre.

**K-N (G-B).** C'est un quotient de 𝔹[X] (§ 1.5), donc un cas de la branche monotone 1(d) de G-C. Il échappe à B et à C : il n'est ni une chaîne ni un treillis, et ⊗ y est simplifiable. Il échappe à la proposition M, car il faut une infinité de fonctions d'appui pour séparer les polytopes. Il ne garde ∃ que par la porte qu'ouvre A3, l'idempotence de conv(∪). Il tombe sous E pour l'accès par optimisation. Pris comme objet, son énoncé d'arrivée est, à un polynôme près, la taille de circuit (K-N2 corrigé), et c'est démontré.

### 3.3 La conjecture 2.4 de G-C : réfutée, et remplacée

**Bien posée ?** À moitié. Deux défauts.
- Elle demande log|S_n| ≤ poly(n), mais cite comme cas ouverts Viterbi et le tropical, qui sont infinis. Il faut les tronquer ou parler de taille binaire.
- Δ(D) est la bonne mesure dans les treillis (2.1), mais rien ne la désigne hors d'eux.

**Réfutation.** Prenons le semi-anneau tropical tronqué S_M = ({0, …, M} ∪ {∞}, min, +), où une somme > M vaut ∞. Il est fini, commutatif, idempotent et absorbant (min(0, s) = 0), avec log|S_M| = O(log M).
- Données : n pair, k = n/2, a = {1, …, k}, et pour i ∉ a, b_i = (a ∖ {1}) ∪ {i}. f a pour mintermes a et les b_i ; g a pour mintermes les seuls b_i.
- Les b_i ont tous la taille k : la famille est une antichaîne.
- Un ensemble y ⊇ a ne contient aucun b_i si et seulement s'il ne contient aucun i ∉ a. Donc D = {a}, et Δ(D) = max_p p^k(1 − p)^k = 2^{−n}.
- Dans S_M, f^♯(x) ≠ g^♯(x) si et seulement si Σ_a x < min_i (Σ_a x − x₁ + x_i), c'est-à-dire x₁ < x_i pour tout i ∉ a.
- Pour x i.i.d. à valeurs presque sûrement distinctes (uniforme sur {0, …, B}, B grand, M = nB), cette probabilité vaut 1/(k + 1).
- La distance vaut donc 1/(n/2 + 1), alors que Δ(D) = 2^{−n}. Le rapport croît comme 2^n/n : aucun poly(n) ne le borne.

Le script M1 donne 0,167 pour n = 10 et 0,124 pour n = 14, contre 2^{−10} et 2^{−14} pour Δ(D). Sur les mêmes tirages, la lecture (max, min) donne 1/C(n, k), comme le prédit 2.1. Le mécanisme est la simplification : comparer a et b_i revient à comparer x₁ et x_i, car + est simplifiable. C'est exactement le cas que la synthèse de G-B laisse ouvert (« ⊗ simplifiable »). Viterbi ([0,1], max, ×) s'y ramène par le logarithme.

**La bonne forme, démontrée.** Une épreuve de somme demande une distance pour *toutes* les paires. La forme utile est donc « il existe une paire à distance négligeable ».

**Proposition M** `[démontrée ici]`. Soit S un semi-anneau commutatif et φ₁, …, φ_K des morphismes de semi-anneaux de S vers des semi-anneaux idempotents totalement ordonnés, qui séparent les points de S. Soit k = ⌊n/2⌋, f = Thr_k, et, pour |a| = k, g_a = f privée de a. Ce g_a est monotone, ses mintermes sont les k-ensembles autres que a, et D = {a}. Alors, pour toute loi μ sur S^n, Σ_a Pr_μ[f^♯(x) ≠ g_a^♯(x)] ≤ K. Il existe donc a tel que Pr_μ[f^♯(x) ≠ g_a^♯(x)] ≤ K/C(n, k).

*Preuve.* Si f^♯(x) ≠ g_a^♯(x), un φ_j les sépare. Or φ_j(f^♯(x)) = max_{|b|=k} φ_j(x_b) et φ_j(g_a^♯(x)) = max_{b≠a} φ_j(x_b). Ils diffèrent si et seulement si φ_j(x_a) est strictement plus grand que tous les autres. Pour x et j fixés, au plus un a le vérifie. Donc Σ_a 𝟙[désaccord en a] ≤ K pour chaque x, et l'on prend l'espérance. ∎

Le script M2 éprouve la proposition dans min-plus, avec une loi non échangeable (xᵢ uniforme sur [0, 100·3^i]). La somme des désaccords vaut 1,000, le plus petit vaut 0, et un seul a concentre 76 %.

*Portée de M.* Elle couvre toute chaîne (K = 1 : max-plus, min-plus, Viterbi, chaînes finies), toute algèbre de Boole 𝔹^k (K = k) et tout treillis distributif fini. Pour ce dernier, K = |J(L)|, et le découpage de Dilworth de G-C ramène le facteur à la largeur, ≤ log₂|L|. Elle vaut pour *toute* loi, ce qui couvre aussi C3 et généralise T. Elle n'utilise ni la finitude, ni l'absorption, ni une loi produit. **Elle ne couvre pas** les semi-anneaux qu'aucun nombre polynomial de chaînes ne sépare : 𝒫, 𝔹[X], Id(R). Dans 𝒫, une seule évaluation déterministe, xᵢ = eᵢ, donne f^♯(e) = D_f et sépare toutes les paires. Mais D_f peut avoir une complexité d'extension exponentielle (§ 1.5). C'est l'heuristique des idéaux de G-C, rendue précise.

**Ce que cela implique.** La forme corrigée de 2.4 devient : *une extension idempotente qui sépare toutes les paires avec une probabilité 1/poly a des valeurs de description superpolynomiale*. Elle est démontrée pour les semi-anneaux séparés par poly(n) chaînes (proposition M). Pour 𝒫 et les idéaux, elle est ouverte, et c'est une question de taille de description, donc la loi 2 sous un autre nom `[Inférence]`. Le « Reed–Muller idempotent » que G-C appelle de ses vœux devrait donc vivre dans un semi-anneau non séparé par peu de chaînes, à éléments courts pour une mesure de taille qui ne soit pas la taille de circuit déguisée. Je n'en connais aucun.

### 3.4 La « loi de l'excès ou de la transparence » de G-B

**Bien posée ?** Non, pas encore.
1. « Lecture locale » n'est défini que pour les semi-anneaux (D2), et « extension naturelle d'un oracle » ne l'est pas du tout.
2. « Relativise » est ambigu. Avec l'accès par bande de requête (R0), la vérification locale de Cook–Levin (proposition 0 de G-B, d'après Arora–Impagliazzo–Vazirani) est une lecture à valeurs dans 𝔹, donc transparente, qui garde ∃ et ne relativise pas. C'est un contre-exemple au cas (a), à moins de fixer l'accès par pointeurs ou le sens R1.
3. Le cas (c) n'est pas vide, contrairement à ce que dit G-B. Il contient tous les semi-anneaux où la somme de 2^m éléments courts est longue : 𝒫 et les idéaux pris comme objets, 𝔹[X]. Ces exemples sont seulement inutiles. Une machine polynomiale ne peut pas lire la réponse, et l'argument doit alors traiter la taille de la lecture comme une mesure.

**Démontrable dans un cas.** Pour les semi-anneaux commutatifs dont les sommes de 2^m éléments restent de taille polynomiale, la conjecture découle de A3 et E corrigé. Toute lecture qui garde ∃ exactement est idempotente, et sa convention sommatoire est calculable en espace polynomial, donc E s'applique, sans même distinguer (a) de (b). Pour 𝒫 pris comme objet, K-N2 corrigé démontre une version de l'issue (c) : la mesure naturelle, la complexité d'extension minimale d'un représentant, est la taille de circuit à un polynôme près.

**Ce qu'elle impliquerait, bien posée.** Une méta-barrière, du même ordre que celle d'Impagliazzo, Kabanets et Kolokolova : la lecture seule ne suffit pas, et il faut un ingrédient extérieur, comme la hiérarchie non déterministe chez Williams. Elle ne dirait rien de P contre NP lui-même. Elle est infalsifiable tant que (c) n'a pas de définition qui exclut les mesures de taille.

## 4. Les barrières des constructions

**K-N.**
- *Relativisation.* Deux sens, deux réponses.
  - Une borne de complexité d'extension porte par porte ne relativise pas, car une porte d'oracle a un polytope coûteux (Rothvoss pour les 0/1-polytopes aléatoires `[de mémoire]`). Mais c'est la non-relativisation bon marché de toute mesure qui pénalise l'arité (G-C 3.1 et 3.2), et elle ne protège de rien.
  - Pour les machines munies de l'optimisation linéaire sur le polytope DNF de l'oracle, E s'applique. Comme Ã se calcule dans FP^{NP^A} et donne en une requête l'intersection avec un sous-cube, la « barrière de tropicalisation » est une relativisation à un oracle situé entre A et NP^A.
  - La seconde moitié, un oracle B avec NP^B ⊄ P^{B̃} (question 2 de G-B), me paraît accessible par un argument d'adversaire `[Inférence]`. Une requête d'optimisation ne voit qu'un élément de B à la fois, et ne teste pas une condition qui en lie deux, comme {1^n : ∃x, 0x ∈ B et 1x ∈ B}. Ce n'est pas démontré.
- *Algébrisation.* Sans objet au sens formel : il n'y a pas de corps. La tropicalisation joue le rôle de l'algébrisation, avec ∃ à la place du comptage sur l'oracle.
- *Preuves naturelles.* L'énoncé d'arrivée corrigé (« tout représentant de SAT a une complexité d'extension superpolynomiale ») équivaut à une borne de circuits. Une preuve qui passe par une propriété des tables de vérité, constructive et large, tombe sous Razborov–Rudich, sous l'hypothèse de fonctions pseudo-aléatoires dans P/poly. Les bornes connues de complexité d'extension (rectangles, rang non négatif) portent sur *un* polytope fixé et ne sont pas de cette forme. C'est justement pourquoi elles ne disent rien de « tout représentant » `[Inférence]`.

**Cube épaissi (G-C, proposition 5).**
- *Relativisation.* La partie extensionnelle relativise. Les jets d'ordre k de l'extension multilinéaire d'un oracle se lisent sur la boule de Hamming de rayon k, avec n^k requêtes (5.4).
- *Algébrisation.* La partie intensionnelle a besoin d'une extension de la porte d'oracle. Avec une extension Ã de bas degré quelconque, les jets d'une porte d'oracle en un point s'obtiennent par interpolation de Ã sur des droites, avec poly(n) requêtes. Les lemmes 5.1 à 5.5 valent alors tels quels. **Tout ce qui est démontré en 5 algébrise**, et E s'y applique, car l'extension multilinéaire est sommatoire. Le « probablement » de G-C peut être retiré pour les lemmes. Seul un futur invariant reste à juger.
- *Preuves naturelles.* Un invariant des jets extensionnels se calcule à partir de la table de vérité en temps 2^{O(n)}·n^k : il est constructif. S'il est large, la preuve est naturelle et bloquée. La partie intensionnelle conduit, par minimum sur les circuits, à une mesure de taille, comme en K-N `[Inférence]`.

**Ombres et tranches (G-C, proposition 6).**
- *Relativisation.* Le dictionnaire 6.1 relativise mot pour mot. Bennett marche avec des générateurs d'oracle, et Om(g) devient un langage de NP^A/poly. La lecture est transparente (§ 3.2). Une mesure qui compte un générateur d'oracle comme une porte est neutralisée par G-C 3.1. Une mesure qui pénalise le support des générateurs ne relativise pas, mais de la façon bon marché.
- *Algébrisation.* Le cadre d'Aaronson–Wigderson ne s'applique pas tel quel. Mais la représentation par permutations et l'algèbre de groupe de 6.3 sont des extensions sommatoires du générateur d'oracle : une matrice de permutation agit sur ℂ^{2^N} par une somme. Un argument qui n'en utilise que les propriétés valables pour tout oracle subit l'effondrement de E `[Inférence]`.
- *Preuves naturelles.* C'est bien le mur, comme le dit G-C. Je précise : la conjecture que des circuits réversibles aléatoires courts forment des permutations pseudo-aléatoires a des résultats partiels d'indépendance t à t (He–O'Donnell 2024 ; Gay, He, Kocurek et O'Donnell 2025, au registre). Un invariant tiré de la structure de groupe, calculable à partir de l'ensemble et vrai pour la plupart des ensembles, contredirait ces conjectures.

## Limites

- **Pas de recherche web, carnet non interrogé.** J'ai lu les quatre rapports de la passe et les scripts, pas le second cerveau. Mon rôle de contradicteur est borné par l'énoncé de la direction. Sont de mémoire : Ostrowski, Balas, Martin–Rardin–Campbell, Rothvoss, Razborov, Fiorini et al. pour le polytope des chemins hamiltoniens, Megiddo–Papadimitriou, Coppersmith–Grossman, Grigoriev–Podolskii, la classification des monoïdes monogènes et les éléments complémentés d'un semi-anneau.
- **Ce qui est démontré ici, par un seul lecteur et à faire relire :** la direction (⇒, circuits) de K-N2, par flot ; la proposition M ; le contre-exemple à la conjecture 2.4 ; les contre-exemples à 1(e), 5.3 et 5.4. La réponse négative à la question 1 de G-B est conditionnelle (NP ⊄ P/poly).
- **Scripts.** Ils éprouvent de petits cas et ne démontrent rien. M1 et M2 sont des Monte-Carlo (200 000 et 20 000 tirages). M4 éprouve le lemme d'espérance du flot sur 60 circuits de 4 littéraux, pas l'égalité des polytopes : je n'avais pas de solveur linéaire.
- **Non traité :** les constructions K-H et K-W de G-B, que la direction ne me demandait pas de relire ligne à ligne ; le rapport du bibliothécaire G-A, non lu, pour ne pas mêler l'antériorité au jugement des preuves.
- **Biais.** Je suis un modèle de la même famille que G-B, G-C et L. J'ai lu L avant les preuves, ce qui a pu m'ancrer sur la distinction entre somme (i) et prolongement (ii).
- **Coût.** 14 appels d'outils, remise comprise, sans sous-agent ni recherche web. Tokens non mesurés. `verifier_bibliographie.py` signale sept citations reprises des rapports (Green–Karvounarakis–Tannen, Stone, Birkhoff, Lubell, Balas, Martin–Rardin–Campbell, Rothvoss 2011). Toutes ont une ligne dans les CSV d'attente de G-B et de N. Rien de nouveau n'est signalé pour ce fichier.

## Pièces

Scripts et sortie, dans le bloc-notes de la session (non durable) : `/tmp/session` et `tests_m.out`.

```
M1. n=10 : désaccord tropical 0.1674 (prévu 1/(n-k+1) = 0.1667) ; treillis 0.003980 (prévu 1/C(n,k) = 0.003968) ; Delta(D) = 9.77e-04
M1. n=14 : désaccord tropical 0.1239 (prévu 1/(n-k+1) = 0.1250) ; treillis 0.000270 (prévu 1/C(n,k) = 0.000291) ; Delta(D) = 6.10e-05
M2. min-plus, loi non échangeable, n=8 : somme des désaccords 1.000 (<= 1) ; min sur a 0.00000 (<= 1/C = 0.01429) ; max 0.763
M3. C(x,w)=[x=w] : intersection des Sens = {0} ; coordonnée sensible pour L : False (G-C prédit True)
M4. flot -> arbres d'analyse (60 circuits) : chaque arbre tiré est un monôme de Mon(C) : True ; écart relatif max entre moyenne et y_f : 0.027
M5. C = x ET w, a = 0 : W(a) vide, Q(a) = 1, dQ(a) = -1 (non nul)
M6. N_{3,1} : valeurs lues {0: 0, 1: 1, 2: 2, 3: 3, 4: 3, 5: 3, 6: 3, 7: 3, 8: 3} ; garde il existe par décodeur : True ; idempotent : False
```

Dans M3, la coordonnée est indexée 0 dans le script (la coordonnée 1 du texte).

Bibliographie de la passe : [2026-12-11-passe-m.csv](../../../memoire/bibliographie-a-integrer/2026-12-11-passe-m.csv).

## Sources

Déjà citées par les rapports relus : Baker–Gill–Solovay 1975 ; Aaronson–Wigderson 2009 ; Arora–Impagliazzo–Vazirani 1992 ; Impagliazzo–Kabanets–Kolokolova 2009 ; Green–Karvounarakis–Tannen 2007 ; Stone 1936 ; Birkhoff 1937 ; Lubell 1966 ; Balas 1979 ; Martin–Rardin–Campbell 1990 ; Yannakakis 1991 ; Fiorini–Massar–Pokutta–Tiwary–de Wolf 2012 ; Rothvoss 2011 et 2014 ; Razborov 1985 ; Razborov–Rudich 1997 ; Megiddo–Papadimitriou 1991 ; Bennett 1973 ; Coppersmith–Grossman 1975 ; Valiant–Vazirani 1986 ; Williams 2014.

Nouvelles ici (voir le CSV d'attente) : Ostrowski 1921 ; Grigoriev–Podolskii 2018 ; Golan 1999 ; He–O'Donnell 2024 et Gay–He–Kocurek–O'Donnell 2025 (déjà au registre maître).
