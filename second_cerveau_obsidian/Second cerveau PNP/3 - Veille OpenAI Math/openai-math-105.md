---
aliases:
  - "Famille 105 · Distinguer un jeu entièrement satisfaisable d’un jeu de faible valeur"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-105/README.md"
---

# Famille 105 · Distinguer un jeu entièrement satisfaisable d’un jeu de faible valeur

Statut — Appui à deux étapes déjà démontrées, la projection du cycle 36 et la normalisation du cycle 29  
Relevé — 2026-11-28  
Mots-clés — jeux de projection, complétude parfaite, difficulté d’approximation, fibres, clauses  
Concepts — promesse, decision, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 25)

## Questions et réponses

**Comment garantir que chaque réponse a exactement deux antécédents tout en distinguant un jeu entièrement satisfaisable d’un jeu où presque toutes les contraintes doivent échouer ?** Effacer une seule direction binaire fait fusionner au plus deux sorties réalisables. Le manuscrit complète ensuite les fibres trop petites et remplace les poids par des copies d’arêtes. Ces deux opérations conservent une solution parfaite et leur coût dans le cas négatif est borné.

**Combien de valeurs de garde réalisent chaque couple visible dans le test de projection du cycle 36 ?** Pour les couples 00, 01, 10 et 11, les nombres sont deux, un, un et deux. La projection qui efface la garde couvre ainsi les quatre couples.

**Quand oublier la garde changerait-il le verdict dans le contexte ?** Pour les couples visibles mixtes 01 et 10, la garde doit valoir un. Si le contexte la lit, la projection sur les seuls deux ports perd cette contrainte.

## En mots simples

Chaque question doit recevoir une réponse qui convienne à toutes les questions voisines. Pour une liaison donnée, on veut que chaque réponse d’un côté ait exactement deux réponses compatibles de l’autre. En combinant naïvement deux liaisons, on en obtiendrait quatre. La preuve retient seulement les sorties réalisables et efface un seul choix binaire, puis complète les groupes trop petits. Elle garde ainsi toutes les liaisons satisfaites dans le cas favorable et borne la fraction que l’on peut satisfaire dans l’autre.

## Ce qui a débloqué

- **Familles** — réduction, construction
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Projeter les sorties réalisables en effaçant une seule direction binaire avant de compléter les fibres. — ancrage : « Effacer une direction binaire dans leur sortie fait fusionner au plus deux valeurs réalisables. »
- **Hypothèse qui rend l’outil applicable** — Prendre comme réponses légales uniquement des valeurs qui peuvent être réalisées conjointement. — ancrage : « Le manuscrit construit plutôt des questions dont les réponses légales sont les valeurs conjointement réalisables de plusieurs fonctions. »
- **Forme d’obstacle levé** — Obtenir des fibres de taille exactement deux tout en gardant la valeur parfaite du cas satisfaisable. — ancrage : « Les auteurs complètent ensuite les fibres jusqu’à deux et convertissent les poids en nombres entiers de copies des arêtes. Chacune de ces opérations ajoute au plus $\delta/3$ à la borne sur la valeur et conserve la complétude parfaite. »
- **Ce que l’outil ne donne pas** — Dans le transfert local, vérifier la projection suppose la table de valeurs déjà connue.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Travaux antérieurs employés

Liste établie d’après la bibliographie et les passages d’emploi de M1, des trois entrées du § 2 à l’analyse d’accord des § 4–7, ainsi que des déductions de la p. 4. [Liste complète des 17 travaux](../../../laboratoire/02_LITERATURE/openai-math-105-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Irit Dinur, *The PCP theorem by gap amplification* | 2007 | M1, p. 5. Le théorème de vérification à complétude parfaite donne un jeu initial dont les formules satisfaisables passent tous les tests. [M1, réf. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Perfect-completeness-for-2-to-1-games-September-23-2026/paper.pdf#page=51) | à verser |
| Irit Dinur et David Steurer, *Analytical approach to parallel repetition* | 2014 | M1, p. 6. La répétition du jeu de projection abaisse la valeur négative sans détruire la complétude parfaite. [M1, réf. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Perfect-completeness-for-2-to-1-games-September-23-2026/paper.pdf#page=51) | à verser |
| Subhash Khot, Dor Minzer et Muli Safra, *Pseudorandom sets in Grassmann graph have near-perfect expansion* | 2023 | M1, p. 8. L’expansion des sous-espaces donne la tranche dense qui contraint une table souvent en accord après une modification de rang un. [M1, réf. 20](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Perfect-completeness-for-2-to-1-games-September-23-2026/paper.pdf#page=52) | à verser |
| Boaz Barak, Pravesh K. Kothari et David Steurer, *Small-set expansion in shortcode graph and the 2-to-2 conjecture* | 2019 | M1, p. 8–10. La carte matricielle et la moyenne sur les fibres rendent cette conclusion utilisable sur les tables de la preuve. [M1, réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Perfect-completeness-for-2-to-1-games-September-23-2026/paper.pdf#page=51) | à verser |
| Yumou Fei, Dor Minzer et Shuo Wang, *On the hardness of 4-to-1 games with perfect completeness* | 2026 | M1, p. 16, 21 et 35. L’échantillonnage conditionné et le passage de l’accord de restrictions à une forme de rang borné sont adaptés aux sous-arbres indépendants. [M1, réf. 12](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Perfect-completeness-for-2-to-1-games-September-23-2026/paper.pdf#page=52) | à verser |
| Subhash Khot et Muli Safra, *A two-prover one-round game with strong soundness* | 2013 | M1, p. 21. Le prélèvement de coordonnées sous conseil partagé garde la loi projetée proche de la loi initiale. [M1, réf. 22](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Perfect-completeness-for-2-to-1-games-September-23-2026/paper.pdf#page=52) | à verser |

## Ce que démontre le manuscrit

Dans un jeu de projection, on choisit une réponse par sommet d’un graphe biparti. Chaque arête porte une table qui traduit la réponse de gauche en une réponse de droite. L’arête est satisfaite si cette traduction donne la réponse choisie au sommet de droite. La **valeur** du jeu est la plus grande proportion d’arêtes qu’un même choix de réponses puisse satisfaire. Dans un jeu **2-à-1**, chaque réponse de droite a exactement deux antécédents dans la table de chaque arête incidente. Même si chaque table est simple, les choix doivent convenir simultanément à toutes les arêtes. [M1, p. 1, introduction]

**M1**, seul manuscrit de la famille, établit que, pour tout rationnel fixé $0<\delta<1$, il existe un entier $q=q(\delta)\ge 2$ et une réduction déterministe de 3-SAT vers ces jeux, avec $2q$ réponses possibles à gauche et $q$ à droite. Une formule satisfaisable donne un jeu de valeur exactement 1. Pour une formule insatisfaisable, tout étiquetage satisfait au plus une fraction $\delta$ des occurrences. La liste d’arêtes est explicite, non vide et non pondérée. Deux arêtes entre les mêmes sommets peuvent porter des tables différentes. Le temps est polynomial en la longueur binaire de la formule, avec des constantes et un degré qui peuvent dépendre de $\delta$. [M1, p. 1, théorème 1.1] [Prépublication OpenAI du 23 septembre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Perfect-completeness-for-2-to-1-games-September-23-2026/paper.pdf)

Pourquoi la condition « exactement deux » demande-t-elle un argument ? Répéter deux fois une table 2-à-1 donne quatre antécédents à chaque paire de réponses. Le manuscrit construit plutôt des questions dont les réponses légales sont les valeurs conjointement réalisables de plusieurs fonctions. Effacer une direction binaire dans leur sortie fait fusionner au plus deux valeurs réalisables. Un modèle de la formule détermine une réponse cohérente à toutes les questions. Dans le cas insatisfaisable, l’analyse d’accord sur plusieurs niveaux d’un arbre borne la valeur du jeu préliminaire à moins de $\delta/3$. Les auteurs complètent ensuite les fibres jusqu’à deux et convertissent les poids en nombres entiers de copies des arêtes. Chacune de ces opérations ajoute au plus $\delta/3$ à la borne sur la valeur et conserve la complétude parfaite. [M1, p. 1, introduction, p. 3, aperçu, p. 15, lemme 3.5 et proposition 3.6, p. 49, proposition 8.1 et §8.3, p. 50, §8.4]

## Ce qui s’applique au laboratoire

**Cycle 36 · Oublier la garde.** Les agents ont établi qu’un triplet formé d’une garde $g$ et de deux attaches $a,b$ se prolonge au bloc exactement quand $g=1$ ou $a=b$. Ils ont retrouvé cette relation en projetant les deux tranches de la garde, puis vérifié qu’elle permet de remplacer le bloc dans tout contexte qui ignore ses variables privées. [Rapport du cycle 36](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0036.md)

**Transfert.** On peut appliquer exactement le raisonnement du lemme 3.5 à cette table. Les valeurs réalisées sont les triplets admis. La projection efface $g$ et conserve $(a,b)$. Pour les couples $00,01,10,11$, les nombres de valeurs de garde admises sont respectivement **2, 1, 1, 2**. Les six triplets couvrent donc les quatre couples. Pour $01$ et $10$, seul $g=1$ convient. Oublier la garde sans enregistrer cette dépendance ferait perdre l’information nécessaire au contexte qui observe $g$. Cette vérification porte sur les valeurs visibles distinctes, indépendamment du nombre de prolongements aux variables internes. Le lemme fournit un contrôle de la projection une fois la table connue. La découverte de la garde dans les clauses et son coût restent couverts par la preuve locale. [M1, p. 15, lemme 3.5] [Démonstration du cycle 36](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0036.md)

**Cycle 29 · Mettre les clauses sur trois variables distinctes.** La preuve locale de difficulté commence par cette normalisation avant de recopier les clauses sur les ports du cercle. La preuve du théorème 2.1 de M1 donne le même remplacement et précise son effet sur les violations. Pour une clause non tautologique de largeur $k\le3$, une fois les répétitions éliminées, ajouter $3-k$ variables fraîches propres à cette occurrence et écrire les $2^{3-k}$ choix de signes. Si la clause est vraie, toutes les clauses produites sont vraies. Si elle est fausse, tout réglage des nouvelles variables viole **exactement une** clause produite. Pour une clause unité fausse, par exemple, les quatre réglages des deux variables fraîches écartent chacun une clause différente. Le contrôle justifie l’étape locale, y compris les huit signes de la clause vide. La réduction par paires de lampes qui prolonge ensuite les réglages au cercle demeure celle du laboratoire. [M1, p. 5–6, preuve du théorème 2.1] [Démonstration du cycle 29, §4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0029.md)

**Verdict.** La prépublication fournit deux vérifications précises déjà utilisables dans les preuves locales. Sa réduction vers les jeux 2-à-1 établit une difficulté d’approximation. Elle laisse ouverte la décision polynomiale de SAT et conserve aux deux cycles leur portée antérieure.

**Contrôles effectués.** Lecture ciblée du texte paginé, de l’aperçu et des passages cités, puis contrôle sur les rendus à 200 ppp des extraits des pages PDF 1, 6, 15, 49 et 50. La contre-lecture a distingué la fibre du quotient sur toutes les sorties de sa restriction aux sorties réalisables, ainsi que le seuil final inclusif du seuil préliminaire strict. Une énumération a reproduit les quatre cardinalités du cycle 36 et le nombre de clauses violées pour chaque largeur de zéro à trois et chaque réglage des variables fraîches. L’index fourni classe M1 comme article, sans entrée Lean associée relevée. La preuve d’accord des sections 4 à 7 n’a pas été reproduite. Ces contrôles ont été effectués par un seul lecteur, sans audit indépendant.

## Liaisons

- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-03-resolution-pcp-par-amplification-de-l-ecart|Résolution · Peut-on démontrer le théorème PCP sans polynômes de bas degré, en amplifiant pas à pas l’écart d’un problème de contraintes ?]] (s'appuie sur le théorème PCP, qui fournit le jeu initial à complétude parfaite, établi dans)

## Liens Obsidian

- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-105/README.md`](../../../fiches/openai-math-105/README.md)
