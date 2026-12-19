---
aliases:
  - "Famille 119 · Quel bit résiste le mieux au bruit sur le cube ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-119/README.md"
---

# Famille 119 · Quel bit résiste le mieux au bruit sur le cube ?

Statut — Deux prépublications mathématiques. Reconstruction d’un mot manquant testée sur le modèle de CYC-0013.  
Relevé — 2026-11-28  
Mots-clés — Courtade–Kumar, affinité de Hellinger, bruit indépendant, coefficients de Walsh, parité gardée, mot manquant  
Concepts — uniforme, borne, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 27)

## Questions et réponses

**Quel bit garder pour en apprendre le plus possible sur une suite de bits dont chacun risque d’être inversé ?** Pour des bits indépendants et équitables, lire une seule coordonnée atteint le maximum. Cette même lecture atteint aussi la borne qui compare les lois des observations associées aux deux sorties du résumé.

**Quel résumé booléen d’un cube uniforme maximise l’information sur le vecteur après bruit indépendant ?** Dans le modèle étudié, lire une seule coordonnée atteint le maximum. La fiche distingue l’information mutuelle et l’affinité de Hellinger utilisées par les deux manuscrits.

**Sous quelle promesse les marges du bord permettent-elles de localiser une omission dans une parité gardée ?** Lorsque le support de référence est connu et qu’un seul mot a disparu, la variation des comptes par coordonnée en livre les bits. Les mêmes fréquences individuelles laissent indécise la coïncidence des deux lampes en général.

## En mots simples

On doit garder un seul bit avant que des erreurs ne touchent la suite. On pourrait le faire dépendre de toutes les positions dans l’espoir qu’il résiste mieux au bruit. Quand les bits sont indépendants et équitables et que les erreurs se produisent indépendamment au même taux, une seule position atteint le maximum. La preuve suit la perte d’information à mesure que le bruit augmente.

## Ce qui a débloqué

- **Familles** — décomposition, flot et potentiel
- **Sphère de départ** — information
- **Transformation** — Couper le cube en deux faces et suivre un profil de dissipation le long du bruit. Le second manuscrit suit aussi l’affinité entre les deux lois conditionnelles.
- **Sphère d’accueil** — analyse
- **Outil** — Une récurrence sur les deux faces du cube borne la perte instantanée d’information avant intégration. — ancrage : « La preuve réunit les deux faces d’un cube en conservant leur moyenne et leur entropie, borne la vitesse de perte d’information par récurrence sur la dimension, puis intègre cette borne le long du bruit. »
- **Hypothèse qui rend l’outil applicable** — Les bits d’entrée sont indépendants et équitables, et les inversions indépendantes ont toutes le même taux. — ancrage : « Quand les bits sont indépendants et équitables et que les erreurs se produisent indépendamment au même taux, une seule position atteint le maximum. »
- **Forme d’obstacle levé** — Il fallait comparer une lecture d’une seule position à tous les résumés possibles de la suite. — ancrage : « Quel résumé renseigne le mieux sur le vecteur bruité tout entier ? Lire une seule coordonnée atteint le maximum d’information. »
- **Ce que l’outil ne donne pas** — Dans l’application aux mots absents, le cardinal et les marges peuvent désigner le même candidat pour deux supports différents.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Synthèse générale

On tire des bits indépendants et équitables. Avant que chacun risque d’être inversé, on en garde un résumé d’un bit. Quel résumé renseigne le mieux sur le vecteur bruité tout entier ? Lire une seule coordonnée atteint le maximum d’information. Le premier manuscrit traite même un résumé aléatoire. Le second mesure combien le bruit permet encore de distinguer les deux sorties du résumé, puis en déduit la même borne d’information pour les résumés booléens.

Pour le laboratoire, une identité employée dans ces preuves donne un résultat plus concret que la borne globale. Si un seul mot manque dans un support connu, chaque marge de coordonnées révèle un bit du mot. CYC-0013 calcule déjà ces marges. Un exemple montre aussi comment elles peuvent désigner un faux candidat dès que la promesse d’omission unique tombe.

## Ce que démontrent les manuscrits

**M1 · Contraction de l’information binaire.** L’entrée $X$ est uniforme sur $\{-1,1\}^n$. L’observation est $Y_i=X_i Z_i$, où les signes de bruit $Z_i$ sont indépendants entre eux et du couple formé par $X$ et son résumé $U$, avec $\mathbb E Z_i=\rho$. Le résumé aléatoire est décrit par sa moyenne conditionnelle $u(x)=\mathbb E[U\mid X=x]$. On note $H(r)$ l’entropie en logarithmes naturels d’un signe dont la probabilité d’être positif est $(1+r)/2$, et $\psi(r)=\log 2-H(r)$. Pour tout entier fini $n\ge0$, tout $u$ à valeurs dans $[-1,1]$ et tout $-1\le\rho\le1$, le théorème donne

$$
I(U;Y)\le \psi\!\left(|\rho|\,\psi^{-1}(I(U;X))\right).
$$

L’inverse est pris sur la branche croissante des arguments non négatifs. Pour $n\ge1$, les résumés de moyenne conditionnelle $u(x)=a x_i$, $|a|\le1$, atteignent cette borne. Si $U=f(X)$ est déterministe de moyenne $m$, l’information initiale vaut $H(m)$. Pour $0<|m|<1$ et $0<|\rho|\le1$, la borne affinée est strictement inférieure à la borne universelle $\psi(|\rho|)$. La preuve réunit les deux faces d’un cube en conservant leur moyenne et leur entropie, borne la vitesse de perte d’information par récurrence sur la dimension, puis intègre cette borne le long du bruit. [M1, p. 1, théorème 1.1 ; p. 2, corollaire 1.2 ; p. 3–4 et 26–27, mécanisme et intégration.] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-binary-information-contraction-on-the-discrete-cube-September-24-2026/main.pdf)

**M2 · Contraction de Hellinger.** Écrivons $J(t)=\sqrt{1-t^2}$ pour distinguer ce profil de l’entropie de M1. Pour tout $n\ge1$, toute $f:\{-1,1\}^n\to\{-1,1\}$ de moyenne $m$ et tout $\rho\in[-1,1]$, en posant $T_\rho f(y)=\mathbb E[f(X)\mid Y=y]$, on a

$$
J(m)-\mathbb E J(T_\rho f)\le 1-\sqrt{1-\rho^2}.
$$

Les deux sorties peuvent avoir des probabilités différentes. Pour $f$ non constante, le membre de gauche est $J(m)$ fois la perte d’affinité entre les deux lois de $Y$ conditionnées par $f(X)=+1$ ou $-1$. Les fonctions $f(x)=\pm x_i$ atteignent l’égalité à tout niveau de bruit. M2 établit d’abord l’inégalité par récurrence lorsque $\sqrt{1-\rho^2}\le0{,}84$, avec des certificats arithmétiques exacts, puis exclut un premier franchissement de la borne dans le domaine restant. Par convexité, il en déduit qu’en **bits**, pour une probabilité d’inversion $\varepsilon=(1-\rho)/2\in[0,1/2]$, l’information est au plus $1-h_2(\varepsilon)$, où $h_2$ est l’entropie binaire en base deux. [M2, p. 1, théorème 1.1 ; p. 4, théorème 3.1 ; p. 10, lemme 4.1 ; p. 33–34, corollaire 8.1 ; annexe B, p. 36–49.] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hellinger-contraction-with-arbitrary-Boolean-output-bias-September-24-2026/main.pdf)

## CYC-0013 · Lire le mot absent dans les marges

**Fait du laboratoire.** Le cycle projette les clauses sur $k\ge4$ bits visibles. Il obtient un support $R$ où chaque mot compatible compte une fois, quel que soit son nombre de prolongements privés. Le modèle candidat $T$ accepte tout sur une valeur du bit de garde, et impose une parité sur l’autre. Le détecteur compte les mots, calcule la différence des effectifs entre les valeurs 1 et 0 de chaque bit, puis vérifie la réparation du diagramme pour les phases de parité candidates. [Démonstration de CYC-0013](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md)

**Inférence de transfert.** Codons les bits 0 et 1 par les signes $-1,+1$. La marge du port $i$ est $d_i(R)=\sum_{x\in R} x_i$. Divisée par $2^k$, c’est le coefficient de Walsh de degré un $\widehat{\mathbf1_R}(\{i\})$ de l’indicatrice du support. Les manuscrits utilisent l’identité $T_\rho\chi_S=\rho^{|S|}\chi_S$ pour les produits de signes $\chi_S(x)=\prod_{i\in S}x_i$. Si $T\setminus R=\{w\}$ et $R\subset T$, soustraire les deux indicatrices laisse la seule masse portée par $w$. Par conséquent,

$$
d_i(T)-d_i(R)=w_i,\qquad
\widehat{T_\rho(\mathbf1_T-\mathbf1_R)}(\{i\})=\rho\,2^{-k}w_i .
$$

La première égalité donne directement le mot candidat à partir des marges que le cycle possède déjà. La seconde indique ce qu’il en reste après des inversions indépendantes. Le signe est récupérable si $\rho$ est connu et non nul et si chaque coefficient de la différence est connu avec une erreur strictement inférieure à $|\rho|2^{-k}$. À $\rho=0$, le bruit efface la position du trou. [M1, p. 26, preuve du théorème 1.1 ; M2, p. 3–4, § 2.]

**Test exact à quatre ports.** Prenons la première coordonnée pour garde, active à zéro, et une parité paire sur les trois autres. Le modèle $T$ contient 12 mots. Retirer **0101** laisse 11 mots et change les marges de $(4,0,0,0)$ à $(5,-1,1,-1)$. Leur différence $(-1,+1,-1,+1)$ redonne 0101. À $\rho=1/2$, la sommation directe du noyau de bruit sur les 16 entrées donne les mêmes quatre signes, chacun avec amplitude $1/32$.

**Contre-épreuve.** Dans ce support de 11 mots, remplaçons 0000 et 0110 par 0100 et 0010. Le cardinal et les quatre marges restent identiques. Rajouter 0101 laisse pourtant les deux intrus et les deux autres absences. L’égalité du support réparé avec $T$ reste donc indispensable sur les entrées du cycle. Les prépublications ne bornent ni le coût de la projection des clauses, ni la taille de son diagramme.

## CYC-0018 · Ce que l’information d’une lampe peut distinguer

**Fait du laboratoire.** Dans la réduction, $z$ parcourt uniformément les réglages de la formule et la lampe $u$ est un signe équitable indépendant. La seconde lampe vaut $v=u\,g(z)$, avec $g=+1$ sur les solutions et $-1$ ailleurs. Chaque couple $(z,u)$ a un unique prolongement aux fils privés. [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Construction des deux lampes de CYC-0018]]

**Inférence.** Appliquons le bruit aux entrées libres $(z,u)$. Si la formule est contradictoire, $v=-u$ atteint les deux bornes des manuscrits. Une tautologie donne $v=u$ et les atteint aussi, bien que la réponse à la question du double allumage ait changé. Pour une formule ayant à la fois un réglage satisfaisant et un réglage insatisfaisant, $0<\rho<1$ donne $T_\rho v=\rho\,u\,T_\rho g$ avec $|T_\rho g|<1$ partout, car le noyau attribue un poids positif à chaque réglage. Les deux bornes sont alors strictes puisque $v$ est équilibrée. Ce critère caractérise la constance de $g$ dans ce montage. Il ne distingue pas ses deux valeurs constantes et ne donne pas le coût du calcul de l’information depuis les clauses. [M1, p. 1–2 et 27 ; M2, p. 1 et 4.]

## Verdict et contrôles

**Verdict.** La famille appuie une étape de CYC-0013 en donnant une lecture directe du mot candidat dans les marges existantes. Pour CYC-0018, l’égalité dans les bornes détecte une formule constante mais laisse indéterminée la coïncidence des deux lampes. Aucun gain de complexité générale n’est établi.

La pagination et le texte des 29 et 50 pages ont été comparés à une nouvelle extraction des PDF de la révision `3344da59991ed94f9ba711217b29c1d760badfa6`. La lecture des preuves a ciblé les énoncés, l’intégration de M1 et le passage de l’affinité à l’entropie dans M2. Les formules ont été vérifiées sur les images à 200 ppp des pages 1–2 de M1 et 1, 4 et 34 de M2. Le calcul sur les marges a retrouvé chaque omission pour toutes les gardes et phases en dimensions 4 à 7, soit 4 512 cas. Le calcul rationnel sous bruit et la contre-épreuve portent sur l’exemple à quatre ports.

L’index officiel fourni, `formalization.yaml`, signale la déclaration Lean `OAI.LeanBlast.CourtadeKumar.courtadeKumarAndAttainment` pour Courtade–Kumar. Il ne répertorie aucune cible intitulée Hellinger. L’index ne fournit ici aucun journal de compilation tierce. Cette lecture individuelle n’a reproduit ni une compilation Lean ni les certificats de l’annexe B de M2. Les vérifications ciblées et la contre-lecture ne constituent pas un audit indépendant des deux preuves. [Cible Courtade–Kumar référencée par l’index](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/CourtadeKumar.json)

## Travaux antérieurs employés

Liste établie d’après les notices bibliographiques et leurs renvois dans le texte de [M1, bibliographie p. PDF 27–29](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-binary-information-contraction-on-the-discrete-cube-September-24-2026/main.pdf#page=27) et [M2, bibliographie p. PDF 49–50](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hellinger-contraction-with-arbitrary-Boolean-output-bias-September-24-2026/main.pdf#page=49).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Zijie Chen, Amin Gohari et Chandra Nair, *[A differential equation approach to the Most-Informative Boolean Function Conjecture](https://arxiv.org/abs/2502.10019v2)* | 2025 | M1 reprend le programme de production locale, d’induction et d’intégration (§§1.2, 3 et 7). M2 reprend l’identité de dérivée sur les arêtes (§4). | à verser |
| Amin Gohari et Chandra Nair, *Outer bounds for multiuser settings: The auxiliary receiver approach* | 2022 | Origine de l’approche par récepteur auxiliaire dont dérive le programme différentiel de M1 (§1.1). | à verser |
| Sergey G. Bobkov et Prasad Tetali, *Modified logarithmic Sobolev inequalities in discrete settings* | 2006 | La formulation modifiée de l’inégalité logarithmique donne le repère de dissipation linéaire de M1 (§1.3, exemple 3.7 cité). | à verser |
| Dimiter Kramer et Mert Saglam, *[On the most informative Boolean function under noise](https://github.com/deepinfra/courtade-kumar/blob/93074b31e9d280e532e4b96e89f5fb199b3b5f6a/courtade-kumar.pdf)* | 2026 | Le partage en deux capacités et la comparaison à un bit précèdent le profil de M1, qui redémontre son inégalité (§§4–5). | à verser |
| Venkat Anantharam, Andrej Bogdanov, Amit Chakrabarti, T. S. Jayram et Chandra Nair, *[A conjecture regarding optimality of the dictator function under Hellinger distance](https://chandra.ie.cuhk.edu.hk/pub/papers/HC/hel-conj.pdf)* | 2017 | La compression permet de se limiter aux fonctions croissantes. L’implication de l’affinité vers l’information intervient au corollaire 8.1 (M2, §§3.1 et 8). | à verser |
| S. G. Bobkov, *[An isoperimetric inequality on the discrete cube, and an elementary proof of the isoperimetric inequality in Gauss space](https://doi.org/10.1214/aop/1024404285)* | 1997 | La tensorisation d’une inégalité à deux points fournit le schéma local de l’induction (M2, p. 2). | à verser |
| Zijie Chen et Chandra Nair, *[On the optimality of dictator functions and isoperimetric inequalities on Boolean hypercubes](https://chandra.ie.cuhk.edu.hk/pub/papers/HC/BF-conj.pdf)* | 2024 | La récurrence sur les deux sections du cube sert de modèle à l’induction asymétrique de M2 (p. 2). | à verser |
| Aline Bonami, *[Étude des coefficients de Fourier des fonctions de Lp(G)](https://aif.centre-mersenne.org/item/AIF_1970__20_2_335_0/)* | 1970 | L’inégalité hypercontractive directe contrôle les normes sur le cube (M1, §1.3 et M2, §7). | à verser |
| William Beckner, *[Inequalities in Fourier analysis](https://doi.org/10.2307/1970980)* | 1975 | La forme directe du contrôle de normes intervient dans la comparaison des moments (M1, §1.3 et M2, §7). | à verser |
| Leonard Gross, *[Logarithmic Sobolev inequalities](https://doi.org/10.2307/2373688)* | 1975 | L’inégalité logarithmique et son argument de semi-groupe donnent les estimations de normes (M1, §1.3 et M2, §7). | à verser |
| Christer Borell, *[Positivity improving operators and hypercontractivity](https://doi.org/10.1007/BF01318906)* | 1982 | La borne hypercontractive inverse minore le moment d’ordre un demi de la masse de sortie minoritaire après bruit (M2, §7). | à verser |
| Elchanan Mossel, Krzysztof Oleszkiewicz et Arnab Sen, *[On reverse hypercontractivity](https://arxiv.org/abs/1108.1210)* | 2013 | La constante temporelle de l’inégalité inverse est celle du théorème 1.10, avec la normalisation du cube (M2, §7). | à verser |
| Ryan O’Donnell, *[Analysis of Boolean Functions](https://arxiv.org/abs/2105.10386)* | 2014 | La base de caractères et l’action diagonale du bruit fixent le générateur et les normalisations (M2, §2). | à verser |
| G. T. Cargo et O. Shisha, *[The Bernstein form of a polynomial](https://doi.org/10.6028/jres.070B.005)* | 1966 | L’encadrement d’un polynôme par ses coefficients donne les certificats de signe des annexes A et B de M2. | à verser |
| Zijie Chen, Amin Gohari, Adel Javanmard, Honghao Lin, Vahab Mirrokni, Chandra Nair et David P. Woodruff, *[A proof of the most informative Boolean function conjecture](https://arxiv.org/abs/2609.24931v1)* | 2026 | Le profil de production de leur lemme 9.2 sert à comparer à moyenne fixée les taux de dissipation. M1 calcule le rapport asymptotique des deux profils (§8.1). | à verser |

Pour le livre de Ryan O’Donnell, la notice de M2 distingue l’édition de 2014 du texte d’auteur révisé en 2021. L’ISBN de l’édition reliée est documenté dans les [lectures du carnet](../../../laboratoire/02_LITERATURE/lectures-necessaires.md).

## Liaisons

- compare : [[3 - Veille OpenAI Math/openai-math-006|Famille 006 · La conjecture de Goldfeld et le mot manquant d’une parité gardée]] (compare la récupération par les marges au calcul de parité de)

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-119/README.md`](../../../fiches/openai-math-119/README.md)
