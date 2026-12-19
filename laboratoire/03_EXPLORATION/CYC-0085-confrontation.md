# CYC-0085 · Confrontation des explorations A, B et C (4 décembre 2026)

Rapports ouverts ensemble à la phase 5 :
- A (`CYC-0085-A.md`, énoncé et littérature) ;
- B (`CYC-0085-B.md`, énoncé et carte) ;
- C (`CYC-0085-C.md`, empreinte 36fa3cb1…, énoncé seul, scellé jusqu'à cette phase).

Littérature : `02_LITERATURE/CYC-0085-litterature.md`. Seconde recherche avec les mots de C : `02_LITERATURE/CYC-0085-recherche-c.md` (verdict : recâblage par types de portes non retrouvé ; vue locale et identités de translation déjà dans le carnet).

## Verdict global

**Aucune des issues (a), (b), (c) de R2 n'est atteinte.** Les trois explorateurs s'arrêtent au même endroit et le nomment de la même façon : il manque une information sur Eₘ **propre aux circuits**, d'une précision relative 1/poly(n), alors que tous les outils disponibles (comptages, isopérimétrie, symétries, injections) ne voient Eₘ qu'à travers son cardinal ou ses symétries. En revanche, la confrontation dégage un ensemble d'énoncés démontrés, convergents et contrôlés exactement, qui expliquent **pourquoi** quatre cycles du carnet (15, 17, 22, 27) ont buté sur la même loi.

## Verdicts par explorateur

| | A | B | C |
|---|---|---|---|
| Issue de R2 | aucune | aucune | aucune |
| Résultat central démontré | Proposition 1 : Δₙ ≤ TV(ν, η₂₃) = 1 − η₂₃(Eₘ), le test optimal étant « F ∈ Eₘ » ; en degré deux, **Bₙ ≤ 1 − η(Eₘ)** | Raffinement de C-129 par classes : κₙ ≥ 2^(p+t)·c/\|Eₘ\| (c = nombre de classes modulo P rencontrées par Eₘ₋d) ; le mur des injections ne mord que pour β < 2/3 | Vue locale exacte (ν_π = loi des dérivées en un point uniforme) et identités de Fourier ν̂(λ, μ) = ν̂(λ, μ Δ λ_k) |
| Impossibilité de méthode | Proposition 2 et construction D4 : aucun argument qui n'emploie que le cardinal et l'isopérimétrie le long de H ne décide (a) ni (c) | Quatre familles d'outils échouent sur O5 (comptages, symétries, injections à +k portes, dédoublement sans contrôle) | Proposition 7 : aucune preuve fondée sur les seules symétries de Eₘ (orbites de taille ≤ 2^(n+1)·n!) |
| Variables inessentielles | Proposition 5 : injection à **une** porte, ρₙ ≤ 1/(1 + σ′·ē) ; heuristique ν(∃) ≈ 3,7·10⁻⁶ à n = 103 | Lemme du dédoublement à coût nul : ρ ≤ 1/(1 + D̄) ; valeurs exactes à n = 5 : ν(∃) = 0,536 → 0,167 → 0,033 (j = 4, 5, 6) | Minorants exacts 1 − r_Q ≥ ν(Deg), 1 − r_K ≥ ν(Deg′) ; heuristique ν(∃) ≈ n·(n/m)² |
| Lois des descriptions | μ_T a un support de fonctions équilibrées : elle ne se repondère pas en ν (faute de portée du dossier) | μⱼ(∃ inessentielle) ≥ 1/8 pour tout j (porte de sortie constante) ; ≥ 0,98 en simulation | Proposition 6 : TV(μ_circ, U_π) ≥ 1/8 quelle que soit la longueur |
| Lemme manquant nommé | M1 : η₂₃(Eₘ) → 1, ou équirépartition des classes creuses ; M2 : ρₙ = o(1/n) | D̄ = ω(n) | (S_Q), (S_K) : sensibilité locale des dérivées D_iF sous ν ; ou H_rep (concentration des représentations minimales) |
| Confiance pour (a) | non chiffrée ; η₂₃(Eₘ) → 0 pressenti [Inférence] | voie (b) par O5 « très probablement fermée » | ≈ 55 % pour Δₙ → 0 |

**Contrôle de la direction.** J'ai relu à la main la proposition 1 de A (la partie positive de ν − η₂₃ vit sur Eₘ, d'où l'égalité TV = 1 − Σ_c |S_c|²/(|Eₘ|Q)), le raffinement par classes de B (application constante sur les classes G + P, injective sur les classes), la proposition 7 de C, et l'injection à une porte de A (unicité de l'indice d'invariance). Je n'y ai trouvé aucune erreur. Cette relecture n'est pas la critique.

## Prémisses communes

1. **Invariance de Eₘ par translation des entrées, permutation des variables et négation de la sortie, pour m ≥ 1** (A, B, C ; déjà dans le carnet, fiche 54).
2. **ν(x_i inessentielle) = |Eₘ(n−1)|/|Eₘ(n)|**, par la constante gratuite (A, B, C, bibliothécaire).
3. **Les lois de circuits tirés au hasard sont loin de ν**, d'au moins 1/8, par la porte de sortie constante (B et C indépendamment, A par le support équilibré de μ_T). Toute la littérature retenue par le bibliothécaire (Brodsky 2008) porte sur ces lois : elle ne s'applique pas.
4. **Q et K acceptent les fonctions dégénérées** (une ligne nulle) : r_Q + r_K ≤ 2 − 2·ν(∃ i inessentielle). La conséquence de la carte (O5) est juste, avec la précision de A : l'événement est inclus dans un événement du profil, il n'en est pas un.

## Mécanismes distincts

- **A transforme la distance de profil en une question de stabilité** : Δₙ et Bₙ sont majorés par la masse que l'addition d'une forme aléatoire fait sortir de Eₘ. C'est un énoncé qui touche directement C-090 (Bₙ ≤ 1 − η(Eₘ)), que ni B ni C ne voient.
- **B compte par classes modulo P** et montre que le mur annoncé par la carte (O4) était trop pessimiste : pour les familles fibre à fibre, il ne mord que pour β < 2/3. Il est le seul à donner des valeurs exactes à n = 5 (9 548 688 fonctions à j = 6) et à mesurer l'écart entre ν et les descriptions.
- **C passe par la vue locale et Fourier**, réduit r_Q et r_K à des événements de sensibilité des dérivées, et propose la seule opération nouvelle : **le recâblage par permutation des types « ET » d'une porte**, qui conserve la taille et déplace le profil. Elle n'a été retrouvée ni dans le carnet ni dans la littérature.

## Obligations de la carte

| nº | Sort |
|---|---|
| O1 | Confirmée par B (q_n, k_n explicites ; DAG dans le budget dès n ≥ 15 ; négation de C-090 seulement pour β ≤ 1/4) |
| O2 | Confirmée ; invariant qui tombe : Q et K acceptent tout pour n ≤ 5, donc **aucune longueur calculable ne mesure r_Q ou r_K** |
| O3 | Déduction juste pour μ_T, mais **hors sujet** (A : support équilibré ; B, C : écart ≥ 1/8) |
| O4 | Démontrée pour une injection seule ; **à reformuler** pour les familles fibre à fibre (B) |
| O5 | Non décidée ; heuristiques des trois côtés : ν(∃) → 0 |
| O6 | Réponse négative quantifiée : la multiplicité biaise massivement (≥ 1/8) |
| O7 | A : un minorant de θ_k ne suffit pas, il faut θ_k → 1, ce qui échoue à au moins un niveau sur 103 (proposition 4) |
| O8 | Fait : tables exactes à n = 4 (tout j) et n = 5 (j ≤ 6) |
| O9 | À rédiger |

## Ce que devient le pronostic de la direction

Le pronostic révisé des notes (une part fixe des fonctions ignorerait une variable, par l'heuristique des descriptions e⁻²) est **contredit** : la loi des descriptions surestime massivement cette part, et les valeurs exactes sous ν chutent vite (0,033 à n = 5, j = 6). Les trois explorateurs prévoient ν(∃) → 0, donc la voie (b) par les variables inessentielles est très probablement fermée. Le pronostic initial (issue a attendue) reste plausible mais non démontré.

## Idée de C

Seconde recherche (`CYC-0085-recherche-c.md`) : verdict « non retrouvée après la seconde recherche » pour le recâblage par types de portes ; la vue locale et les identités de translation sont déjà dans le carnet (fiches 54, 48). L'idée de C est retenue **en partie** : la vue locale et les identités de translation étaient déjà au carnet (fiches 54, 48) ; la proposition 7 donne la forme exacte d'une impossibilité que le bibliothécaire n'avait qu'esquissée ; le recâblage par types de portes, non retrouvé, est versé comme ingrédient à examiner.

## Décision pour la suite du cycle

Les notes de la direction prévoyaient d'arrêter après la confrontation si aucune issue n'était atteinte. L'énoncé (« Réussite ») prévoit au contraire, pour un résultat partiel, de donner l'énoncé démontré, ce qui reste ouvert au même critère et l'ingrédient qui manque. Je suis l'énoncé : la phase 6 rédige un **résultat partiel consolidé** au niveau 3 :
1. la proposition 1 de A (Δₙ ≤ 1 − η₂₃(Eₘ), Bₙ ≤ 1 − η(Eₘ)) ;
2. les trois impossibilités de méthode (cardinal et isopérimétrie : A ; symétries : C ; injections : B, avec son raffinement par classes) ;
3. les injections sur les variables inessentielles (A, proposition 5 ; B, dédoublement) ;
4. l'écart ≥ 1/8 des lois de circuits tirés au hasard ;
5. les tables exactes à n = 4 et 5 ;
6. les lemmes manquants M1, M2, (S_Q), (S_K), H_rep, et le recâblage par types de portes.
Motif : ces énoncés expliquent pourquoi les cycles 15, 17, 22 et 27 ont buté, et chacun servira à toute reprise de la loi du profil sous ν.
