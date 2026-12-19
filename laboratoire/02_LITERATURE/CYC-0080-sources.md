# CYC-0080 · Sources des énoncés externes

Bibliothécaire, 29 novembre 2026. Notation : k-WL = k + 1 variables (convention du cycle) ; C^k = k variables = (k − 1)-WL.

## 1. Théorème porteur : le seuil est la largeur arborescente

**S1 · Neuen, *Homomorphism-Distinguishing Closedness for Graphs of Bounded Tree-Width*, 2023**, https://arxiv.org/abs/2304.07011. Texte lu.
- CFI(G, U) : sommets (v, S), S ⊆ E(v), |S| ≡ [v ∈ U] mod 2. Arête (v, S)–(u, T) si uv ∈ E(G) et uv ∉ S △ T. Graphe simple non coloré.
- Lemme 3.2 : G connexe ⇒ CFI(G, U) ≅ CFI(G, U′) ⇔ |U| ≡ |U′| mod 2.
- Lemme 4.4 : G connexe, tw(G) ≥ k ⇒ Duplicator gagne le jeu bijectif à k pions sur CFI(G) et CFI(G, {u}). Les bijections préservent chaque bloc M(w).
- Théorèmes 4.2 et 5.1 : k-WL confond ⇔ jeu à k + 1 pions gagné par Duplicator. Convention identique à celle du cycle.

**S2 · Roberson, *Oddomorphisms and homomorphism indistinguishability over graphs of bounded degree*, 2022**, https://arxiv.org/abs/2206.10321. Corollaire 3.7, théorème 3.13, lemme 3.14 lus. Pour G connexe, l'identité est un oddomorphisme, donc hom(G, G₀) ≠ hom(G, G₁).

**Déduction.** Pour G connexe : tw(G) ≥ k + 1 ⇒ k-WL confond (S1, lemme 4.4 à k + 1 pions). tw(G) ≤ k ⇒ G est de largeur ≤ k, et k-WL sépare (S2 et S1, théorème 5.1). **Le plus petit k séparant est tw(G).** La réunion des deux sens est de moi.

## 2. Sources plus faibles d'un cran

**S3 · Cai, Fürer, Immerman, *An optimal lower bound on the number of variables for graph identification*, Combinatorica, 1992**, https://people.cs.umass.edu/~immerman/pub/opt.pdf. §6 lu. Théorème 6.4 : tout séparateur équilibré de T (déf. 6.3) a au moins s + 1 sommets ⇒ X(T) ≡_{C^s} X̃(T), donc (s − 1)-WL confond. Graphes colorés par sommet de T.

**S4 · Atserias, Bulatov, Dawar, *Affine systems of equations and counting infinitary logic*, ICALP 2007 / TCS 2009**, https://www.cl.cam.ac.uk/~ad260/papers/abd-icalp07.pdf. Version ICALP lue. Lemme 3 : tw(H) > k ⇒ ≡_{C^k}, soit (k − 1)-WL. Théorème 4 : la résolubilité n'est pas dans C^ω_{∞ω}. Les valeurs y sont des variables non étiquetées x_i^{v,e}, comme dans B.

## 3. Codage B et CFI

- Une affectation locale de v correspond à m_S (S3) ou à (v, S) (S1), avec S l'ensemble des arêtes à 1. La charge 1 correspond à |S| impair. B est donc la construction CFI.
- Écart avec S1 : S1 n'a pas d'éléments-valeurs. Deux affectations y sont adjacentes si elles s'accordent. Dans B, l'accord passe par un élément-valeur commun.
- Écart avec S3 : S3 colore ; B non. Les couleurs ne peuvent qu'aider à séparer, donc la confusion colorée entraîne la confusion non colorée.

## 4. Anneau, grille, tore

- Anneau (m ≥ 3) : tw = 2.
- Grille L × L : tw = L, fait classique, source primaire non lue.
- Tore L × L, d'après Gima, Morimoto, Okada, Otachi, *Treewidth of the n×n toroidal grid*, 2026, https://arxiv.org/abs/2605.21015, théorème 1.1 (prépublication, introduction lue) :
  - tw = 2L − 1 pour L ≥ 5 ;
  - tw(T₃) = 5 et tw(T₄) = 6, cités sans lecture de la source ;
  - encadrement antérieur : 2L − 2 ≤ tw ≤ 2L − 1.
- Seuils pour le CFI compact :
  - anneau et grille 2 × 2 : 2 ;
  - arbre : 1 ;
  - grille L × L : k-WL confond si k ≤ L − 1 et sépare si k ≥ L ;
  - tore : 2L − 1 si L ≥ 5.

## 5. Portée

- S4 : hors de C^ω_{∞ω}, donc hors du point fixe avec comptage (FPC). L'élimination de Gauss décide ces systèmes. FPC est séparé de P, pas P de NP.
- CPT : la veille 243 (prépublication 2026, non auditée) annonce un échec sur des grilles cubiques modulo 3. Ce point n'a pas été vérifié ici.
- 3-SAT : S4, corollaire 16 : si CSP(B) est dans C^ω_{∞ω}, la variété de B omet les types unaire et affine. `[Inférence]` 3-SAT n'a que des projections comme polymorphismes, donc relève du type unaire. Il est hors de C^ω_{∞ω}, trivialement aussi par réduction de la 3-XOR. Aucune information sur P contre NP.

## 6. Ordre fourni

- S3, Fact 3.1, lu, citant Immerman (1982, 1986) et Vardi (1982), sources non lues : sur les structures ordonnées, P = FO(≤) + LFP.
- `[Inférence, à auditer]` Un ordre, même circulaire, posé sur les seules inconnues n'ordonne pas l'univers. Les deux valeurs de chaque inconnue restent permutables.
  - Les bijections de S1 préservent blocs et paires de valeurs (lemme 4.3), donc toute relation entre inconnues.
  - Les jumeaux resteraient confondus pour k < tw(G), et Immerman–Vardi ne s'appliquerait pas.
  - Sur les cercles, les signes rendaient les valeurs lisibles.

## Déduction pour le cycle

- **Donné** : pour le CFI compact, le seuil exact est tw(G).
  - Anneau : 2.
  - Grille : L.
  - Tore : 2L − 1 si L ≥ 5 d'après la prépublication ; sinon dans [2L − 2, 2L − 1].
- **Première implication qui manque** : le transfert au codage B.
  - La borne basse se transpose probablement en refaisant le lemme 4.4. L'isomorphisme du lemme 4.3 échange aussi les valeurs des arêtes du chemin. Un pion sur une valeur compte comme un gendarme à une extrémité.
  - Pour la borne haute, constater un désaccord dans B demande peut-être un pion de plus : il faut trancher entre tw(G) et tw(G) + 1. R6 sur la grille 3 × 3, avec 56 éléments et 3-WL, peut trancher.
- **À vérifier** : la largeur L de la grille, et l'inférence de la section 6.

## Non trouvé

- Dawar–Richerby et Atserias–Maneva : non consultés, faute de budget.
- arXiv:2308.06044 (Fluck, Seppelt, Spitzer) : aucun énoncé CFI utile repéré.
- Aucun seuil publié pour B non coloré, ni pour grilles et tores en WL.
- Aucune non-définissabilité explicite de 3-SAT, ni de résultat sur un ordre posé sur les seules inconnues, dans les sources lues.
