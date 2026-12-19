<!-- 2026-12-08 · seconde recherche (recherche-c) du cycle CYC-0091, phase 5 · seconde-recherche-cyc91, Claude Opus 5.5, contexte neuf · pièces lues : AGENTS.md, .claude/workflow-agentique.md, spec.md du cycle (pas notes-direction.md), CYC-0091-C.md en entier, CYC-0091-litterature.md, CYC-0087-litterature.md, CYC-0087-recherche-c.md, fiche du cycle 87, CYC-0087-A.md § D6–D7 -->

# CYC-0091 · Seconde recherche avec les mots de C

Chercheur de la seconde recherche (`seconde-recherche-cyc91`, Claude Opus 5.5), 8 décembre 2026, phase 5, protocole 2. Ce rôle est distinct de l'explorateur C, du bibliothécaire et de la direction. J'ai lu en entier l'énoncé figé, le [rapport de C](../03_EXPLORATION/CYC-0091-C.md) et le [dossier du bibliothécaire](CYC-0091-litterature.md). Pour comparer, j'ai aussi lu le [dossier du cycle 87](CYC-0087-litterature.md) et la [seconde recherche du cycle 87](CYC-0087-recherche-c.md). Je n'ai ouvert ni `notes-direction.md`, ni `memoire/evaluation/`, ni le dossier Médias.

Aucune opération git, aucun téléchargement, aucun lien PDF ouvert, aucun code tiers exécuté. Les requêtes web ne contiennent que des termes mathématiques publics. Les pages lues sont des notices arXiv (`abs/`), des rendus HTML d'arXiv et une notice d'éditeur universitaire.

Marques : `[lu]` pour un texte lu dans son rendu HTML, `[résumé seulement]` pour une notice ou un résumé, `[Inférence]` pour mes déductions.

## Questions et réponses

**Le mécanisme de C sur 𝔽₂, la classe fondamentale de ℝP² modulo 2 couplée aux pas montants, est-il déjà connu ?** Oui, pour l'essentiel. Le carnet l'avait depuis le cycle 87 : quadrangulation du plan projectif, De Loera et coauteurs 2010, Youngs 1996, Li, Lowenstein et Omar 2016. La seconde recherche ajoute que le compte d'arêtes « cohérentes » de C est exactement le critère d'imparité des quadrangulations. Ce critère est publié par Archdeacon et coauteurs 2001 et par Mohar et Seymour 2002 (signature du dual), puis repris comme définition par Mohar, Simonyi et Tardos 2010. Naserasr, Pujol et Wang 2026 en donnent une forme qui compte des arêtes « vertes » modulo 4.

**L'idée que le degré, en caractéristique impaire, suit la maille impaire g = min(2k+1, 2r+3) est-elle publiée ?** Non. L'enroulement d'une 3-coloration le long d'une marche fermée est classique (Mohar et Seymour 2002 ; Gujgiczer et coauteurs 2023), tout comme l'identité « deux fois le cycle non contractile est une somme de faces ». Mais aucune source ne relie la longueur du plus court cycle impair au degré d'un certificat algébrique. La seule borne de degré par une maille est celle de Romero et Tunçel 2022, qui porte sur la maille ordinaire, au-delà de 12, en codage de Bayer, et ne s'applique pas ici.

**Les bornes de C, max(5, g), 6k+3 et 5r+6, ont-elles un antécédent ?** Pas dans la littérature. Dans le carnet, le cycle 87 a de meilleures constantes pour deux d'entre elles. La borne max(5, g) sur 𝔽_p, avec p ≥ 5 et 3p > g, est nouvelle pour un corps fini. Sur ℚ, elle améliore 2k+4 en 2k+1 quand g = 2k+1.

## Ce que le carnet savait déjà

**État de l'index.** `~/.cache/second-cerveau/pnp/manifeste.json` et `memoire/par-sens.md` datent du 8 décembre à 0 h 22. Ils sont postérieurs aux fiches du cycle 87 qui comptent ici. Je n'ai pas reconstruit l'index.

**Questions posées au carnet, avec les mots de C** (`mots_sens.py --index ~/.cache/second-cerveau/pnp "<question>" -k 10`).

| Requête (sens et mots) | Ce qu'elle a rendu |
|---|---|
| « La 3-coloration d'une quadrangulation non bipartie du plan projectif se réfute-t-elle en degré 3 sur F2 par la classe fondamentale modulo 2 ? » | [Fiche du cycle 87](../../fiches/2026-12-07-degre-de-refutation-de-la-3-coloration-sur-les-mycielski-generalises.md) (rang 1, questions et réponses), fiche de cadrage T3 (rang 2), cadrage T1 (rang 3). Puis des familles de la veille (209, 199, 318, 305, 316, 158, 348) sans rapport avec la coloration. |
| « En caractéristique impaire, les combinaisons des identités de face s'annulent-elles parce que l'homologie H2 du plan projectif est nulle ? » | Famille 307 (rang 1, hors sujet), fiche du cycle 87 (rang 2, « Ce que le carnet savait déjà »), familles d'homologie 315, 316, 311, 193, 321, 194, 039, 199. Rien sur H₂(ℝP²; 𝔽_p) appliqué à une réfutation. |
| « Le degré de réfutation en caractéristique impaire suit-il la maille impaire par l'enroulement d'un cycle impair sous une 3-coloration ? » | Fiche du cycle 87 (rang 1), concept « Transporter un résultat entre deux problèmes », cadrage T3, cadrage T1, concepts « Borner les ressources » et « Contrôler un témoin ». Familles 200, 320, 341, 189. Aucune fiche ne relie le degré à la maille impaire. |
| « Lire l'enroulement modulo 4, une information 2-adique, coûte-t-il un degré proportionnel à la longueur du cycle ? » | Fiche du cycle 87 (rang 1), « Borner les ressources », fiche du blocage « recombiner les blocs », familles 139, 330, 192, cadrage T1. Rien sur un coût de degré de la lecture modulo 4. |
| `memoire.py mots` : « quadrangulation », « enroulement » | La seule fiche du cycle 87 (et, pour « enroulement », les familles 289 et 226, hors sujet). |
| `memoire.py mots` : « plan projectif », « classe fondamentale », « homologie » | Veille pequalnp du 4 décembre (plan projectif d'ordre 3, sans rapport), fiche du cycle 87, et des familles de topologie (316, 321, 310, 151…). La famille 177 (tests de parité locaux pour reconnaître un cobord) a été lue : elle traite d'expansion de cobord, pas de coloration. |
| `memoire.py mots` : « maille impaire », « 2-adique », « Potts », « winding » | « maille impaire » : cadrage T3 et familles hors sujet. « 2-adique » : cadrage T1, fiche du cycle 87. « Potts » : fiche du cycle 87. « winding » : aucune occurrence. |
| `rg` dans les pièces du cycle 87 (« homolog », « H₂ », « classe fondamentale », « mod 4 », « 2-adique », « Potts ») | `CYC-0087-A.md` § D7 : « Comme H₁(ℝP²; ℤ/3) = 0, aucun invariant ℤ/3 ne sépare les deux surfaces. » Proposition 3.1 du brouillon du cycle 87 : obstruction 2-adique, tout design sur ℚ de degré ≥ 3 a un dénominateur pair. |

**Ce que le carnet savait, idée par idée.**
- *Idée 1.* La fiche du cycle 87 contient la quadrangulation projective, l'identité de degré 3 sur 𝔽₂ et son antériorité : De Loera, Hillar, Malkin et Omar 2010 (théorème 2.1), Youngs 1996, Li, Lowenstein et Omar 2016 (couverture par des chemins de longueur 2). L'exploration A du cycle 87 (§ D7) note déjà que H₁(ℝP²; ℤ/3) = 0 empêche un invariant modulo 3 de séparer ℝP² de la sphère. Le carnet n'a pas l'énoncé de C : aucune combinaison à coefficients constants des identités de face ne réfute en caractéristique impaire, parce que H₂(ℝP²; F) = 0. Il n'a pas non plus le lien avec le critère d'imparité d'Archdeacon et coauteurs et de Mohar et Seymour.
- *Idée 2.* Le carnet a l'identité 2·W(C₀) ∈ I en degré constant (cycle 87, A D4, bibliothécaire § 3.2). Il a aussi la propagation de la parité de l'enroulement par Gujgiczer et coauteurs 2023 (seconde recherche du cycle 87), l'obstruction 2-adique (proposition 3.1) et la « réduction au cycle impair seul » (C du cycle 87, idée 3). Il n'a pas la seconde chaîne Γ de longueur 2r + 3 par z, ni l'idée que le degré suit la maille impaire g = min(2k+1, 2r+3).
- *Idée 3.* Le carnet a les bornes min(2k + 4, r + 5) sur ℚ, 4r + 7 sur tout corps et, pour r ≤ 2, 5 en caractéristique ≠ 2, 3 (théorème R). Il n'a aucune borne sur 𝔽_p fondée sur g.

**Ce que le bibliothécaire du cycle 91 a retrouvé.** Son § 3.2 voit, côté modèles, l'obstruction de caractéristique 2 comme une partition définissable C = E ⊔ O, avec χ(C) = 2χ(E). Il note que cette obstruction disparaît pour p impair, parce que 2 y est inversible. C'est la même intuition que le Q1-d de C, dans une autre langue. Le dossier ne retrouve pas la quadrangulation, l'enroulement modulo 4 ni la maille impaire. Il cite Youngs 1996, Romero et Tunçel 2022 et Simons, Tardif et Wehlau 2016 par le dossier du cycle 87.

## Requêtes web et ce qu'elles ont rendu

| Requête | Rendu |
|---|---|
| Certificat du Nullstellensatz, 3-coloration, homologie, plan projectif, quadrangulation, degré | Li, Lowenstein et Omar 2016 ; De Loera et coauteurs (2009, 2010) ; Romero et Tunçel 2022. **Aucune source ne relie le degré d'un certificat à l'homologie ou au plan projectif.** |
| Nombre d'enroulement, 3-coloration, cycle impair, Mycielski généralisé, coloration circulaire de graphes signés (Naserasr) | Gujgiczer et coauteurs 2023 (déjà au registre) ; **Naserasr, Pujol et Wang 2026** (arXiv:2606.25644), lu en HTML ; travaux sur les graphes signés. |
| Archdeacon, Hutchinson, Nakamoto, Negami, Ota : nombre chromatique des quadrangulations, parité des faces | **Archdeacon et coauteurs 2001** (*J. Graph Theory* 37, 100–114) `[résumé seulement]`. **Mohar, Simonyi et Tardos 2010** (arXiv:1010.0133), lu en HTML. |
| Mohar, Seymour, coloration des graphes localement bipartis sur les surfaces | **Mohar et Seymour 2002** (*JCTB* 84(2), 301–310, doi:10.1006/jctb.2001.2086), notice de l'éditeur universitaire `[résumé seulement]`. |
| Youngs, « 4-chromatic projective graphs », preuve par homotopie ou enroulement | Rappels du théorème. **Enami et Matsushita 2026** (arXiv:2505.23562, *JCTB* 180) et **Kaiser, Lo, Nakamoto, Nozaki et Ozeki 2025** (arXiv:2503.23057), deux notices. Gimbel et Thomassen 1997 y sont cités pour la 3-coloration des graphes projectifs sans triangle `[cité, non lu]`. |
| Degré du Nullstellensatz, Tseitin modulo p, caractéristique impaire (Grigoriev ; Buss, Grigoriev, Impagliazzo et Pitassi) | Buss et coauteurs 2001 (écarts linéaires entre caractéristiques) et Grigoriev, déjà au registre. Rien sur la coloration. |
| Complexité des preuves, topologie algébrique, homologie, Nullstellensatz, coloration, Borsuk–Ulam, Kneser | Lauria et Nordström, Conneryd et coauteurs, travaux sur l'opérateur de pseudo-réduction. **Aucune source ne traite le degré par la topologie.** |
| Complexité des preuves du théorème de Kneser–Lovász et du lemme de Tucker | Aisenberg et coauteurs 2015 (Frege et Frege étendu, déjà au registre). Rien sur le degré algébrique. |
| Degré du Nullstellensatz, 3-coloration, maille impaire | Seulement la maille ordinaire, chez Romero et Tunçel 2022 (degré ≥ g/(4k) − k + 1 si g > 4k, soit g > 12 pour trois couleurs). |

Huit recherches web et dix pages lues : notice et rendu HTML (deux passes) d'arXiv:2606.25644, notice et rendu HTML d'arXiv:1010.0133, notices d'arXiv:1310.5875, 1509.07716, 2505.23562 et 2503.23057, notice de Mohar et Seymour 2002 sur le portail de Princeton.

## Idée par idée

### Idée 1 · Quadrangulation non bipartie de ℝP², classe fondamentale modulo 2, nullité de H₂(ℝP²; F) en caractéristique impaire

- **Le cas 𝔽₂ est déjà dans le carnet.** Le carnet l'avait au cycle 87 (fiche, dossier § 3) : De Loera et coauteurs 2010, théorème 2.1, Youngs 1996, Li, Lowenstein et Omar 2016.
- **Le compte des arêtes « cohérentes » de C est le critère publié d'imparité d'une quadrangulation.** La seconde recherche l'a retrouvé ; le carnet ne l'avait pas.
  - Mohar, Simonyi et Tardos 2010 `[lu]` orientent chaque face, comptent les arêtes où les orientations sont incompatibles, et appellent la quadrangulation « odd » si ce nombre est impair. Ils montrent que cette parité ne dépend pas des orientations choisies, ce que C a aussi vérifié. Une quadrangulation d'une surface orientable est toujours paire.
  - Archdeacon et coauteurs 2001 et Mohar et Seymour 2002 démontrent indépendamment χ ≥ 4 pour toute quadrangulation impaire, sur toute surface `[résumé seulement]`. Mohar et Seymour énoncent leur condition par une parité : le dual géométrique a un nombre impair d'arêtes de signature négative.
  - `[Inférence]` Le nombre total d'arêtes de G_{k,r}, n(2r+2), est pair. Les arêtes cohérentes, n(2r−1) selon C, et les incohérentes, 3n, ont donc la même parité : la condition de C coïncide avec la leur.
- **Une version « comptage » de la classe fondamentale est publiée, sans algèbre.** Naserasr, Pujol et Wang 2026 (théorèmes 10 et 13) `[lu]` prennent un système de cycles pairs qui couvre chaque arête un nombre pair de fois. Ils somment les degrés orientés des arêtes. Si cette somme vaut 2 modulo 4, aucune coloration circulaire de rapport < 2k/(k−1) n'existe. L'argument est le décompte de C : sur chaque face, exactement la moitié des arêtes est « verte », c'est-à-dire montante. Pour une quadrangulation, il donne χ_c ≥ 4. C'est l'argument combinatoire dont l'identité Σ_Q f_Q ≡ 1 de C est la traduction de degré 3 sur 𝔽₂ `[Inférence]`.
- `[Inférence]` On en tire que toute quadrangulation impaire, de toute surface, a d_NS^{𝔽₂} ≤ 3 au codage booléen. Il suffit que l'identité locale f_Q ∈ ⟨P(Q)⟩ de degré 3 vaille pour tout 4-cycle, ce que C calcule (`f2.py`). C'est la forme surfacique du théorème 2.1 de De Loera et coauteurs 2010.
- **Ce qui n'est pas publié.** Je n'ai trouvé nulle part l'énoncé Q1-d de C : en caractéristique impaire, une combinaison à coefficients constants des identités de face qui se réduit à une constante, modulo les relations de degré 2, est un 2-cycle de X à coefficients dans F, donc nulle puisque H₂(ℝP²; F) = 0. Il n'existe aucune lecture homologique publiée d'un certificat du Nullstellensatz. Kaiser et Stehlík 2015, Enami et Matsushita 2026, ainsi que Kaiser, Lo, Nakamoto, Nozaki et Ozeki 2025 emploient la topologie pour minorer χ, jamais pour un degré. C'est un lemme élémentaire, que A (cycle 87, § D7) effleurait avec H₁(ℝP²; ℤ/3) = 0.

### Idée 2 · Enroulement S(γ), identité 2·S(C₀) = Σ ε_Q S(∂Q), degré qui suit la maille impaire

- **L'enroulement est publié, ainsi que l'identité, qui est de la topologie.**
  - Mohar et Seymour 2002 définissent l'enroulement d'une marche fermée sous une 3-coloration vue comme une application vers C₃ `[résumé seulement, par un extrait de leur article cité par le moteur de recherche]`.
  - Gujgiczer et coauteurs 2023 propagent sa parité, couche par couche, dans M_ℓ(C_{2k+1}). Le carnet l'a depuis le cycle 87.
  - Naserasr, Pujol et Wang 2026 (preuve du théorème 15) écrivent que 2C est une somme de faces, une fois la surface coupée le long de C `[lu]`. C'est la version binaire de l'identité 2·S(C₀) = Σ ε_Q S(∂Q) de C.
  - Le fait que l'identité vaille dans ℤ[x], comme identité de polynômes, était déjà dans le carnet (cycle 87, théorème 1).
- **La lecture modulo 4 a un analogue combinatoire publié.** Naserasr, Pujol et Wang 2026 (théorème 10) font du « 2 modulo 4 » leur condition d'obstruction. Le carnet avait aussi l'obstruction 2-adique (proposition 3.1 du cycle 87). La fonction côté = [w ≡ 1 mod 4] de C, et son prix de degré qui saute à g = 9 (Q1-f), n'ont aucun antécédent.
- **Que le degré suive la maille impaire n'est pas publié.**
  - Romero et Tunçel 2022 donnent un degré Ω(g) pour la maille ordinaire g > 12, au codage de Bayer, sur un corps de caractéristique différente de 3. Les G_{k,r} ont des 4-cycles : leur maille vaut 4, et le théorème ne dit rien.
  - Esperet et Stehlík 2018 relient la longueur du plus court cycle impair à la largeur des quadrangulations projectives, sans parler de degré.
  - Pour l'inversion de S, ou la non-annulation d'une somme de ±1, les outils de minoration du carnet sont Impagliazzo, Pudlák et Sgall 1999 et Grigoriev 2001b (sac à dos). Pour l'information modulo 2 en caractéristique impaire, ce sont Grigoriev 2001 et Buss et coauteurs 2001 (Tseitin modulo 2). Aucun ne porte sur la coloration, et une minoration de la voie ne minore pas d_NS(G).
  - **L'idée qui fait la conjecture C de C, « en caractéristique impaire, le degré est Θ(g) avec g = min(2k+1, 2r+3) », n'est retrouvée nulle part.** C'est aussi le premier énoncé à deux paramètres pour cette famille. Le bibliothécaire du cycle 91 faisait l'hypothèse inverse, d'une croissance au plus logarithmique en r.

### Idée 3 · Bornes max(5, g), 6k + 3 et 5r + 6

- **Aucune borne supérieure publiée** du degré du Nullstellensatz pour une famille de quadrangulations, ni de borne par la maille impaire.
- **Dans le carnet**, la comparaison est la suivante `[Inférence]`.
  - *Sur ℚ.* max(5, g) = max(5, min(2k+1, 2r+3)) améliore min(2k + 4, r + 5) dans la branche k : 2k + 1 au lieu de 2k + 4. Dans la branche r, elle est moins bonne : 2r + 3 contre r + 5, dès r ≥ 3.
  - *Sur 𝔽_p, p ≥ 5 avec 3p > g.* C'est la première borne de la forme O(g) sur un corps fini. Le cycle 87 n'avait que 4r + 7 sur tout corps, et le théorème R (r ≤ 2) en caractéristique ≠ 2, 3.
  - *6k + 3 sur tout corps, 5r + 6 en caractéristique ≠ 2.* La seconde est moins bonne que 4r + 7. La première est nouvelle en tant que borne en k valable aussi sur 𝔽₃ : le cycle 87 n'avait sur 𝔽₃ que 4r + 7. Sa méthode, un télescopage d'indicatrices [w(D_i) ≡ 2 mod 4] sans division, est celle de la proposition 2.6 du cycle 87 (côtés du graphe de transfert), transportée dans la direction des niveaux.
- La conséquence d_NS^ℚ(G_{k,r}) = 5 pour k ≥ 2 et (k ≤ 3 ou r ≤ 2) complète le théorème R du carnet (r ≤ 2) par le cas k = 3. Elle dépend du minorant 5 de niveau 2.

Verdict — non retrouvée après la seconde recherche

Le verdict porte sur l'idée centrale de C : en caractéristique impaire, le degré du Nullstellensatz de G_{k,r} suit la maille impaire g = min(2k+1, 2r+3). Cela comprend l'absence de certificat linéaire par les faces (H₂(ℝP²; F) = 0), les bornes O(g) sur 𝔽_p et la lecture modulo 4. Par idée :
- **Idée 1 : déjà dans le carnet pour 𝔽₂** (cycle 87). La seconde recherche y ajoute l'identification du compte de C avec l'imparité publiée d'Archdeacon et coauteurs 2001, de Mohar et Seymour 2002 et de Mohar, Simonyi et Tardos 2010, ainsi que la version de comptage modulo 4 de Naserasr, Pujol et Wang 2026. Le volet H₂(ℝP²; F) = 0 n'est pas publié.
- **Idée 2 : l'enroulement et l'identité sont dans le carnet et dans la littérature** (Mohar et Seymour 2002 ; Gujgiczer et coauteurs 2023 ; Naserasr, Pujol et Wang 2026). Le lien entre degré et maille impaire n'est retrouvé nulle part.
- **Idée 3 : non retrouvée.** La borne max(5, g) sur 𝔽_p est nouvelle. Les deux autres ont des constantes moins bonnes que celles du carnet, sauf 6k + 3 sur 𝔽₃.

Test — Juger l'idée par la prédiction qui la distingue : à maille impaire fixée, le degré ne bouge pas. Concrètement, sur 𝔽₅ et 𝔽_{1000003} :
- d_NS(G_{3,r}) doit rester à 5 pour r = 5 et r = 6 (g = 7). Le calcul se fait avec `nsc` au degré 5, puis 4.
- d_NS(G_{4,r}) doit rester égal à sa valeur en r = 3 pour r = 5 (g = 9).
- d_NS(G_{k,3}) doit rester égal à sa valeur en (4, 3) pour k = 5, puisque g = 9 dès que r = 3 et k ≥ 4.

Le volet linéaire Q1-d se teste à part, et à bas coût : calculer sur 𝔽₃ et 𝔽₅ la dimension de l'espace des λ tels que Σ λ_Q f_Q soit constant modulo les relations de degré 2, pour k, r ≤ 4. Elle doit être nulle, et valoir 1 sur 𝔽₂.

L'idée tombe si l'un des degrés mesurés croît avec r à g fixé, ou si une réfutation de degré borné indépendamment de g apparaît sur un 𝔽_p impair. Pour (4, 3), cela voudrait dire un degré 6 sur 𝔽₃. Elle est confortée si le premier couple de maille 11, (5, 4), n'a pas de réfutation de degré 8 sur 𝔽_{1000003}. Ce calcul est hors de portée du programme actuel. La version calcul polynomial (≥ 5 à g = 11) en est un indice moins cher.

## Pièces

- Pages lues : [arXiv:2606.25644](https://arxiv.org/abs/2606.25644) et son [rendu HTML](https://arxiv.org/html/2606.25644) ; [arXiv:1010.0133](https://arxiv.org/abs/1010.0133) et son [rendu ar5iv](https://ar5iv.labs.arxiv.org/html/1010.0133) ; notices [arXiv:1310.5875](https://arxiv.org/abs/1310.5875), [arXiv:1509.07716](https://arxiv.org/abs/1509.07716), [arXiv:2505.23562](https://arxiv.org/abs/2505.23562), [arXiv:2503.23057](https://arxiv.org/abs/2503.23057) ; [notice de Mohar et Seymour 2002](https://collaborate.princeton.edu/en/publications/coloring-locally-bipartite-graphs-on-surfaces/).
- Bibliographie : les nouvelles lignes sont dans `memoire/bibliographie-a-integrer/2026-12-08-cyc91-recherche-c.csv`. Elles concernent Archdeacon et coauteurs 2001, Mohar et Seymour 2002, Mohar, Simonyi et Tardos 2010, Naserasr, Pujol et Wang 2026, Enami et Matsushita 2026, Kaiser, Lo, Nakamoto, Nozaki et Ozeki 2025, et Gimbel et Thomassen 1997. Les autres travaux cités figurent déjà au registre maître.
- Coût : 8 recherches web, 10 pages lues, 4 requêtes par le sens et 9 par les mots dans le carnet, environ 35 appels d'outils, aucun calcul.
