# CYC-0087 · Littérature

Bibliothécaire du cycle (`bibliothecaire-cyc87`, Claude Opus 5.5), 7 décembre 2026. Phase 2, protocole 2. Lectures : `AGENTS.md`, `.claude/workflow-agentique.md`, `RESEARCH_PROTOCOL.md` (phase 2), `spec.md` et `notes-direction.md` du cycle, fiche de cadrage de T3. Je n'ai lu ni `memoire/evaluation/`, ni aucun travail de l'explorateur C. Aucune opération git, aucun téléchargement. Pages web lues : pages `abs/` d'arXiv, rendus HTML ar5iv et arxiv.org/html, notices de revues, sans aucune donnée du projet dans les requêtes. Je n'ai ouvert aucun lien PDF. Les pages HTML ont été lues par extraction (outil de lecture web) : je marque `[lu]` ce qui vient du texte de l'article ainsi extrait, `[résumé seulement]` ce qui vient du résumé ou d'une notice, `[de mémoire]` le reste.

## En bref

- **Sur 𝔽₂, la cible est fausse : le degré reste borné.** Pour tous k, r ≥ 1, d_NS^{𝔽₂}(G_{k,r}) ≤ 3, donc d_PC^{𝔽₂}(G_{k,r}) ≤ 3. La déduction (§ 3.1 et § 3.2) vient du théorème le plus général que j'ai trouvé : De Loera, Hillar, Malkin et Omar (2010), théorème 2.1. Ce théorème caractérise les graphes dont le codage de Bayer a, sur 𝔽₂, un certificat de degré un : il faut une famille de 4-cycles sans corde qui couvre chaque arête un nombre pair de fois, avec une parité d'orientation impaire.
  - G_{k,r} possède une telle famille, faite de (r + 1)(2k + 1) 4-cycles. Elle couvre chaque arête exactement deux fois : c'est une quadrangulation du plan projectif, de caractéristique d'Euler V − E + F = 1.
  - Je transporte l'argument directement dans le codage booléen figé de l'énoncé (§ 3.2, `[Inférence du bibliothécaire]`). J'obtiens un certificat explicite de degré 3, somme de certificats locaux de degré 3 (un par 4-cycle) et de degré 2 (un par arête).
  - Contrôle par calcul exact sur 𝔽₂ : d_NS^{𝔽₂} = 3 pour G_{2,1}, G_{3,2} et G_{4,3} (le degré 2 échoue, le degré 3 réussit). L'identité globale est vérifiée sur six couples (k, r).
- **Antériorité.** G_{2,1} est le graphe de Grötzsch, traité par De Loera, Hillar, Malkin et Omar (exemple 2.3 : certificat de degré un sur 𝔽₂, codage de Bayer, par des 4-cycles sans corde) `[lu]`. De Loera, Lee, Malkin et Margulies (2008) rapportent des certificats de degré un sur 𝔽₂ pour les graphes de Mycielski testés `[lu]`. Je n'ai trouvé aucune source qui traite G_{k,r} pour tout k. La déduction tient cependant en une étape : appliquer le théorème 2.1 à la quadrangulation projective, dont la structure est classique (Youngs, 1996).
- **Sur ℚ, et plus généralement en caractéristique différente de 2, aucune source ne donne la cible.** Le théorème le plus proche est celui de Romero et Tunçel (2022), théorème 1 : codage de Bayer, sur tout corps algébriquement clos de caractéristique ne divisant pas k (ℚ̄ et 𝔽̄₂ compris). Son hypothèse de maille g > 4k tombe, car G_{k,r} a une maille de 4. Les auteurs proposent eux-mêmes, en conclusion, de remplacer les forêts par des graphes biparts `[lu]`.
- **Première implication non justifiée : un lemme « voisinages biparts ⇒ pas de certificat de bas degré » ne peut pas valoir sur tout corps.** Romero et Tunçel couvrent la caractéristique 2. Or les G_{k,k−1} ont une maille impaire 2k + 1 qui tend vers l'infini, et un degré au plus 3 sur 𝔽₂. Un tel lemme doit donc employer un ingrédient propre à la caractéristique 0 (ou impaire).
  - Le certificat de 𝔽₂ se relève sur ℚ en degré constant, mais seulement jusqu'à « 2·W(C₀) appartient à l'idéal ». Ici W(C₀) est le nombre d'enroulement de la coloration le long du cycle de base (§ 3.2).
  - Ce qui reste à réfuter, « un cycle impair a un enroulement nul », est un énoncé de comptage modulo 2. Ce type d'énoncé est difficile en caractéristique différente de 2 dans d'autres familles (Grigoriev 1998 ; Buss, Grigoriev, Impagliazzo et Pitassi 2001). Ce n'est qu'une piste `[Inférence]`.
- **Maille impaire confirmée** : min(2k + 1, 2r + 3), avec une preuve courte au § 2 et un contrôle par calcul pour 1 ≤ k, r ≤ 6. Maille 4 dès que k ≥ 2.
- **Correction de la fiche de cadrage.** « Tout certificat du Nullstellensatz pour la 3-coloration a un degré au moins 4 » (De Loera, Lee, Margulies et Onn 2009, théorème 3.13) vaut pour le codage de Bayer sur ℂ, avec le degré mesuré sur les multiplicateurs `[lu]`. Ce n'est ni le codage booléen ni la convention deg(g_p·p) de l'énoncé : sur 𝔽₂, en codage booléen, K₄ se réfute au degré 3 (contrôle du § 3.2).

## 1. Ce que le carnet savait déjà

**État de l'index.** `~/.cache/second-cerveau/pnp/manifeste.json` date du 7 décembre à 0 h 27, et `memoire/par-sens.md` du 7 décembre à 0 h 26. Une fiche a été modifiée après la reconstruction : `2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant.md`, à 11 h 36. Elle ne mentionne ni le Nullstellensatz ni la coloration (`rg -il nullstellensatz fiches/`). Je n'ai pas reconstruit l'index, ce que la consigne m'interdit ; l'écart est signalé ici.

**Questions posées au carnet.**

1. Quel degré faut-il à une réfutation du Nullstellensatz ou du calcul polynomial pour prouver qu'un graphe n'a pas de 3-coloration ?
2. Si tous les petits voisinages d'un graphe se colorient, une preuve algébrique de non-coloriabilité doit-elle avoir un grand degré ?
3. Comment la topologie (Borsuk–Ulam, complexe de voisinage) minore-t-elle le nombre chromatique des graphes de Mycielski ou des quadrangulations ?
4. Une fonctionnelle linéaire qui annule les axiomes jusqu'au degré d (pseudo-espérance, design) prouve-t-elle une minoration de degré ?

**Requêtes tapées et ce qu'elles ont rendu.**

| Requête | Rendu utile |
|---|---|
| Sens (`mots_sens.py … -k 10`), question 1 | Fiche de cadrage T3 (rang 1, section T3) ; pequalnp du 6 décembre (« Le démenti d'une annonce de P = NP ») ; familles 106, 157 et 184 (coloration, mais pas de degré algébrique) ; méthode polynomiale ; Kneser ; Kakeya ; clique monotone. |
| Sens, question 2 | Fiche de cadrage T3 (rang 1) ; familles 184, 157, 106, 169 et 160 ; Kneser ; « deux voisins après coupure ». Aucune ne traite le degré d'un certificat de coloration. |
| Sens, question 3 | Kneser (rang 1) ; fiche de cadrage T3 ; familles 184, 156, 157, 158 et 059 ; arbres algébriques ; clique monotone. Rien sur les quadrangulations ni sur les graphes de Mycielski généralisés. |
| Sens, question 4 | Riemann (relevés thêta) ; fiche de cadrage T3 (rang 2) ; cap set ; familles 193 et 192 ; PCP ; Kakeya. Rien sur les designs du Nullstellensatz. |
| `memoire.py mots "Nullstellensatz degré coloration"` | Fiche de cadrage T3 ; pequalnp du 6 décembre. |
| `memoire.py mots "Mycielski"` | Les deux mêmes fiches. |
| `memoire.py mots "maille impaire"` | Fiche de cadrage T3 ; familles 218, 285 et 216 (hors sujet). |
| `memoire.py mots "calcul polynomial degré"` | Méthode polynomiale, IP = PSPACE, blocage « séparation algébrique sur les bits », nombreuses familles hors sujet. |
| `memoire.py mots "Kneser Borsuk"` | Kneser ; fiche de cadrage T3. |
| `memoire.py mots "plan projectif"` | pequalnp du 4 décembre (plan projectif d'ordre 3, sans rapport avec les quadrangulations) ; familles hors sujet. |
| `rg -il nullstellensatz fiches laboratoire` | Fiche de cadrage, pequalnp du 6 décembre, famille 201, méthode polynomiale ; dans le laboratoire, des dossiers de travaux antérieurs sans rapport (familles 016 et 107, treillis, VP/VNP), le catalogue des preuves d'absence et le jet 05 du schéma transportable (non modifié). |
| `rg -il "grötzsch\|quadrangulation\|youngs\|nombre d.enroulement\|winding number\|plan projectif"` | Aucune occurrence pertinente : Poincaré, familles 196 et 348, pequalnp du 4 décembre. |
| Bibliographie (`rg` dans `memoire/bibliographie*.csv`) | Romero et Tunçel, Lauria et Nordström, Conneryd et coauteurs, De Loera, Lee, Margulies et Onn, Stiebitz sont en attente dans `2026-12-06-route-preuves.csv`, la construction de Mycielski dans `2026-12-06-veille-pequalnp.csv`. Buss, Grigoriev, Impagliazzo et Pitassi 2001 est au registre maître. Aucune ligne pour De Loera, Hillar, Malkin et Omar, ni pour Youngs, Kaiser et Stehlík, Van Ngoc et Tuza, Gyárfás, Jensen et Stiebitz. |

**Lus en entier.** Fiche de cadrage T3 (`2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md`) ; fiche [Kneser](../../fiches/2026-12-03-resolution-kneser-par-borsuk-ulam.md) ; dans la fiche pequalnp du 6 décembre, les questions et réponses et la section « Le démenti d'une annonce de P = NP ». Lus en tête (questions et réponses) : familles 106, 156, 157, 160, 169 et 184. Lu aussi l'entrée T3 de `lectures-necessaires.md` et l'en-tête de `laboratoire/07_EXPERIMENTS/certificats/degre.py` (cycle 32 : certificats de degré sur des cercles de lampes, par moindres carrés sur ℚ, sans rapport direct avec le codage figé).

**Ce que le carnet sait, pour ce cycle.**

- Le témoin du démenti (pequalnp, article A-393) : G_{3,2} est resté « indécidé » au degré 4 et a été réfuté au degré 5, avec une méthode, un codage et un corps inconnus. La fiche de cadrage en tire l'échelle sans borne, sans preuve que la croissance continue.
- Les bornes de degré connues pour la coloration (Romero et Tunçel ; Lauria et Nordström ; Conneryd et coauteurs), lues sur leur résumé.
- La méthode topologique de minoration du nombre chromatique (Kneser). Cette fiche signale que les bornes topologiques sont triviales sans 4-cycles. Les G_{k,r} en ont beaucoup, puisque leurs faces sont des 4-cycles.
- **Ce que le carnet n'avait pas.**
  - La caractérisation des certificats de degré un sur 𝔽₂ (De Loera, Hillar, Malkin et Omar).
  - Le fait que les G_{k,r} sont des quadrangulations du plan projectif (Youngs ; Kaiser et Stehlík).
  - Le lien entre les deux : la non-orientabilité du plan projectif fournit un certificat de degré constant sur 𝔽₂.
  - Le carnet attribuait aussi à De Loera, Lee, Margulies et Onn une borne « degré ≥ 4 » plus générale que celle qu'ils démontrent.

## 2. La famille G_{k,r} : maille impaire, maille, structure projective

**Maille impaire = min(2k + 1, 2r + 3).** `[Preuve du bibliothécaire]`, contrôlée par calcul (parcours en largeur sur le revêtement double de parité) pour 1 ≤ k ≤ 6 et 1 ≤ r ≤ 6 : les 36 valeurs coïncident avec la formule.

1. *Cycles impairs sans z.* L'application (v, i) ↦ v est un homomorphisme de G_{k,r} − z vers C_{2k+1}. Un cycle impair de G_{k,r} − z s'envoie sur une marche fermée impaire de C_{2k+1}, qui a une longueur au moins 2k + 1. La borne est atteinte par le cycle de la couche 0.
2. *Cycles impairs par z.* Un tel cycle est z, (v, r), P, (w, r), z, où P est un chemin de G_{k,r} − z, de longueur |P| impaire. Les arêtes entre couches changent la couche de ±1, et P part de la couche r pour y revenir : il en a donc un nombre pair. P contient alors au moins une arête de la couche 0, donc au moins r descentes et r montées, et |P| ≥ 2r + 1. Égalité : notons 0 et 1 deux sommets voisins du cycle. On descend de la couche r à la couche 0 en alternant les positions 0 et 1, on prend l'arête 0–1 de la couche 0, puis on remonte en alternant les positions opposées. À chaque couche, les deux brins occupent des positions différentes : le chemin est simple, et ses extrémités dans la couche r sont distinctes. On obtient un cycle de longueur 2r + 3, pour tous k ≥ 1 et r ≥ 1.
3. Pour r ≥ k − 1, la maille impaire vaut donc 2k + 1, et elle ne dépend plus de r. Pour G_{k,k−1}, elle vaut 2k + 1.

**Maille = 4 pour k ≥ 2 et r ≥ 1.** z, (v, r), (w, r − 1), (u, r) est un 4-cycle quand u et v sont les deux voisins de w. Il n'y a pas de triangle : l'homomorphisme exclut les triangles hors de z pour k ≥ 2, et la couche r n'a pas d'arête interne. Pour k = 1, la couche 0 est un triangle. Les hypothèses « maille > 4k » (Romero et Tunçel) et « graphe localement clairsemé » (Conneryd et coauteurs) tombent donc toutes deux.

**Quadrangulation du plan projectif.** `[Vérification du bibliothécaire]` Notons v_m (m ∈ ℤ/(2k + 1)) les sommets du cycle. La famille ℱ de 4-cycles suivante couvre chaque arête de G_{k,r} exactement deux fois (contrôle par programme pour 1 ≤ k, r ≤ 6) :

- **base**, pour chaque m : (v_m, 0), (v_{m+1}, 1), (v_{m+2}, 0), (v_{m+1}, 0) ;
- **étages**, pour 0 ≤ i ≤ r − 2 et chaque m : (v_m, i+1), (v_{m+1}, i), (v_{m+2}, i+1), (v_{m+1}, i+2) ;
- **sommet**, pour chaque m : (v_m, r−1), (v_{m+1}, r), z, (v_{m−1}, r).

On a |ℱ| = (r + 1)(2k + 1), d'où V − E + F = (2k + 1)(r + 1) + 1 − (2k + 1)(2r + 2) + (2k + 1)(r + 1) = 1, la caractéristique d'Euler du plan projectif. Youngs (1996) a montré qu'une quadrangulation non bipartie du plan projectif a un nombre chromatique égal à 4 `[résumé seulement]`, par une notice reprise dans Kaiser et Stehlík (2015) et Esperet et Stehlík (2018). Kaiser et Stehlík (2015) étendent ce résultat à l'espace projectif de dimension n, avec la borne χ ≥ n + 2. Ils citent les graphes de Mycielski parmi leurs exemples `[résumé seulement]`.

**χ(G_{k,r}) = 4 (fait admis par l'énoncé).** Sources :

- Stiebitz (1985), par la méthode topologique de Lovász (1978), d'après le résumé de Müller et Stehlík (2019) `[résumé seulement]`. La thèse elle-même n'a pas été lue.
- Preuve élémentaire du cas 4-chromatique : Van Ngoc et Tuza (1995) `[résumé seulement]`, par la notice de Müller et Stehlík.
- Gyárfás, Jensen et Stiebitz (2004) généralisent la construction de Mycielski `[résumé seulement]`. Je n'ai pas pu vérifier qu'ils démontrent le cas du cycle impair.
- Müller et Stehlík (2019) déduisent le théorème de Stiebitz du lemme combinatoire de Fan et montrent qu'il équivaut au théorème de Borsuk–Ulam `[résumé seulement]`.

Le nombre d'enroulement du § 3.2 en donne une preuve directe `[Inférence]`.

## 3. Sources : énoncé, traduction, déduction

### 3.1 De Loera, Hillar, Malkin et Omar (2010) : la caractérisation du degré un sur 𝔽₂

- **Source.** J. A. De Loera, C. Hillar, P. N. Malkin, M. Omar, « Recognizing graph theoretic properties with polynomial ideals », *Electronic Journal of Combinatorics* 17 (2010), R114 ; arXiv:1002.4435, version 3 du 4 juin 2010. Lu sur le rendu ar5iv, § 2 `[lu]`.
- **Énoncé (théorème 2.1).** Sur K = 𝔽₂, prenons le système J_G = {x_i³ + 1, x_i² + x_i x_j + x_j² : i ∈ V, ij ∈ E}. Il a un certificat du Nullstellensatz de degré un, au sens où les multiplicateurs sont affines, si et seulement s'il existe un ensemble C de 3-cycles partiels orientés et de 4-cycles orientés sans corde de G qui vérifie deux conditions :
  - pour toute arête ij, |C_(i,j)| + |C_(j,i)| ≡ 0 (mod 2) ;
  - Σ_{(i,j), i<j} |C_(i,j)| ≡ 1 (mod 2).

  Ici C_(i,j) désigne l'ensemble des cycles de C qui empruntent l'arc (i, j). L'exemple 2.3 traite le graphe de Grötzsch, qui n'a aucun triangle, avec des 4-cycles sans corde seulement. Le corollaire 2.2 traite les roues impaires `[lu]`.
- **Traduction dans le modèle du cycle.**
  - *Codage.* Le théorème porte sur le codage de Bayer (Bayer 1982 ; version 𝔽₂ de De Loera, Lee, Malkin et Margulies), et non sur le codage booléen figé.
  - *Degré.* Le degré est celui des multiplicateurs. Un degré un pour Bayer correspond à des produits g·p de degré au plus 3.
  - *Graphe.* Pour G_{k,r} avec k ≥ 2, le graphe n'a pas de triangle, donc tout 4-cycle est sans corde. La famille ℱ du § 2 couvre chaque arête exactement deux fois, ce qui donne la condition 1.
  - *Parité.* Pour un ordre fixé des sommets, la somme de la condition 2 a la parité du nombre d'arêtes parcourues en sens opposés par leurs deux faces. Ce nombre ne change pas de parité quand on retourne une face, qui modifie quatre arêtes. Le programme le trouve impair pour tous 1 ≤ k, r ≤ 6 ; il vaut (2k + 1)(2r − 1) avec l'orientation choisie. La condition 2 en découle.
- **Déduction.** Pour tous k ≥ 2 et r ≥ 1, le système de Bayer de G_{k,r} a, sur 𝔽₂, un certificat de degré un (multiplicateurs affines). La parité est établie par l'argument d'enroulement du § 3.2 pour tout (k, r), et contrôlée par calcul pour k, r ≤ 6. `[Déduction du bibliothécaire, d'un théorème lu]`
- **Passage au codage booléen figé.** On substitue y_v = Σ_a ω^a x_{v,a}, où ω engendre 𝔽₄ sur 𝔽₂.
  - Les axiomes de Bayer deviennent des éléments de l'idéal booléen local, à degré constant.
  - On obtient un certificat booléen de degré constant sur 𝔽₄, donc sur 𝔽₂ : le système linéaire a ses coefficients dans 𝔽₂, et sa résolubilité ne dépend pas de l'extension du corps.
  - Le § 3.2 évite ce détour et donne directement la constante 3.

### 3.2 Le certificat dans le codage figé : d_NS^{𝔽₂}(G_{k,r}) ≤ 3 `[Inférence du bibliothécaire, contrôlée par calcul]`

**Objets.**

- *Arcs.* Pour un arc u → v, on pose s(u, v) = Σ_{a ∈ ℤ/3} x_{u,a} x_{v,a+1}, de degré 2. Sur une coloration propre, s(u, v) vaut 1 si c(v) = c(u) + 1 et 0 si c(v) = c(u) − 1.
- *Cycles.* Pour un cycle orienté F, on pose S(F) = Σ s sur ses arcs, et W(F) = 2S(F) − |F| son nombre d'enroulement.

**Trois faits locaux.**

1. **Pour tout 4-cycle F**, S(F) ≡ 0 (mod 2) sur toute coloration propre. En effet, W(F) est pair, multiple de 3 et de valeur absolue au plus 4, donc W(F) = 0 et S(F) = 2. L'idéal local I_F contient x² − x pour ses 12 variables : il est radical, donc S(F) ∈ I_F. *Degré local mesuré : 3* (programme, sur 𝔽₂ ; le degré 2 échoue).
2. **Pour toute arête uv**, s(u, v) + s(v, u) + 1 ∈ I sur 𝔽₂. En effet, s(u, v) + s(v, u) = Σ_{a≠b} x_{u,a} x_{v,b} = (Σ_a x_{u,a})(Σ_b x_{v,b}) − Σ_a x_{u,a} x_{v,a}. *Degré 2* (calcul à la main, confirmé par programme).
3. **Identité globale sur 𝔽₂.** On prend la famille ℱ du § 2. Une arête parcourue deux fois dans le même sens contribue 2s ≡ 0. Une arête parcourue en sens opposés contribue s(e) + s(ē) = (s(e) + s(ē) + 1) + 1. D'où, dans 𝔽₂[x] :

   **1 = Σ_{F∈ℱ} S(F) + Σ_{e opposée} (s(e) + s(ē) + 1),**

   car le nombre d'arêtes opposées est impair. Programme : l'égalité exacte des polynômes est vérifiée pour (k, r) = (1, 1), (2, 1), (3, 2), (4, 3), (5, 4) et (3, 5).

**Conclusion.**

- d_NS^{𝔽₂}(G_{k,r}) ≤ 3 pour tous k, r ≥ 1, et donc d_PC^{𝔽₂}(G_{k,r}) ≤ 3.
- Calcul direct de l'espace engendré par les ML(m·p), où ML est la réduction multilinéaire et deg(m) + deg(p) ≤ d, sur 𝔽₂. Le degré 2 échoue et le degré 3 réussit pour G_{1,1}, G_{2,1} (graphe de Grötzsch), G_{3,2} (le graphe du démenti) et G_{4,3}. Durée : de 0,03 s à 5 s par cas.
- Contrôles négatifs : C₅ et G_{2,1} − z, qui sont 3-coloriables, ne donnent pas 1 au degré 4.
- K₄ : le degré 2 échoue, le degré 3 réussit.
- Programmes écrits par le bibliothécaire dans le répertoire temporaire de la session : `faces.py`, `local.py` et `global.py`, sous `/tmp/session`. Ce répertoire n'est pas durable : l'expérience de la phase 6 doit les réécrire et les rejouer. Le principe est donné en annexe.

**Pourquoi le relèvement à ℚ s'arrête.** Le même schéma, écrit sur ℚ avec W au lieu de S, donne en degré constant :

- W(F) ∈ I pour chaque face ;
- W(e) + W(ē) ∈ I pour chaque arête ;
- par télescopage le long de la famille ℱ, Σ_F W(F) ≡ 2·W(C₀), où C₀ est le cycle de la couche 0 parcouru une fois. Les faces de base contiennent chaque arête de C₀ deux fois, dans le même sens. Les marches alternées entre deux couches se compensent d'étage en étage. Les faces du sommet ramènent la dernière marche à 0.

On obtient donc 2·W(C₀) ∈ I, en degré constant. C'est l'argument de Youngs : un enroulement pair d'un côté, impair de l'autre.

Sur 𝔽₂, la parité de S = (W + |F|)/2 contient l'information « W ≡ 2 (mod 4) », d'où la contradiction. Sur ℚ, il reste à réfuter le système P(C₂ₖ₊₁) ∪ {W(C₀)}. Il énonce « une 3-coloration du cycle impair a un enroulement nul », c'est-à-dire S = k + 1/2, ce qui n'arrive jamais.

`[Inférence]` C'est un principe de comptage modulo 2, du type de ceux qui exigent un grand degré en caractéristique différente de 2 dans d'autres familles : Tseitin sur les expanseurs (Grigoriev 1998 `[résumé seulement]` ; Buss, Grigoriev, Impagliazzo et Pitassi 2001 `[de mémoire]`). Mais G_{k,r} n'est pas un expanseur. Et la difficulté de **ce** certificat ne prouve rien sur **tous** les certificats.

### 3.3 Romero et Tunçel (2022) : le théorème le plus général pour la direction « minorer »

- **Source.** Julian Romero, Levent Tunçel, « Graphs with large girth and chromatic number are hard for Nullstellensatz », arXiv:2212.05365, version 1 du 10 décembre 2022, sans publication en revue indiquée. Lu sur le rendu ar5iv `[lu]`. Le prénom du premier auteur, laissé à relever dans `2026-12-06-route-preuves.csv`, est Julian (Julián Ariel Romero Barbosa d'après la page arXiv).
- **Énoncé (théorème 1).** On se place sur un corps K algébriquement clos de caractéristique ne divisant pas k, avec le codage de Bayer : x_u^k − 1 pour chaque sommet, (x_u^k − x_v^k)/(x_u − x_v) pour chaque arête. Si χ(G) = k + 1 et si la maille vérifie g > 4k, alors G n'a pas de certificat de degré au plus d (degré des multiplicateurs) pour tout d tel que d + k − 1 < g/(4k). La preuve utilise la condition plus forte 2(d + k − 1) < g/(2k) − 1.
- **Méthode.**
  - On ordonne les sommets par une (k + 1)-coloration (lemme 8). Les « graphes descendants » des monômes de bas degré sont alors des forêts (lemme 9, corollaire 20).
  - On construit, forêt par forêt, des solutions duales locales (lemme 22), puis on les recolle en une fonctionnelle λ telle que λ(1) = 1, qui s'annule sur les multiples des axiomes (lemme 4). Les auteurs s'inspirent de Razborov et d'Alekhnovich–Razborov.
  - En conclusion, ils proposent d'étendre l'argument à des graphes essentiels « bipartis » `[lu]`.
- **Traduction.**
  - Ici k = 3 couleurs et χ = 4.
  - Les corps admis comprennent ℚ̄ et 𝔽̄₂, mais pas la caractéristique 3.
  - Le codage diffère du codage figé. Le transport de degré entre les deux codages est à vérifier dans chaque sens. Conneryd et coauteurs indiquent qu'il marche du booléen vers Bayer quand le corps contient une racine primitive k-ième de l'unité `[lu]`.
- **Première implication non justifiée.** L'hypothèse g > 12 est fausse, puisque g(G_{k,r}) = 4. Il faut une version où « forêt » devient « graphe biparti » et où la maille devient la maille impaire. Cette version **est réfutée sur 𝔽₂** par les G_{k,k−1}, d'après les § 3.1 et 3.2 : leur maille impaire est 2k + 1 → ∞, et leur degré de Bayer vaut 1 sur 𝔽₂.
  - Toute version vraie doit donc exclure la caractéristique 2.
  - Elle doit employer un ingrédient que l'argument des forêts n'utilise pas : intégralité de l'enroulement, ou homologie à coefficients entiers plutôt que modulo 2.
  - Dans les forêts, les recollements se font par comptages constants ((k − 1)^m extensions). Dans un morceau biparti qui contient des 4-cycles, le nombre d'extensions varie. C'est le point où la preuve devra changer `[Inférence]`.

### 3.4 Lauria et Nordström (2017)

- **Source.** M. Lauria, J. Nordström, « Graph colouring is hard for algorithms based on Hilbert's Nullstellensatz and Gröbner bases », CCC 2017, LIPIcs 79 ; version arXiv:2306.00125, v1 du 31 mai 2023. Résumé lu sur arXiv `[résumé seulement]`.
- **Énoncé.**
  - Codage booléen standard, le même que celui de l'énoncé.
  - Il existe des graphes de degré borné, sans k-coloration, pour lesquels le calcul polynomial exige un degré linéaire.
  - La preuve combine une minoration pour le principe des tiroirs fonctionnel sur des graphes bipartis de degré borné (Mikša et Nordström) avec une réduction vers la k-coloration, dérivable en degré constant.
  - La borne vaut aussi pour le codage de Bayer de De Loera et coauteurs.
- **Traduction et limite.** Sur tout corps où la minoration du principe des tiroirs tient (`[de mémoire]` : tout corps, 𝔽₂ compris), il existe donc des graphes difficiles. Mais ce sont des graphes construits par gadgets, et non les G_{k,r}. Ce résultat montre seulement que 𝔽₂ n'est pas facile en général : la facilité de G_{k,r} sur 𝔽₂ tient à sa structure projective. Il ne donne aucune déduction pour la cible.

### 3.5 Conneryd et coauteurs (2023)

- **Source.** J. Conneryd, S. F. de Rezende, J. Nordström, S. Pang, K. Risse, « Graph colouring is hard on average for polynomial calculus and Nullstellensatz », FOCS 2023 (résumé étendu) ; arXiv:2503.17022, v1 du 21 mars 2025. Rendu HTML lu jusqu'au milieu du texte `[lu]`.
- **Énoncé (théorème 1.1, informel).**
  - Codage booléen avec les axiomes de l'énoncé, sur tout corps.
  - Pour d ≥ 6, le calcul polynomial exige presque sûrement un degré linéaire pour réfuter la 3-coloration des graphes aléatoires d-réguliers et d'Erdős–Rényi G(n, d/n).
  - La propriété déterministe utilisée est la (ℓ, ε)-parcimonie : tout ensemble U d'au plus ℓ sommets porte au plus (1 + ε)|U| arêtes, avec ε < 1/2.
  - La méthode suit Alekhnovich et Razborov, avec un opérateur de pseudo-réduction ; l'ordre des sommets vient de Raz et Tzameret.
- **Première implication non justifiée.** La parcimonie est fausse pour G_{k,r} : un disque de la quadrangulation porte environ 2|U| arêtes. L'hypothèse tombe dès les petits ensembles.

### 3.6 Les autres travaux du groupe de De Loera

- **De Loera, Lee, Margulies et Onn (2009)**, *Combinatorics, Probability and Computing* 18 ; arXiv:0706.0578.
  - Codage de Bayer sur ℂ, degré mesuré sur les multiplicateurs.
  - Théorème 3.13 : tout certificat de non-3-coloriabilité a un degré au moins 4.
  - Théorèmes 3.15 et 3.16 : le degré vaut exactement 4 pour K_n (n ≥ 4) et les roues impaires.
  - Tableau 1 : le degré 4 pour le graphe de Grötzsch (= G_{2,1}), les graphes de Kneser et d'autres familles.
  - Lemme 3.2 : si P ≠ NP, il existe une famille de degré non borné `[lu]`.
  - **Pour le cycle** : sur ℂ et en codage de Bayer, G_{2,1} a un degré 4 au sens des multiplicateurs. C'est un témoin en caractéristique 0, à rapprocher de la question 4. Ce n'est pas une borne pour le codage booléen.
- **De Loera, Lee, Malkin et Margulies (2008)**, ISSAC 2008, arXiv:0801.3788 ; version développée dans le *Journal of Symbolic Computation* 46 (2011), doi:10.1016/j.jsc.2011.08.007, non lue.
  - Algorithme NulLA. Codage de Bayer adapté à 𝔽₂ (lemme 3.1) : x_i³ + 1 et x_i² + x_i x_j + x_j².
  - Expériences : presque tous les graphes DIMACS, de Mycielski et de Kneser testés ont un certificat de degré un sur 𝔽₂ ; seuls quatre graphes « mug » font exception `[lu]`.
- **Li, Lowenstein et Omar**, « Low degree Nullstellensatz certificates for 3-colorability », arXiv:1503.04680, v1 du 16 mars 2015 ; *Electronic Journal of Combinatorics* 23(1), 2016 (P1.6 d'après l'URL de la revue, non contrôlé).
  - Théorème 1.6 : une caractérisation directe du degré un sur 𝔽₂, par des couvertures en chemins de longueur 2.
  - Théorème 1.11 : N_𝔽₂(G) ≤ 4 pour tout graphe d'au plus 12 sommets.
  - Tableau : parmi les 1 221 graphes 4-critiques à 11 sommets, 38 ont N = 1 et 1 183 ont N = 4 `[lu]`.
  - Le graphe de Grötzsch, 4-critique à 11 sommets, est dans la première classe d'après DLHMO, exemple 2.3.

### 3.7 Ce que la topologie donne et ne donne pas

- Les preuves topologiques de χ = 4 (Stiebitz ; Youngs ; Kaiser et Stehlík) garantissent l'absence de coloration.
- **Un certificat de bas degré sur 𝔽₂ n'est pas un objet que la topologie interdit.** C'est même l'ombre algébrique de l'argument topologique : la classe de non-orientabilité du plan projectif, à coefficients dans ℤ/2. `[Inférence]` La question 3 des notes de direction (« un certificat de bas degré donnerait-il un objet que la topologie interdit ? ») reçoit donc, sur 𝔽₂, la réponse non. Sur ℚ, l'invariant pertinent devient l'enroulement entier, et c'est là que la question reste ouverte.
- Esperet et Stehlík (2018) relient la longueur du plus court cycle impair à la largeur des quadrangulations projectives. Ils donnent la borne ½(1 + √(8n − 7)) pour un graphe 4-chromatique à n sommets sans deux cycles impairs disjoints `[résumé seulement]`. Les G_{k,k−1} atteignent cet ordre de grandeur : maille impaire 2k + 1 pour n = 2k² + k + 1 sommets.

## 4. Bilan par question de l'énoncé

| Question | 𝔽₂ (codage figé) | ℚ, ou caractéristique impaire |
|---|---|---|
| 1. Croissance de d_NS(G_{k,k−1}) | **Non** : D = 3 pour tout k ≥ 1 (§ 3.2) ; source : DLHMO, théorème 2.1, transporté | Ouvert. Aucune source ne s'applique ; première implication manquante au § 3.3 |
| 2. d_PC(G_{k,k−1}) | ≤ 3 pour tout k | Ouvert. La voie de l'enroulement ramène, en degré constant, au refus de « W(C₀) = 0 » sur C₂ₖ₊₁ |
| 3. Tout r ≥ k − 1 | Borné par 3 pour tout r ≥ 1 | Ouvert |
| 4. Petits cas | d_NS^{𝔽₂} = 3 pour G_{2,1}, G_{3,2} et G_{4,3} (contrôle du bibliothécaire, à rejouer) | Non calculé. Témoins voisins : Grötzsch, degré 4 en codage de Bayer sur ℂ (degré des multiplicateurs) ; pequalnp, G_{3,2} réfuté au degré 5 (codage et corps inconnus) |

Le témoin de pequalnp (degré 5 pour G_{3,2}) n'est pas compatible avec un codage booléen sur 𝔽₂, où 3 suffit. Leur méthode emploie donc un autre corps, un autre codage ou une autre mesure du degré. Leur constat de croissance ne se transporte pas à 𝔽₂.

## 5. Ce que cela change pour la suite (éléments pour la direction, sans décision)

- **Le critère d'arrêt des notes est atteint pour 𝔽₂, sous réserve d'audit.** Ce critère porte sur des réfutations de degré borné pour tout k sur un corps. Le certificat du § 3.2 est explicite, et son contrôle par calcul est rejouable. Le contradicteur et l'auditeur doivent le vérifier avant toute décision.
- **Ce qui reste ouvert et bien posé : la caractéristique 0** (ℚ, ou ℚ̄ pour le codage de Bayer), ainsi que la caractéristique impaire.
- **Test le plus économique** : calculer d_NS^ℚ ou d_NS^{𝔽₃} pour G_{2,1} et G_{3,2} dans le codage figé.
  - Si ce degré dépasse 3, l'écart de caractéristique est réel. Il reste alors à savoir s'il croît avec k, ce qu'un calcul sur G_{4,3} commencerait à dire.
  - Le sous-problème « enroulement nul sur C₂ₖ₊₁ » se calcule seul, sur 2k + 1 sommets. Son degré sur ℚ donne un majorant de la voie de l'enroulement, pas une minoration.
- **Lemme formalisable** (niveau 4, si la direction le retient) : sur 𝔽₂, l'identité 1 = Σ_F S(F) + Σ_e (s(e) + s(ē) + 1) avec S(F) ∈ I_F. C'est un énoncé fini par face, plus un argument de comptage de parité sur ℱ.

## 6. Références examinées et limites

| Référence | Version lue | Statut | Apport | Limite pour la cible |
|---|---|---|---|---|
| De Loera, Hillar, Malkin et Omar 2010, arXiv:1002.4435 | v3, ar5iv, § 2 | `[lu]` | Degré un sur 𝔽₂ ⟺ famille de cycles de parité impaire ; exemple 2.3 (Grötzsch) | Codage de Bayer ; caractéristique 2 seulement |
| Romero et Tunçel 2022, arXiv:2212.05365 | v1, ar5iv | `[lu]` (jusqu'au § 6) | Minoration Ω(g/k) si maille > 4k ; suggestion « biparti » | Maille 4 ; codage de Bayer ; vaut aussi en caractéristique 2, d'où la réfutation de la version « biparti » |
| Lauria et Nordström 2017, arXiv:2306.00125 | v1, résumé | `[résumé seulement]` | Degré linéaire sur des graphes à gadgets | Ne porte pas sur G_{k,r} |
| Conneryd et coauteurs 2023, arXiv:2503.17022 | v1, HTML, première moitié | `[lu]` | Degré linéaire sur les graphes aléatoires, tout corps | Hypothèse de parcimonie fausse pour G_{k,r} |
| De Loera, Lee, Margulies et Onn 2009, arXiv:0706.0578 | v1, ar5iv | `[lu]` | Degré ≥ 4 (Bayer, ℂ, multiplicateurs) ; Grötzsch au degré 4 | Pas le codage figé |
| De Loera, Lee, Malkin et Margulies 2008, arXiv:0801.3788 | ar5iv | `[lu]` | Codage 𝔽₂ ; graphes de Mycielski au degré un | Expérimental |
| Li, Lowenstein et Omar, arXiv:1503.04680 | v1, ar5iv | `[lu]` | Caractérisation directe ; tableau jusqu'à 12 sommets | Caractéristique 2 |
| Youngs 1996 ; Kaiser et Stehlík 2015, arXiv:1310.5875 ; Esperet et Stehlík 2018, arXiv:1509.07716 | notices | `[résumé seulement]` | Quadrangulations projectives : χ = 4, largeur | Rien sur le degré |
| Müller et Stehlík 2019, arXiv:1710.01072 ; Van Ngoc et Tuza 1995 ; Gyárfás, Jensen et Stiebitz 2004 ; Stiebitz 1985 | notices | `[résumé seulement]` | χ(G_{k,r}) = 4 | Rien sur le degré |
| Grigoriev 1998 ; Buss, Grigoriev, Impagliazzo et Pitassi 2001 | notice ; registre | `[résumé seulement]` / `[de mémoire]` | Outils candidats en caractéristique différente de 2 | Expanseurs ; non transportés |

## Annexe · Principe des contrôles (à réécrire par l'expérience)

1. Construire G_{k,r} et la famille ℱ du § 2. Vérifier que chaque arête est couverte deux fois et que le nombre d'arêtes parcourues en sens opposés est impair.
2. Former le polynôme Σ_F S(F) + Σ_{e opposée} (s(e) + s(ē) + 1) sur 𝔽₂, sous forme d'ensemble de monômes, et vérifier qu'il vaut 1.
3. Calculer le degré local. Pour d = 0, 1, 2, …, engendrer les ML(m·p) pour les axiomes (S), (U) et (A) du 4-cycle (12 variables), avec m multilinéaire et deg(m) + deg(p) ≤ d. Tester par élimination de Gauss sur 𝔽₂ si S(F) appartient à leur espace : le premier d qui réussit vaut 3. Faire de même pour l'arête : d = 2.
4. Faire le même test global pour 1, sur G_{k,r}, avec deux contrôles négatifs sur des graphes 3-coloriables. La réduction multilinéaire est exacte pour la convention deg(g_p·p) ≤ d de l'énoncé, puisque les axiomes (B) en font partie.

## Pièces

- **Recherches web du 7 décembre 2026**, requêtes mathématiques génériques seulement :
  - certificats de degré un et 4-cycles orientés sur 𝔽₂ ;
  - titre du *Journal of Symbolic Computation* 2011 ;
  - De Loera, Hillar, Malkin et Omar ;
  - Youngs 1996 et quadrangulations projectives ;
  - Gyárfás, Jensen et Stiebitz ;
  - Van Ngoc et Tuza ;
  - Grigoriev et Tseitin.
- **Pages lues** :
  - [arXiv:2212.05365](https://arxiv.org/abs/2212.05365) et son rendu ar5iv ;
  - [arXiv:2306.00125](https://arxiv.org/abs/2306.00125) ;
  - [arXiv:2503.17022](https://arxiv.org/abs/2503.17022) et son rendu HTML ;
  - [arXiv:0706.0578](https://arxiv.org/abs/0706.0578) et son rendu ar5iv (deux parties) ;
  - [arXiv:0801.3788](https://arxiv.org/abs/0801.3788), rendu ar5iv ;
  - [arXiv:1002.4435](https://arxiv.org/abs/1002.4435), rendu ar5iv ;
  - [arXiv:1503.04680](https://arxiv.org/abs/1503.04680) et son rendu ar5iv ;
  - [arXiv:1509.07716](https://arxiv.org/abs/1509.07716) ;
  - [arXiv:1310.5875](https://arxiv.org/abs/1310.5875) ;
  - [arXiv:1710.01072](https://arxiv.org/abs/1710.01072).
- **Bibliographie.** Nouvelles lignes dans `memoire/bibliographie-a-integrer/2026-12-07-cyc87-litterature.csv`. Les travaux déjà présents dans `2026-12-06-route-preuves.csv` ne sont pas réécrits.
