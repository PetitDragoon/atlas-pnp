---
aliases:
  - "Famille 279 · Factoriser avec certitude au moyen d’un jeu fini de portes quantiques"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-279/README.md"
---

# Famille 279 · Factoriser avec certitude au moyen d’un jeu fini de portes quantiques

Statut — Prépublication lue · appui local à CYC-0037 sur la pondération des prolongements  
Relevé — 2026-11-28  
Mots-clés — factorisation quantique exacte, ordre multiplicatif, probabilités dyadiques, prolongements d’un mot de ports  
Concepts — modele, uniforme, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 42)

## Questions et réponses

**Comment obtenir tous les facteurs premiers d’un entier avec certitude si les opérations quantiques disponibles sont fixées à l’avance ?** Un arbre vérifiable enregistre les divisions et permet de recalculer la probabilité des transitions réussies. Les filtres laissent exactement un quart de probabilité de succès à la préparation, ce qui permet de rendre la réponse certaine.

**Le circuit de factorisation exacte exige-t-il des portes choisies selon l’entier à factoriser ?** Le jeu de portes est fini, fixe et d’arité bornée. La famille uniforme a une taille polynomiale en longueur binaire et donne tous les facteurs premiers avec probabilité un.

**De quelles données a-t-on besoin pour corriger le biais de multiplicité au cycle 37 ?** Il faut, pour chaque mot de ports considéré, sa fraction de prolongements valides et un prolongement valide désigné. La correction peut alors égaliser les probabilités sur le témoin étudié.

## En mots simples

Une tentative peut donner un renseignement sur un diviseur sans révéler avec quelle probabilité ce renseignement est juste. On garde la trace des divisions jusqu’à obtenir un arbre que l’on sait vérifier. Cet arbre permet de retrouver après coup le poids des bonnes transitions. On ramène alors la chance de réussite à un quart exactement. Deux réflexions suffisent ensuite pour rendre la bonne réponse certaine.

## Ce qui a débloqué

- **Familles** — construction, probabilités
- **Sphère de départ** — théorie des nombres
- **Transformation** — Remplacer la répétition des essais par un contrôle différé de leurs probabilités dans un arbre de facteurs.
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Recalculer le poids des transitions réussies à partir de l’arbre vérifié. — ancrage : « L’arbre complet se vérifie en temps polynomial. Il permet de calculer après coup la probabilité exacte de chaque bonne transition. »
- **Hypothèse qui rend l’outil applicable** — Les filtres préparent une probabilité de succès connue exactement avant les réflexions. — ancrage : « Les filtres ramènent ensuite la probabilité de préparation à exactement $1/4$. »
- **Forme d’obstacle levé** — Il fallait supprimer jusqu’à la dernière possibilité d’échec avec des opérations fixées d’avance. — ancrage : « Deux réflexions quantiques successives placent tout l’état dans le sous-espace qui contient la bonne réponse. »
- **Ce que l’outil ne donne pas** — Pour le transfert au comptage, le filtre suppose que les effectifs de prolongements sont disponibles.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

**M1, unique manuscrit de la famille.** Pour tout entier binaire $N\ge 2$, le circuit décrit par OpenAI renvoie avec probabilité un la liste ordonnée des facteurs premiers de $N$, répétitions comprises. Un algorithme classique déterministe produit le circuit pour chaque longueur d’entrée en temps polynomial. Le nombre de portes et le nombre de qubits sont polynomiaux en cette longueur, même dans le pire cas. Les portes autorisées sont NOT, CNOT, Toffoli, Hadamard, $\operatorname{diag}(1,i)$, leurs inverses et leurs versions à un contrôle. [M1, p. 1, théorème 1.1.] [Manuscrit du 25 septembre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-quantum-factoring-over-a-fixed-finite-gate-set-September-25-2026/main.pdf)

L’ordre d’une unité $a$ modulo $m$ est le plus petit entier $r>0$ tel que $a^r\equiv1\pmod m$. Avec $n=\max(128,\lfloor\log_2 N\rfloor+1)$ et $2\le m<2^n$, un essai renvoie soit aucun candidat, soit un multiple positif de $r$ inférieur à $2^n$. Il renvoie $r$ avec la probabilité exacte $\varphi(r)2^{-\lceil\log_2 r\rceil-10}$, où $\varphi$ compte les résidus premiers avec $r$ et $\varphi(1)=1$. L’essai reçoit $m$ et $a$ sans connaître $r$. Quatre phases et une interpolation linéaire donnent une expérience dont les probabilités utiles peuvent être corrigées par deux tirages classiques. [M1, p. 3, équation (1), et p. 5–11, proposition 3.1 et lemmes 3.2–3.4.]

Des ordres locaux différents par leur puissance de deux permettent de scinder un composé impair par un PGCD. Le procédé construit aussi les factorisations de $p-1$ pour chaque facteur premier impair $p$, récursivement. L’arbre complet se vérifie en temps polynomial. Il permet de calculer après coup la probabilité exacte de chaque bonne transition. Réciproquement, toute suite de bonnes transitions engendre l’arbre complet. Cette double implication justifie le contrôle différé. Les filtres ramènent ensuite la probabilité de préparation à exactement $1/4$. Deux réflexions quantiques successives placent tout l’état dans le sous-espace qui contient la bonne réponse. [M1, p. 12–15, proposition 4.1, p. 17–19, proposition 5.2, figure 1, lemme 5.3 et équation (28), et p. 20–22, lemme A.1.]

## Une étape réutilisable pour les six lampes

**Fait du laboratoire.** Sur le cercle à six lampes de CYC-0037, les six fenêtres de trois bits successifs doivent contenir les deux valeurs. Une clause positive porte sur les lampes 1, 3 et 5, appelées ports. Parmi les sept mots de ports qu’elle accepte, $111$ a un seul prolongement aux trois autres lampes. Chacun des six mots mixtes en a trois. Tirer un mot complet au hasard puis le tester donne donc trois fois plus de poids à chaque mot mixte qu’à $111$. [Démonstration locale, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Bilan du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

**Transfert calculé.** Le lemme 5.1 permet d’égaliser ces probabilités avec des bits équitables en utilisant deux renseignements par mot de ports fixé, la fraction $s$ de ses prolongements valides et un prolongement valide désigné. Prenons le premier dans l’ordre lexicographique. On tire trois bits uniformes et une pièce choisit entre deux tests. Dans la première branche, on exige un prolongement valide, puis on le conserve avec la probabilité de la troisième colonne. Dans la seconde, on exige le prolongement désigné, puis on applique la quatrième colonne. Ce sont les paramètres $W=3$, $\delta=1/2$ et $z=1/16$ du lemme. [M1, p. 16, lemme 5.1, équation (24).]

| Ports fixés | $s$ | Conservation après validité | Conservation après égalité au mot désigné | Probabilité totale d’acceptation |
|---|---:|---:|---:|---:|
| $111$ | $1/8$ | $1$ | $0$ | $1/16$ |
| Chaque mot mixte | $3/8$ | $21/64$ | $1/64$ | $63/1024+1/1024=1/16$ |

Le terme $1/1024$ vient de la demi-probabilité de la seconde branche, du tirage d’un mot précis parmi huit et du dernier filtre à $1/64$. À ports équiprobables en entrée, les sept mots de ports admis ont ainsi le même poids parmi les succès. Le total initial de mots complets reste $1+6\times3=19$. Pour un câblage disjoint arbitraire, il faudrait déjà connaître les effectifs de prolongements nécessaires au filtre. Leur calcul rapide demeure ouvert dans le cycle.

**Verdict.** M1 fournit un contrôle classique exact de la correction d’un biais de multiplicité sur le témoin de CYC-0037. La factorisation exacte du théorème 1.1 relève du calcul quantique et laisse ouverte la décision classique de SAT.

**Contrôles et portée.** Lecture du PDF de 24 pages et de son extraction paginée, avec vérification sur les images à 200 dpi des pages 1, 5, 14, 16 et 19. Énumération locale des huit prolongements de chacun des sept mots de ports autorisés, puis calcul en fractions exactes des deux contributions. Le contrôle porte sur ce témoin et sur les paramètres cités. L’index de formalisation fourni ne comporte aucune entrée identifiée pour M1. Le circuit complet n’a pas été exécuté. La contre-lecture a été faite par le rédacteur seul, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui emploient chaque travail. [M1, p. 23–24](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-quantum-factoring-over-a-fixed-finite-gate-set-September-25-2026/main.pdf>).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| M. Agrawal, N. Kayal et N. Saxena, [*PRIMES is in P*](<https://doi.org/10.4007/annals.2004.160.781>) | 2004 | M1, réf. [1], p. 11,20–21. Vérifier la primalité en temps polynomial et adapter le comptage des racines dans l’annexe. | à verser |
| C. H. Bennett, [*Logical reversibility of computation*](<https://doi.org/10.1147/rd.176.0525>) | 1973 | M1, réf. [2], p. 3. Rendre les calculs classiques réversibles et effacer les registres de travail. | à verser |
| Gilles Brassard, Peter Høyer, Michele Mosca et Alain Tapp, [*Quantum amplitude amplification and estimation*](<https://arxiv.org/abs/quant-ph/0005055v1>) | 2002 | M1, réf. [4], p. 18–19. Transformer une probabilité exactement égale à un quart en succès certain. | à verser |
| R. Cleve, A. Ekert, C. Macchiavello et M. Mosca, [*Quantum algorithms revisited*](<https://arxiv.org/abs/quant-ph/9708016v1>) | 1998 | M1, réf. [5], p. 5. Transférer une phase par décalage contrôlé dans l’essai sur l’ordre. | à verser |
| G. L. Miller, [*Riemann’s hypothesis and tests for primality*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-quantum-factoring-over-a-fixed-finite-gate-set-September-25-2026/main.pdf#page=12>) | 1976 | M1, réf. [10], p. 12. Convertir les différences entre ordres locaux en diviseurs par un plus grand commun diviseur. | à verser |
| M. Mosca et C. Zalka, [*Exact quantum Fourier transforms and discrete logarithm algorithms*](<https://arxiv.org/abs/quant-ph/0301093v1>) | 2004 | M1, réf. [11], p. 8,18. Reprendre le calcul d’une probabilité par sommes de puissances et l’amplification exacte au seuil d’un quart. | à verser |
| V. R. Pratt, [*Every prime has a succinct certificate*](<https://doi.org/10.1137/0204018>) | 1975 | M1, réf. [15], p. 12. Emprunter la structure récursive des factorisations des prédécesseurs des nombres premiers. | à verser |
| P. W. Shor, [*Polynomial-time algorithms for prime factorization and discrete logarithms on a quantum computer*](<https://arxiv.org/abs/quant-ph/9508027v2>) | 1997 | M1, réf. [17], p. 7,12. Extraire l’ordre par fractions continues et scinder l’entier à partir de cet ordre. | à verser |
| T. Toffoli, [*Reversible computing*](<https://doi.org/10.1007/3-540-10003-2_104>) | 1980 | M1, réf. [18], p. 3. Compiler la simulation réversible dans la base de portes booléennes fixée. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-279/README.md`](../../../fiches/openai-math-279/README.md)
