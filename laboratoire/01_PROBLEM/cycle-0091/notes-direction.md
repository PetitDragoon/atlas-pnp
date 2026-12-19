# CYC-0091 · Notes de la direction (transmises à aucun explorateur)

## Origine

Pivot décidé par l'auteur du carnet le 7 décembre 2026 (« Oui, cadre T1 », puis « Oui, ouvre-le »), après le constat que les quatre routes butent sur un même manque : l'uniformité. Fiche de cadrage : [une seule structure pour toutes les tailles](../../../fiches/2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles.md). Transformation T1 de la [fiche de la route preuves](../../../fiches/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md) : structures pseudofinies. Ce cycle reprend la question laissée ouverte par CYC-0087 (lemme L(d), brouillon § 3) par une autre méthode. CYC-0087 est clos au niveau 4 le 7 décembre 2026.

## Déclaration de piste

`pilotage.py piste CYC-0091 --suite-de CYC-0087 --direction separation --portee locale --critere-arret "…"`. La transformation T1 et la reprise des solveurs de CYC-0087 sont citées dans le critère d’arrêt : `--methode-de` refuse un cycle parent. (texte complet dans le registre).

## Méthode pressentie (hors énoncé ; A la reçoit par la littérature, B par la carte, C ne la reçoit pas)

1. **Critère d'Euler de Krajíček 2000** (Proc. LMS 81, 257–284 ; Krajíček 2019, § 20.5.1, p. 455, et p. 349). Rendre le système P(G_{k,r}) définissable dans une structure du premier ordre où la famille devient infinie. Chercher une structure d'Euler modulo p, où les ensembles définissables ont une caractéristique d'Euler dans 𝔽_p, dans laquelle le système a une solution définissable. Le critère donne alors un minorant de degré pour les instances finies.
2. **Les deux paramètres.** Le cadre publié demande une famille engendrée par un seul paramètre N. Pistes : se placer sur la diagonale r = k − 1 ; ou fixer r et faire tendre k vers l'infini (le cycle devient un chemin infini, qui est biparti), puis étudier D_r. `[Inférence]` La limite en k seul ne peut pas suffire sur ℚ, puisque d ≤ r + 5 ; il faut une structure qui grandit aussi en r.
3. **Ce que la structure doit voir.** Sur 𝔽₂, le degré vaut 3 : aucune structure d'Euler modulo 2 ne convient. `[Inférence]` La parité de la longueur du cycle, qui rend la 3-coloration impossible par un argument topologique, doit rester invisible au comptage modulo p impair, mais visible pour l'obstruction topologique. C'est le point où la méthode peut casser (cas (c) de la fiche de cadrage).
4. **Les designs.** Une solution dans une structure d'Euler fournit, par évaluation, une forme linéaire nulle sur l'idéal jusqu'au degré d : un « design » au sens du brouillon de CYC-0087. Relire la proposition 3.1 (obstruction 2-adique) et les quatre contraintes connues sur L(d) : le design doit échapper aux trois voies de majoration (K₀, W(C₀) et 2y₀ − 1).
5. **Passage à ℚ.** Une réfutation sur ℚ, ramenée à des coefficients entiers, s'écrit Σ g·p = c avec c entier non nul ; elle se réduit modulo tout p qui ne divise pas c. Un minorant valable pour une infinité de p passe donc à ℚ. Démonstration courte, à faire rédiger et contrôler.
6. **Antécédents à lire.** Riis 2026 (arXiv:2611.07280, seuils linéaires annoncés, section 11 sur le critère) ; Riis et Sitharam 2001 ; Krajíček 2001 ; Máté 1990 (reformulation de NP contre coNP par des expansions qui ajoutent une 3-coloration, d'après Krajíček 2019, p. 454) ; Simons, Tardif et Wehlau 2016 (indice des Mycielski généralisés par un système linéaire) ; Atserias et Ochremiak 2019.

## Témoins disponibles

Solveurs et certificats du cycle 87 : `laboratoire/07_EXPERIMENTS/CYC-0087/` (C/ns_degre.py, B/ns_orbites.py, auditeur/audit_cyc87.py, auditeur/hom_recherche.py). Le test le plus utile est G_{4,3} au degré 6, modulo 3, 5, 7 et un grand premier, avec un solveur compilé si le plafond le permet.

## Décision de recherche (deux questions du protocole)

- **Si la piste réussit** : l'uniformité devient l'axe du carnet ; on ouvre l'étape 2 de T1 (forcing contre Frege de profondeur bornée, sur une famille sans preuve Frege courte connue) ; L(d) est tranché.
- **Résultats qui feraient changer de direction** :
  - **(a)** La famille n'entre pas dans le cadre uniforme, et aucune famille plus riche qui la contient n'y entre : T1 redevient une lecture, et l'on revient au calcul direct de L(d).
  - **(b)** Le critère ne donne qu'une croissance logarithmique : on garde le théorème local, et l'on note que T1 ne franchit pas le seuil de Frege par cette voie.
  - **(c)** Une obstruction de comptage interdit toute structure d'Euler modulo p impair : c'est une obstruction nouvelle, à inscrire dans la mémoire des échecs.

## Plafond

9 appels d'agents (bibliothécaire, A, B, C, seconde recherche de C, rédacteur, contradicteur, formaliseur si un énoncé Lean est figé, auditeur), soit environ 1,2 à 2,2 millions de tokens. CYC-0087 a mesuré 2,23 millions pour une question voisine ; la part des calculs exacts y était la plus lourde. Le coût réel sera mesuré au bilan.

## Lecture de la direction, 8 décembre 2026 : le minorant de Tseitin de Buss, Grigoriev, Impagliazzo et Pitassi 2001

Contexte : [dossier sur l'ingrédient manquant](../../02_LITERATURE/CYC-0091-ingredient-designs.md). La question à trancher était de savoir si leur minorant demande l'expansion du graphe ou seulement ses coupes équilibrées. PDF de l'auteur dans `bibliotheque/03-complexite-des-preuves/`, extraction `bibliotheque/.extraits/buss-grigoriev-impagliazzo-pitassi-2001/` (pages 13 à 16 de l'extraction, § 5 et 6) `[lu]`.

- **Énoncé.** Théorème 10 : si un graphe a une expansion ε au sens des sommets, il n'existe aucune réfutation PC de degré d < εn/8 de Tseitin modulo 2, sur un corps quelconque. L'énoncé est non trivial en caractéristique ≠ 2, puisque la base ±1 y rend le système insatisfiable. La preuve passe par le théorème 6 : une « relation de Laurent » de degré d non triviale interdit toute réfutation de degré d d'un système de binômes.
- **La relation de Laurent est un design topologique.** Deux termes ±m₁ et ±m₂ sont identifiés quand l'ensemble des arêtes où ils diffèrent est le bord E(S) d'un ensemble S de sommets, avec |S| < n/2, le signe étant fixé par la parité de |S|.
- **Où sert l'expansion.** Elle intervient à un seul endroit, la proposition 11 : un ensemble dont le bord a au plus 2d arêtes a au plus n/4 sommets (lemme 12, transitivité).
- `[Inférence]` La preuve vaut donc dès que tout ensemble S de bord |E(S)| ≤ 2d vérifie min(|S|, n − |S|) ≤ n/4. Le paramètre utile est la plus petite coupe dont les deux côtés ont plus de n/4 sommets : une coupe équilibrée, pas l'expansion.
- `[Inférence]` Pour le graphe dual G*_{k,r}, dont les sommets sont les n(r + 1) faces de la quadrangulation de ℝP², le bord d'un ensemble de faces est une courbe de la surface. Une coupe équilibrée doit traverser la bande des colonnes ou celle des niveaux, et elle a donc de l'ordre de min(2k + 1, r + 1) arêtes. C'est à démontrer, avec la constante. On attend d^F_PC(Tseitin₂(G*_{k,r})) ≥ c·min(k, r) sur tout corps de caractéristique ≠ 2, **𝔽₃ compris**. Le test nécessaire de la conjecture C serait passé.
- **Lecture pour la suite.** La relation de Laurent identifie deux monômes quand leur différence borde une petite région. L'obstruction, un cycle non contractile, ne borde aucune région. C'est exactement « un design qui ne voit pas la torsion d'ordre 2 en dessous du degré c·g », mais sur les pas et non sur les couleurs. Le manque se réduit au lemme de relèvement des pas vers les couleurs (dossier, « Première étape », point 2). Le côté Tseitin n'exclut pas 𝔽₃ : seule la voie par Fourier sur ℤ/3 l'exclut.
- **À confier.** Le rédacteur démontre la borne de coupe équilibrée de G* et la réduction coloration ⇒ Tseitin₂(G*), constante comprise. Le contradicteur vérifie que la proposition 11 est bien le seul emploi de l'expansion dans les preuves du théorème 10 et du lemme 12. L'expérience calcule le degré de Tseitin₂(G*_{4,3}) sur 𝔽₅.

Bibliographie : BIB-07424 est déjà dans le maître (statut « payant », à corriger : PDF gratuit de l'auteur, lu aux § 5 et 6). Correction à faire par un CSV d'attente à la clôture du cycle.

## Lecture de la direction, 8 décembre 2026 : Krajíček 2000, théorème 6.1 (issue (a) du cadrage)

PDF de l'auteur, rangé dans `bibliotheque/03-complexite-des-preuves/`, extraction `bibliotheque/.extraits/krajicek-2000/` (les numéros de page ci-dessous sont ceux de l'article) `[lu]` : § 1 (définitions 1.3 à 1.6, lemme 1.7, exemple 1.8), § 2 (définition 2.1), énoncés de la section 4 (théorème 4.1, lemme 4.2) et § 6 en entier.

- **Énoncé (théorème 6.1, p. 28).** Soit F un système polynomial *uniforme* de degré ≤ d, et g un polynôme uniforme. Soit t ≥ 1. Il existe ν, qui ne dépend que de k, ℓ, d et t, tel que la conclusion suivante vaille. Si une structure d'Euler (M, χ/(ℤ/p^ν)) porte une solution de F = 0, *définissable dans M* mais pas forcément dans le langage pur, avec g ≠ 0, alors g n'a pas de preuve NS ou PC de degré t à partir de F pour N fini assez grand, N ≡ χ(M) (mod p^ν). La preuve évalue le système linéaire NS(t; F, g) dans M par la caractéristique d'Euler, puis applique le théorème 4.1 (solvabilité d'un système linéaire uniforme, selon χ(M) modulo p^ν).
- **Ce qu'« uniforme » veut dire (définitions 1.3 et 1.4, lemme 1.7).** Le système est défini dans le langage L(C), qui ne contient que l'égalité et un nombre fini de constantes. Les indices sont des uplets de parties finies de taille bornée. Par le lemme 1.7, un coefficient ne dépend que du type d'égalité des indices : le système est invariant par toutes les permutations de l'univers qui fixent les constantes. Le lemme 4.2 suppose aussi « un ensemble sans structure ».
- **L'exclusion est écrite.** L'exemple 1.8 (le principe d'itération) est déclaré *non uniforme*, parce que sa définition utilise un ordre de l'univers (p. 8).
- **Ce qui est libre.** Seule la *solution* peut utiliser une structure plus riche. Dans les exemples 6.3 et 6.4 (Dense, Max), le système est symétrique, et c'est sa solution qui définit un ordre dans (ℝ, χ/ℤ). Le texte demande alors que χ se relève de M à M*, ce qui vaut quand M élimine les imaginaires (p. 27).
- **Vitesse.** Le théorème donne des minorants non constants. L'auteur précise que la méthode de son article [28] donne au mieux Ω(log N) pour NS et Ω(log log N) pour PC (p. 27).

**Conséquences pour le cycle** `[Inférence]`
1. **L3 est faux dans le cadre publié.** P(G_{k,r}) n'est pas uniforme : sa définition utilise le successeur du cycle et l'ordre des niveaux, comme l'exemple 1.8. L'issue (a) du cadrage est établie pour la famille telle quelle.
2. **Coder la structure du graphe dans des variables ne sert pas.** C'est la voie de Dense : un système symétrique S dont les variables décrivent aussi le graphe. Mais restreindre S à un graphe fixé donne une réfutation de P(G_{k,r}), d'où d(P(G)) ≤ d(S). Un minorant pour S ne dit donc rien de P(G).
3. **La voie par homomorphisme demande une famille uniforme H avec G_{k,r} → H et d(H) → ∞.** Un graphe uniforme sur des indices de taille bornée est invariant par toutes les permutations. S'il a une arête entre deux sommets de supports disjoints, il contient des cliques de taille de l'ordre de N/k, donc K₄ et un degré borné. Le cas restant, où toutes les arêtes relient des supports qui se rencontrent, est à examiner. C'est à vérifier par le contradicteur avant d'être cité.
4. **Même dans le cadre, le critère ne donnerait qu'une croissance en log N**, c'est-à-dire en log(k·r), contre la croissance linéaire en g que suggèrent les données.

**Décision (règle de la confrontation, piste 2).** Le théorème 6.1 n'admet que le langage pur d'un univers : la piste 2 se ferme au profit de la piste 1, faute d'une version ordonnée du critère démontrée. Ce qu'elle laisse : E1 à E4 et N1 à N4 (conditions nécessaires sur un modèle), l'obstacle du § 2.5 de A, qui explique pourquoi le lemme 4.2 ne se transporte pas tel quel à un ensemble ordonné, et la lecture du lemme 3.6 (Ajtai [1] : sur une structure définissablement ordonnée, une caractéristique faible modulo p existe si et seulement si le principe de comptage modulo p y vaut). **Condition de réexamen** : une version du théorème 4.1 pour des systèmes invariants seulement par un groupe diédral ou cyclique, ou pour une structure de base ordonnée (question laissée ouverte par Riis 2026).

**À inscrire à la clôture** : l'affirmation « P(G_{k,r}) entre dans le cadre du théorème 6.1 de Krajíček 2000 », réfutée, avec la cause « lemme manquant » (la version ordonnée du critère), dans le registre et dans la mémoire des échecs ; et la notice de Krajíček 2000 (PDF gratuit de l'auteur, lu aux § 1, 2, 4 et 6) par un CSV d'attente.

## Plafond, mis à jour le 8 décembre 2026

Appels faits ou lancés : bibliothécaire, A, B, C, seconde recherche, bibliothécaire de l'ingrédient (ajouté à la demande de l'auteur du carnet : « Il faut appuyer la dessus »), rédacteur, expérimentateur. Le contradicteur et l'auditeur porteront le total à 10 appels, pour un plafond déclaré de 9. Motif du dépassement d'un appel : la recherche ciblée sur l'ingrédient manquant, demandée par l'auteur, et une expérience confiée à un intervenant distinct du rédacteur, pour que la valeur 7 de G_{4,3} soit rejouée par un second programme. Le formaliseur n'est pas appelé. Le coût réel sera mesuré au bilan.

## Phase 7, ouverte le 8 décembre 2026 : formaliseur ajouté

L'expérience est déposée (expérimentateur, 84 987 tokens d'agent, ≈ 15 300 s de temps mur de calcul, 6 plafonds atteints). La phase 7 exige deux dépôts, critique et formalisation, par deux intervenants distincts : la phrase « Le formaliseur n'est pas appelé » ci-dessus était une erreur de la direction. Le total passe à 11 appels pour un plafond déclaré de 9 : bibliothécaire, A, B, C, seconde recherche, bibliothécaire de l'ingrédient, rédacteur, expérimentateur, contradicteur, formaliseur, auditeur. Motif : la porte de la phase 7 et la séparation des rôles du protocole 2. Le coût en tokens ne freine plus le travail utile depuis le 2 décembre au soir.

Deux faits de l'expérience que la critique ne reçoit pas (le contradicteur lit l'énoncé et la démonstration seulement) et que l'auditeur rapprochera : un certificat entier de degré 7 pour G_{4,3} (constante 108), qui donne d^ℚ(G_{4,3}) ≤ 7 au lieu de 8 ; G_{4,4} reste dans {7, 8, 9} après deux passes plafonnées au degré 7.

## Proposition reçue de la route des preuves, 8 décembre 2026 (non vérifiée)

Relayée par la session d'audit C-450/C-453 : à partir de Holroyd, Schramm et Wilson 2017 (corollaire 25 : pas de 3-coloration k-dépendante de ℤ^d, d ≥ 2), la route estime que la positivité ne sert qu'au lemme 22 et à la conclusion probabiliste, et que pour une mesure signée l'obstruction se réduit à une équation σ² = 0 sur la règle locale. Test proposé, moins cher que G_{4,3} : existe-t-il une 3-coloration stationnaire 1-dépendante **signée** de ℤ ? Le rapport a ensuite été transmis directement par le lead de la route ; copie dans [route-preuves-angle-dependance-finie-2026-12-08.md](../../02_LITERATURE/route-preuves-angle-dependance-finie-2026-12-08.md) (original dans les notes de session de l'application). Lu par la direction le 8 décembre.

- *Lemme de transfert* `[Inférence non relue]` : une mesure signée sur les 3-colorations propres du revêtement de Kronecker G × K₂, invariante par l'échange des feuillets et R-dépendante, donnerait d_NS(G) ≥ d dès que 2(d − 1)R < g. Il déplace toute la difficulté du lemme D_p dans l'existence d'une seule mesure globale, sans Fourier ni disques.
- *Lecture de Holroyd, Schramm et Wilson* : la positivité ne sert qu'au lemme 22 (hilbertien) et à la conclusion ; côté algébrique, reste la seule condition σ² = 0.
- *Tests proposés* : un design de degré 6 de G_{4,3} sur 𝔽₅ qui se factorise à distance > R (R = 1, 2) ; une 3-coloration stationnaire 1-dépendante signée de ℤ.
- *Remarque de la direction* `[Inférence]` : la note dit elle-même que la difficulté de Holroyd et Liggett 2016 est la positivité de lois de cylindres explicites. Le second test pourrait donc se trancher par la lecture de leur construction pour q = 3, avant tout calcul. *Vérifié par la route des preuves le 8 décembre (section 2 ter de la note) : non.* Leur loi est positive pour tout q et seulement 2-dépendante pour q = 3 ; la route ajoute que l'obstruction de Schramm tient à la positivité et qu'aucune coloration signée 1-dépendante de ℤ n'a un rang de Hankel fini `[Inférences à relire]`. Le test sur G_{4,3} (design qui se factorise à distance) reste le premier.

Statut : piste candidate pour le cycle qui suivra la clôture de CYC-0091, au titre de la piste 1 (maille impaire) ; à décider avec l'auteur au bilan. Rien n'est lancé dans ce cycle, qui est en phase 8.
