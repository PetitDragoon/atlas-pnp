# Barrières retournées · Quelles hypothèses des quatre barrières laissent une porte, et qui l'a déjà franchie ?

Statut — Dossier de littérature du 3 décembre 2026, rôle de bibliothécaire, volet « barrières retournées » de Mission Floki. Sources lues par extraction de texte des copies en ligne (aucun fichier versé au projet) ; chaque source porte son statut dans la section « Sources ».
Relevé — 2026-12-03
Mots-clés — relativisation, preuves naturelles, algébrisation, relativisation affine, barrière de localité, magnification, hypothèses d'une barrière, monde témoin, oracle, prolongement de bas degré, largeur, constructivité, portes-oracles de faible arité, filtre avant cycle, transformation
Concepts — barriere, oracles, transfert, meta, borne

## Questions et réponses

**Une barrière de complexité interdit-elle une technique, ou seulement une forme de preuve ?** Seulement une forme. Chacune est un théorème à hypothèses : la preuve doit garder son sens quand on ajoute un oracle (relativisation), quand on remplace l'oracle par un polynôme de bas degré (algébrisation), quand on la lit comme une propriété facile à tester et vraie pour beaucoup de fonctions (preuves naturelles), ou quand on ajoute au circuit de petites portes-oracles (localité). Une preuve qui viole une de ces hypothèses sort de la barrière correspondante, et seulement de celle-là.

**Quels résultats connus franchissent plusieurs barrières à la fois ?** Les bornes MA_EXP ⊄ P/poly et leurs voisines franchissent la relativisation et les preuves naturelles, mais algébrisent. La borne NEXP ⊄ ACC⁰ de Williams est la seule borne de circuits que les sources lues donnent comme échappant aux trois : relativisation et algébrisation affirmées par l'auteur (l'oracle algébrique est une communication personnelle non publiée), preuves naturelles discutées. La magnification sort des preuves naturelles mais bute sur la localité, démontrée pour les techniques combinatoires connues.

**Quelles questions poser à une transformation avant d'ouvrir un cycle ?** Quatre : quelle étape casse si l'on ajoute un oracle ; quelle étape casse si l'on remplace l'objet algébrique par un prolongement de bas degré quelconque ; la propriété de difficulté visée est-elle à la fois facile à tester et fréquente ; la borne visée survit-elle à quelques portes-oracles locales. Chaque réponse nomme l'étape et sa source, ou déclare « inconnu ».

## En mots simples

Une barrière dit : « si ta preuve marche encore dans tel monde imaginaire, elle ne peut pas trancher la question, car dans ce monde la réponse est fausse ». Chaque monde imaginaire est fabriqué en changeant une seule chose : on donne aux machines une boîte magique, ou une boîte magique qui sait aussi calculer des polynômes, ou on remplace « difficile » par « ressemble au hasard », ou on autorise de petites boîtes qui lisent peu de fils. Pour sortir d'une barrière, il faut donc une étape qui casse dans le monde imaginaire correspondant. Ce dossier dresse, pour chaque barrière, la liste des choses qu'on a changées, et les preuves connues qui ont profité de chacune.

## Méthode et lecture des sources

Les quatre barrières ont été relues dans leurs énoncés publiés ou dans leurs présentations de première main quand le texte d'origine n'était pas accessible. Les PDF lus en ligne n'étant pas rendus par l'outil de lecture, leur texte a été extrait de la copie de session gardée par cet outil, dans le dossier temporaire de la session, sans rien verser au projet. La bibliothèque locale n'a pas pu être lue (aucun outil de rendu PDF disponible) ; le chapitre 22 du brouillon public d'Arora et Barak (janvier 2007) a servi à sa place. Baker, Gill et Solovay 1975 et Razborov et Rudich 1997 n'ont pas été lus dans leur texte : leur énoncé est pris chez Fortnow 1994, Aaronson et Wigderson 2009, Arora et Barak (brouillon) et Wigderson 2019, et marqué `[résumé seulement]`. Les citations sont courtes et en anglais d'origine ; le reste est paraphrasé. Les inférences sont marquées `[Inférence]`.

## 1. Relativisation

### Énoncé

Baker, Gill et Solovay 1975 construisent un oracle A avec Pᴬ = NPᴬ et un oracle B avec Pᴮ ≠ NPᴮ ; ils notent que les techniques connues à l'époque relativisent et concluent qu'elles ne trancheront pas P contre NP (Fortnow 1994, § 3.1 `[lu]` ; [fiche 02](../../fiches/02-relativisation.md)). Fortnow formule la règle générale : si un énoncé S échoue relativement à un oracle, toute preuve de S doit cesser de valoir relativement à cet oracle ; si S tient aussi relativement à un autre oracle, aucune technique relativisante ne tranche S (§ 3.1).

### Hypothèses, une par une

- **R1 · Un mécanisme d'accès à l'oracle est fixé.** Fortnow souligne qu'on ne relativise pas une classe mais une énumération de machines munie d'un mécanisme d'accès ; la bande de requête usuelle peut « handicaper » les machines (§ 2, § 4, § 5.2). Aaronson et Wigderson distinguent Cᴬ (requêtes de toute longueur) et Cᴬ[poly] (requêtes de longueur polynomiale), et notent que chaque convention rend certains résultats non relativisants pour de mauvaises raisons (§ 2, définition 2.1 `[lu]`).
- **R2 · La preuve n'utilise les machines que par simulation.** Une preuve relativise si elle reste valable quand toutes les machines, simulées et simulantes, reçoivent le même oracle arbitraire ; c'est le cas d'une machine universelle qui diagonalise (Wigderson 2019, § 5.1, p. 48 `[lu]`). Autrement dit, la preuve ne lit jamais la description d'un calcul, seulement son comportement d'entrée-sortie.
- **R3 · Le même oracle des deux côtés.** Les deux classes comparées reçoivent le même ensemble. C'est cette symétrie que l'algébrisation rompt (section 3).
- **R4 · Lecture axiomatique.** Arora, Impagliazzo et Vazirani donnent une liste d'axiomes inspirés d'une caractérisation de P sans machines, et montrent qu'un énoncé de complexité vaut relativement à tout oracle si et seulement s'il découle de ces axiomes (résumé du manuscrit `[lu]`). Une preuve relativisante est alors une preuve qui n'emploie que ces axiomes.

### Mondes témoins

- Pour Pᴬ = NPᴬ, Aaronson et Wigderson prennent A complet pour PSPACE (preuve du théorème 5.1, rappelée au § 10.1 `[lu]`).
- Pour Pᴮ ≠ NPᴮ, un oracle construit par diagonalisation contre chaque machine polynomiale (Baker, Gill et Solovay `[résumé seulement]`, via Wigderson § 5.1).

### Ce qui la franchit, et par quelle hypothèse

| Résultat | Hypothèse violée | Comment | Source |
|---|---|---|---|
| IP = PSPACE (Lund, Fortnow, Karloff et Nisan 1992 ; Shamir 1992) | R2 | La formule n'est plus une boîte noire : ses portes deviennent des opérations d'un corps fini. Fortnow et Sipser 1988 donnent un oracle où coNP n'a pas de preuve interactive. | Fortnow 1994, § 1 `[lu]` ; Aaronson et Wigderson § 1.1 `[lu]` |
| MIP = NEXP, théorème PCP | R2 | Même arithmétisation ; Fortnow montre que le PCP ne relativise pas « en un sens fort », même avec un vérifieur polynomial et nᵏ requêtes (théorème 5.2). | Fortnow 1994, § 5.1 `[lu]` |
| MA_EXP ⊄ P/poly (Buhrman, Fortnow et Thierauf 1998) ; PP ⊄ SIZE(nᵏ) (Vinodchandran 2004) ; PromiseMA ⊄ SIZE(nᵏ) (Santhanam 2007) | R2 | Arithmétisation combinée à la diagonalisation ; oracles où ces bornes échouent (Buhrman et al. ; Aaronson 2006 pour PP). | Aaronson et Wigderson § 1.1 `[lu]` |
| Vérification locale (Arora, Impagliazzo et Vazirani 1992) | R1 | Non relativisante avec la bande de requête ; relativisante avec un accès par pointeurs vers la preuve, NPᴬ = PFCHKᴬ(log n) pour tout A. | Fortnow 1994, théorème 5.5 `[lu]` ; [fiche de méthode](../../fiches/2026-12-01-methode-verification-locale.md) |
| NEXP ⊄ ACC⁰ (Williams 2014) | R2 | L'algorithme SAT exploite des propriétés non relativisantes des circuits ACC ; il existe A avec NEXPᴬ ⊆ ACCᴬ. | Williams 2014, § 1, p. 39:7–39:8 `[lu]` |
| TIME(n) ≠ NTIME(n) (Paul, Pippenger, Szemerédi et Trotter 1983) ; TIME(f) ≠ SPACE(f) (Hopcroft, Paul et Valiant 1977) | R1, discuté | Cités par Hartmanis et coauteurs 1992 comme non relativisants ; leur statut dépend du mécanisme d'accès. | Aaronson et Wigderson § 9 `[lu]` ; Hartmanis 1992 `[résumé seulement]` |

À l'inverse, des résultats récents et forts relativisent encore. Chen, Hirahara et Ren montrent qu'un langage de symétrique exponentiel avec un bit de conseil exige des circuits de taille 2ⁿ/n, et leur résumé déclare : « Our proofs relativize » (Chen 2024, résumé `[lu]`). `[Inférence]` La relativisation n'empêche donc pas de nouvelles bornes de circuits pour des classes assez hautes ; elle empêche seulement les énoncés faux dans un monde à oracle.

### Ce qu'une technique qui la franchit doit utiliser

Une propriété du calcul réel invisible à travers un oracle arbitraire. Les sources en nomment trois : la description explicite d'une formule ou d'un circuit, qu'on peut arithmétiser (Aaronson et Wigderson § 1.1) ; la vérification locale d'un tableau d'exécution (Arora, Impagliazzo et Vazirani, discuté par Fortnow) ; la structure d'une classe de circuits qu'un algorithme SAT exploite (Williams 2014, p. 39:8). Fortnow, lui, attribue la non-relativisation des preuves interactives à des propriétés algébriques, et montre que IP = PSPACE tient relativement à l'extension algébrique de tout langage (théorème 5.6, corollaire 5.7 `[lu]`).

## 2. Preuves naturelles

### Énoncé

Une propriété Φ des fonctions booléennes est P-naturelle et utile contre P/poly si elle est vraie pour au moins une fraction 1/2ⁿ des fonctions à n bits, si Φ(f) = 1 entraîne que f n'est pas dans P/poly, et si Φ se calcule en temps 2^O(n), polynomial en la longueur de la table (Arora et Barak, brouillon, définition 22.4 `[lu]`). Théorème de Razborov et Rudich : si une telle propriété existe, il n'existe pas de générateurs forts de fonctions pseudo-aléatoires ; en particulier factorisation et logarithme discret se résoudraient en temps inférieur à 2^(n^ε) pour tout ε > 0 (théorème 22.9 `[lu]` ; Razborov et Rudich 1997 `[résumé seulement]` ; [fiche 03](../../fiches/03-preuves-naturelles.md)).

### Hypothèses, une par une

- **N1 · Constructivité.** La propriété se décide en temps polynomial en N = 2ⁿ. C'est la condition que les auteurs du brouillon jugent la plus contestable (§ 22.2, après l'exemple 22.7).
- **N2 · Largeur.** Elle est vraie pour au moins 1/N^c des tables. La preuve du théorème n'utilise que cela : une fonction aléatoire la satisfait avec probabilité au moins 1/2ⁿ, une fonction pseudo-aléatoire jamais (preuve du théorème 22.9).
- **N3 · Utilité contre une classe qui contient des fonctions pseudo-aléatoires.** Tout fₖ du générateur est dans P/poly, donc la propriété le rejette (même preuve). Si la classe visée ne contient aucun générateur plausible, l'argument ne mord pas.
- **N4 · Hypothèse cryptographique.** Des générateurs résistant en temps 2^(n^ε). Razborov et Rudich observent que des candidats existent déjà dans TC⁰ (notes du chapitre 22 `[lu]`). Pour ACC⁰, Williams note qu'on n'a guère d'indice de fonctions pseudo-aléatoires (p. 39:7 `[lu]`).

### Monde témoin

La famille pseudo-aléatoire elle-même : des fonctions fₖ calculables par petits circuits, qu'aucun test en temps 2^O(n) ne distingue d'une fonction aléatoire (définition 22.10 et preuve du théorème 22.9). Une propriété naturelle utile servirait de distingueur.

### Ce qui la franchit, et par quelle hypothèse

- **La diagonalisation, par N2.** Aaronson et Wigderson qualifient toute séparation prouvée par diagonalisation de « inherently non-naturalizing » : elle vise une propriété précise de la fonction, sa capacité à simuler une classe de machines, et pas une ressemblance avec le hasard (§ 1.1 `[lu]`). Exemples : la hiérarchie de Hartmanis et Stearns 1965, la borne de Kannan 1982.
- **Arithmétisation plus diagonalisation, par N2.** MA_EXP ⊄ P/poly et ses voisines franchissent à la fois cette barrière et la relativisation (Aaronson et Wigderson § 1.1 ; Wigderson 2019, p. 55–56 `[lu]`).
- **Williams 2014, par N2 et peut-être N4.** Il s'appuie sur la complétude de SUCCINCT 3SAT, d'où il paraît difficile d'extraire une propriété naturelle ; et la barrière pourrait ne pas valoir pour ACC faute de générateurs connus (p. 39:7 `[lu]`). Statut discuté : l'auteur écrit que le contournement est intuitif.
- **Magnification, par N3.** Chen et coauteurs démontrent que des bornes presque linéaires pour certaines versions de MCSP équivalent à l'absence de propriétés naturelles contre les circuits polynomiaux (théorème 1, équivalence (a) ⇔ (d), p. 70:6 `[lu]`). La borne faible n'est utile que contre des circuits de taille N^(1+ε) ; aucune conjecture cryptographique plausible ne l'interdit, selon eux (§ 1.2). C'est le pas de magnification, et non la borne faible, qui « casse » la naturalité.
- **Géométrie de la complexité, porte non identifiée.** Mulmuley affirme que le « flip » franchit la barrière ; statut affirmé par l'auteur et discuté ([fiche GCT](../../fiches/2026-12-01-methode-geometrie-de-la-complexite.md)).

### Deux résultats qui disent quelle porte reste ouverte

- **La constructivité est inévitable pour NEXP.** Williams montre que NEXP ⊄ C équivaut à l'existence d'un algorithme polynomial qui distingue une fonction de toutes celles de C : prouver NEXP ⊄ C revient à exhiber une propriété constructive et utile (Williams 2016, résumé `[lu]`). Il ne prouve rien sur la largeur. `[Inférence]` Pour les bornes contre NEXP, la porte N1 est fermée et la porte N2 reste la seule. Cela contredit l'espoir du brouillon d'Arora et Barak, qui misait sur la non-constructivité (§ 22.4).
- **La frontière de largeur est fine.** Chow montre qu'en affaiblissant légèrement la largeur, des propriétés « presque naturelles » et utiles existent sous la même hypothèse cryptographique ; sa propriété « discrimination » sépare P/poly de NP, se calcule en temps presque linéaire et a une densité 2^(−q(n)) avec q un peu plus que quasi polynomial (Chow 2011, résumé `[lu]`). `[Inférence]` Sortir par N2 ne donne rien en soi : il faut que la propriété non large serve à une preuve.

### Ce qu'une technique qui la franchit doit utiliser

Une propriété qui vise la fonction cible, et non une propriété partagée par une fraction notable des fonctions ; ou une cible contre une classe sans générateurs pseudo-aléatoires connus. Les sources lues ne connaissent pour la première voie que la diagonalisation et la magnification.

## 3. Algébrisation

### Énoncé

Un prolongement Ã d'un oracle A est une famille de polynômes Ã_{m,𝔽} : 𝔽ᵐ → 𝔽, un par longueur et par corps fini, qui coïncident avec A sur les entrées booléennes et dont le degré en chaque variable est borné par une constante (définition 2.2 `[lu]` ; un degré 2 suffit partout dans l'article). Une inclusion C ⊆ D algébrise si Cᴬ ⊆ D^Ã pour tout A et tout prolongement Ã ; une séparation C ⊄ D algébrise si C^Ã ⊄ Dᴬ pour tout couple (définition 2.3 `[lu]`). Théorèmes 5.1 et 5.3 : prouver P ≠ NP, ou P = NP, exige des techniques non algébrisantes ; il en va de même pour NP ⊄ BPP, NEXP ⊄ P/poly et pour des bornes superlinéaires contre NP (tableau du § 1 et § 1.2 `[lu]` ; [fiche 04](../../fiches/04-algebrisation.md)).

### Hypothèses, une par une

- **A1 · Degré individuel borné**, sur tout corps fini ; le § 6 traite les prolongements sur les entiers.
- **A2 · Asymétrie.** Un seul côté reçoit Ã, l'autre A ; le côté dépend du sens de l'énoncé (définition 2.3). Ces asymétries sont dites « essentielles » (§ 1.2).
- **A3 · Pour tout prolongement.** La preuve ne doit pas dépendre du prolongement choisi.
- **A4 · Le polynôme est lu comme une boîte noire de bas degré.** Dans une preuve par arithmétisation, on traite ensuite le polynôme comme une fonction arbitraire de petit degré, sans jamais exploiter la petite taille de la formule d'origine, sauf pour l'évaluer ; l'arithmétisation n'ouvre pas la boîte noire « wide enough » (§ 11 `[lu]`).
- **A5 · Requêtes de longueur polynomiale**, convention C^Ã[poly] (définition 2.2).

### Mondes témoins

- Pour exclure une preuve de P ≠ NP : A complet pour PSPACE et Ã son prolongement multilinéaire, lui aussi complet pour PSPACE par Babai, Fortnow et Lund, d'où NP^Ã = Pᴬ = PSPACE (preuve du théorème 5.1, rappelée au § 10.1 `[lu]`).
- Pour l'autre sens et la plupart des séparations : des bornes inférieures dans un modèle de complexité de requêtes algébriques, dont certaines viennent de bornes de complexité de communication (théorème 4.11 ; résumé `[lu]`).

### Variantes qui ferment des portes voisines

- **k-algébrisation.** Arithmétiser, relire le résultat comme fonction booléenne, arithmétiser encore : P ≠ NP exige des techniques non k-algébrisantes pour tout k constant (théorème 10.2 `[lu]`). Pour NEXP contre P/poly ou P contre RP, les auteurs ne savent pas si la double algébrisation suffit déjà (§ 10.1).
- **Algèbres non commutatives.** Le passage aux algèbres associatives unitaires de dimension sous-exponentielle, matrices comprises, ne change rien (§ 10.2 `[lu]`).
- **Relativisation affine.** Aydinlioğlu et Bach reformulent l'algébrisation avec des oracles « affines », image d'un langage par un code correcteur : tout énoncé algébrisant au sens d'Aaronson et Wigderson relativise affinement, et les énoncés non algébrisants n'ont pas de preuve affinement relativisante dans le modèle classique ; leur cadre traite aussi NEXP contre P/poly (Aydinlioglu 2018, résumé `[lu]`).
- **Lecture axiomatique.** Impagliazzo, Kabanets et Kolokolova ajoutent aux axiomes d'Arora, Impagliazzo et Vazirani un axiome de vérifiabilité arithmétique : tout langage de NP a un vérifieur qui est un polynôme de bas degré efficacement calculable. IP = PSPACE et MA_EXP ⊄ P/poly s'en déduisent ; P contre NP, NP contre BPP et NEXP = MIP n'en découlent pas (Impagliazzo 2009, page des auteurs `[résumé seulement]`).
- **Nouvelles limites, 2025.** Chen, Hu et Ren obtiennent, par la complexité de communication d'un problème de chaîne manquante, des oracles algébriques sous lesquels BPE a des circuits linéaires à toutes les longueurs, et sous lesquels une sous-classe naturelle de MA_E qui contient le langage de Buhrman, Fortnow et Thierauf a des circuits de toute taille super-demi-exponentielle (Chen 2025, résumé `[lu]`). `[Inférence]` Améliorer la borne demi-exponentielle de MA_EXP pour ce langage exige une technique non algébrisante.

### Ce qui la franchit, et par quelle hypothèse

- **Williams 2014, par A4.** Il existe des oracles avec NEXP^Ã ⊆ ACCᴬ (Aaronson, communication personnelle) ; les algorithmes SAT accélérés cessent de marcher quand on ajoute des oracles ou leurs extensions algébriques, car ils exploitent une structure que les méthodes boîte noire ne voient pas (p. 39:7–39:8 `[lu]`). L'oracle n'est pas publié dans l'article.
- **Rien d'autre dans les sources lues.** Aaronson et Wigderson citent comme non relativisants sans arithmétisation : les bornes de petite profondeur, déjà couvertes par les preuves naturelles ; la vérification locale ; TIME(n) ≠ NTIME(n) et TIME ≠ SPACE. Ils disent leurs résultats « comparativement silencieux » sur ces techniques (§ 9 `[lu]`). Leur statut face à l'algébrisation est inconnu.

### Ce qu'une technique qui la franchit doit utiliser

Une information que les évaluations du prolongement ne livrent pas. Aaronson et Wigderson proposent deux pistes (§ 11 `[lu]`) : chercher des structures algébriques plus riches que les corps et les matrices ; exploiter la structure des polynômes produits par l'arithmétisation, puisqu'un polynôme issu d'une 3-CNF permet de retrouver la formule en temps polynomial par interpolation (note 16). Ils demandent aussi s'il existe des prolongements « pseudo-aléatoires », issus de petites formules mais indiscernables de prolongements quelconques.

## 4. Barrière de localité (magnification)

### Énoncé

Chen, Hirahara, Oliveira, Pich, Rajgopal et Santhanam présentent un « argument général » plutôt qu'un théorème unique (§ 1.3, p. 70:7 `[lu]`). Pour chaque frontière de magnification, deux théorèmes : le problème magnifiable a des circuits très efficaces munis de portes-oracles de faible arité ; et la technique qui donne la borne connue pour un problème voisin survit à ces portes, quelle que soit la fonction qu'elles calculent. Pour la frontière B (théorème 2, p. 70:8 `[lu]`) : MCSP[2^(n^(1/3)), 2^(n^(2/3))] a des formules à feuilles XOR de taille N^1.01 avec des portes-oracles d'arité au plus N^ε juste au-dessus des feuilles (B1ᴼ) ; le produit scalaire exige des formules de taille N^(2−3δ) même avec autant de portes-oracles d'arité N^δ, pour tout oracle (B3ᴼ). Adapter mot pour mot la preuve de B3 à MCSP contredirait B1ᴼ. Détail des paramètres : [veille du carnet](../../fiches/veille-barriere-localite/README.md), [fiche 07](../../fiches/07-magnification.md).

### Hypothèses, une par une

- **L1 · La magnification se prouve par contraposée via une réduction** vers un langage sur des chaînes bien plus courtes. En s'arrêtant avant de remplacer les appels par un algorithme, on obtient sans condition un circuit à portes-oracles de faible arité (§ 1.3, p. 70:8).
- **L2 · La complexité de l'oracle ne compte pas.** Seule compte l'existence d'un réglage des portes qui résout le problème (même passage).
- **L3 · La technique de borne s'étend aux portes-oracles**, comme l'avait déjà observé Yao 1989 pour deux bornes monotones classiques (p. 70:9).
- **L4 · Paramètres.** Nombre de portes, arité, adaptativité : franchir la barrière est relatif à un théorème de magnification donné (note 12, p. 70:9).

### Monde témoin

Le circuit à oracles B1ᴼ lui-même : un objet qui existe sans condition, qui décide la promesse de MCSP en taille N^1.01, et que toute technique « locale » devrait exclure.

### Ce qui la franchit, et par quelle hypothèse

- **Par L3, en profondeur bornée.** La borne n^(1+c^(−d)) sur les fils des circuits TC⁰ de profondeur d pour la parité ne s'étend pas aux portes-oracles, car la parité a des circuits TC⁰ linéaires avec n^(1−ε) portes-oracles d'arité n^ε (Allender et Koucký 2010 ; Chen et Tell 2019 ; cités p. 70:9 `[lu]`). Ces magnifications n'atteignent pas une frontière.
- **Par L3, au-dessus du seuil.** Le théorème 49 donne un langage de E hors des formules GapAND de taille N^(3−ε) mais calculable par des formules de taille N² avec des oracles d'arité N^o(1) : une borne non localisable au-dessus du seuil de magnification, pour la frontière D (p. 70:9 et § 3.2 `[lu]`).
- **Par L1, en complexité uniforme.** Oliveira 2019 obtient une borne inconditionnelle par diagonalisation indirecte appuyée sur la théorie du pseudo-aléatoire, qui ne s'étend pas aux algorithmes à portes-oracles alors que son théorème de magnification en produit (§ 1.4 et note 13, p. 70:10 `[lu]`).
- **Les réductions ne franchissent pas.** Aucune réduction du produit scalaire vers MCSP de la forme utile n'existe, par les deux premiers points du théorème 2 (p. 70:9).

### Ce qu'une technique qui la franchit doit utiliser

Un argument sensible à la présence de petites portes-oracles : uniformité ou diagonalisation, comptage de fils en profondeur bornée, ou un théorème de magnification qui ne produit pas de circuits à oracles (§ 1.4). La veille du carnet ajoute qu'une porte de faible arité peut lire des fils qui portent des parités de milliers de bits : l'accès aux valeurs brutes et l'accès aux parités sont deux modèles distincts.

## 5. Comment les barrières s'emboîtent

- `[Inférence]` Toute inclusion relativisante algébrise : Ã coïncide avec A sur les entrées booléennes, donc une machine qui reçoit Ã peut simuler une machine qui reçoit A (définition 2.3). Wigderson présente l'algébrisation comme une généralisation de la relativisation (§ 5.1, p. 48).
- Relativiser revient à se servir des seuls axiomes d'Arora, Impagliazzo et Vazirani ; algébriser revient, à peu près, à se servir de ces axiomes plus la vérifiabilité arithmétique (Impagliazzo, Kabanets et Kolokolova). La relativisation affine réunit les deux (Aydinlioğlu et Bach).
- La magnification et la localité forment un couple : la première sort des preuves naturelles par la porte N3, la seconde ferme cette sortie pour les techniques combinatoires connues. Chen et coauteurs la présentent comme une autre barrière, distincte des preuves naturelles (§ 1.3).
- `[Inférence]` Williams relie deux portes : la réduction de NTIME à SUCCINCT 3SAT exploite, selon lui, la « locality of computation » de Cook–Levin (p. 39:9 `[lu]`), propriété qu'Arora, Impagliazzo et Vazirani proposaient comme source de non-relativisation. Aucune source lue ne fait ce rapprochement.

## 6. Tableau croisé

Valeurs : **franchit**, **soumis**, **sans objet** (le résultat n'est pas une borne ou ne relève pas du modèle), **inconnu** (aucune source lue ne se prononce). Entre parenthèses, l'hypothèse violée et la source.

| Technique ou résultat | Relativisation | Preuves naturelles | Algébrisation | Localité |
|---|---|---|---|---|
| Diagonalisation, hiérarchies (Hartmanis 1965, Kannan 1982) | soumis (Wigderson § 5.1 ; Fortnow § 5.1 : la hiérarchie relativise) | franchit (N2 ; Aaronson et Wigderson § 1.1) | soumis `[Inférence]` (§ 5) | sans objet |
| Restrictions aléatoires, approximation, monotone (AC⁰, AC⁰[p]) | discuté : ces bornes échouent avec des portes-oracles adaptées (Aaronson et Wigderson § 9) | soumis (Arora et Barak, exemples 22.5 et 22.6) | inconnu | soumis (L3 ; Chen 2020 p. 70:9, Yao 1989) |
| IP = PSPACE, MIP = NEXP, PCP | franchit (R2 ; Fortnow 1994 § 1, § 5.1) | sans objet (égalités de classes) | soumis (Aaronson et Wigderson th. 3.7, 3.8 ; affine : Aydinlioglu 2018) | sans objet |
| MA_EXP ⊄ P/poly, PP ⊄ SIZE(nᵏ), PromiseMA ⊄ SIZE(nᵏ) | franchit (R2 ; Buhrman 1998, Aaronson 2006) | franchit (N2 ; Aaronson et Wigderson § 1.1) | soumis (th. 3.16–3.18 ; limites nouvelles : Chen 2025) | inconnu |
| Vérification locale (Arora 1992) | discuté (R1 ; Fortnow th. 5.5) | sans objet | inconnu ; l'axiome arithmétique d'Impagliazzo 2009 algébrise | sans objet |
| TIME(n) ≠ NTIME(n), TIME ≠ SPACE | discuté (R1 ; Hartmanis 1992 via Aaronson et Wigderson § 9) | sans objet | inconnu (§ 9) | sans objet |
| Algorithme SAT → borne, NEXP ⊄ ACC⁰ (Williams 2014) | franchit (R2 ; p. 39:7, affirmé) | discuté (N2, N4 ; p. 39:7 ; constructivité inévitable : Williams 2016) | franchit (A4 ; oracle non publié, affirmé) | inconnu |
| Magnification (Oliveira 2018, Oliveira 2021, Chen 2020) | inconnu | franchit au sens du théorème 1 (N3 ; Chen 2020 p. 70:6) | inconnu | soumis pour les techniques connues (théorème 2) ; exceptions : théorème 49, Oliveira 2019 |
| Évitement d'image, S₂E ⊄ SIZE(2ⁿ/n) (Chen 2024) | soumis (résumé : les preuves relativisent) | inconnu | soumis `[Inférence]` | sans objet |
| Géométrie de la complexité, flip (Mulmuley 2007) | franchit, affirmé (fiche GCT) | franchit, affirmé et discuté | inconnu | sans objet |
| VP ≠ VNP par géométrie métrique (annonces de novembre 2026, carnet) | inconnu | inconnu | inconnu | sans objet |
| Conjecture de composition (Wigderson 2019, conj. 5.13) | « semble éviter » toutes les barrières, selon Wigderson (p. 56) ; non prouvée | | | |

**Deux barrières à la fois.** MA_EXP ⊄ P/poly et ses voisines (relativisation et preuves naturelles, par R2 et N2). La géométrie de la complexité, selon son auteur seulement (relativisation et preuves naturelles).

**Trois barrières.** Seule la lignée de Williams, et Wigderson l'écrit : « The only circuit lower bound technique that avoids all known barriers » (p. 56 `[lu]`). Deux réserves : l'oracle algébrique n'est pas publié, et le statut face aux preuves naturelles reste intuitif. Face à la localité, rien n'est dit, car ce n'est pas une voie de magnification.

## 7. Ce que la littérature dit ouvert

- Trouver des techniques non algébrisantes ; savoir si la double algébrisation suffit pour NEXP contre P/poly ou P contre RP ; exploiter la structure des polynômes issus de petites formules ; trouver des prolongements pseudo-aléatoires (Aaronson et Wigderson § 10.1 et § 11).
- Passer de PromiseMA ⊄ SIZE(nᵏ) à MA ⊄ SIZE(nᵏ), problème que les auteurs croient encore à portée de l'arithmétisation (§ 11, point 3).
- Savoir si la magnification pour MCSP au pire cas, MCSP[n^c, 2^(n^β)] avec β < 1, échappe aussi aux preuves naturelles, et si elle les contourne pour des problèmes qui ne sont pas de méta-complexité (Chen 2020 § 1.2 et § 1.4).
- Trouver des bornes non localisables au-dessus du seuil de magnification pour un problème proche de la frontière visée (même § 1.4).
- Savoir si la non-relativisation des résultats de temps contre espace est réelle, ce qui dépend du mécanisme d'accès (Fortnow 1994 ; Aaronson et Wigderson § 9).
- Statut de la vérification locale face à l'algébrisation : non traité par les sources lues.

## 8. Projet de filtre avant un cycle

Le filtre ne classe pas une transformation. Il dit quelles barrières elle devra encore affronter et quelle étape porte la sortie. Chaque question se pose avec le monde témoin correspondant, conformément au critère 5 du [catalogue des preuves transportables](schema-transportable/jets/00-catalogue-preuves-transportables.md) (« chercher un contre-modèle d'abord »). Une réponse est soit une étape nommée avec sa source, soit « inconnu », soit « sans objet » avec la raison.

**F1 · L'oracle (R1, R2).** Si toutes les machines du raisonnement transformé reçoivent le même oracle arbitraire, quelle étape cesse de valoir ? Préciser le mécanisme d'accès : bande de requête, puis accès par pointeurs. Si aucune étape ne casse, la transformation relativise et ne tranchera pas une question qui a des oracles dans les deux sens.

**F2 · Le prolongement (A1 à A4).** Si l'on remplace l'objet algébrique produit par la transformation (polynôme, code, plongement) par un prolongement quelconque de degré individuel borné, ou par un encodage affine, ayant les mêmes valeurs booléennes et interrogé comme une boîte noire d'un seul côté, la preuve tient-elle encore ? Si oui, elle algébrise, et ne suffira ni pour P contre NP, ni pour NEXP contre P/poly, ni pour une borne superlinéaire contre NP. Sinon, nommer la propriété utilisée au-delà du degré : taille de la formule d'origine, structure du circuit, autre.

**F3 · La propriété (N1 à N4).** Quelle propriété des tables de vérité la transformation rend-elle exploitable ? Se décide-t-elle en temps polynomial en N ? Est-elle vraie pour au moins 1/N^c des tables ? Exclut-elle une classe où l'on connaît des fonctions pseudo-aléatoires plausibles, comme TC⁰ ou P/poly ? Trois « oui » placent l'argument sous Razborov et Rudich. Pour une cible au-dessus de NEXP, la constructivité ne peut pas être la porte (Williams 2016) : la sortie attendue est la largeur, et Chow 2011 montre que la frontière de largeur est fine.

**F4 · Les portes locales (L1 à L4).** À poser seulement si la transformation vise une borne faible destinée à une magnification. La borne visée survit-elle si le circuit reçoit des portes-oracles d'arité N^ε, de fonction arbitraire, en nombre et position fixés par le théorème de magnification ? Le problème cible a-t-il de tels circuits à oracles ? Deux « oui » contredisent une borne supérieure connue.

### Exemple · la fiche de résolution de Williams

Fiche appliquée : [Résolution · Un algorithme à peine plus rapide que la recherche exhaustive peut-il prouver qu'une fonction exige de grands circuits ?](../../fiches/2026-12-01-resolution-williams-un-algorithme-donne-une-borne.md)

- **F1.** L'étape qui casse est l'algorithme SAT pour ACC⁰ : il utilise la structure des circuits ACC, et ces algorithmes cessent de valoir avec un oracle (Williams 2014, p. 39:8). Il existe A avec NEXPᴬ ⊆ ACCᴬ. Passe, par R2.
- **F2.** Même étape : il existe des oracles avec NEXP^Ã ⊆ ACCᴬ. Passe, par A4, avec la réserve d'un oracle non publié. Nommer cette réserve dans l'énoncé du cycle.
- **F3.** La propriété est constructive : Williams 2016 montre que c'est inévitable contre NEXP. La largeur paraît évitée, car la preuve vise SUCCINCT 3SAT par diagonalisation. La classe ACC⁰ n'a pas de générateur pseudo-aléatoire connu, donc N4 est douteuse. Statut : inconnu, raisons nommées.
- **F4.** Sans objet : la borne n'est pas une borne faible magnifiée.

Verdict du filtre : la voie franchit F1 et F2 par la même étape. Un cycle qui la transformerait devrait conserver cette étape, un algorithme qui lit la structure du circuit, et dire ce qu'il fait de F3. Le blocage de la fiche (circuits généraux, langage de NP) reste entier.

### Contre-exemple · la fiche MA_EXP

Sur la [fiche MA_EXP ⊄ P/poly](../../fiches/2026-12-01-resolution-maexp-hors-de-ppoly.md), F1 passe par l'arithmétisation (R2) et F3 par la diagonalisation de Kannan (N2), mais F2 échoue : la preuve tient avec un prolongement quelconque (théorème 3.17). Le filtre dit alors ce qu'un cycle devrait apporter : une étape qui lit davantage que les évaluations du prolongement. Chen 2025 montre qu'améliorer la borne demi-exponentielle pour ce langage exige justement une telle étape.

## Ce que le carnet savait déjà

Requêtes tapées le 3 décembre 2026 :

- `memoire.py mots "barrière relativisation algébrisation preuves naturelles"` : seize fiches, dont les méthodes de magnification, de géométrie de la complexité et de vérification locale, les résolutions MA_EXP, IP = PSPACE, Williams et VP ≠ VNP, la fiche 07 ; plusieurs fiches sur la glace, hors sujet.
- `memoire.py mots "localité portes-oracles"` : la méthode de magnification, la veille sur la barrière de localité, la fiche 07, le blocage « plafond sous le seuil de magnification ».
- `memoire.py mots "non relativisant non algébrisant"` : la seule résolution de Williams.
- `mots_sens.py`, k = 10, sur quatre questions : « Quelles techniques ont déjà franchi deux barrières à la fois… ? » ; « Quelle hypothèse d'une barrière de complexité une preuve doit-elle violer pour y échapper ? » ; « Comment tester d'avance qu'une méthode de borne inférieure tombe sous une barrière connue ? » ; « Barrière de localité de la magnification et portes-oracles de faible arité ». Retours principaux : résolutions MA_EXP, IP = PSPACE et Williams ; méthodes polynomiale, de vérification locale, de magnification et GCT ; fiches 03, 04, 07 et 09 ; veille de localité ; notes de concepts « Reconnaître une limite de méthode » et « Transporter un résultat entre deux problèmes ».

Lues en entier : fiches 02, 03, 04, 06, 07, 09 ; méthodes de vérification locale, de magnification, de géométrie de la complexité et polynomiale ; résolutions MA_EXP, IP = PSPACE et Williams ; veille sur la barrière de localité ; catalogue des preuves transportables ; [carte des transformations et barrières](transformations-et-barrieres/2026-12-01-carte.md) et son relevé d'écarts.

Ce que le carnet établissait : les trois énoncés de barrière, sans liste d'hypothèses ; le statut face aux barrières de neuf arguments (carte du 1er décembre) ; la localité, lue en détail sur le théorème 2 et la proposition 63 ; Fortnow 1994 lu sur les sections 5.2 et 5.3. Ce dossier ajoute : la décomposition de chaque barrière en hypothèses ; Arora, Impagliazzo et Vazirani lus dans leur résumé (le carnet n'en avait que le récit de Fortnow) ; les sections 9 à 11 d'Aaronson et Wigderson ; la k-algébrisation, les algèbres non commutatives, la relativisation affine, l'axiomatique d'Impagliazzo, Kabanets et Kolokolova ; Williams 2016 et Chow 2011 sur la constructivité et la largeur ; les théorèmes 1 et 49 de Chen et coauteurs et les exceptions à la localité ; Chen, Hirahara et Ren 2024 et Chen, Hu et Ren 2025 ; le passage de Williams sur la localité de Cook–Levin.

## Ce qui n'a pas pu être vérifié

- Textes de Baker, Gill et Solovay 1975 et de Razborov et Rudich 1997 : non lus. Éditeurs payants ou refusant l'accès automatique ; énoncés pris dans des présentations de première main.
- Impagliazzo, Kabanets et Kolokolova 2009 : seulement la page de présentation des auteurs ; numéros d'énoncés non relevés.
- Aydinlioğlu et Bach : résumé ECCC seulement ; la référence de revue (*ACM TOCT* 10(1), 2018) vient d'une citation tierce.
- Williams 2016 et Chow 2011 : résumés arXiv seulement ; références de revue non vérifiées.
- Oracle algébrique de Williams (NEXP^Ã ⊆ ACCᴬ) : communication personnelle, sans preuve publiée.
- Arora, Impagliazzo et Vazirani : la version en ligne est un « early draft » qui cite Fortnow 1994, donc postérieur à la date de 1992 ; seul le résumé a été lu.
- Bibliothèque locale (Arora et Barak 2009, Wigderson 2019, Jukna 2012) : non lisible faute d'outil de rendu ; remplacée par le brouillon public d'Arora et Barak et la version en ligne de Wigderson.
- Toute source plus récente que novembre 2025 qui analyserait les barrières : la recherche n'en a pas trouvé ; le rapport ECCC TR26-068 (Hitchcock, mai 2026), rencontré en chemin, ne traite pas des barrières. Les analyses de barrières des deux preuves de VP ≠ VNP de novembre 2026 restent absentes, comme le notait la carte.
- Non examinée : la barrière des réductions boîte noire vers le cas moyen, hors des quatre barrières du mandat.

## Sources

Statuts : `[lu]` passage consulté, avec sections ou pages ; `[résumé seulement]` résumé ou présentation secondaire ; `[de mémoire]` non vérifié.

- T. Baker, J. Gill, R. Solovay, « Relativizations of the P =? NP question », *SIAM J. Comput.* 4(4), 1975, 431–442, doi:10.1137/0204037 `[résumé seulement]`, par Fortnow 1994 § 3.1, Aaronson et Wigderson § 1, Wigderson 2019 § 5.1.
- A. Razborov, S. Rudich, « Natural Proofs », *J. Comput. Syst. Sci.* 55(1), 1997, 24–35, doi:10.1006/jcss.1997.1494 `[résumé seulement]`, par Arora et Barak (brouillon, ch. 22) et Wigderson 2019 p. 55.
- S. Aaronson, A. Wigderson, « Algebrization: A New Barrier in Complexity Theory », ECCC TR08-005 ; *ACM TOCT* 1(1), 2009, doi:10.1145/1490270.1490272 `[lu]` : résumé, § 1, définitions 2.1 à 2.3, tableau des résultats, § 9, § 10.1, § 10.2, § 11 (texte de [scottaaronson.com](https://www.scottaaronson.com/papers/alg.pdf)).
- R. Impagliazzo, V. Kabanets, A. Kolokolova, « An axiomatic approach to algebrization », STOC 2009, p. 695–705 `[résumé seulement]` ([page des auteurs](https://www.cs.sfu.ca/~kabanets/Research/algebrization.html)).
- S. Arora, R. Impagliazzo, U. Vazirani, « Relativizing versus Nonrelativizing Techniques: The Role of Local Checkability », manuscrit, 1992 (version en ligne « early draft ») `[lu]` : résumé ([texte](https://people.eecs.berkeley.edu/~vazirani/pubs/relativizing.pdf)).
- L. Fortnow, « The Role of Relativization in Complexity Theory », *Bulletin de l'EATCS*, 1994 `[lu]` : § 1, 2, 3.1 à 3.4, 5.1 (théorèmes 5.2 et 5.4), 5.2 (théorème 5.5), 5.3 (théorème 5.6, corollaire 5.7) ([texte](https://lance.fortnow.com/papers/files/relative.pdf)).
- L. Chen, S. Hirahara, I. C. Oliveira, J. Pich, N. Rajgopal, R. Santhanam, « Beyond Natural Proofs: Hardness Magnification and Locality », ITCS 2020, LIPIcs 151, 70:1–70:48, doi:10.4230/LIPIcs.ITCS.2020.70 `[lu]` : résumé, § 1.1 à 1.4 (p. 70:2–70:10), théorèmes 1, 2 et 49, bibliographie.
- R. Williams, « Nonuniform ACC Circuit Lower Bounds », *J. ACM* 61(1), 2014, doi:10.1145/2559903 `[lu]` : § 1, « How do we avoid the barriers? », p. 39:7–39:8, et p. 39:9 (pagination du manuscrit de revue).
- R. Williams, « Natural Proofs Versus Derandomization », STOC 2013 ; version de revue 2016, arXiv:1212.1891 `[résumé seulement]` (résumé arXiv lu).
- T. Y. Chow, « Almost-natural proofs », FOCS 2008, p. 86–91 ; version de revue *J. Comput. Syst. Sci.*, arXiv:0805.1385 `[résumé seulement]`.
- B. Aydinlioğlu, E. Bach, « Affine Relativization: Unifying the Algebrization and Relativization Barriers », ECCC TR16-040 `[résumé seulement]`.
- L. Chen, S. Hirahara, H. Ren, « Symmetric Exponential Time Requires Near-Maximum Circuit Size », arXiv:2309.12912 `[résumé seulement]`.
- L. Chen, Y. Hu, H. Ren, « New Algebrization Barriers to Circuit Lower Bounds via Communication Complexity of Missing-String », arXiv:2511.14038, ITCS 2026 `[résumé seulement]`.
- S. Arora, B. Barak, *Computational Complexity: A Modern Approach*, brouillon du 8 janvier 2007, chapitre 22, définitions 22.4 et 22.10, exemples 22.5 à 22.7, théorème 22.9, § 22.4 et notes `[lu]` ([chapitre](https://theory.cs.princeton.edu/complexity/naturalchap.pdf)) ; livre publié en 2009, non lu.
- A. Wigderson, *Mathematics and Computation*, version en ligne du 6 août 2019, § 5.1 (p. 48) et p. 55–56 `[lu]`.
- Résultats cités par ces sources, `[résumé seulement]` : Buhrman, Fortnow et Thierauf 1998 ; Vinodchandran 2004 ; Santhanam 2007 ; Aaronson 2006 ; Fortnow et Sipser 1988 ; Lund, Fortnow, Karloff et Nisan 1992 ; Shamir 1992 ; Babai, Fortnow et Lund 1991 ; Kannan 1982 ; Hartmanis et Stearns 1965 ; Hartmanis, Chang, Chari, Ranjan et Rohatgi 1992 ; Hopcroft, Paul et Valiant 1977 ; Paul, Pippenger, Szemerédi et Trotter 1983 ; Wilson 1985 ; Yao 1989 ; Allender et Koucký 2010 ; Chen et Tell 2019 ; Carmosino, Impagliazzo, Kabanets et Kolokolova 2016 ; Oliveira et Santhanam 2018 ; Oliveira 2019 ; Oliveira, Pich et Santhanam 2021 ; Mulmuley 2007 ; Bürgisser, Ikenmeyer et Panova 2019.
- Carnet : fiches 02, 03, 04, 06, 07 ; résolutions MA_EXP, IP = PSPACE et Williams ; méthodes de vérification locale, de magnification et GCT ; veille de localité ; carte des transformations et barrières.
