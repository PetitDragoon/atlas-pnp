---
aliases:
  - "Aucune matrice ne fait mieux : le plancher du comptage par interpolation (cycle 89)"
origine: "laboratoire"
releve: "2026-12-07"
source: "fiches/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation.md"
---

# Aucune matrice ne fait mieux : le plancher du comptage par interpolation (cycle 89)

Statut — Résultat nouveau candidat, niveau 3 pour l’encadrement du rang et pour le plancher du schéma (trois explorations concordantes, démonstration critiquée puis corrigée en version 2, audit accepté avec réserves, expérience exacte rejouée, cœur combinatoire compilé en Lean) ; niveau 2 pour les étiquettes partielles. Portée : un rang à support prescrit et un modèle de coût déclaré. Ne touche ni l’hypothèse du temps exponentiel elle-même, ni les algorithmes hors de ce modèle, ni P contre NP. Les quatre sources en PDF seulement ont été lues le 7 décembre au soir : aucune ne contient la borne ni le plancher (voir « Corrections »).  
Relevé — 2026-12-07  
Mots-clés — Mission Floki, cycle 89, comptage de 3-SAT, interpolation, mesures entières partagées, horaires, étiquettes, matrice admissible, rang de I − M, minrang, codage d’index, bloc triangulaire, sous-graphe acyclique, potentiel lipschitzien, distance de Hamming, queue binomiale, écart-type, partition en cliques, plancher, exposant, étiquettes partielles, anticoncentration, C-504, C-505, C-506, C-507, C-508, C-509, C-510, C-511  
Concepts — borne, comptage, asymptotique, coupure, verification, transfert

## Questions et réponses

**Peut-on baisser l’exposant du comptage par interpolation en choisissant une meilleure matrice de mesures ?** Non, pas dans le schéma où toutes les étiquettes sont peuplées. Pour toute matrice admissible, le nombre de mesures est au moins D·P[X − X′ ≥ R], une queue de type gaussien en R²/Q. L’exposant du schéma reste d’ordre n·(log log n)²/√log n, quel que soit le choix.

**Comment minore-t-on un rang sans connaître la matrice ?** On range des étiquettes selon une statistique simple de leurs horaires, le nombre de lettres prises dans une moitié de l’alphabet. Sur les étiquettes où cette statistique monte d’au moins R entre les deux horaires, toute matrice admissible est triangulaire à diagonale 1. Son rang vaut donc au moins leur nombre.

**Qu’est-ce qui reste ouvert ?** Le cas où les horaires ne peuplent qu’une partie des étiquettes. La borne ne s’y transporte pas telle quelle, et la question se ramène à une anticoncentration pour la loi uniforme sur un ensemble d’horaires équilibré.

## En mots simples

Un calcul est coupé en groupes qui s’échangent quelques nombres. On voulait savoir combien de nombres il faut échanger au minimum, quelle que soit la façon de s’y prendre. On classe les situations possibles d’après un compteur simple : si le compteur monte assez entre deux moments, la situation ne peut être déduite d’aucune de celles qui la précèdent dans le classement. Il faut donc un nombre échangé par situation de ce genre. Ces situations forment la queue d’une courbe en cloche : on ne peut les rendre rares qu’en laissant le compteur monter de plus d’un écart-type. C’est exactement la dépense que le schéma payait déjà. Changer de recette ne gagne donc qu’une constante.

## Ce qui a débloqué

- **Familles** — transformation, combinatoire
- **Sphère de départ** — complexité et algorithmes (comptage exact de SAT)
- **Transformation** — lire le nombre de mesures partagées comme le plus petit rang d’une matrice « identité moins M » à support prescrit, c’est-à-dire le minrang d’un graphe orienté sur les étiquettes
- **Sphère d’accueil** — information (codage d’index), algèbre (rang), probabilités (queues binomiales)
- **Outil** — borne du sous-graphe induit acyclique (Bar-Yossef 2011), rendue explicite par un potentiel 1-lipschitzien pour la distance de Hamming — ancrage : « Sur les étiquettes où cette statistique monte d’au moins R entre les deux horaires, toute matrice admissible est triangulaire à diagonale 1. »
- **Hypothèse qui rend l’outil applicable** — le support de M ne dépend que de la distance entre le second horaire d’une étiquette et le premier de l’autre — ancrage : « M[u, w] ≠ 0 entraîne |E(u, w)| ≤ R − 1 »
- **Forme d’obstacle levé** — il fallait une borne valable pour toutes les matrices, alors qu’on n’en connaissait qu’une famille — ancrage : « On voulait savoir combien de nombres il faut échanger au minimum, quelle que soit la façon de s’y prendre. »
- **Ce que l’outil ne donne pas** — la constante exacte de l’exposant ; le cas des étiquettes partielles ; rien hors du modèle de coût
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet (plancher d’un schéma déclaré, pas une séparation de classes)

## Résultat

Notations de l’[énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0089/spec.md) : r lettres, Q positions, étiquettes u = (a_u, d_u), D = r^{2Q}, N = r^Q, M admissible si M[u, w] ≠ 0 entraîne |E(u, w)| ≤ R − 1, où E(u, w) est l’ensemble des positions où a_w diffère de d_u ; c(r, Q, R) est le plus petit rang de I − M ; x = R²/Q. Les énoncés certifiés sont ceux de la section « Portée exacte » de l’[audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0089-audit.md).

**Le rang (question 1).**

- Pour toute matrice admissible, sur tout corps : rang(I − M) ≥ D·P[X − X′ ≥ R], avec X et X′ indépendantes de loi Bin(Q, ⌊r/2⌋/r) ([C-504](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-504)). En particulier c > 0,265·D dès que R ≤ √Q/4 : on ne peut pas avoir peu de mesures avec R sous l’écart-type.
- Sur les rationnels : c ≤ 2D·e^{−R²/(2Q)} sans condition. Le 1/8 du manuscrit (OpenAI 2026) devient 1/2. Pour √Q ≤ R ≤ Q : x/4 ≤ ln(D/c) ≤ 96,3·x ([C-505](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-505)).
- Valeurs exactes, sur tout corps : c(r, Q, 1) = N(N − 1)/2 ; c(2, Q, Q) = 1 ; c(2, 3, 2) = 8 ; c(2, 4, 3) = 10 ; 8 ≤ c(3, 2, 2) ≤ 9.
- La famille V₀ f(W₀) du manuscrit n’est pas optimale : elle donne 10 et 13 là où des partitions en cliques donnent 8 et 10 ([C-507](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-507)). Le gain possible porte sur la constante de l’exposant, encadrée asymptotiquement entre r²/(2(r² − 1)) et 1 pour r pair.

**Le plancher (question 2), dans le modèle de coût de l’énoncé** ([C-506](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-506)). Avec ℓ = log₂ n et λ = log₂ ℓ :

- pour toute matrice admissible et tout choix de r, Q et R : E ≥ n·min(1/50, ε₀(ℓ)) dès n ≥ 2^16, et E*(n) ≥ n·λ²/(4√ℓ) dès n ≥ 2^{2^27} ;
- sur les rationnels, un choix explicite donne E*(n) ≤ 4·n·λ²/√ℓ dès n ≥ 2^{2^16} ;
- donc E*(n) = Θ(n·(log log n)²/√log n), avec des constantes asymptotiques entre 1,67 et 3,53.

Les deux logarithmes de (log log n)² ont deux origines : le terme de mesures, qui force R²/Q à dépasser ln r, et le terme des données de Taylor, qui paie log(Q/R). Aux tailles accessibles, le plancher démontré est faible : il reste à 1/50 jusqu’à ℓ ≈ 2^27.

**Les étiquettes partielles (question 3, résultat partiel).** Pour X = K × K : la borne par potentiel se transporte pour une statistique lipschitzienne sur K ; elle donne une valeur exacte quand K est formé de grappes ; pour r ≥ 3, K équilibré et R ≤ ½√(Q(1 − 2/r)), c_X ≥ (1 − 2/r)|K|²/(16Q) ([C-508](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-508)). Le transport normalisé est réfuté en des points isolés : 1/36 contre 9/256 pour une tranche, zéro pour une boule quand r = 2 ([C-509](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-509)).

## Ce qui manque encore

Une anticoncentration pour la loi uniforme sur un ensemble d’horaires équilibré : une fonction lipschitzienne sur K dont les écarts dépassent R avec probabilité au moins e^{−κR²/Q} ([C-510](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-510)). Si elle existe toujours, aucun choix d’horaires ne lève le plafond sur le nombre de points, et la voie par interpolation est fermée à cet ordre. Si un K équilibré y échappe, il ouvre un exposant meilleur.

Restent aussi ouverts : la constante exacte de l’exposant ; c(3, 2, 2), qui vaut 8 ou 9 ; la décroissance de c en caractéristique 2 (Plotkin 1960 borne la seule construction par codes).

- Familles : probabilités, combinatoire · sphère de départ : complexité et algorithmes · sphère visée : probabilités (concentration et anticoncentration), combinatoire et graphes (codes, designs).

## Comment le cycle s’est déroulé

- **Protocole 2.** C est parti de l’énoncé seul, scellé, en parallèle du bibliothécaire. Les trois explorateurs ont trouvé le même mécanisme, le bloc triangulaire par potentiel ; seul C n’avait aucun indice. Usage de l’idée de C : retenue.
- **Le contradicteur** n’a trouvé ni étape fausse ni constante fausse. Son objection majeure visait l’énoncé de la direction, qui avait recopié les paramètres du manuscrit sans leurs constantes ([C-511](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-511)) : la majoration a alors été démontrée dans le modèle, et le résultat ne dépend plus du manuscrit.
- **Le rédacteur** a relevé et réparé une erreur d’un explorateur, sans effet sur la conclusion.
- **L’auditeur** a refait les constantes, rejoué l’expérience et recompilé le Lean ; ses six réserves sont dans l’[errata](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0089-v2-errata.md). Une seule vise une affirmation fausse, accessoire, restreinte depuis aux rationnels.
- **Lean** vérifie le cœur combinatoire et l’injectivité d’un bloc triangulaire, pas le passage au rang ni la chaîne du plancher.

## Ce que le carnet savait déjà

Le [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|cadrage de la route]] avait nommé les deux contraintes et proposé la lecture en minrang, avec une borne par ensembles indépendants, non auditée. Les requêtes du cycle sont dans le dépôt [`litterature`](../../../laboratoire/02_LITERATURE/CYC-0089-litterature.md) (six par les mots, quatre par le sens), dans la [carte](../../../laboratoire/01_PROBLEM/cycle-0089/carte.md) et dans la [seconde recherche](../../../laboratoire/02_LITERATURE/CYC-0089-recherche-c.md) avec les mots de C (sept par les mots, trois par le sens). Le carnet ne contenait ni le bloc triangulaire par potentiel, ni l’ordre exact du plancher, ni rien sur les étiquettes partielles. Antériorité externe : aucun travail publié trouvé n’encadre ce rang ; Dias 2026 borne une seule ligne de mesure et Majdoddin 2026 traite une autre classe.

## Provenance, coûts et limites

- **Rôles**, tous des agents Claude Opus distincts, sauf la direction : explorateur C, bibliothécaire, explorateurs A et B, rédacteur, contradicteur, formaliseur, auditeur. Huit appels sur un plafond de neuf ; la seconde recherche a été faite par la direction.
- **Coûts mesurés.** C : 133 360 tokens. Bibliothécaire : 213 384. A : 182 696. B : 238 786. Rédacteur, deux passes : 377 957 (compteur affiché après la seconde passe, lu comme un cumul). Formaliseur : 158 035. Contradicteur : 210 360. Auditeur : 290 309. Total : 1 804 887 tokens, au-dessus de l’enveloppe annoncée de 1,1 à 1,2 million. La consommation de la direction n’est pas mesurée.
- **Une même famille de modèles** a produit toutes les pièces : biais commun possible. Un regard extérieur reste à prévoir.
- **Sources en PDF seulement** : les exposés d’O’Donnell 2026 et de Kintali 2026, la fin de Majdoddin 2026 et l’original de Bar-Yossef 2011 ont été lus après la clôture, par recherche de termes et lecture des passages trouvés ([dossier P](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-07/P-lecture-des-quatre-pdf.md)).
- **Lemmes cités, non redémontrés** : McDiarmid 1989 pour le plafond des ensembles indépendants ; l’intégrale de Gauss pour la forme à petit R.

## Corrections

- **7 décembre 2026 au soir, lead de la route, après téléchargement autorisé par l’auteur du carnet.** La réserve de nouveauté est levée pour les quatre sources en PDF : aucune ne donne de borne inférieure sur le nombre de mesures ni de plancher de l’exposant. Trois attributions sont à préciser. Le principe du bloc triangulaire est publié pour des entrées binaires : Bar-Yossef 2011, théorème 3 ; sa version linéaire sur un corps quelconque, que le cycle emploie, n’y est pas énoncée et reste redémontrée ici. Le théorème 8 du même article est une somme directe pour le coût en information : c’est un analogue de la version par blocs, pas le même énoncé (précision du même soir, après lecture complète de l’article). La formule « rang de la correction = nombre de motifs où le polynôme n’égale pas la parité », reprise dans la proposition 10 du cycle, est déjà dans l’exposé d’O’Donnell 2026. Majdoddin 2026 ne traite pas les mesures de la voie par interpolation. L’apport du cycle reste l’application : le potentiel lipschitzien sur le graphe des horaires, l’encadrement du rang, le plancher et la majoration dans le modèle. Le registre garde le texte d’origine des justifications de C-504 à C-506, écrit avant cette lecture. [Dossier P](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-07/P-lecture-des-quatre-pdf.md) · Fiches des quatre documents : [[2 - Constatations du laboratoire/2026-12-07-resolution-codage-d-index-par-le-minrang|Bar-Yossef 2011]], [[2 - Constatations du laboratoire/2026-12-07-resolution-eth-vue-comme-un-permanent-creux|O’Donnell 2026]], [[2 - Constatations du laboratoire/2026-12-07-resolution-eth-preuve-simplifiee-par-remplacement-spectral|Kintali 2026]], [[2 - Constatations du laboratoire/2026-12-07-resolution-seuils-et-limites-de-la-contraction-pour-3-sat|Majdoddin 2026]]
- **8 décembre 2026, lead de la route.** La question laissée ouverte ici ([C-510](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-510)) est traitée par le [[2 - Constatations du laboratoire/2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees|cycle 93]]. L’anticoncentration demandée est démontrée, avec κ = 12 pour R ≤ Q/12. Mais elle ne décidait pas la question : sans étiquettes toutes peuplées, le nombre de points n’est plus plafonné, et c’est le nombre d’horaires distincts qui compte. Le plancher tient pour les horaires libres, à un facteur log log n près ; la phrase « si un K équilibré y échappe, il ouvre un exposant meilleur » est donc à lire dans cette limite.
- **10 décembre 2026, lead de la route.** Le [[2 - Constatations du laboratoire/2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers|cycle 95]] précise la portée du plancher de cette fiche : il vaut dans le modèle de coût du cycle, qui compte r·h·c lignes de mesure comme le manuscrit. Dans le modèle publié de Dias et Lima, le schéma emploie au plus min(n, r·h·c) lignes, et ce plancher n’y est pas un plancher de coût ([C-546](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-546)). Le titre « aucune matrice ne fait mieux » se lit dans le modèle du manuscrit. L’encadrement du rang c(r, Q, R) ne change pas.

## Pièces

[Énoncé](../../../laboratoire/01_PROBLEM/cycle-0089/spec.md) · [Carte](../../../laboratoire/01_PROBLEM/cycle-0089/carte.md) · [Littérature](../../../laboratoire/02_LITERATURE/CYC-0089-litterature.md) · Explorations [A](../../../laboratoire/03_EXPLORATION/CYC-0089-A.md), [B](../../../laboratoire/03_EXPLORATION/CYC-0089-B.md), [C](../../../laboratoire/03_EXPLORATION/CYC-0089-C.md) · [Confrontation](../../../laboratoire/03_EXPLORATION/CYC-0089-confrontation.md) · [Démonstration, version 2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0089-v2.md) et [version 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0089.md) · [Critique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0089-critique.md) · [Réponse](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0089-reponse.md) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0089-audit.md) · [Errata](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0089-v2-errata.md) · [Expérience](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0089-experience.md) · [Lean](../../../laboratoire/06_LEAN/CYC-0089/formalisation.md) · [Lecture des quatre PDF](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-07/P-lecture-des-quatre-pdf.md) · Registre : [C-504 à C-511](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-504)

## Liaisons

- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-07-resolution-codage-d-index-par-le-minrang|Résolution · Combien de bits un émetteur doit-il diffuser quand chaque récepteur connaît déjà une partie des données ?]] (s'appuie sur la borne du sous-graphe induit acyclique, redémontrée en version linéaire sur tout corps par un bloc triangulaire, de)
- résout : [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|Blocage · Pourquoi le comptage de 3-SAT s’arrête-t-il à un exposant en n/√log n, et que faudrait-il pour une garantie polynomiale en la longueur ?]] (résout les points (a) et (b) de la question T2 du cadrage : toute matrice admissible demande au moins D·P[X − X′ ≥ R] mesures, et l'exposant du schéma vaut Θ(n(log log n)²/√log n) dans son modèle, au-delà de la borne par A × D que proposait sans audit)
- précise : [[2 - Constatations du laboratoire/2026-12-07-resolution-eth-preuve-simplifiee-par-remplacement-spectral|Résolution · Peut-on décider 3-SAT avec un exposant aussi petit qu’on veut par une seule déformation à paramètre fixé ?]] (borne le nombre de mesures du remplacement spectral : pour tout f de degré au plus R − 1, la matrice V f(W) est admissible au sens du cycle 89 (lemme 3.3), donc c ≥ rang(I − A) ≥ D·P[X − X′ ≥ R], et le plus petit rang possible est au plus 2D·e^{−R²/(2Q)} sur les rationnels, contre la borne en R²/(8Q) du lemme 3.2 de)
- précise : [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation|Résolution · Peut-on compter les solutions d’une formule à clauses courtes en temps sous-exponentiel ?]] (précise le schéma par mesures du manuscrit : dans son modèle de coût, étiquettes toutes peuplées, aucune matrice admissible ni aucun choix de r, Q, R ne baisse l'exposant n(log log n)²/√log n de plus qu'un facteur constant, optimalité absente de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation.md`](../../../fiches/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation.md)
