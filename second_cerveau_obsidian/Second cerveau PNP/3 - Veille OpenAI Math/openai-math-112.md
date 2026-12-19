---
aliases:
  - "Famille 112 · Dépasser l’exposant en racine carrée pour les circuits OU–ET–OU"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-112/README.md"
---

# Famille 112 · Dépasser l’exposant en racine carrée pour les circuits OU–ET–OU

Statut — Prépublication d’OpenAI du 23 septembre 2026. Déclaration et preuve Lean déposées, compilation non reproduite ici.  
Relevé — 2026-11-28  
Mots-clés — complexité des circuits, profondeur trois, largeur des clauses, restrictions aléatoires, corrélation, Gap-MCSP  
Concepts — borne, modele, restriction, uniforme, transfert, asymptotique, meta
Repasse — 2026-12-02, GPT (repasse complète, lot 26)

## Questions et réponses

**Comment montrer qu’un langage facile à décider exige pourtant beaucoup de portes dans un circuit à trois couches ?** Le langage contient dans ses entrées les paramètres qui permettent de choisir une sous-fonction difficile. La preuve borne la proportion d’entrées acceptées que peut couvrir chaque porte intermédiaire, puis compare leur somme à la proportion que le circuit doit accepter.

**Quel modèle de circuits est visé par le minorant qui dépasse toute exponentielle en A√n ?** Le modèle est OU–ET–OU de profondeur trois et d’arité arbitraire. Toutes les portes, y compris les OU du bas et la sortie, sont comptées. Un même langage de P exige la borne à toutes les longueurs assez grandes pour chaque constante A.

**Pourquoi ce minorant ne se transporte-t-il pas aux séparateurs Gap-MCSP de profondeur libre ?** Le mécanisme de la preuve exploite les CNF reliées au OU de sortie. Les DAG du cycle 5 peuvent avoir une profondeur quelconque et doivent décider une autre promesse, sur une table explicite.

## En mots simples

On veut décider un langage par un circuit qui ne comporte que trois couches. Chaque porte du milieu peut à elle seule obliger la sortie à accepter. On fixe une partie de l’entrée de façon que chacune de ces portes couvre très peu des entrées à accepter. Il en reste pourtant une proportion appréciable à couvrir. Le circuit doit donc comporter beaucoup de portes.

## Ce qui a débloqué

- **Familles** — décomposition, probabilités
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Fixer certains paramètres de l’entrée afin d’obtenir une sous-fonction difficile et mesurer la part des entrées acceptées que peut couvrir chaque conjonction intermédiaire (M1, § 5).
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Décomposer les conjonctions de largeur bornée en morceaux disjoints à peu de clauses pour borner leurs corrélations. — ancrage : « Une borne de moment contrôle simultanément les CNF peu denses, puis la partition avec $\eta=1/8$ contrôle toutes celles de largeur $b$. »
- **Hypothèse qui rend l’outil applicable** — L’activation d’une seule conjonction intermédiaire entraîne l’acceptation par le circuit exact. — ancrage : « La dernière étape du manuscrit exige que l’activation d’une porte intermédiaire suffise à faire accepter l’entrée. »
- **Forme d’obstacle levé** — Forcer un grand nombre de portes pour couvrir une proportion appréciable d’entrées acceptées. — ancrage : « La preuve borne la proportion d’entrées acceptées que peut couvrir chaque porte intermédiaire, puis compare leur somme à la proportion que le circuit doit accepter. »
- **Ce que l’outil ne donne pas** — La croissance du rapport dans l’exposant laisse ouverte une amélioration par une puissance fixe de la longueur.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

**[Manuscrit, p. 1, théorème 1.1]** Un même langage $L$ se décide en temps polynomial et demande, pour chaque constante $A>0$, plus de $2^{A\sqrt n}$ portes OU–ET–OU à **toute longueur $n$ assez grande**. La machine et son polynôme de temps sont fixés avant $A$. Les circuits peuvent changer à chaque longueur. **[Inférence pour le laboratoire]** CYC-0005 demande un minorant pour un séparateur de Gap-MCSP à profondeur libre. La dernière étape du manuscrit exige que l’activation d’une porte intermédiaire suffise à faire accepter l’entrée. Un seul XOR peut déjà faire échouer cette implication. [Manuscrit, p. 1][p1] · [Bilan de CYC-0005][c5]

## Quel calcul résiste aux trois couches ?

**[Manuscrit, p. 1–2]** Les OU du bas lisent des littéraux ou des constantes, les ET du milieu réunissent leurs clauses en CNF, et le OU du haut accepte si une de ces CNF est vraie. L’arité est arbitraire et une clause peut alimenter plusieurs ET. Les négations d’entrée sont gratuites. La taille $S_3(f_n)$ compte toutes les portes. La convention est explicite, « Every bottom gate and the output gate are counted. » Compter uniquement les ET du milieu rendrait le problème trivial, car toute fonction booléenne possède une représentation par une seule CNF, éventuellement immense. L’énoncé exact est $\lim_{n\to\infty}\log_2 S_3(f_n)/\sqrt n=+\infty$. Il laisse ouverte une borne $2^{n^{1/2+\varepsilon}}$ pour un $\varepsilon>0$ fixé. [Théorème 1.1][p1] · [Comparaison des exposants, p. 2][p2]

**[Manuscrit, p. 12–14, définition 5.1 et propositions 5.2–5.3]** Le mot contient des données et les paramètres du calcul à effectuer. Pour $d=\lfloor n/5\rfloor<64$, la machine rejette. Ensuite elle lit $d$ bits de données, un hachage linéaire, un polynôme unitaire $P$ de degré $r=\lceil d^{2/3}\rceil$, puis les coefficients d’un second polynôme. Elle évalue ce dernier au point haché dans l’anneau $\mathbb F_2[Z]/(P)$ et accepte si le coefficient constant du reste vaut zéro. L’évaluation fonctionne aussi lorsque $P$ est réductible. Pour la preuve, on choisit un $P$ irréductible puis on fixe des paramètres qui rendent la fonction des seuls bits de données difficile. L’exécution ordinaire reçoit ces bits dans l’entrée. Elle n’a donc aucune recherche de paramètres difficiles à accomplir. [Définition des blocs, p. 12][p12] · [Critère d’acceptation (31) et complexité, p. 13][p13] · [Choix de la restriction, p. 14][p14]

## Comment intervient la largeur des CNF ?

| Passage du manuscrit | Hypothèse et usage dans la preuve |
| --- | --- |
| [Lemme 3.1, p. 4][p4] et [figure 1, p. 7][p7] | Les variables restent libres indépendamment avec probabilité $p$, les autres sont fixées uniformément. Une CNF de largeur au plus $k$ devient une combinaison signée de CNF de largeur au plus $b$. Si $\theta=\sum_{\ell=b+1}^{k}\binom{k}{\ell}(2p/(1-p))^\ell<1$, la masse absolue des coefficients est majorée **en espérance** par $1/(1-\theta)$. En remontant les chemins de clauses violées, leur nombre est compensé par leur poids réciproque. Le majorant est indépendant du nombre de clauses. |
| [Lemme 4.1, p. 9][p9] | Pour $b\ge1$ et $\eta>0$ fixés, toute CNF de largeur $b$ sur $m\ge1$ variables se partitionne en au plus $2^{\eta m}$ CNF de même largeur, avec au plus $M(b,\eta)m$ clauses par pièce. Leurs ensembles de solutions sont disjoints. La preuve sépare les affectations selon qu’elles satisfont ou falsifient le cœur commun d’une famille de clauses. Chaque affectation satisfaisante suit une seule branche. |
| [Proposition 5.3, p. 14][p14] et [inégalité (47), p. 17][p17] | Un hachage injectif sur le sous-cube et l’interpolation dans le corps fini fournissent des signes à indépendance limitée. Une borne de moment contrôle simultanément les CNF peu denses, puis la partition avec $\eta=1/8$ contrôle toutes celles de largeur $b$. En posant $m_0=B\sqrt d$ pour une constante $B$ choisie après $A$, le lemme 3.1 permet d’obtenir $\lvert\mathbb E[gH]\rvert\le 6\cdot2^{-m_0/16}$ pour chaque CNF $H$ de largeur $k$ sur les données. Ici $g$ vaut $+1$ sur les données acceptées et $-1$ ailleurs, sous la loi uniforme. |

**[Manuscrit, p. 17–18, (48)–(51)]** Le test constamment vrai donne $\Pr[g=1]\ge1/4$ pour les grandes longueurs. Supposons un circuit exact à $S\le2^{A\sqrt n}$ portes. Dans chaque CNF du milieu, retirer les clauses de largeur supérieure à $k$ coûte au plus $S2^{-k}$ en probabilité d’erreur. Avant cette troncature, chaque CNF $H$ alimentant la sortie vérifie $gH=H$ point par point. En sommant sur au plus $S$ portes médianes, on obtient $\Pr[g=1]\le 6S2^{-m_0/16}+S^2 2^{-k}$. Le choix de $k$ et $B$ fait tendre ce majorant vers zéro. Le partage d’une clause entre plusieurs ET est permis dans ce décompte. [Densité minimale, p. 17][p17] · [Contradiction finale, p. 18][p18]

## Qu’apprenons-nous pour nos cycles ?

- **[Inférence · CYC-0005]** Le cycle obtient $N-o(N)$ portes non affines pour tout DAG correct sur la promesse, où $N=2^n$ est la longueur de la table lue. La magnification demande d’exclure des séparateurs extérieurs de taille $N^{1+\varepsilon}$ pour un même $\varepsilon>0$, aux seuils et longueurs du cycle. Dans la famille 112, la fonction à calculer est l’appartenance à $L$. Simuler sa machine polynomiale par des circuits binaires à profondeur libre fournit des DAG de taille polynomiale pour ce même $L$. Un transfert demanderait à la fois un lien avec la promesse et un argument traitant les portes générales. [Énoncé local][s5] · [Borne et quantificateurs de magnification][c5]
- **[Inférence · CYC-0009]** Prenons $f(u,v)=u\mathbin{\mathrm{XOR}}v$ et le signal $H=u$. À $(1,1)$, $H=1$ et le signe $g=2f-1$ vaut $-1$, donc $gH=-1$. L’identité de la p. 18 échoue. Un témoin concret du cycle mesure l’enjeu sur les vraies tables. Pour $n=44$, $c=1$ et $\beta=1/4$, la fonction sous le masque coûte au plus une porte et a degré au plus deux. Sa parité sur les huit adresses d’un sous-cube de dimension trois est donc paire, même après ajout du masque affine. Sept XOR donnent un test dont les probabilités d’acceptation sont $0$ sous la loi masquée et $1/2$ sous la loi uniforme. Le test distingue ces lois à une longueur et rejette aussi la table nulle, une instance OUI. La conjecture du cycle aux longueurs arbitrairement grandes reste ouverte. [Contre-épreuve et code][test9] · [Fiche du quotient affine][memo9]
- **[Inférence · CYC-0008]** Le lemme 4.1 s’applique directement à une véritable 3-CNF avant projection. Son coût autorise jusqu’à $2^{\eta m}$ pièces pour $\eta$ fixé. Le bord adverse du cycle demande une représentation exacte de « garde vraie ou parité paire » sur $q+1$ bits. Toute clause qui exclut un mot doit lire les $q+1$ bits, car retourner n’importe lequel de ces bits rend le mot accepté. Il faut $2^{q-1}$ clauses sans auxiliaires. À $q=8$, cela donne 128 clauses de largeur neuf. La largeur fixe $b=3$ à l’entrée ne passe donc pas à la relation projetée. [Bilan de CYC-0008][c8] · [Fiche sur les supports aux fusions][memo8]

## Contrôles et statut des pièces

**[Dépôt]** Révision examinée du dépôt openai/math — 3344da59991ed94f9ba711217b29c1d760badfa6. Le type Lean fixe le langage, la machine et sa borne de temps avant de quantifier $A$, la longueur et les circuits. La preuve dans Main.lean combine les lemmes sur la machine et sur la borne de taille. Le fichier de comparaison fournit séparément le type attendu avec un emplacement de preuve marqué *sorry*. La lecture porte sur le manuscrit et ces déclarations, sans compilation locale ni audit transitif des axiomes. [Portée annoncée][scope] · [Preuve déposée, lignes 8–16][lean] · [Modèle et taille du circuit][model] · [Énoncé de comparaison][challenge]

**[Contrôles de lecture]** Le PDF original compte 20 pages, numérotées de 1 à 20 comme dans le fichier. Empreinte SHA-256 du PDF — cdf62ece9339404658e0e1f68077e09d86a5ee1b1f3dfaf3d67e324bc5d0586b. Texte extrait sur les 20 pages. Relecture ciblée sur le rendu à 205 ppp des p. 1, 4, 7, 9, 12–14 et 16–18, dont les formules du tableau, les quantificateurs et la figure du comptage à rebours. Les quatre lignes du XOR, les 128 mots exclus du bord gardé et la contre-épreuve à sept XOR de CYC-0009 ont été recalculés. Les passes texte, objections et formules ont été conduites par le même lecteur. L’audit indépendant de la lecture (vingt affirmations de la fiche tirées au hasard et contrôlées sur le PDF, selon la méthode de lecture), la vérification de chaque équation intermédiaire et l’examen par les pairs restent à faire. [PDF intégral][p1] · [Rejeu du témoin local][test9]

[p1]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Beyond-the-Square-Root-Exponent-for-Depth-Three-Boolean-Circuits-September-23-2026/main.pdf
[p2]: https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Beyond-the-Square-Root-Exponent-for-Depth-Three-Boolean-Circuits-September-23-2026/main.pdf#page=2
[p4]: https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Beyond-the-Square-Root-Exponent-for-Depth-Three-Boolean-Circuits-September-23-2026/main.pdf#page=4
[p7]: https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Beyond-the-Square-Root-Exponent-for-Depth-Three-Boolean-Circuits-September-23-2026/main.pdf#page=7
[p9]: https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Beyond-the-Square-Root-Exponent-for-Depth-Three-Boolean-Circuits-September-23-2026/main.pdf#page=9
[p12]: https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Beyond-the-Square-Root-Exponent-for-Depth-Three-Boolean-Circuits-September-23-2026/main.pdf#page=12
[p13]: https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Beyond-the-Square-Root-Exponent-for-Depth-Three-Boolean-Circuits-September-23-2026/main.pdf#page=13
[p14]: https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Beyond-the-Square-Root-Exponent-for-Depth-Three-Boolean-Circuits-September-23-2026/main.pdf#page=14
[p17]: https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Beyond-the-Square-Root-Exponent-for-Depth-Three-Boolean-Circuits-September-23-2026/main.pdf#page=17
[p18]: https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Beyond-the-Square-Root-Exponent-for-Depth-Three-Boolean-Circuits-September-23-2026/main.pdf#page=18
[scope]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/112.md
[lean]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/Computability/DepthThree/Main.lean#L8-L16
[model]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/DepthThree.lean#L39-L59
[challenge]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/DepthThree.lean#L133-L140
[s5]: ../../laboratoire/01_PROBLEM/cycle-0005/spec.md
[c5]: ../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0005.md
[c8]: ../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0008.md
[memo8]: ../35-compression-non-constante-aux-fusions.md
[test9]: ../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0009-contradiction.md
[memo9]: ../38-quotient-et-tests-tables-masquees.md

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où il emploie ces travaux. [M1, p. 19–20](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Beyond-the-Square-Root-Exponent-for-Depth-Three-Boolean-Circuits-September-23-2026/main.pdf#page=19)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Alon et al., *A fast and simple randomized parallel algorithm for the maximal independent set problem* | 1986 | M1, réf. 1, p. 13 · L’évaluation d’un polynôme aléatoire donne des signes à indépendance limitée sur les points distincts. | à verser |
| Dell et al., *Exponential time complexity of the permanent and the Tutte polynomial* | 2014 | M1, réf. 2, p. 8–10 · Rend disjointes les branches de la partition pour additionner leurs corrélations. | à verser |
| Erdős et Rado, *Intersection theorems for systems of sets* | 1960 | M1, réf. 3, p. 9 · Garantit un ensemble de clauses à cœur commun permettant une bifurcation. | à verser |
| Impagliazzo et al., *Which problems have strongly exponential complexity?* | 2001 | M1, réf. 8, p. 8–12 · Contrôle les occurrences et le nombre de branches lors de la décomposition en formules peu denses. | [[1 - Fiches de fond/68-sparsification-partition-et-recouvrement\|Fiche du carnet]] |
| Krawczyk, *LFSR-based hashing and authentication* | 1994 | M1, réf. 9, p. 13 · Famille de hachages linéaires dont une différence non nulle a une image uniforme. | à verser |
| Paturi et al., *Exponential lower bounds for depth three Boolean circuits* | 2000 | M1, réf. 12, p. 12 · Inclut l’indice dans l’entrée pour qu’un même évaluateur contienne des sous-fonctions difficiles. | à verser |

## Corrections

- **2 décembre 2026, direction, sur signalement de GPT pendant la repasse complète (lot 26).** Dans « Contrôles et statut des pièces », « l'audit indépendant de vingt références » laissait croire à vingt notices bibliographiques, alors que la bibliographie du manuscrit en compte douze. Il s'agit de l'audit de la lecture prévu par la méthode : vingt affirmations de la fiche, tirées au hasard et contrôlées sur le PDF. Cet audit n'a pas été fait. La phrase le dit maintenant explicitement.

## Liaisons

- compare : [[1 - Fiches de fond/27-gap-mcsp-portes-non-affines|Un circuit qui distingue les tables faciles peut-il utiliser peu de portes non affines ?]] (compare une borne OU–ET–OU aux circuits généraux de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-112/README.md`](../../../fiches/openai-math-112/README.md)
