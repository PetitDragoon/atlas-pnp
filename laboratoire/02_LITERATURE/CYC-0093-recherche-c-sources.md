# CYC-0093 · Seconde recherche sur les idées de l'explorateur C

Statut — Seconde recherche du cycle (agent Claude Opus, contexte neuf), faite avec les mots de C. Carnet interrogé d'abord, puis pages HTML seulement (ar5iv, arXiv HTML, pages de résumé arXiv, moteur de recherche). Aucun PDF ouvert, aucun téléchargement, aucun code tiers exécuté. Les marques `[déduit]` sont de cet agent et ne sont pas relues. Rien n'est au registre.
Relevé — 2026-12-08

## Questions et réponses

**La partition à décalages exponentiels de C et la partition de B sont-elles connues ?** Oui. La partition de C est celle de Miller 2013, et son « lemme de l'écart » est leur lemme 4.4 (écart entre les deux plus grandes valeurs décalées). La partition de B est celle de Calinescu, Karloff et Rabani, et son lemme est le lemme 3.1 de Mendel 2007, avec la même preuve par le rapport |B(x, r − t)|/|B(x, r + t)| ; Mendel 2007 écrit l'exposant 16t/Δ, B écrit 8ρ/Δ, et l'inégalité de Jensen donne bien 8 `[déduit]`.

**Une décomposition « à remplissage gaussien » existe-t-elle ?** Pas pour des partitions sur le cube de Hamming : l'isopérimétrie force une décroissance au moins linéaire en ρ/Δ dans l'exposant `[déduit, élémentaire]`. L'analogue gaussien qui existe est unilatéral : les ensembles nuls aléatoires de Chang 2024 (théorème 3, exposant −λ²), déjà au dossier du bibliothécaire. C'est cette forme qui sert au minrang.

**Les idées 1 et 2 sont-elles publiées ?** Leur principe oui : c'est Caro–Wei orienté (Gruber 2011, puis Akbari et coauteurs, cités dans Asgarli 2025), déjà au dossier H. La forme « ordre sur les horaires, condition sur une boule » n'a pas été trouvée publiée. Elle domine la borne de Gruber sur ce graphe quand on restreint l'ordre aux horaires de départ `[déduit]`.

## Ce que le carnet savait déjà

Requêtes tapées le 8 décembre 2026, depuis la racine du projet.

`memoire.py mots` :
- « partition aléatoire décalages exponentiels » : aucune fiche ne contient tous les mots ; en tête, les familles 212, 281, 188, 175, la résolution ETH du 29 novembre. Aucune ne traite de partition métrique.
- « décomposition remplissage » : familles 133, 122, 211. Sans rapport.
- « partition faible diamètre » : familles 336, 237, 156, 329, 230… Sans rapport.
- « Caro Wei » : familles de physique statistique (233, 217, 375…). Le mot « Caro » n'y renvoie à rien d'utile.
- « ordre aléatoire ensemble sans cycle » : familles 176, 211, 188, puis la [résolution du codage d'index](../../fiches/2026-12-07-resolution-codage-d-index-par-le-minrang.md) et la famille 089.
- « plongement arbre » : familles 089, 098, 331, la résolution des arbres algébriques, le blocage des blocs écart.

`mots_sens.py`, -k 10 :
- « Partition aléatoire d'un espace métrique par décalages exponentiels avec probabilité de garder une boule entière » : familles 293, 110, 098, 103, 373, 125, fiche de fond 16. La famille 110 cite Bartal 1996 et Fakcharoenphol 2004 dans sa bibliographie, sans énoncé.
- « Décomposition aléatoire de faible diamètre à remplissage, lemme de protection d'une boule » : familles 337, 087, 269, 343, 175, 081. Aucune ne donne de lemme de remplissage.
- « Borne de Caro-Wei : ordre aléatoire des sommets et ensemble sans cycle d'un graphe orienté » : familles 176, 219, 181, 211, 180. Aucune fiche de Caro–Wei.
- « Plongement d'un espace métrique fini dans un arbre aléatoire, Bartal, FRT » : familles 211, 089, 333, 231, 336.

Recherche par `grep` des noms d'auteurs dans `fiches/`, `laboratoire/` et `memoire/` :
- La famille 089 cite Filtser 2025 (décomposition à remplissage optimale pour la largeur arborescente bornée), sans lien avec le minrang.
- Le tableau des [couplages et degrés prescrits](couplages-et-degres-prescrits-travaux-anterieurs.md) cite Miller 2013 (« à verser ») ; la bibliographie a sa ligne, « cité, non lu ».
- Bartal 1996 et Fakcharoenphol 2004 ont une ligne, « cité, non lu ».
- Le [dossier H](route-3sat-2026-12-08/H-concentration-inverse-et-minrang.md) donne le principe de Caro–Wei, la borne de Gruber α⃗(D) ≥ Σ_v 1/(1 + d⁺_v) et celle d'Akbari et coauteurs, lues dans Asgarli 2025. Caro 1979 et Wei 1981 y sont de mémoire.

Dossier du bibliothécaire, [CYC-0093-litterature.md](CYC-0093-litterature.md), lu en entier. Il avait : Chang 2024 (théorème 3, ensembles nuls aléatoires, exposant −λ²) ; Arora 2008 ; Manurangsi 2018 ; Rothvoss 2016 ; le fait « Potentiel » (un potentiel 1-lipschitzien φ garde les étiquettes avec φ(d) − φ(a) ≥ R). Il n'avait ni partition aléatoire de faible diamètre, ni lemme de remplissage, ni Caro–Wei.

**Bilan.** Le carnet connaissait le principe des idées 1 et 2 (dossier H) et le nom de Miller 2013, sans énoncé. Les idées 3, 4 et 5 sont neuves pour lui.

## Idée 1 · Ensemble sans cycle par une fonction de rang et une condition de boule

**Énoncé de C.** Pour toute ψ sur les horaires, l'ensemble S(ψ) des étiquettes u avec dist(a_u, d_u) ≥ R et ψ(a_u) < ψ(y) pour tout y ∈ B(d_u, R − 1) est sans cycle.

**Vérification `[déduit]`.** Si u → w avec u, w ∈ S(ψ), alors a_w ∈ B(d_u, R − 1), donc ψ(a_u) < ψ(a_w). ψ(a) croît strictement le long des arcs : pas de cycle. La condition dist(a_u, d_u) ≥ R écarte les boucles.

**Lien avec le carnet `[déduit]`.** Le fait « Potentiel » en est un cas particulier. Si φ est entière et 1-lipschitzienne et φ(d_u) − φ(a_u) ≥ R, tout y ∈ B(d_u, R − 1) vérifie φ(y) ≥ φ(d_u) − R + 1 > φ(a_u). L'idée 1 remplace la condition lipschitzienne globale par une condition locale autour de d_u.

**Littérature.** Le schéma « garder un sommet s'il précède tous ses voisins sortants dans un ordre » est celui de Gruber 2011 et d'Akbari et coauteurs `[lu : dossier H, d'après Asgarli 2025]`. Gruber 2011 : page arXiv lue, titre et revue confirmés, formule non affichée sur la page `[résumé seulement]`. Le passage des sommets (étiquettes) aux horaires, avec une boule, n'a pas été trouvé publié.

## Idée 2 · Caro–Wei local

**Énoncé de C.** Avec ψ un ordre uniforme des horaires, c_X(R) ≥ Σ_u 1/(1 + |B(d_u, R − 1)|), somme sur les étiquettes avec dist(a_u, d_u) ≥ R.

**Vérification `[déduit]`.** Comme a_u ∉ B(d_u, R − 1), la probabilité que a_u soit le premier des 1 + |B| horaires est 1/(1 + |B|). On somme.

**Amélioration et comparaison `[déduit]`.** Soit A l'ensemble des horaires de départ a_w. La condition de l'idée 1 ne sert que pour y ∈ A. Avec un ordre uniforme sur A :

  c_X(R) ≥ Σ_u 1/(1 + |B(d_u, R − 1) ∩ A|).

Chaque y de B(d_u, R − 1) ∩ A est le départ d'au moins une étiquette w, et u → w. Donc |B ∩ A| ≤ d⁺(u), et cette borne domine celle de Gruber sur les étiquettes sans boucle. Elle est strictement meilleure quand plusieurs étiquettes partagent un horaire de départ.

**Littérature.** Caro 1979 et Wei 1981 `[de mémoire ; attribution lue dans Asgarli 2025 par le dossier H]`. Forme orientée : Gruber 2011 `[résumé seulement]`, Akbari et coauteurs `[lu : dossier H]`, raffinements d'Asgarli 2025 `[lu : dossier H]`. Une requête sur des graphes de disques ou de distance n'a rien rendu (voir « Antériorité »).

## Idée 3 · Partition aléatoire à décalages exponentiels

**Lu : Miller 2013, ar5iv, section 4 `[lu]`.**
- Algorithme 2 : chaque sommet u tire δ_u ~ Exp(β) indépendamment ; chaque v rejoint le u qui minimise dist(u, v) − δ_u (bris d'égalité lexicographique). C'est la règle de C, « maximiser δ_c − dist(y, c) ».
- Lemme 4.2 : E[max δ_u] = H_n/β ; avec forte probabilité, δ_u = O(log n/β) pour tout u. Le diamètre (fort) d'un morceau est majoré par le plus grand décalage, d'où des morceaux de diamètre O(log n/β).
- Lemme 4.4 : pour d_1 ≤ … ≤ d_n arbitraires et δ_i ~ Exp(β) indépendants, la probabilité que les deux plus petites valeurs de d_i − δ_i soient à moins de c l'une de l'autre est O(βc) ; la preuve donne ≤ 1 − e^{−βc}, par absence de mémoire.
- Corollaire 4.5 : une arête est coupée avec probabilité O(β).
- Le mot « padded » n'apparaît pas ; il n'y a pas de lemme sur une boule.

**Le lemme de l'écart de C s'en déduit `[déduit]`.** Si l'écart entre la plus grande et la deuxième valeur de δ_c − dist(x, c) dépasse 2ρ, chaque y ∈ B(x, ρ) a le même centre que x (les valeurs bougent d'au plus ρ). Le lemme 4.4 avec c = 2ρ donne P ≥ e^{−2λρ}. J'ai refait l'argument directement : pour chaque centre c, conditionnellement aux autres décalages, P[δ_c > t + 2ρ | δ_c > t] ≥ e^{−2λρ} pour tout seuil t, puis on somme sur c. Le diamètre ≤ 2·max δ_c découle de dist(y, c) ≤ δ_c pour tout y du morceau de c.

**Forme « remplissage ».** Filtser 2019 (arXiv HTML, v3) `[lu]` définit une décomposition (β, δ, Δ)-à remplissage : partitions Δ-bornées, et pour tout v et γ ∈ [0, δ], P[B(v, γΔ) ⊆ P(v)] ≥ e^{−βγ}. Il adapte les décalages de Miller 2013 en loi exponentielle tronquée et en tire, pour sa construction, P[B(v, 4γΔ) ⊆ P(v)] ≥ e^{−32γ(1 + ln τ)}. Il attribue à Bartal 1996 le fait que tout graphe à n sommets admet une décomposition forte (O(log n), Ω(1))-à remplissage, c'est-à-dire P ≥ n^{−O(γ)} `[lu : attribution ; calcul en n^{−O(γ)} déduit]`.

**Conséquence de C `[déduit par C, non relu ici en détail]`.** c_X(R) ≥ ¼·F_s·(2N)^{−8(R−1)/(sQ)}. Le schéma est sûr : on ordonne les morceaux au hasard, on garde u si le morceau de a_u précède celui de d_u et si B(d_u, R − 1) reste dans son morceau ; ψ = rang du morceau satisfait l'idée 1. Les constantes ¼ et 8 n'ont pas été recalculées.

## Idée 4 · Partition de Calinescu, Karloff et Rabani

**Lu : Mendel 2007, ar5iv, section 3 `[lu]`.**
- **Lemme 3.1.** Pour tout espace métrique fini X et tout Δ > 0, il existe une loi sur les partitions Δ-bornées telle que, pour tout 0 < t ≤ Δ/8 et tout x ∈ X :
  P[B(x, t) ⊆ P(x)] ≥ (|B(x, Δ/8)| / |B(x, Δ)|)^{16t/Δ}.
- **Construction.** R uniforme dans [Δ/4, Δ/2], π permutation uniforme ; C_j = B(x_{π(j)}, R) privé des C_1, …, C_{j−1}. C'est la construction de B.
- **Preuve.** Conditionnellement à R = r : P[B(x, t) ⊆ P(x) | R = r] ≥ |B(x, r − t)|/|B(x, r + t)| (le premier point de B(x, r + t) dans l'ordre tombe dans B(x, r − t)). Puis découpage de [Δ/4, Δ/2] en blocs de longueur 2t, inégalité arithmético-géométrique et télescopage ; on obtient (|B(x, Δ/4 − t)|/|B(x, Δ/2 + t)|)^{16t/Δ}.
- **Remarque 3.1.** La loi est « précisément » celle de Calinescu, Karloff et Rabani ; Fakcharoenphol 2004 avait une estimation plus faible, de la forme 1 − O((t/Δ)·log(|B(x, Δ)|/|B(x, Δ/8)|)) `[lu, formule paraphrasée par l'outil de lecture]`.
- Sert au théorème 3.2 (arbres de partitions complètement remplis, exposant 16/α) et au théorème de Ramsey métrique (sous-ensemble de taille n^{1−ε} proche d'un ultramétrique, distorsion 128/ε).

**Le lemme de B est le lemme 3.1, avec la même preuve.** Seule la constante diffère. B écrit N^{−8ρ/Δ} pour ρ ≤ Δ/4. C'est exact `[déduit]` : par Jensen, P ≥ exp(E_R[log |B(x, R − ρ)| − log |B(x, R + ρ)|]). Avec f(r) = log |B(x, r)| croissante, l'espérance vaut (4/Δ)·(∫_{Δ/4−ρ}^{Δ/4+ρ} f − ∫_{Δ/2−ρ}^{Δ/2+ρ} f) ≥ (8ρ/Δ)·(f(Δ/4 − ρ) − f(Δ/2 + ρ)). D'où P ≥ (|B(x, Δ/4 − ρ)|/|B(x, Δ/2 + ρ)|)^{8ρ/Δ} ≥ N^{−8ρ/Δ}, pour ρ ≤ Δ/4. Le facteur 2 de Mendel 2007 vient du découpage en blocs entiers.

**Autres sources sur ce lemme.** Krauthgamer 2005 (« Measured descent », ar5iv) `[lu]` : lemme 1.7, pour toute mesure non dégénérée μ, une famille de décompositions ε(x, u)-remplie avec ε(x, u) = [16 + 16·log(μ(B(x, 2^u))/μ(B(x, 2^{u−3})))]^{−1}, où le remplissage veut dire P[B(x, εΔ) ⊄ P(x)] ≤ 1/2. Attribution : Calinescu, Karloff et Rabani, analyse de Fakcharoenphol, Harrelson, Rao et Talwar et de Fakcharoenphol 2004, extension aux mesures par Lee et Naor. Même article : module de décomposabilité α_X = O(log n) pour n points (Linial 1993, Bartal 1996), O(log λ_X) pour les doublants (Gupta 2003), O(d) pour un espace normé de dimension d, Ω(d) pour ℓ₁^d (Charikar 1998) `[lu : énoncés et attributions]`.

**Bartal 1996, Calinescu 2005, Gupta 2003, Fakcharoenphol 2004.** PDF seulement ; non ouverts. Leurs énoncés sont connus ici par Mendel 2007, Krauthgamer 2005 et Filtser 2019 `[lu : attributions]`. De mémoire : Bartal 1996 borne la probabilité de couper B(x, ρ) par O(log n)·ρ/Δ ; cette forme additive ne donne rien quand ρ/Δ ≫ 1/log n, d'où l'intérêt de la forme multiplicative de Mendel 2007 `[de mémoire]`.

## Idée 5 · Remplissage gaussien

**Ce qui est connu.**
- Module de séparation : Naor 2021 (ar5iv) `[lu]` le définit comme le plus petit σ tel que, à toute échelle Δ, une partition aléatoire Δ-bornée sépare x et y avec probabilité ≤ σ·d(x, y)/Δ. Valeurs : ≍ √n pour ℓ₂ⁿ, ≍ n pour ℓ₁ⁿ, ≍ n^{1/p} pour ℓ_pⁿ (1 ≤ p ≤ 2), attribuées à Charikar 1998 ; ≍ √n pour p > 2, Naor 2021 corrige Charikar 1998 (remarque 78). Bartal a introduit la notion ; Lee 2005b relie le module à l'extension lipschitzienne `[lu : attributions]`.
- Remplissage : O(log n) pour n points (Bartal 1996), O(d) pour un espace normé de dimension d, Ω(d) pour ℓ₁^d (Krauthgamer 2005, `[lu]`). Le O(√d) pour ℓ₂^d est de Charikar 1998 pour la séparation `[lu via Naor 2021]` ; pour le remplissage, `[de mémoire]`.
- Ces modules donnent tous une probabilité de la forme e^{−O(α)·ρ/Δ} : l'exposant est linéaire en ρ/Δ.
- Lee 2005b (« Extending Lipschitz functions via random metric partitions ») : PDF seulement, non ouvert ; son contenu est connu par Krauthgamer 2005, Naor 2021 et un résultat de recherche `[résumé seulement]`.

**Pas de partition à remplissage gaussien sur le cube `[déduit, élémentaire ; appuyé sur Harper 1966 et Kleitman 1966, de mémoire]`.** Soit une partition Δ-bornée de {0, 1}^Q, N = 2^Q, avec Δ = 2αQ, α < 1/2. Si chaque x garde B(x, ρ) dans son morceau avec probabilité p, une fraction moyenne p des points de chaque morceau S y a sa boule. Par Kleitman 1966, |S| ≤ |B(αQ)|. Par Harper 1966, la partie S′ des points gardés vérifie |S′|/|S| ≤ |B(αQ − ρ)|/|B(αQ)| ≈ (α/(1 − α))^ρ. Donc p ≤ N^{−(ρ/Δ)·2α·log₂((1−α)/α)} environ : exposant linéaire. Une borne N^{−C(ρ/Δ)²} échoue dès que ρ/Δ est petit, par exemple ρ = 1, Δ = Q/4, Q grand. La conjecture de C est fausse sous forme de partition.

**Ce qui est vrai : la forme unilatérale.** Chang 2024, théorème 3 `[lu par le bibliothécaire]` : pour un espace quasi-symétriquement hilbertien (donc le cube de Hamming), une loi sur les ensembles Z avec P[x ∈ Z et d(y, Z) ≥ λβτ] ≥ κ₀·(μ(B(y, 19βτ))/μ(B(y, βτ)))^{−λ²}. Seule la séparation d'un côté est demandée ; c'est le « remplissage gaussien » utile au minrang, et le bibliothécaire en a déjà tiré c_X(R) ≥ κ₀·N^{−(R/(βsQ))²}·E_s(X). Le théorème 4 du même article, sans hypothèse hilbertienne, revient à l'exposant linéaire (−8λ). Arora 2008 et ses ensembles nuls aléatoires sont la version à échelle fixe.

**Ce que la voie des partitions garde `[déduit]`.** Elle est élémentaire, entièrement prouvée, et ses constantes sont explicites (8, ¼). Chang 2024 a une constante β non chiffrée. Pour t = R/Q, la partition donne N^{−8t/s}, Chang 2024 κ₀·N^{−(t/(βs))²} pour t ≤ βs/2. La partition est meilleure à exposant égal dès que t > 8β²s. Si β < 1/16, cet intervalle [8β²s, βs/2] n'est pas vide.

## Antériorité

Requêtes génériques, moteur de recherche, 8 décembre 2026 :
1. `exponential shift clustering Miller Peng Xu padding probability ball "exp(-2" radius memoryless lemma` : Miller 2013, Filtser 2019, une thèse sur le même algorithme ; aucun lien avec un rang.
2. `"modulus of padded decomposability" Lee Naor "Extending Lipschitz functions via random metric partitions" ℓ2 sqrt(d) Charikar Chekuri Goel Guha Plotkin` : Krauthgamer 2005, Naor 2021, Lee 2005b (PDF), Filtser 2025.
3. `"padded decomposition" OR "low diameter decomposition" lower bound "minrank" OR "index coding" OR "induced acyclic subgraph"` : deux littératures séparées (Bar-Yossef 2006, version de revue de 2011, et le codage d'index ; décompositions à remplissage), rien qui les relie.
4. `Caro-Wei acyclic set directed graph random ordering lower bound "unit disk" OR "geometric graph" OR "distance graph" feedback vertex set complement` : Asgarli 2025, Gruber 2011 ; rien pour des graphes géométriques.
5. `"random partition" OR "probabilistic partition" lower bound linear index coding broadcast rate metric "ball" side information geometric` : Blasiak 2010 et ses suites ; aucun usage de partition aléatoire.
6. `spreading metrics directed feedback vertex set approximation Even Naor Schieber Sudan low diameter decomposition region growing` : Even 1998 et les métriques étalantes `[résumé seulement]`.

**Ce qui s'en approche le plus.** Even 1998 coupe tous les cycles d'un graphe orienté par croissance de régions dans une métrique (« spreading metric ») tirée d'un programme linéaire `[résumé seulement]`. C'est le sens inverse : un petit ensemble de coupure, pas un grand ensemble sans cycle minorant un rang ; et la métrique n'est pas donnée.

**Conclusion.** Aucun travail trouvé n'emploie une décomposition aléatoire de faible diamètre pour minorer un minrang, une longueur de code d'index, un rang à support prescrit, ou le plus grand sous-graphe induit sans cycle d'un graphe défini par une distance. Six requêtes ne prouvent pas l'absence.

## Verdicts

| Idée | Verdict | Source | Test en une phrase |
|---|---|---|---|
| 1. Ensemble sans cycle par ψ et une boule | Déjà dans le carnet dans son principe (dossier H, Caro–Wei orienté ; fait « Potentiel », qui en est un cas particulier) ; la forme sur les horaires n'est pas retrouvée | Gruber 2011, Asgarli 2025 | Sur les instances du cycle 89 (r = 2, Q ≤ 6), comparer le meilleur S(ψ) au plus grand ensemble sans cycle exact et au meilleur potentiel lipschitzien. |
| 2. Caro–Wei local | Principe déjà dans le carnet (Gruber 2011 au dossier H) ; la forme par boules d'horaires non retrouvée ; sa variante restreinte à A domine Gruber `[déduit]` | Caro 1979, Wei 1981, Gruber 2011 | Calculer, sur les mêmes instances, Σ 1/(1 + |B(d_u, R − 1) ∩ A|), la borne de Gruber, celle d'Akbari et coauteurs et c_X(R) exact. |
| 3. Décalages exponentiels et lemme de l'écart | Retrouvée par la bibliographie | Miller 2013, lemmes 4.2 et 4.4 `[lu]` ; forme « remplissage » dans Filtser 2019 `[lu]` | Recalculer les constantes ¼ et 8 de c_X(R) ≥ ¼·F_s·(2N)^{−8(R−1)/(sQ)} et les comparer à la borne de Chang 2024 sur la plage t ≤ βs/2. |
| 4. Partition de Calinescu, Karloff et Rabani | Retrouvée par la bibliographie, preuve comprise | Mendel 2007, lemme 3.1 `[lu]` (exposant 16t/Δ) ; la constante 8 de B est juste par Jensen `[déduit]` | Faire relire la preuve par Jensen, et tracer P[B(x, ρ) ⊆ P(x)] mesuré sur un petit cube de Hamming contre (|B(x, Δ/4 − ρ)|/|B(x, Δ/2 + ρ)|)^{8ρ/Δ}. |
| 5. Remplissage gaussien | Non retrouvée sous forme de partition, et fausse sous cette forme sur le cube `[déduit]` ; la forme unilatérale est retrouvée | Chang 2024, théorème 3 (déjà au dossier du bibliothécaire) | Calculer, pour Q = 20 et Δ = Q/4, la borne isopérimétrique |B(Q/8 − 1)|/|B(Q/8)| et constater qu'elle reste loin de 1 alors que N^{−C(1/Δ)²} → 1. |

## Non vérifié

- Bartal 1996, Calinescu 2005, Gupta 2003, Fakcharoenphol 2004, Charikar 1998, Lee 2005b, Linial 1993, Even 1998 : PDF ou pages non ouvertes. Leurs énoncés viennent d'attributions lues dans Mendel 2007, Krauthgamer 2005, Filtser 2019, Naor 2021, ou de mémoire.
- Gruber 2011 : la formule α⃗(D) ≥ Σ 1/(1 + d⁺_v) n'est pas affichée sur la page arXiv ; elle vient du dossier H.
- La formule de la remarque 3.1 de Mendel 2007 est une paraphrase de l'outil de lecture.
- Le O(√d) du remplissage de ℓ₂^d est de mémoire ; seul le module de séparation √n est lu (Naor 2021).
- Les revues de Mendel 2007 (J. Eur. Math. Soc. 9, 2007) et de Miller 2013 (SPAA 2013) sont de mémoire ; les pages lues ne les affichent pas.
- Tous les `[déduit]` : preuve par Jensen de la constante 8, lemme de l'écart de C, borne de Caro–Wei restreinte à A, contre-exemple isopérimétrique sur le cube, comparaison avec Chang 2024. Le contre-exemple suppose la monotonie de |B(j)|/|B(j + ρ)| en j < Q/2 et l'énoncé de Kleitman 1966, tous deux de mémoire.
- La borne de C, ¼·F_s·(2N)^{−8(R−1)/(sQ)}, n'est pas recalculée ici.

## Sources

- Miller 2013 — G. L. Miller, R. Peng, S. C. Xu, « Parallel graph decompositions using random shifts » `[lu : ar5iv, définition 1.1, algorithme 2, lemmes 4.1 à 4.4, corollaire 4.5]`.
- Mendel 2007 — M. Mendel, A. Naor, « Ramsey partitions and proximity data structures » `[lu : ar5iv, lemme 3.1, sa preuve, remarque 3.1, théorèmes 1.1 et 3.2]`.
- Filtser 2019 — A. Filtser, « On strong diameter padded decompositions » `[lu : arXiv HTML v3, définition, théorème 1, attributions]`.
- Krauthgamer 2005 — R. Krauthgamer, J. R. Lee, M. Mendel, A. Naor, « Measured descent » `[lu : ar5iv, définitions 1.1 à 1.3, lemme 1.7, remarque 1.1]`.
- Naor 2021 — A. Naor, « Extension, separation and isomorphic reverse isoperimetry » `[lu : page de résumé et ar5iv, définition du module de séparation, valeurs pour ℓ_pⁿ]`.
- Gruber 2011 — H. Gruber, « Bounding the feedback vertex number of digraphs in terms of vertex degrees » `[résumé seulement : page arXiv]`.
- Asgarli 2025 `[lu par le dossier H]`.
- Chang 2024 `[lu par le bibliothécaire : théorèmes 3 et 4]`.
- Arora 2008 `[lu par le bibliothécaire]`.
- Bartal 1996 `[de mémoire ; attribution lue dans Filtser 2019 et Krauthgamer 2005]`.
- Calinescu 2005 — G. Calinescu, H. Karloff, Y. Rabani, « Approximation algorithms for the 0-extension problem » `[de mémoire ; attribution lue dans Mendel 2007 et Krauthgamer 2005]`.
- Fakcharoenphol 2004 `[de mémoire ; attribution lue dans Mendel 2007]`.
- Gupta 2003 — A. Gupta, R. Krauthgamer, J. R. Lee, « Bounded geometries, fractals, and low-distortion embeddings » `[de mémoire ; attribution lue dans Krauthgamer 2005]`.
- Charikar 1998 — M. Charikar, C. Chekuri, A. Goel, S. Guha, S. Plotkin, « Approximating a finite metric by a small number of tree metrics » `[de mémoire ; valeurs lues dans Naor 2021 et Krauthgamer 2005]`.
- Linial 1993 — N. Linial, M. Saks, « Low diameter graph decompositions » `[de mémoire ; attribution lue dans Krauthgamer 2005]`.
- Lee 2005b — J. R. Lee, A. Naor, « Extending Lipschitz functions via random metric partitions » `[résumé seulement : résultat de recherche ; attributions lues dans Krauthgamer 2005 et Naor 2021]`.
- Even 1998 — G. Even, J. Naor, B. Schieber, M. Sudan, « Approximating minimum feedback sets and multicuts in directed graphs » `[résumé seulement : résultat de recherche]`.
- Caro 1979, Wei 1981 `[de mémoire]`.
- Harper 1966, Kleitman 1966 `[de mémoire : isopérimétrie des sommets et ensembles de diamètre borné dans le cube]`.
- Bar-Yossef 2006 (version de revue de 2011), Blasiak 2010 `[déjà au carnet ; revus en résultats de recherche]`.
- Filtser 2025 `[déjà au carnet, famille 089]`.
- Pièces du carnet : [dossier du bibliothécaire](CYC-0093-litterature.md), [dossier H](route-3sat-2026-12-08/H-concentration-inverse-et-minrang.md), [couplages et degrés prescrits](couplages-et-degres-prescrits-travaux-anterieurs.md).
