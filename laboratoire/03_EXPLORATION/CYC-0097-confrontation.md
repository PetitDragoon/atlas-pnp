# CYC-0097 · Confrontation : les trois explorations confirment le prolongement muet, affinent la borne et donnent la valeur exacte de la restitution

## Questions et réponses

**Les trois explorations s'accordent-elles ?** Oui, sur tous les énoncés que le carnet portait déjà, et chacune par ses propres preuves et ses propres programmes. Les valeurs exactes des six semi-anneaux témoins coïncident dans les trois rapports. Aucun lemme de la carte n'est réfuté.

**Qu'apportent-elles que le carnet n'avait pas ?** Trois choses. Un invariant plus fin que la largeur pour borner les indices distingués, trouvé séparément par les trois explorateurs. La valeur exacte de l'erreur de restitution sous symétrie, que le carnet ne donnait que comme une borne. Et, chez C seul, la preuve que cet invariant plus fin n'est pas toujours atteint.

**Qu'est-ce qui doit être corrigé dans les pièces du carnet ?** Deux phrases. L'extraction d'une affectation ne demande pas la commutativité pour son argument, mais elle la demande pour ses circuits de taille linéaire. Et la borne de restitution (N − C_q)/(N + 1) n'est la valeur exacte que si la réponse désigne le témoin.

## Pièces ouvertes

| Dépôt | Auteur | Empreinte | Ce qu'il a reçu |
|---|---|---|---|
| `spec` | direction | 9ef9359a…f863 | — |
| `litterature` | bibliothecaire-cyc97 | c9b916a4…b8c7 | énoncé, carnet, web |
| `carte` | direction | 6830f72e…7900 | énoncé, littérature |
| `exploration-a` | explorateur-a-cyc97 | fe976fdd…73e1 | énoncé, littérature ; pièces du carnet lues après sa dérivation |
| `exploration-b` | explorateur-b-cyc97 | d7e90d87…e948 | énoncé, carte |
| `exploration-c` | explorateur-c-cyc97 | c1b785cc…0b52 | énoncé seul |

Rapports : [A](TEAM_A/CYC-0097-A.md), [B](TEAM_B/CYC-0097-B.md), [C](CYC-0097-C.md). Scripts : `laboratoire/07_EXPERIMENTS/CYC-0097/A`, `B` et `C`. Les trois rapports ont été ouverts ensemble, après le gel du troisième. Famille de modèles : Claude Opus 5.5 pour les quatre agents, contextes neufs.

## Prémisses communes

Les trois explorations partagent quatre prémisses. Aucune n'est contestée par l'une d'elles.
1. **L'absorption.** Dans S idempotent, x ≤ h entraîne h ⊕ x = h, et une somme est sous h si et seulement si chacun de ses termes l'est.
2. **Les termes croisés sont dans le masque.** Tout produit u_a u_b avec a ≠ b est un terme de H. C'est ce qui rend un indice distingué « seul au-dessus de H ».
3. **Le chemin fixe.** Sur f ≡ 0, toutes les réponses valent H(z), connu d'avance. Un algorithme déterministe y suit un chemin fixe, et ne voit rien d'un témoin non couvert.
4. **La translation.** L'échange des deux rails d'une coordonnée translate D(z) et laisse H inchangé.

Une prémisse fausse ferait tomber les trois à la fois. Elles sont élémentaires, et B les a contrôlées par énumération sur tous les points de huit semi-anneaux, dont un non commutatif.

## Mécanismes distincts

| Question | A (énoncé et littérature) | B (énoncé et carte) | C (énoncé seul) |
|---|---|---|---|
| 1 · borne | largeur de Ditor, puis invariant β₂ ; atteinte de ⌊log₂ s⌋ pour toute taille s | irrédondance sur tous les b ≠ a ; invariant βc ; cas (b) avec des morphismes seulement additifs | « lemme des paires » et antichaîne ; invariant ν ; exemple où ν n'est pas atteint |
| 2 · une évaluation | préfixes ; détermination vraie aussi dans les treillis distributifs | préfixes sans commutativité ; « toute f coûte \|D\| » sous séparation | critère exact de détermination : irrédondance des carrés au-dessus de H |
| 3 · décision | conditionnement sur la réponse ; programmation dynamique sur tous les arbres | conditionnement, sans minimax ; simplexe exact sur toutes les stratégies | minimax fini et loi duale ; contre-exemple « Fano contre triples » pour q = 2 |
| 4 · restitution | valeur exacte par (M_q, M′_q) ; extinction de rails | valeur par le nombre de classes K_q | valeur exacte par (I_q, J_q) ; l'adaptativité aide après une collision |
| 5 · région | couplage à aléa fixé | couplage par les mêmes pièces | simulation du prouveur par le vérificateur |
| 6 · 3-SAT | scission par occurrence ; extraction en boîte noire sur G_F seul | scission par variable, v tests ; sans commutativité, les circuits tombent | mise à zéro de rails dans P_F et Q_F, v + 1 tests |
| 7 · nécessité | ℕ tronqué à 2 se comporte comme 𝔹 | exemples explicites, toutes les f | les théorèmes de jeu survivent, seule la borne tombe |

**Doublons.** β₂ (A), βc (B) et ν (C) sont le même invariant : la plus grande famille y₁, …, y_m telle que yᵢ² n'est sous ⊕_{j≠k} y_j y_k pour aucun i. On le note ν(S) dans la suite. De même (M_q, M′_q) chez A et (I_q, J_q) chez C sont les mêmes entiers, et K_q − 1 chez B vaut M_q quand un témoin partage la classe de la fonction nulle.

**Une divergence, tranchée par C.** A conjecture que ν(S) est toujours atteint par un point. B le voit atteint dans sept semi-anneaux commutatifs et le laisse ouvert. C démontre que non : dans 𝒫(ℤ₄), ν = 3 mais aucun point ne distingue trois indices, pour tout n. Sa preuve tient en dix lignes ; son calcul est exhaustif pour n = 2 et partiel pour n = 3. La conjecture de A est donc à retirer, sous réserve de la relecture de cette preuve.

**Des comptes différents, tous justes.** L'extraction coûte v tests chez B (le test initial étant l'hypothèse), v + 1 chez C (qui le compte) et r chez A (qui scinde par occurrence). Le circuit de H coûte 7n − 5 portes dans le carnet et environ 8n chez A, par une autre récurrence.

## Ce que les explorations changent dans le carnet

1. **La borne de la question 1 (d).** Le carnet donnait |D(z)| ≤ β(S), la largeur. Les trois explorations donnent |D(z)| ≤ ν(S) ≤ β(S). L'écart est réel : Λ a β = 2 et ν = 1 ; 𝒫(ℤ₃) a β = 3 et ν = 2. La borne par la largeur reste juste.
2. **La restitution.** Le carnet donnait la minoration (N − C_q)/(N + 1) et son atteinte quand la réponse désigne le témoin. A et C donnent la valeur exacte sous symétrie : (N − M_q)/(N + 1) si M′_q = M_q + 1, et 1 − M_q/N si M′_q = M_q. Dans Π₃ avec n = 2, les trois calculs donnent 3/5 et 1/5 pour q = 1 et 2, contre 2/5 et 0 pour la borne.
3. **L'extraction et la commutativité.** La fiche du masque et le rapport O disent que l'extraction n'utilise pas la commutativité. B précise : l'identité G_F = f̂ et la scission tiennent sans elle, mais les circuits factorisés de P_F et Q_F sont faux dans Mat₂(𝔹). Le coût O(r) demande donc la commutativité.
4. **Le cas (b).** B montre qu'il suffit de morphismes additifs vers des chaînes, une fois l'irrédondance acquise dans S.
5. **La valeur du jeu.** A et B ont calculé κ_q par programme linéaire exact, et l'erreur par recherche exhaustive des stratégies adaptatives. La formule (1 − κ_q)/(2 − κ_q) est retrouvée dans tous les cas, dont 420 ensembles 𝒵 non symétriques chez B et 100 chez A. A l'a aussi contrôlée sur les 119 semi-anneaux commutatifs idempotents à 3, 4 et 5 éléments de son énumération.

**Une retombée pour la passe du 11 décembre.** A observe que ℕ tronqué à 2 (1 ⊕ 1 = 2, non idempotent) donne les mêmes valeurs que 𝔹. C'est le semi-anneau à seuil de la première « porte » de la passe. L'observation va dans le sens de l'inférence du contradicteur M (un semi-anneau à seuil n'amplifie pas), sur un seul cas calculé.

## Idée de C

C part de l'énoncé seul. Son rapport porte quatre idées que le bibliothécaire n'avait pas rattachées à une source. La [seconde recherche](../02_LITERATURE/CYC-0097-recherche-c.md) les a reprises avec ses mots, dans le carnet puis dans la littérature.

| Idée de C | Verdict de la seconde recherche | Source la plus proche |
|---|---|---|
| 1 · L'invariant ν(S), entre le maximum de \|D(z)\| et la largeur ; ν n'est pas toujours atteint (𝒫(ℤ₄)) | mécanisme déjà dans le carnet, avec la largeur β à la place de ν ; la non-atteinte de ν n'est pas retrouvée | rapport O et fiche du masque (irrédondance, losange) ; sur des singletons, la condition de ν est celle des ensembles sans progression de trois termes (Salem et Spencer 1942 ; Behrend 1946 ; exemple ternaire d'Erdős et Turán 1936) |
| 2 · Une évaluation lue comme un test de groupe, et le « chemin passif » | déjà dans le carnet | fiche de l'erreur optimale ; tests groupés (Dorfman 1943 ; Hwang 1972 ; De Bonis 2007 pour les inhibiteurs) |
| 3 · Valeur exacte de la restitution par (I_q, J_q) ; l'adaptativité redevient utile après une collision | non retrouvée | jeux de recherche (Alpern et Gal 2003) ; la borne (N − C_q)/(N + 1) du carnet |
| 4 · « Fano contre triples » : même couverture fractionnaire, réunions de deux membres différentes | non retrouvé ; certificats refaits à la main par la seconde recherche | — |

**Verdict global du dépôt** (il porte sur l'idée 1) : déjà dans le carnet. C'est juste pour le mécanisme. Deux précisions de la seconde recherche comptent pour la suite :
- la borne de C pour S fini, par la largeur de l'ordre (≤ |S| − 1), est plus faible que celle du carnet (⌊log₂|S|⌋) ; la chaîne complète est max_z |D(z)| ≤ ν ≤ β ≤ ⌊log₂|S|⌋ ;
- ν explique le losange (ν = 1), que le carnet donnait seulement comme un cas où β n'est pas atteint.

**Ce que la direction retient de C.** L'invariant ν, que A et B ont trouvé de leur côté sous d'autres noms ; la proposition sur 𝒫(ℤ₄), que personne d'autre n'a ; le critère exact de détermination (irrédondance des carrés au-dessus de H) ; l'exemple où l'adaptativité aide la restitution ; « Fano contre triples ». Le lien avec les ensembles sans progression de trois termes est noté comme une lecture, sans usage dans la preuve.

**Test retenu pour juger l'idée 1** (repris de la seconde recherche) : calculer max_z |D(z)|, ν et β sur 𝒫(ℤ_m), m = 4 à 7, et confirmer max_z |D(z)| = 2 dans 𝒫(ℤ₄) par énumération de tous les points pour n = 3. L'expérience le fait.

## Choix de la piste et ce que doit faire la démonstration

**Piste retenue.** Un seul texte, en sept parties qui suivent les questions de l'énoncé. Il reprend les preuves communes et tranche les points suivants.

1. **Question 1.** Démontrer |D(z)| ≤ ν(S) ≤ β(S), les cas (a), (b) et (c), l'atteinte dans 𝔹^K et pour toute taille s, la non-atteinte de β (Λ, 𝒫(ℤ₃)). Redémontrer séparément la proposition de C sur 𝒫(ℤ₄), sans s'appuyer sur son calcul partiel. Dire clairement que la réponse à (d) est une borne, et que l'invariant exact max_z |D(z)| n'a pas de description intrinsèque connue.
2. **Question 2.** Localisation, préfixes avec le compte 1 + 2n|D(z)|, coût exact |D(z)|, critère de détermination de C, cas où elle vaut (séparation par des chaînes, treillis distributifs) et contre-exemple dans Π₃.
3. **Question 3.** La valeur (1 − κ_q)/(2 − κ_q) pour tout S et tout 𝒵, par l'argument de conditionnement (sans minimax) ; le passage à C_q sous symétrie ; les contre-exemples sans symétrie, dont celui de C pour q = 2.
4. **Question 4.** La minoration générale, la valeur exacte sous symétrie en (M_q, M′_q), le cas où la réponse désigne le témoin, l'extinction de rails de A. Dire ce qu'on sait de l'adaptativité : inutile pour la décision, utile pour la restitution dans l'exemple de C.
5. **Question 5.** La région s ≥ c·(1 − κ_q).
6. **Question 6.** Circuits, identité, certificat, extraction avec circuit (v tests) et en boîte noire (r évaluations). Dire où sert la commutativité.
7. **Question 7.** Les trois retraits, avec les exemples explicites.

**Expérience.** Elle rejoue de façon indépendante, avec ses propres programmes :
- le maximum de |D(z)| dans les six témoins, et dans 𝒫(ℤ₄) pour n = 2 et n = 3, exhaustivement si le calcul le permet ;
- les valeurs de décision et de restitution des six témoins pour n = 1, 2 et q = 1, 2, 3, par un programme linéaire exact sur des lois non symétriques ;
- le contre-exemple « Fano contre triples » ;
- le compte de portes du circuit de H ;
- l'identité et l'extraction de 3-SAT sur les cas dégénérés.

**Hors de la preuve, marqué comme ouvert :** une description intrinsèque de max_z |D(z)| ; une formule fermée pour M_q ; l'utilité de l'adaptativité pour la restitution quand 𝒵 = S²ⁿ ; le cas non commutatif.

**Cible Lean.** Aucune cible n'est figée. L'énoncé du cycle a sept questions, dont trois portent sur des jeux : une proposition Lean qui lui corresponde demanderait un modèle d'arbres de décision et de protocoles, hors de portée d'un cycle court, et le projet Lean du laboratoire n'a pas Mathlib. Le cycle vise le niveau 3. Le formaliseur écrit un développement autonome du noyau (monotonie, scission, irrédondance, 2^{|D(z)|} ≤ |S|) s'il y parvient, et documente la lacune pour le reste.

## Décision de recherche

**Piste retenue (consolidation des deux résultats).**
1. *Si elle réussit, quelle décision change ?* Les énoncés audités entrent au registre. Les deux fiches du 15 décembre sont corrigées sur les cinq points ci-dessus. La troisième porte de la fiche du 11 décembre est reformulée. La piste « prolongement idempotent en boîte noire » se clôt comme outil local : on ne lui consacre plus de cycle.
2. *Quel résultat ferait prendre une autre direction ?* Un point z avec |D(z)| > ν(S), ou une stratégie de décision sous (1 − κ_q)/(2 − κ_q). Trois explorations et trois jeux de programmes n'en ont trouvé aucun. Si le contradicteur en trouve un, la question d'une amplification sans soustraction se rouvre.

**Idée de C (l'invariant ν n'est pas toujours atteint).**
1. *Si elle tient, quelle décision change ?* Aucune décision de recherche. Elle change un énoncé : la réponse à la question 1 (d) est une borne, pas une valeur, et la conjecture de A est retirée.
2. *Première question qui permettra de la juger.* Le maximum de |D(z)| dans 𝒫(ℤ₄) pour n = 3, par énumération exhaustive, vaut-il 2 ? L'expérience y répond.

Ces réponses ne classent aucune piste par sa proximité avec P contre NP. Le résultat reste local.

## Mémoire utile

Trois pièces du carnet ont servi, au sens du protocole 3 :
- la fiche du masque (2026-12-15-le-masque-rend-le-prolongement-idempotent-muet.md), retrouvée par la requête « prolongement d'une fonction booléenne dans un semi-anneau idempotent, test d'identité en boîte noire ». Transfert démontré : son tableau d'antériorité a servi de point de départ au bibliothécaire, et A a confronté sa dérivation à ses neuf points ;
- la fiche de l'erreur optimale (2026-12-15-erreur-optimale-a-q-evaluations-du-prolongement-masque.md), retrouvée par la requête « erreur optimale exacte pour chercher une aiguille parmi N avec q requêtes ». Transfert démontré : les trois explorations retrouvent sa valeur, et deux corrigent sa borne de restitution ;
- la famille 284 (openai-math-284/README.md), retrouvée par la même requête. Analogie plausible, sans effet sur le cycle : son couplage est le cas où une lecture voit un seul mot.
