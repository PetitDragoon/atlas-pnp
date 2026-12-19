---
aliases:
  - "Famille 238 · Le mélange de Thorp atteint l’ordre logarithmique"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-238/README.md"
---

# Famille 238 · Le mélange de Thorp atteint l’ordre logarithmique

Statut — Résultat de mélange en prépublication. Aucun appui établi à une conclusion P/NP du laboratoire.  
Relevé — 2026-11-28  
Mots-clés — mélange de Thorp, permutations aléatoires, variation totale, lois marginales, collisions  
Concepts — uniforme, borne, comptage, transfert, asymptotique
Repasse — 2026-12-02, GPT (repasse complète, lot 38)

## Questions et réponses

**Combien de mélanges faut-il pour que l’ordre du paquet entier soit presque uniforme ?** Après un passage complet sur les coordonnées, chaque carte est déjà à une place uniforme, alors que certaines permutations peuvent encore manquer. Pour l’ensemble du paquet, le nombre de mélanges nécessaire au seuil fixé est d’ordre logarithmique en sa taille.

**Le mélange d’une carte à position uniforme suffit-il pour que le paquet de Thorp soit mélangé ?** Après $d$ mélanges physiques sur $2^d$ cartes, chaque carte est individuellement uniforme. Sur quatre cartes, ces deux mélanges ne produisent que 16 des 24 permutations, à variation totale $1/3$ de l’uniforme. Pour le paquet entier, le temps au seuil $1/4$ est d’ordre $d$.

**Quel calcul de collisions rapproche le mélange des cartes des empreintes cubiques du cycle 17 ?** Pour une loi $(p_y)$ sur $K$ issues, le second moment centré de sa densité relative à l’uniforme vaut $K\sum_y p_y^2-1$. Appliquer aux empreintes une borne établie sur les permutations exigerait aussi de relier les deux lois.

## En mots simples

On coupe le paquet en deux et on tire au sort l’ordre de chaque paire de cartes avant de les entrelacer. Une carte peut avoir autant de chances d’être à chaque place alors que certains ordres du paquet restent impossibles. Pour voir ces dépendances, on suit ensemble une grande partie des cartes. Le contrôle ainsi obtenu se combine sur des blocs de mélanges indépendants pour porter sur le paquet entier.

## Ce qui a débloqué

- **Familles** — probabilités, spectral
- **Sphère de départ** — probabilités
- **Transformation** — Passer de la loi des images d’une liste de cartes à la loi de la permutation entière par composition indépendante.
- **Sphère d’accueil** — algèbre
- **Outil** — Contrôler la matrice de Fourier pour composer deux permutations de même loi — ancrage : « Le contrôle de la matrice de Fourier entière ramène à deux les quatre facteurs de la première preuve. »
- **Hypothèse qui rend l’outil applicable** — Dans M3, avoir une petite erreur moyenne sur sept huitièmes des étiquettes et une signature moyenne tendant vers zéro — ancrage : « On demande que l’erreur en variation totale sur les images de \(7N/8\) étiquettes tende vers zéro **en moyenne sur le choix des étiquettes**, et que \(\mathbb E_{\mu_N}\operatorname{sgn}(\pi)=o(1)\). »
- **Forme d’obstacle levé** — Contrôler la loi du paquet malgré les dépendances entre les cartes — ancrage : « Alors le produit de **deux permutations indépendantes** de loi \(\mu_N\) converge vers l’uniforme en variation totale. »
- **Ce que l’outil ne donne pas** — Les bornes d’ordre logarithmique ne fixent ni le coefficient optimal ni la forme de la transition.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1 à M12 et les passages de preuve qui y renvoient, dans la révision du dépôt citée ci-dessous.

Le tableau retient les appuis décisifs. La [liste complète des 56 travaux](../../../laboratoire/02_LITERATURE/openai-math-238-melange-de-thorp-travaux-anterieurs.md) précise l’emprunt et le manuscrit qui l’utilise.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| P. Diaconis et M. Shahshahani, *Generating a random permutation with random transpositions* | 1981 | Passage des coefficients de Fourier à la variation totale de la loi sur le groupe. (M11, réf. 6) | à verser |
| V. T. Hoang, B. Morris et P. Rogaway, *An enciphering scheme based on a card shuffle* | 2012 | Contraction de l’énergie conditionnelle pour la prochaine carte, adaptée aux directions contraintes. (M2, réf. 9) | à verser |
| B. Morris, *The mixing time for simple exclusion* | 2006 | Comparaison séquentielle qui transforme les erreurs sur les cartes en erreur sur une liste ordonnée. (M1, réf. 11) | à verser |
| OpenAI, *Conditional information under deterministic coordinate sweeps* | 2026 | Contrôle conditionnel d’une liste de cartes restantes après révélation des trajectoires. (M5, réf. 17) | [[3 - Veille OpenAI Math/openai-math-238\|Famille 238, M4]] |
| OpenAI, *From partial permutation information to Fourier bounds* | 2026 | Transfert des informations partielles et estimation des degrés inverses pour la permutation entière. (M4, réf. 14) | [[3 - Veille OpenAI Math/openai-math-238\|Famille 238, M3]] |
| G. D. James, *The Representation Theory of the Symmetric Groups* | 1978 | Règles d’induction à une ligne et de torsion par le signe. (M3, réf. 6) | à verser |
| OpenAI, *Optimal-order mixing of the Thorp shuffle* | 2026 | Propagation des probabilités le long des trajectoires et comparaison séquentielle. (M4, réf. 15) | [[3 - Veille OpenAI Math/openai-math-238\|Famille 238, M1]] |
| OpenAI, *Routing densities and representation contraction for Thorp sweeps* | 2026 | Majoration des contacts de deux routages par le nombre de commutateurs partagés. (M9, réf. 21) | [[3 - Veille OpenAI Math/openai-math-238\|Famille 238, M6]] |
| Eric A. Carlen, Elliott H. Lieb et Michael Loss, *An inequality of Hadamard type for permanents* | 2006 | Classification des cas d’égalité pour quatre colonnes non négatives. (M12, réf. 5) | à verser |

## Une carte uniforme, puis le paquet entier

On coupe un paquet de \(N=2^d\) cartes en deux moitiés. On apparie les cartes de même rang dans les deux moitiés, on tire à pile ou face l’ordre de chaque paire, puis on entrelace les paires. Cela compte pour **un mélange physique** et consomme \(N/2\) bits aléatoires indépendants. Après \(d\) mélanges, chaque carte prise isolément a exactement la même probabilité d’occuper chacune des \(N\) places. La question porte sur la loi *conjointe* des \(N\) cartes, parmi les \(N!\) ordres possibles. [M1, p. 1–3]

La famille établit qu’au seuil de variation totale \(1/4\), le temps de mélange du paquet entier est \(\Theta(d)=\Theta(\log_2 N)\), depuis tout ordre initial déterministe. La variation totale est le plus grand écart de probabilité d’un même événement sous les deux lois. Ici, le logarithme mesure un **nombre de mélanges**. Exécuter \(Cd\) mélanges emploie \(CNd/2\) bits aléatoires. Dans la représentation des positions par des mots binaires, un passage par les \(d\) coordonnées, appelé *balayage*, coûte exactement \(d\) mélanges physiques. [M1, p. 1–3]

**Contrôle sur quatre cartes.** Pour \(N=4\), un balayage utilise quatre bits. L’énumération de leurs \(16\) valeurs donne \(16\) permutations distinctes et équiprobables. La première carte occupe chacune des quatre places dans exactement quatre cas. Pourtant, huit des \(24\) ordres du paquet manquent, et la variation totale vaut exactement \(1-16/24=1/3\), au-dessus du seuil \(1/4\). C’est la dépendance entre les cartes que les manuscrits doivent contrôler.

## Ce qu’établissent les douze manuscrits

Les pages indiquées sont celles des PDF. Les résultats M1 à M5 suivent des cartes et leurs trajectoires. Les suivants étudient aussi les composantes de la loi d’une permutation dans les représentations du groupe symétrique. Dans ces énoncés, \(D_\lambda\) désigne la dimension de la composante irréductible indexée par \(\lambda\).

**M1 · Le temps de mélange et son minorant.** Après \(1600d\) mélanges physiques, la variation totale du paquet entier tend vers zéro lorsque \(d\to\infty\). Dans l’autre sens, pour tout entier \(t\geq0\), les \(tN/2\) bits utilisés permettent au plus \(2^{tN/2}\) ordres. Tester l’appartenance à ce support donne
\[
d_{\rm TV}(q_d^{*t},U_N)\geq 1-\frac{2^{tN/2}}{N!},
\qquad
t_{\rm mix}\geq\left\lceil\frac{2}{N}\log_2(3N!/4)\right\rceil=2d-O(1).
\]
Ici \(q_d^{*t}\) est la loi de \(t\) mélanges indépendants et \(U_N\) l’uniforme sur les permutations. La preuve du majorant combine huit blocs de \(200d\) après avoir contrôlé une liste **tirée au hasard** de \(7N/8\) cartes. Le coefficient optimal et le profil de transition restent ouverts. [M1, p. 1, théorème 1.1, p. 8, proposition 4.2, et p. 12, fin de preuve](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Optimal-order-mixing-of-the-Thorp-shuffle-September-26-2026/paper.pdf)

**M2 · Des listes choisies à l’avance.** Le changement aléatoire de repère donne une preuve du mélange complet à \(32\,800d\). Il donne aussi, à \(256d\), une erreur \(o(1)\) pour les images de **toute liste fixée** d’au plus \(7N/8\) cartes distinctes, uniformément sur la liste. La référence est une injection uniforme, donc un tirage ordonné sans remise. Le transfert de M3 appliqué à deux blocs indépendants porte ce résultat au paquet entier à \(512d\). [M2, p. 1, théorème 1.1, p. 24, proposition 8.3, et p. 36, corollaire 11.4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Random-coordinate-frames-and-partial-permutation-laws-September-26-2026/main.pdf)

**M3 · Quand une observation partielle suffit.** Soit \(\mu_N\) une loi sur les permutations, avec \(N\to\infty\) par multiples de huit. On demande que l’erreur en variation totale sur les images de \(7N/8\) étiquettes tende vers zéro **en moyenne sur le choix des étiquettes**, et que \(\mathbb E_{\mu_N}\operatorname{sgn}(\pi)=o(1)\). Alors le produit de **deux permutations indépendantes** de loi \(\mu_N\) converge vers l’uniforme en variation totale. Le contrôle de la matrice de Fourier entière ramène à deux les quatre facteurs de la première preuve. [M3, p. 8, corollaire 3.3, et p. 9–10, corollaire 3.6 et preuve](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/From-partial-permutation-information-to-Fourier-bounds-September-26-2026/main.pdf)

**M4 · Ce qui reste après observation de trajectoires.** Fixons \(0<p<1\), un ensemble \(B\) de cartes observées et une liste de \(k\) autres cartes distinctes avec \(|B|+k-1\leq pN\). Pour tout ordre cyclique fixé des coordonnées, après \(2b(p)\) balayages et pour \(d\) assez grand selon \(p\), l’erreur conditionnelle par rapport à une injection uniforme dans les places libres est au plus \(kN^{-4}\) **en espérance sur les trajectoires de \(B\)**. Le manuscrit donne également, sans ce conditionnement, une erreur d’au plus \(N^{-3/2}\) à \(1024d\) pour toute liste de taille au plus \(15N/16\), et une erreur \(o(1)\) à \(2048d\) pour le paquet entier. [M4, p. 4, théorème 1.1, et p. 13, théorème 4.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Conditional-information-under-deterministic-coordinate-sweeps-September-26-2026/main.pdf)

**M5 · Toute la moitié cachée.** On révèle les trajectoires complètes de \(N/2\) étiquettes fixées. Après \(40\,000(400+1)=16\,040\,000\) balayages, la permutation de **toutes** les places libres converge vers l’uniforme sur \(S_{N/2}\), en variation totale espérée sur l’environnement révélé, uniformément sur la disposition initiale. Le mélange du paquet entier est obtenu à \(16\,040\,400d\) mélanges physiques. Le premier nombre compte des balayages et concerne une loi conditionnelle. Des trajectoires révélées rares peuvent encore laisser peu de choix aux autres cartes. [M5, p. 1–2, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Conditional-permutations-in-a-revealed-switching-environment-September-26-2026/paper.pdf)

**M6 · La densité des routages.** Pour une liste initiale \(x\) de \(k\) places distinctes, \(R_x\) est la densité des positions finales après un balayage suivi d’un balayage en ordre inverse, par rapport à l’injection uniforme \(u\). Il existe \(C,\eta>0\) absolus tels que, pour toute liste \(x\) et \(1\leq k\leq N\),
\[
\log\mathbb E_u R_x^{\,1+1/1000}\leq Ck(k/N)^\eta.
\]
Le manuscrit en tire une contraction sur les représentations et le mélange complet après un nombre absolu de balayages **en ordre direct**. Le couple direct–inverse intervient dans l’estimation de densité. [M6, p. 1, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Routing-densities-and-representation-contraction-for-Thorp-sweeps-September-26-2026/paper.pdf)

**M7 · Les symétries de lignes et de colonnes.** Pour tout \(d\geq1\) et toute partition \(\lambda\) de \(2^d\), la matrice moyenne \(K_d(\lambda)\) d’un balayage vérifie \(\|K_d(\lambda)\|_{\rm op}\leq D_\lambda^{-3/(4p_*)}\), avec un même \(p_*<\infty\). La preuve contrôle le recouvrement entre les symétries de lignes et de colonnes en attribuant à chaque diagramme un poids entre \(D_\lambda^{3/4}\) et \(D_\lambda\). Elle donne \(t_{\rm mix}\leq Cd\) avec \(C\) absolu. [M7, p. 3, théorème 1.1 et corollaire 1.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Row-column-symmetry-and-contraction-of-coordinate-sweeps-September-26-2026/paper.pdf)

**M8 · Une erreur chiffrée pour le paquet entier.** Il existe \(P\geq2\) absolu tel que, pour toute puissance de deux \(N\geq2\), la trace régulière de \(|Q_N|^P\) est au plus \(1+N^{-10}\), où \(Q_N\) est l’opérateur d’un balayage. Cette trace compte les valeurs singulières avec toutes leurs multiplicités. Pour tout entier \(v\) tel que \(2v\geq P\), les \(v\) balayages indépendants donnent une variation totale d’au plus \(\tfrac12 N^{-5}\), depuis tout paquet déterministe. La preuve associe des tests par sous-espaces aléatoires à une estimation de M6. [M8, p. 2, théorème 1.1, et p. 3, rôle de M6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Random-subspace-tests-and-trace-smoothing-for-coordinate-sweeps-September-26-2026/paper.pdf)

**M9 · Le coût de compatibilité de deux routages.** Sur une grille rectangulaire, le manuscrit estime à quel coût une permutation effectuée par lignes puis par colonnes peut aussi s’effectuer dans l’ordre opposé. Il en déduit un exposant absolu \(p_*>0\) pour lequel le moment régulier d’un balayage est au plus \(1+1/16\) à toute taille dyadique. Tout entier \(M\geq p_*\) donne une distance d’au plus \(1/8\) après \(M\) balayages. Pour la convergence vers **zéro** lorsque \(d\to\infty\), le corollaire prend un entier fixé \(M>p_*\). [M9, p. 4, théorèmes 1.1 et 1.2, et p. 4–5, corollaire 1.3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Compatibility-entropy-and-the-spectrum-of-a-Thorp-sweep-September-26-2026/paper.pdf)

**M10 · Un second moment et un échantillonneur.** Les estimations sur les tenseurs signés donnent un entier absolu \(L\) tel que la densité \(f_{d,L}\) du paquet après \(L\) balayages vérifie \(\mathbb E_{U_N}|f_{d,L}-1|^2\to0\), uniformément sur les ordres de départ. Le corollaire algorithmique précise ce que coûte une sortie individuelle. Pour trouver la position d’une carte, un arbre lit \(O(\log N)\) bits aléatoires de façon adaptative. Les arbres partagent les mêmes bits, si bien que leurs réponses forment toujours une permutation. [M10, p. 2, théorème 1.1 et corollaire 1.2, et p. 20, corollaire 4.3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Signed-tensor-densities-and-diagram-budgets-for-coordinate-sweeps-September-26-2026/paper.pdf)

**M11 · Du balayage conditionnel au balayage binaire.** Sur des grilles dont les tailles de ligne sont des puissances de deux dans un intervalle fixé \([R,R^2]\), le théorème conditionnel traite toute famille réalisable de trajectoires prescrites, pour les lois de ligne du manuscrit au voisinage de l’uniforme. Le transfert analytique donne pour le balayage binaire des constantes absolues \(g>0,d_0\) telles que, pour \(d\geq d_0\) et toute \(\lambda\) de taille \(2^d\), \(\|K_\lambda\|_{\rm op}\leq D_\lambda^{-g}\). La composante de signature est annulée. Un nombre fixe de balayages indépendants suffit alors pour le paquet entier. [M11, p. 2, théorème 1.1, p. 5–6, lois de ligne, et p. 7, théorème 3.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Conditional-coordinate-sweeps-and-analytic-transfer-September-26-2026/main.pdf)

**M12 · Une inégalité de permanent sur quatre lignes.** Il existe \(4/3<p_0<2\) et \(\varepsilon>0\) tels que, si une loi \(\nu\) sur \(S_4\) est à distance **strictement** inférieure à \(\varepsilon\) de l’uniforme et vérifie **exactement** \(\Pr_\nu[\pi(i)=j]=1/4\) pour tous \(i,j\), alors, pour toutes fonctions \(f_1,\ldots,f_4\geq0\) sur quatre points,
\[
\mathbb E_\nu\prod_{i=1}^4 f_i(\pi(i))\leq\prod_{i=1}^4\|f_i\|_{p_0},
\]
avec les normes prises sous l’uniforme sur quatre points. Le gain \(p_0<2\) contrôle les multiplicités dans une décomposition récursive en quatre lignes et donne le mélange en un nombre absolu de balayages. [M12, p. 1–2, normalisation et théorèmes 1.1–1.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-strict-four-row-permanent-inequality-and-permutation-moments-September-26-2026/main.pdf)

**Une inférence interne à la famille.** M1 et M3 donnent ensemble un exemple où le transfert se vérifie jusqu’au bout. À \(200d\), M1 borne l’erreur moyenne sur \(7N/8\) étiquettes par \(O(N^{-5/2})\). La signature moyenne est nulle, car inverser une seule pièce du dernier mélange échange les parités. Pour \(d\geq3\), huit divise \(N\). Les deux hypothèses de M3 sont donc satisfaites pour cette même loi, et deux blocs indépendants donnent la convergence à \(400d\). Ce calcul combine les énoncés cités. Le majorant publié par M1 seul est \(1600d\). [M1, p. 8, proposition 4.2, et p. 12] [M3, p. 8–10, corollaires 3.3 et 3.6]

## Faits du laboratoire

**Tables masquées, CYC-0009.** Le cycle tire uniformément une *fonction distincte* de petit circuit, lui ajoute un masque affine aléatoire et compare sa table à une table uniforme. À \(n=44\) entrées et pour le budget intérieur d’une porte étudié, un test de sept XOR a un avantage \(1/2\). Le candidat asymptotique demande, pour chaque couple fixé de paramètres, des longueurs arbitrairement grandes auxquelles **tous** les circuits extérieurs d’au plus \(n2^n\) portes ont un avantage d’au plus \(1/4\). Le rapport établit aussi que le support des tables masquées a une masse \(o(1)\) sous l’uniforme. [Énoncé de CYC-0009](../../../laboratoire/01_PROBLEM/cycle-0009/spec.md) · [Résultat fini et limite asymptotique](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009.md)

**Collisions de profils, CYC-0017.** Pour deux fonctions indépendantes \(F,G\) uniformes dans la boule entière des fonctions calculables avec au plus \(m\) portes, le cycle étudie \(X=2^k\Pr[Y(F)=Y(G)]-1\), où \(Y\) extrait \(k\) coefficients cubiques. Le seuil demandé est \(X\leq1/16\) à des longueurs arbitrairement grandes du calendrier. À \(n=m=4\), hors calendrier, le profil observé a un bit. Les deux effectifs du rapport permettent le recalcul
\[
2\left[\left(\frac{8360}{13624}\right)^2+
        \left(\frac{5264}{13624}\right)^2\right]-1
=\frac{149769}{2900209}<\frac1{16}.
\]
À \(n=52,m=104\), les minorations du nombre de réalisations de chaque profil complet laissent ses fréquences relatives ouvertes. La mémoire négative consigne aussi une sous-famille où une petite masse concentrée sur un profil suffit à faire dépasser le seuil de collision. [Énoncé de CYC-0017](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md) · [Comptages et conclusion](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md) · [Mémoire négative, C-174](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md)

**Décision de SAT, CYC-0018.** Le laboratoire construit, à partir d’une formule sur \(r\) variables ayant \(s\) solutions, un montage à deux lampes individuellement équilibrées. Parmi ses \(2^{r+1}\) états complets, exactement \(s\) allument les deux lampes. Distinguer zéro solution d’une solution demande donc de distinguer les probabilités \(0\) et \(2^{-(r+1)}\) si l’on observe seulement ce double allumage. Le décideur étudié par le laboratoire reçoit les clauses du montage. [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Fiche des deux lampes équilibrées]]

## Portée du transfert vers P/NP

Le point de contact le plus précis est le **second moment d’une densité**. Pour une loi de masses \(p_y\) sur \(K\) issues, ce moment centré vaut \(K\sum_y p_y^2-1\). C’est exactement le \(X\) de CYC-0017 pour \(K=2^k\), et le type de quantité que M10 fait tendre vers zéro sur les \(N!\) permutations. Pour transférer la borne, il faudrait relier la loi de sortie du mélange aux masses des fibres \(Y^{-1}(y)\) parmi les **fonctions distinctes de la boule entière**, avec la bonne pondération. Aucun des douze manuscrits n’établit cette relation. [M10, p. 2, corollaire 1.2] [Énoncé de CYC-0017](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md)

Pour CYC-0009, le test d’appartenance au support explique précisément la limite du rapprochement. Il a probabilité un sous la loi masquée et \(o(1)\) sous la table uniforme. Sa variation totale tend donc vers **un**. La question ouverte porte sur le *nombre de portes* nécessaire pour exploiter cet écart. Les bits interrogés par l’échantillonneur de M10 servent à produire une position de carte. Leur nombre ne borne pas la taille d’un circuit qui distingue deux distributions de tables. Pour CYC-0018, il faudrait construire à partir des clauses un procédé qui décide si le double allumage est possible, y compris lorsqu’il n’a qu’un témoin. Le balayage de Thorp échantillonne des permutations indépendamment de ces clauses. [M10, p. 20, corollaire 4.3] [Bilan de CYC-0009](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009.md) · [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Réduction de CYC-0018]]

**Verdict —** La famille 238 établit le mélange logarithmique du paquet de Thorp et fournit un calcul de collision comparable à celui du laboratoire. Aucun appui n’est établi à la borne de circuits recherchée, à un décideur polynomial de SAT ou à une conclusion \(P=NP\) ou \(P\ne NP\).

## Contrôles et statut Lean

Les douze textes paginés ont été confrontés aux douze PDF du cache de la révision `3344da59991ed94f9ba711217b29c1d760badfa6`. La correspondance des pages a été contrôlée sur les **683 pages**. La lecture mathématique a ciblé les énoncés, leurs hypothèses et les passages de preuve cités. Les passages symboliques regardés sur rendu à **200 dpi** sont M1 p. 1, 8 et 12, M2 p. 1, 24 et 36, M3 p. 8–9, M4 p. 4 et 13, M5 p. 1–2, M6 p. 1, M7 p. 3, M8 p. 2, M9 p. 4–5, M10 p. 2 et 20, M11 p. 2 et 7, M12 p. 2. La contre-lecture a repris en particulier l’ordre des quantificateurs sur les listes et les trajectoires, les unités de temps, le sens des bornes et les seuils stricts. L’énumération sur quatre cartes et le recalcul rationnel de CYC-0017 ont été effectués pour cette fiche.

L’index officiel fourni, `formalization.yaml`, cite **M6, M9 et M11** parmi ses sources. Il répertorie notamment les déclarations `OAI.ThorpNine.main`, `OAI.ThorpCompatibility.weightedCompatibility_main`, `OAI.CoordinateSweeps.conditional_main` et `OAI.binary_sweep_contraction_and_mixing`. Sa portée globale est indiquée comme `Partial progress.` et son statut de revue comme `unchecked`. La présence de ces déclarations est vérifiée dans l’index. Aucun reçu de compilation tierce n’a été examiné et aucune compilation Lean n’a été reproduite localement. Cette lecture ciblée et sa contre-passe ont été réalisées par un seul lecteur. La vérification intégrale des démonstrations et l’audit indépendant restent à faire.

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-238/README.md`](../../../fiches/openai-math-238/README.md)
