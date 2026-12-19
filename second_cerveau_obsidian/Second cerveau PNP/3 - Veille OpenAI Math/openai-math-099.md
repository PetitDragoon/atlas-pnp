---
aliases:
  - "Famille 099 · Jusqu’où peut-on préserver les distances entre mots ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-099/README.md"
---

# Famille 099 · Jusqu’où peut-on préserver les distances entre mots ?

Statut — Appui ciblé au calcul des collisions du cycle 17  
Relevé — 2026-11-28  
Mots-clés — distance d’édition, distorsion, translation, analyse de Fourier, profil cubique  
Concepts — borne, transfert, comptage, asymptotique
Repasse — 2026-12-02, GPT (repasse complète, lot 25)

## Questions et réponses

**De combien faut-il déformer les distances entre mots quand on remplace le coût des insertions, suppressions et substitutions par une somme de différences de coordonnées ?** Dès que la longueur maximale est assez grande, la distorsion nécessaire est encadrée par deux exponentielles dont les exposants ont le même ordre de grandeur, uniformément sur les alphabets finis d’au moins deux lettres. La borne inférieure se rencontre déjà sur des mots binaires de même longueur.

**Comment les coefficients de Fourier d’une indicatrice donnent-ils ses désaccords avec une translation u ?** Sur le cube, la probabilité de désaccord est quatre fois la somme des carrés des coefficients de Fourier pour lesquels le produit scalaire avec u vaut un modulo deux.

**Jusqu’à quel rang ce calcul à deux points suffit-il pour les biais d’empreintes ?** Il calcule le biais d’un bit et celui d’une paire en annulant le point commun. Dès trois coordonnées, la parité peut dépendre de quatre valeurs, et les rangs supérieurs restent à estimer.

## En mots simples

Déplacer la première lettre d’un mot à la fin coûte peu, même si presque toutes les positions changent. On cherche des coordonnées qui respectent à la fois ces petits déplacements et les grandes différences entre mots. Des marqueurs permettent de compter les lettres perdues lorsqu’on essaie de faire correspondre les mauvaises rangées. Dans l’autre sens, compter des fragments de mots dans des fenêtres donne des coordonnées dont on contrôle la déformation. Les deux estimations fixent l’ordre de grandeur du logarithme de la déformation.

## Ce qui a débloqué

- **Familles** — construction, spectral
- **Sphère de départ** — combinatoire et graphes
- **Sphère d’accueil** — analyse
- **Outil** — Dans la preuve inférieure de M1, marquer les rangées et comparer les déplacements de périodes premières distinctes. — ancrage : « Pour la borne inférieure, des rangées de mots séparées par des marqueurs transforment un mauvais alignement en positions perdues. Des translations de périodes premières distinctes contraignent en parallèle les distances images. »
- **Hypothèse qui rend l’outil applicable** — Pour l’encadrement uniforme, fixer une longueur maximale assez grande et autoriser au moins deux lettres. — ancrage : « Dès que la longueur maximale est assez grande, la distorsion nécessaire est encadrée par deux exponentielles dont les exposants ont le même ordre de grandeur, uniformément sur les alphabets finis d’au moins deux lettres. »
- **Forme d’obstacle levé** — Faire apparaître une obstruction de la même échelle que la construction de coordonnées, même pour des mots de même longueur. — ancrage : « Dès que la longueur maximale est assez grande, la distorsion nécessaire est encadrée par deux exponentielles dont les exposants ont le même ordre de grandeur, uniformément sur les alphabets finis d’au moins deux lettres. La borne inférieure se rencontre déjà sur des mots binaires de même longueur. »
- **Ce que l’outil ne donne pas** — L’encadrement de distorsion ne fixe ni la dimension requise ni le coût de production des coordonnées.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages d’emploi de M1 à M3, y compris le renvoi explicite de M3 au théorème 8.1 de M2 pour sa borne supérieure.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Robert A. Wagner et Michael J. Fischer, *The String-to-String Correction Problem* | 1974 | M1, p. 2–3, M2, p. 4 et 26. Les traces croissantes relient les éditions à la longueur d’une sous-suite commune. [M3, réf. 17](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tree-Constructions-for-the-l1-Distortion-of-Binary-Edit-Distance-September-27-2026/paper.pdf#page=23) | à verser |
| Nathan Linial, Eran London et Yuri Rabinovich, *The geometry of graphs and some of its algorithmic applications* | 1995 | M1, p. 4, M2, p. 8 et 27, M3, p. 6. Les distances images sur un ensemble fini se décomposent en sommes pondérées de coupures. [M2, réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Circle-Obstructions-Binary-Codes-and-Histogram-Embeddings-for-Edit-Distance-September-27-2026/paper.pdf#page=33) | à verser |
| Rafail Ostrovsky et Yuval Rabani, *Low distortion embeddings for edit distance* | 2007 | M1, p. 12–13, emploie la borne supérieure binaire à longueur fixe. M2, p. 25, reprend la récurrence par fenêtres décalées. [M2, réf. 12](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Circle-Obstructions-Binary-Codes-and-Histogram-Embeddings-for-Edit-Distance-September-27-2026/paper.pdf#page=33) | à verser |
| J. Barkley Rosser et Lowell Schoenfeld, *Approximate formulas for some functions of prime numbers* | 1962 | M1, p. 6, et M2, p. 5. L’estimation du nombre de premiers dans un intervalle fournit des périodes distinctes en quantité suffisante. [M2, réf. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Circle-Obstructions-Binary-Codes-and-Histogram-Embeddings-for-Edit-Distance-September-27-2026/paper.pdf#page=33) | à verser |
| Paul Erdős, *Beweis eines Satzes von Tschebyschef* | 1932 | M2, p. 17, et M3, p. 6. Le comptage par coefficient binomial et valuations donne une réserve de premiers. [M2, réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Circle-Obstructions-Binary-Codes-and-Histogram-Embeddings-for-Edit-Distance-September-27-2026/paper.pdf#page=32) | à verser |
| Leonard J. Schulman et David Zuckerman, *Asymptotically good codes correcting insertions, deletions, and transpositions* | 1999 | M2, p. 12, et M3, p. 20. La séparation des longs intervalles du code intérieur est reprise et démontrée pour les blocs binaires employés ici. [M2, réf. 14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Circle-Obstructions-Binary-Codes-and-Histogram-Embeddings-for-Edit-Distance-September-27-2026/paper.pdf#page=33) | à verser |
| Bernhard Haeupler et Amirbehshad Shahrasbi, *Synchronization strings: Codes for insertions and deletions approaching the Singleton bound* | 2017 | M2, p. 13. Le contrôle des appariements décalés d’un mot avec lui-même motive la deuxième condition de codage, que M2 établit directement. [M2, réf. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Circle-Obstructions-Binary-Codes-and-Histogram-Embeddings-for-Edit-Distance-September-27-2026/paper.pdf#page=33) | à verser |
| Sudatta Bhattacharya, Sanjana Dey, Elazar Goldenberg et Michal Koucký, *Many Flavors of Edit Distance* | 2024 | M2, p. 15, et M3, p. 3. Leur réduction d’alphabet normalisée fournit une autre voie vers la largeur logarithmique pour des longueurs égales. [M3, réf. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tree-Constructions-for-the-l1-Distortion-of-Binary-Edit-Distance-September-27-2026/paper.pdf#page=22) | à verser |
| Philip Hall, *On Representatives of Subsets* | 1935 | M3, p. 21. Le théorème des représentants fournit un couplage parfait à retirer à chaque étape de la partition des arêtes. [M3, réf. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tree-Constructions-for-the-l1-Distortion-of-Binary-Edit-Distance-September-27-2026/paper.pdf#page=23) | à verser |
| Dénes König, *Über Graphen und ihre Anwendung auf Determinantentheorie und Mengenlehre* | 1916 | M3, p. 21. La coloration des arêtes d’un graphe biparti partage les arêtes en couplages. Le manuscrit la redémontre à partir du théorème des représentants. [M3, réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tree-Constructions-for-the-l1-Distortion-of-Binary-Edit-Distance-September-27-2026/paper.pdf#page=23) | à verser |
| Wassily Hoeffding, *Probability Inequalities for Sums of Bounded Random Variables* | 1963 | M3, p. 15. La concentration des succès indépendants borne la probabilité d’obtenir trop peu d’enfants convenables. [M3, réf. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tree-Constructions-for-the-l1-Distortion-of-Binary-Edit-Distance-September-27-2026/paper.pdf#page=23) | à verser |
| OpenAI, *Finite-Circle Obstructions, Binary Codes, and Histogram Embeddings for Edit Distance* | 2026 | M3, p. 19. Le théorème 8.1 du compagnon M2 fournit la moitié supérieure du corollaire bilatéral de M3. [M3, réf. 14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tree-Constructions-for-the-l1-Distortion-of-Binary-Edit-Distance-September-27-2026/paper.pdf#page=23) | [Famille 099](#ce-que-démontrent-les-manuscrits) |
| Subhash Khot et Assaf Naor, *Nonembeddability theorems via Fourier analysis* | 2006 | M2, p. 2, et M3, p. 10. Les coupures et les déplacements d’une indicatrice sont l’antécédent de la comparaison spectrale. Les manuscrits établissent leurs propres inégalités de déplacement. [M2, réf. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Circle-Obstructions-Binary-Codes-and-Histogram-Embeddings-for-Edit-Distance-September-27-2026/paper.pdf#page=33) | à verser |
| Robert Krauthgamer et Yuval Rabani, *Improved lower bounds for embeddings into L1* | 2009 | M2, p. 2, et M3, p. 10. L’analyse des déplacements de coupures pour des mots sert de point de départ à la comparaison, ici effectuée avec plusieurs périodes premières. [M2, réf. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Circle-Obstructions-Binary-Codes-and-Histogram-Embeddings-for-Edit-Distance-September-27-2026/paper.pdf#page=33) | à verser |

## Ce que démontrent les manuscrits

Déplacer la première lettre d’un mot à la fin coûte au plus deux éditions, même si toutes les positions changent. Peut-on attribuer des coordonnées à chaque mot de sorte que la somme des différences absolues de coordonnées reproduise, à un facteur près, la distance d’édition de chaque paire ? Une insertion, une suppression et une substitution coûtent chacune une unité. Le domaine comprend le mot vide et tous les mots de longueur au plus $d$ sur un alphabet fini $\Sigma$. Les mots intermédiaires d’un chemin d’édition peuvent être plus longs.

**M1.** Soit $E_\Sigma(d)$ la plus petite distorsion, au sens de l’infimum sur les applications injectives dans $\ell_1$. Une distorsion $D$ permet, après une mise à l’échelle commune, d’encadrer chaque distance image entre $\mathrm{ED}/D$ et $\mathrm{ED}$. Il existe des constantes absolues $c,C>0$ et un seuil $d_0$ tels que, pour tout entier $d\ge d_0$ et tout $\Sigma$ d’au moins deux lettres, en posant $s(d)=\sqrt{\log d\,\log\log d}$,

$$
\exp(c\,s(d))\le E_\Sigma(d)\le\exp(C\,s(d)).
$$

Les logarithmes sont naturels. Même si l’alphabet grandit avec $d$, l’encadrement fixe l’ordre du **logarithme** de la distorsion. Pour la borne inférieure, des rangées de mots séparées par des marqueurs transforment un mauvais alignement en positions perdues. Des translations de périodes premières distinctes contraignent en parallèle les distances images. La borne supérieure étend le théorème binaire à longueur fixe d’Ostrovsky et Rabani. La dimension et le coût du calcul des coordonnées sont libres. [M1, p. 1, théorème 1.1 et p. 2–3, 12–13, preuves](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Edit-Distance-in-l1-Matching-Bounds-up-to-Constants-in-the-Exponent-September-27-2026/paper.pdf)

**M2.** Deux constructions sur des cercles discrétisés donnent chacune des témoins binaires de longueur commune. Pour coder leurs étiquettes, chacune des substitutions du théorème 4.1 emploie des blocs de largeur $w=O(\log(2|\Sigma|))$. Le même code vaut pour toutes les longueurs communes. À longueurs inégales, ce théorème donne seulement la borne supérieure de $w$ éditions binaires par édition d’origine. Pour la borne supérieure globale, d’autres coordonnées comptent les fenêtres de mots qui tombent dans chaque partie d’une partition. La moyenne sur toutes les partitions donne une application déterministe unique en dimension finie. Pour toute paire du domaine, sa distance image est comprise entre $\mathrm{ED}$ et $\exp(C\,s(d))\mathrm{ED}$, avec $C$ et le seuil indépendants de l’alphabet. [M2, p. 1, théorème 1.1, p. 11, théorème 4.1 et p. 25, théorème 8.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Circle-Obstructions-Binary-Codes-and-Histogram-Embeddings-for-Edit-Distance-September-27-2026/paper.pdf)

**M3.** Pour tout entier $d$ assez grand, il existe $1\le n\le d$ et au moins deux mots binaires de cette même longueur $n$ dont l’ensemble exige une distorsion d’au moins $\exp(c\,s(d))$. Deux preuves par arbres, l’une à périodes emboîtées et l’autre à phases sur le cercle, obtiennent cette borne. Le corollaire bilatéral utilise la borne supérieure de M2. L’outil réutilisable se trouve dans la première preuve. Pour une indicatrice $h$ sur un groupe abélien fini, la proportion des points où une translation change $h$ se calcule exactement à partir de ses coefficients de Fourier. [M3, p. 2, théorème 1.1, p. 10, lemme 3.4, et p. 19, corollaire 6.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tree-Constructions-for-the-l1-Distortion-of-Binary-Edit-Distance-September-27-2026/paper.pdf)

## Quel calcul du cycle 17 peut-on retrouver ?

**Fait du laboratoire.** Le cycle tire uniformément deux fonctions distinctement répertoriées dans la boule des circuits d’au plus $m$ portes, avec remise. Pour chaque fonction $F$ sur $n$ bits, il forme $h(z)=\bigoplus_{a,b}F(a,b,z)$ sur les $\ell=n-2$ derniers bits. Le coefficient de $x_1x_2z_i$ vaut $h(0)\oplus h(e_i)$, où $e_i$ retourne le seul bit $i$. Pour $m\ge1$, les translations permutent la boule. On peut donc remplacer l’origine par un point uniforme $t$ lorsqu’on moyenne sur les fonctions. Sur $k=\lfloor\ell/2\rfloor$ coefficients observés, le cycle exprime l’excès de collisions $X=2^k\Pr[Y(F)=Y(G)]-1$ comme $\sum_{r=1}^k\binom kr b_r^2$, où $b_r$ est le biais de parité de $r$ coordonnées distinctes. [Énoncé gelé](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md) · [Démonstration, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0017.md)

**Transfert.** Appliquer la preuve du lemme 3.4 à cette même $h$, à valeurs dans $\{0,1\}$. Pour $u$ fixé, posons $D_h(u)=\Pr_t[h(t)\ne h(t+u)]$. Sur le cube binaire, les caractères valent $(-1)^{S\cdot t}$ et le produit scalaire est pris modulo deux. Avec $\widehat h(S)=\mathbb E_t h(t)(-1)^{S\cdot t}$, le lemme donne

$$
D_h(u)=4\sum_{S\cdot u=1}|\widehat h(S)|^2.
$$

Le biais d’un bit est donc $b_1=1-2\mathbb E_F D_h(e_i)$. Pour deux bits distincts $i,j$, le terme $h(t)$ apparaît deux fois dans leur parité et s’annule. Les deux points restants diffèrent de $e_i+e_j$, d’où $b_2=1-2\mathbb E_F D_h(e_i+e_j)$ lorsque $k\ge2$. Cette traduction fournit un deuxième calcul des deux premiers rangs directement sur les tables de $h$.

| Contrôle effectué | Résultat |
|---|---|
| Boule entière à $n=m=4$, hors calendrier, $k=1$. Énumération par le générateur du laboratoire, contrôle de l’identité spectrale sur les quatre déplacements pour chacune des 13 624 tables. | $\mathbb E_F D_h(e_1)=658/1703$. Le biais $387/1703$ donne $X=149769/2900209<1/16$, également obtenu avec les effectifs directs 8 360 et 5 264. |
| À $n=52,m=104$, sous-famille du cycle où $h(z)=\bigoplus_{i\in T}z_i$ et $T$ est uniforme parmi les parties de taille 25 des 50 indices. | Un déplacement simple change $h$ avec probabilité $1/2$. Un déplacement double la change si exactement un des deux indices appartient à $T$, avec probabilité $2\binom{48}{24}/\binom{50}{25}=25/49$. Ainsi $b_1=0$, $b_2=-1/49$ et le rang deux apporte déjà $300/2401>1/16$ sur cette sous-famille. |

**Verdict.** Le lemme de M3 retrouve deux contributions précises au test des agents. Dès trois coordonnées, la parité peut faire intervenir quatre valeurs de $h$. Le calcul à deux points laisse ouverts les rangs supérieurs et les fréquences dans la boule entière au budget prescrit. L’obstruction géométrique pour les mots ne donne aucune estimation de ces fréquences. [Bilan et portée de C-169](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

**Contrôles de lecture.** Lecture ciblée des textes paginés et contre-lecture des hypothèses. Les passages déterminants ont été revus sur des rendus PDF à 200 dpi, M1 p. 1, M2 p. 11 et 25, M3 p. 2 et 10. Vérification des fractions par calcul entier. Les titres et chemins des trois manuscrits sont absents de l’index Lean fourni à la révision citée. Aucune compilation locale. Cette contre-lecture individuelle ne constitue pas un audit indépendant.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-099/README.md`](../../../fiches/openai-math-099/README.md)
