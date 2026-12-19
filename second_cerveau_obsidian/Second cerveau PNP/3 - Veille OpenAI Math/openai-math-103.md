---
aliases:
  - "Famille 103 · Décider sans hasard en espace logarithmique"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-103/README.md"
---

# Famille 103 · Décider sans hasard en espace logarithmique

Statut — Prépublication avec démonstration écrite et résultat principal répertorié en Lean. Aucun appui établi à une conclusion sur P contre NP.  
Relevé — 2026-11-28  
Mots-clés — dérandomisation, espace logarithmique, probabilité d’acceptation, erreur bornée, 3-SAT  
Concepts — decision, promesse, uniforme, borne, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 25)

## Questions et réponses

**Comment prendre une décision certaine avec très peu de mémoire quand on sait seulement qu’un calcul aléatoire donne souvent la bonne réponse ?** On estime la probabilité d’acceptation avec une erreur inférieure à la moitié de l’écart entre les deux cas. Le calcul déterministe énumère des estimations courtes et en retrouve la médiane en les recalculant. Avec les bornes d’espace et de temps du manuscrit, cette décision garde un espace logarithmique.

**Sous quelles bornes peut-on éliminer les bits aléatoires d’un décideur en espace logarithmique ?** La machine doit déjà tenir dans l’espace logarithmique, s’arrêter en temps polynomial sur toute suite de tirages et garantir un écart de probabilités entre les entrées positives et négatives. La simulation estime l’acceptation par une médiane.

**Pourquoi les marges équilibrées des deux lampes ne fournissent-elles pas cette machine ?** Dans les deux montages à seize états, les deux lampes ont les mêmes marges, alors que la fréquence de 11 vaut 1/16 ou zéro. Un décideur à écart garanti qui exploite les clauses reste à construire.

## En mots simples

Une machine utilise très peu de mémoire, mais sa réponse dépend de ses tirages. Pour décider avec certitude, il suffit d’estimer sa chance d’accepter assez précisément pour distinguer les deux cas. On sait produire de nombreuses estimations courtes, dont une forte majorité est assez précise. La mémoire ne permet pas de garder toute la liste. En recalculant les valeurs, on en retrouve une au milieu de la liste ordonnée et elle donne la bonne décision.

## Ce qui a débloqué

- **Familles** — approximation, construction
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Énumérer les encodages avec leurs multiplicités et recalculer la médiane sans stocker la liste. — ancrage : « Le simulateur les énumère avec leurs multiplicités et recalcule leurs valeurs pour trouver la médiane sans stocker la liste. »
- **Hypothèse qui rend l’outil applicable** — Le décideur initial respecte la mémoire logarithmique, le temps polynomial sur toute suite de tirages et un écart d’acceptation entre les deux cas. — ancrage : « La machine doit déjà tenir dans l’espace logarithmique, s’arrêter en temps polynomial sur toute suite de tirages et garantir un écart de probabilités entre les entrées positives et négatives. »
- **Forme d’obstacle levé** — Rendre la décision exacte malgré des estimations individuelles parfois mauvaises. — ancrage : « Parmi les encodages courts qui retiennent ce sommet, plus des trois quarts donnent la précision voulue. »
- **Ce que l’outil ne donne pas** — La simulation suppose un décideur à écart garanti pour le problème considéré.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie et les passages d’emploi de M1, notamment les § 6, 9 et 11 pour le mélange, les comparaisons d’adresses et le parcours des arbres de calcul.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Yehuda Shalom, *Bounded generation and Kazhdan’s property (T)* | 1999 | M1, p. 30. Les bornes quantitatives de propriété de Kazhdan donnent la décroissance de l’erreur de mélange sur les actions finies. [M1, réf. 33](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026/paper.pdf#page=108) | à verser |
| Marcel Riesz, *Sur les maxima des formes bilinéaires et sur les fonctionnelles linéaires* | 1927 | M1, p. 31. L’interpolation transporte la contraction quadratique de l’opérateur de mélange aux normes supérieures utilisées pour l’erreur. [M1, réf. 30](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026/paper.pdf#page=108) | à verser |
| G. O. Thorin, *Convexity theorems generalizing those of M. Riesz and Hadamard with some applications* | 1948 | M1, p. 31. Référence pour l’extension complexe de l’interpolation. Le cas requis est déjà couvert par les inégalités réelles de Riesz. [M1, réf. 34](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026/paper.pdf#page=108) | à verser |
| Jacob T. Schwartz, *Fast probabilistic algorithms for verification of polynomial identities* | 1980 | M1, p. 52. L’évaluation polynomiale donne l’empreinte des adresses à comparer. [M1, réf. 32](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026/paper.pdf#page=108) | à verser |
| J. Lawrence Carter et Mark N. Wegman, *Universal classes of hash functions* | 1979 | M1, p. 52. Le hachage affine complète l’empreinte pour contrôler une collision avec la mémoire disponible. [M1, réf. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026/paper.pdf#page=106) | à verser |
| Harry Buhrman, Richard Cleve, Michal Koucký, Bruno Loff et Florian Speelman, *Computing with a full memory: Catalytic space* | 2014 | M1, p. 62. L’annulation de l’effet du contenu initial d’une mémoire auxiliaire est reprise dans le test d’égalité qui restaure le vecteur partagé. [M1, réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026/paper.pdf#page=106) | à verser |
| Algirdas Avizienis, *On a flexible implementation of digital computer arithmetic* | 1963 | M1, p. 63. Une écriture redondante en chiffres signés permet de produire un flux exact à partir d’approximations successives. [M1, réf. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026/paper.pdf#page=106) | à verser |
| Stephen A. Cook et Pierre McKenzie, *Problems complete for deterministic logarithmic space* | 1987 | M1, p. 80. La permutation de contour parcourt l’arbre de calcul en conservant peu d’information par appel. [M1, réf. 17](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026/paper.pdf#page=107) | à verser |
| Klaus-Jörn Lange, Pierre McKenzie et Alain Tapp, *Reversible space equals deterministic space* | 2000 | M1, p. 80. Le parcours réversible des arbres de configurations sert de modèle au parcours dont les coûts locaux sont redémontrés. [M1, réf. 20](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026/paper.pdf#page=107) | à verser |

## Résultat

**Verdict —** M1 permet de supprimer le hasard d’un décideur qui tient déjà en espace logarithmique et sépare suffisamment les réponses oui et non. Pour les deux lampes du laboratoire, l’existence d’un tel décideur reste précisément à démontrer.

## Ce que démontre le manuscrit

M1, unique manuscrit de la famille, est une prépublication d’OpenAI datée du 23 septembre 2026. Une machine peut relire une entrée de longueur \(n\), mais ne dispose que de \(O(\log_2(n+2))\) bits de travail. Peut-elle décider davantage de problèmes si elle reçoit à chaque tirage un bit neuf, indépendant et équitable ? Sous une borne de temps polynomiale valable sur **toute** suite de tirages, le théorème 1.1 répond par l’égalité \(\mathsf L=\mathsf{RL}=\mathsf{BPL}\). En \(\mathsf{RL}\), la probabilité d’accepter vaut zéro sur chaque non et au moins \(1/2\) sur chaque oui. En \(\mathsf{BPL}\), elle vaut au plus \(1/3\) sur chaque non et au moins \(2/3\) sur chaque oui. Dans les deux cas, un décideur déterministe donne la bonne réponse sur chaque entrée avec le même ordre de mémoire. [M1, p. 2, théorème 1.1] · [Manuscrit, version publique figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Derandomization-of-Logarithmic-Space-L-equals-RL-equals-BPL-September-23-2026/paper.pdf)

**La décision est exacte, la probabilité est approchée.** Pour chaque machine \(M\) fixée respectant ces bornes, un même algorithme déterministe traite toute entrée \(x\) de longueur \(n\) et toute précision entière \(q\ge1\), fournie en unaire. Il renvoie un entier \(0\le a\le 2^{q+2}\) tel que
\[
\left|\frac{a}{2^{q+2}}-p_M(x)\right|\le 2^{-q},
\]
où \(p_M(x)\) est la probabilité d’acceptation. Cette garantie vaut pour toute valeur de \(p_M(x)\). Son coût est \(O(\log(n+2)+q)\) bits et \((n+2)^{O(1)}2^{O(q)}\) opérations, avec des constantes dépendant seulement de \(M\). Pour tout entier **fixé** \(d\ge1\), une erreur d’au plus \((n+2)^{-d}\) s’obtient en espace logarithmique et temps polynomial. [M1, p. 2, théorème 1.2 et p. 92, théorème 12.1]

La preuve représente les configurations de la machine par un graphe de taille polynomiale dont chaque transition avance le temps. Elle construit des estimations de la probabilité au sommet de départ. Parmi les encodages courts qui retiennent ce sommet, plus des trois quarts donnent la précision voulue. Le simulateur les énumère avec leurs multiplicités et recalcule leurs valeurs pour trouver la médiane sans stocker la liste. Chaque évaluation doit terminer, même lorsqu’elle donne une mauvaise estimation. Avec \(d=3\), l’erreur vaut au plus \(1/8\), y compris pour \(n=0\). Le seuil \(1/2\) sépare alors les deux cas puisque \(1/3+1/8=11/24<1/2<13/24=2/3-1/8\). [M1, p. 7, lemme 2.1, p. 75, théorème 11.1 et p. 94–96, preuve des théorèmes 12.1 et 1.1]

Trois conditions importent pour une application. Sur un **problème à promesse**, le décideur termine sur toute entrée, avec une réponse correcte exigée sur les oui et les non promis. Pour **produire un témoin**, le manuscrit garantit une exécution acceptante dès que \(p_M(x)\ge(n+2)^{-c}\), pour un entier \(c\ge0\) fixé. En dessous, il peut signaler l’échec. Enfin, le **compilateur** reçoit la machine et ses bornes de ressources en entrée. Sa garantie suppose que la machine les respecte et possède l’écart d’acceptation annoncé. [M1, p. 96, corollaire 12.3, p. 97, corollaire 12.4 et p. 98, théorème 13.1]

## Ce qu’établit le laboratoire

Au cycle 18, l’entrée est une formule explicite à clauses d’au plus trois littéraux. Chacune de deux lampes désignées est allumée dans la moitié des modèles complets. La question porte sur **l’existence d’un modèle où les deux sont allumées**. À partir d’une formule \(F\) sur \(k\) variables, le laboratoire construit en temps polynomial un montage où chaque affectation source et chaque valeur de la première lampe ont un unique prolongement. Si \(F\) a \(s\) solutions, exactement \(s\) des \(2^{k+1}\) modèles donnent le double allumage. Un décideur polynomial sur toutes les entrées promises existe donc si et seulement si \(\mathsf P=\mathsf{NP}\). [Preuve de la réduction et de sa réciproque](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Calcul de contrôle.** Pour les trois variables du témoin local, l’énumération des seize couples *affectation, première lampe* donne les effectifs \((1,7,7,1)\) dans l’ordre \(00,01,10,11\) lorsque \(F=(a)\land(b)\land(c)\land(a)\). Remplacer la dernière clause par \((\neg a)\) donne \((0,8,8,0)\). Chaque lampe reste allumée huit fois. La probabilité du double allumage passe de \(1/16\) à zéro. Cette réfutation porte sur une décision fondée sur les seules marges. [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Fiche des deux lampes]] · [Réfutation C-182](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-182)

## Ce qui se transfère

L’objet commun est la probabilité d’un événement. Pour appliquer le corollaire 12.3, il faudrait construire une machine uniforme qui **lit les clauses**, respecte les bornes de temps et d’espace sur toute exécution et sépare, sur tout montage promis, absence et présence d’un double allumage. L’équilibre individuel des lampes ne donne pas cet écart. Même en accordant un tirage uniforme des modèles, une solution unique donne une probabilité de \(2^{-(k+1)}\). Pour la distinguer de zéro par la seule garantie d’erreur additive de M1, il suffit de demander \(q=k+3\) bits de précision. La borne de temps contient alors un facteur \(2^{O(k)}\). Elle ne garantit plus un temps polynomial en la longueur des formules, même pour une conjonction de \(k\) clauses unitaires. Ce calcul laisse ouverte la possibilité d’un autre algorithme exploitant les clauses.

Du côté de \(\mathsf P\ne\mathsf{NP}\), le cycle 9 demande une borne d’avantage valable **simultanément pour tous** les circuits d’une taille donnée, à des longueurs arbitrairement grandes. Il tire uniformément des *fonctions distinctes* de petit circuit, sans supposer un échantillonnage efficace. La simulation d’une machine fixée dans M1 ne fournit ni cet échantillonneur ni la borne sur tous les circuits. [Énoncé du cycle 9](../../../laboratoire/01_PROBLEM/cycle-0009/spec.md)

## Portée des contrôles

La pagination de `M1.txt` a été rapprochée des 108 pages du PDF. Les énoncés et passages utilisés ont été relus sur des rendus à 200 dpi des pages 2, 7, 61, 75, 92 et 94 à 98. La contre-lecture a porté sur les quantificateurs, le conditionnement de la médiane, le sens des inégalités et la différence entre précision fixe et précision fournie en entrée. Les deux seuils et les seize cas des lampes ont été recalculés. Ces vérifications ciblées par un seul lecteur ne constituent pas un audit indépendant de la preuve complète.

Pour **M1**, l’index officiel `formalization.yaml` répertorie `OAI.ExactDerandomization.exact_logarithmic_space_derandomization` dans `OAI/Computability/Logspace/Equality.lean`. La formalisation du résultat principal est donc référencée. Aucun journal de compilation de M1 par un tiers n’a été examiné et aucune compilation Lean n’a été reproduite ici. Pour **le cycle 18**, le laboratoire rapporte une compilation des lemmes de décompte et de la porte finale. La bijection pour la formule entière et l’équivalence avec \(\mathsf P=\mathsf{NP}\) relèvent de sa preuve écrite. [Portée de la formalisation locale](../../../laboratoire/06_LEAN/CYC-0018/formalisation.md)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-103/README.md`](../../../fiches/openai-math-103/README.md)
