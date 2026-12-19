---
aliases:
  - "Famille 315 · La conjecture de Singer en dimension quatre"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-315/README.md"
---

# Famille 315 · La conjecture de Singer en dimension quatre

Statut — Appui de méthode à la vérification des parités de CYC-0044  
Relevé — 2026-11-28  
Mots-clés — conjecture de Singer, nombres de Betti L², potentiel sur un graphe, fermeture des cycles  
Concepts — affine, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 45)

## Questions et réponses

**Comment montrer que l’homologie de carré sommable du revêtement d’un espace asphérique de dimension quatre a dimension nulle hors du degré central ?** La difficulté est le degré un. S’il subsistait, une fonction d’énergie finie produirait un espace à l’infini où aucun point ne sépare le reste. Les propriétés de dimension et de cohomologie établies dans la preuve y imposent pourtant un tel point.

**Dans quels degrés l’homologie L² du revêtement universel peut-elle subsister en dimension quatre ?** Pour un complexe de Poincaré entier fini connexe asphérique de dimension formelle quatre, seul le degré deux peut subsister. Son nombre de Betti L² est la caractéristique d’Euler.

**Comment une seule modification transforme-t-elle le triangle signé en contradiction ?** Les signes (1,0,1) ont une somme paire et admettent deux états de sommets. Remplacer le dernier signe par zéro donne une boucle de somme impaire, incompatible avec tout état.

## En mots simples

En dimension quatre, le degré décisif à éliminer est le premier. S’il restait quelque chose en ce degré, on pourrait construire un espace qui décrit ce qui se passe très loin dans le revêtement. Cet espace resterait d’un seul tenant après le retrait de n’importe quel point. Sa faible dimension et les propriétés de ses recouvrements imposent pourtant un point dont le retrait le sépare. Le degré de départ doit donc disparaître.

## Ce que démontre le manuscrit

Pour une variété topologique compacte, connexe, sans bord et de dimension quatre, supposons que son revêtement universel soit contractile. La conjecture de Singer prédit alors qu’un seul degré, le degré deux, peut porter de l’homologie L² de dimension non nulle. Les nombres de Betti L² mesurent cette dimension en tenant compte des symétries du revêtement. Le manuscrit M1, seul texte de la famille, démontre cette concentration, y compris pour les variétés non orientables [M1, p. 2, corollaire 1.2].

Le théorème porte plus généralement sur **tout** complexe de Poincaré entier \(Q\), fini, connexe, asphérique, de dimension formelle quatre, quel que soit son caractère d’orientation. La dualité de Poincaré est exigée en tout degré avec tout système de coefficients locaux. Pour son revêtement universel \(\widetilde Q\), on a \(b_p^{(2)}(\widetilde Q)=0\) pour tout entier \(p\geq 0\) différent de 2 [M1, p. 2, théorème 1.1]. Le terme restant vaut \(b_2^{(2)}(\widetilde Q)=\chi(Q)\geq 0\), où \(\chi\) désigne la caractéristique d’Euler. Il peut être nul, comme pour le tore de dimension quatre, ou strictement positif, comme pour le produit de deux surfaces fermées orientées de genres au moins deux [M1, p. 42, corollaire 11.1 et p. 43, exemples]. La finitude porte sur le complexe de base. Le théorème ne fixe ni codage d’entrée ni temps de calcul. [Manuscrit M1, version du 25 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Singer-conjecture-in-dimension-four-September-25-2026/paper.pdf)

La difficulté est d’annuler le degré un. Si ce nombre était positif, une fonction d’énergie finie sur le graphe de Cayley permettrait de construire un bord à l’infini. Les auteurs en extraient un espace compact connexe à plusieurs points, sans point dont le retrait le déconnecte. Ils prouvent sa connexité locale, bornent sa dimension par un et annulent sa première cohomologie de Čech à coefficients modulo deux. Le lemme 10.3 force alors l’existence d’un tel point de coupure, d’où la contradiction [M1, p. 4–5, §1.2, et p. 42, lemme 10.3 et fin de la preuve].

## Ce qui a débloqué

- **Familles** — géométrisation, contradiction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Convertir une homologie non nulle en degré un en propriétés incompatibles du bord à l’infini.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Construire un bord à l’infini à partir d’une fonction d’énergie finie, sous l’hypothèse de non-annulation. — ancrage : « Si ce nombre était positif, une fonction d’énergie finie sur le graphe de Cayley permettrait de construire un bord à l’infini. »
- **Hypothèse qui rend l’outil applicable** — Le complexe entier est fini, connexe, asphérique et porte une dualité de dimension quatre. — ancrage : « Le théorème porte plus généralement sur **tout** complexe de Poincaré entier \(Q\), fini, connexe, asphérique, de dimension formelle quatre, quel que soit son caractère d’orientation. »
- **Forme d’obstacle levé** — Il fallait forcer un point de coupure dans un espace construit pour n’en avoir aucun. — ancrage : « Le lemme 10.3 force alors l’existence d’un tel point de coupure, d’où la contradiction [M1, p. 4–5, §1.2, et p. 42, lemme 10.3 et fin de la preuve]. »
- **Ce que l’outil ne donne pas** — Dans le test sur les clauses, une relation autorisant trois couples ne se code pas par un seul signe.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie chaque travail. [M1, références p. 43](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Singer-conjecture-in-dimension-four-September-25-2026/paper.pdf#page=43)

Le tableau retient les travaux décisifs. [Relevé complet des 19 travaux](../../../laboratoire/02_LITERATURE/openai-math-315-travaux-anterieurs.md)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Brian H. Bowditch, *A topological characterisation of hyperbolic groups* | 1998 | Fournit la méthode des anneaux emboîtés sur le bord. (réf. 4, p. 33) | à verser |
| Brian H. Bowditch, *Connectedness properties of limit sets* | 1999 | Exclut l’action requise sur une dendrite. (réf. 5, p. 24) | à verser |
| Brian H. Bowditch, *Treelike structures arising from continua and convergence groups* | 1999 | Classifie les éléments de l’action de convergence et force un point fixe dans un arbre. (réf. 6, p. 26) | à verser |
| Hitosi Kamiya, *An elementary proof of a theorem of L. Moore’s on continuous curves* | 1930 | Extrait d’un chemin un arc plongé entre deux points distincts. (réf. 16, p. 42) | à verser |
| Keller et al., *Note on uniformly transient graphs* | 2017 | Fournit la compactification d’un graphe par ses fonctions d’énergie finie. (réf. 17, p. 14) | à verser |
| Wolfgang Lück, *L2-Invariants: Theory and Applications to Geometry and K-Theory* | 2002 | Relie les dimensions de von Neumann des chaînes à la caractéristique d’Euler. (réf. 21, p. 43) | à verser |

## Une étape réutilisable dans le cycle 44

**Dans M1.** La preuve de la proposition 5.3 attribue des bits aux arêtes d’un complexe de Cayley simplement connexe. Pour ces données \(\alpha\), elle construit une correction \(\eta\) à support fini telle que \(d\eta=d\alpha\). Après correction, la somme des bits sur le bord de chaque face vaut zéro. La simple connexité fournit alors un potentiel \(\ell\) sur les sommets tel que \(\alpha-\eta=d\ell\). Autrement dit, la somme des bits le long d’un chemin ne dépend plus que de ses extrémités [M1, p. 21, preuve de la proposition 5.3].

**Au laboratoire.** Une fois le mot public fixé, chaque segment affine de CYC-0044 impose une égalité ou une opposition entre deux états partagés. Le bit \(s_{uv}\) de l’arête indique laquelle. Le cycle fixe une valeur racine par arbre de la forêt couvrante, propage les valeurs, puis contrôle chaque arête hors de la forêt. Il établit ainsi que chaque mot accepté admet des états cohérents sur tous les segments, sous réserve des clauses publiques. [Rapport de CYC-0044](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0044.md)

**Inférence de transfert.** Chercher ces états revient exactement à chercher un potentiel \(x\) tel que \(s_{uv}=x_u\oplus x_v\), où \(\oplus\) est l’addition modulo deux. Le potentiel explique le certificat du cycle. Sur un chemin fermé, chaque valeur de sommet s’annule avec sa seconde occurrence. Réciproquement, si chaque cycle formé par une arête hors forêt et son chemin dans la forêt a une somme nulle, les valeurs propagées satisfont aussi cette arête. Ce test porte sur les relations d’origine. Dans M1, modifier les données sur un support fini sert la preuve au voisinage de l’infini. Dans CYC-0044, modifier un seul signe peut changer la décision.

**Test fini effectué.** Sur un triangle dont les trois arêtes portent, dans l’ordre \(01,12,20\), les signes \((1,0,1)\), l’énumération des huit triplets de sommets donne exactement \((0,1,1)\) et \((1,0,0)\). Remplacer le dernier signe par zéro donne une somme impaire et aucun triplet admissible. Ce calcul éclaire la vérification après extraction des segments. Une relation telle que \(x_u\lor x_v\) autorise trois couples, alors qu’un signe fixé en autorise deux. Son traitement relève d’une autre étape du cycle. [Limites des segments affines](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0044.md)

**Verdict.** La reconstruction d’un potentiel dans la preuve de M1 explique le critère de fermeture déjà établi par CYC-0044. Ce rapprochement n’apporte ni gain de complexité ni décision de SAT général.

**Contrôles.** Lecture ciblée du texte paginé, notamment des pages 1–5, 11–12, 21–22 et 42–43. Vérification sur les images des pages PDF 2, 21 et 42 du degré exceptionnel, de l’ordre de la correction et des hypothèses du lemme final. Contre-lecture par le même lecteur sur les deux limites du transfert, le droit de corriger un signe et la forme binaire des relations. Le calcul sur le triangle est une vérification locale. L’index de formalisation fourni ne répertorie pas M1 sous ce titre. Aucune compilation Lean ni aucun audit indépendant du manuscrit n’ont été effectués pour cette fiche.

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-315/README.md`](../../../fiches/openai-math-315/README.md)
