# Route « Importer une séparation algébrique » · Antériorité du cadrage C-496 : circuits fonctionnels de degré formel borné

Bibliothécaire de route, Claude Opus 5.5, 8 et 9 décembre 2026. Ce n'est pas un cycle : c'est un contrôle d'antériorité avant l'ouverture éventuelle d'un cycle sur la question « pour quelles fonctions D(n) aucun petit circuit de degré formel ≤ D(n), à constantes dans un corps fini de caractéristique fixe, ne calcule f_n sur le cube ? ». Pages HTML seulement (pages arXiv /abs/ et /html/, ECCC, DROPS, blogs), aucun PDF ouvert ni téléchargé. Requêtes web limitées à des notions mathématiques publiques.

Niveaux de lecture : `[lu]` (texte lu en HTML), `[lu par extraits]`, `[résumé seulement]` (résumé ou notice d'éditeur), `[de mémoire]` (non vérifié ce jour). Toute déduction de mon cru porte `[Inférence]`.

## Questions et réponses

**Connaît-on des bornes inférieures pour des circuits qui n'ont qu'à être justes sur 0 et 1, au-delà des circuits de petite profondeur ?** Non, pas pour des circuits généraux. Les bornes fonctionnelles publiées portent sur la profondeur 3, 4 ou une profondeur constante, souvent avec un degré individuel borné. Aucune ne porte sur des circuits de profondeur quelconque, ni avec un degré formel n + 1, 2n ou n^(1+ε).

**Le repliement par dérivées de Hasse (idée a) marche-t-il en caractéristique 2 ?** Oui, sur tous les petits cas contrôlés. Il donne les bonnes cases du motif pour tout circuit de degré ≤ n + e, et seulement jusque-là. Son coût est le nombre de motifs d'excès, C(2n + e, e), qui ne tient dans 2^(n^σ) que pour e = O(n^σ/log n).

**Au-delà de quel degré un résultat serait-il nouveau ?** Pour la littérature publique, dès D = n + 1 : aucune source ne traite les circuits fonctionnels généraux de degré borné au-dessus de n. Pour le carnet, au-delà de la fenêtre additive n + o(n^σ/log n), que la conversion (a) couvre. Au-delà, il faut un autre mécanisme, comme le rejeu au coût Õ(D) de l'idée (b).

## Ce que le carnet savait déjà

Index par le sens : `~/.cache/second-cerveau/pnp/manifeste.json` daté du 8 décembre 2026 à 17 h 56. Trois fiches sont plus récentes, toutes sur la route 3-SAT (horaires libres, horaires partiels, mesures partagées), sans rapport avec cette recherche. L'index n'a pas été reconstruit, conformément à la consigne.

**Requêtes par les mots** (`python3 -B memoire.py mots …`) :

- `"fonctionnel degré formel"` : la fiche du cycle 88 et le blocage du 6 décembre, seules à contenir les trois mots.
- `"Hasse"` : la résolution Stepanov–Bombieri et la résolution ETH par déformation et interpolation. Aucune n'emploie les dérivées de Hasse sur des circuits.
- `"functional lower bounds"` : aucune fiche ne contient les trois mots. Fiches proches : le dépôt Breuker, les familles OpenAI 135, 227, 274, 122 et 133, la clique monotone, Williams (« un algorithme donne une borne »), la parité hors de AC⁰[p], les arbres algébriques. Aucune ne traite de bornes fonctionnelles.
- `"C-496"` : la fiche du cycle 88, la famille 366, le blocage « grouper les requêtes du rejeu » (8 décembre), la famille 255.

**Requêtes par le sens** (`mots_sens.py --index ~/.cache/second-cerveau/pnp … -k 10`) :

1. « Un circuit arithmétique de degré formel un peu supérieur à n qui calcule un polynôme seulement sur le cube booléen peut-il être petit ? » : le blocage « grouper les requêtes » (rang 1), la parité hors de AC⁰[p], la fiche 12, le blocage de la partie multilinéaire, la fiche du cycle 88, la résolution VP ≠ VNP par la géométrie métrique, la famille 135, le blocage du 6 décembre, la sensibilité par le spectre, le dépôt Breuker.
2. « Comment replier les exposants d'un polynôme presque multilinéaire en caractéristique positive, dérivées de Hasse ou Frobenius » : Deligne (Weil I), Riemann par relevés thêta, ETH vue comme un permanent creux, famille 159, blocage du 6 décembre, Stepanov–Bombieri, méthode « géométrie de la complexité », ETH par interpolation, concept « transporter un résultat », famille 271. Aucune ne replie des exposants dans un circuit.
3. « Bornes inférieures fonctionnelles pour circuits arithmétiques au-delà de la profondeur quatre » : le blocage de la partie multilinéaire (rang 1, section « Conditions de réexamen »), les arbres algébriques, le blocage du 6 décembre, les seuils de la contraction pour 3-SAT, le lemme de commutation par codage, la fiche 08, le concept « borner les ressources », Williams, les familles 159 et 135.
4. « Le rejeu de VP différent de VNP peut-il facturer le degré formel au lieu de n par requête » : la fiche du cycle 88 (rang 1), le blocage « grouper les requêtes », le concept « difficulté de mesurer la complexité », le blocage du 6 décembre, « deux preuves de VP ≠ VNP par la méthode », la fiche 12, la géométrie métrique, la fiche 05, la famille 379.

**Lus en entier** : la fiche du cycle 88 (`fiches/2026-12-07-ce-que-la-branche-de-rejeu-lit-du-circuit.md`), le blocage « grouper les requêtes du rejeu » (`fiches/2026-12-08-blocage-grouper-les-requetes-du-rejeu.md`), le blocage de la partie multilinéaire (`fiches/2026-11-29-blocage-partie-multilineaire.md`), le dossier `ingredient.md` de cette route, y compris sa suite sur Hrubeš, et les deux lectures `veille-vp-vnp/lecture-openai.md` et `lecture-anthropic.md`. **Lus par extraits** : l'entrée C-496 du registre (et C-495, C-497, C-498), la section « Objection 3 » de `CYC-0088-v2.md` (l. 284–360), et dans `Paper.tex` les l. 60–80, 150–172, 276–310, 825–870 et 1066–1082.

**Ce que le carnet savait :**

1. La branche de rejeu ne lit du circuit que les cases du motif de hom_n([C]). La lecture est juste si et seulement si le défaut δ est nul, en particulier en degré formel ≤ n. Elle casse dès le degré n + 1 (C-495, C-498, niveau 3).
2. La proposition C′ (sous H1 et H2) : aucun circuit exact de taille ≤ 2^(n^σ), à constantes dans un petit corps, n'a les cases du motif justes. Elle couvre donc déjà les circuits fonctionnels de degré formel ≤ n.
3. C-496 (conjecture, niveau 1) : en caractéristique fixe, Frobenius lève l'obstacle de l'évaluateur. Il reste le coût Õ(D) par analyse, d'où la classe D ≲ n^(1+2τ/3), sous H1′. Le budget n'est qu'une estimation sur les l. 834–836 et 1072–1078.
4. Hrubeš 2016 `[lu]` : multilinéariser coûte cher si VP ≠ VNP, mais seulement vers le représentant multilinéaire complet. Ses fonctions dures ont des représentants de degré O(N) et de taille O(N). Sa réduction perd un carré et ne mord pas à l'échelle 2^(n^σ).
5. Bornes fonctionnelles connues seulement en profondeur 3 et 4 (Forbes, Kumar et Saptharishi 2016, Chillara 2021), d'après les fiches. Hakoniemi 2024 figurait au carnet en `[résumé seulement]`, rangé du côté de la complexité des preuves.
6. Williams 2016b : l'évaluation groupée connue la plus générale facture le degré par point.

**Ce qu'il ignorait** :

- la borne fonctionnelle de Hakoniemi 2024 contre la profondeur constante, avec un degré individuel O(log log n) ;
- le lien de Kumar 2015 entre profondeur 4 fonctionnelle et profondeur 5 ;
- la set-multilinéarisation sur tout corps de Forbes 2024 ;
- les reports de novembre et décembre 2026 qui suivent le texte d'OpenAI (Raz 2026) ;
- le coût exact du repliement (a) et son contrôle en caractéristique 2.

## Q1 · Bornes fonctionnelles au-delà de la profondeur 4, ou à degré formel borné

### Ce que dit le point de départ

**Forbes, Kumar et Saptharishi 2016** (arXiv:1605.04207) `[lu par extraits]` (page /abs/ lue, version HTML lue par extraits via un résumé de lecture) :

- Définition : C calcule P fonctionnellement si C(x) = P(x) pour tout x ∈ {0,1}ⁿ.
- Théorème 1.6 : un circuit ΣΠΣ de degré formel d, fonctionnellement égal à une cible explicite P_d, a une taille exp(Ω(d log n)).
- Théorème 1.7 : un circuit de profondeur 4 de degré formel d **et** de degré individuel O(1) a une taille exp(Ω(√d log n)).
- La mesure employée, la « dimension d'évaluation décalée », est invariante par égalité fonctionnelle (lemme 4.3).
- Remarque 1.5 : deux polynômes **multilinéaires** égaux sur le cube sont égaux. Le texte ne contient aucun lemme du type « degré ≤ n ⇒ partie multilinéaire lisible ». Je n'y ai trouvé aucune mention de circuits de profondeur quelconque à degré formel borné.
- Section 1.2.1 : les dérivées partielles échouent fonctionnellement, car (Σ xᵢ)ⁿ a un espace de dérivées de dimension ≤ n, alors que sa réduction modulo xᵢ² − xᵢ en a une de dimension ≥ 2ⁿ.
- Lien booléen : une borne fonctionnelle exp(ω(polylog)) pour le permanent contre une profondeur 4 particulière séparerait #P de ACC⁰.
- Problèmes ouverts (section 8) : sommes de puissances, et bornes en moyenne, où les auteurs rencontrent un obstacle « de type rigidité ».

### Ceux qui le citent ou le prolongent

- **Chillara 2021** (ECCC TR21-105 ; page arXiv /abs/ lue, numéro 2107.09703, absent de sa notice) `[résumé seulement]`. Un circuit Σ∧ΣΠ de degré individuel O(d/k²) qui calcule fonctionnellement IMM_(n,d) a une taille n^(Ω(k)), pour ω(log² n) ≤ d ≤ n^0,01. Le résumé rappelle que Forbes, Kumar et Saptharishi 2016 bornent la profondeur 4 de degré formel borné et de degré individuel O(1).
- **Kumar 2015** (Kumar et Saptharishi, arXiv:1507.00177) `[résumé seulement]`. Ce texte donne une borne exp(Ω_q(√d)) pour les circuits homogènes de profondeur 5 sur tout petit corps F_q. Il traite les dérivées décalées comme des fonctions F_qⁿ → F_q. Selon le résumé de Forbes, Kumar et Saptharishi 2016, des bornes fonctionnelles fortes **en moyenne** pour la profondeur 4 homogène, sur un corps de taille constante, donneraient des bornes en profondeur 5 homogène.
- **Govindasamy 2022** (Govindasamy, Hakoniemi et Tzameret, arXiv:2205.07175) `[résumé seulement]`. Le texte transporte les bornes de Limaye 2021 dans le cadre fonctionnel de Forbes, Shpilka, Tzameret et Wigderson (Forbes 2016). Le polynôme multilinéaire qui vaut 1/f sur le cube, et sa projection set-multilinéaire, sont durs pour la profondeur constante. Il s'agit de caractéristique 0. Comme la cible est multilinéaire, la borne est en fait syntaxique pour cette cible `[Inférence]`.
- **Hakoniemi 2024** (Hakoniemi, Limaye et Tzameret, arXiv:2412.20114, STOC 2024) `[lu par extraits]` (HTML, introduction et § 6–7 par résumé de lecture) :
  - **Théorème 44** : tout circuit de profondeur multiplicative ≤ Δ qui calcule un polynôme de **degré individuel ≤ δ** égal, sur le cube, à 1/(Σ z_(ijkℓ) x_i x_j x_k x_ℓ − β) a une taille n^(Ω((log n)^(2^(1−2Δ))/(δ²Δ))).
  - Ce théorème vaut en caractéristique 0 ou grande. La version longue le porte jusqu'à δ = O(log log n).
  - C'est, à ma connaissance, la seule borne **fonctionnelle** publiée au-delà de la profondeur 4 (profondeur constante). Le degré individuel y est borné, pas le degré formel.
  - **Théorème 65 (barrière)** : la méthode fonctionnelle ne donne aucune borne pour des instances booléennes contre des systèmes de preuve assez forts (AC⁰[p]-Frege, TC⁰-Frege).
- **Grigoriev 1998** (Grigoriev et Karpinski, STOC 1998 ; page de rapport de Bonn lue) `[résumé seulement]` et **Grigoriev 2000** (Grigoriev et Razborov) `[de mémoire]`, confirmé par des citations secondaires. Ils prouvent des bornes exponentielles en profondeur 3 sur un corps fini fixe. Grigoriev 2000 les énonce dans l'**algèbre des fonctions** F_qⁿ → F_q. Sur F₂, ce sont des bornes fonctionnelles sur le cube, pour la profondeur 3 seulement. Ce sont les ancêtres du cadre fonctionnel.
- **Modèles multilinéaires.** Pour un circuit syntaxiquement multilinéaire, calcul fonctionnel et calcul syntaxique d'une cible multilinéaire coïncident (remarque 1.5 citée plus haut). Les bornes connues sont superpolynomiales seulement en profondeur constante (Raz 2009, Raz et Yehudayoff, `[de mémoire]`). En profondeur quelconque, elles sont presque quadratiques : Raz 2008 (Raz, Shpilka et Yehudayoff, `[de mémoire]`) puis Ω(n²/log² n) par Alon 2017 (Alon, Kumar et Volk, arXiv:1708.02037, `[résumé seulement]`). C'est le seul cadre « degré individuel 1 » où l'on ait des bornes fonctionnelles en profondeur quelconque, et elles ne sont pas superpolynomiales.
- **Fu 2026b** (Bin Fu et Yunhui Fu, arXiv:2611.02385, 2 novembre 2026) `[résumé seulement]`. Le texte donne une borne exponentielle, en nombre d'occurrences de variables, pour des **produits de polynômes cubiques** sur un corps premier qui représentent exactement un prédicat modulaire signé sur le cube {−1, 1}ⁿ. C'est un modèle fonctionnel très restreint, sans lien avec le degré formel.
- **Kalai 2026** (Kalai, Kumar et Volk, ECCC TR26-326) `[résumé seulement]`. Le texte établit la « Möbius-pseudo-aléatoirité » pour les circuits à peu de multiplications, à petit espace de dérivées, et pour le déterminant et le permanent. Il la conjecture pour tous les circuits de taille polynomiale. Ce n'est pas une borne fonctionnelle générale.

### Verdict de Q1

**Non trouvé** : aucune borne inférieure fonctionnelle superpolynomiale pour des circuits arithmétiques de profondeur quelconque, ni avec un degré formel ≤ n + 1, ni ≤ n·polylog n, ni ≤ n^(1+ε). Aucune, à plus forte raison, ne porte sur des circuits sur F₂.

Au-delà de la profondeur 4, la seule borne fonctionnelle publiée trouvée est celle de Hakoniemi 2024 : profondeur constante, degré individuel O(log log n), caractéristique 0 ou grande. Elle remplit **en partie** la première condition de réexamen du blocage de la partie multilinéaire (« une classe au-delà de la profondeur 4 »). Elle y ajoute toutefois une restriction de degré individuel, et une caractéristique qui exclut F₂.

`[Inférence]` Sur F₂ et en degré polynomial, un circuit fonctionnel de degré formel ≤ D se rééquilibre en profondeur O(log s·log D) (Valiant 1983, `[de mémoire]`). La classe visée est donc un fragment à degré linéaire des circuits de type ⊕SAC¹. Aucune borne inférieure n'a été trouvée contre ce fragment pour une fonction explicite.

## Q2 · Multilinéariser ou replier un polynôme de degré n + e

- **Multilinéarisation générale.**
  - Hrubeš 2016 `[lu]` (dossier `ingredient.md`) : si VP ≠ VNP, passer au représentant multilinéaire coûte une taille superpolynomiale. Le contre-exemple a un représentant de degré O(N). Son lemme 5 (Σ_v f(v)x^v en taille O(s·n²)) **exige** que f soit multilinéaire.
  - Forbes 2016 (Forbes, Shpilka, Tzameret et Wigderson) `[de mémoire]`, page de *Theory of Computing* lue en résumé : la multilinéarisation reste bon marché pour des classes particulières (polynômes creux, programmes de branchement lus une fois). La page lue ne le confirme pas.
  - Aucune source trouvée ne chiffre le coût de la multilinéarisation en fonction de l'**excès** e = degré − n. Aucune n'en traite la restriction aux cases d'un motif.
- **Dérivées de Hasse.** Elles sont définies sur tout anneau : D^(k)_Z f est le coefficient de t^k dans f(Z + t). Bhargava 2023 (arXiv, HTML lu par extraits, § 4.5) le rappelle en petite caractéristique. Sa page coupe avant l'énoncé du lemme 4.7 sur leur coût. `[Inférence]` Pour un circuit de taille s, D^(k)_Z s'obtient en taille O(s·k²) : on substitue Z ↦ Z + t, on homogénéise en t (Strassen 1973 ; Bürgisser 2024, proposition 2.2, lue au carnet), on garde la composante t^k, puis t := 1. Il n'y a aucune division, et l'opération vaut en caractéristique 2.
- **Set-multilinéarisation à faible degré.**
  - Raz 2013 `[résumé seulement]` : une formule de taille s qui calcule un polynôme set-multilinéaire de degré r devient set-multilinéaire avec une perte exponentielle en r. L'opération n'est intéressante que pour r ≤ log n/log log n.
  - Limaye 2021 `[résumé seulement]` (page ECCC TR21-081, révision du 6 juillet 2021) : la conversion d'un circuit de profondeur constante en circuit set-multilinéaire coûte une exponentielle en d et un polynôme en s. L'homogénéisation à profondeur constante demande la caractéristique 0. La borne set-multilinéaire vaut sur tout corps pour d = o(log n). La forme s·d^(O(d)) vient de sources secondaires.
  - Forbes 2024 (CCC 2024, doi:10.4230/LIPIcs.CCC.2024.31) `[résumé seulement]` remplace l'étape de set-multilinéarisation par une version valable **sur tout corps**, fondée sur l'identité de Binet–Minc. Il en tire les bornes de Limaye 2021 en toute caractéristique.
- **Ce que la set-multilinéarisation dit d'un circuit dont seul le motif compte.** `[Inférence]` Ces procédés construisent, à partir d'une formule homogène, un circuit qui calcule la **projection set-multilinéaire** de sa sortie. C'est exactement la lecture « au motif » du cycle 88, et donc l'objet de Q4 (C-497). Mais leur coût est exponentiel en le nombre de blocs. Ici, il y a n blocs, ce qui donne n^(O(n)), et c'est inutilisable. Le rejeu n'a d'ailleurs pas besoin de set-multilinéariser : il lit déjà les cases du motif de hom_n. Ces travaux ne disent rien d'un circuit **non** homogène de degré n + e, dont les cases du motif de hom_n sont fausses.

## Q3 · Suites publiques du texte d'OpenAI depuis novembre 2026

- **Dépôt openai/math** `[lu]` (page HTML des commits) : un seul commit VP ≠ VNP, le 24 novembre 2026 (« Add VP != VNP manuscript and Lean »). Les commits suivants (25 novembre, 5 décembre) portent sur d'autres manuscrits. Aucune révision, aucun erratum, aucune extension au cas fonctionnel n'est visible.
- **Raz 2026** (ECCC TR26-359, 3 décembre 2026) `[résumé seulement]` : c'est la seule suite technique trouvée. Le texte reprend des « techniques du travail récent d'OpenAI » pour prouver des bornes 2^(Ω(n)) contre les circuits **non commutatifs**, sur tout corps, pour un polynôme explicite de degré n, le déterminant et le permanent. Par une réduction antérieure, la borne s'étend au calcul **fonctionnel sur des anneaux non commutatifs libres**. Le résumé ne mentionne ni le cube booléen ni les formats non homogènes.
- **Chukhin 2026** (ECCC TR26-313) `[résumé seulement]` : il relie, sans condition, une borne booléenne (NE ⊄ SIZE(2ⁿ/2n)) à une séparation algébrique (VP⁰_ℤ ≠ VNP⁰_ℤ), par des tests d'identité. Il ne cite pas les preuves de novembre 2026 et ne traite pas du calcul fonctionnel.
- **Kalai 2026** (ECCC TR26-326, voir Q1) et le billet de Gil Kalai du 24 novembre 2026 (gilkalai.wordpress.com) `[lu]` : aucun point technique sur le cube, la multilinéarisation ou le degré.
- **Liste ECCC de novembre et décembre 2026** `[lu par extraits]` (environ 65 rapports listés) : aucun rapport ne porte sur le calcul fonctionnel sur le cube. Les recherches web et les agrégateurs de presse ne signalent aucune critique publique du passage au booléen au-delà de la phrase d'OpenAI elle-même (« Nor is this a separation for decision problems in the Boolean model »). Ils ne signalent pas davantage d'extension vers les formats non homogènes.

**Verdict de Q3** : une seule suite publique (Raz 2026, non commutatif). Aucune ne vise le cas fonctionnel ou booléen.

## Q4 · Le théorème connu le plus général dont on pourrait déduire la cible

### Côté conversion : OpenAI 2026 (théorème d'étirement) avec la proposition C′

- **Source.** OpenAI 2026, théorème d'étirement (l. 282–286) `[lu]` : sous une hypothèse de raccourcissement strict, le coût de bord pour f_n dépasse 2^(n^σ). La proposition C′ du cycle 88 (niveau 3 comme implication, sous H1 et H2) en tire qu'aucun circuit exact de taille ≤ 2^(n^σ) n'a les cases du motif justes.
- **Hypothèses et traduction.** Circuit de taille M ≤ 2^(n^σ), constantes dans un petit corps, et cases du motif de hom_n justes. Un circuit fonctionnel de degré ≤ n les a justes (δ = 0).
- **Déduction.** Avec la conversion (a), contrôlée plus bas : un circuit fonctionnel de taille s et de degré ≤ n + e donne un circuit de taille s·C(2n + e, e)·O((e + 1)²·n²) dont les cases du motif sont justes. Donc aucun circuit fonctionnel de degré ≤ n + e n'a une taille ≤ 2^(n^σ)/(C(2n + e, e)·poly(n)). C'est non trivial tant que log C(2n + e, e) ≈ e·log(n/e) + O(e) reste o(n^σ). Pour e ≤ n^σ, cela donne e = o(n^σ/log n) `[Inférence, contrôlée sur petits cas]`.
- **Pour D = 2n** (e = n), le coût vaut C(3n, n) ≈ 2^(2,75·n) ≫ 2^(n^σ). La déduction échoue.
- **Première étape qui resterait à prouver** : une conversion vers des cases du motif justes de coût 2^(o(n^σ)) pour e ≫ n^σ/log n. `[Inférence]` Aucune conversion générique ne semble pouvoir l'offrir. Les sommes de Möbius coûtent 2ⁿ. Une version « paramétrée » en e, de coût e^(O(e))·poly(n), ne gagnerait qu'un facteur constant sur la fenêtre (e = O(n^σ/log n^σ)). Enfin, Hrubeš 2016 montre qu'en degré O(N), la multilinéarisation complète est VNP-difficile, à une échelle qui ne mord pas sur 2^(n^σ).

### Côté rejeu : Williams 2016b, comme gabarit de l'idée (b)

- **Source.** Williams 2016b, théorèmes 1.1 et 3.1 (arXiv:1601.04743, déjà `[lu par extraits]` dans `ingredient.md`). Pour un circuit arithmétique de taille s et de **degré d**, K évaluations se certifient en Õ(K·max(d, n) + s). C'est la forme connue la plus générale de « payer le degré par requête ».
- **Traduction.** d = D, le degré formel du circuit fonctionnel ; K = r, le nombre de requêtes d'une équipe ; s = M. La contrepartie dans le rejeu est un arbre d'analyse ordonné à au plus D feuilles. On n'y vérifierait plus que les feuilles reproduisent un Z-monôme donné. On vérifierait que leur **support** est l'ensemble S du motif : chaque variable de S apparaît au moins une fois, aucune autre n'apparaît. Le compte des arbres acceptés vaut alors Σ_(supp m = S) [m]C, c'est-à-dire c_x par le lemme B. Le défaut δ disparaît, et le coût par arbre devient Õ(D) `[Inférence]`.
- **Ce qui manque.** Le protocole de Williams 2016b est de type Merlin–Arthur, non exact (voir `ingredient.md`). Il ne fournit que l'économie. La première étape à prouver est H1′ : le lemme 3.2 (rejeu) pour le format universel à palette de degrés ≤ D (l. 288–297 adaptées), avec validation du support.
  - Le budget de la l. 1074, O(2^(−T))·Õ(rD) + O(V₀) = o(X₀) avec X₀ = r·n^(1−τ/3) et 2^T ≤ n^(10^(−7)), donne D ≲ n^(1+2τ/3) à des facteurs polylogarithmiques près, comme l'avait estimé la direction.
  - Je n'ai pas vérifié les autres contraintes : la compilation avec B = n^0,2 et t = Õ(rn^0,8) (l. 868), et le nombre de ports par processeur. `[Inférence]` V₀ deviendrait de l'ordre de Õ(rD·n^(−0,2)), ce qui reste o(X₀) pour D ≤ n^(1,2 − τ/3). Ce n'est donc pas la contrainte qui lie.

### Conclusion de Q4

Aucun théorème publié ne donne la cible, même pour D = n + 1. La chaîne la plus générale disponible est « théorème d'étirement + C′ (carnet, niveau 3 comme implication) + conversion (a) ». Elle couvre D ≤ n + o(n^σ/log n). Pour D = 2n, aucun antécédent ne convient.

Sources consultées pour ce constat :
- Forbes, Kumar et Saptharishi 2016, Chillara 2021, Kumar 2015, Govindasamy 2022, Hakoniemi 2024, Grigoriev 1998, Grigoriev 2000 ;
- Raz 2009, Raz 2008, Alon 2017, Fu 2026b, Kalai 2026, Raz 2026, Chukhin 2026 ;
- Raz 2013, Limaye 2021, Forbes 2024, Hrubeš 2016, Williams 2016b, Bürgisser 2024 ;
- le dépôt openai/math et la liste ECCC de 2026.

## Contrôle de l'idée (a) en caractéristique 2

### L'énoncé contrôlé `[Inférence]`

Soient C un circuit sur 2n variables, à constantes dans F_p, dont le polynôme a un degré ≤ n + e, et κ ∈ ℕ^(2n) un « motif d'excès » avec |κ| ≤ e. On pose O_κ = Π_(j ∈ supp κ) Z_j·D^(1+κ_j)_(Z_j), et C′ = Σ_(|κ| ≤ e) hom_n(O_κ C).

**Énoncé.** Les cases multilinéaires de degré n de C′, et en particulier les cases du motif, sont celles du représentant multilinéaire de C. Donc, si C ≡ f_n modulo (Z² − Z), C′ a les cases du motif justes.

**Preuve courte.** On a Z·D^(1+k) Z^m = C(m, 1+k)·Z^(m−k) pour m ≥ 1 + k, et 0 sinon. L'exposant d'arrivée vaut 1 seulement si m = 1 + k, avec le coefficient C(1+k, 1+k) = 1, et ce en toute caractéristique. Un monôme multilinéaire m_S de degré n dans hom_n(O_κ C) provient donc du seul monôme m_S·Z^κ de C, avec supp κ ⊆ S. En sommant sur κ, on obtient Σ_(supp m = S, deg m ≤ n+e) [m]C. C'est la case de m_S dans le représentant multilinéaire (lemme B du cycle 88), puisque deg C ≤ n + e.

Les autres monômes produits ne sont pas multilinéaires. Leurs coefficients binomiaux, parfois nuls modulo 2 (C(4, 2) = 6), sont sans effet sur les cases lues.

**Coût.** Il y a C(2n + e, e) motifs κ. Chacun coûte O(s·Π(2 + κ_j)²) pour les dérivées et O(·n²) pour hom_n. Le total vaut s·C(2n + e, e)·poly(n, e) = s·2^(O(e·log n)), conforme à l'annonce de la direction. Les seules constantes introduites sont 0 et 1, et le corps des constantes ne change pas.

### Ce que j'ai vérifié, exactement

Script de mon cru : `/tmp/session`, lancé avec `python3 -I` en 31,8 s mesurées. Il implémente au niveau des **portes** :
- la substitution Z_j ↦ Z_j + t ;
- l'homogénéisation de Strassen en t, puis la composante t^(1+κ_j) et t := 1 ;
- le produit par Z_j, puis l'homogénéisation totale et la composante n.

Il évalue ensuite symboliquement le circuit obtenu sur F_p et compare avec la réduction modulo Z² − Z du polynôme de C. Résultats :

| Contrôle | Corps | Résultat |
|---|---|---|
| Identité Z·D^(1+k) Z^m = C(m, 1+k)·Z^(m−k) mod p, pour k ≤ 4 et m ≤ 8 | F₂, F₃, F₅ | 135 cas, 0 écart |
| Circuits fonctionnels C = F + Σ (Z_j² − Z_j)·Q_j, F set-multilinéaire de degré n, deg C ≤ n + e, n ∈ {2, 3}, e ∈ {1, 2} | F₂ | 170 circuits ; motif juste 170/170 ; toutes les cases multilinéaires de degré n justes 170/170 |
| même chose | F₃ | 170 circuits ; 170/170 et 170/170 |
| Circuits aléatoires quelconques de degré ≤ n + e (mêmes n, e) | F₂, F₃ | 110 + 110 circuits ; toutes les cases multilinéaires de degré n justes |
| Témoin du cycle 88 (porte Z_(1,0) → Z_(1,0)², n = 3) | F₂, F₃ | 4 = 2^(n−1) cases du motif fausses dans hom_n(C) ; toutes justes après repliement avec e = 1 |
| Au-delà de la fenêtre : degré exactement n + e + 1, traité avec e = 1, n = 2 | F₂ | motif faux dans 37 cas sur 57 |
| même chose | F₃ | motif faux dans 33 cas sur 62 |
| Nombre de motifs κ | — | égal à C(2n + e, e) dans tous les cas (5, 15, 7, 28) |
| Taille C′/C (médiane) | — | 101 (n = 2, e = 1), 1 174 (n = 2, e = 2), 257 (n = 3, e = 1), 4 590 (n = 3, e = 2) |

**Limites du contrôle.**
- Petits n seulement (n ≤ 3, soit 6 variables), et e ≤ 2.
- Les instances fonctionnelles sont construites (F + corrections dans l'idéal), et non tirées parmi tous les circuits fonctionnels.
- La borne de taille n'est mesurée que sur ces cas. L'asymptotique s·2^(O(e log n)) est une `[Inférence]` tirée du nombre de motifs et du coût de Strassen.
- Je n'ai pas contrôlé le passage aux circuits **de bord** (ε → 0). `[Inférence]` La conversion est faite d'opérations de circuit sur un anneau quelconque, donc elle commute avec la spécialisation ε := 0.

**Conclusion du contrôle** : l'idée (a) est correcte en caractéristique 2 (et 3) sur tous les cas contrôlés. Elle est exacte jusqu'au degré n + e et fausse dès n + e + 1, comme prévu.

## Verdict

1. **Q1** : aucune borne fonctionnelle connue pour des circuits généraux, à aucun degré formel au-dessus de n. Au-delà de la profondeur 4, seule Hakoniemi 2024 (profondeur constante, degré individuel O(log log n), caractéristique 0 ou grande). Rien sur F₂ au-delà de la profondeur 3 (Grigoriev 2000).
2. **Q2** : aucun coût publié pour replier un excès e. La set-multilinéarisation connue coûte une exponentielle du nombre de blocs (n ici), même sur tout corps (Forbes 2024). Le repliement (a) coûte C(2n + e, e)·poly, et c'est une construction du carnet, pas de la littérature.
3. **Q3** : une seule suite publique, Raz 2026 (non commutatif). Aucune ne vise le cas fonctionnel, booléen ou non homogène. Aucune révision du texte d'OpenAI depuis le 24 novembre.
4. **Q4** : pas d'antécédent. La meilleure chaîne disponible (étirement + C′ + conversion a) couvre D ≤ n + o(n^σ/log n). D = 2n n'a aucun antécédent.
5. **Fenêtre de nouveauté.**
   - Face à la littérature, tout résultat pour D ≥ n + 1 serait nouveau.
   - Face au carnet augmenté de (a), un résultat est nouveau au-delà de D = n + Θ(n^σ/log n).
   - La cible (b), D ≲ n^(1+2τ/3), irait bien au-delà. Elle demande H1′, avec la validation du support des feuilles.
6. **Recommandation** `[Inférence]`.
   - Si un cycle s'ouvre, (a) peut se démontrer au niveau 3 en entrée, par un lemme court, une expérience et du Lean sur petits cas. Elle fixe la base additive.
   - Le cœur du cycle serait H1′ : refaire le rejeu avec des arbres d'au plus D feuilles validés par leur support, et vérifier toutes les contraintes de budget, pas seulement celle de la l. 1074.
   - Signaler au blocage de la partie multilinéaire que Hakoniemi 2024 remplit en partie sa première condition de réexamen.

## Bibliographie de ce dossier

Les travaux déjà au registre maître gardent leur notice. Les travaux nouveaux sont dans `memoire/bibliographie-a-integrer/2026-12-08-route-algebrique-cadrage-c496.csv`.

| Clé | Lecture ce jour | Au registre maître |
|---|---|---|
| OpenAI 2026 | [lu par extraits] l. 60–80, 150–172, 276–310, 825–870, 1066–1082 | oui |
| Forbes, Kumar et Saptharishi 2016 | [lu par extraits] | oui (clé « Forbes 2016 » partagée avec Forbes, Shpilka, Tzameret et Wigderson) |
| Forbes 2016 (Forbes, Shpilka, Tzameret et Wigderson) | [résumé seulement] | oui |
| Chillara 2021 | [résumé seulement] | oui, sans identifiant arXiv |
| Hakoniemi 2024 | [lu par extraits] | oui |
| Grigoriev 1998 (Grigoriev et Karpinski) | [résumé seulement] | oui (clé partagée avec un autre travail de Grigoriev) |
| Grigoriev 2000 | [de mémoire] | oui |
| Raz 2009, Raz 2008 | [de mémoire] | oui |
| Raz 2013, Limaye 2021 | [résumé seulement] | oui |
| Hrubeš 2016 | [lu] (dossier précédent) | oui |
| Williams 2016b | [lu par extraits] (dossier précédent) | oui |
| Bürgisser 2024 | [lu] (dossier précédent) | oui |
| Bhargava 2023 | [lu par extraits] | oui |
| Strassen 1973, Valiant 1983 | [de mémoire] | oui |
| Chukhin 2026 | [résumé seulement] | oui |
| Kumar 2015 | [résumé seulement] | non : notice ajoutée |
| Govindasamy 2022 | [résumé seulement] | non : notice ajoutée |
| Alon 2017 | [résumé seulement] | non : notice ajoutée |
| Forbes 2024 | [résumé seulement] | non : notice ajoutée |
| Raz 2026 | [résumé seulement] | non : notice ajoutée |
| Kalai 2026 | [résumé seulement] | non : notice ajoutée |
| Fu 2026b (Bin Fu et Yunhui Fu) | [résumé seulement] | non : notice ajoutée (clé déjà prise par un autre travail) |
