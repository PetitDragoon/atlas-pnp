---
aliases:
  - "Famille 111 · Choisir dans un matroïde face à un adversaire qui connaît tous les tirages"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-111/README.md"
---

# Famille 111 · Choisir dans un matroïde face à un adversaire qui connaît tous les tirages

Statut — Appui ciblé au banc de certificats de CYC-0026 sous échantillonnage indépendant.  
Relevé — 2026-11-28  
Mots-clés — inégalité du prophète, matroïde, ordre adversarial, certificat monotone, glace Ih  
Concepts — modele, borne, coupure, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 26)

## Questions et réponses

**Comment choisir des objets dès leur arrivée si l’on ne connaît qu’une valeur d’essai par objet et que l’ordre peut dépendre de tous les tirages ?** Pour un matroïde fini connu, un échantillon indépendant de même loi que la valeur de chaque élément suffit pour garantir en moyenne une fraction constante du poids optimal, si les tirages sont mutuellement indépendants et si l’optimum a une espérance finie. La règle sacrifie certains objets et prend en compte, pour chaque tirage de sa graine, l’ordre le plus défavorable.

**Quelle est la probabilité de conserver un certificat d’impossibilité du témoin de glace à huit lectures sous masquage indépendant ?** Lorsque chaque lecture est conservée avec probabilité 1/2, seul le masque complet des huit directions reste incompatible. Sa probabilité est 1/256.

**Que montrent les 255 masques propres sur la minimalité du certificat ?** Chacun se prolonge d’après le flot. Cela prouve la minimalité par inclusion de ce témoin et porte sur ses huit directions particulières en période quatre.

## En mots simples

Il faut accepter ou refuser chaque objet dès qu’il arrive, sans jamais rendre incompatibles les objets déjà retenus. On dispose d’une valeur d’essai pour chacun, mais la personne qui impose l’ordre connaît aussi les valeurs réelles et tous les choix au hasard. La règle réserve une partie des objets à l’observation et renonce à les prendre. On mesure son gain dans le pire ordre possible pour chaque tirage. Même ainsi, elle garantit en moyenne une fraction constante du meilleur gain possible.

## Ce qui a débloqué

- **Familles** — probabilités, décomposition
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Traiter d’abord les poids comme fixés, en prenant le pire ordre pour chaque graine, puis remplacer les valeurs des objets sacrifiés par les échantillons de même loi (M1, § 2).
- **Sphère d’accueil** — probabilités
- **Outil** — Sacrifier un sous-ensemble aléatoire et prendre le pire ordre avant la moyenne sur les graines. — ancrage : « Pour chaque graine, on prend le minimum du gain sur tous les ordres **avant** de moyenner sur les graines. »
- **Hypothèse qui rend l’outil applicable** — Les deux tirages d’un même élément ont la même loi. L’indépendance mutuelle des tirages permet la substitution. — ancrage : « Mettre les échantillons sur les coordonnées sacrifiées et les valeurs réelles ailleurs donne, conditionnellement à la graine, la même loi produit que le vecteur des valeurs. »
- **Forme d’obstacle levé** — Garder une fraction du gain optimal même si l’ordre est choisi après observation de la graine. — ancrage : « On mesure son gain dans le pire ordre possible pour chaque tirage. Même ainsi, elle garantit en moyenne une fraction constante du meilleur gain possible. »
- **Ce que l’outil ne donne pas** — La garantie de gain laisse ouvert le coût de la règle.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Un sélectionneur voit arriver des objets de valeur inconnue. Il doit accepter ou refuser chacun immédiatement. Un matroïde détermine les ensembles qu’il peut garder. Le « prophète » voit toutes les valeurs à l’avance et choisit l’ensemble admissible de poids maximal, de valeur $\mathrm{OPT}_M(V)$.

M1 est l’unique manuscrit de la famille. Pour tout matroïde fini étiqueté connu à $n$ éléments, le sélectionneur reçoit exactement un échantillon $S_e$ par élément. Les $2n$ variables réelles non négatives $S_e,V_e$ sont mutuellement indépendantes. Les deux tirages d’un même élément ont la même loi, qui peut varier d’un élément à l’autre et reste inconnue du sélectionneur. Sous l’hypothèse $\mathbb E[\mathrm{OPT}_M(V)]<\infty$, il existe une règle mesurable qui, pour tout ordre mesurable choisi après observation des lois, des échantillons, des valeurs et de la graine indépendante complète de la règle, obtient un ensemble indépendant $A$ avec

$$\mathbb E\!\left[\sum_{e\in A}V_e\right]\ \ge\ 2^{-310}\,\mathbb E[\mathrm{OPT}_M(V)].$$

La constante est uniforme en $n$ et en rang. Le manuscrit laisse ouvert le coût de la construction en temps et en appels à un oracle d’indépendance [M1, p. 1, théorème 1.1 et p. 2]. [Prépublication d’OpenAI, 23 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/One-Sample-Suffices-for-Matroid-Prophet-Inequalities-against-an-Almighty-Adversary-September-23-2026/final.pdf)

La preuve commence par un vecteur de poids fixé. La règle observe puis sacrifie un sous-ensemble aléatoire d’objets. Pour chaque graine, on prend le minimum du gain sur tous les ordres **avant** de moyenner sur les graines. Mettre les échantillons sur les coordonnées sacrifiées et les valeurs réelles ailleurs donne, conditionnellement à la graine, la même loi produit que le vecteur des valeurs. La preuve obtient ainsi le facteur plus fort $2^{-293}$ [M1, p. 4–5, proposition 2.1 et lemme 2.2, p. 23]. Pour des poids fixés d’avance, le même facteur vaut si l’on observe et rejette un préfixe de longueur aléatoire d’une permutation uniforme, puis laisse l’adversaire réordonner la suite après avoir vu le préfixe, les poids et la graine [M1, p. 24, corollaire 7.1].

## Quel certificat passe au laboratoire ?

**Fait du manuscrit.** Pour des bits de Bernoulli indépendants sur un ensemble fini, soit un événement croissant de probabilité d’échec $\delta>0$. Une procédure lit chaque bit au plus une fois, en lots dont le nombre a un plafond fini fixé. Ses choix dépendent des réponses déjà vues et, éventuellement, d’une graine auxiliaire indépendante. Chaque lot déclaré réussi doit certifier l’événement par ses seuls bits positifs. Le nombre moyen de lots réussis est au plus $\ln(1/\delta)$. Le manuscrit emploie ce lemme pour borner les étapes où des gardes nouvelles suffisent à maintenir un élément dans un ensemble fermé du matroïde [M1, p. 12, lemme 4.1, p. 13, preuve du lemme 4.2].

**Fait de CYC-0026.** Huit flèches imposent huit sorties sur le bord d’une région où seules sept sorties sont possibles. En période 4, retirer n’importe laquelle des huit permet de compléter l’orientation. [[2 - Constatations du laboratoire/2026-11-28-glace-huit-lectures-toutes-periodes|Témoin et contrôles du cycle]] · [Preuve par la coupure](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0026.md)

**Inférence et test.** Fixons les directions du témoin de période 4, puis conservons chaque prescription avec probabilité $1/2$, indépendamment. Un bit nul laisse la flèche libre. L’événement « aucune orientation ne prolonge les prescriptions conservées » est croissant, car ajouter une prescription conserve l’impossibilité. J’ai rejoué les 256 masques avec le flot du laboratoire et vérifié chaque orientation rendue. Les 255 sous-ensembles propres se prolongent. Le seul certificat est le masque complet. Ainsi $\delta=255/256$. Un lot lisant les huit bits réussit en moyenne $1/256=0{,}00390625$ fois par essai, sous le plafond $\ln(256/255)\simeq0{,}00391390$ valable même pour des lots adaptatifs admissibles. Ce test porte sur les masques d’un seul témoin en période 4. [Mesures originales et huit retraits unitaires](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0026-glace.json)

**Verdict.** Le lemme 4.1 fournit une borne de référence pour compter les certificats disjoints qu’une procédure peut découvrir sous masquage indépendant. La construction de la coupure et la borne de huit lectures viennent du cycle. Le flot du laboratoire reste l’outil de décision. Le minimum global de lectures qui trompent les filtres en période 4 reste ouvert.

**Contrôles de lecture.** Relecture ciblée du texte paginé et des images PDF des pages 1, 12, 23 et 24. La contre-lecture a vérifié la place du minimum, les sens des deux inégalités et l’exposant final $-140-16-5-100-32=-293$. L’index Lean fourni ne répertorie aucune déclaration identifiable pour ce manuscrit. La vérification locale porte sur les 256 instances du flot. La preuve probabiliste a fait l’objet d’une lecture par un seul lecteur, sans compilation Lean ni audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où il emploie ces travaux. [M1, p. 25–27](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/One-Sample-Suffices-for-Matroid-Prophet-Inequalities-against-an-Almighty-Adversary-September-23-2026/final.pdf#page=25)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Azar et al., *Prophet inequalities with limited information* | 2014 | M1, réf. 2, p. 4, 24 · Simule les observations sacrifiées par des échantillons et passe d’un préfixe rejeté à un suffixe ordonné par l’adversaire. | à verser |
| Caramanis et al., *Single-sample prophet inequalities via greedy-ordered selection* | 2022 | M1, réf. 4, p. 4 · Symétrie entre valeur et échantillon dans les analyses à deux tirages, adaptée au minimum pris pour chaque graine. | à verser |
| Edmonds, *Minimum partition of a matroid into independent subsets* | 1965 | M1, réf. 5, p. 3 · Théorème de partition qui fonde la décomposition du matroïde en couches de densité. | à verser |
| Feldman et al., *A simple O(log log(rank))-competitive algorithm for the matroid secretary problem* | 2015 | M1, réf. 6, p. 8 · Sélection gloutonne dans des mineurs successifs obtenus par restriction et contraction. | à verser |
| Rubinstein et al., *Optimal single-choice prophet inequalities from samples* | 2020 | M1, réf. 14, p. 4 · Précédent de la symétrie des deux tirages utilisée pour transférer la règle à poids fixés. | à verser |
| Santiago et al., *Constant-competitiveness for random assignment Matroid secretary without knowing the Matroid* | 2025 | M1, réf. 15, p. 7 · Optimisation de la cardinalité diminuée d’un multiple du rang pour extraire les couches. | à verser |
| Schläfli, *Ueber die Zahl der Teile, in welche die nfache Totalität durch eine beliebige Menge (n−1)facher linearer Kontinua geteilt wird* | 1901 | M1, réf. 16, p. 17 · Borne le nombre de régions d’un arrangement d’hyperplans, donc le nombre de profils de signes. | à verser |
| Soto, *Matroid secretary problem in the random-assignment model* | 2013 | M1, réf. 18, p. 3 · Précédent des partitions principales et de la sélection sur leurs mineurs uniformément denses. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-111/README.md`](../../../fiches/openai-math-111/README.md)
