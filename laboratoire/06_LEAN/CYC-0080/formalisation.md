# CYC-0080 · Formalisation mathématique des énoncés

Renvois : « S l. » = `spec.md`, « D l. » = `DRAFTS/CYC-0080.md`.

## 1. Objets

- **Graphe** G = (V, E) fini **simple** (D l.18) ; c : V → F₂ ; ∂F(v) = |F ∩ E(v)| mod 2.
- **P(G, c)** : x ∈ F₂^E, Σ_{e∈E(v)} x_e = c(v) pour tout v. Jumeaux : P(G, 0), P(G, 1_v).
- **B(G, c)**, signature σ_B = {VAL, LOC ; INC, PAIR, BLOC}. Univers E × F₂ ⊔ {(v, f) : f ∈ F₂^{E(v)}, Σf = c(v)}. INC relie (v, f) à (e, f(e)), e ∈ E(v) ; PAIR relie (e, 0), (e, 1) ; BLOC relie (v, f), (v, g), f ≠ g. À isomorphisme près.
- **B°(G, c)** : réduit à INC.
- **Choix cohérent** : X ayant exactement un élément par classe PAIR et par bloc local, avec INC(X ∩ LOC) ⊆ X.
- **k-WL**, k ≥ 1 : k = 1, raffinement par relation et par sens ; k ≥ 2, folklore, χ⁰ = type atomique, χ^{r+1}(x̄) = (χ^r(x̄), {{(χ^r(x̄[i←z]))_i : z}}). Noms de couleurs communs. 𝔄 ≡_k 𝔅 : mêmes multiensembles de couleurs à chaque tour. Convention : ≡_k ⟺ C^{k+1} ⟺ jeu bijectif à k + 1 pions (prémisse H).
- **CFI(H, U)** : (w, S), |S| ≡ [w ∈ U] **mod 2** ; G^s la subdivision.
- **Premier niveau séparant** : s_X(G, v) = min{k ≥ 1 : X(G, 0) ≢_k X(G, 1_v)}.

## 2. Énoncés

### Inconditionnels (D ; prémisse F seule)

- **É1** (D l.34). Pour tous G, c : B°(G, c) ≅ CFI(G^s, supp c).
- **É2** (D l.37 ; F). E ≠ ∅ ⇒ tw(G^s) = tw(G) ; G^s connexe ⟺ G connexe.
- **É3** (D l.42). G connexe, c, c′ quelconques : B(G, c) ≅ B(G, c′) ⟺ Σc = Σc′ ; P(G, c) résoluble ⟺ Σc = 0 ⟺ choix cohérent. Donc les B(G, 1_u) sont tous isomorphes, et B(G, 1_u + 1_w) ≅ B(G, 0).
- **É4** (D l.75). m ≥ 3, tout v : B(C_m, 0) ≡_1 B(C_m, 1_v), ≢_2. Pour B seulement.
- **É5** (D l.82). A : séparés au tour 0. C (CNF canonique, Δ ≤ 3), deg v ≥ 1 : séparés au tour 1.
- **É6** (D l.94, cercle ii). G connexe, E ≠ ∅, ordre des arêtes commun : ≢_2 ; ≡_1 si δ(G) ≥ 2.
- **É7** (D l.99, cercle iii). G connexe, successeurs choisis indépendamment : ≢_2.
- **É8** (D l.105). Composantes G_i avec arête : résoluble ⟺ Σ_{G_i} c = 0 pour tout i ; B(G, c) ≅ B(G, c′) ⟺ multiensembles {{([G_i], Σ_{G_i} c)}} égaux.

### Externes ou conditionnels

- **É9** (D l.53). É3 pour B° [N 3.2 ou R 3.7].
- **É10** (D l.57). G connexe, E ≠ ∅, k ≥ 1, tout v, X ∈ {B, B°} : X(G, 0) ≡_k X(G, 1_v) ⟺ k < tw(G) ; donc s_X = tw(G). (⇐) B° : N 4.4, 4.2, 5.1 ; B : invariant de *preuve* de N 4.4 + H. (⇒) R 3.7 ou 3.13–3.14, N 5.1, (M).
- **É10′** (absent de D, découle de (M) et É10) : même seuil pour toute σ entre {INC} et σ_B.
- **É11** arbre : s = 1 [N, R]. **É12** grille L × L, L ≥ 2 : ≢_k si k ≥ L [N, R] ; ≡_k si k < L [W, N, H]. **É13** tore : s = 5, 6 pour L = 3, 4 [calc] ; 2L − 1 pour L ≥ 5 [T].
- **É14** (D l.92, cercle i) : É3, É10 inchangés [N, H]. **É15** (D l.110) : v ∈ G_j ⇒ s = tw(G_j) [N, R, H].
- **É16** (D l.114). Pour tout k, il existe G connexe avec B(G, 0) ≡_k B(G, 1_v) ; la résolubilité sur B n’est définissable ni dans C^ω_{∞ω} ni dans FPC [W ou T, É10, FPC].

## 3. Écarts

1. **Signature.** S l.14 ne donne que l’incidence ; D l.24 ajoute VAL, LOC, PAIR, BLOC. Le « choix cohérent » de S présuppose les blocs, donc la lecture est fidèle, mais l’écart n’est clos que par É10′, non énoncé.
2. **R2.** f = g = L, mais la confusion pour B repose sur un invariant lu dans une preuve extraite automatiquement (D l.61) et sur W, non lu. L ≥ 2 tacite. « calculé pour L ≤ 4 » (D l.79) : tw ou WL ? Tores : WL calculé jusqu’à 2-WL (D l.80), donc seuils 5 et 6 sans contrôle expérimental ; L ≥ 5 repose sur une prépublication.
3. **Quantificateur sur v.** Th. 2 (D l.57) ne quantifie pas v. Pour B, É3 rend « un v » et « tout v » équivalents ; pour B°, il faut É9. En §7, v compte.
4. **Ordre commun.** (i), (ii) : ordre commun (D l.90) ; (iii) : successeur libre de chaque côté (D l.99). S l.25 ne tranche pas. (ii) fixe les étiquettes à un échange près, hors modèle « charges cachées » ; (i) est la lecture littérale de R5. §6 omet la connexité, utilisée par (iii) via É3.
5. **Hypothèses tacites.** « Simple » absent de S (tore 2 × 2 exclu sans le dire). D l.107 exclut toute composante sans arête, au-delà du sommet isolé de charge 1 invoqué. C : une seule écriture en clauses.
6. **Décalage d’un cran.** É10 (⇐) lit N 4.4 « k + 1 pions, tw(G^s) ≥ k + 1 » ; la conclusion « tw(G), non tw(G) + 1 » (D l.68) dépend de cette convention, à vérifier contre N.
7. **Portée.** « Sépare FPC de P » (D l.116) exige que la classe {B(G, c) : Σc = 0}, close par isomorphisme, soit dans P ; D l.115 invoque Gauss avec étiquettes choisies sans prouver l’indépendance du choix. « Procédé borné par un k-WL » n’est pas défini.
8. **R1, R6.** R1 n’est pas exposé en forme (seulement D l.66) ; R6 n’apparaît que par [calc].
9. **Détails.** Anneau : base de récurrence non écrite (D l.78) ; (ii) pour m ≤ 2 non traité.

## 4. Non couvert

R6 et les [calc] ; vérification des prémisses N, R, H, W, T, ABD, FPC, F et de leurs conventions ; rang, CPT ; (ii) si δ = 1 hors arbres ; 1-WL pour (iii) ; multigraphes, sommets isolés ; graphe cubique (S l.17), seulement via É10. Pas de Lean.
