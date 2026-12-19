# CYC-0084 · Seconde recherche avec les mots de C (`recherche-c`)

Auteur de la seconde recherche, 4 décembre 2026, phase 5, protocole 2. Intervenant distinct de l'explorateur C et du bibliothécaire. Lectures : `AGENTS.md`, `.claude/workflow-agentique.md`, `RESEARCH_PROTOCOL.md`, `spec.md` du cycle, le rapport de C descellé, `CYC-0084-litterature.md`. Non lus : `notes-direction.md`, `memoire/evaluation/`.

## L'idée de C, dans ses mots

Majorer θₙ = |Eₘ₋d|/|Eₘ| par l'inégalité de Plünnecke–Ruzsa dans le groupe (F₂)^N, N = 2ⁿ. On pose A = Eₘ₋d et B = G_p, l'ensemble des indicatrices des parties à p = binom(n,2) points. Ajouter une telle indicatrice par XOR coûte t·n portes pour t points, donc exactement d = n·p pour t = p. D'où A + B ⊆ Eₘ et |A + B| ≤ K|A| avec K = 1/θₙ. Plünnecke–Ruzsa donne |hB| ≤ K^h|A|. Comme hB contient les indicatrices de poids hp, on obtient θₙ ≤ (|Eₘ₋d|/binom(N, hp))^(1/h) pour tout h tel que hp ≤ N.

Verdict — non retrouvée après la seconde recherche

## En bref

- **Verdict.** Ni le carnet ni la littérature consultée n'emploient Plünnecke–Ruzsa, ni aucun outil de sommes de parties, pour comparer des classes de circuits de tailles voisines ou des ensembles de tables de vérité. Le but de C, montrer que θₙ tend vers zéro, est en revanche déjà atteint dans la littérature par un autre mécanisme : l'isopérimétrie du cube chez Chow 2011, retrouvée par le bibliothécaire.
- **Énoncé vérifié.** Petridis 2012, théorème 1.2, attribué à Ruzsa. Soient A et B des parties finies d'un groupe abélien telles que |A + B| ≤ α|A|. Alors |kB − lB| ≤ α^(k+l)|A| dès que k + l > 1. Le théorème 1.1 (Plünnecke) donne déjà ce dont C a besoin : il existe X ⊆ A non vide tel que |X + hB| ≤ α^h|X|, d'où |hB| ≤ |X + hB| ≤ α^h|A|.
- **Comparaison.** Avec le même lemme de comptage, la borne de C est au moins aussi forte que la borne isopérimétrique dans tous les cas calculés, et souvent plus forte. Elle demande aussi moins d'hypothèses. Le détail est au § 4.

## 1. Ce que le carnet savait déjà

**État de l'index.** Le manifeste de l'index par le sens date du 4 décembre à 00 h 54. Une seule fiche a été modifiée après : celle des corbeaux, à 01 h 15. Je ne l'ai pas réindexée, mais je l'ai lue directement par `rg`.

**Questions posées au carnet, avec les mots de C.**

1. Le carnet emploie-t-il l'inégalité de Plünnecke–Ruzsa sur les sommes itérées dans F₂^N, en particulier sur des tables de vérité ?
2. La combinatoire additive a-t-elle déjà servi à mesurer la croissance du nombre de fonctions calculables quand on ajoute des portes ?
3. Ajouter par XOR une fonction de petit coût à toutes les fonctions d'une classe : le carnet en tire-t-il un ensemble de sommes ?
4. Le carnet borne-t-il le rapport entre le nombre de fonctions calculables avec j − k portes et celui avec j portes ?

**Requêtes tapées et ce qu'elles ont rendu.**

| Requête | Rendu |
|---|---|
| `memoire.py mots "Plünnecke"`, puis `"Petridis"` | Famille 086 (transformée de Hilbert trilinéaire), qui cite Petridis 2012 pour une autre application. Aucun lien avec les circuits. |
| `memoire.py mots "Ruzsa"` | Résolution de Szemerédi par les normes de Gowers (Freiman–Ruzsa) et famille 266. Aucun lien avec les circuits. |
| `memoire.py mots "sumset"`, `"doubling"`, `"Freiman"` | Familles 078, 098 et 075, et la fiche Szemerédi. Hors sujet. |
| `memoire.py mots "combinatoire additive"` | Le cap set, la fiche 50 (effectifs des profils), la fiche 31, la famille 013 (sommes de deux ensembles et nombres premiers), Kakeya et Szemerédi. Aucune de ces fiches n'applique un outil de sommes aux classes Eⱼ. |
| `memoire.py mots "sommes de parties"` | Familles 013, 162, 296, 248, 379 et d'autres. Hors sujet. |
| `rg -i "plünnecke\|petridis\|ruzsa"` sur `fiches/`, `memoire/`, `laboratoire/` et `bibliotheque/.extraits/` | Des citations de Petridis 2012 dans les familles 086 et 162 (sommes itérées pour des progressions, couverture de Ryser), et de Ruzsa pour Szemerédi. Les extraits de la bibliothèque n'ont aucune occurrence de Plünnecke. |
| `rg -i "sumset\|additive combinatorics"` dans `bibliotheque/.extraits/` | Gowers 2008 (index, généralités) et Wigderson 2019 (« sumset sources », extracteurs). Rien sur le comptage des circuits. |
| Par le sens, question 1 (formulée en anglais) | Familles 086, 023, 091, 147, 277, 013 et 159, `veille-hirahara-2018` (sens 1 : seuil MCSP en moyenne), fiche 03, résolution ETH. Rien d'additif appliqué aux circuits. |
| Par le sens, question 2 | Orientations 49-50, fiches 31, 08, 05, 50 et 27, famille 347, veille sur la barrière de localité, famille 304. Le comptage de Shannon est présent, la combinatoire additive est absente. |
| Par le sens, question 3 | Fiche sur P = NP, circuits, coupures et parités ; surcoût et composantes XOR des pivots ; fiches 16 et 48 ; biais cubique ; familles 164, 159, 238 et 013. Les translations y sont présentes (fiche 48, C-128, C-129), mais rien n'en fait des sommes itérées. |
| Par le sens, question 1 reformulée en français | Les familles de veille 164, 013, 023, 073, 292, 197, 248, 153 et 091, et Deligne–Weil I. Hors sujet. |
| Par le sens, question 4 | Familles 011 et 356, fiches 05, 33 et 50, orientations 49-50, intervalle collectif, familles 077 et 027. Aucune ne borne le rapport. |
| `rg` dans la fiche des corbeaux (4 décembre) | L'esquisse isopérimétrique N·\|Eₘ₋d\| ≤ \|Eₘ\|·log₂\|Eₘ\|, rattachée depuis à Chow 2011 et à Jukna 2012, remarque 1.20. Aucune mention d'une méthode additive. |

**Conclusion.** Le carnet connaît Plünnecke–Ruzsa seulement à travers deux manuscrits de la veille OpenAI, sur d'autres sujets, et Petridis 2012 a une ligne de bibliographie (BIB-05477, « non lu »). Pour θₙ, le carnet a seulement la voie isopérimétrique (corbeaux, bibliothécaire). L'idée de C n'y figure pas.

## 2. Ce que rendent la littérature et la toile

| Requête (moteur de recherche, sans donnée du projet) | Rendu |
|---|---|
| « Plünnecke–Ruzsa inequality Boolean circuits number of functions computable size sumset » (recherche étendue) | Rien sur les circuits. Les résultats sont l'AFP Isabelle (*The Plünnecke–Ruzsa Inequality*), Wikipédia, un article de Plünnecke à sommants différents, le billet de Gowers de 2011 sur la preuve de Petridis, et des articles de sommes dans d'autres cadres. |
| « additive combinatorics sumset set of truth tables computable by small circuits XOR growth "circuit size" Plünnecke » (recherche étendue) | Rien sur les tables de vérité. On obtient des notes générales : Green, MIT 18.225, entropie. |
| « "small doubling" OR "sumset" "circuit complexity" … point functions XOR translates » (recherche étendue) | Rien qui corresponde. Les résultats portent sur la communication des fonctions XOR, des algorithmes paramétrés par le doublement, et des extracteurs. |
| « Minimum Circuit Size Problem "sumset" OR "Plünnecke" OR "additive combinatorics" truth table counting » | MCSP et comptage de Shannon seulement. |
| « "number of Boolean functions" computable by circuits of size s versus s+n ratio tends to zero … » (recherche étendue) | Des cours (Arora–Barak, Kabanets, Trevisan, Buss) avec le comptage de Shannon et la hiérarchie SIZE(s) ⊊ SIZE(10s). Aucun rapport de cardinaux. |
| « growth of the number of Boolean functions computable with s+cn gates ratio isoperimetric Chow » | Chow 2011 (déjà retenu par le bibliothécaire) : O(n) portes changent une valeur de la table, puis inégalité de Bezrukov. Mécanisme isopérimétrique, pas additif. |
| « additive combinatorics survey theoretical computer science Lovett Viola … circuit lower bounds Plünnecke-Ruzsa » | Lovett 2017 (Theory of Computing, Graduate Surveys 8) et Viola 2011 (Graduate Surveys 3). D'après leurs résumés, ces synthèses portent sur la communication, l'extraction, les tests et les codes. Rien n'y signale de comptage de classes de circuits. Je n'ai pas lu leur texte entier (PDF non téléchargé). |
| « Kolmogorov complexity Plünnecke … Romashchenko », puis une variante avec Shen | Analogues entropiques de Plünnecke–Ruzsa (Madiman 2012, et les travaux de Ruzsa et de Tao), traduction combinatoire des inégalités de Kolmogorov. Aucun analogue « complexité de circuit » des sommes de parties. |
| « Tao Vu Additive Combinatorics "Corollary 6.29" Plünnecke » | Mudgal 2023 (arXiv:2303.15910) cite Plünnecke–Ruzsa comme « [27, Corollary 6.29] ». Je n'ai pas vérifié dans le livre que [27] renvoie à Tao et Vu 2006. |

**Sources consultées en entier ou sur la partie utile.** La page ar5iv de Petridis 2012 (arXiv:1101.3507), avec les théorèmes 1.1, 1.2 et 3.1 et la proposition 2.1. La page Wikipédia « Plünnecke–Ruzsa inequality », pour recouper l'énoncé et ses références (Plünnecke 1970, Ruzsa 1989, Petridis 2014). Les pages de résultats ci-dessus. Pour Lovett 2017, Viola 2011 et Green, je n'ai lu que les résumés et les extraits rendus par le moteur.

**Conclusion.** Je n'ai trouvé aucun emploi publié de Plünnecke–Ruzsa, ni d'aucune inégalité de sommes, pour comparer |Eₛ| et |Eₛ₊ₖ| ou des ensembles de tables de vérité définis par la taille de circuit. L'antécédent le plus proche est Chow 2011. Son mécanisme est voisin : le théorème de Plünnecke est, à l'origine, une inégalité de grossissement (« magnification ratio ») dans des graphes stratifiés commutatifs, c'est-à-dire une expansion de sommets, et Chow emploie une isopérimétrie de sommets (Bezrukov 1994). Mais Chow ne passe pas par des sommes itérées.

## 3. Énoncé vérifié de Plünnecke–Ruzsa

**Source.** G. Petridis, « New proofs of Plünnecke-type estimates for product sets in groups », *Combinatorica* 32(6), 721–733, 2012, arXiv:1101.3507. Lu sur la page ar5iv.

- **Théorème 1.1 (Plünnecke).** Soient A et B des parties finies d'un groupe abélien avec |A + B| ≤ α|A|. Pour tout h, il existe X ⊆ A tel que |X + hB| ≤ α^h|X|. En particulier, |A + A| ≤ α|A| entraîne |hA| ≤ α^h|A|.
- **Théorème 1.2 (Plünnecke–Ruzsa, attribué à Ruzsa).** Sous la même hypothèse, |kB − lB| ≤ α^(k+l)|A|, pourvu que k + l > 1.
- **Théorème 3.1.** On peut prendre le même X ⊆ A, celui qui minimise |X + B|/|X|, pour tous les h.
- **Proposition 2.1 (lemme de Petridis, valable dans tout groupe).** Si K = |XB|/|X| ≤ |ZB|/|Z| pour toute partie Z ⊆ X, alors |CXB| ≤ K|CX| pour toute partie finie C.

**Recoupement.** Wikipédia donne la même forme et la dit « la plus citée » : |mB − nB| ≤ K^(m+n)|A| pour tous entiers m, n ≥ 0, avec Plünnecke 1970 pour la forme |mB| ≤ K^m|A| et Ruzsa 1989 pour la forme générale. Tao et Vu 2006 (chapitre 6) donnent le même énoncé ; le numéro de corollaire n'est pas vérifié.

**Traduction pour C.**

- Le groupe est (F₂)^N, abélien, où −B = B. Les parties A = Eₘ₋d et B = G_p sont finies et non vides.
- Pour h ≥ 2, le théorème 1.2 avec k = h et l = 0 donne directement |hB| ≤ K^h|A|.
- Pour h = 1, l'inégalité |B| ≤ |A + B| ≤ K|A| est immédiate.
- On peut aussi partir du théorème 1.1 : X est non vide, donc |hB| ≤ |X + hB| ≤ K^h|X| ≤ K^h|A|.

L'hypothèse que C citait de mémoire est donc exacte, et elle suffit.

## 4. Comparaison avec l'isopérimétrie du bibliothécaire

| | Isopérimétrie (bibliothécaire) | Plünnecke–Ruzsa (C) |
|---|---|---|
| Théorème extérieur | O'Donnell 2014, théorème 2.39 (Harper, Bernstein, Hart) | Petridis 2012, théorème 1.1 ou 1.2 |
| Coût de construction | Changer une valeur : n portes | Changer p valeurs : p·n = d portes (même lemme, itéré t fois) |
| Hypothèses de taille | \|Eⱼ\| ≤ 2^(N−1) à chacun des p pas, donc pour la plus grande classe Eₘ | Aucune pour appliquer le théorème. La borne n'est utile que si 2^U < binom(N, hp), où U majore log₂\|Eₘ₋d\| |
| Classe à compter | Eⱼ pour j allant de m − d + n à m : il faut un majorant de \|Eₘ\| | Seulement Eₘ₋d, la plus petite |
| Forme | θₙ ≤ ∏ᵢ (log₂\|E_{m−(i−1)n}\|/N) ≤ (Lₙ/N)^p | θₙ ≤ (2^U/binom(N, hp))^(1/h). En forme close, (2(U+p)/N)^p. Avec le meilleur h ≈ (ln 2)·U/p, on obtient environ ((ln 2)·U/N)^p |

**Constante.** Avec le meilleur h, Plünnecke donne log₂(1/θₙ) ≈ p·log₂(N/(U·ln 2)). L'isopérimétrie donne au mieux p·log₂(N/U′), où U′ ≥ U majore la plus grande classe. À comptage égal, Plünnecke gagne donc au moins le facteur (ln 2)^p. Il gagne beaucoup plus quand m − d ≪ m, comme à la première longueur définie.

**Valeurs recalculées.** Script de contrôle dans le bac à sable, non versé. Les deux voies utilisent la forme close du lemme 2 de C pour U ; ce lemme n'est pas encore audité.

| (c, β), premier n | Isopérimétrie, comptage brut Lₙ | Isopérimétrie, comptage raffiné pas à pas | Plünnecke, forme close | Plünnecke, meilleur h |
|---|---|---|---|---|
| (1, 1/4), n = 103 | 412 571 | 424 283 | 446 713 | 455 062 (h = 16) |
| (1, 1/2), n = 41 | 17 023 | 18 641 | 20 181 | 21 457 |
| (1, 0,9), n = 17 | 146 | 431 | 899 | 1 149 |
| (2, 1), n = 16 | 37 | 271 | 529 | 724 |

Les nombres sont des minorants de log₂(1/θₙ).

À β = 1 et c = 1, les deux voies laissent une fenêtre non décidée. L'isopérimétrie raffinée n'est applicable qu'à partir de n ≈ 45. Plünnecke est négative de n = 25 à 40 environ, puis positive dès n = 45. Le rapport des deux bornes tend vers 1/ln 2 ≈ 1,39 (par exemple, à n = 80 : 69,7 contre 50,4). Pour c = 1,5 et β = 1, les deux voies concluent dès n = 16, et Plünnecke donne environ 1,3 fois plus de bits.

**Écart avec le rapport de C.** C annonce 447 480 bits avec le meilleur h à n = 103. Mon recalcul, en sommes exactes de log₂ pour binom(N, hp), donne 455 062 avec la forme close de U. L'écart vient probablement de la valeur de U choisie (somme exacte ou forme close) ou de la perte de précision de lgamma en N = 2¹⁰³. L'auditeur devra le relire.

**Bilan de la comparaison.** Plünnecke donne la meilleure constante dans tous les cas calculés. Il demande aussi moins d'hypothèses : aucune condition de demi-cube à chaque pas, un comptage de la seule classe Eₘ₋d, et un théorème de combinatoire additive dont la preuve tient en une page (Petridis). L'isopérimétrie garde deux avantages. Elle avance pas à pas, de n portes, ce qui vaut pour tout écart g multiple de n. Et elle n'a besoin d'aucun coefficient binomial. Les deux voies partagent le lemme du minterme à n − 1 portes et le comptage des circuits. Le raffinement par r!, qui seul décide β = 1 pour 1 ≤ c < 2, reste à auditer dans les deux cas.

Test — L'idée de C se juge à comptage égal. Il faut d'abord auditer le lemme 2 de C (descriptions distinctes, division par r!, constantes 5,443 et 2,886) et le coût t·n de G_t. Ensuite, recalculer en entiers exacts les deux bornes au premier n défini et dans la fenêtre β = 1, c = 1 (n de 20 à 50). L'idée apporte quelque chose si sa borne reste strictement meilleure que l'isopérimétrique, ou si elle décide un couple (c, β) ou une longueur que l'isopérimétrie laisse ouverts. Aux petites longueurs (n = 2, 3, 4), l'expérience R3 doit contrôler l'inclusion Eₛ ⊕ G_t ⊆ Eₛ₊ₜₙ et l'inégalité |Eₛ|/|Eₛ₊ₜₙ| ≤ (|Eₛ|/binom(2ⁿ, ht))^(1/h) pour tous les (s, t, h) admissibles.

## Références

- Bezrukov 1994 · S. L. Bezrukov, « Isoperimetric problems in discrete spaces », *Extremal Problems for Finite Sets*, Bolyai Soc. Math. Stud. 3, 59–91. Utilisé par Chow ; non lu.
- Chow 2011 · T. Y. Chow, « Almost-natural proofs », *J. Comput. Syst. Sci.* 77(4), 728–737, arXiv:0805.1385. Mécanisme relu dans le résultat de recherche ; proposition 2 lue par le bibliothécaire.
- Jukna 2012 · S. Jukna, *Boolean Function Complexity*, Springer. Remarque 1.20, d'après le dossier du bibliothécaire.
- Lovett 2017 · S. Lovett, « Additive combinatorics and its applications in theoretical computer science », *Theory of Computing Graduate Surveys* 8. Résumé seulement.
- Madiman 2012 · M. Madiman, A. W. Marcus, P. Tetali, « Entropy and set cardinality inequalities for partition-determined functions », *Random Structures & Algorithms* 40, arXiv:0901.0055. Résumé seulement : analogues entropiques de Plünnecke–Ruzsa.
- O'Donnell 2014 · R. O'Donnell, *Analysis of Boolean Functions*, CUP, arXiv:2105.10386. Théorème 2.39, d'après le dossier du bibliothécaire.
- Petridis 2012 · G. Petridis, « New proofs of Plünnecke-type estimates for product sets in groups », *Combinatorica* 32(6), 721–733, arXiv:1101.3507. Théorèmes 1.1, 1.2 et 3.1 et proposition 2.1 lus sur ar5iv.
- Petridis 2014 · G. Petridis, « The Plünnecke–Ruzsa inequality: an overview », *Combinatorial and Additive Number Theory*, Springer Proc. Math. Stat. 101, 229–241. Notice relevée sur Wikipédia ; non lu.
- Plünnecke 1970 · H. Plünnecke, « Eine zahlentheoretische Anwendung der Graphtheorie », *J. reine angew. Math.* 243, 171–183. Notice relevée sur Wikipédia ; non lu.
- Mudgal 2023 · A. Mudgal, « Unbounded expansion of polynomials and products », arXiv:2303.15910 (annoncé à paraître dans *Mathematische Annalen*). Seul le renvoi à Tao et Vu a été lu.
- Ruzsa 1989 · I. Z. Ruzsa, « An application of graph theory to additive number theory », *Scientia, Ser. A* 3, 97–109. Notice relevée sur Wikipédia ; non lu.
- Shannon 1949 · C. E. Shannon, « The synthesis of two-terminal switching circuits », *Bell System Technical Journal* 28, 59–98.
- Tao et Vu 2006 · T. Tao, V. Vu, *Additive Combinatorics*, Cambridge University Press, chapitre 6. Numéro du corollaire non vérifié.
- Viola 2011 · E. Viola, « Selected results in additive combinatorics: an exposition », *Theory of Computing Graduate Surveys* 3. Résumé seulement.
