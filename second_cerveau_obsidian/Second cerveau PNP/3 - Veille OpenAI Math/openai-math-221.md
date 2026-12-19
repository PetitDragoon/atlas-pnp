---
aliases:
  - "Famille 221 · La formule de Mézard–Parisi pour les verres de spins dilués"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-221/README.md"
---

# Famille 221 · La formule de Mézard–Parisi pour les verres de spins dilués

Statut — Lecture ciblée du manuscrit et transfert exact d’une identité au témoin de CYC-0032  
Relevé — 2026-11-28  
Mots-clés — pression, verres de spins dilués, méthode de cavité, SAT aléatoire, moments de spins, intersections triples  
Concepts — modele, asymptotique, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 36)

## Questions et réponses

**Comment déterminer le poids total de configurations qui partagent des interactions aléatoires quand le nombre de spins augmente ?** Pour calculer la pression, on décrit le voisinage d’un spin par des lois de champs locaux emboîtées. Chaque loi d’essai donne une prédiction à partir de l’ajout d’un site et de ses interactions. Sous les hypothèses de factorisation et de signe du manuscrit, l’infimum de ces prédictions est la pression limite.

**Que donne la limite de température nulle dans le modèle de clauses aléatoires de largeur paire ?** Pour des poids unitaires, elle détermine la limite en espérance du minimum de clauses violées par variable. On fait d’abord tendre le nombre de variables vers l’infini à température inverse fixée. Une limite nulle reste compatible avec une instance finie insatisfaisable.

**Quel moment distingue les règles 6, 7 et 8 du cycle 32 lorsque tous les comptes par paires coïncident ?** On code chaque violation par $+1$ et chaque réussite par $-1$. La somme du produit des trois signes vaut $-6$ dans U et $-14$ dans S. Avec les termes communs d’ordres inférieurs, cela donne respectivement une et zéro violation triple.

## En mots simples

Les mêmes spins entrent dans plusieurs interactions, si bien que les poids des configurations dépendent les uns des autres. On regarde de combien le logarithme du poids total changerait si on ajoutait un seul site. Une description du voisinage donne une valeur pour ce gain, avec une correction pour les interactions. En prenant la plus petite valeur approchable parmi ces descriptions, on retrouve la pression du grand système.

## Ce qui a débloqué

- **Familles** — variations, probabilités
- **Sphère de départ** — physique mathématique
- **Transformation** — Remplacer le calcul global de la pression par un infimum sur des lois d’essai de profondeur finie.
- **Sphère d’accueil** — optimisation
- **Outil** — Le calcul de cavité combine la contribution d’un site ajouté et celle de ses interactions. — ancrage : « Chaque prédiction combine le gain dû à l’ajout d’un site et une correction pour ses interactions. »
- **Hypothèse qui rend l’outil applicable** — L’interaction a une arité paire et son poids admet la factorisation assortie des conditions de signe et d’intégrabilité énoncées dans M1. — ancrage : « Sous les hypothèses de factorisation et de signe du manuscrit, l’infimum de ces prédictions est la pression limite. »
- **Forme d’obstacle levé** — Il fallait évaluer le poids total malgré les interactions partagées entre configurations. — ancrage : « Les mêmes spins entrent dans plusieurs interactions, si bien que les poids des configurations dépendent les uns des autres. »
- **Ce que l’outil ne donne pas** — La densité limite des violations dans le corollaire sur les clauses ne décide pas chaque instance finie.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Dans un système de $N$ spins à deux valeurs, les interactions favorisent certains réglages. La somme $Z_N$ des poids des $2^N$ réglages dépend des interactions tirées au hasard. Peut-on déterminer la limite de la **pression**, $F_N=N^{-1}\mathbb E[\log Z_N]$ ? M1, seul manuscrit de la famille, démontre que cette limite est l’infimum des prédictions obtenues en décrivant le voisinage d’un spin par des lois de champs locaux emboîtées. Chaque prédiction combine le gain dû à l’ajout d’un site et une correction pour ses interactions. [M1, p. 3–4, (2.8)–(2.13) et théorème 2.1] [Manuscrit d’OpenAI, 23 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Mezard-Parisi-formula-for-diluted-spin-glasses-September-23-2026/paper.pdf)

L’énoncé fixe une arité paire $p\ge2$, une densité $\alpha>0$ et les lois de l’interaction $\theta$ et du champ $h$. Le nombre d’interactions suit une loi de Poisson de moyenne $\alpha N$. Leurs positions sont indépendantes, uniformes parmi les $N$ sites et tirées avec remise. Les interactions et les champs sont tirés indépendamment selon leurs lois respectives. Il faut $\mathbb E\max_s|\theta(s)|+\mathbb E|h|<\infty$. Pour chaque tuple de spins $s$, le poids doit s’écrire $e^{\theta(s)}=a(1+b\prod_\ell f_\ell(s_\ell))$, avec $a>0$, $|b\prod_\ell f_\ell(s_\ell)|<1$ presque sûrement, les $f_\ell$ indépendantes de même loi, $b$ indépendant de ces fonctions, et $\mathbb E[(-b)^n]\ge0$ fini pour tout entier $n\ge1$. Le multiplicateur $a$ peut dépendre des autres facteurs. L’infimum porte sur toutes les profondeurs **finies** $r\ge0$, les lois d’essai admissibles et, pour $r\ge1$, les exposants $0<m_1<\cdots<m_r<1$. Le théorème autorise un infimum non atteint. [M1, p. 2–4, (2.1)–(2.13)]

Pour SAT, le corollaire 10.2 porte sur des clauses aléatoires de largeur **paire** $K\ge2$, à signes indépendants équiprobables, pondérées par $W\ge0$ intégrable et indépendant des signes. Pour tout $\beta>0$, violer une clause multiplie le poids d’un réglage par $e^{-\beta W}$. Avec $W=1$, si $v_N$ est le minimum de clauses violées, alors $\mathbb E[v_N]/N$ converge vers $-g$. En notant $I(\beta)$ l’infimum à température inverse $\beta$, le manuscrit donne $g\le I(\beta)/\beta\le g+\log(2)/\beta$. On prend la limite en $N$ à $\beta$ fixé, puis $\beta\to\infty$. Même une valeur limite nulle serait compatible avec une violation sur certaines instances finies. La remarque 10.4 renvoie le cas de largeur trois à un travail distinct utilisant une autre fonctionnelle. [M1, p. 34–35, corollaires 10.2–10.3 et remarque 10.4]

## L’étape de preuve qui sert au cycle 32

**Fait du manuscrit.** Prenons $k$ copies du système, appelées répliques. Une fois leurs configurations fixées, regarder le même site dans toutes les copies produit un mot de $k$ signes. La preuve du lemme 8.2 reconstruit sa fréquence $\pi(e)$ parmi les sites en développant l’indicatrice de ce mot. Pour chaque ensemble $S$ de positions, $R_S$ est la moyenne sur les sites du produit des spins des copies désignées, avec $R_\varnothing=1$. Pour $e\in\{-1,1\}^k$,

$$
\pi(e)=2^{-k}\sum_{S\subseteq\{1,\ldots,k\}}R_S\prod_{j\in S}e_j .
$$

Dans sa preuve de la pression, le manuscrit contrôle les fluctuations de ces moments pour remplacer les observations à plusieurs sites uniformes par des messages indépendants. L’identité affichée est déjà exacte pour toute table finie de signes, avant les estimations de concentration. [M1, p. 30–32, lemmes 8.1–8.2 et proposition 8.3]

**Fait du laboratoire.** Les instances U et S de CYC-0032 ont six lampes et huit règles ajoutées. Vingt réglages satisfont le cercle de base. Les huit comptes individuels de violations et les vingt-huit comptes étiquetés par paires coïncident. Seules les règles 6, 7 et 8 forment un triangle dans le graphe des paires de violations compatibles. Le comptage de leur intersection donne un réglage dans U et zéro dans S. [Témoins, règles et preuve du cycle 32, § 3–4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Transfert et test.** Dans l’identité du manuscrit, remplaçons les sites par les vingt réglages du cercle et les répliques par les trois colonnes de règles 6, 7 et 8. Dans chaque colonne, écrivons $+1$ si la règle est violée, $-1$ sinon. La fréquence du mot $(+1,+1,+1)$, multipliée par vingt, donne le nombre cherché. Voici les sommes de produits sur les vingt lignes, soit $20R_S$ pour chaque sous-ensemble de colonnes.

| Colonnes prises dans le produit | U | S |
|---|---:|---:|
| Aucune | 20 | 20 |
| 6 seule, 7 seule, 8 seule | −16, −10, −16 | −16, −10, −16 |
| Paires (6,7), (6,8), (7,8) | 10, 16, 10 | 10, 16, 10 |
| Trio (6,7,8) | −6 | −14 |

Les sept premiers termes totalisent $14$. Le développement donne donc $(14-6)/8=1$ violation triple dans U et $(14-14)/8=0$ dans S. Une fois ce compte soustrait, l’inclusion-exclusion du cycle donne respectivement $20-29+10-1=0$ et $20-29+10-0=1$ solution. L’énumération des 64 mots retrouve dans S le seul survivant, $\mathtt{001001}$. Le graphe du cycle permet de choisir le trio à mesurer. L’identité indique précisément quelle information ce test ajoute, sans fournir cette mesure à partir des paires. [Bilan de CYC-0032](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md)

**Verdict.** La preuve de M1 fournit une seconde écriture exacte du comptage qui sépare les deux instances de CYC-0032. La formule thermodynamique concerne une moyenne sur des systèmes aléatoires et ne décide pas la satisfaisabilité d’un cercle donné.

**Contrôles et portée.** Les 36 repères du texte paginé correspondent aux 36 pages du PDF. Les passages ciblés des sections 2, 8, 9 et 10 ont été relus, avec contrôle sur les images à 200 dpi des pages 2, 4, 31, 34 et 35 pour les hypothèses, le facteur $2^{-k}$, les signes et l’ordre des limites. Les 36 moments simples et doubles et les deux moments triples ont été recalculés à partir des règles originales sur les vingt réglages. La vérification porte sur ce transfert et ces énoncés. L’index Lean fourni ne répertorie pas ce manuscrit. Il n’y a eu ni compilation locale, ni audit indépendant de la démonstration physique ou de cette fiche.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 35–36](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Mezard-Parisi-formula-for-diluted-spin-glasses-September-23-2026/paper.pdf#page=35), à la révision `3344da59`, et les passages qui emploient ces travaux. Les pages indiquées dans le tableau sont celles des emplois.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Michael Aizenman et Pierluigi Contucci, *On the stability of the quenched state in mean-field spin-glass models* | 1998 | M1, p. 15, réf. [1]. Les identités de stabilité stochastique motivent le calcul par perturbations. | à verser |
| Michael Aizenman, Robert Sims et Shannon L. Starr, [*Extended variational principle for the Sherrington–Kirkpatrick spin-glass model*](<https://doi.org/10.1103/PhysRevB.68.214403>) | 2003 | M1, p. 13, réf. [2]. L’ajout de sites donne le schéma variationnel pour la borne inférieure. | à verser |
| Adriano Barra et Luca De Sanctis, *Stability properties and probability distributions of multi-overlaps in dilute spin glasses* | 2007 | M1, p. 15, réf. [3]. Les identités de recouvrement multiple dans les modèles dilués guident le calcul perturbatif. | à verser |
| Bradley Efron et Charles Stein, *The jackknife estimate of variance* | 1981 | M1, p. 17, réf. [8]. L’inégalité de variance pour le remplacement indépendant d’une coordonnée donne la concentration. | à verser |
| Silvio Franz et Michele Leone, *Replica bounds for optimization problems and diluted spin systems* | 2003 | M1, p. 12, réf. [9]. L’interpolation adaptée aux systèmes dilués fournit la borne supérieure. | à verser |
| Stefano Ghirlanda et Francesco Guerra, [*General properties of overlap probability distributions in disordered spin systems. Towards Parisi ultrametricity*](<https://doi.org/10.1088/0305-4470/31/46/006>) | 1998 | M1, p. 15, réf. [10]. L’auto-moyennage engendre des identités entre les observations de plusieurs copies. | à verser |
| Francesco Guerra, [*Broken replica symmetry bounds in the mean field spin glass model*](<https://doi.org/10.1007/s00220-002-0773-5>) | 2003 | M1, p. 12, réf. [11]. L’interpolation relie la pression du système et la famille de lois d’essai. | à verser |
| Marc Mézard et Giorgio Parisi, *The Bethe lattice spin glass revisited* | 2001 | M1, p. 5, réf. [12]. Le calcul des moyennes en puissance donne l’expression hiérarchique d’essai. | à verser |
| Dmitry Panchenko, *Spin glass models from the point of view of spin distributions* | 2013 | M1, p. 13, réf. [14]. La comparaison de cavité est écrite en termes de distributions de spins. | à verser |
| Dmitry Panchenko et Michel Talagrand, *Bounds for diluted mean-fields spin glass models* | 2004 | M1, p. 12, réf. [16]. L’interpolation sur un nombre fini de niveaux borne la pression. | à verser |
| David Ruelle, [*A mathematical reformulation of Derrida’s REM and GREM*](<https://doi.org/10.1007/BF01210613>) | 1987 | M1, p. 5, réf. [17]. Les poids en cascade sous-tendent les identités de moyennes emboîtées. | à verser |
| L. Viana et A. J. Bray, *Phase diagrams for dilute spin glasses* | 1985 | M1, p. 34, réf. [18]. La spécialisation aux interactions par paires donne l’application au modèle dilué. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-221/README.md`](../../../fiches/openai-math-221/README.md)
