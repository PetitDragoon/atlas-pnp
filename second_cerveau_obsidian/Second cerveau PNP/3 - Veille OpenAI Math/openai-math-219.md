---
aliases:
  - "Famille 219 · Les valeurs propres des graphes réguliers aléatoires, avec et sans désordre"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-219/README.md"
---

# Famille 219 · Les valeurs propres des graphes réguliers aléatoires, avec et sans désordre

Statut — Appui de méthode aux cycles 32 et 37 pour deux étapes de comptage déjà établies.  
Relevé — 2026-11-28  
Mots-clés — graphes réguliers, valeurs propres, ensemble gaussien orthogonal, désordre d’Anderson, inclusion-exclusion, multiplicité des prolongements  
Concepts — modele, uniforme, comptage, asymptotique, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 36)

## Questions et réponses

**Comment mesurer l’espacement des valeurs propres près d’une énergie précise lorsque chaque sommet reçoit une petite perturbation aléatoire ?** On fixe une énergie à l’intérieur de la bande, puis on agrandit les écarts selon la taille du graphe et la densité locale. M1 adapte la comparaison du graphe sans désordre en conservant le potentiel au sommet observé. La configuration locale a alors la même loi limite que dans le modèle de matrices de référence.

**Où observe-t-on les statistiques locales de valeurs propres du modèle GOE pour un graphe régulier aléatoire ?** À degré $d\ge3$ fixé, on choisit une énergie strictement intérieure à la bande avant de faire croître la taille du graphe. Les écarts à cette énergie sont multipliés par la taille et la densité spectrale locale. L’extension avec faible potentiel aléatoire exige une marge aux bords de la bande.

**Pourquoi oublier des étiquettes conserve-t-il l’uniformité des graphes, mais déforme-t-il la loi des ports du cycle 37 ?** Chaque graphe simple $d$-régulier a le même nombre $(d!)^n$ de réalisations par demi-arêtes étiquetées. Sur les lampes, le mot de ports 111 a un prolongement contre trois pour chaque mot mixte. La projection pondère donc les mots de ports différemment.

## En mots simples

Une courbe de densité indique combien de valeurs propres tombent dans un grand intervalle. Pour voir comment elles se placent les unes par rapport aux autres, il faut agrandir un intervalle qui se resserre autour d’une énergie fixée. Les petits potentiels tirés aux sommets modifient la densité à employer pour cet agrandissement. Une fois cette correction faite, la disposition locale entière suit la même loi de référence.

## Ce qui a débloqué

- **Familles** — spectral, probabilités
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Recentrer les valeurs propres à énergie fixée, les remettre à l’échelle de leur densité locale et comparer le processus obtenu à un ensemble gaussien.
- **Sphère d’accueil** — probabilités
- **Outil** — La comparaison d’entropie et la comparaison gaussienne conservent le potentiel local. — ancrage : « La preuve adapte l’argument d’entropie et la comparaison gaussienne de M2 en gardant la dépendance au potentiel local. »
- **Hypothèse qui rend l’outil applicable** — En présence d’un faible potentiel indépendant, l’énergie fixée reste à distance du bord spectral. — ancrage : « L’extension avec faible potentiel aléatoire exige une marge aux bords de la bande. »
- **Forme d’obstacle levé** — La densité à grande échelle ne détermine pas les espacements à énergie fixée. — ancrage : « Pour voir comment elles se placent les unes par rapport aux autres, il faut agrandir un intervalle qui se resserre autour d’une énergie fixée. »
- **Ce que l’outil ne donne pas** — La comparaison à énergie fixée est établie dans l’intérieur de la bande.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Que voient les deux manuscrits à l’échelle d’une valeur propre ?

On tire au hasard un graphe simple sur $n$ sommets étiquetés, chacun ayant exactement $d$ voisins. Sa matrice d’adjacence, de taille $n\times n$, possède $n$ valeurs propres comptées avec leur multiplicité. On choisit un nombre $E$ à l’intérieur de la bande spectrale et on agrandit les distances à $E$ jusqu’à ce que l’espacement moyen local soit de l’ordre de un. Les deux textes identifient la loi limite de **toute la configuration locale** à celle de l’ensemble gaussien orthogonal (GOE), le modèle de référence des matrices réelles symétriques gaussiennes. Le choix de $E$ précède la limite en $n$.

**M2 établit le cas sans désordre.** Pour tout entier fixé $d\geq 3$, toute énergie fixée $|E|<2\sqrt{d-1}$ et toute fonction continue positive ou nulle à support compact, les fonctionnelles de Laplace du processus des points $n\rho_d(E)(\lambda_i-E)$ et de la référence GOE au centre diffèrent d’une quantité qui tend vers zéro. Ici $\rho_d$ est la densité de Kesten–McKay. La limite parcourt toutes les tailles admissibles, avec la loi uniforme sur les graphes simples étiquetés de degré $d$. [M2, p. 1–2, théorème 1.1] [Manuscrit du 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/GOE-bulk-universality-for-fixed-degree-random-regular-graphs-September-23-2026/paper.pdf)

**M1 établit le cas du désordre faible et fixé.** Le modèle ajoute à la diagonale des potentiels indépendants, uniformes sur $[-w,w]$, également indépendants du graphe. Pour tout entier $d\geq 3$ et toute marge $0<\kappa<2\sqrt{d-1}$, il existe $w_0(d,\kappa)>0$. Pour chaque $w$ fixé dans $(0,w_0)$, la densité d’états $\rho_{d,w}$ de l’opérateur sur l’arbre régulier infini est continue au voisinage de l’intervalle $I=[-2\sqrt{d-1}+\kappa,\,2\sqrt{d-1}-\kappa]$ et strictement positive sur $I$. À chaque $E\in I$ fixé, le même résultat de convergence vaut avec le facteur $n\rho_{d,w}(E)$, quand $n>d$ tend vers l’infini avec $nd$ pair. La preuve adapte l’argument d’entropie et la comparaison gaussienne de M2 en gardant la dépendance au potentiel local. [M1, p. 2–4, théorème 1.1] [Manuscrit du 5 octobre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Fixed-energy-universality-for-weak-Anderson-disorder-on-random-regular-graphs-October-5-2026/fixed-energy-universality-weak-anderson-disorder-random-regular-graphs.pdf)

## Cycle 32 · Quand peut-on arrêter le comptage des recouvrements ?

**Dans M2**, on apparie au hasard les demi-arêtes des sommets. La preuve compte les défauts prescrits, boucles ou doubles arêtes, et note $Z$ leur nombre. La simplicité du graphe est exactement l’événement $Z=0$. Les sommes alternées des intersections de défauts encadrent sa probabilité. Le manuscrit fait tendre l’ordre de ces bornes vers l’infini après la limite en taille. [M2, p. 5, preuve du lemme 2.1]

**Dans le laboratoire**, le défaut est l’échec d’une règle sur un mot déjà licite du cercle. Deux listes de huit règles sur six lampes ont les mêmes effectifs pour chaque règle et chaque paire. Leur graphe de recouvrements possède un seul triangle, formé des règles 6, 7 et 8, et aucune clique à quatre. [Preuve de CYC-0032, § 3–4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Transfert et test.** Dans les deux preuves, un objet ayant $Z$ défauts contribue $\binom{Z}{j}$ aux intersections d’ordre $j$. Sur le cercle témoin, l’absence de clique à quatre donne une condition d’arrêt exacte, car aucun mot ne viole quatre règles ensemble. En énumérant les 64 mots, j’en retrouve 20 licites avant les règles supplémentaires. Les totaux simples, doubles et triples sont respectivement $(29,10,1)$ pour U et $(29,10,0)$ pour S. Il reste donc $20-29+10-1=0$ mot dans U et $20-29+10=1$ dans S, le mot **001001**. Le lemme de M2 éclaire l’usage du compte des objets sans défaut. Le graphe de recouvrements du cycle fournit la justification supplémentaire qui permet de s’arrêter au troisième ordre. [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Témoins du cycle 32]]

## Cycle 37 · Quand peut-on donner le même poids à deux réglages visibles ?

**Dans les manuscrits**, deux étapes précisent ce qui préserve une loi uniforme. Dans M2, tout graphe simple a exactement $(d!)^n$ réalisations par demi-arêtes étiquetées. Oublier ces étiquettes après avoir imposé la simplicité donne donc à chaque graphe la même probabilité. Dans M1, un changement du potentiel à la racine préserve sa loi uniforme si la transformation préserve cette mesure et que la décision de l’appliquer dépend seulement des potentiels extérieurs à la racine. Le potentiel central garde alors sa loi conditionnelle uniforme. [M2, p. 5, lemme 2.1] [M1, p. 39–40, proposition 6.4 et preuve]

**Dans le laboratoire**, une clause positive porte sur les lampes 1, 3 et 5 d’un cercle de six. Les fenêtres de trois lampes consécutives doivent contenir les deux valeurs. Le cycle compte les mots complets pour chacun des sept réglages de ports qui satisfont la clause. [Preuve de CYC-0037, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

**Transfert et test.** Oublier les lampes 2, 4 et 6 joue le rôle de la projection de M2. Une énumération directe retrouve un prolongement pour **111** et trois pour chacun des six réglages mixtes, soit $1+6\times3=19$ mots complets. Si les deux derniers ports valent 1, le premier vaut donc 1 avec probabilité $1/4$ sous la loi uniforme sur ces mots. Le basculement du premier port échangerait deux réglages de poids 1 et 3. La condition de symétrie vérifiée dans M1 échoue ici. Ce calcul explique pourquoi le compteur du cycle doit conserver les multiplicités et pourquoi la simple existence d’un prolongement ne suffit pas au comptage. [Résultat et limites du cycle 37](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

**Verdict.** L’appui porte sur l’inclusion-exclusion du cycle 32 et sur le contrôle des poids du cycle 37. La loi limite GOE porte sur des valeurs propres aléatoires. Les deux calculs sur les lampes sont exacts à taille finie et n’utilisent aucune hypothèse spectrale. La question du coût de la décision pour une formule 3-SAT arbitraire reste ouverte.

**Contrôles effectués.** Lecture ciblée des textes paginés et comparaison avec les pages PDF rendues à 130 ppp pour M1 p. 3 et 40 et M2 p. 2 et 5. La contre-lecture a porté sur l’ordre des quantificateurs, les bornes de la bande, la normalisation et la différence entre uniformité avant et après projection. Les deux calculs du cercle ont été rejoués en énumérant les mots. L’index officiel fourni ne répertorie aucun des deux manuscrits parmi les résultats principaux formalisés. Une seule lecture a produit cette fiche, sans compilation Lean ni audit indépendant des preuves spectrales.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1, p. 58–60](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Fixed-energy-universality-for-weak-Anderson-disorder-on-random-regular-graphs-October-5-2026/fixed-energy-universality-weak-anderson-disorder-random-regular-graphs.pdf#page=58), [M2, p. 42–44](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/GOE-bulk-universality-for-fixed-degree-random-regular-graphs-September-23-2026/paper.pdf#page=42), à la révision `3344da59`, et les passages qui emploient ces travaux. Les pages indiquées dans le tableau sont celles des emplois.

[Liste complète des 26 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/openai-math-219-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, [*GOE bulk universality for fixed-degree random regular graphs*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/GOE-bulk-universality-for-fixed-degree-random-regular-graphs-September-23-2026/paper.pdf>) | 2026 | M1, p. 56, réf. [28]. Le compagnon fournit la comparaison sans désordre et l’estimation des comptes locaux. | [[3 - Veille OpenAI Math/openai-math-219\|Fiche 219]] |
| Á. Backhausz et B. Szegedy, [*On the almost eigenvectors of random regular graphs*](<https://doi.org/10.1214/18-AOP1294>) | 2019 | M1, p. 31, réf. [7]. La comparaison d’entropies sur l’arbre passe par l’information des projections. | à verser |
| Jiaoyang Huang et Horng-Tzer Yau, [*Spectrum of random d-regular graphs up to the edge*](<https://arxiv.org/abs/2102.00963v3>) | 2024 | M2, p. 6, réf. [17]. La loi locale à degré fixé fournit le contrôle spectral initial. | à verser |
| B. Landon, P. Sosoe et H.-T. Yau, [*Fixed energy universality of Dyson Brownian motion*](<https://doi.org/10.1016/j.aim.2019.02.010>) | 2019 | M1, p. 51, réf. [25]. L’universalité à énergie fixée identifie la limite après le court temps gaussien. | à verser |
| P. J. Forrester et E. M. Rains, [*Interrelationships between orthogonal, unitary and symplectic matrix ensembles*](<https://arxiv.org/abs/solv-int/9907008v2>) | 2001 | M1, p. 56, réf. [18]. L’identité de décimation relie les comptes de valeurs propres des ensembles gaussiens. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-219/README.md`](../../../fiches/openai-math-219/README.md)
