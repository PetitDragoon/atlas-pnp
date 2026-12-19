---
aliases:
  - "Famille 115 · Tirer et compter des tableaux à marges imposées"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-115/README.md"
---

# Famille 115 · Tirer et compter des tableaux à marges imposées

Statut — Appui direct au modèle de glace des cycles 16 et 20. Aucun appui établi à une conclusion générale sur P contre NP.  
Relevé — 2026-11-28  
Mots-clés — tableaux de contingence, marges, capacités par case, tirage uniforme, comptage approché, flots entiers  
Concepts — uniforme, comptage, decision, restriction, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 26)

## Questions et réponses

**Comment donner exactement la même chance à chaque tableau dont les sommes de lignes et de colonnes sont fixées ?** À marges fixées et sans plafond individuel, une correction rare donne à tous les tableaux exactement la même probabilité. Avec un plafond par case, le second donne une estimation relative du nombre de tableaux et décide exactement si l’ensemble est vide.

**Comment un tableau de contingence à capacités encode-t-il exactement une orientation de glace ?** Une ligne par liaison a somme un et une colonne par site a somme deux. Une case de capacité un permet que la flèche arrive à cette extrémité. Toutes les autres cases ont capacité zéro.

**Pourquoi un tableau uniforme à marges fixées ne reproduit-il pas le tirage d’un modèle des deux lampes ?** Avec les quatre marges égales à quatre, cinq tableaux sont possibles. Les clauses déterminent lequel correspond au montage et peuvent donner une probabilité de double allumage nulle ou égale à 1/8 sous le tirage de modèles.

## En mots simples

Des tableaux différents peuvent donner les mêmes totaux par ligne et par colonne. Pour tirer chacun avec la même chance, même un petit biais doit être corrigé. Dans le cas sans plafond, un second tirage très rare compense exactement ce biais, ce qui borne le temps moyen. Si certaines cases ont un plafond, elles peuvent éliminer des tableaux malgré des totaux inchangés. Le second calcul vérifie d’abord qu’un tableau existe puis estime combien il en reste.

## Ce qui a débloqué

- **Familles** — probabilités, approximation
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — M1 corrige le tirage sur la branche rare (§ 6). Pour les cases plafonnées, M2 établit la faisabilité par un flot puis estime les rapports entre sommes de poids au cours du refroidissement (§§ 2 et 7).
- **Sphère d’accueil** — probabilités
- **Outil** — Corriger la loi approchée par une énumération sur une branche rare. — ancrage : « Une branche très rare énumère les tableaux et corrige le biais de l’algorithme approché. »
- **Hypothèse qui rend l’outil applicable** — Le tirage exact traite des marges de même total sans plafond individuel ni case interdite. — ancrage : « Pour toutes marges de longueurs \(m,n\) et de même total \(N\), sans plafond individuel ni case interdite, M1 établit deux garanties avec des bits aléatoires indépendants et équitables. »
- **Forme d’obstacle levé** — Supprimer le biais du tirage tout en bornant son coût moyen. — ancrage : « Dans le cas sans plafond, un second tirage très rare compense exactement ce biais, ce qui borne le temps moyen. »
- **Ce que l’outil ne donne pas** — Dans le transfert aux clauses, les marges seules laissent possibles des tableaux aux verdicts différents.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultats des deux manuscrits

Un tableau de contingence est une matrice d’entiers positifs ou nuls dont on impose les sommes par ligne et par colonne, appelées *marges*. Plusieurs tableaux peuvent avoir les mêmes marges. M1 donne à chacun la même probabilité d’être tiré. M2 estime combien il en reste lorsqu’on impose aussi un plafond à chaque case. Dans les deux textes, les nombres sont écrits en binaire et les deux dimensions peuvent varier.

**M1 — Tirage uniforme exact.** Pour toutes marges de longueurs \(m,n\) et de même total \(N\), sans plafond individuel ni case interdite, M1 établit deux garanties avec des bits aléatoires indépendants et équitables. Pour tout entier \(k\geq1\), le premier algorithme rend un tableau admissible avec une erreur en variation totale d’au plus \(2^{-k}\), en temps polynomial en \(m,n,\log(N+1),k\) sur chaque exécution. Le second donne à chaque tableau exactement la probabilité \(1/|\Omega|\), où \(\Omega\) est l’ensemble admissible. Il termine presque sûrement et son temps est polynomial en \(m,n,\log(N+1)\) **en espérance**. Une branche très rare énumère les tableaux et corrige le biais de l’algorithme approché. Les polynômes valent pour toutes les marges, y compris celles qui comportent des zéros. [M1, p. 1, théorème 1.1, et p. 29–30, théorème 6.4 et sa preuve]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Uniform-Sampling-of-Contingency-Tables-with-Arbitrary-Margins-September-24-2026/main.pdf)

**M2 — Comptage approché avec plafonds.** Pour \(m,n\geq1\), des marges de même total et des capacités entières \(b_{ij}\geq0\), soit \(Z\) le nombre de tableaux satisfaisant \(0\leq X_{ij}\leq b_{ij}\). Une capacité nulle interdit la case. Pour tous rationnels \(0<\varepsilon,\delta<1\), un même algorithme rend un rationnel \(\widehat Z\geq0\) tel que
\[
\Pr\!\left[(1-\varepsilon)Z\leq\widehat Z\leq(1+\varepsilon)Z\right]\geq1-\delta.
\]
Son coût sur **chaque exécution** est polynomial en \(L,1/\varepsilon,\log(1/\delta)\), où \(L\) comprend toute l’entrée binaire, paramètres de précision inclus. C’est un schéma d’approximation probabiliste entièrement polynomial (FPRAS), sans oracle. Un test déterministe de flot détecte d’abord les instances vides, qui rendent toujours zéro. Sur une instance réalisable, un échec de l’estimation peut aussi rendre zéro. Pour les flots entiers à bornes finies d’un réseau orienté explicite, M2 donne également un tirage toujours admissible lorsque l’ensemble est non vide, d’erreur en variation totale au plus \(\tau\) et de coût polynomial en \(L,1/\tau\), pour tout rationnel \(0<\tau<1\). [M2, p. 1, théorème 1.1, p. 5, §2, p. 41–42, §§7.3–7.4, et p. 43, corollaire 8.1]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-FPRAS-for-Cell-Bounded-Contingency-Tables-September-24-2026/main.pdf)

## Transfert à la glace

**Fait du laboratoire.** Chaque liaison porte une flèche et chaque site doit en recevoir exactement deux. Le cycle 16 décide par flot si les observations admettent un prolongement. En période deux, le cycle 20 distingue deux choix pour la liaison 16 que la propagation locale et les six contrôles de tranche acceptent tous les deux. [Critère de flot du cycle 16](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0016-audit.md) · [[2 - Constatations du laboratoire/2026-11-28-glace-apres-propagation|Témoin du cycle 20]]

**Inférence de transfert.** Prenons une ligne par liaison et une colonne par site. Plaçons un \(1\) dans la colonne du site où arrive la flèche. Chaque ligne a pour somme \(1\), chaque colonne pour somme \(2\). Les seules cases de capacité \(1\) sont les extrémités encore autorisées par l’observation, toutes les autres ont capacité \(0\). Tout tableau admissible restitue ainsi une orientation complète unique. Cette bijection de taille polynomiale applique le FPRAS de M2 au nombre de prolongements. En orientant les arcs d’incidence des liaisons vers les sites, les mêmes choix forment un flot de bilans respectifs \(+1\) et \(-2\), auquel s’applique aussi le tirage approché du corollaire 8.1. Les cases interdites sont indispensables à cette traduction. M2 situe d’ailleurs le cas des capacités \(0/1\) parmi les cas déjà connus [M2, p. 2, §1.1].

**Test recalculé.** Sur les 32 liaisons et 16 sites de période deux, j’ai recompté les tableaux ligne par ligne en conservant les quotas d’entrée de chaque site. Les observations `0=0, 4=1, 8=1, 12=0` donnent **16** tableaux. Ajouter `16=0` en conserve **16** et ajouter `16=1` en laisse **0**. Le zéro se vérifie aussi sur la coupe indiquée par le laboratoire. Cinq flèches en sortent déjà et seules trois peuvent encore y entrer, soit au moins \(5-3=2\) sorties nettes quand l’équilibre en exige zéro. [Mesures du cycle 20](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0020-glace.json) · [Réponse au contre-examen](../../../laboratoire/01_PROBLEM/cycle-0020/reponse.md)

## Limite pour P contre NP

**Fait du laboratoire.** Dans le cycle 18, une formule à \(n\) variables ayant \(s\) solutions produit deux lampes équilibrées. En posant \(q=2^n\), le tableau des effectifs de leurs modèles complets a pour lignes \((s,q-s)\) et \((q-s,s)\). Décider si les deux lampes peuvent être allumées revient à décider si \(s>0\). [Preuve du cycle 18](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Contre-lecture du transfert.** Pour \(n=2\), les quatre marges valent \(4\). Elles admettent exactement cinq tableaux, un pour chaque valeur diagonale de \(0\) à \(4\). M1 tire chacun avec probabilité \(1/5\) et M2 estime le nombre de ces tableaux. Or les clauses sélectionnent **un** tableau particulier. Selon que \(s=0\) ou \(s=1\), un modèle complet uniforme du montage allume les deux lampes avec probabilité \(0\) ou \(1/8\), à marges identiques. Pour obtenir un décideur à partir de M2, il faudrait traduire les clauses en capacités de taille polynomiale dont la faisabilité équivaut à \(s>0\). Aucun des deux manuscrits ne fournit cette traduction.

**Portée des contrôles.** Les textes paginés `M1.txt` et `M2.txt` ont servi au relevé des quantificateurs et à la contre-lecture des preuves citées. La pagination concorde avec les 31 et 47 pages des PDF. Les pages 1 et 29 de M1 et les pages 1, 5, 8 et 43 de M2 ont aussi été lues sur des rendus à 200 dpi pour vérifier les formules et les bornes. Les recalculs portent sur les deux exemples ci-dessus. Les algorithmes généraux des prépublications n’ont pas été reproduits. L’index officiel `formalization.yaml` fourni ne répertorie de déclaration Lean pour aucun des deux résultats. Aucune compilation par un tiers n’est attestée ici et aucune compilation locale n’a été effectuée. Cette contre-lecture par un seul lecteur a une portée distincte d’un audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages où chacun emploie ces travaux. [M1, p. 30–31](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Uniform-Sampling-of-Contingency-Tables-with-Arbitrary-Margins-September-24-2026/main.pdf#page=30) · [M2, p. 46–47](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-FPRAS-for-Cell-Bounded-Contingency-Tables-September-24-2026/main.pdf#page=46)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Aldous et Fill, *Reversible Markov chains and random walks on graphs* | 2002 | M1, réf. 1, p. 11 · Compare le flot d’une demande signée à son énergie sur un réseau fini. <br> M2, réf. 1, p. 27 · Coût moyen du retour à l’ensemble sur lequel la chaîne est observée. | à verser |
| Brändén et Huh, *Lorentzian polynomials* | 2020 | M1, réf. 3, p. 7 · Signature à une direction positive employée pour étudier la sommation de paires équilibrées. <br> M2, réf. 5, p. 16 · Stabilité des signatures quadratiques sous spécialisation. | à verser |
| Dyer et al., *Sampling contingency tables* | 1997 | M1, réf. 10, p. 16 · Coordonnées remises à l’échelle et densité adoucie pour échantillonner une table. <br> M2, réf. 13, p. 28 · Grille, changement d’échelle et contraintes adoucies pour le calcul des poids. | à verser |
| Göbel et al., *Perfect sampling from rapidly mixing Markov chains* | 2024 | M1, réf. 11, p. 29 · Mélange résiduel rare qui corrige le biais d’une loi approchée et rend le tirage exactement uniforme. | à verser |
| Leindler, *On a certain converse of Hölder’s inequality, II* | 1972 | M1, réf. 13, p. 19 · Interpolation intégrale sur des boîtes, démontrée dans la forme requise. <br> M2, réf. 20, p. 30 · Donne l’inégalité d’interpolation des intégrales sur des boîtes finies. | à verser |
| Morris, *Improved bounds for sampling contingency tables* | 2002 | M1, réf. 14, p. 16 · Arrondi dans le polytope agrandi pour relier échantillonnage et coordonnées discrètes. <br> M2, réf. 21, p. 28 · Arrondi géométrique des points du polytope agrandi. | à verser |
| Prékopa, *On logarithmic concave measures and functions* | 1973 | M1, réf. 15, p. 19 · Interpolation log-concave après intégration, utilisée pour contrôler les masses des boîtes. <br> M2, réf. 24, p. 30 · Préserve la log-concavité dans le calcul des intégrales du modèle géométrique. | à verser |
| Chen et al., *Faster FPRAS for the permanent via restricted Poincaré inequalities and coupled flows* | 2026 | M2, réf. 7, p. 25 · Contrôle de variance restreint pour les fréquences des types de défaut. | à verser |
| Cryan et al., *Approximately counting integral flows and cell-bounded contingency tables* | 2010 | M2, réf. 9, p. 5 · Capacités resserrées et forêt couvrante de capacité maximale pour représenter les flots entiers. | à verser |
| Edmonds et Karp, *Theoretical improvements in algorithmic efficiency for network flow problems* | 1972 | M2, réf. 14, p. 5 · Teste la faisabilité par les plus courts chemins augmentants avec un nombre polynomial d’augmentations. | à verser |
| Jerrum et al., *A polynomial-time approximation algorithm for the permanent of a matrix with nonnegative entries* | 2004 | M2, réf. 17, p. 35 · Ajuste le poids des défauts au cours du refroidissement. | à verser |
| Jerrum et al., *Random generation of combinatorial structures from a uniform distribution* | 1986 | M2, réf. 18, p. 44 · Convertit les nombres de complétions en probabilités conditionnelles pour tirer un flot admissible. | à verser |
| OpenAI, *Approximate counting of common bases of two matroids* | 2026 | M2, réf. 22, p. 20 · Adapte le transport sur les paires et l’analyse des retours de la chaîne de comptage des bases communes. | [[3 - Veille OpenAI Math/openai-math-114\|Fiche du carnet]] |
| OpenAI, *Exact Uniform Sampling of Contingency Tables with Arbitrary Margins* | 2026 | M2, réf. 23, p. 8 · Reprend de M1 la sommation équilibrée et la décomposition laminaire, ici étendues aux paires de largeur un. | [[3 - Veille OpenAI Math/openai-math-115\|Fiche du carnet]] |

## Liaisons

- compare : [[3 - Veille OpenAI Math/openai-math-113|Famille 113 · Compter les couplages parfaits et borner leur entropie]] (compare les tableaux à capacités binaires aux sous-graphes à degrés prescrits de)

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-115/README.md`](../../../fiches/openai-math-115/README.md)
