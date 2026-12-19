# Relations pour les fiches isolées (chantier 1, 11 décembre 2026)

Rapport de l'agent « Relieur » (agent Claude Opus), 11 décembre 2026. Rien n'est écrit dans `memoire/relations.json` : chaque ligne du tableau final est une proposition à l'orchestration.

**Règle suivie.** Une relation n'est proposée que si un fait mathématique précis la justifie. La proximité de sujet ne suffit pas. Une fiche peut rester isolée après examen.

**Natures employées dans le tableau final.**

- **Transfert démontré** : l'argument tient en quelques lignes, donné dans la section de la fiche. Un lemme cité de mémoire est signalé.
- **Analogie plausible** : même mécanisme, mais l'hypothèse de transport n'est pas vérifiée. Le libellé commence par « rapproche » ou « compare ».
- **Autre lien** : filiation explicite entre deux fiches (un cycle résout un blocage, une fiche emprunte l'outil d'une autre, une fiche délimite la portée d'une autre). Le fait est écrit dans l'une des deux fiches.

**Origine des propositions.** Quatre fiches de la route 3-SAT portent une rubrique « Relations proposées à l'orchestration », écrite par le lead de la route et non relue : horaires partiels, horaires libres, hors des horaires et schémas à produit de clauses. La fiche du cycle 89 (mesures partagées) n'en a pas : vérifié par recherche du titre de rubrique. Les 21 propositions du lead sont confrontées une à une aux fiches cibles, avec un verdict : **telle quelle**, **à reformuler** ou **rejetée**. J'ajoute ensuite mes propres propositions. J'ai aussi vérifié deux propositions du lead écrites dans une fiche non isolée (le blocage du 11 décembre), parce que leurs cibles sont isolées : le cycle 95 et la famille 039.

**Méthode.** Pour chaque fiche : lecture en entier, au moins deux questions par le sens (`mots_sens.py`, k = 10), au moins une recherche par les mots (`memoire.py mots`), lecture des candidats (questions et réponses, puis les sections utiles). Pour les fiches OpenAI : lecture de « Ce qui a débloqué », des questions et de la section de confrontation au laboratoire.

---

# Mission 1 · Les douze fiches hors OpenAI

## 1. `2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation` (cycle 89)

**Requêtes.** Par le sens : « Peut-on baisser l'exposant du comptage par interpolation en choisissant une meilleure matrice de mesures ? » ; « queue binomiale au-delà d'un écart-type qui force le nombre de mesures partagées » ; « borne inférieure sur le rang d'une matrice à support prescrit par un ensemble acyclique ». Par les mots : « minrang mesures partagées ».

**Ce qu'elles ont rendu.** La fiche elle-même, le cadrage du 7 décembre, les cycles 93 et 95, le cadrage du 8 décembre, le codage d'index, l'exposé d'O'Donnell, la fiche du *cap set* par le rang, les familles 135 et 108.

**Candidats lus.** Le cadrage du 7 décembre en entier, sections T2 et T3 comprises. Les quatre fiches de résolution du 7 décembre en entier. La résolution ETH (questions et réponses). La fiche du *cap set* (questions et réponses).

**Propositions du lead.** Aucune : la fiche n'a pas de rubrique de relations.

**Verdict.** Quatre relations sortantes de ma part, plus des relations entrantes depuis les fiches 2 à 9.

- **Vers le codage d'index (autre lien).** Le cycle emploie la borne du sous-graphe induit acyclique (Bar-Yossef 2011, théorème 3), redémontrée en version linéaire sur tout corps par un bloc triangulaire (section « Corrections » de la fiche).
- **Vers le cadrage du 7 décembre (autre lien).** Le cadrage proposait la lecture en minrang et une borne non auditée (section T2). Le cycle la démontre (C-504 à C-506) et établit l'ordre exact Θ(n(log log n)²/√log n) dans le modèle du manuscrit.
- **Vers l'exposé de Kintali (transfert démontré).**
  - Le lemme 3.3 de Kintali dit : si A[u, w] ≠ 0, l'ensemble des nœuds où a_w(t) ≠ d_u(t) a au plus R − 1 éléments. C'est mot pour mot la condition d'admissibilité du cycle 89, sur les mêmes étiquettes ([r] × [r])^Q.
  - La matrice A = V f(W) de Kintali est donc admissible, et C-504 s'applique : rang(I − A) ≥ D·P[X − X′ ≥ R], avec X et X′ indépendantes de loi Bin(Q, ⌊r/2⌋/r).
  - Sur les rationnels, C-505 donne le plus petit rang possible au plus 2D·e^{−R²/(2Q)}, contre la borne 2D·e^{−R²/(8Q)} du lemme 3.2 de Kintali.
  - Le nombre c de mesures de Kintali est donc encadré par le cycle 89. Aucun choix de f ne le réduit de plus qu'une constante dans l'exposant gaussien.
  - Avec les paramètres de Kintali (R = s³, Q = s⁴), cela n'affecte pas son théorème à ε fixé : le terme des mesures n'y domine pas `[Inférence]`.
- **Vers la résolution ETH (autre lien).** La fiche du manuscrit ne dit pas que le schéma par mesures est optimal dans son modèle. Le cycle 89 le démontre (la constante 1/8 devient 1/2, et l'ordre de l'exposant est forcé), avec la portée restreinte par le cycle 95 : le compte de lignes du manuscrit.

**Rejeté.** La fiche du *cap set* par le rang : même outil général (un rang minoré par une structure), sans énoncé commun. Simple proximité.

## 2. `2026-12-07-resolution-codage-d-index-par-le-minrang` (Bar-Yossef 2011)

**Requêtes.** Par le sens : « borne par un sous-graphe induit acyclique valable pour tout code ou toute matrice » ; « minrang d'un graphe orienté et rang d'une matrice à diagonale un qui s'ajuste au graphe ». Par les mots : « codage d'index acyclique ».

**Ce qu'elles ont rendu.** Les fiches des cycles 89, 93 et 95, les cadrages du 7 et du 8 décembre, la sensibilité par le spectre, les familles 165, 108, 126, 239 et 157, la famille 116 (par les mots), la fiche de fond 16.

**Candidats lus.** Les fiches des cycles 89 et 93 et le cadrage du 8 décembre, en entier. La sensibilité par le spectre et la famille 116, par leurs titres et leurs questions.

**Propositions du lead.** Aucune dans la fiche. Elle reçoit deux propositions du lead, vérifiées aux sections 6 et 7.

**Verdict.** Trois relations entrantes, toutes fondées sur l'emploi effectif du théorème 3 sous sa forme linéaire :

- depuis le cycle 89 (ma proposition) ;
- depuis le cadrage des horaires partiels (lead, vérifiée) ;
- depuis le cycle 93 (lead, vérifiée).

**Rejeté.** La sensibilité par le spectre et la famille 116 : aucun énoncé de l'une ne sert, ne borne ni ne contredit un énoncé de l'autre.

## 3. `2026-12-07-resolution-eth-preuve-simplifiee-par-remplacement-spectral` (Kintali 2026)

**Requêtes.** Par le sens : « remplacement spectral par une permutation corrigée par un polynôme de bas degré sur des directions exceptionnelles » ; « décider 3-SAT en 2^{εn} pour tout ε par sparsification et occurrences bornées ». Par les mots : « Kintali ».

**Ce qu'elles ont rendu.** La fiche elle-même, la résolution ETH, le cadrage du 7 décembre, la famille 378, les fiches 68 et 69, la PCP par amplification, la méthode polynomiale.

**Candidats lus.** La fiche 68 (questions et réponses), la famille 378 (questions et réponses), la résolution ETH (questions et réponses), la fiche 69 (questions et réponses).

**Verdict.** Trois relations.

- **Depuis le cycle 89 (transfert démontré)** : voir la section 1.
- **Vers la résolution ETH (autre lien).** L'exposé reprend le remplacement spectral et la récupération de Taylor du manuscrit, restreints à la décision de 3-SAT et à des paramètres fixés par un entier s.
- **Vers la fiche 68 (autre lien).**
  - L'exposé n'obtient que la décision parce que son lemme 1.2 est la sparsification d'Impagliazzo, Paturi et Zane, dont les branches peuvent partager des modèles.
  - La fiche le dit : « Seule l'équivalence booléenne compte ». C'est la distinction entre recouvrement et partition que la fiche 68 étudie : le recouvrement conserve le verdict, pas le compte.

**Rejeté.** La famille 378 : elle double la résolution ETH pour le même manuscrit. La fiche 69 : son objet (les annulations dans la contraction) n'est pas employé par l'exposé.

## 4. `2026-12-07-resolution-eth-vue-comme-un-permanent-creux` (O'Donnell 2026)

**Requêtes.** Par le sens : « calcul du permanent d'une matrice creuse de degré borné en temps sous-exponentiel » ; « polynôme de bas degré qui coïncide avec la parité sauf sur une petite fraction et rang de la correction ». Par les mots : « permanent petit rang ».

**Ce qu'elles ont rendu.** La fiche elle-même, la résolution ETH, la famille 108, la fiche parité hors de AC⁰[p], le *cap set*, la PCP, le blocage de la partie multilinéaire, VP ≠ VNP par la géométrie métrique, la famille 379.

**Candidats lus.** La fiche parité, jusqu'à « Comment la preuve marche » compris. La résolution ETH (questions et réponses). VP ≠ VNP par la géométrie métrique (titre et ancrage).

**Verdict.** Trois relations.

- **Depuis la fiche parité (transfert démontré).** C'est le transfert le plus net du lot.
  - La fiche d'O'Donnell note que l'exposé ne dit pas pourquoi le degré d doit valoir √(ℓ log ℓ).
  - L'argument de dimension de Smolensky, rapporté dans la fiche parité (étapes 4 et 5, lemme 13.6 d'Arora et Barak), répond.
  - Soit g un polynôme de degré d en les variables ±1, et G l'ensemble où g coïncide avec x₁⋯x_ℓ. Sur G, tout monôme x_S avec |S| > ℓ/2 vaut g·x_{S^c}, de degré au plus d + ℓ/2. Donc |G| ≤ Σ_{i ≤ ℓ/2 + d} C(ℓ, i).
  - L'argument ne demande qu'un corps où 1 ≠ −1 : il vaut sur ℚ, où travaille O'Donnell.
  - Par sa formule 5.4, le rang de la correction E est exactement le nombre de motifs en désaccord. D'où rang(E) ≥ 2^ℓ·P[Bin(ℓ, ½) > ℓ/2 + d], pour toute correction de la forme X^{⊗ℓ} − g(X₁, …, X_ℓ).
  - Exiger rang(E) ≤ 2^ℓ/ℓ^{100}, comme le théorème 5.1, force donc P[Bin(ℓ, ½) > ℓ/2 + d] ≤ ℓ^{−100}. Par la minoration usuelle de la queue binomiale, d ≥ c·√(ℓ log ℓ) `[minoration de queue standard, non redémontrée ici]`.
  - Le degré du théorème 5.1 est donc optimal à une constante près pour toute correction diagonale dans la base de Hadamard. Les autres corrections ne sont pas couvertes.
- **Vers la résolution ETH (autre lien).** L'exposé reprend le schéma « déformation puis interpolation » du manuscrit. Il le porte sur le permanent d'une matrice creuse, avec une correction de petit rang à la place des mesures entières.
- **Vers le cycle 89 (analogie plausible).**
  - Les deux schémas paient une queue binomiale de même forme : e^{−d²/(8ℓ)} pour le degré d et les ℓ points, contre e^{−R²/(8Q)}.
  - Le minorant ci-dessus a la forme de C-504 (rang ≥ D·P[X − X′ ≥ R]).
  - Hypothèse de transport non vérifiée : que la correction de rang d'O'Donnell soit un minrang à support prescrit au sens du cycle 89. La fiche d'O'Donnell le dit elle-même non vérifié.

**Rejeté.** Kintali–O'Donnell : deux exposés du même manuscrit, sans énoncé qui serve l'autre. Simple proximité.

## 5. `2026-12-07-resolution-seuils-et-limites-de-la-contraction-pour-3-sat` (Majdoddin 2026)

**Requêtes.** Par le sens : « seuil de croisement astronomique de la contraction récursive d'un réseau de tenseurs pour 3-SAT » ; « fonctionnelles quantiques et rang d'aplatissement pour borner une contraction de tenseurs du graphe complet ». Par les mots : « Majdoddin ».

**Ce qu'elles ont rendu.** La fiche elle-même, le cadrage du 9 décembre, le cadrage du 7 décembre (section T3), la fiche 11, le cadrage T2 du 11 décembre, la fiche de fond 16, le cadrage des blocs du 6 décembre, les familles 379, 353, 265 et 219.

**Candidats lus.** La fiche 11 (questions et réponses, résultat), le cadrage du 7 décembre (section T3), le cadrage du 9 décembre en entier.

**Verdict.** Deux relations de ma part et une du lead, vérifiée à la section 8.

- **Vers la fiche 11 (autre lien).** La fiche 11 annonce le gain de la contraction sans ordre de grandeur. Majdoddin chiffre les seuils (log₂ m* de 417 à 2,2·10¹² selon le cas). Il rapporte que la voie principale d'OpenAI est une recherche exhaustive sous 2^{1,09·10¹⁰} variables (d'après Szeider 2026). Il démontre un exposant au moins 1/log₂ K pour tout algorithme en grille.
- **Vers le cadrage du 7 décembre (autre lien).** La section T3 du cadrage résumait Majdoddin d'après ses sections 1 à 3. La fiche complète la lecture : le théorème 4.13, le lemme des trois cellules, les sept problèmes ouverts et la « porte ouverte » des configurations à trois groupes.

**Rejeté.** La fiche 69 : le lien passe déjà par le cadrage du 7 décembre. Le cycle 89 : Majdoddin ne traite pas des mesures, comme le dit la fiche du cycle 89 elle-même.

## 6. `2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points`

**Requêtes.** Par le sens : « métrique de type négatif deux grands ensembles éloignés théorème de structure ARV » ; « Peut-on baisser l'exposant du comptage par interpolation en choisissant une meilleure matrice de mesures ? ». Par les mots : « type négatif ».

**Ce qu'elles ont rendu.** La fiche elle-même, le cycle 93, les familles 324, 335, 146, 359 et 050, la méthode polynomiale, la fiche 20.

**Candidats lus.** La famille 117 (questions et réponses, section M2). Le cycle 93 en entier. Les familles 324 et 335 par leurs titres : géométrie sans énoncé de séparation, donc écartées.

**Propositions du lead (4).**

1. Vers le cycle 89 : « précise l'obligation ouverte du cycle 89… ». **Telle quelle.** Le fait est exact : la borne par moyenne et l'échelle log N. La borne par moyenne a été démontrée depuis (C-528).
2. Vers le cadrage du 7 décembre : « précise la seconde contrainte du blocage… ». **Telle quelle.**
3. Vers le codage d'index : « applique la borne par ensemble sans arc à deux parties éloignées… ». **Telle quelle.**
4. Vers `openai-math-117/README` : « s'appuie sur le théorème de structure des métriques de type négatif, dont la quasi-optimalité est établie dans ». **À reformuler, sens inversé.**
   - La famille 117 ne contient pas le théorème de structure : recherche de « structure », « ARV », « Arora », « type négatif » sans résultat. Le blocage ne s'appuie donc pas sur elle.
   - Elle contient en revanche, en M2, un écart d'intégralité OPT/GL ≥ c√log n/(log log n)³ pour la coupe la plus creuse uniforme, sous la relaxation de Goemans–Linial.
   - D'où un transfert démontré, sous le lemme d'arrondi d'ARV `[cité de mémoire : Arora, Rao et Vazirani 2009]`. Ce lemme dit : si toute métrique de type négatif étalée sur n points avait deux parties de taille linéaire à distance δ(n), la relaxation approcherait la coupe uniforme à un facteur O(1/δ(n)).
   - L'écart de M2 force donc δ(n) ≤ C(log log n)³/√log n pour une infinité de n. Le théorème de structure ne peut pas être amélioré au-delà d'un facteur (log log n)³ pour les métriques de type négatif générales.
   - Cela ne touche pas la distance de Hamming des horaires, une métrique ℓ₁ pour laquelle la relaxation est exacte.
   - La conséquence pour le blocage : fermer l'écart restant demande la structure propre de la distance de Hamming (transformation U2 du blocage), pas un théorème général de type négatif.
   - Reformulation, départ `openai-math-117/README` : voir le tableau.

**Mes propositions.** Aucune de plus : la relation avec le cycle 93 est la proposition du lead écrite dans le cycle 93 (section 7).

## 7. `2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees` (cycle 93)

**Requêtes.** Par le sens : « partition aléatoire à remplissage d'un espace métrique fini et ordre aléatoire des morceaux » ; « Peut-on baisser l'exposant du comptage par interpolation… ». Par les mots : « type négatif », « horaires étiquettes peuplées ».

**Ce qu'elles ont rendu.** La fiche elle-même et des familles de la veille (253, 110, 333, 211, 185, 055) sur les partitions ou les plongements. Aucune ne parle d'un minrang ou d'un schéma.

**Candidats lus.** Les familles 253 et 110 par leurs ancrages (partitions de graphes, sans rapport avec un rang). La fiche 11. La famille 117.

**Propositions du lead (6).**

1. Vers le cadrage des horaires partiels : « résout pour l'essentiel le blocage… ». **Telle quelle.**
2. Vers le cycle 89 : « prolonge le plancher du cycle 89… et lève l'obligation… ». **Telle quelle** (C-510, version 2).
3. Vers le cadrage du 7 décembre : « précise la seconde contrainte… nombre d'horaires distincts ». **Telle quelle.** Elle est voisine de la proposition 2 de la section 6, mais celle-ci est conjecturale et celle-là démontrée : garder les deux.
4. Vers le codage d'index : « applique la borne par ensemble sans cycle à des ensembles tirés d'un découpage aléatoire… ». **Telle quelle.**
5. Vers `openai-math-117/README` : « s'appuie sur les ensembles nuls aléatoires…, voisins du théorème de structure dont traite ». **Rejetée.** La famille 117 ne traite ni du théorème de structure ni des ensembles nuls aléatoires. « Voisins » exprime une proximité. Le lien réel passe par la reformulation de la section 6.
6. Vers `11-sat-sous-exponentiel` : « borne ce que peut donner le choix des horaires dans le comptage par interpolation rappelé dans ». **À reformuler.** La correction du 10 décembre limite les planchers au compte de lignes du manuscrit (C-546). Le libellé doit le dire.

## 8. `2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n`

**Requêtes.** Par le sens : « matrice de polynômes qui vaut l'identité en zéro ne peut être de petit rang en beaucoup de points » ; « modèle de Dias et Lima borne d'absorption lignes de mesure ». Par les mots : « forme de Smith », « Dias Lima ».

**Ce qu'elles ont rendu.** Le cycle 95, le blocage du 11 décembre, la méthode polynomiale, le *cap set*, la fiche 14, la résolution VP ≠ VNP, les familles 252, 325, 282 et 201.

**Candidats lus.** La fiche 14 (questions et réponses), la méthode polynomiale (questions et réponses, et ligne 25 : « un polynôme d'une variable de degré inférieur au nombre de ses zéros est nul »), Majdoddin, le cycle 95.

**Propositions du lead (5).**

1. Vers le cycle 93 : « borne la portée du plancher du cycle 93 : il vaut pour un sous-modèle, alors que le modèle publié… n'a qu'un plancher en racine de n ». **À reformuler.** Depuis le cycle 95 (C-539), le plancher connu sur 𝓕(λ₀) est en n^{2/3}. La seconde moitié du libellé est donc dépassée. Garder le fait durable : le plancher du cycle 93 porte sur un sous-modèle.
2. Vers `14-limites-compression` : « complète la lecture de Dias et Lima… ». **Telle quelle.** La généralisation annoncée a été confirmée par le cycle 95 (C-538).
3. Vers Majdoddin : « précise en quoi l'annexe de contraction d'OpenAI sort de la classe étudiée, et d'où vient sa racine de logarithme… ». **Telle quelle.** Réserve : l'origine de la racine vient de l'analyse du bibliothécaire K, non relue. À signaler dans la justification.
4. Vers le cadrage du 7 décembre : « précise que les deux voies du manuscrit butent sur le même verrou… ». **Telle quelle.**
5. Vers la méthode polynomiale : « rapproche la chute de rang… de la propagation des zéros et du lemme de rang ». **Rejetée comme doublon.** Le même lien est proposé, sous forme démontrée et auditée, par le cycle 95 (section 9, proposition 5). Garder celle du cycle 95.

**Relation entrante.** Depuis le cycle 95 (lead, section 9).

## 9. `2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers` (cycle 95)

**Requêtes.** Par le sens : « matrice de polynômes qui vaut l'identité en zéro… » ; « modèle de Dias et Lima borne d'absorption lignes de mesure ». Par les mots : « Dias Lima », « déterminant d'interpolation ».

**Ce qu'elles ont rendu.** Le blocage du 11 décembre, le cadrage du 9 décembre, la fiche 14, la méthode polynomiale, les familles 005 et 017 (déterminants d'interpolation).

**Candidats lus.** Le blocage du 11 décembre (questions, « Ce qui manquait », témoin, relations proposées). La méthode polynomiale. Les familles 005 et 017 (« Ce qui a débloqué »).

**Propositions du lead (6).**

1. Vers le cadrage du 9 décembre : « résout en partie le blocage… et l'idée que la chute de rang s'arrête à racine de n est réfutée, contre ce qu'écrivait ». **Telle quelle.** Le cycle réfute bien une affirmation du cadrage (C-544). « Réfutée » n'est pas reconnu comme le verbe « réfute » : le type restera « résout », ce qui convient à l'essentiel.
2. Vers le cycle 93 : « précise la portée… compte de lignes du manuscrit ». **Telle quelle** (C-546).
3. Vers le cycle 89 : même libellé. **Telle quelle.**
4. Vers `14-limites-compression` : « prolonge les limites de Dias et Lima… ». **Telle quelle.**
5. Vers la méthode polynomiale : « applique la propagation des zéros au déterminant…, geste voisin de ceux que décrit ». **À reformuler.** « Geste voisin » est une proximité. Le fait précis : l'outil est le principe qu'un polynôme non nul d'une variable a au plus autant de zéros, comptés avec multiplicité, que son degré, énoncé dans la méthode polynomiale. Il est appliqué au déterminant d'une matrice de polynômes.
6. Vers `11-sat-sous-exponentiel` : « borne le coût de tout schéma à produit de clauses… ». **Telle quelle.**

**Proposition du lead écrite ailleurs, vérifiée.** Depuis le blocage du 11 décembre, vers le cycle 95 : « précise pourquoi le plancher du cycle 95 s'arrête à n^{2/3}… ». **Telle quelle.** Le témoin des plans parallèles le montre (identité contrôlée en entiers, démonstration non relue).

**Rejeté.** Les familles 005 et 017 : leur déterminant d'interpolation est arithmétique (un entier non nul minoré, majoré par l'analyse). Le déterminant du cycle 95 est un polynôme non nul dont on compte les zéros. Même famille de gestes, sans hypothèse commune. Simple proximité.

## 10. `veille-liu-pass-2020/README`

**Requêtes.** Par le sens : « difficulté moyenne de la complexité de Kolmogorov en temps borné et fonctions à sens unique » ; « taille minimale de circuit MCSP métacomplexité difficulté en moyenne ». Par les mots : « Kolmogorov sens unique ».

**Ce qu'elles ont rendu.** La fiche seule par les mots. Par le sens : Hirahara 2018, la magnification (fiches 07 et 25), le plafond sous le seuil de magnification, la borne à toute longueur, Williams, la fiche 08.

**Candidats lus.** La fiche 27 (questions et réponses). Hirahara 2018 (questions et réponses).

**Verdict.** Deux relations.

- **Vers la fiche 27 (autre lien : délimitation explicite).** La fiche lie elle-même Liu et Pass à la fiche 27. Elle établit que les conversions entre programme et circuit ne donnent que des majorations de taille. Elle nomme ce qui manque pour transférer la difficulté vers un séparateur de Gap-MCSP : un séparateur qui donne une heuristique pour K^t, avec une loi, une précision et un conseil contrôlés.
- **Vers Hirahara 2018 (analogie plausible).** Les deux énoncés se composeraient. Sans fonction à sens unique, Liu et Pass donnent une heuristique moyenne pour K^t sur des chaînes uniformes. Hirahara déduit d'un algorithme moyen sur les tables uniformes une approximation dans le pire cas de la taille minimale d'un circuit. Deux hypothèses de transport ne sont pas vérifiées :
  - la mesure (K^t contre la taille d'un circuit sur une table) ;
  - le modèle d'erreur (échec de probabilité 1/p chez Liu et Pass, contre des erreurs bornées sur chaque table et des abstentions limitées chez Hirahara).

## 11. `veille-pequalnp-a167/README`

**Requêtes.** Par le sens : « deux branches d'un circuit doivent réussir avec le même choix des variables partagées » ; « recollement existentiel d'états partagés entre blocs et accord des témoins ». Par les mots : « témoins branches ».

**Ce qu'elles ont rendu.** La fiche elle-même, les fiches 63, 64, 19, 22, 16 et 47, garantie de découpage, la famille 368.

**Candidats lus.** Les fiches 63, 64 et 66 (questions et réponses). La fiche cite elle-même les cycles 40, 44 et 57.

**Verdict.** Deux relations.

- **Vers la fiche 66, cycle 57 (transfert démontré, négatif mais exact).**
  - Sur le petit cœur du cycle 57, deux contrôles laissent 4 et 6 survivants. Le circuit de A-167 rend deux fois OUI.
  - Le bit d'existence ne classe donc pas les comptes que compare l'étape de choix du compteur.
  - La fiche mesure aussi la largeur w des câblages bruts des trois fichiers du cycle (1, 4 et 4).
- **Vers la fiche 63, cycle 40 (analogie plausible).**
  - Chez A-167, à une porte ET, seules les variables partagées de signes opposés doivent être consultées avec une même valeur. Les autres se concilient par monotonie.
  - La fiche 63 exige un même témoin pour les états partagés. Le chemin XOR (12, 12, 12 et 6 mots, mot 0101) est un cas où la variable partagée y₁ a les deux signes.
  - Hypothèse non vérifiée : que la projection du cycle 40 se donne comme un circuit ET/OU signé de largeur maîtrisée. La fiche le dit : le nombre de ports ne donne pas cette largeur.

**Rejeté.** La fiche 64, cycle 44 : la fiche propose seulement « un autre moyen » si un circuit signé est fourni. Simple proximité.

## 12. `veille-pequalnp-a169/README`

**Requêtes.** Par le sens : « couvertures minimums de sommets d'un graphe biparti représentant une relation fermée par union et intersection » ; « relation de ports visibles fermée sous intersection et union après inversion de bits ». Par les mots : « couverture minimum ».

**Ce qu'elles ont rendu.** La fiche elle-même, les fiches 61, 62, 63 et 59, les familles 007, 162, 165 et 173.

**Candidats lus.** Les fiches 65 et 61 (questions et réponses).

**Verdict.** Deux transferts démontrés, chacun par énumération exhaustive dans la fiche.

- **Vers la fiche 65, cycle 47.**
  - Les 144 mots visibles de la forêt deviennent, après inversion des positions paires (masque 0101010101), une famille fermée par union et par intersection : 0 sortie sur 10 440 couples.
  - Le critère de L-lib-1501 s'applique donc. Un graphe biparti de 20 sommets et de degré au plus trois représente exactement ces 144 mots par ses couvertures minimums (2^20 sous-ensembles parcourus).
- **Vers la fiche 61, cycle 36.**
  - La relation x₁ ∨ (x₂ = x₃) du bloc attaché échoue au critère pour chacun des huit masques. J'ai recontrôlé deux lignes de la table (masques 000 et 100).
  - Aucun graphe de couvertures minimums ne la représente, bien que la relation soit connue exactement.

---

# Mission 2 · Les quarante premières fiches OpenAI isolées

**Méthode.** Pour chacune : « Ce qui a débloqué » (outil, hypothèse, forme d'obstacle), questions, et section de confrontation au laboratoire. Puis recherche d'un mécanisme qui opère dans une fiche de blocage, de résolution ou de fond. Requêtes communes par les mots : « déterminant d'interpolation », « Seshadri », « second moment », « couverture minimum ». Par le sens : les questions des sections 8 et 9 ci-dessus.

**Constat général.**

- Les quarante fiches (001 à 044, sauf 003, 006, 007 et 036) portent sur la théorie des nombres, la géométrie algébrique et l'algèbre.
- Chacune contient un test de transfert vers un cycle ancien : cycles 2, 4, 5, 7, 15, 17, 18, 22, 26, 30, 32, 37 et 38, dont le cycle 18 seize fois.
- Presque toutes concluent elles-mêmes « aucun appui établi ». Leurs calculs rejouent le témoin du cycle (par exemple les effectifs (1, 7, 7, 1) et (0, 8, 8, 0) des deux lampes) sans appliquer l'outil de la famille.
- Un test de transfert négatif qui rejoue un témoin n'est pas un transfert : ces fiches restent isolées.

| Fiche | Outil | Cycle confronté | Verdict |
|---|---|---|---|
| `openai-math-001/README` | transport de classes de Hodge | 18 | reste isolée : aucun encodage des clauses |
| `openai-math-002/README` | valuations, BSD | 18 | reste isolée : Sha ≥ 1 alors qu'un compte peut être nul ; non-identification seulement |
| `openai-math-004/README` | recherche concurrente zéro / test négatif | 18 | reste isolée : l'indécidabilité ne borne pas la restriction booléenne (dit par la fiche) |
| `openai-math-005/README` | déterminant de moments, deux bornes | 22 | reste isolée : simple proximité avec le cycle 95 (section 9) |
| `openai-math-008/README` | dimension de l'algèbre de tresses | 15 | reste isolée : la substitution commutative annule les commutateurs |
| `openai-math-009/README` | reconstruction d'un corps | 32 | reste isolée : rejoue le témoin du cycle 32 |
| `openai-math-010/README` | modularité au premier 2 | 2, 3 | reste isolée |
| `openai-math-011/README` | fibres de produits friables | 17, 22 | reste isolée |
| `openai-math-012/README` | comptes par tranches | 18, 1 | reste isolée : l'inclusion-exclusion du cycle 1 est une identité banale |
| `openai-math-013/README` | statistique de collision des restes | 17 | reste isolée : l'identité « collision = 1/K + écart à l'uniforme au carré » ne donne pas la borne (dit par la fiche) |
| `openai-math-014/README` | orbites nilpotentes | 17 | reste isolée |
| `openai-math-015/README` | rigidité par l'entropie | 22, 30 | reste isolée |
| `openai-math-016/README` | rencontres sur une courbe | 18 | reste isolée |
| `openai-math-017/README` | déterminant d'interpolation | 5 | reste isolée : simple proximité avec le cycle 95 |
| `openai-math-018/README` | données locales | 18 | reste isolée |
| `openai-math-019/README` | sections et points | 26 | reste isolée : « image d'une restriction » commune, sans critère transportable |
| `openai-math-020/README` | crible, classes interdites | 32 | reste isolée |
| `openai-math-021/README` | crible et renouvellement | 32 | reste isolée |
| `openai-math-022/README` | second moment d'une somme d'indicatrices | 32 | **une relation** (transfert démontré, ci-dessous) |
| `openai-math-023/README` | sommes de Gauss cubiques | 22 | reste isolée : aucune application multiplicative non triviale vers ±1 |
| `openai-math-024/README` | collisions des représentations | 17 | reste isolée |
| `openai-math-025/README` | densité de fractions unitaires | 18 | reste isolée |
| `openai-math-026/README` | multiplicité des départs | 17 | reste isolée |
| `openai-math-027/README` | points entiers | 17 | reste isolée |
| `openai-math-028/README` | marches gaussiennes | 30 | reste isolée : sur le tore, les itérations reviennent au départ |
| `openai-math-029/README` | racines primitives | 30 | reste isolée : l'ordre maximal des bases coexiste avec l'échec du détecteur |
| `openai-math-030/README` | modularité ; borne d'union | 18, 1 | reste isolée : borne d'union banale |
| `openai-math-031/README` | anabélien | 32 | reste isolée |
| `openai-math-032/README` | Hodge, multiplication complexe | 18 | reste isolée |
| `openai-math-033/README` | Iitaka, fibres | 2 | reste isolée |
| `openai-math-034/README` | abondance | 37 | reste isolée |
| `openai-math-035/README` | semi-amplitude | 18 | reste isolée |
| `openai-math-037/README` | volume normalisé | 7 | reste isolée |
| `openai-math-038/README` | Fujita | 18 | reste isolée |
| `openai-math-039/README` | constantes de Seshadri à plusieurs points | 17, 18 | **une relation** (analogie plausible, proposée par le lead du blocage du 11 décembre, reformulée) |
| `openai-math-040/README` | Bloch | 18 | reste isolée |
| `openai-math-041/README` | base d'une fibration | 4, 38 | reste isolée |
| `openai-math-042/README` | propriété d'Oka | 18 | reste isolée |
| `openai-math-043/README` | P = W | 18 | reste isolée |
| `openai-math-044/README` | formule de coupure de Hikita | 26 | reste isolée : ressemblance de construction seulement (dit par la fiche) |

**`openai-math-022/README` → `2026-11-28-cercle-et-trio-de-regles` (transfert démontré, modeste).**

- L'outil de la famille 022 est le contrôle du second moment d'une somme d'indicatrices. Il s'applique au cycle 32 sous l'hypothèse nommée : on connaît les comptes simples et par paires.
- Sur les 20 mots du cercle, la fiche 022 donne ΣX = 29 et ΣX² = 49 dans les deux instances.
- Par Cauchy–Schwarz, le nombre de mots violés vérifie #{X > 0} ≥ (ΣX)²/ΣX² = 841/49 ≈ 17,2. Il en reste donc au plus deux survivants, dans les deux instances.
- La borne est juste (0 et 1 survivant) mais ne sépare pas zéro de un. Elle chiffre la limite que la fiche du cercle établit par le trio 6, 7, 8.
- Le calcul est de moi, à partir des valeurs relevées dans 022.

**`2026-12-11-blocage-entre-n-deux-tiers-et-n-sur-racine-de-log-n-la-methode-des-familles-est-epuisee` → `openai-math-039/README` (analogie plausible, proposition du lead reformulée).**

- L'outil généralisé du blocage, Σ_t m_t ≤ R·deg G, est une inégalité de Bézout entre une courbe de degré R (T ↦ P(T)) et une hypersurface G = 0 qui s'annule à l'ordre m_t le long des lieux V_t.
- Les constantes de Seshadri à plusieurs points mesurent le même compromis entre degré et somme des multiplicités. Le théorème de M1 (somme des m_i < d√r pour r ≥ 10 points très généraux du plan) en est l'exemple.
- Hypothèse de transport non vérifiée : les V_t sont des variétés déterminantielles très spéciales, pas des points très généraux. Rien dans 039 ne s'applique tel quel.
- Le libellé du lead, « rapproche… des constantes de Seshadri », est gardé en nommant le mécanisme commun.

---

# Relations proposées à l'orchestration

Chaque libellé se lit « départ ⟨libellé⟩ arrivée ». Noms vérifiés sur le disque (fiches/<nom>.md). La colonne « origine » distingue les propositions du lead que j'ai vérifiées (L, avec leur verdict) de mes propres propositions (R).

### A. Propositions du lead, vérifiées

| départ | libellé | arrivée | nature | origine | justification en une phrase |
|---|---|---|---|---|---|
| 2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points | précise l'obligation ouverte du cycle 89 : la bonne échelle est le logarithme du nombre d'horaires et non le nombre de points, et la forme en R²/Q se démontre par moyenne, deux points laissés ouverts dans | 2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation | autre lien | L, telle quelle | La borne par moyenne (démontrée depuis, C-528) et l'échelle log N répondent à C-510. |
| 2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points | précise la seconde contrainte du blocage : sans étiquettes toutes peuplées, un théorème de séparation remplace Q ≤ c′·log n par R/Q ≥ b/√log N, ce que ne disait pas | 2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant | autre lien | L, telle quelle | La contrainte des étiquettes peuplées du cadrage est remplacée, hors peuplement, par une contrainte de séparation. |
| 2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points | applique la borne par ensemble sans arc à deux parties éloignées fournies par un théorème de géométrie métrique, emploi absent de | 2026-12-07-resolution-codage-d-index-par-le-minrang | autre lien | L, telle quelle | S × T à distance ≥ R est sans arc : le théorème 3 de Bar-Yossef, en version linéaire, minore le minrang. |
| openai-math-117/README | borne le gain possible du théorème de structure employé : un écart d'intégralité c√log n/(log log n)³ pour la coupe la plus creuse uniforme interdit, pour les métriques de type négatif générales, une séparation meilleure que (log log n)³/√log n, sans toucher la distance de Hamming de | 2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points | transfert démontré (lemme d'arrondi d'ARV cité de mémoire) | L, reformulée et inversée | Une séparation δ(n) donnerait une approximation O(1/δ(n)) que l'écart de M2 interdit ; l'original disait à tort que 117 contient le théorème de structure. |
| 2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees | résout pour l'essentiel le blocage : le plancher tient sans étiquettes toutes peuplées, à un facteur log log n près, ce que demandait | 2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points | autre lien | L, telle quelle | Le cycle 93 démontre ce que le cadrage proposait (C-528 à C-533). |
| 2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees | prolonge le plancher du cycle 89 aux horaires qui ne peuplent pas toutes les étiquettes, et lève l'obligation laissée ouverte par | 2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation | autre lien | L, telle quelle | C-510 est levée avec κ = 12, et le plancher passe aux horaires libres. |
| 2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees | précise la seconde contrainte du blocage : le nombre d'horaires distincts joue le rôle du nombre de points, constat absent de | 2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant | autre lien | L, telle quelle | Les bornes C-529 et C-530 ne dépendent que de N et de R/Q. |
| 2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees | applique la borne par ensemble sans cycle à des ensembles tirés d'un découpage aléatoire des horaires, emploi absent de | 2026-12-07-resolution-codage-d-index-par-le-minrang | autre lien | L, telle quelle | La partition à remplissage, suivie d'un ordre aléatoire, fournit l'ensemble sans cycle du théorème 3. |
| 2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees | borne, dans le modèle de coût du manuscrit qui compte r·h·c lignes de mesure, ce que peut donner le choix des horaires dans le comptage par interpolation rappelé dans | 11-sat-sous-exponentiel | autre lien | L, reformulée | Ajout de la portée fixée par C-546 : hors de ce compte de lignes, le plancher ne vaut plus. |
| 2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n | précise la portée du plancher du cycle 93 : il porte sur un sous-modèle du modèle publié de Dias et Lima, plus libre, ce que ne disait pas | 2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees | autre lien | L, reformulée | La mention « n'a qu'un plancher en racine de n » est dépassée par C-539 ; le fait durable est le sous-modèle. |
| 2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n | complète la lecture de Dias et Lima par leur définition, leur borne d'absorption et leur conception hypothétique, et par une inégalité de chute de rang qui les généralise, absentes de | 14-limites-compression | autre lien | L, telle quelle | La fiche 14 résume Dias et Lima ; la généralisation est confirmée par C-538. |
| 2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n | précise en quoi l'annexe de contraction d'OpenAI sort de la classe étudiée, et d'où vient sa racine de logarithme, ce que résumait en une ligne | 2026-12-07-resolution-seuils-et-limites-de-la-contraction-pour-3-sat | autre lien | L, telle quelle | La remarque 4.3 de Majdoddin est détaillée par le dossier K (origine de la racine : analyse non relue). |
| 2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n | précise que les deux voies du manuscrit butent sur le même verrou, des étiquettes toutes peuplées, constat absent de | 2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant | autre lien | L, telle quelle | La condition M ≥ 2·D²·Δ de la contraction plafonne u comme 12D² ≤ M plafonne Q. |
| 2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers | résout en partie le blocage : le plancher du modèle général monte à n puissance deux tiers sur les formules expansives, et l'idée que la chute de rang s'arrête à racine de n est réfutée, contre ce qu'écrivait | 2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n | autre lien | L, telle quelle | C-539 et C-544 ; le type reconnu sera « résout ». |
| 2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers | précise la portée du plancher du cycle 93 : il porte sur le compte de lignes du manuscrit, pas sur le coût du modèle publié, ce que ne disait pas | 2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees | autre lien | L, telle quelle | C-546 : au sens du modèle, le schéma par horaires a au plus min(n, r·h·c) lignes. |
| 2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers | précise la portée du plancher du cycle 89 : il porte sur le compte de lignes du manuscrit, pas sur le coût du modèle publié, ce que ne disait pas | 2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation | autre lien | L, telle quelle | Même fait (C-546), appliqué au cycle 89. |
| 2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers | prolonge les limites de Dias et Lima par l'absorption à plusieurs lignes et par un plancher en n puissance deux tiers sur une famille expansive, au-delà de ce que résume | 14-limites-compression | autre lien | L, telle quelle | C-538 répond à la question ouverte des auteurs ; C-539 dépasse leur plancher en √n sur 𝓕(λ₀). |
| 2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers | applique au déterminant d'une matrice de polynômes le principe qu'un polynôme non nul d'une variable a au plus autant de zéros, comptés avec multiplicité, que son degré, énoncé dans | 2026-11-29-methode-polynomiale | autre lien | L, reformulée | « Geste voisin » remplacé par le principe exact employé (Σ chutes ≤ kR). |
| 2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers | borne le coût de tout schéma à produit de clauses, la famille qui contient le comptage par interpolation rappelé dans | 11-sat-sous-exponentiel | autre lien | L, telle quelle | Le plancher en n^{2/3} vaut pour tout schéma du modèle, celui du manuscrit compris. |
| 2026-12-11-blocage-entre-n-deux-tiers-et-n-sur-racine-de-log-n-la-methode-des-familles-est-epuisee | précise pourquoi le plancher du cycle 95 s'arrête à n^{2/3} : une conception par plans parallèles satisfait l'inégalité de chute de rang pour toute famille, ce que ne disait pas | 2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers | autre lien | L, telle quelle (fiche non isolée, cible isolée) | Identité Σ(m_h − b_h)² = p²‖∂x‖², contrôlée en entiers. |
| 2026-12-11-blocage-entre-n-deux-tiers-et-n-sur-racine-de-log-n-la-methode-des-familles-est-epuisee | rapproche l'inégalité Σ m_t ≤ R·deg G, une borne de Bézout entre une courbe de degré R et une hypersurface à multiplicités imposées le long de plusieurs lieux, des constantes de Seshadri à plusieurs points de | openai-math-039/README | analogie plausible | L, reformulée | Même compromis entre degré et somme des multiplicités ; hypothèse non vérifiée : les V_t ne sont pas des points très généraux. |

**Propositions du lead rejetées (non reportées).**

- Horaires libres → `openai-math-117/README`, « s'appuie sur les ensembles nuls aléatoires… voisins du théorème de structure dont traite » : la famille 117 ne traite ni de l'un ni de l'autre, et « voisins » exprime une proximité.
- Hors des horaires → `2026-11-29-methode-polynomiale`, « rapproche la chute de rang… » : doublon de la proposition du cycle 95, démontrée et auditée.

### B. Mes propositions

| départ | libellé | arrivée | nature | origine | justification en une phrase |
|---|---|---|---|---|---|
| 2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation | s'appuie sur la borne du sous-graphe induit acyclique, redémontrée en version linéaire sur tout corps par un bloc triangulaire, de | 2026-12-07-resolution-codage-d-index-par-le-minrang | autre lien | R | Le théorème 3 de Bar-Yossef, sur des bits, est la source du bloc triangulaire du cycle 89. |
| 2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation | résout la question T2 du cadrage : toute matrice admissible demande au moins D·P[X − X′ ≥ R] mesures, et l'exposant du schéma vaut Θ(n(log log n)²/√log n) dans son modèle, ce que proposait sans audit | 2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant | autre lien | R | C-504 à C-506 démontrent la borne que la section T2 du cadrage avançait par inférence. |
| 2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation | borne le nombre de mesures du remplacement spectral : la matrice V f(W) vérifie la condition d'admissibilité du cycle 89 (lemme 3.3), donc rang(I − A) ≥ D·P[X − X′ ≥ R], et la constante 1/8 de la majoration passe à 1/2 sur les rationnels, dans | 2026-12-07-resolution-eth-preuve-simplifiee-par-remplacement-spectral | transfert démontré | R | Le lemme 3.3 de Kintali est mot pour mot l'admissibilité du cycle 89 ; C-504 et C-505 s'appliquent. |
| 2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation | précise le schéma par mesures du manuscrit : dans son compte de lignes, aucune matrice ne baisse l'exposant de plus qu'une constante, optimalité absente de | 2026-11-29-resolution-eth-par-deformation-et-interpolation | autre lien | R | C-506 dans le modèle du manuscrit, portée restreinte par C-546. |
| 2026-12-07-resolution-eth-preuve-simplifiee-par-remplacement-spectral | reprend le remplacement spectral et la récupération de Taylor du manuscrit, restreints à la décision de 3-SAT avec des paramètres fixés par un seul entier, que résume | 2026-11-29-resolution-eth-par-deformation-et-interpolation | autre lien | R | L'exposé se présente comme une simplification des sections 2 à 4 du manuscrit. |
| 2026-12-07-resolution-eth-preuve-simplifiee-par-remplacement-spectral | illustre la limite du recouvrement : sa sparsification de décision, dont les branches partagent des modèles, ne conserve que le verdict, d'où un théorème de décision seulement, distinction étudiée dans | 68-sparsification-partition-et-recouvrement | autre lien | R | Le lemme 1.2 d'Impagliazzo, Paturi et Zane est la règle de recouvrement que la fiche 68 oppose à la partition. |
| 2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes | borne le degré du polynôme qui coïncide avec la parité hors d'une fraction ℓ^{−100} : le comptage des monômes de degré au plus ℓ/2 + d, valable sur ℚ, donne rang(E) ≥ 2^ℓ·P[Bin(ℓ, ½) > ℓ/2 + d], donc d ≥ c√(ℓ log ℓ), optimalité laissée ouverte dans | 2026-12-07-resolution-eth-vue-comme-un-permanent-creux | transfert démontré | R | Lemme de Smolensky (fiche parité, étapes 4 et 5) et formule 5.4 d'O'Donnell ; valable pour les corrections diagonales dans la base de Hadamard. |
| 2026-12-07-resolution-eth-vue-comme-un-permanent-creux | reprend le schéma déformation puis interpolation du manuscrit en le portant sur le permanent d'une matrice creuse, avec une correction de petit rang à la place des mesures entières de | 2026-11-29-resolution-eth-par-deformation-et-interpolation | autre lien | R | La section « Ce qui distingue l'exposé du manuscrit » établit la correspondance. |
| 2026-12-07-resolution-eth-vue-comme-un-permanent-creux | rapproche la correction de rang, de degré d en ℓ points, des mesures partagées, de degré R en Q points : même queue binomiale et minorant de même forme, sans que le plancher soit transporté, dans | 2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation | analogie plausible | R | La forme e^{−d²/(8ℓ)} répond à e^{−R²/(8Q)} ; hypothèse non vérifiée : la correction est un minrang à support prescrit. |
| 2026-12-07-resolution-seuils-et-limites-de-la-contraction-pour-3-sat | précise que les gains annoncés n'agissent qu'à des tailles astronomiques : seuils log₂ m* de 417 à 2,2·10¹² pour la récursion d'Anthropic, recherche exhaustive sous 2^{1,09·10¹⁰} variables pour la voie principale d'OpenAI, absents de | 11-sat-sous-exponentiel | autre lien | R | La fiche 11 annonce le gain de la contraction sans seuil ; Majdoddin chiffre et minore. |
| 2026-12-07-resolution-seuils-et-limites-de-la-contraction-pour-3-sat | complète la section T3 du cadrage par le théorème 4.13, le lemme des trois cellules et les sept problèmes ouverts, lus depuis en entier, que résumait d'après trois sections | 2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant | autre lien | R | T3 citait Majdoddin d'après ses sections 1 à 3 seulement. |
| veille-liu-pass-2020/README | distingue la difficulté moyenne de K^t, équivalente aux fonctions à sens unique, de la séparation des tailles de circuit visée : les conversions programme-circuit ne donnent que des majorations, et le transfert reste à établir dans | 27-gap-mcsp-portes-non-affines | autre lien | R | La fiche nomme exactement ce qu'il faudrait (séparateur, puis heuristique pour K^t, avec loi, précision et conseil). |
| veille-liu-pass-2020/README | rapproche l'heuristique moyenne pour K^t que donne l'absence de fonction à sens unique de l'algorithme moyen sur les tables uniformes qui suffit à approcher la taille minimale d'un circuit dans | veille-hirahara-2018/README | analogie plausible | R | Les deux énoncés se composeraient ; hypothèses non vérifiées : la mesure (K^t contre circuit) et le modèle d'erreur. |
| veille-pequalnp-a167/README | éprouve le bit d'existence de A-167 sur l'étape de choix du cycle 57 : deux contrôles laissant 4 et 6 survivants reçoivent tous deux OUI, de sorte que ce bit ne classe pas les comptes que compare | 66-precision-decision-compteur-de-zeros | transfert démontré (négatif) | R | Énumération des huit affectations du petit cœur et mesure des largeurs sur les trois fichiers du cycle. |
| veille-pequalnp-a167/README | rapproche les marques de signes opposés, seules variables partagées à consulter avec une même valeur à une porte ET, de l'exigence d'un témoin commun pour les états partagés, sous l'hypothèse d'un circuit signé que ne fournit pas | 63-etats-partages-et-verdict-conditionnel | analogie plausible | R | Le chemin XOR du cycle 40 (mot 0101) est un cas de variable partagée aux deux signes ; la largeur du câblage n'est pas établie. |
| veille-pequalnp-a169/README | éprouve le critère de représentation sur la forêt du cycle 47 : après le masque 0101010101, les 144 mots visibles sont fermés par union et intersection, et un graphe biparti de 20 sommets les représente exactement, dans | 65-projection-des-arbres-de-clauses | transfert démontré | R | 10 440 couples testés sans sortie ; 2^20 sous-ensembles parcourus : 144 couvertures pour 144 lectures. |
| veille-pequalnp-a169/README | éprouve le critère de représentation sur le bloc attaché : la relation x₁ ∨ (x₂ = x₃) échoue pour chacun des huit masques, donc aucun graphe de couvertures minimums ne la représente, dans | 61-binaires-et-tomographie-du-cycle-attache | transfert démontré (négatif) | R | Table des huit masques, avec à chaque fois une paire qui sort ; deux lignes recontrôlées. |
| openai-math-022/README | borne par le second moment les survivants des deux cercles : ΣX = 29 et ΣX² = 49 donnent au moins 18 mots violés sur 20, donc au plus deux survivants, sans séparer zéro de un, ce que tranche le trio de | 2026-11-28-cercle-et-trio-de-regles | transfert démontré | R | Cauchy–Schwarz : #{X > 0} ≥ (ΣX)²/ΣX² = 841/49 ; la borne est juste mais ne décide pas. |

## Bilan

- **23 propositions du lead vérifiées** : 21 sur les quatre fiches isolées de la route, plus 2 écrites dans le blocage du 11 décembre (vers le cycle 95 et vers la famille 039). 16 telles quelles, 5 reformulées, 2 rejetées. Les 21 retenues forment le tableau A.
- **18 propositions de ma part** : 7 transferts démontrés (dont 2 négatifs), 4 analogies plausibles, 7 autres liens.
- **Fiches hors OpenAI** : aucune ne reste isolée.
- **Fiches OpenAI du lot** : 38 sur 40 restent isolées. Leurs sections de laboratoire concluent toutes à l'absence d'appui, et leurs calculs rejouent les témoins des cycles sans appliquer l'outil de la famille. Les deux reliées sont 022 (transfert démontré modeste) et 039 (analogie, via le blocage du 11 décembre). La famille 117, hors du lot, reçoit une relation reformulée.
- **Points à faire relire avant écriture** :
  - le lemme d'arrondi d'ARV, cité de mémoire dans la relation 117 ;
  - la minoration de queue binomiale dans la relation parité → O'Donnell, standard mais non redémontrée ;
  - l'origine de la racine de logarithme dans la relation hors des horaires → Majdoddin (analyse du bibliothécaire K, non relue).
