<!-- CYC-0087 · rédacteur (phase 6) · 2026-12-07 · modèle claude-opus-5-5 · contexte neuf, distinct des explorateurs, du bibliothécaire, de la seconde recherche et de la direction · lus : 01_PROBLEM/cycle-0087/spec.md et carte.md, 03_EXPLORATION/CYC-0087-confrontation.md, CYC-0087-A.md, -B.md, -C.md, 02_LITERATURE/CYC-0087-litterature.md, CYC-0087-recherche-c.md, 06_LEAN/CYC-0087/cible.lean.txt et cible-explication.md, programmes des explorateurs (lus et rejoués, non modifiés), modèle de forme 05_PROOFS/DRAFTS/CYC-0086.md · non lus : notes-direction.md (au-delà de l'en-tête), memoire/evaluation/, dossier Médias · aucune opération git, aucun téléchargement, aucune recherche web -->

# CYC-0087 · Démonstration · Degré des réfutations algébriques de la 3-coloration sur les graphes de Mycielski généralisés des cycles impairs

## Questions et réponses

**Le degré d'une réfutation de la 3-coloration de G_{k,r} croît-il sans borne ?** Pas sur 𝔽₂ : pour tous k, r ≥ 1, le degré vaut exactement 3, pour le Nullstellensatz comme pour le calcul polynomial (théorème 1, démontré). Sur ℚ, la question reste ouverte. On sait seulement que le degré est compris entre 3 et min(2k + 4, r + 5), et qu'il vaut au plus 5 quand r ≤ 2.

**Pourquoi la caractéristique 2 est-elle si facile ?** Une somme de relations locales de degré 3, à coefficients entiers, vaut exactement 2T(C₀) − (2k + 1), où T(C₀) compte les pas « montants » d'une coloration le long du cycle de base. Modulo 2, cette quantité vaut 1, ce qui donne la réfutation. Sur ℚ, la même identité dit seulement que T(C₀) vaudrait k + ½. Pour conclure, il faut un argument de parité, et cet argument coûte un degré qui dépend de la longueur.

**Qu'est-ce qui reste ouvert ?** Le lemme L(d) (§ 3) : existe-t-il, sur la diagonale G_{k,k−1}, des fonctionnelles duales (designs) de degré d arbitrairement grand quand k grandit ? Tout design de degré au moins 3 sur ℚ doit diviser par 2 (obstruction 2-adique). En caractéristique 3, un troisième mécanisme donne le degré 5 sur les petits cas. Ce cycle le borne par 4r + 7, uniformément en k, mais ne l'explique pas.

## Ce que le carnet savait déjà

**Requêtes reprises du dossier de littérature** (`02_LITERATURE/CYC-0087-litterature.md`, § 1). Quatre questions par le sens et sept requêtes par les mots : « Nullstellensatz degré coloration », « Mycielski », « maille impaire », « calcul polynomial degré », « Kneser Borsuk », « plan projectif », ainsi qu'une recherche plein texte sur « nullstellensatz ». Elles ont rendu :
- la fiche de cadrage T3 ([blocage de la borne qui tombe quand le système monte d'un cran](../../../fiches/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md)) ;
- la veille pequalnp du 6 décembre et son témoin : G_{3,2} « indécidé » au degré 4, réfuté au degré 5 ;
- la fiche Kneser.

Le carnet n'avait ni la caractérisation du degré un sur 𝔽₂ (De Loera, Hillar, Malkin et Omar 2010), ni la structure projective de G_{k,r}, ni aucun design du Nullstellensatz.

**Requêtes reprises de la seconde recherche** (`02_LITERATURE/CYC-0087-recherche-c.md`). Cinq questions par le sens, huit requêtes par les mots (« graphe de transfert », « bipartition », « design Nullstellensatz », « sac à dos », « Tseitin modulo », « enroulement », …). Rendu : rien sur un graphe d'états, ni sur un design de degré 2, ni sur l'enroulement d'une coloration.

**Requêtes du rédacteur** (index `~/.cache/second-cerveau/pnp`, k = 10, le 7 décembre 2026) :

| Requête | Rendu utile |
|---|---|
| Sens : « Un certificat du Nullstellensatz de degré borné peut-il exister sur un corps et pas sur un autre pour la même famille de graphes ? » | Fiche T3 (rang 1) ; méthode polynomiale ; [le degré du certificat croît avec le cercle](../../../fiches/2026-11-29-le-degre-du-certificat-croit-avec-le-cercle.md) (rang 3, lue en tête) : une minoration linéaire pour un autre certificat (inclusion-exclusion sur des cercles de lampes), sans dépendance au corps ; veilles OpenAI 316, 379, 009 et 157, hors sujet. Rien sur l'écart entre caractéristiques. |
| Sens : « Une somme alternée de relations locales le long d'un cycle impair donne-t-elle une réfutation algébrique de degré constant ? » | Veille OpenAI 313 (rang 1). Sa question « Pourquoi l'ancre binaire doit-elle être nulle sur une orbite de longueur impaire ? » repose sur le même ressort : une somme le long d'un cycle impair laisse un terme compté un nombre impair de fois. L'objet est autre et la fiche n'est pas employée. Veilles 005 et 320, hors sujet. |
| Mots : `memoire.py mots "Mycielski degré"` | Fiche T3 ; veille pequalnp du 6 décembre. |
| Mots : `memoire.py mots "transfert colonne biparti"` | Familles 126 et 165, hors sujet. |

Bilan : le carnet fournissait le témoin de pequalnp et la fiche de cadrage. Tout le reste vient du cycle : explorations A, B et C, bibliothécaire, seconde recherche. Chaque énoncé ci-dessous a été redémontré par le rédacteur, et chaque attribution dit d'où vient l'idée.

## 0 · Conventions

**Graphe.** n = 2k + 1 ; les sommets du cycle de base sont v ∈ ℤ/n. G = G_{k,r} = M_r(C_n) a pour sommets les couples (v, i), avec 0 ≤ i ≤ r, et le sommet z. Il a trois sortes d'arêtes :
- les arêtes de base (v, 0)(v + 1, 0) ;
- les arêtes croisées (v, i)(v ± 1, i + 1), pour 0 ≤ i < r ;
- les arêtes de sommet z(v, r).

La **colonne** m est l'ensemble {(m, i) : 0 ≤ i ≤ r}. Deux sommets d'une même colonne ne sont jamais adjacents.

**Codage.** Couleurs a ∈ ℤ/3 = {0, 1, 2}. Elles correspondent aux couleurs 1, 2, 3 de l'énoncé, et a + 1 se calcule modulo 3. Les axiomes sont :
- S_u = X_u − 1, avec X_u = x_{u,0} + x_{u,1} + x_{u,2} ;
- U = x_{u,a}x_{u,b}, pour a ≠ b ;
- A_{uv,a} = x_{u,a}x_{v,a}, pour uv une arête ;
- B = x_{u,a}² − x_{u,a}.

I_d désigne l'ensemble des Σ g_p·p avec deg(g_p·p) ≤ d, et I_d^ℤ la même chose avec des g_p à coefficients entiers. « f ∈ I_d » veut dire que f a un certificat de degré d.

**Lemme 0 (réduction multilinéaire).** Pour tout monôme μ de degré e, μ − ML(μ) est une combinaison entière de multiples de (B) de degré ≤ e. Ici ML remplace chaque x² par x. *Preuve :* x^j·μ' = (x² − x)·x^{j−2}·μ' + x^{j−1}·μ', puis on récurre sur l'exposant. [démontré]

**Pas montant et marches.** Pour deux sommets u, v, on pose :
- s(u, v) = Σ_a x_{u,a}·x_{v,a+1}. C'est l'orientation de la cible Lean. Sur une coloration propre et une arête uv, s(u, v) = 1 si c(v) = c(u) + 1, et 0 si c(v) = c(u) − 1.
- ρ(u, v) = s(u, v) − s(v, u). On a exactement ρ(v, u) = −ρ(u, v), comme polynômes.

Pour une marche fermée W = (w₀, …, w_{L−1}), indices modulo L, on pose T(W) = Σ_j s(w_j, w_{j+1}). Le cycle de base est C₀ = ((0, 0), (1, 0), …, (n − 1, 0)), et T(C₀) = Σ_v Σ_a x_{(v,0),a}·x_{(v+1,0),a+1}.

**Statuts.**
- [démontré] : preuve complète écrite ici.
- [démontré + calcul fini] : une étape est un calcul fini et exact, dont le certificat est imprimé et vérifié par développement.
- [calculé] : valeur obtenue par un rang, avec le corps indiqué.
- [esquisse], [ouvert].

## 1 · Théorème 1 : d_NS = d_PC = 3 sur 𝔽₂

**Théorème 1.** Pour tous k, r ≥ 1 et tout corps F de caractéristique 2, d_NS^F(G_{k,r}) = d_PC^F(G_{k,r}) = 3. [démontré]

### 1.1 Minorant : aucun graphe n'a de réfutation de degré 2, sur aucun corps (C § 1 ; aussi A D2, B D1)

**Lemme 1.1 (une famille de designs de degré 2).** Soient G un graphe et F un corps quelconques. Soit ℓ une fonction qui donne une valeur ℓ(v : a) ∈ F à chaque sommet v et chaque couleur a, avec Σ_a ℓ(v : a) = 1 pour tout v. On oriente chaque arête de façon arbitraire, u → v. On définit une forme linéaire L_ℓ sur les polynômes de degré ≤ 2 par ses valeurs sur les monômes :
- L(1) = 1 et L(x_{v,a}) = L(x_{v,a}²) = ℓ(v : a) ;
- L(x_{v,a}x_{v,b}) = 0 pour a ≠ b ;
- L(x_{u,b}x_{v,a}) = ℓ(u : b)·ℓ(v : a) si u ≠ v ne sont pas adjacents ;
- L(x_{u,b}x_{v,a}) = M[b][a] pour une arête orientée u → v.

M est la matrice 3 × 3 à diagonale nulle, de sommes de lignes R_b = ℓ(u : b) et de sommes de colonnes C_a = ℓ(v : a) :

  M = [[0, 0, R₀], [C₀ + C₁ − R₂, 0, R₁ − C₀ − C₁ + R₂], [R₂ − C₁, C₁, 0]].

Alors L_ℓ(1) = 1 et L_ℓ s'annule sur I₂, pour G et F quelconques.

*Preuve.*
1. *La matrice.* La diagonale de M est nulle.
   - Lignes : 0 + 0 + R₀ = R₀ ; C₀ + C₁ − R₂ + R₁ − C₀ − C₁ + R₂ = R₁ ; R₂ − C₁ + C₁ = R₂.
   - Colonne 0 : (C₀ + C₁ − R₂) + (R₂ − C₁) = C₀. Colonne 1 : C₁.
   - Colonne 2 : R₀ + R₁ − C₀ − C₁ + R₂ = 1 − C₀ − C₁ = C₂, car Σ R = Σ C = 1.
2. *Annulation.* Un multiple g·p de degré ≤ 2 est une combinaison de termes c·μ·p, avec deg μ + deg p ≤ 2. Il suffit de vérifier L(μ·p) = 0 sur ces produits.
   - (B), multiplicateur constant : L(x²) − L(x) = 0.
   - (U), multiplicateur constant : la valeur est 0 par définition.
   - (A), multiplicateur constant : L(x_{u,a}x_{v,a}) = M[a][a] = 0.
   - (S), multiplicateur constant : L(S_v) = Σ_a ℓ(v : a) − 1 = 0.
   - (S), multiplicateur x_{u,b}, avec u ≠ v non adjacents : Σ_a ℓ(u : b)·ℓ(v : a) − ℓ(u : b) = 0.
   - (S), multiplicateur x_{u,b}, pour une arête u → v : Σ_a M[b][a] − ℓ(u : b) = R_b − R_b = 0. Pour une arête v → u, on trouve la somme de la colonne b, soit ℓ(u : b) − ℓ(u : b) = 0.
   - (S), multiplicateur x_{v,b} (même sommet) : L(x_{v,b}²) + Σ_{a≠b} L(x_{v,b}x_{v,a}) − L(x_{v,b}) = ℓ(v : b) + 0 − ℓ(v : b) = 0. ∎

Avec ℓ(v : a) = [a = 0], on retrouve la matrice de C et de B : M[0][2] = M[1][0] = 1, M[1][2] = −1 et 0 ailleurs.

**Corollaire 1.2 (Nullstellensatz).** d_NS^F(G) ≥ 3 pour tout graphe G et tout corps F. *Preuve :* si 1 = Σ g_p·p avec deg(g_p·p) ≤ 2, on applique L_ℓ et on obtient 1 = 0. [démontré]

**Corollaire 1.3 (calcul polynomial).** d_PC^F(G) ≥ 3 pour tout graphe G et tout corps F. [démontré]

*Preuve.* On montre, par récurrence sur une dérivation de degré ≤ 2, que chaque ligne q vérifie L_ℓ(q) = 0 pour **toutes** les fonctions ℓ admissibles. Comme L_ℓ(1) = 1, la ligne 1 n'apparaît jamais.
- Axiomes et combinaisons linéaires : c'est le lemme 1.1.
- Produit x·q : il n'est de degré ≤ 2 que si deg q ≤ 1. Écrivons q = c + Σ c_{v,a}x_{v,a}. L'hypothèse dit c + Σ c_{v,a}ℓ(v : a) = 0 pour tout point ℓ de l'espace affine 𝒜 = {Σ_a ℓ(v : a) = 1 ∀v}.
  - Dans les coordonnées (S_v, x_{v,1}, x_{v,2})_v, on a x_{v,0} = S_v + 1 − x_{v,1} − x_{v,2}. On écrit donc q = c' + Σ_v d_v S_v + Σ_v Σ_{a=1,2} e_{v,a}x_{v,a}.
  - Sur 𝒜, les S_v sont nuls et les x_{v,1}, x_{v,2} sont libres. Tester en 0 et aux vecteurs de base donne c' = 0 et e = 0, sur tout corps, 𝔽₂ compris.
  - Donc q = Σ d_v S_v, puis x·q = Σ d_v·x·S_v, que tout L_ℓ annule par le lemme 1.1. ∎

La preuve de C (§ 1) invoquait le rang 5 du système d'incidence d'un 6-cycle biparti. La formule explicite de M ci-dessus remplace cet argument de rang.

### 1.2 Majorant : l'identité entière (C § 2 à § 5, orientation de la cible Lean)

**Lemme 1.4 (E1, une arête).** Pour toute arête uv :

  E1(u, v) := s(u, v) + s(v, u) − 1 = Σ_a x_{u,a}·S_v + S_u − Σ_a A_{uv,a}.

C'est une identité exacte dans ℤ[x], de degré ≤ 2, qui n'emploie que (S) et (A). [démontré]

*Preuve.*
- Σ_a x_{u,a}·S_v + S_u = X_uX_v − X_u + X_u − 1 = Σ_{a,b} x_{u,a}x_{v,b} − 1.
- On retire les termes a = b, qui forment Σ_a A_{uv,a}.
- Il reste les termes b = a + 1, qui forment s(u, v), et les termes b = a − 1, qui forment Σ_a x_{u,a}x_{v,a−1} = s(v, u). ∎

**Lemme 1.5 (E2, un 2-chemin).** Soient uv et vw deux arêtes. On ne suppose pas u ≠ w. On pose :

  Φ(u, w) = Σ_a x_{u,a}x_{w,a} + 2 Σ_a x_{u,a}x_{w,a−1}.

Alors, dans ℤ[x] :

  E2(u, v, w) := s(u, v) + s(v, w) − Φ(u, w)
   = − s(u, v)·S_w − s(v, w)·S_u + Φ(u, w)·S_v + Σ_{a,c} κ₁(c − a)·x_{w,c}·A_{uv,a} + Σ_{a≠c} κ₂(c − a)·x_{u,a}·A_{vw,c},

avec κ₁(0) = −1, κ₁(1) = 1, κ₁(2) = −2, et κ₂(1) = 1, κ₂(2) = −2. Chaque produit est de degré ≤ 3, et seuls (S) et (A) servent. [démontré]

*Preuve.* On utilise X − S = 1 :
- s(u, v) = s(u, v)X_w − s(u, v)S_w ;
- s(v, w) = s(v, w)X_u − s(v, w)S_u ;
- Φ = ΦX_v − ΦS_v.

Il reste à montrer que R := s(u, v)X_w + s(v, w)X_u − Φ·X_v est égal aux deux sommes en A. On a R = Σ_{a,b,c} coef(a, b, c)·x_{u,a}x_{v,b}x_{w,c}, avec :

  coef(a, b, c) = [b = a + 1] + [c = b + 1] − [c = a] − 2[c = a − 1].

On examine les cas.
- **b ∉ {a, c}.**
  - Si c = a, alors b = a ± 1. Pour b = a + 1 : 1 + 0 − 1 − 0 = 0. Pour b = a − 1 : 0 + 1 − 1 − 0 = 0.
  - Si c = a + 1, alors b = a − 1 : 0 + 0 − 0 − 0 = 0.
  - Si c = a − 1, alors b = a + 1 : 1 + 1 − 0 − 2 = 0.
- **b = a.** Le monôme vaut x_{w,c}·A_{uv,a}, de coefficient [c = a + 1] − [c = a] − 2[c = a − 1] = κ₁(c − a).
- **b = c ≠ a.** Le monôme vaut x_{u,a}·A_{vw,c}, de coefficient [c = a + 1] − 2[c = a − 1] = κ₂(c − a).

L'identité reste vraie pour u = w, puisque c'est une identité de polynômes qu'on spécialise. ∎

Sur une coloration propre, Φ(u, w) vaut 1 si c(w) = c(u), 0 si c(w) = c(u) + 1, et 2 si c(w) = c(u) − 1. C'est la valeur de s(u, v) + s(v, w), qui ne dépend donc pas du milieu v.

**Lemme 1.6 (déformation).** Soient W et W' deux marches fermées de même longueur L, qui ne diffèrent qu'en des positions J deux à deux non consécutives modulo L. On suppose qu'en chaque j ∈ J, W[j] et W'[j] sont deux voisins communs de W[j − 1] = W'[j − 1] et de W[j + 1] = W'[j + 1]. Alors :

  T(W) − T(W') = Σ_{j∈J} [E2(W[j−1], W[j], W[j+1]) − E2(W[j−1], W'[j], W[j+1])] ∈ I₃^ℤ. [démontré]

*Preuve.* Un pas (j, j + 1) touche au plus une position de J. Les pas qui n'en touchent aucune sont communs aux deux marches. Pour j ∈ J, les deux pas qui encadrent j diffèrent de s(W[j−1], W[j]) + s(W[j], W[j+1]) − s(W[j−1], W'[j]) − s(W'[j], W[j+1]). Cette quantité vaut E2(…W[j]…) − E2(…W'[j]…), car les deux termes Φ(W[j−1], W[j+1]) sont identiques et se compensent. ∎

**Lemme 1.7 (chaîne de marches).** Les positions sont j ∈ ℤ/2n. La parité de j est bien définie, puisque 2n est pair. Le sommet de base de la position j est j mod n. On définit :
- W₀[j] = (j mod n, 0), soit le cycle C₀ parcouru deux fois ;
- pour 1 ≤ s ≤ r, W_s[j] = (j mod n, s) si j ≡ s (mod 2), et (j mod n, s − 1) sinon ;
- Z[j] = (j mod n, r) si j ≡ r (mod 2), et z sinon.

Alors :
1. chaque marche est fermée, deux positions consécutives portant deux sommets adjacents ;
2. W_{s−1} et W_s ne diffèrent qu'aux positions de parité s (mod 2), et le lemme 1.6 s'applique ;
3. W_r et Z ne diffèrent qu'aux positions de parité r + 1, et le lemme 1.6 s'applique ;
4. T(W₀) = 2T(C₀) ;
5. T(Z) − n = Σ_{j ≡ r (2)} E1(z, Z[j]). [démontré]

*Preuve.*
1. *Marches.* Deux positions consécutives j, j + 1 ont des sommets de base voisins sur C_n et des niveaux égaux à 0, ou qui diffèrent de 1. Ce sont donc une arête de base ou une arête croisée. Dans Z, une position sur deux porte z et l'autre un sommet du niveau r, et ces deux sommets sont adjacents. Le pas qui passe de 2n − 1 à 0 obéit à la même règle, puisque 2n − 1 et 0 ont des parités différentes et que (2n − 1) mod n = n − 1.
2. *Étape s.*
   - Aux positions de parité s − 1, W_{s−1} et W_s portent tous deux le niveau s − 1.
   - Aux positions j de parité s, W_{s−1} porte le niveau s − 2 (0 si s = 1) et W_s porte le niveau s.
   - Les positions de parité s sont deux à deux non consécutives.
   - Les voisins de j sont (j ± 1, s − 1). Les sommets (j, s − 2) et (j, s) leur sont adjacents tous deux par des arêtes croisées. Pour s = 1, (j, 0) leur est adjacent par une arête de base, et (j, 1) par une arête croisée.
3. *Étape finale.* Aux positions de parité r + 1, W_r porte (j, r − 1) et Z porte z. Les voisins (j ± 1, r) sont adjacents à (j, r − 1) par des arêtes croisées, et à z par des arêtes de sommet.
4. Sur ℤ/2n, la marche W₀ parcourt chaque arête de C₀ deux fois dans le même sens : T(W₀) = 2T(C₀).
5. Les pas de Z vont alternativement de z à un sommet du niveau r, puis de ce sommet à z. On regroupe les deux pas autour de chaque position j ≡ r (mod 2) : T(Z) = Σ_j [s(z, Z[j]) + s(Z[j], z)] = Σ_j [1 + E1(z, Z[j])]. Il y a n telles positions. ∎

**Proposition 1.8 (identité entière, cible Lean).** Pour tous k, r ≥ 1 :

  2T(C₀) − n = Σ_{s=1}^{r} [T(W_{s−1}) − T(W_s)] + [T(W_r) − T(Z)] + Σ_{j ≡ r (2)} E1(z, Z[j]) ∈ I₃^ℤ,

avec un certificat de n·(54r + 61) termes « entier × monôme × axiome », tous de degré ≤ 3. Il n'emploie que (S) et (A). [démontré]

*Preuve.* La somme télescope en T(W₀) − T(Z) + (T(Z) − n) = 2T(C₀) − n, par le lemme 1.7, points 4 et 5. On développe chaque crochet par le lemme 1.6 :
- r + 1 étapes ;
- n positions par étape ;
- deux E2 par position, à 27 termes chacun ;
- n identités E1 de 7 termes. ∎

*Remarques pour le formaliseur.*
- (i) L'imparité de n ne sert pas à l'identité : celle-ci vaut pour tout n ≥ 3, ce que le contrôle confirme pour n = 4, 6, 8. Elle ne sert qu'à la réduction modulo 2. Les marches sont définies position par position, ce qui dispense de l'argument « j et j + n ont des parités opposées » de C.
- (ii) Le format des termes du programme `07_EXPERIMENTS/CYC-0087/redacteur/certificat_lean.py` est exactement celui de la cible : (c, m, (étiquette, u, v, a, b)). Le programme contrôle aussi, terme par terme, les conditions de la cible, y compris le codage de l'adjacence recopié tel quel.

**Pont avec l'orientation de C.** C emploie t(u → v) = Σ_a x_{u,a}x_{v,a−1} = s(v, u). On note T_C(C₀) = Σ_j s(v_{j+1}, v_j) et T(C₀) = Σ_j s(v_j, v_{j+1}). Le lemme 1.4 donne :

  T(C₀) + T_C(C₀) − n = Σ_j E1(v_j, v_{j+1}),

d'où 2T(C₀) − n = −(2T_C(C₀) − n) + 2Σ_j E1(v_j, v_{j+1}). Les deux appartenances à I₃^ℤ sont donc équivalentes, à 2n termes de degré ≤ 2 près. Contrôle calculé : `pont orientation C = True` pour k, r ≤ 4. [démontré]

**Preuve du théorème 1.**
1. *Majorant.* On réduit l'identité 1.8 modulo 2. Le membre de gauche devient −n ≡ 1, puisque n est impair. On obtient Σ ḡ_p·p = 1 dans 𝔽₂[x], avec deg(ḡ_p·p) ≤ 3. Le même certificat vaut dans tout corps de caractéristique 2, qui contient 𝔽₂. D'où d_NS ≤ 3, et d_PC ≤ d_NS ≤ 3.
2. *Minorant.* Corollaires 1.2 et 1.3.
3. Le certificat redémontre aussi la non-3-colorabilité : le Fait admis ne sert pas. ∎

*Contrôles croisés.*
- La voie des faces de A (théorème A) et de B (D3, D4) donne le même majorant par la quadrangulation du plan projectif. C'est la voie de De Loera, Hillar, Malkin et Omar 2010, transposée au codage booléen.
- La chaîne de marches en est une réorganisation, chaque déformation E2 traversant une face carrée (seconde recherche, idée 2).
- La propagation de la parité de l'enroulement de couche en couche est publiée, sans lecture algébrique, par Gujgiczer, Naserasr et Taruni (Gujgiczer 2023), d'après la seconde recherche.

## 2 · Théorème 2 : majorants en caractéristique différente de 2

### 2.1 Le transfert de colonne en colonne (B D5, D6 ; C § 7 ; recherche-c)

**Lemme 2.1 (Ch, entier).** Pour deux arêtes ab et bc :

  ρ(a, b) + ρ(b, c) + 2ρ(a, c) = 2·E2(a, b, c) − E1(a, b) − E1(b, c) + 2(Σ_α x_{a,α}·S_c + S_a) ∈ I₃^ℤ. [démontré]

*Preuve.* Notons D = Σ_α x_{a,α}x_{c,α}. On a Φ(a, c) = D + 2s(c, a) et X_aX_c = D + s(a, c) + s(c, a). Le membre de droite vaut alors :

  [s(a, b) + s(b, c) − s(b, a) − s(c, b) − 2D − 4s(c, a) + 2] + 2[D + s(a, c) + s(c, a) − 1]
   = ρ(a, b) + ρ(b, c) + 2ρ(a, c),

et Σ_α x_{a,α}S_c + S_a = X_aX_c − 1. ∎

**Lemme 2.2 (fenêtre).** Pour m ∈ ℤ/n, on pose :
- u_i = (m, i) si i est pair, (m + 1, i) si i est impair ;
- v_i = l'autre sommet du niveau i dans les colonnes m et m + 1.

La suite Γ_m = (P₀, …, P_{2r+3}) = (z, u_r, u_{r−1}, …, u₀, v₀, v₁, …, v_r, z) est un cycle de longueur 2r + 3. C'est exactement le sous-graphe induit par {z} ∪ colonne m ∪ colonne m + 1. [démontré]

*Preuve.* On passe en revue les arêtes de Γ_m.
- u_i u_{i−1} et v_i v_{i−1} sont les deux arêtes croisées entre les niveaux i − 1 et i des colonnes m et m + 1.
- u₀v₀ = (m, 0)(m + 1, 0) est l'arête de base.
- z u_r et z v_r sont des arêtes de sommet.

Cela fait 2r + 1 + 2 arêtes, qui sont toutes les arêtes entre ces sommets : une colonne n'a pas d'arête interne. ∎

**Définition (marche de classe et K).**
- La colonne m occupe dans Γ_m les positions 1 ≤ q ≤ 2r + 2 telles que q ≡ r + 1 (mod 2). En effet, u_i est à la position r + 1 − i et v_i à la position r + 2 + i.
- On parcourt z, puis la colonne dans l'ordre de Γ_m, puis z. Un pas entre deux positions voisines compte ρ ; c'est le pas de l'arête z(m, r). Un pas qui saute une position compte −2ρ. La somme obtenue est K_m.
- La position d'un sommet de la colonne ne dépend que de son niveau. K_m est donc un même polynôme K(z ; (m, 0), …, (m, r)), de degré 2, pour toutes les colonnes. Il coïncide avec le `poly_K` de B (contrôle calculé pour r ≤ 6).

**Lemme 2.3 (valeurs de K).** Sur toute coloration de {z} ∪ colonne avec c(m, r) ≠ c(z), K est un multiple impair de 3, de valeur absolue au plus 2r + 3. En particulier, K ne s'annule pas. [démontré]

*Preuve.*
- *Valeur de ρ.* Sur une coloration, ρ(a, b) = [c(b) = c(a) + 1] − [c(a) = c(b) + 1] ∈ {−1, 0, 1}, et ρ(a, b) ≡ c(b) − c(a) (mod 3).
- *Parité.* La marche de classe a r + 2 pas. L'un d'eux, l'arête z(m, r), vaut ±1. Les autres valent −2ρ ∈ {0, ±2}. K est donc impair, et |K| ≤ 1 + 2(r + 1).
- *Divisibilité par 3.* Comme −2 ≡ 1 (mod 3), K ≡ Σ_pas ρ ≡ Σ_pas (c(arrivée) − c(départ)) = 0, puisque la marche est fermée. ∎

Valeurs calculées : {±3} pour r ≤ 2 ; {±3, ±9} pour 3 ≤ r ≤ 5 ; {±3, ±9, ±15} pour r = 6.

**Proposition 2.4 (transfert, B D5).** K_m + K_{m+1} ∈ I₃^ℤ pour tout m. Si n est impair, 2K₀ = Σ_{m=0}^{n−1} (−1)^m (K_m + K_{m+1}) ∈ I₃^ℤ, donc K₀ ∈ I₃ en caractéristique ≠ 2. [démontré]

*Preuve.*
1. *Sens direct.* Posons W(Γ_m) = Σ_{q=0}^{2r+2} ρ(P_q, P_{q+1}). Les positions qui ne sont pas dans la classe de la colonne m sont isolées entre deux positions de cette classe, ou entre une telle position et z. On regroupe les deux pas qui encadrent chacune d'elles et on applique le lemme 2.1 : ρ(a, b) + ρ(b, c) = −2ρ(a, c) + Ch(a, b, c). On obtient W(Γ_m) = K_m + Σ Ch.
2. *Sens inverse.* Γ_m parcouru à rebours est (z, v_r, …, v₀, u₀, …, u_r, z). Avec u'_i = v_i et v'_i = u_i, c'est la fenêtre construite pour la colonne m + 1 : (m + 1, i) vaut u'_i si i est pair, et v'_i sinon. La même opération donne donc −W(Γ_m) = K_{m+1} + Σ Ch', par antisymétrie exacte de ρ.
3. *Somme.* K_m + K_{m+1} = −Σ Ch − Σ Ch'.
4. *Somme alternée.* Pour n impair, Σ_{m=0}^{n−1} (−1)^m (K_m + K_{m+1}) = K₀ + (−1)^{n−1}K_n = 2K₀, puisque K_n = K₀ et que (−1)^{n−1} = 1. ∎

Le lemme 2.3 et la proposition 2.4 redémontrent le Fait admis sans topologie (B, D5). Une 3-coloration donnerait K_m = −K_{m+1} pour tout m, donc K₀ = −K₀ = 0, alors que K₀ est impair. Ils montrent aussi que le graphe des états de colonne (le T_r de C) est biparti : le signe de K donne une bipartition.

**Théorème 2 (a) (composition, B D6).** Soit F un corps de caractéristique ≠ 2. On note D_col^F(r) le degré NS du système local P({z} ∪ colonne 0) ∪ {K}, dont la seule arête est z(0, r). Alors :

  d_NS^F(G_{k,r}) ≤ 1 + D_col^F(r)   et   d_PC^F(G_{k,r}) ≤ max(3, D_col^F(r)). [démontré]

*Preuve.*
- *Nullstellensatz.* Soit 1 = Σ_p h_p·p + h_K·K une réfutation locale de degré D, de sorte que deg h_K ≤ D − 2. On remplace K par ½ Σ_m (−1)^m (K_m + K_{m+1}), qui est un certificat de degré 3. Le terme h_K·K devient une somme de produits de degré ≤ D + 1. Les axiomes locaux sont des axiomes de G.
- *Calcul polynomial.* On dérive la ligne K₀ en degré ≤ 3 : on construit chaque produit μ·p du certificat par multiplications successives, puis on les additionne. On multiplie ensuite la ligne K₀, de degré 2, par les monômes de h_K, en degré ≤ D. On dérive les autres termes en degré ≤ D et on additionne. ∎

### 2.2 Théorème R : r ≤ 2 (B, théorème R ; certificat extrait par le rédacteur)

**Théorème 2 (b).** Pour r ∈ {1, 2}, tout k ≥ 1 et tout corps F de caractéristique différente de 2 et de 3 (donc sur ℚ) : d_NS^F(G_{k,r}) ≤ 5 et d_PC^F(G_{k,r}) ≤ 4. [démontré + calcul fini]

*Preuve.* Il suffit de montrer que K² − 9 ∈ I₄^ℤ(P_loc) pour r = 1 et r = 2, où P_loc est le système local sans K (étape finie, ci-dessous). On écrit alors :

  1 = (1/9)·K₀·K₀ − (1/9)·(K₀² − 9).

- *Nullstellensatz.* Dans le premier terme, on remplace un facteur K₀ par son certificat de degré 3, multiplié par l'autre facteur, de degré 2 : on obtient un degré 5. Le second terme est de degré 4. Il faut diviser par 2 et par 9, d'où l'hypothèse sur la caractéristique.
- *Calcul polynomial.* On dérive la ligne K₀ (degré 3). On la multiplie par chaque monôme de K₀ et on combine les produits pour obtenir K₀², de degré 4. On dérive K₀² − 9 en degré 4, et la différence donne 9, puis 1. ∎

**L'étape finie** (programme `redacteur/dcol_certificat.py`, sorties `certificat_K2moins9_r1.txt`, `certificat_K2moins9_r2.txt`, `certificat_dcol_r1.txt`, `certificat_dcol_r2.txt`).
- Le système local a 3 sommets pour r = 1 (9 variables) et 4 sommets pour r = 2 (12 variables).
- Un certificat de K² − 9 ∈ I₄(P_loc) est extrait par élimination exacte sur ℚ : 229 termes pour r = 1, 414 pour r = 2. Tous ses coefficients sont **entiers** (|c| ≤ 16 et ≤ 20).
- Le certificat est complété par les termes (B), (U) et (A) qu'impose le lemme 0, puis vérifié par développement complet dans ℚ[x], sans réduction implicite.
- Le certificat de 1 = (1/9)K·K − (1/9)(K² − 9) qui en découle a 247 et 438 termes, de dénominateur 9.
- Le degré 3 ne suffit pas (rang) : D_col^ℚ(1) = D_col^ℚ(2) = 4, ce qui confirme le calcul de B.
- Le même programme compose le certificat local avec celui de K₀ et vérifie, par développement complet dans ℚ[x], une réfutation de degré 5 de G_{k,r} pour (k, r) = (1, 1), (2, 1), (3, 1), (5, 1), (1, 2), (2, 2), (3, 2) et (4, 2) (de 9 949 à 58 734 termes).

La dépendance au calcul que la confrontation signalait (point de rupture 3 de B) est donc levée : le certificat est écrit, entier, et vérifié par développement. Ce qui reste un calcul, c'est seulement la recherche du certificat, pas sa vérification. Une vérification à la main de K² − 9 ∈ I₄ n'a pas été tentée.

### 2.3 Bornes générales sur ℚ et correction de la borne brute

**Théorème 2 (c).** Pour tous k, r ≥ 1 :

  d_NS^ℚ(G_{k,r}) ≤ min(2k + 4, r + 5),   d_PC^ℚ(G_{k,r}) ≤ min(2k + 3, r + 4).

C'est une **correction** de la borne brute min(2k + 4, 2r + 6) de B (D7) : la branche 2r + 6 descend à r + 5. [démontré]

*Preuve.*

1. **Lemme 2.5 (un invariant local qui ne s'annule pas).** Soient γ un ensemble de L sommets et Q ∈ I₃ un polynôme qui s'écrit Q = Σ_e c_e ρ(e), sur des paires e de sommets de γ, et qui ne s'annule sur aucune coloration propre de γ. Sur ℚ, on a alors 1 ∈ I_{L+3}.
   - *Décomposition de 1.* 1 = Π_{v∈γ} X_v − Σ_j (Π_{i<j} X_i)·S_j, en degré ≤ L. Puis Π X_v = Σ_c x_c, la somme portant sur toutes les colorations c de γ, avec x_c = Π_v x_{v,c(v)}.
   - *Colorations impropres.* Si c n'est pas propre, x_c est un multiple de (A), de degré L.
   - *Colorations propres.* x_c = Q(c)⁻¹·[x_c·Q − (x_c·Q − Q(c)·x_c)].
     - Dans x_c·Q − Q(c)x_c, chaque produit x_c·x_{u,α}x_{v,β} vaut x_c modulo (B), en degré ≤ L + 2, si α = c(u) et β = c(v). Sinon, c'est un multiple de (U).
     - Le terme x_c·Q s'écrit avec le certificat de Q en degré L + 3.
2. **Branche 2k + 4.** On prend γ = C₀ (L = n) et Q = W(C₀) = Σ_j ρ(v_j, v_{j+1}) = 2T(C₀) − n − Σ_j E1(v_j, v_{j+1}), qui est dans I₃^ℤ par la proposition 1.8. Sur une coloration propre de C₀, W(C₀) est une somme de n termes ±1, avec n impair : il est impair, multiple de 3, donc non nul. On obtient 1 ∈ I_{n+3} = I_{2k+4}.
3. **Branche r + 5.** On applique le même argument au système local {z} ∪ colonne 0, qui a r + 2 sommets, avec l'axiome K.
   - Pour chaque coloration c avec c(0, r) ≠ c(z), on a K(c) ≠ 0 (lemme 2.3), et x_c = K(c)⁻¹[x_c·K − (x_c K − K(c)x_c)].
   - Le degré est (r + 2) + 2 = r + 4. Donc **D_col^ℚ(r) ≤ r + 4**, et le théorème 2 (a) donne d_NS ≤ r + 5 et d_PC ≤ r + 4.
   - Le certificat de la preuve est construit et vérifié par développement complet (`dcol_certificat.py`) : pour r ≤ 4 en local, puis composé et vérifié sur ℚ en degré r + 5 pour (k, r) = (2, 1), (3, 2), (2, 3), (4, 3) et (3, 4).
4. **Calcul polynomial.** On dérive la ligne W(C₀) en degré 3, puis on la multiplie par les n variables de x_c, une à une : la ligne a au plus le degré n + 2. Les autres étapes du lemme 2.5 sont de degré ≤ n + 2. D'où d_PC ≤ 2k + 3. De même, multiplier la ligne K₀ par x_c donne le degré r + 4. ∎

*Pourquoi B obtenait 2r + 6.* B appliquait le lemme 2.5 à γ = Γ_m (2r + 3 sommets), avec Q = W(Γ_m). Or W(Γ_m) ≡ K_m ne dépend que des r + 2 sommets de {z} ∪ colonne m (proposition 2.4). C'est le fait que B utilise lui-même en D6.

*Valeurs calculées de D_col* (B, `dcol.py`, rejoué) : 4 et 4 (exact sur ℚ), 7 (exact sur ℚ), 8 et 8 (𝔽_{1000003}) pour r = 1 à 5. La borne r + 4 est atteinte pour r = 3 et 4.

**Comparaison avec le théorème B de A.** A obtenait d_NS^ℚ ≤ 2g + 3 avec g = min(2k + 1, 2r + 3), soit min(4k + 5, 4r + 9), par la fonction symétrique 1/Σy sur un cycle impair de longueur g. La borne du théorème 2 (c) est meilleure sur les deux branches : 2k + 4 au lieu de 4k + 5, et r + 5 au lieu de 4r + 9. Sa preuve est aussi plus simple : un point du cube à la fois, au lieu d'une fonction symétrique. Les deux voies s'arrêtent au même endroit : elles exigent l'inversibilité de valeurs multiples de 3, et sont donc vides en caractéristique 3.

**Bilan sur ℚ.** On a d_NS^ℚ(G_{k,r}) ≤ min(2k + 4, r + 5, 1 + D_col^ℚ(r)), donc ≤ 5 pour r ≤ 2. Sur la diagonale G_{k,k−1} (k ≥ 2), cela donne 5 pour k ∈ {2, 3} et **k + 4 pour k ≥ 4**. La croissance éventuelle est donc au plus linéaire, de pente 1.

### 2.4 L'idée 4 de C : une borne uniforme en k sur tout corps, caractéristique 3 comprise

C proposait (§ 7, esquisse) de passer par l'indicatrice d'un côté de la bipartition de T_r, avec la borne 3r + 5. La seconde recherche en a fait le test du cycle. Voici l'énoncé démontré.

**Définition.** On fixe une bipartition de T_r, le graphe des états de colonne relatifs à z (c(z) = 0). Elle existe par la proposition 2.4 : par exemple, le côté du signe de K. Pour la colonne m, on pose :

  y_m = Σ x_{z,c_z}·Π_i x_{(m,i),c_i},

la somme portant sur les états (c_z ; c₀, …, c_r) tels que c_r ≠ c_z et que l'état relatif (c_i − c_z)_i soit du côté 0. C'est un polynôme de degré r + 2.

On note d_loc^F(r) le plus petit d tel que y_A + y_B − 1 ∈ I_d(P(fenêtre)), où la fenêtre est {z} ∪ colonne A ∪ colonne B, pour deux colonnes voisines A et B.

**Proposition 2.6.** Pour tout corps F (et même sur ℤ quand le certificat local est entier) :

  d_NS^F(G_{k,r}) ≤ max(r + 2 + d_loc^F(r), 2r + 4),   et   d_loc^F(r) ≤ 3r + 5.

Donc **d_NS^F(G_{k,r}) ≤ 4r + 7 pour tout corps F, tous k et r**. De plus, d_loc(1) = 3 et d_loc(2) = 4, avec des certificats entiers. Donc d_NS^F(G_{k,1}) ≤ 6 et d_NS^F(G_{k,2}) ≤ 8 pour tout corps F et tout k. [démontré ; démontré + calcul fini pour r = 1, 2]

*Preuve.*
1. *y_A + y_B − 1 s'annule sur la fenêtre.* Sur une coloration propre de la fenêtre, les états des colonnes A et B, relatifs à la couleur de z, sont compatibles (ce sont les arêtes de Γ_m), donc de côtés opposés : y_A + y_B = 1. Si l'on retourne la bipartition, y devient 1 − y et y_A + y_B − 1 change de signe : d_loc ne dépend pas de ce retournement global. Il peut dépendre, en revanche, du choix fait composante par composante quand T_r n'est pas connexe (r = 3 ci-dessous).
2. *Borne d_loc ≤ 3r + 5.* La fenêtre a 2r + 3 sommets. On écrit f = f·Π X − f·(Π X − 1). Le second terme est de degré ≤ (r + 2) + (2r + 3). Dans f·Π X = Σ_c x_c f, chaque x_c f se réduit à f(c)·x_c = 0 si c est propre, par (U) et (B), en degré ≤ 3r + 5. Si c est impropre, x_c est un multiple de (A). Les coefficients sont entiers.
3. *Somme alternée.* Pour n impair, Σ_m (−1)^m (y_m + y_{m+1} − 1) = 2y₀ − 1. Donc 2y₀ − 1 ∈ I_{d_loc}, sans division.
4. *Conclusion.* On écrit 1 = (2y₀ − 1)·(2y₀ − 1) − 4(y₀² − y₀).
   - Dans le premier terme, un facteur est remplacé par son certificat : degré ≤ d_loc + r + 2.
   - Le second terme : ML(y₀²) − y₀ ne contient que des monômes portant deux couleurs sur un même sommet, car deux états distincts diffèrent en un sommet. Donc y₀² − y₀ ∈ I_{2r+4}^ℤ par (U) et (B).
5. *Valeurs r = 1, 2* (`dloc.py`, `dloc_certificat.py`). Le test d'appartenance donne d_loc = 3 pour r = 1 et d_loc = 4 pour r = 2, sur ℚ, 𝔽₃ et 𝔽_{1000003}. C'est le minimum possible, puisque deg y = r + 2. Le contrôle négatif tient : y_A + y_B, qui vaut 1 partout, n'est pas dans l'idéal. Les certificats extraits (88 et 198 termes) sont entiers. Composés, ils donnent des réfutations **entières** de degré 6 pour G_{1,1}, G_{2,1}, G_{3,1} et G_{5,1}, et de degré 8 pour G_{1,2}, G_{2,2} et G_{3,2}. Elles sont vérifiées par développement complet dans ℤ[x]. ∎

*Ce que cela change.*
- **En caractéristique 3**, A et B n'avaient aucun majorant en fonction de k, car les deux voies de l'enroulement y sont vides. La proposition 2.6 donne d_NS^{𝔽₃}(G_{k,r}) ≤ 4r + 7, uniformément en k, et ≤ 6, 8 pour r = 1, 2.
- C'est la seule plus-value de l'idée 4 de C sur B, et elle est confirmée.
- La borne de C, 3r + 5, n'est pas démontrée en général. Elle supposait d_loc ≤ 2r + 3.

**Test de la seconde recherche, r = 3** [calculé].
- T₃ a 54 sommets, 85 arêtes et **deux composantes** ; T₁ et T₂ sont connexes.
- Avec le choix par défaut (le plus petit état de chaque composante du côté 0), **d_loc^{𝔽₃}(3) = 6** : le degré 5 échoue, le degré 6 réussit (rang 32 779, 687 s). Le contrôle négatif tient.
- Avec l'autre choix (seconde composante retournée), le degré 5 échoue aussi ; le degré 6 n'a pas été testé.
- Sur 𝔽_{1000003}, le degré 5 échoue ; le calcul au degré 6 a été arrêté au plafond de 20 minutes du test (voir `experience.md`). Sur ℚ, r = 3 n'est pas calculé.
- Conséquence : **d_NS^{𝔽₃}(G_{k,3}) ≤ max(5 + 6, 10) = 11 pour tout k** [démontré + calcul fini : rang exact sur 𝔽₃, certificat non extrait].
- Le critère de la seconde recherche est passé sur 𝔽₃ pour r = 1, 2, 3 : l'esquisse tombait si d_loc(r) > 2r + 3, et l'on trouve d_loc = 3, 4, 6, contre 2r + 3 = 5, 7, 9. Il n'est pas jugé au-delà, et la borne 3r + 5 de C reste non démontrée en général.
- d_loc vaut r + 2, r + 2, puis r + 3. Ce saut coïncide avec d'autres faits du même rang : le saut de D_col (4 → 7), l'apparition des valeurs ±9 de K et la seconde composante de T_r. Le cycle ne dit pas si ces faits sont liés.

## 3 · Obstruction 2-adique et lemme ouvert L(d)

**Proposition 3.1 (obstruction 2-adique, A D6).** Soient d ≥ 3 et λ un design de degré d sur ℚ pour G_{k,r} : une forme linéaire sur ℚ[x]_{≤d}, avec λ(1) = 1 et λ(μ·p) = 0 pour tout monôme μ et tout p ∈ P(G) tels que deg(μ·p) ≤ d. Alors au moins une valeur λ(μ) a un dénominateur pair. Plus généralement, pour tout premier p tel que d_NS^{𝔽_p}(G) ≤ d, au moins une valeur λ(μ) a un dénominateur divisible par p. [démontré]

*Preuve.* Supposons toutes les valeurs λ(μ) dans ℤ₍ₚ₎, l'anneau des rationnels de dénominateur premier à p. La réduction ℤ₍ₚ₎ → 𝔽_p donne une forme λ̄ sur 𝔽_p[x]_{≤d}, avec λ̄(1) = 1 et λ̄(μ·p') = 0 : chaque μ·p' a des coefficients entiers, et λ(μ·p') = 0 se réduit. Appliquée à une réfutation Σ g·p' = 1 de degré ≤ d sur 𝔽_p, λ̄ donne 0 = 1. Pour p = 2, le théorème 1 fournit cette réfutation dès d ≥ 3. ∎

*Conséquences.*
- Toute construction de design sur ℚ doit diviser par 2.
- Le même argument en p = 3 n'ajoute rien aujourd'hui. Partout où une réfutation sur 𝔽₃ est connue (valeurs 5 des petits cas, borne 4r + 7 de la proposition 2.6), on en connaît une de degré au plus égal sur ℚ (théorème 2).
- La symétrisation par l'involution du revêtement double (moyenne de deux termes) est le candidat naturel signalé par A [esquisse].

**Lemme ouvert L(d)** [ouvert]. Pour un entier d ≥ 3, l'énoncé L(d) dit : il existe k₀(d) tel que, pour tout k ≥ k₀(d), G_{k,k−1} admet un design de degré d sur ℚ, au sens de la proposition 3.1.

- **Équivalence.** « L(d) pour tout d » équivaut à la réponse « oui » à la question 1 sur ℚ : d_NS^ℚ(G_{k,k−1}) → ∞.
- **Version quantitative.** k₀(d) = O(d) donnerait f(k) = Ω(k).
- **Version de la question 3.** On remplace G_{k,k−1} par G_{k,r} pour tout r ≥ k − 1.

Ce qu'on sait de L(d), tout démontré ici :
1. **Nécessairement k₀(d) ≥ d − 3.** Sur la diagonale, d_NS^ℚ ≤ k + 4 pour k ≥ 4, et ≤ 5 pour k ∈ {2, 3} (théorème 2) ; un design de degré d exige d < d_NS. Pour la question 3, un design de degré d sur G_{k,r} exige d < 2k + 4 et d < r + 5.
2. **Le design n'est pas 2-entier** (proposition 3.1).
3. **Le design doit voir les deux voies de majoration.** Comme K₀ et W(C₀) sont dans I₃, il annule K₀·μ et W(C₀)·μ pour |μ| ≤ d − 3. Il ne peut donc pas exister si d ≥ min(r + 5, 2k + 4).
4. **Il doit aussi échapper à la troisième voie**, celle de la proposition 2.6 : 2y₀ − 1 ∈ I_{d_loc}.

**Le troisième mécanisme (caractéristique 3)** [ouvert, trou signalé].
- Sur 𝔽₃, K et W(C₀) s'annulent sur toute coloration (lemme 2.3 : multiples de 3). Les voies du théorème 2 (a) et (c) n'y réfutent donc rien.
- Pourtant, d_NS^{𝔽₃} = 5 pour G_{2,1}, G_{3,1}, G_{2,2}, G_{3,2} et G_{4,1} [calculé, exact sur 𝔽₃, rangs au § 4].
- La proposition 2.6 borne ce mécanisme (≤ 6 pour r = 1, ≤ 8 pour r = 2, ≤ 11 pour r = 3 sur 𝔽₃, ≤ 4r + 7 en général), mais ne donne pas la valeur 5. Elle n'explique pas non plus G_{3,3} = 5 sur 𝔽_{1000003}, où les bornes démontrées donnent 8 (r + 5) et 10 (2k + 4).
- Ce mécanisme n'est identifié par aucun intervenant. Toute minoration sur ℚ qui ne s'appuierait que sur l'invariant K ou sur W(C₀) devrait aussi expliquer pourquoi il ne s'applique pas sur ℚ.

## 4 · Tableau des petits cas (question 4)

Lecture des colonnes :
- « d » : degré NS exact. Le minorant vient du rang au degré d − 1 (e_∅ hors de l'espace des lignes, donc un design existe) ; le majorant, du rang au degré d (e_∅ dans l'espace).
- Les réductions par symétrie emploient un groupe d'ordre inversible dans le corps, ce que les programmes vérifient.
- « substitut » : calcul modulo 1 000 003, qui ne vaut pour ℚ que hors d'un ensemble fini, inconnu, de premiers.
- « R » : rejoué par le rédacteur (`07_EXPERIMENTS/CYC-0087/experience.md`).

| Graphe | sommets | 𝔽₂ | 𝔽₃ | ℚ (exact) | 𝔽_{1000003} (substitut) | majorant démontré sur ℚ |
|---|---|---|---|---|---|---|
| G_{1,1} | 7 | 3 (C) | 4 (C) | **4** — R : orbites 34, rang 29 au degré 3 ; 60/60 au degré 4 (C) ; idem chez B | 4 | 5 (théorème R) |
| **G_{2,1}** | 11 | **3** — R : rang 14 au degré 2 (33 colonnes), réfutation au degré 3 (C) | **5** — R : rang 827 sur 875 au degré 4 ; réfutation au degré 5 (C) | **5** — R : rang 289 sur 312 au degré 4 ; 823 sur 829, réfutation, au degré 5 (C et B) ; réfutation explicite de degré 5 vérifiée (16 429 termes) | 5 (aussi 𝔽_{999983}, 𝔽₇) | 5 |
| G_{3,1} | 15 | 3 (C) | 5 (B) | — | 5 | 5 |
| G_{4,1} | 19 | 3 (C) | 5 (C : rang 101 203 au degré 4) | — | 5 | 5 |
| G_{5,1} | 23 | 3 (C) | — | — | 5 | 5 (réfutation explicite vérifiée) |
| G_{1,2} | 10 | 3 (C) | — | — | 5 | 5 |
| G_{2,2} | 16 | 3 (C) | 5 (B) | — | 5 | 5 |
| **G_{3,2}** | 22 | **3** — R : réfutation au degré 3, rang 1 454 (C) | **5** — R : rang 14 468 sur 16 403 au degré 4 ; réfutation au degré 5, 137 655 orbites (C, 35 s) | **5** — R : rang 4 821 sur 5 627 au degré 4 ; 44 424 sur 46 273, réfutation, au degré 5 (C, 35 s ; B, 29 s) ; réfutation explicite de degré 5 vérifiée (45 774 termes) | 5 | 5 |
| G_{4,2} | 28 | 3 (C) | — | — | 5 (A, C) | 5 (réfutation explicite vérifiée) |
| G_{1,3}, G_{1,4} | 13, 16 | 3 (C, r = 3) | — | — | 5, 5 (B) | 6 |
| G_{2,3}, G_{2,4} | 21, 26 | 3 (C, r = 3) | — | — | 5, 5 (B) | 8, 8 |
| G_{3,3} | 29 | 3 (C) | — | — | 5 (C et B : rang 220 683, réfutation au degré 5) | 8 |
| G_{4,3} | 37 | 3 (A, C, bibliothécaire) | — | — | **≥ 6** (B : rang 675 044 sur 724 771 au degré 5, modulo 1 000 003 et 999 983) | 8 (réfutation explicite de degré 8 vérifiée) |
| G_{5,3} | 45 | 3 (C) | — | — | — | 8 |

Calcul polynomial :
- d_PC = 3 pour G_{1,1} et G_{2,1}, exact sur ℚ (B), et pour G_{1,2}, G_{1,3}, G_{3,1}, G_{4,1}, G_{2,2} et G_{2,3} (substitut).
- Le degré 3 échoue pour G_{3,2}, G_{3,3} et G_{4,3} (substitut).
- Avec le théorème R : **d_PC^ℚ(G_{3,2}) = 4**. Le majorant est démontré ; le minorant n'est qu'un substitut modulo p.

Sur 𝔽₂, la colonne est démontrée pour tous les couples (théorème 1) ; les valeurs calculées ne sont que des contrôles.

**Ce qui n'est qu'un substitut** : toutes les valeurs de la colonne 𝔽_{1000003}, en particulier « G_{4,3} ≥ 6 » et « G_{3,3} = 5 ». Seuls G_{1,1}, G_{2,1} et G_{3,2} ont une valeur exacte sur ℚ.

**Rapport extérieur.** G_{3,2} « indécidé au degré 4, réfuté au degré 5 » coïncide avec les valeurs sur 𝔽₃ et sur ℚ du codage figé, pas avec 𝔽₂.

## 5 · Réponses aux questions de l'énoncé

**Question 1 (croissance de d_NS(G_{k,k−1})).**
- **Sur 𝔽₂ (et tout corps de caractéristique 2) : non.** D = 3, avec une réfutation explicite de degré 3 pour chaque k et chaque r (théorème 1) [démontré]. L'énoncé autorise à ne traiter qu'un corps : la réponse demandée est donnée pour 𝔽₂.
- **Sur ℚ : ouvert.**
  - On a 3 ≤ d_NS^ℚ(G_{k,k−1}) ≤ k + 4 pour k ≥ 4, et ≤ 5 pour k ∈ {2, 3} [démontré].
  - Valeurs : 5 et 5 pour k = 2 et 3 [calculé, exact sur ℚ] ; ≥ 6 pour k = 4 [substitut modulo deux premiers].
  - Le cœur ouvert est le lemme L(d) (§ 3).
- **Sur 𝔽₃ : ouvert**, avec d_NS^{𝔽₃}(G_{k,k−1}) ≤ 4k + 3 (proposition 2.6) [démontré].

**Question 2 (calcul polynomial).**
- Sur 𝔽₂ : d_PC = 3 pour tous k, r [démontré].
- Sur ℚ : 3 ≤ d_PC^ℚ(G_{k,k−1}) ≤ k + 3 pour tout k ≥ 2, et ≤ 4 pour k ∈ {2, 3} [démontré]. d_PC^ℚ(G_{2,1}) = 3 [calculé, exact] ; d_PC^ℚ(G_{3,2}) = 4 [majorant démontré, minorant substitut]. Croissance ouverte.

**Question 3 (dépendance en r).**
- Sur 𝔽₂ : la valeur est 3 pour tout r ≥ 1 ; aucune minoration ne tend vers l'infini [démontré].
- Sur ℚ : à k fixé, d_NS^ℚ(G_{k,r}) ≤ 2k + 4 pour **tout** r ; à r fixé, ≤ r + 5 pour tout k [démontré]. Une minoration f(k) valable pour tout r ≥ k − 1 n'est donc pas exclue. Elle serait d'ailleurs plafonnée à 2k + 4. Aucune n'est démontrée. A n'a pas d'homomorphisme G_{k,r} → G_{k,k−1}, qui transporterait une minoration de la diagonale à tout r ≥ k − 1.

**Question 4.** Voir le § 4.

**Portée.**
- C'est un résultat sur une famille de graphes et un codage figé (booléen, degré deg(g_p·p)). Il ne dit **rien** sur P contre NP.
- Des familles de graphes dont la 3-coloration exige un degré linéaire existent déjà (Lauria et Nordström 2017 ; Conneryd et coauteurs 2023 pour les graphes aléatoires).
- Ce qui est neuf ici :
  - l'application aux graphes de Mycielski généralisés des cycles impairs ;
  - le contraste démontré entre la caractéristique 2 (degré 3) et la caractéristique 0 (degré ≥ 5 sur les petits cas, majorants linéaires) ;
  - la borne uniforme en k en caractéristique 3 (proposition 2.6).
- Sur 𝔽₂, cette famille **n'est pas** une source de bornes inférieures pour NS ou PC.

## 6 · Contrôles finis (pièce `experience`)

Compte rendu : `07_EXPERIMENTS/CYC-0087/experience.md`. Programmes du rédacteur, bibliothèque standard, entiers et fractions exacts : `07_EXPERIMENTS/CYC-0087/redacteur/`.

| Programme | Ce qu'il établit | Résultat |
|---|---|---|
| `certificat_lean.py 12 12` | Proposition 1.8 au format de la cible Lean, conditions de la cible, identité sur ℤ, mod 2 = 1, pont d'orientation, n pair | 144 couples vrais (4,5 s) |
| `colonne_k.py 6` | Lemme 2.1, proposition 2.4 (n = 3, 5, 7 ; r ≤ 6), K = `poly_K` de B, lemme 2.3 | tout vrai (0,7 s) |
| `dcol_certificat.py` | Théorème R (certificats entiers, composition vérifiée), D_col ≤ r + 4, réfutations de degré r + 5 | tout vrai (48 s) |
| `dloc.py`, `dloc_certificat.py` | Proposition 2.6 : d_loc(1) = 3, d_loc(2) = 4 (ℚ, 𝔽₃, 𝔽_{1000003}) ; d_loc^{𝔽₃}(3) = 6 ; réfutations entières composées de degré 6 et 8 | tout vrai ; 𝔽_{1000003} à r = 3 arrêté au plafond |
| rejeu des explorateurs | C (`certificat_cocycle.py`, `ns_degre.py`), A (`local_cert.py`), B (`dcol.py`, `ns_orbites.py`) | concordance complète |

## 7 · Corrections apportées

1. **B, D7 (borne brute).** min(2k + 4, 2r + 6) devient **min(2k + 4, r + 5)** : D_col(r) ≤ r + 4 (théorème 2 (c)). La branche du cycle est inchangée.
2. **B, point de rupture 3 (théorème R).** Le certificat local est extrait, entier pour K² − 9, et vérifié par développement. Le théorème R vaut sur tout corps de caractéristique ≠ 2, 3, et pas seulement sur ℚ.
3. **B, D7 (esquisse de W(C₀) ∈ I₃ sur ℤ).** Elle est remplacée par la proposition 1.8, entière et écrite en entier : W(C₀) = 2T(C₀) − n − Σ E1.
4. **C, § 7 (idée 4).** La borne 3r + 5 n'est pas démontrée. Elle est remplacée par 4r + 7 (démontrée), par 6 et 8 pour r = 1, 2 (démontré + calcul fini, certificats entiers), et par 11 pour r = 3 sur 𝔽₃ (rang). L'énoncé « pour tout corps » de C est confirmé, caractéristique 3 comprise. Le Fait admis n'est plus nécessaire : la bipartition de T_r découle de la proposition 2.4.
5. **C, § 1 (PC).** L'argument de rang est remplacé par une matrice M explicite (lemme 1.1).
6. **C, § 4.** L'imparité de n ne sert qu'à la réduction modulo 2 (remarque (i) de la proposition 1.8).
7. **A, théorème B.** Il n'est pas faux, mais il est dominé par le théorème 2 (c) : 2k + 4 au lieu de 4k + 5, et r + 5 au lieu de 4r + 9.
8. **A, tableau D9.** Sa colonne 𝔽₃ donne « ≥ 5 » pour G_{3,2}. La valeur est 5 (C, rejoué).

Aucun énoncé démontré d'un explorateur n'a été trouvé faux.

## 8 · Ce qui reste ouvert au même critère

L'obstacle entier est la croissance de d_NS^ℚ(G_{k,k−1}).
- **Avant le cycle** : aucun encadrement.
- **Après** : 3 ≤ d ≤ k + 4 (k ≥ 4), avec un écart linéaire ; 5 exactement pour k = 2, 3. La forme du reste à traiter est le lemme L(d).

1. **L(d) sur ℚ.** L'ingrédient manquant est une famille de designs non 2-entiers qui annulent K₀·μ, W(C₀)·μ et (2y₀ − 1)·μ jusqu'au degré d. Le premier test est G_{4,3} au degré 6, exact sur ℚ ou modulo un troisième premier, avec un solveur compilé (hors plafond).
2. **Le troisième mécanisme (𝔽₃, valeur 5).** C'est le même trou que G_{3,3} = 5 sur le substitut. La voie de l'idée 4 de C donne 6, 8 et 11 pour r = 1, 2, 3, et non 5. Deux tests suivent : extraire la réfutation de degré 5 de G_{2,1} sur 𝔽₃ et regarder si elle se décompose en relations de fenêtre ; calculer d_loc(3) sur ℚ et d_loc(4) avec un solveur plus rapide.
3. **Calcul polynomial sur ℚ** : aucun minorant au-delà de 3, en dehors des substituts.

**Question qui réoriente la suite :** sur ℚ, la valeur 5 de G_{3,3} (substitut) vient-elle d'une voie de degré constant qui couvrirait toute la diagonale, ou G_{4,3} ≥ 6 annonce-t-il une croissance ?

## 9 · Portée et lien avec l'obstacle du projet

- **Transformation T3** (fiche de cadrage) : elle est **fermée pour ce codage sur 𝔽₂**, conformément au critère d'arrêt. Le pronostic « voisinages biparts ⇒ degré qui croît » est réfuté en caractéristique 2.
- Sur ℚ, la piste reste ouverte, mais encadrée : toute croissance est au plus linéaire sur la diagonale.
- Hors périmètre : P contre NP. Une minoration sur ℚ, si elle existait, concernerait une famille et deux systèmes de preuve faibles. Elle serait du même type que les résultats connus de Lauria et Nordström 2017.

## 10 · Références

- De Loera, Hillar, Malkin et Omar 2010 (théorème 2.1 : degré un sur 𝔽₂, codage de Bayer, exemple du graphe de Grötzsch), par le dossier de littérature. Contrôle croisé du théorème 1, non employé comme prémisse.
- Gujgiczer, Naserasr et Taruni : Gujgiczer 2023 (arXiv:2307.04652), enroulement propagé couche par couche dans M_ℓ(C_{2k+1}), par la seconde recherche.
- Youngs 1996 et Kaiser et Stehlík 2015 (quadrangulations du plan projectif) ; Stiebitz 1985 (Fait admis, non employé ici) ; Mycielski 1955 (construction).
- Tardif 2001 et Simons 2016 (graphe exponentiel, antécédent de T_r), par la seconde recherche.
- Lauria et Nordström 2017 ; Conneryd et coauteurs 2023 : familles de degré linéaire, autres graphes.
- Romero et Tunçel 2022 (maille > 4k, codage de Bayer) : hypothèse non satisfaite, maille 4.
- De Loera, Lee, Margulies et Onn 2009 : degré ≥ 4 en codage de Bayer sur ℂ, autre mesure du degré.
- Beame, Impagliazzo, Krajíček, Pitassi et Pudlák 1996 : notion de design. Le lemme 1.1 et le critère dual sont redémontrés ici.
- Impagliazzo, Pudlák et Sgall 1999 ; Grigoriev 1998 ; Buss, Grigoriev, Impagliazzo et Pitassi 2001 : outils de minoration en caractéristique ≠ 2, cités comme analogies, non employés.
- Pièces du cycle : explorations A, B et C, dossier de littérature, seconde recherche, cible Lean figée (empreinte bb8d8f68…).
