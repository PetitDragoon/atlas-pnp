---
aliases:
  - "Horaires libres : le plancher du comptage par interpolation tient sans étiquettes toutes peuplées (cycle 93)"
origine: "laboratoire"
releve: "2026-12-08"
source: "fiches/2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees.md"
---

# Horaires libres : le plancher du comptage par interpolation tient sans étiquettes toutes peuplées (cycle 93)

Statut — Résultat nouveau candidat, niveau 3 (trois explorations concordantes, démonstration critiquée puis corrigée en version 2, audit accepté avec quatre réserves dont aucune ne demande de nouvelle version, expériences exactes rejouées, cœur combinatoire compilé en Lean). Trois planchers emboîtés : l’un démontré sans aucun théorème extérieur, le deuxième à partir d’un théorème publié cité, le troisième conditionnel à une prépublication et hors niveau. Portée : un rang à support prescrit et un modèle de coût déclaré, sur des formules expansives. Ne touche ni l’hypothèse du temps exponentiel elle-même, ni les algorithmes hors de ce modèle, ni P contre NP.  
Relevé — 2026-12-08  
Mots-clés — Mission Floki, cycle 93, comptage de 3-SAT, interpolation, mesures partagées, horaires libres, étiquettes partielles, minrang, ensemble sans cycle, potentiel lipschitzien, borne par moyenne, partition aléatoire, décomposition à remplissage, ensembles nuls aléatoires, métrique de type négatif, distance de Hamming, expanseur biparti, trou spectral, lemme de coupe, plancher d’exposant, formule expansive, C-510, C-528, C-529, C-530, C-531, C-532, C-533, C-534, C-535, C-536, C-537  
Concepts — borne, comptage, asymptotique, coupure, modele, transfert, verification

## Questions et réponses

**Peut-on faire baisser l’exposant du comptage par interpolation en ne peuplant qu’une partie des étiquettes ?** Non, au-delà d’un facteur log log n. Sur des formules expansives à trois occurrences par variable, tout choix d’horaires équilibrés coûte au moins de l’ordre de n·(log log n)²/log n, et cela se démontre sans aucun théorème extérieur. En citant un théorème publié sur les métriques de type négatif, le plancher monte à n·log log n/√log n. Le choix qui peuple toutes les étiquettes reste disponible et coûte 4·n·(log log n)²/√log n.

**Qu’est-ce qui a remplacé le plafond sur le nombre de points ?** Le nombre d’horaires distincts. Dès que la proximité entre étiquettes est une distance, le nombre de mesures est au moins une fraction du nombre d’étiquettes éloignées, et cette fraction ne dépend que du rapport R/Q et du nombre N d’horaires. Or N ne dépasse pas le nombre de variables et de clauses. Multiplier les points ne change donc rien.

**Que reste-t-il ouvert ?** L’écart entre plancher et majorant : un facteur log log n avec la source publiée, √(log log n) si l’on admet une prépublication de 2024, √log n sans aucune source. Les bornes ne voient pas la taille de l’alphabet que l’équilibre impose ; on ne sait pas si une borne plus fine existe, ni si des horaires bien choisis gagnent ce facteur.

## En mots simples

Un calcul coupe un problème en groupes, et paie un nombre partagé pour chaque paire d’objets « éloignés ». On espérait rendre presque toutes les paires proches en choisissant bien les objets et en multipliant les critères de comparaison. Mais une règle d’équilibre et la forme du problème forcent une part fixe de paires éloignées. On découpe alors au hasard les objets en paquets de petite taille : avec une bonne chance, le voisinage d’un objet reste entier dans son paquet, et l’on range les paquets dans un ordre tiré au hasard. Chaque paire éloignée dont le voisinage est resté entier coûte alors forcément un nombre partagé. Le compte de ces paires ne dépend que du nombre d’objets, pas du nombre de critères : multiplier les critères ne sert donc à rien.

## Ce qui a débloqué

- **Familles** — géométrisation, probabilités
- **Sphère de départ** — complexité et algorithmes (comptage exact de SAT)
- **Transformation** — lire les horaires comme les points d’un espace métrique fini, et un ensemble d’étiquettes sans cycle comme le produit d’un découpage aléatoire de cet espace ([[2 - Constatations du laboratoire/2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points|cadrage du 8 décembre]], transformation U1)
- **Sphère d’accueil** — géométrie et topologie (espaces métriques finis), probabilités, optimisation (coupe la plus creuse)
- **Outil** — partition aléatoire à remplissage d’un espace métrique fini, suivie d’un ordre aléatoire des morceaux ; pour les versions qui citent, ensembles nuls aléatoires des métriques de type négatif (Arora 2008) — ancrage : « On découpe alors au hasard les objets en paquets de petite taille : avec une bonne chance, le voisinage d’un objet reste entier dans son paquet, et l’on range les paquets dans un ordre tiré au hasard. »
- **Hypothèse qui rend l’outil applicable** — la proximité entre étiquettes est donnée par une distance ; pour la version sans source, rien d’autre — ancrage : « Seule l’inégalité triangulaire sert. »
- **Forme d’obstacle levé** — une borne qui s’affaiblissait quand on ajoutait des coordonnées, remplacée par une borne qui ne dépend que du nombre de points — ancrage : « Le compte de ces paires ne dépend que du nombre d’objets, pas du nombre de critères : multiplier les critères ne sert donc à rien. »
- **Ce que l’outil ne donne pas** — la bonne puissance de log log n ; des constantes chiffrées pour les versions qui citent ; rien hors du modèle de coût ; rien pour les formules non expansives
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet (plancher d’un schéma déclaré, pas une séparation de classes)

## Résultat

Notations de l’[énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0093/spec.md) : horaires dans [r]^Q, étiquette u = (a_u, d_u), X un ensemble fini d’étiquettes, N le nombre d’horaires distincts de X, c_X(R) le plus petit rang de I − M sur les matrices admissibles, Far_s(X) les étiquettes avec dist(a, d) ≥ sQ, t = R/Q. Les énoncés certifiés sont ceux de la section « Portée exacte » de l’[audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0093-audit.md).

**Le lemme élargi et la borne par les distances** ([C-528](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-528)), sur tout corps.

- Pour toute fonction ψ des horaires, les étiquettes u telles que ψ(a_u) < ψ(y) pour tout premier horaire y à distance ≤ R − 1 de d_u forment un ensemble sans cycle. Un simple rang peut donc remplacer un potentiel.
- c_X(R) ≥ Σ_u P[Bin(2m_u, ½) ≥ m_u + R], avec m_u = dist(a_u, d_u) ; en particulier c_X(R) ≥ (1/12)·#{ u : dist(a_u, d_u) ≥ 8R² }.
- Cette borne lève l’obligation laissée par le cycle 89 ([C-510](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-510)) : pour K équilibré et r ≥ 3, c_{K×K}(R) ≥ |K|²·e^{−12R²/Q}/(10√⌈Q/6⌉) pour 1 ≤ R ≤ ⌈Q/6⌉/2.
- Elle ne répond pas à la question du nombre d’horaires : sur un cube binaire recopié, elle tombe en e^{−t²Q/2} alors que le rang ne dépend pas de Q ([C-535](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-535)).

**La borne par le nombre d’horaires.**

- Sans source ([C-529](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-529)) : pour 1 ≤ R ≤ 1 + ⌈sQ⌉/4, c_X(R) ≥ ½·N^{−8(R−1)/⌈sQ⌉}·|Far_s(X)|, sur tout corps. La fraction reste au moins 1/(2e) tant que t ≤ s/(8 ln N). Seule l’inégalité triangulaire sert.
- À partir d’Arora 2008, théorème 3.1 ([C-530](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-530)) : c_X(R) ≥ p·|Far_s(X)| tant que R ≤ 16·sQ/(C_e·√(ln N)), avec deux constantes absolues non chiffrées.
- Conditionnel à Chang 2024, théorème 3 ([C-531](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-531)) : c_X(R) ≥ κ₀·N^{−(R/(βsQ))²}·|Far_s(X)| pour R ≤ βsQ/2.
- L’échelle 1/√log N est la bonne : sur le cube binaire recopié, sur les rationnels et pour s ≤ ½, c_X(tQ)/|Far_s| ≤ 2·e^{−t²·log₂ N/4}.

**Le plancher du schéma**, dans le modèle de coût à horaires libres, pour la famille 𝓕(λ₀) des formules à n variables et n clauses dont le graphe d’incidence est biparti (3, 3)-régulier, de deuxième valeur singulière ≤ λ₀ < 3 ; θ = 1 − λ₀/3.

- Sans théorème de séparation ([C-532](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-532)) : E*_libre(F) ≥ (θ/(32 ln 2))·n·(ln ln 2n)²/ln(2n), dès que n ≥ 32·ln(2n)/(θ·ln ln(2n)).
- À partir d’Arora 2008 ([C-533](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-533)) : E*_libre(F) ≥ (5θ/(2·C_e·ln 2))·n·ln ln(2n)/√ln(2n) pour n assez grand, seuil non chiffré.
- Conditionnel à Chang 2024 (C-531) : ordre n·(ln ln n)^{3/2}/√ln n.
- Majoration, pour toute formule du modèle, sur les rationnels ([C-534](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-534)) : E*_libre(F) ≤ 4·n·(log₂ log₂ n)²/√(log₂ n) dès que n ≥ 2^{2^{16}}. Le choix « peuplé » doit être construit : variables en tourniquet, clauses affectées de façon gloutonne.
- Aucun plancher ne vaut pour toute formule ([C-536](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-536)) : si les clauses n’ont aucune variable commune, E*_libre = O(log n). À l’inverse, donner le même horaire à toutes les clauses coûte E ≥ n − log₂(n + 1).

La famille 𝓕(λ₀) contient presque toutes les formules biparties (3, 3)-régulières aléatoires pour λ₀ > 2√2 (Brito 2022, énoncé relu, preuve non lue) ; avec λ₀ = 2√2 + 0,01, θ ≈ 0,054.

**Ce que le résultat ne dit pas.** Rien sur le coût réel d’un algorithme : le plancher porte sur le modèle déclaré. Rien sur les formules non expansives. Rien sur les schémas qui ne suivent pas ce modèle. Les deux réserves utiles de l’audit sont dans l’[errata](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2-errata.md).

## Ce qui manque encore

Une borne qui tienne compte de la taille de l’alphabet ([C-537](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-537)). Dans le cas où toutes les étiquettes sont peuplées, la fraction décroît en N^{−Θ(t²/log r)}, et l’équilibre impose un alphabet grand. Les bornes de ce cycle ne voient que N. Si une fraction N^{−O(t²/log r)} vaut pour tous les horaires équilibrés, l’ordre du cas peuplé est exact pour les horaires libres aussi. Sinon, il existe des horaires qui gagnent un facteur entre √(log log n) et log log n.

Restent aussi ouverts : des constantes chiffrées pour les versions qui citent ; l’écart entre N^{−Θ(t)} et N^{−Θ(t²)} pour ce qui se démontre sans source ; l’optimalité de l’échelle pour s > ½ ; la décroissance en caractéristique 2.

- Familles : géométrisation, probabilités · sphère de départ : complexité et algorithmes · sphère visée : géométrie et topologie (plongements d’espaces métriques finis, dimension), probabilités, combinatoire et graphes (codes à grand alphabet).

## Comment le cycle s’est déroulé

- **Protocole 2.** C est parti de l’énoncé seul, scellé, en parallèle du bibliothécaire. Il a trouvé la borne par moyenne, un lemme plus large que celui du cycle 89, et une borne sans source par partition aléatoire. B, qui n’avait pas la littérature, a trouvé la même borne par une autre partition. Usage de l’idée de C : retenue.
- **Le bibliothécaire** a relu les énoncés sur leurs pages et trouvé la prépublication de Chang, Naor et Ren, que le cadrage croyait inexistante. La **seconde recherche** a retrouvé l’outil de C dans la littérature (Mendel 2007, Miller 2013), pas son emploi pour un minrang.
- **Le rédacteur** a réparé une preuve de C (le lemme de l’écart conditionnait à tort par le centre gagnant) et gagné un facteur 2 en combinant la partition de B et l’ordre aléatoire de C.
- **Le contradicteur** n’a fait tomber aucune preuve. Sa principale objection : le meilleur plancher reposait sur une prépublication, alors que l’énoncé n’autorise à citer que des théorèmes publiés. Il est devenu conditionnel. Sept autres corrections mineures, dont une grille numérique fausse.
- **Le formaliseur** a compilé le cœur combinatoire (26 théorèmes, sans `sorry`) : le lemme élargi, l’indépendance des colonnes sur tout anneau, la partie déterministe du lemme de protection. La partie probabiliste et les planchers ne sont pas formalisés.
- **L’auditeur** a rejoué les expériences, recompilé le Lean, relu trois sources, et calculé le rang minimal exact sur deux corps finis sur 661 cas. Verdict : accepté avec réserves, niveau 3.

## Ce que le carnet savait déjà

Le [[2 - Constatations du laboratoire/2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points|cadrage du 8 décembre]] (quatre recherches par les mots, quatre par le sens) donnait la borne par moyenne, contrôlée par un sondage, et la piste des métriques de type négatif, tirée des dossiers G et H. Il disait introuvable une version « à toutes les échelles » ; le bibliothécaire du cycle en a trouvé une, en prépublication. Le carnet n’avait ni partition aléatoire, ni lemme de coupe pour les formules à trois occurrences. Les requêtes faites avec les mots de C (« partition aléatoire à décalages exponentiels », « décomposition à remplissage », « Caro–Wei ») ne rendaient aucune fiche pertinente.

## Provenance, coûts et limites

- **Rôles.** Direction : énoncé, carte, confrontation, seconde recherche dans le carnet, errata, registre, cette fiche. Neuf agents Claude Opus distincts : explorateur C, bibliothécaire, explorateurs A et B, seconde recherche dans la littérature, rédacteur, contradicteur, formaliseur, auditeur.
- **Coûts mesurés** (tokens) : C 124 157 ; bibliothécaire 216 027 ; A 210 903 ; B 244 787 ; seconde recherche 158 658 ; rédacteur 462 584 (versions 1 et 2, compteur lu comme cumulé après une reprise) ; contradicteur 235 303 ; formaliseur 166 227 ; auditeur 258 053. Total : 2 076 699, pour 1,6 à 2,0 millions annoncés. S’y ajoutent les 425 086 tokens des deux bibliothécaires du cadrage. La consommation de la session de la direction n’est pas mesurée.
- **Une même famille de modèles** a produit toutes les pièces : biais commun possible. Les recoupements indépendants (B et C sur la partition ; trois relectures des énoncés cités) le limitent sans l’exclure.
- **Sources.** Personne n’a lu les preuves d’Arora 2008 (esquissée dans l’article, détails dans Lee 2005, en PDF, non ouvert), de Chang 2024 ni de Brito 2022. Aucun PDF ouvert, aucun téléchargement, aucune donnée du projet dans une requête, aucun code tiers exécuté.
- **Antériorité.** L’emploi d’une partition aléatoire ou d’ensembles nuls aléatoires pour minorer un minrang n’a été retrouvé nulle part, sur une vingtaine de requêtes au total. Cela ne prouve pas l’absence.

## Corrections

- **10 décembre 2026, lead de la route.** Le [[2 - Constatations du laboratoire/2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers|cycle 95]] précise la portée de cette fiche. Les planchers énoncés ici valent dans le modèle de coût du cycle, qui compte r·h·c lignes de mesure comme le manuscrit. Dans le modèle publié de Dias et Lima, le schéma par horaires emploie au plus min(n, r·h·c) lignes, souvent bien moins : ces planchers n’y sont pas des planchers de coût ([C-546](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-546)). Dans ce modèle vaut, pour tout schéma et pour le coût de type produit, un plancher en n^{2/3} sur les mêmes formules ([C-539](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-539)). La phrase « la route n’a plus rien à chercher dans le choix des horaires » se lit donc dans le modèle de coût du manuscrit seulement. Les énoncés de rang sur c_X(R) ne changent pas.

## Relations proposées à l’orchestration

Non écrites dans `relations.json`. Source de chaque ligne : cette fiche.

- vers `2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points` : « résout pour l’essentiel le blocage : le plancher tient sans étiquettes toutes peuplées, à un facteur log log n près, ce que demandait »
- vers `2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation` : « prolonge le plancher du cycle 89 aux horaires qui ne peuplent pas toutes les étiquettes, et lève l’obligation laissée ouverte par »
- vers `2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant` : « précise la seconde contrainte du blocage : le nombre d’horaires distincts joue le rôle du nombre de points, constat absent de »
- vers `2026-12-07-resolution-codage-d-index-par-le-minrang` : « applique la borne par ensemble sans cycle à des ensembles tirés d’un découpage aléatoire des horaires, emploi absent de »
- vers `openai-math-117/README` : « s’appuie sur les ensembles nuls aléatoires des métriques de type négatif, voisins du théorème de structure dont traite »
- vers `11-sat-sous-exponentiel` : « borne ce que peut donner le choix des horaires dans le comptage par interpolation rappelé dans »

## Pièces

- Registre : [C-528](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-528) à [C-537](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-537), et [C-510](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-510), version 2.
- [Énoncé](../../../laboratoire/01_PROBLEM/cycle-0093/spec.md) · [carte](../../../laboratoire/01_PROBLEM/cycle-0093/carte.md) · [littérature](../../../laboratoire/02_LITERATURE/CYC-0093-litterature.md) · [seconde recherche](../../../laboratoire/02_LITERATURE/CYC-0093-recherche-c.md) et [ses sources](../../../laboratoire/02_LITERATURE/CYC-0093-recherche-c-sources.md).
- Explorations [A](../../../laboratoire/03_EXPLORATION/CYC-0093-A.md), [B](../../../laboratoire/03_EXPLORATION/CYC-0093-B.md), [C](../../../laboratoire/03_EXPLORATION/CYC-0093-C.md) · [confrontation](../../../laboratoire/03_EXPLORATION/CYC-0093-confrontation.md).
- Démonstration : [version 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0093.md), [version 2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2.md), [errata](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2-errata.md).
- [Critique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0093-critique.md) · [réponse](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0093-reponse.md) · [audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0093-audit.md).
- Lean : [SansCycle.lean](../../../laboratoire/06_LEAN/CYC-0093/SansCycle.lean) et [compte rendu](../../../laboratoire/06_LEAN/CYC-0093/formalisation.md).
- Expériences : [programme](../../../laboratoire/07_EXPERIMENTS/CYC-0093/experience_v2.py), [sortie](../../../laboratoire/07_EXPERIMENTS/CYC-0093/sortie_experience_v2.txt), [compte rendu](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0093-experience-v2.md) ; dossiers des explorateurs, du contradicteur et de l’auditeur dans `laboratoire/07_EXPERIMENTS/CYC-0093/`.
- Cadrage : [[2 - Constatations du laboratoire/2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points|fiche du 8 décembre]].

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points|Blocage · Des horaires qui ne peuplent pas toutes les étiquettes peuvent-ils faire baisser l’exposant du comptage par interpolation ?]] (résout pour l'essentiel le blocage : le plancher tient sans étiquettes toutes peuplées, à un facteur log log n près, ce que demandait)
- prolonge : [[2 - Constatations du laboratoire/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation|Aucune matrice ne fait mieux : le plancher du comptage par interpolation (cycle 89)]] (prolonge le plancher du cycle 89 aux horaires qui ne peuplent pas toutes les étiquettes, sur les formules expansives et à un facteur log log n près, et lève l'obligation C-510 laissée ouverte par)
- précise : [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|Blocage · Pourquoi le comptage de 3-SAT s’arrête-t-il à un exposant en n/√log n, et que faudrait-il pour une garantie polynomiale en la longueur ?]] (précise la seconde contrainte du blocage : le nombre d'horaires distincts joue le rôle du nombre de points, constat absent de)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-07-resolution-codage-d-index-par-le-minrang|Résolution · Combien de bits un émetteur doit-il diffuser quand chaque récepteur connaît déjà une partie des données ?]] (applique la borne par ensemble sans cycle à des ensembles tirés d'un découpage aléatoire des horaires, emploi absent de)
- précise : [[1 - Fiches de fond/11-sat-sous-exponentiel|Compter les solutions de SAT en temps sous-exponentiel]] (borne, sur les formules expansives et dans le modèle de coût du manuscrit qui compte r·h·c lignes de mesure, ce que peut donner le choix des horaires dans le comptage par interpolation rappelé dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees.md`](../../../fiches/2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees.md)
