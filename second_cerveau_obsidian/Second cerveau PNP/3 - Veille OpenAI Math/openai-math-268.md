---
aliases:
  - "Famille 268 · L’écart d’énergie de Haldane pour le spin un"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-268/README.md"
---

# Famille 268 · L’écart d’énergie de Haldane pour le spin un

Statut — Appui local au contrôle des nombres de prolongements dans CYC-0037.  
Relevé — 2026-11-28  
Mots-clés — chaîne de Heisenberg, écart spectral, matrice de transfert, produit tensoriel, lampes visibles  
Concepts — borne, uniforme, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 41)

## Questions et réponses

**Comment montrer que l’énergie nécessaire pour exciter une chaîne de spins ne tend pas vers zéro quand la chaîne s’allonge ?** Sur les anneaux pairs, un doublement de la longueur et de la température inverse propage les estimations de départ. Sur les chaînes ouvertes impaires, il faut aussi vérifier que les deux extrémités voient la direction dominante du transfert.

**Quelle condition aux extrémités donne une lacune explicite sur les chaînes impaires ?** Le même champ magnétique h = 3/5 est fixé aux deux extrémités de la chaîne ouverte de spin un. Pour 2L+1 sites et L ≥ 960, la lacune dépasse log(10)/392.

**À quoi sert de prendre deux copies du même comptage dans CYC-0037 ?** Le calcul donne un second moment des nombres de prolongements. Le comparer au carré de leur moyenne détecte la non-uniformité des poids des mots visibles du témoin.

## En mots simples

Une courte chaîne peut demander une énergie mesurable pour quitter son état le plus bas. En la rallongeant, cet écart pourrait devenir arbitrairement petit. Deux lectures de la même somme permettent de suivre le poids du premier état excité quand on double la longueur. Si la chaîne a des extrémités, il faut encore vérifier que les champs appliqués aux deux bouts sélectionnent bien la contribution dominante.

## Ce qui a débloqué

- **Familles** — spectral, transformation
- **Sphère de départ** — physique mathématique
- **Transformation** — Lire la fonction de partition dans la direction spatiale pour contrôler les poids des énergies.
- **Sphère d’accueil** — analyse
- **Outil** — Comparer deux expressions de la fonction de partition par un opérateur de transfert spatial. — ancrage : « La preuve représente la même fonction de partition par deux sommes, l’une sur les énergies et l’autre sur les valeurs propres d’un opérateur de transfert spatial. »
- **Hypothèse qui rend l’outil applicable** — Dans la chaîne ouverte impaire, les deux extrémités portent le champ prescrit. — ancrage : « Le même champ magnétique h = 3/5 est fixé aux deux extrémités de la chaîne ouverte de spin un. »
- **Forme d’obstacle levé** — Il fallait empêcher l’écart de disparaître en allongeant la chaîne. — ancrage : « Même si chaque chaîne finie présente un écart, cet écart pourrait tendre vers zéro à mesure qu’on ajoute des sites. »
- **Ce que l’outil ne donne pas** — La conclusion sur l’indice vaut pour toute limite locale sous-séquentielle sélectionnée.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontrent les manuscrits

Combien d’énergie faut-il pour exciter une longue chaîne de spins initialement au repos dans son état de plus basse énergie ? Même si chaque chaîne finie présente un écart, cet écart pourrait tendre vers zéro à mesure qu’on ajoute des sites. Les deux manuscrits établissent des bornes inférieures strictement positives pour l’interaction antiferromagnétique bilinéaire de Heisenberg entre voisins, avec un spin un à chaque site et un couplage égal à un. Pour $n$ sites, l’espace des états a dimension $3^n$. La condition aux extrémités distingue les deux résultats.

**M1. Anneau de longueur paire.** Pour tout entier pair $L\ge 60$, l’état fondamental est unique et l’écart $\gamma_L$ à la prochaine énergie **distincte** dépasse $\tfrac{4}{105}\log(80/79)$. Pour tout $L$ pair à partir de $2304$, il dépasse $\log(20)/784$. La limite inférieure sur les longueurs paires est donc **au moins** $\log(20)/784$. La preuve représente la même fonction de partition par deux sommes, l’une sur les énergies et l’autre sur les valeurs propres d’un opérateur de transfert spatial. Des certificats finis amorcent un doublement conjoint de la longueur et de la température inverse. La concentration des poids thermiques qui en résulte borne le rapport entre le poids du premier état excité et celui de l’état fondamental. [M1, p. 2, théorème 1.1, p. 11, proposition 4.3 et p. 19, preuve du théorème.] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-periodic-spin-one-Haldane-gap-September-24-2026/paper.pdf)

**M2. Chaîne ouverte de longueur impaire.** Un même champ fixé à $h=3/5$ agit sur les deux extrémités. Pour tout entier $L\ge 960$, donc dès $2L+1=1921$ sites, les deux énergies les plus basses, comptées **avec multiplicité**, vérifient $E_1-E_0>\log(10)/392$. M2 reprend les estimations intermédiaires de M1 sur le transfert périodique. Une chaîne ouverte fait intervenir deux vecteurs de bord. Il faut contrôler leur projection sur la direction dominante du transfert, car une direction dominante peut être invisible au bord. M2 contrôle le reste avec des champs opposés, puis une rotation permet de traiter les champs de même signe et les longueurs impaires. Par le théorème de Tasaki, toute limite locale sous-séquentielle des états fondamentaux ainsi sélectionnés a l’indice $-1$. L’unicité de la limite en volume infini reste distincte de ce résultat. [M1, p. 18, corollaire 5.6. M2, p. 1, théorème 1.1, p. 4, proposition 2.1, p. 11, proposition 4.2, p. 15, lemme 6.1 et p. 16, corollaire 7.1.] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-boundary-field-gap-for-the-spin-one-Heisenberg-chain-September-24-2026/paper.pdf)

## Quel calcul passe des spins aux lampes ?

**Fait du manuscrit.** Pour calculer la norme d’un vecteur d’essai périodique, M1 doit sommer les carrés d’amplitudes de la forme $\operatorname{tr}(A_{s_1}\cdots A_{s_N})$. Il assemble deux copies des matrices portant **la même** étiquette $s$, puis somme les produits tensoriels $A_s\otimes A_s$. La trace de la puissance $N$ de cette somme donne la somme des carrés. En effet, $\operatorname{tr}(X\otimes X)=\operatorname{tr}(X)^2$. Cette partie algébrique du lemme se vérifie par développement pour tout alphabet fini et toute longueur positive. [M1, annexe C, p. 26–27, équations (C.1)–(C.2) et lemme C.1.]

**Fait du laboratoire.** CYC-0037 compte les mots d’un cercle où trois lampes consécutives ne peuvent avoir la même valeur. Son témoin périodique comporte $t$ blocs de six lampes. Dans chaque bloc, au moins une des trois lampes de rang impair, les *ports*, doit être allumée. Au premier bloc, le motif visible $111$ admet un prolongement et chacun des six motifs mixtes en admet trois. Les sept motifs admissibles ont donc des poids différents. [Démonstration de CYC-0037, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Affirmation réfutée C-299](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-299)

**Inférence de transfert.** On peut vérifier cette différence de poids sans dresser la table des $7^t$ motifs visibles. Pour chaque triple autorisé $s=(a,b,c)$, soit $D_s=A_aUA_bUA_cU$, dans la notation du cycle. $A_a$ ajoute la lampe fixée à $a$ en mémorisant les deux bits précédents, et $U=A_0+A_1$ ajoute une lampe libre. Pour une suite visible $y=(s_1,\ldots,s_t)$, le nombre $c_y$ de prolongements est la trace du produit des $D_{s_i}$, qui ferme le cercle. Tous les $K=7^t$ motifs autorisés sont réalisables en donnant à chaque lampe paire la valeur opposée à celle de la lampe précédente.

La dimension des $D_s$ est quatre. Une matrice de dimension seize suffit donc pour compter les **paires ordonnées** de mots qui coïncident aux ports. Par le calcul de M1,

$$
N=\sum_y c_y=\operatorname{tr}\!\left[\left(\sum_s D_s\right)^t\right],
\qquad
Q=\sum_y c_y^2=\operatorname{tr}\!\left[\left(\sum_s D_s\otimes D_s\right)^t\right].
$$

L’écart $KQ-N^2=\sum_{y<z}(c_y-c_z)^2$ s’annule exactement lorsque tous les motifs visibles ont autant de prolongements. Un total positif suffit donc pour réfuter l’uniformité. Voici les résultats obtenus par les deux traces et retrouvés par énumération directe des $2^{6t}$ mots, fenêtres à la jonction du cercle comprises.

| Lampes | Motifs $K$ | Mots $N$ | Paires $Q$ | $KQ-N^2$ |
|---:|---:|---:|---:|---:|
| 6 | 7 | 19 | 55 | 24 |
| 12 | 49 | 271 | 1 759 | 12 750 |
| 18 | 343 | 4 381 | 67 831 | 4 072 872 |

**Verdict.** Le calcul à deux copies de M1 fournit un certificat exact de non-uniformité pour le témoin de CYC-0037 et un test de même dimension pour ses répétitions. Son domaine suppose les blocs consécutifs et les ports identifiés. Le comptage pour un câblage disjoint arbitraire reste ouvert dans le rapport du cycle. Les bornes d’énergie de M1 et M2 n’interviennent pas dans ce certificat. [Bilan et limites de CYC-0037](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

**Contrôles et portée.** Lecture ciblée des textes paginés des deux manuscrits, contre-lecture des conventions de multiplicité, des seuils et des conditions au bord. Vérification sur les pages PDF rendues à 200 dpi de M1 (p. 2 et 27) et M2 (p. 1 et 16). Les deux calculs entiers sur les lampes ont été exécutés pour cette fiche. Les certificats thermiques et variationnels des auteurs n’ont pas été recalculés. L’index Lean fourni ne liste aucun des deux titres. Aucune compilation locale ni relecture indépendante de cette fiche.

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages d’emploi des manuscrits [M1 (références p. 29)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-periodic-spin-one-Haldane-gap-September-24-2026/paper.pdf#page=29), [M2 (références p. 27)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-boundary-field-gap-for-the-spin-one-Heisenberg-chain-September-24-2026/paper.pdf#page=27).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Michael Aizenman et Bruno Nachtergaele, *Geometric aspects of quantum spin states* | 1994 | Développement ordonné des interactions qui représente la fonction de partition. M1, p. 8 (réf. 4). Voir aussi M2, p. 3. | à verser |
| Bennett L. Fox et Peter W. Glynn, *Computing Poisson probabilities* | 1988 | Majoration de la queue des poids après troncature de la série. M1, p. 21, 24 (réf. 10). Voir aussi M2, p. 20. | à verser |
| David Pérez-García, Frank Verstraete, Michael M. Wolf et J. Ignacio Cirac, *Matrix product state representations* | 2007 | Représentation périodique du vecteur d’essai par un produit de matrices. M1, p. 27 (réf. 20). Voir aussi M2, p. 23 pour la version ouverte. | à verser |
| Hal Tasaki, *Ground state of the S = 1 antiferromagnetic Heisenberg chain is topologically nontrivial if gapped* | 2025 | Passage de la borne en volume fini à la limite locale. M1, p. 19 (réf. 22). Indice de torsion de l’état limite sélectionné par les champs de bord. M2, p. 16–17 (réf. 20). | à verser |
| OpenAI, *The periodic spin-one Haldane gap* | 2026 | Opérateur de transfert et estimations périodiques nécessaires au contrôle des vecteurs de bord. M2, p. 3–7 (réf. 16). | [[3 - Veille OpenAI Math/openai-math-268\|fiche de la famille 268]] |
| M. Fannes, B. Nachtergaele et R. F. Werner, *Finitely correlated states on quantum spin chains* | 1992 | Cadre des états à corrélations finies pour construire les vecteurs d’essai. M1, p. 3 (réf. 9). Voir aussi M2, p. 2. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-268/README.md`](../../../fiches/openai-math-268/README.md)
