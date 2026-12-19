---
aliases:
  - "Famille 180 · La conjecture de Barnette et le retournement d’un cycle"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-180/README.md"
---

# Famille 180 · La conjecture de Barnette et le retournement d’un cycle

Statut — Prépublication examinée. Appui local à CYC-0016 pour le test d’une flèche forcée.  
Relevé — 2026-11-28  
Mots-clés — cycle hamiltonien, arbres induits, couplages, orientation de la glace, flot entier  
Concepts — promesse, recherche, coupure, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 32)

## Questions et réponses

**Quand peut-on visiter tous les sommets d’un graphe en un seul tour, même si une arête est interdite ?** Le manuscrit traite les graphes simples qui se dessinent sans croisement, ont trois voisins par sommet, sont bipartis et restent connexes après suppression de deux sommets quelconques. Pour chaque arête désignée à l’avance, il existe un tour qui l’évite et visite chaque sommet exactement une fois avant de se refermer.

**Comment les deux arbres du graphe dual produisent-ils un seul circuit couvrant ?** Ils partagent les sommets du dual triangulé. Les arêtes entre classes donnent deux passages dans chaque triangle, donc le degré deux en chaque sommet du graphe initial. Le complément de la forêt duale donne la connexité de ces arêtes, ce qui les réunit en un tour.

**Quand peut-on retourner une flèche cachée tout en conservant les observations de glace ?** Dans un état compatible, il faut pouvoir revenir de sa tête à sa queue par d’autres flèches cachées orientées. Retourner le cycle ainsi fermé conserve les entrées à chaque site. La recherche du chemin détermine si la réorientation est possible.

## En mots simples

Choisir deux passages à chaque sommet peut former plusieurs boucles séparées. Il faut relier ces passages en un seul tour. La preuve regarde les régions du dessin et les partage en deux groupes dont chacun reste relié sans contenir de boucle. Les liens qui séparent ces groupes donnent alors deux passages à chaque sommet et forment un seul parcours fermé.

## Ce qui a débloqué

- **Familles** — transformation, combinatoire
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Transporter la question du tour couvrant dans la triangulation duale où l’on cherche deux arbres induits.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Partager les sommets du dual en deux arbres induits. — ancrage : « Ils partagent ses sommets en deux ensembles dont chacun, avec *toutes* ses arêtes internes, est un arbre. »
- **Hypothèse qui rend l’outil applicable** — Pouvoir passer à la triangulation duale sur la sphère avec ses deux couleurs de faces. — ancrage : « Les auteurs passent au graphe dual sur la sphère, dont les faces triangulaires alternent en noir et blanc. »
- **Forme d’obstacle levé** — Assurer la connexité des arêtes choisies une fois le degré deux obtenu partout. — ancrage : « Elles forment un ensemble connexe puisque leurs arêtes duales sont le complément d’une forêt. »
- **Ce que l’outil ne donne pas** — L’argument d’annulation prouve l’existence de la paire d’états requise. Le manuscrit ne donne pas de durée polynomiale pour obtenir le tour.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le tour de tous les sommets

Le manuscrit unique de la famille présente une preuve de la conjecture de Barnette. Soit un graphe fini, simple, non orienté, qui se dessine dans le plan sans croisement. Chaque sommet a trois voisins, les sommets se répartissent en deux classes de sorte que chaque arête relie les classes, et le graphe a au moins quatre sommets et reste connexe après suppression de deux sommets quelconques ou de moins. Alors on peut partir d’un sommet, visiter tous les autres exactement une fois et revenir au départ. Le résultat vaut pour tout nombre de sommets et sans plafond sur la taille des faces. Pour chaque arête désignée à l’avance, il existe même un tel tour qui évite cette arête. Par une équivalence antérieure de Gorsky, Steiner et Wiederrecht, le manuscrit en déduit aussi que, dans tout graphe fini simple non orienté, cubique, biparti, 3-connexe par sommets et pfaffien, chaque chemin de trois arêtes sur quatre sommets s’étend en un tour hamiltonien. Cette dernière classe comprend aussi des graphes non planaires. [M1, p. 1, théorème 1.1, et p. 10, corollaires 7.1 et 7.2]. [Manuscrit d’OpenAI du 24 septembre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Paired-states-and-Hamiltonian-cycles-in-cubic-bipartite-planar-graphs-September-24-2026/paper.pdf)

**Pourquoi obtient-on un seul tour ?** Deux arêtes choisies à chaque sommet pourraient former plusieurs circuits disjoints. Les auteurs passent au graphe dual sur la sphère, dont les faces triangulaires alternent en noir et blanc. Ils partagent ses sommets en deux ensembles dont chacun, avec *toutes* ses arêtes internes, est un arbre. Pour tout triangle facial et toute arête choisie sur son bord, ils peuvent placer les deux bouts de cette arête ensemble et le troisième sommet de l’autre côté. Chaque triangle a alors exactement deux côtés reliant les classes. Dans le graphe d’origine, les arêtes correspondantes donnent le degré deux partout. Elles forment un ensemble connexe puisque leurs arêtes duales sont le complément d’une forêt. Cela donne un seul circuit couvrant. La prescription sur un triangle permet aussi de recoller deux morceaux le long d’un triangle séparateur. [M1, p. 3, lemme 2.1 et théorème 2.2, puis p. 9–10, § 7].

La construction commence sur un morceau sans triangle séparateur. S’il y a $k$ faces noires, il reste $k-1$ faces noires après retrait de la face extérieure, et $k-1$ sommets hors de ses trois coins. Un *état* attribue à chaque face restante l’un de ses sommets en utilisant exactement une fois chaque sommet hors des coins. Un flot entier trouve deux états $r,s$ dont les choix diffèrent dans chaque face. Il faut encore une paire particulière pour laquelle les côtés opposés aux choix de $s$ forment une forêt. À $s$ fixé, si ces côtés contiennent un cycle, le retourner permute les choix de $r$ et conserve leur bijectivité. L’identité de disque donne une variation de phase qui change le signe du terme associé, à poids égal. Tous les termes de ce $s$ s’annulent deux à deux. En regroupant ensuite la même somme selon les arêtes non orientées joignant les choix de $r$ et $s$, les auteurs trouvent un coefficient non nul grâce à des poids de circulation strictement positifs dans le sens antihoraire. Il subsiste donc une paire qui fournit la forêt cherchée. Les auteurs en tirent les deux arbres induits. La somme finie établit l’existence, sans borne polynomiale annoncée pour construire le tour. [M1, p. 2–5, proposition 3.1, lemme 4.1 et proposition 5.1, p. 6–8, lemmes 5.2 et 5.3, p. 8–9, lemmes 6.1 et 6.2].

## Ce qui se transmet au laboratoire

**Fait du laboratoire.** Dans la glace idéale de CYC-0016, chaque oxygène a quatre liaisons dont deux doivent pointer vers lui. Le laboratoire sait compléter les observations par flot entier ou produire un refus. À partir d’un état compatible, il décide si une liaison cachée $u\to v$ peut changer de sens en cherchant un chemin orienté caché de $v$ à $u$, après retrait de cette liaison. [Énoncé de CYC-0016](../../../laboratoire/01_PROBLEM/cycle-0016/spec.md) · [Démonstration du critère](../../../laboratoire/01_PROBLEM/cycle-0016/reponse.md)

**Inférence de transfert.** Le retournement du lemme 5.2 explique le sens constructif de ce test. Dans le manuscrit, chaque sommet du cycle perd et regagne une attribution de $r$. Dans la glace, chaque site du cycle perd et regagne une flèche entrante. Retourner le chemin de retour avec la liaison donne donc un second état complet qui respecte les observations. La réciproque requiert l’argument propre au laboratoire. Entre deux complétions, les flèches qui changent sont toutes cachées et, dans le premier état, leur nombre entrant égale leur nombre sortant à chaque site. Elles se décomposent en cycles orientés, dont un contient la liaison si elle a changé. Cette traduction utilise la conservation du quota. La coloration des faces, le signe complexe et l’identité de disque reposent sur la triangulation du manuscrit et n’interviennent pas dans le test de la glace. [M1, p. 5–6, lemmes 4.1 et 5.2]. [Preuve et certificat de coupure du laboratoire](../../../laboratoire/01_PROBLEM/cycle-0016/reponse.md)

**Contrôle sur le témoin.** J’ai régénéré les 263 premières lectures de la période 12 avec la graine 20262337. Après 262 observations, imposer le sens 0 à la liaison 6429 donne un témoin dont j’ai vérifié les quotas des 3 456 sites. Imposer le sens 1 donne un refus du flot. J’ai recompté les liaisons du bord des sites 2927, 3214 et 3215 après cette dernière lecture. Il y a 5 sorties imposées, 0 entrée imposée et 3 liaisons libres. Les bilans des sites s’additionnent en annulant les liaisons internes. Il faudrait donc 4 entrées et 4 sorties sur les 8 liaisons du bord. Même en orientant les trois libres vers l’intérieur, il reste $5-3=2$ sorties nettes. Ce calcul explique la lecture impossible, y compris lorsque le préfixe admet plusieurs complétions. [Audit de CYC-0016](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0016-audit.md) · [Données de l’expérience](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0016-glace.json)

**Verdict.** La famille apporte un appui au critère déjà démontré de CYC-0016 en explicitant le retournement qui construit un second témoin. Son gain porte sur la justification de cette opération. La recherche d’une solution pour une 3-CNF générale et la question P contre NP restent ouvertes.

**Portée des vérifications.** J’ai lu les 11 pages du texte paginé et contrôlé visuellement les pages PDF 3–7, 9 et 10 à 200 dpi. La contre-lecture a porté sur les ordres de quantification, la nécessité du second regroupement après annulation, et la distinction entre le retournement d’un cycle et l’existence d’un chemin de retour. Sur le graphe du cube, une énumération des ordres de visite à départ fixé, en identifiant un tour et son inverse, donne 6 tours hamiltoniens. Chacune des 12 arêtes est évitée par 2 tours. Ce contrôle fini et le rejeu de la lecture 263 ont été réalisés pour cette fiche par le même lecteur. L’index de formalisation fourni ne comporte aucune entrée repérée pour ce manuscrit. Aucune compilation Lean ni aucun audit indépendant de la prépublication n’ont été réalisés ici.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie les travaux. [M1, p. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Paired-states-and-Hamiltonian-cycles-in-cubic-bipartite-planar-graphs-September-24-2026/paper.pdf#page=11)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Sherman K. Stein, *B-sets and planar maps* | 1971 | M1 [13], p. 2. La partition des régions est l’origine de la formulation du problème dans le graphe dual. | à verser |
| Helmut Alt, Michael S. Payne, Jens M. Schmidt et David R. Wood, *Thoughts on Barnette’s conjecture* | 2016 | M1 [1], p. 2–3. Le lemme 5 relie le cycle couvrant à une partition du dual en deux arbres induits. | à verser |
| William T. Tutte, *Duality and trinity* | 1975 | M1 [15], p. 2. Les états sont des couplages d’incidence entre faces et sommets. | à verser |
| Camden Hine et Tamás Kálmán, *Clock theorems for triangulated surfaces* | 2018 | M1 [8], p. 2–3. La convention des états plans est reprise avec les deux couleurs échangées. | à verser |
| Lester R. Ford, Jr. et Delbert R. Fulkerson, *Maximal flow through a network* | 1956 | M1 [3], p. 4. Le principe flot maximal et coupe minimale fournit les deux états disjoints. M1 explicite l’augmentation entière. | à verser |
| Richard Kenyon, *Conformal invariance of loops in the double-dimer model* | 2014 | M1 [10], p. 7. Le regroupement des paires de couplages par leurs cycles non orientés donne deux choix de sens par cycle. | à verser |
| Richard W. Kenyon, James G. Propp et David B. Wilson, *Trees and matchings* | 2000 | M1 [11], p. 2 et 8. La correspondance entre couplages et arbres plans précède le passage des états aux arbres. La construction triangulaire est redonnée. | à verser |
| Maximilian Gorsky, Raphael Steiner et Sebastian Wiederrecht, *Matching theory and Barnette’s conjecture* | 2023 | M1 [5], p. 10. L’implication du théorème 4.16 entre deux formulations donne le corollaire sur les chemins prescrits dans les graphes pfaffiens. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-180/README.md`](../../../fiches/openai-math-180/README.md)
