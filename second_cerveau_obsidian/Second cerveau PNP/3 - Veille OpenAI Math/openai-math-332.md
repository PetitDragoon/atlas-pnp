---
aliases:
  - "Famille 332 · Lisser une marche dans ℓ₁ par la médiane de trois observations"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-332/README.md"
---

# Famille 332 · Lisser une marche dans ℓ₁ par la médiane de trois observations

Statut — Appui local au certificat qui exclut une représentation par clauses binaires dans CYC-0044  
Relevé — 2026-11-28  
Mots-clés — cotype métrique de Markov, prolongement lipschitzien, médiane coordonnée, majorité, clauses binaires  
Concepts — transfert, borne, modele, verification
Repasse — 2026-12-03, GPT (repasse complète, lot 47)

## Questions et réponses

**Comment rapprocher en moyenne les valeurs de deux états consécutifs sans trop déplacer celles qu’on avait placées au départ ?** On part trois fois indépendamment du même état et on retient la valeur médiane de chaque coordonnée à l’arrêt. L’espérance donne les nouveaux vecteurs et la même borne contrôle les deux coûts pour toute taille de chaîne.

**La borne de lissage de la marche réversible dans ℓ¹ varie-t-elle avec le nombre d’états ?** L’inégalité proposée utilise la constante 3024, commune aux chaînes finies, aux vecteurs initiaux et aux horizons entiers positifs.

**Pourquoi la médiane de trois mots admis exclut-elle ici une représentation par contraintes binaires ?** La majorité coordonnée par coordonnée des trois mots vaut 000, que la clause ternaire refuse. Les relations obtenues par projection des contraintes binaires étudiées sont pourtant fermées sous cette majorité.

## En mots simples

Chaque état porte une liste de valeurs. On veut que deux états qui se suivent portent des listes proches, tout en déplaçant peu les valeurs initiales. Depuis chaque état, on fait partir trois marches indépendantes et on regarde leurs points d’arrivée. Pour chaque coordonnée, on garde la valeur du milieu puis on en prend la moyenne sur les tirages. Le déplacement et la variation entre voisins sont alors contrôlés ensemble.

## Le résultat du manuscrit

À chaque état d’une marche aléatoire, associons un vecteur réel dont la somme des valeurs absolues est finie. Dans cet espace, noté $\ell_1$, la distance $d$ additionne les écarts absolus coordonnée par coordonnée. Peut-on déplacer les vecteurs assez peu pour que deux états consécutifs de la marche aient, en moyenne, des valeurs proches ? Le manuscrit unique de la famille donne une borne commune à toutes les tailles de la chaîne. [M1, p. 1, définition 1.1 et théorème 1.2] [Manuscrit d’OpenAI du 5 octobre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Metric-Markov-Cotype-Two-of-l1-October-5-2026/l1-markov-cotype.pdf)

Fixons deux entiers $n,t\ge1$, une loi de probabilité $\pi$ sur les $n$ états, une matrice stochastique $A=(a_{ij})$ réversible pour $\pi$ et des vecteurs $x_1,\ldots,x_n\in\ell_1$. Écrivons $A_t=(A+A^2+\cdots+A^t)/t$. Il existe des vecteurs $y_1,\ldots,y_n\in\ell_1$ tels que

$$
\sum_i\pi_i d(x_i,y_i)^2+
t\sum_{i,j}\pi_i a_{ij}d(y_i,y_j)^2
\ \le\ 3024\sum_{i,j}\pi_i (A_t)_{ij}d(x_i,x_j)^2.
$$

Le membre de droite mesure la variation initiale à un temps tiré uniformément entre 1 et $t$. La borne sur la constante de cotype est donc $N_2(\ell_1)\le12\sqrt{21}$. La preuve utilise seulement la stationnarité $\pi A=\pi$ et autorise des états de masse nulle. Les $y_i$ appartiennent à l’espace ambiant, y compris lorsque les $x_i$ sont tous dans un sous-espace. [M1, p. 1, (1.1) et théorème 1.2, p. 2, discussion des sous-espaces, p. 8, remarque 5.1]

**La construction.** Chaque coordonnée des $n$ points est décomposée en seuils. Les coupures ainsi obtenues codent exactement les distances par une somme pondérée de désaccords binaires et permettent de reconstruire les points par une application contractante. On démarre trois marches indépendantes au même état $i$. Chacune s’arrête après un nombre géométrique de pas de moyenne $t$, éventuellement nul. On prend la médiane coordonnée par coordonnée des trois vecteurs terminaux, puis son espérance pour obtenir $y_i$. Pour un seuil franchi avec probabilité $r$ par une marche, la médiane le franchit avec probabilité $3r^2(1-r)+r^3=3r^2-2r^3$. Une estimation de martingale donne le facteur 108, puis la comparaison du temps géométrique avec la moyenne des $t$ premiers temps donne le facteur 28. [M1, p. 3, lemme 2.1, p. 5, corollaire 3.2 et lemme 4.1, p. 7, (5.4)–(5.5), p. 8, (5.6)]

Pour les scalaires complexes, le manuscrit obtient $N_2(\ell_1(\mathbb C))\le12\sqrt{42}$. Une autre conséquence répond à la question du prolongement. Il existe un $K$ fini universel tel que, pour tout espace de Hilbert réel $H$, toute partie $S\subseteq H$ et toute application lipschitzienne $f:S\to\ell_1$ réel, il existe $F:H\to\ell_1$ coïncidant avec $f$ sur $S$ et vérifiant $\operatorname{Lip}(F)\le K\operatorname{Lip}(f)$. Le corollaire invoque le théorème de prolongement de Mendel–Naor et laisse $K$ sans valeur numérique. [M1, p. 8, corollaire 6.1, p. 9, corollaire 6.2]

Le déplacement et la variation entre voisins sont bornés ensemble par la variation initiale à un temps choisi uniformément parmi les premiers pas, avec la même constante pour toute taille de chaîne. [M1, p. 1, théorème 1.2]

## Ce qui a débloqué

- **Familles** — probabilités, décomposition
- **Sphère de départ** — analyse
- **Transformation** — Écrire les distances comme des désaccords aux seuils, puis lisser chaque coordonnée à partir de trois trajectoires.
- **Sphère d’accueil** — probabilités
- **Outil** — Prendre l’espérance de la médiane des trois observations terminales dans chaque coordonnée. — ancrage : « On prend la médiane coordonnée par coordonnée des trois vecteurs terminaux, puis son espérance pour obtenir $y_i$. »
- **Hypothèse qui rend l’outil applicable** — La loi des états est stationnaire, y compris si certains états sont de masse nulle. — ancrage : « La preuve utilise seulement la stationnarité $\pi A=\pi$ et autorise des états de masse nulle. »
- **Forme d’obstacle levé** — La même constante contrôle le lissage indépendamment de la taille, des données et de l’horizon. — ancrage : « L’inégalité proposée utilise la constante 3024, commune aux chaînes finies, aux vecteurs initiaux et aux horizons entiers positifs. »
- **Ce que l’outil ne donne pas** — Les vecteurs obtenus appartiennent à l’espace ambiant. Leur moyenne peut être fractionnaire.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le témoin du laboratoire

CYC-0044 demande si la relation $a\lor b\lor c$ sur trois états partagés admet une représentation exacte par clauses d’au plus deux littéraux, quitte à ajouter des variables privées puis à les oublier. Les trois mots $100,010,001$ sont admis. Chaque paire de coordonnées autorise ses quatre réglages, pourtant le mot $000$ est exclu. Le cycle démontre que la majorité de trois solutions d’une formule binaire est encore une solution. En effet, si la majorité falsifiait les deux littéraux d’une clause, chacun serait faux sur au moins deux des trois solutions. Ces deux ensembles d’indices se rencontrent, ce qui donnerait une solution qui falsifie la clause. En prenant aussi la majorité des témoins privés, la propriété passe à la projection. [Démonstration de CYC-0044](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0044.md) · [Bilan et portée de l’obstruction](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0044.md)

## Transfert et calcul

**Inférence.** Sur des bits, la médiane de M1 est exactement l’opération de majorité utilisée par les agents. Appliquée aux trois mots admis, elle vaut $000$. Ce calcul fournit le certificat de non-représentabilité dès qu’on lui adjoint la fermeture des projections binaires prouvée au laboratoire. C’est la médiane avant la prise d’espérance qui produit le mot falsifiant.

On peut aussi essayer le lissage complet de M1 sur ces mêmes données. Prenons les trois mots dans l’ordre ci-dessus, $t=1$ et une matrice dont chaque ligne est uniforme sur les trois indices. En partant de $100$, la marche s’arrête aussitôt avec probabilité $1/2$ et, après au moins un pas, son extrémité est uniforme. La loi terminale est donc $(2/3,1/6,1/6)$. Sur les 27 triplets ordonnés, la médiane vaut $000$ exactement lorsque les trois tirages sont distincts, avec probabilité $6(2/3)(1/6)^2=1/9$. Le point moyen vaut $(20/27,2/27,2/27)$. Cette sortie fractionnaire explique pourquoi la garantie de lissage ne livre pas une affectation booléenne. Le certificat réemploie uniquement l’opération discrète et n’améliore ni l’algorithme de recollement ni sa complexité.

**Verdict.** La médiane du manuscrit reproduit le témoin exact de CYC-0044 contre l’encodage binaire d’une clause ternaire. Le théorème de prolongement ne donne aucune conclusion supplémentaire sur SAT ou sur P contre NP.

**Contrôles réalisés.** Lecture des neuf pages du texte paginé, vérification visuelle à 200 ppp des pages PDF 1, 8 et 9 pour l’inégalité, la médiane et les deux corollaires. La contre-lecture a distingué la médiane tirée de son espérance et la constante de cotype du facteur de prolongement. Le calcul rationnel des 27 triplets retrouve les quatre masses $20/27,2/27,2/27,1/9$, de somme 1, et $108\times28=(12\sqrt{21})^2=3024$. La preuve locale de fermeture a été relue dans la pièce citée. L’index Lean fourni ne répertorie pas ce manuscrit. Ces contrôles relèvent d’une seule lecture, sans compilation Lean ni audit indépendant de la preuve.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Metric-Markov-Cotype-Two-of-l1-October-5-2026/l1-markov-cotype.pdf) et les passages où le manuscrit emploie chaque travail.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Keith Ball, *Markov chains, Riesz transforms and Lipschitz maps* | 1992 | [M1, réf. 1, p. 8–9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Metric-Markov-Cotype-Two-of-l1-October-5-2026/l1-markov-cotype.pdf#page=8) · Fournit le théorème de prolongement d’origine et le type deux de la source hilbertienne dans le corollaire 6.2. | à verser |
| Qingjin Cheng, Yue Wang, Bo Xiang, [*Sharp metric cotype inequalities for L1 via nonlinear cut smoothing*](<https://arxiv.org/abs/2609.08749>) | 2026 | [M1, réf. 2, p. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Metric-Markov-Cotype-Two-of-l1-October-5-2026/l1-markov-cotype.pdf#page=2) · Antécédent du lissage des coupures par le même polynôme cubique. M1 ajoute l’estimation de martingale propre à la marche. | à verser |
| Michel Marie Deza et Monique Laurent, *Geometry of cuts and metrics* (ISBN 9783642042959) | 1997 | [M1, réf. 3, p. 2–3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Metric-Markov-Cotype-Two-of-l1-October-5-2026/l1-markov-cotype.pdf#page=2) · Fournit la représentation des distances par les coupures associées aux seuils des coordonnées. | à verser |
| Manor Mendel et Assaf Naor, *Spectral calculus and Lipschitz extension for barycentric metric spaces* | 2013 | [M1, réf. 4, p. 5, 8–9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Metric-Markov-Cotype-Two-of-l1-October-5-2026/l1-markov-cotype.pdf#page=5) · Fournit la comparaison par résolvante et le théorème de prolongement appliqué après la preuve du cotype. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-332/README.md`](../../../fiches/openai-math-332/README.md)
