# C2 sous μ_{4/9} : le lemme 3.6 de Banakh et Michno et KKL sous loi biaisée

Relevé du bibliothécaire, 3 décembre 2026. Non audité. Source principale : Banakh 2026 (Banakh et Michno, « Boolean PCSPs through the lens of Fourier Analysis », arXiv 2604.22742, v2 du 29 octobre 2026). Source secondaire : O'Donnell 2014 (copie locale de `bibliotheque/02-fonctions-booleennes-et-circuits/`, édition en ligne datée 2021). Les numéros de page sont ceux du PDF.

## Questions et réponses

**Le lemme 3.6 et le corollaire 3.8 valent-ils sous μ_{4/9} ?** Oui. Le lemme vaut pour toute famille de lois « raisonnable » ; la proposition 3.7 dit que μ_p l'est pour tout p ∈ (0,1). Le corollaire 3.8 est énoncé pour μ_p, p ∈ (λ, 1−λ), avec des constantes qui ne dépendent que de (λ, δ). La preuve de l'annexe A n'emploie ni Fourier, ni hypercontractivité, ni p = 1/2.

**Une variante de C2 sous μ_{4/9} suffit-elle au théorème 9 ?** Seulement avec une hypothèse de plus. La borne I^{(4/9)}[f] ≤ K ne donne une coordonnée influente que si la variance de f sous μ_{4/9} est minorée. KKL sous loi biaisée (O'Donnell 2014, §10.3, p. 294) dépend de I[f]/Var[f]. Sous la loi uniforme, le pliage donne Var = 1/4 gratuitement ; sous μ_{4/9}, non. Le carnet a déjà μ_{4/9}(f) ≥ 1/5 (lemme 2 du cycle 82). Il lui manque une majoration μ_{4/9}(f) ≤ 1 − η, la même lacune que celle de la variante de Shapley.

**Le théorème 3.4 exige-t-il une coordonnée influente sous la loi uniforme ?** Non. La condition 2-à-1 aléatoire ne fait intervenir aucune loi : Sel est une application quelconque. Une sélection par l'influence sous μ_{4/9} convient, à condition d'employer le même p = 4/9 pour f et pour tous ses mineurs.

## Ce que le carnet savait déjà

| Requête | Ce qu'elle a rendu |
|---|---|
| `memoire.py mots "KKL biaisée"` | Aucune fiche ne contient les deux mots. Les plus proches sont la fiche `2026-12-02-influence-bornee-suffit-pour-le-cas-16` et la famille 186 (seuils, Friedgut 1996, Kahn 1988 « à verser »). |
| `mots_sens.py` « Le lemme de préservation de l'influence vaut-il sous une loi biaisée μ_p avec p différent de 1/2 ? » | Famille 186, puis la fiche du 2 décembre ; le reste porte sur d'autres sujets (familles 125, 078, 298…). |
| `mots_sens.py` « KKL sous loi biaisée : une influence totale bornée donne-t-elle une coordonnée influente si la fonction est presque constante ? » | La fiche du 2 décembre en tête (mots 1, sens 1), puis la famille 186. Aucune fiche n'énonce KKL sous μ_p. |

Lus en entier ou sur les passages utiles : `laboratoire/01_PROBLEM/cycle-0082/spec.md` ; `laboratoire/05_PROOFS/CRITICISM/CYC-0082-reponse.md` (théorème 9, objection 4) ; la section « Suite » de la fiche du 2 décembre ; `C2-influence-sources.md` (§2.1, §3.2, §4) ; `CYC-0082-sources.md` (§1.2 à §1.5) ; l'audit du cycle 82, point d ; le brouillon `05_PROOFS/DRAFTS/CYC-0082.md`, lemme 2 et ligne 160.

Le carnet savait déjà : l'énoncé du lemme 3.6, la définition des lois raisonnables, la proposition 3.7 et le corollaire 3.8, tous relevés par le bibliothécaire du cycle 82. Il savait aussi que le lemme 2 du cycle 82 donne μ_q(f) ≥ 1/5 pour q ∈ [4/9, 1/2], et que la majoration μ_p(f) ≤ 4/5 manque pour les symétries non croissantes (audit, point d). Il ignorait : la forme exacte de KKL sous loi biaisée, sa dépendance en p et en Var[f], et le fait que la preuve du lemme 3.6 n'emploie aucun outil propre à p = 1/2. Le dossier `CYC-0082-sources.md` écrit aussi (§1.4, dernier paragraphe) que la définition exclut « les lois produit non symétriques ». Le texte dit en fait que la symétrie exclut les lois produit qui pondèrent les coordonnées selon leur rôle, comme pour les fonctions unates. Une loi μ_p de biais commun est symétrique.

## 1. Énoncés relevés dans Banakh 2026

### 1.1 Influence (§2, p. 9)

Définition : pour f : {0,1}ⁿ → ℝ, « InfΩ_i[f] = E_{x∼Ω}[(f(x) − f(x⊕i))²] ». Pour f booléenne, c'est la probabilité qu'inverser xᵢ change la valeur. L'influence totale est IΩ[f] = Σᵢ InfΩ_i[f]. Inf^{(p)}_i abrège Inf^{μ_p}_i. Sans loi précisée, Inf_i désigne la loi uniforme μ_{1/2}.

Traduction : pour f à valeurs dans {0,1}, Inf^{(p)}_i[f] = Pr_{x∼μ_p}[f(x) ≠ f(x⊕i)]. C'est la convention de la spécification du cycle 82.

### 1.2 Lois raisonnables (§3.3, p. 17 et 18)

« Reasonable distributions », p. 17 : une famille Ω = {Ωₙ} est raisonnable si elle vérifie :
1. **symétrie** : Ωₙ(x) ne dépend que de |x| ;
2. **compatibilité avec le tiré en arrière** : il existe C > 0 tel que PBΩ(x) ≥ C·Ω(x) pour tout x ∈ {0,1}²ⁿ de poids pair ;
3. pour tout ε > 0, il existe [α, β], λ ∈ (0,1) et N tels que, pour n ≥ N, la masse des poids dans [αn, βn] vaut au moins 1 − ε, et la famille vérifie la **platitude** (chaque couche pèse moins que ε), la **régularité** (Ωₙ(k±1)/Ωₙ(k) ∈ (λ, 1/λ)) et la **cohérence** (Ω_{n±1}(k)/Ωₙ(k) ∈ (λ, 1/λ)).

Lois exclues, p. 18 : la platitude exclut les lois portées par une tranche du cube. La symétrie exclut « product distributions that weight coordinates by semantic role ».

**Proposition 3.7 (§3.4, p. 18).** « The family of distributions µp […] is reasonable for every p∈(0,1) », de même que la loi de Shapley Φ.

Preuve pour μ_p (p. 19) : la symétrie est immédiate. La régularité et la cohérence valent avec [α, β] = [0, 1] et λ = min(p, 1−p). La platitude vient de Stirling, avec une masse de couche en O(1/√n). La compatibilité vaut avec une constante C universelle, à l'aide de l'inégalité k^k(n−k)^{n−k}/nⁿ ≥ p^k(1−p)^{n−k}. **Aucune étape ne suppose p = 1/2.**

### 1.3 Lemme 3.6 (§3.3, p. 18 ; preuve en annexe A, p. 42 à 49)

**Lemma 3.6 (Influence Preservation Lemma).** Soit Ω une famille raisonnable et δ > 0. Il existe « constants N,γ,τ >0 depending only on (Ω,δ) » telles que, pour toute f : {0,1}²ⁿ → {0,1} avec 2n ≥ N et Σᵢ InfΩ_i[f] ≤ γ·(2n), on ait, pour tout i : si InfΩ_i[f] ≥ δ, alors Pr_π[InfΩ_{π(i)}[f^π] ≥ τ] ≥ τ, où π : [2n] → [n] est une application 2-à-1 tirée uniformément.

**Ce qu'emploie la preuve (annexe A, lu en entier).** Les affirmations A.1 et A.2 et les lemmes A.3, A.4 et A.5 n'utilisent que les propriétés de la définition : la symétrie, la compatibilité (lemme A.5), la platitude, la régularité et la cohérence (A.1 à A.4). On trouve aussi la majoration Pr[X ≥ E[X]/2] ≥ E[X]/2. La preuve est combinatoire : elle ne contient ni base de Fourier, ni hypercontractivité, ni symétrie x ↦ ¬x, ni valeur p = 1/2. L'hypercontractivité n'apparaît qu'à l'annexe B (théorème B.6, d'après Dinur, Friedgut, Kindler et O'Donnell), qui sert aux seuils polynomiaux du §4, pas au lemme 3.6.

### 1.4 Corollaire 3.8 (§3.4, p. 20)

Phrase qui le précède : « in the µp instance the constants γ,τ,N weaken as p approaches 0 or 1 ». Les auteurs remplacent donc la dépendance en Ω par un λ > 0 tel que p ∈ (λ, 1−λ).

**Corollary 3.8 (Cube Influence Preservation).** Soit λ ∈ (0, 1/2) et δ > 0. Il existe N = N(λ, δ), γ = γ(λ, δ) > 0 et τ = τ(λ, δ) > 0 tels que, pour tout p ∈ (λ, 1−λ) et toute f : {0,1}²ⁿ → {0,1} avec 2n ≥ N et I^{(p)}[f] ≤ γ·(2n), on ait : si Inf^{(p)}_i[f] ≥ δ, alors Pr_π[Inf^{(p)}_{π(i)}[f^π] ≥ τ] ≥ τ.

Constantes : non explicites, ni dans le lemme ni dans le corollaire. Pour p = 4/9, on peut prendre λ = 1/3, par exemple. Les constantes dépendent alors de δ seulement.

### 1.5 Condition 2-à-1 aléatoire et théorème 3.4 (§3.2, p. 16)

**Définition (Random 2-to-1 hardness condition).** Un minion M la vérifie s'il existe C, τ > 0 et une application Sel qui associe à chaque f ∈ M une partie de ses coordonnées, avec |Sel(f)| ≤ C et, en arité paire 2n, Pr_π[π(Sel(f)) ∩ Sel(f^π) ≠ ∅] ≥ τ.

**Theorem 3.4 (Based on [BGS23]).** « If Pol(A,B) satisfies the random 2-to-1 condition, then PCSP(A,B) is NP-hard, assuming the Rich 2-to-1 Conjecture. » BGS23 est l'article de Brakensiek, Guruswami et Sandeep, clé Brakensiek 2021 au registre.

Ni la condition ni le théorème ne nomment une loi. Seule la sélection Sel compte.

### 1.6 Usage de la loi biaisée dans les applications

- **Recette, p. 18** : (1) choisir une famille raisonnable, « typically µp or Φ » ; (2) montrer que l'influence totale de chaque symétrie est petite sous Ω ; (3) montrer que le nombre de coordonnées influentes sous Ω est borné. On sélectionne ensuite les coordonnées influentes, et le théorème 3.4 conclut.
- **Proposition 4.5 (§4.1, p. 22 et 23)** : « Suppose that p∈(0,1) ». Pour un minion de seuils polynomiaux de degré k avec max_i Inf^{(p)}_i[f] ≥ δ, on pose Sel(f) = {i : Inf^{(p)}_i[f] ≥ τ} si ar(f) ≥ N, et Sel(f) = [ar(f)] sinon, avec τ ≤ δ. Les constantes viennent du corollaire 3.8 au même p. La preuve conclut par : τ ≤ Pr[Inf^{(p)}_{π(i)}[f^π] ≥ τ] ≤ Pr[π(i) ∈ Sel(f^π)].
- **Théorème 1.1 (p. 6)** : l'hypothèse est « ∃p,δ>0 » avec max_i Inf^{(p)}_i[f] ≥ δ pour toute f. Un biais p ≠ 1/2 est donc admis dans le résultat principal.
- **Mise en garde, §5, p. 28** : « every function f might have its “own” p witnessing an influential coordinate; then the Cube Influence Preservation cannot be applied ». Pour cette raison, la preuve du cas unate sélectionne les coordonnées influentes pour beaucoup de valeurs de p.

## 2. KKL sous loi biaisée (O'Donnell 2014)

**Loi uniforme, §9.6, p. 267.** « KKL Edge-Isoperimetric Theorem » : pour f : {−1,1}ⁿ → {−1,1} non constante, avec Ĩ[f] = I[f]/Var[f] ≥ 1, MaxInf[f] ≥ (9/Ĩ[f]²)·9^{−Ĩ[f]}. C'est le maillon du théorème 9.

**Espaces produits quelconques, §10.3, p. 294.** « KKL Isoperimetric Theorem for general product space domains » : dans le cadre du théorème d'hypercontractivité générale, où chaque issue a une probabilité au moins λ, et pour f à valeurs dans {−1,1}, non constante, avec Ĩ[f] = I[f]/Var[f] ≥ 1, on a MaxInf[f] ≥ (1/Ĩ[f]²)·(9/λ)^{−Ĩ[f]}. Conséquence énoncée : MaxInf[f] ≥ Ω(1/log(1/λ))·Var[f]·(log n)/n. Pour μ_p, λ = min(p, 1−p) ; pour p = 4/9, 9/λ = 81/4.

**Normalisation (§8.3, proposition 8.24, p. 214).** Pour une fonction à valeurs ±1, Infᵢ[f] = 2·Pr[f(x) ≠ f(x avec xᵢ retiré au hasard)]. `[Calcul du bibliothécaire, à auditer]` Posons g = (−1)^f pour f à valeurs dans {0,1}. La coordonnée retirée change avec probabilité 2p(1−p), et la valeur change exactement quand x est pivot. On obtient Inf^{OD}_i[g] = 4p(1−p)·Inf^{(p)}_i[f] (convention de Banakh 2026) et Var[g] = 4v, où v = μ_p(f)(1 − μ_p(f)). Pour p = 4/9 :

Ĩ = (20/81)·I^{(4/9)}[f]/v, et MaxInf^{(4/9)}[f] ≥ (81/80)·Ĩ⁻²·(4/81)^{Ĩ}.

**Attributions (notes d'O'Donnell).** §9.7, p. 281 : la version isopérimétrique a été démontrée explicitement par Talagrand (Talagrand 1994), qui « also treated the p-biased case ». §8.7, p. 245 : Talagrand a démontré KKL dans le cadre p-biaisé ; Friedgut et Kalai (Friedgut 1996) obtiennent des résultats voisins à partir de Bourgain, Kahn, Kalai, Katznelson et Linial (Bourgain 1992), qui traitent les espaces produits généraux. Talagrand 1994 n'a pas été relu ici.

**Ce que citent Banakh et Michno.** Ils ne citent pas KKL sous μ_p explicitement. P. 27, ils énoncent le théorème des juntes de Friedgut (Friedgut 1998) sous μ_p, p ∈ [λ, 1−λ], d'après O'Donnell 2014, §10.3. P. 28, ils renvoient à Kahn 1988 et Friedgut 1996 : une fonction proche d'une junte a une coordonnée influente sous la même loi.

## 3. Verdict

**La variante sous μ_{4/9} suffit à condition que les symétries aient, en plus, une variance minorée sous μ_{4/9}.** Concrètement, il faut μ_{4/9}(f) ≤ 1 − η pour toute symétrie pliée et idempotente f, avec η > 0 fixé. Il faut aussi que la sélection emploie le même p = 4/9 pour toutes les symétries. La minoration μ_{4/9}(f) ≥ 1/5 est déjà dans le carnet (lemme 2 du cycle 82).

Fondement, maillon par maillon :

1. **Préservation de l'influence : tient telle quelle.** Le corollaire 3.8 vaut pour p = 4/9 ∈ (1/3, 2/3), sans hypothèse de variance. Passages : proposition 3.7 (p. 18) et corollaire 3.8 (p. 20). La preuve du lemme 3.6 (annexe A) n'utilise pas p = 1/2.
2. **Sélection et théorème 3.4 : tiennent tels quels.** La condition 2-à-1 aléatoire ne fait intervenir aucune loi (p. 16). La proposition 4.5 la vérifie avec Sel défini par Inf^{(p)}, p ∈ (0,1) quelconque (p. 22 et 23). `[Inférence déjà faite au cycle 82]` Sa preuve n'emploie la forme de seuil polynomial qu'à travers deux faits : l'influence totale au plus γ·arité et le nombre borné de coordonnées τ-influentes. Une borne I^{(4/9)}[f] ≤ K donne les deux : γ·2n ≥ K dès 2n ≥ K/γ, et |Sel(f)| ≤ K/τ. Le seul piège signalé par la source est p. 28 : un p propre à chaque fonction. Un p fixé à 4/9 l'évite.
3. **Coordonnée influente : c'est là que la variante ne suffit pas seule.** KKL sous μ_p (O'Donnell 2014, p. 294) minore MaxInf par une fonction décroissante de Ĩ = I/Var. Une borne I^{(4/9)}[f] ≤ K ne borne Ĩ que si v = μ_{4/9}(f)(1 − μ_{4/9}(f)) est minorée. Sous la loi uniforme, le pliage f(¬x) = ¬f(x) donne μ_{1/2}(f) = 1/2 et v = 1/4 : c'est pourquoi le théorème 9 n'a pas besoin de cette hypothèse. Sous μ_{4/9}, le pliage relie seulement μ_{4/9}(f) = 1 − μ_{5/9}(f). `[Inférence]` Une fonction presque constante sous μ_{4/9} peut avoir une influence biaisée totale bornée et toutes ses influences petites. Sans minoration de la variance, la chaîne n'a donc pas de point de départ. Le carnet ne sait pas si une telle symétrie existe.
4. **Sous la condition, la constante.** `[Calcul du bibliothécaire, à auditer]` Si μ_{4/9}(f) ∈ [1/5, 4/5], alors v ≥ 4/25 et Ĩ ≤ (125/81)·K. On obtient MaxInf^{(4/9)}[f] ≥ δ₄/₉(K) = (81/80)·(81/(125K))²·(4/81)^{125K/81} > 0. Avec cette valeur de δ et λ = 1/3, le corollaire 3.8, la recette de la proposition 4.5 et le théorème 3.4 donnent la NP-difficulté sous Rich 2-to-1, comme dans le théorème 9.

Énoncé conditionnel qui en résulte, non démontré ici : **s'il existe K et η > 0 tels que toute symétrie pliée et idempotente f vérifie I^{(4/9)}[f] ≤ K et μ_{4/9}(f) ≤ 1 − η, alors le minion vérifie la condition 2-à-1 aléatoire.** La seconde hypothèse est la lacune déjà nommée par l'audit du cycle 82 (point d) pour la variante de Shapley : par le pliage, elle équivaut à μ_{5/9}(f) ≥ η, hors du domaine du lemme 2.

## 4. Ce qui reste à vérifier

- **Le calcul de normalisation** de la section 2, entre O'Donnell et Banakh et Michno (facteur 4p(1−p) sur les influences, facteur 4 sur la variance), et la constante δ₄/₉(K). À auditer.
- **La majoration μ_{4/9}(f) ≤ 1 − η** pour toutes les symétries, ou un contre-exemple : une suite de symétries presque constantes égales à 1 sous μ_{4/9}. Aucune source lue ne la donne. C'est la condition (M) de `C2-influence-sources.md`, §4.
- **La comparaison entre C2 uniforme et sa variante sous μ_{4/9}.** Aucune source lue ne dit que l'une entraîne l'autre. La critique du cycle 82 mesure qu'un biais peut augmenter l'influence totale de certaines symétries (sous μ_{1/10}).
- **Talagrand 1994** n'a pas été relu. L'énoncé de KKL biaisé retenu ici est celui d'O'Donnell 2014, p. 294, dont la preuve est renvoyée à l'exercice 9.29 et au théorème 10.26.
- **L'annexe E** (preuve du théorème 3.4) n'a toujours pas été relue. Elle n'est pas nécessaire pour ce verdict, puisque la condition ne nomme aucune loi.
- **Mode de lecture.** La version HTML d'arXiv n'existe ni pour la v2 ni pour la v1 (erreur 404). Le PDF a été lu en ligne par l'outil de lecture web, qui en a conservé une copie dans le dossier temporaire de la session, hors du projet. Le texte a été extrait par PDFKit, sans rendu des formules : les formules recopiées ici ont été reconstituées à partir du texte extrait et sont à confronter au PDF.

## Sources

- Banakh 2026 : D. Banakh, K. Michno, « Boolean PCSPs through the lens of Fourier Analysis », [arXiv 2604.22742](https://arxiv.org/abs/2604.22742), v2. **[lu]** §2 (p. 9 et 10), §3.2 à §3.4 (p. 16 à 20), §4.1 (proposition 4.5, p. 22 et 23), §5 (p. 27 et 28), annexe A (p. 42 à 49).
- O'Donnell 2014 : R. O'Donnell, *Analysis of Boolean Functions*, Cambridge University Press, [arXiv 2105.10386](https://arxiv.org/abs/2105.10386) ; copie locale. **[lu]** proposition 8.24 (p. 214), notes du §8.7 (p. 245), §9.6 (p. 267), notes du §9.7 (p. 281), §10.3 (p. 294).
- Kahn 1988 : J. Kahn, G. Kalai, N. Linial, « The influence of variables on Boolean functions », FOCS 1988. **[cité]** d'après O'Donnell 2014.
- Talagrand 1994 : M. Talagrand, « On Russo's approximate zero-one law », *Annals of Probability* 22(3). **[cité, non relu]** d'après O'Donnell 2014, p. 245 et 281.
- Bourgain 1992 : J. Bourgain, J. Kahn, G. Kalai, Y. Katznelson, N. Linial, KKL dans les espaces produits généraux. **[cité, non relu]** d'après O'Donnell 2014, p. 245.
- Friedgut 1996 : E. Friedgut, G. Kalai, « Every monotone graph property has a sharp threshold ». **[cité]** d'après Banakh 2026, p. 28, et O'Donnell 2014, p. 245.
- Friedgut 1998 : E. Friedgut, « Boolean functions with low average sensitivity depend on few coordinates ». **[cité]** d'après Banakh 2026, p. 27.
- Brakensiek 2021 : J. Brakensiek, V. Guruswami, S. Sandeep, « Conditional dichotomy of Boolean ordered promise CSPs » (BGS23 chez Banakh et Michno). **[cité]** d'après Banakh 2026, p. 16.
