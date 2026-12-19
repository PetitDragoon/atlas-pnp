---
aliases:
  - "Famille 277 · Dépasser le taux de victoire d’un jeu répété"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-277/README.md"
---

# Famille 277 · Dépasser le taux de victoire d’un jeu répété

Statut — Appui local au diagnostic des recouvrements de CYC-0032  
Relevé — 2026-11-28  
Mots-clés — jeux intriqués, répétition parallèle, seuil, conditionnement, moments, intersections de clauses, probabilités, conditionnement, victoires corrélées  
Concepts — borne, comptage, verification, transfert
Repasse — 2026-11-29, Claude (agent de repasse 2) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**Deux joueurs qui partagent un état quantique et jouent beaucoup de parties en parallèle peuvent-ils gagner une proportion de parties nettement supérieure à leur meilleure chance sur une partie isolée ?** Seulement avec une probabilité exponentiellement petite en le nombre de parties. Le taux ne dépend ni de la dimension partagée ni des alphabets de questions, mais seulement de l’écart visé et du produit des tailles des alphabets de réponses. Les questions d’une même partie peuvent être corrélées et les joueurs peuvent corréler leurs réponses entre parties, mais les paires de questions sont tirées indépendamment d’une partie à l’autre.

**La borne de répétition exige-t-elle que les questions posées aux deux joueurs soient indépendantes ?** Non. Elles peuvent être corrélées dans une partie. Les k répétitions du jeu fini sont indépendantes, et dépasser d’une fraction δ sa valeur intriquée a une probabilité exponentiellement petite.

**Peut-on appliquer la décroissance exponentielle aux huit règles du cycle 32 ?** Toutes les règles sont évaluées sur le même réglage, donc la répétition indépendante manque. L’identité de moments reste utilisable pour mesurer l’information supplémentaire du recouvrement triple.

## En mots simples

Deux joueurs répondent sans communiquer à des questions tirées au hasard, en partageant une ressource commune. Sur une partie, leur meilleure chance de gagner est connue ; sur beaucoup de parties jouées à la fois, ils pourraient corréler leurs réponses pour faire mieux en proportion. Il faut montrer qu’un tel excès devient très improbable, alors que les victoires d’une partie à l’autre ne sont pas indépendantes. La preuve tire au hasard quelques parties et conditionne sur leur succès, ce qui privilégie les issues à beaucoup de victoires, puis s’appuie sur une estimation de conditionnement. L’excès a alors une probabilité qui décroît exponentiellement avec le nombre de parties.

## Ce qui a débloqué

- **Familles** — probabilités
- **Sphère de départ** — complexité et algorithmes (jeux intriqués à deux joueurs, répétition parallèle)
- **Transformation** — tirer $\ell$ indices uniformément avec remise et conditionner sur la réussite des tests tirés, dont la probabilité vaut $(W/k)^\ell$ et privilégie les réalisations à grand $W$ [M1, p. 6, lemme 2.2].
- **Sphère d’accueil** — probabilités (conditionnement, tirages avec remise)
- **Outil** — l’identité du lemme 2.2 et l’estimation de conditionnement de Song importée dans la proposition 2.4 [M1, p. 8, proposition 2.4]. — ancrage : « La preuve utilise une estimation de conditionnement de Song, importée dans la proposition 2.4. »
- **Hypothèse qui rend l’outil applicable** — jeu à un tour, alphabets finis non vides, valeur $v<1$ ; paires de questions indépendantes d’une partie à l’autre ; stratégies conjointes de dimension finie ; $0<\delta<1-v$ ; pour le lemme, une queue supérieure de probabilité positive. — ancrage : « Les k répétitions du jeu fini sont indépendantes, et dépasser d’une fraction δ sa valeur intriquée a une probabilité exponentiellement petite. »
- **Forme d’obstacle levé** — il fallait montrer qu’un excès de victoires est exponentiellement rare, alors que les victoires des différentes parties peuvent être corrélées ; conditionner sur la réussite d’un petit échantillon tiré au hasard ramène l’analyse vers les issues à beaucoup de victoires. — ancrage : « Il faut montrer qu’un tel excès devient très improbable, alors que les victoires d’une partie à l’autre ne sont pas indépendantes. La preuve tire au hasard quelques parties et conditionne sur leur succès, ce qui privilégie les issues à beaucoup de victoires, puis s’appuie sur une estimation de conditionnement. »
- **Ce que l’outil ne donne pas** — aucune borne quand les épreuves ne sont pas des copies indépendantes d’un même jeu, par exemple plusieurs clauses évaluées sur une même affectation.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Un arbitre pose une question à chacun de deux joueurs qui partagent un état quantique et répondent sans communiquer. Si leur meilleure probabilité de gagner une partie vaut $v$, peuvent-ils gagner nettement plus de $v$ des parties en recevant chacun toutes leurs questions à la fois ? Le manuscrit unique d’OpenAI, daté du 25 septembre 2026, montre que cette éventualité devient exponentiellement rare. Les paires de questions sont tirées indépendamment d’une partie à l’autre. Dans chaque paire, elles peuvent être corrélées. Les joueurs peuvent aussi corréler leurs réponses entre parties. [M1, p. 2, §1.1 et théorème 1.1] [Manuscrit à la révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Threshold-parallel-repetition-for-finite-dimensional-entangled-games-September-25-2026/paper.pdf)

Le jeu comporte un tour, des alphabets de questions et de réponses finis non vides et une règle d’acceptation booléenne. Sa valeur $v=\omega^*(G)<1$ est le supremum sur toutes les stratégies de dimension finie, même si aucune ne l’atteint. Écrivons $d=|A||B|$ pour le produit des tailles des alphabets de réponses et $W_k$ pour le nombre de victoires. Il existe une constante universelle $\kappa_0>0$ telle que, pour tout entier $k\ge1$, tout $0<\delta<1-v$ et toute stratégie conjointe de dimension finie,

$$
\Pr\!\left[W_k\ge\lceil(v+\delta)k\rceil\right]
\le \exp\!\left(-\frac{\kappa_0\delta^5 k}{1+\log d}\right).
$$

Le logarithme est naturel. La taille mesurée ici est le nombre $k$ de répétitions du jeu donné. La dimension partagée et la taille des alphabets de questions n’interviennent pas dans le taux. La preuve utilise une estimation de conditionnement de Song, importée dans la proposition 2.4. Pour une loi de questions fixée, le corollaire 5.2 donne aussi un exposant cubique en $\delta$, avec un coefficient qui dépend des masses et des composantes connexes du support. Ces estimations servent à amplifier un écart de réussite déjà établi entre deux cas d’un vérificateur à deux joueurs. [M1, p. 2, théorème 1.1, p. 8, proposition 2.4, p. 16, équation (25), p. 19, corollaires 5.2 et 6.1]

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les renvois des § 2–6 pour la borne uniforme, la borne à loi de questions fixée et l’amplification. [M1, p. 21–22](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Threshold-parallel-repetition-for-finite-dimensional-entangled-games-September-25-2026/paper.pdf#page=21).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Mohammad Bavarian, Thomas Vidick et Henry Yuen, *Hardness amplification for entangled games via anchoring* | 2017 | M1 [1], p. 4–5. Le passage du conditionnement sur des coordonnées testées à une borne de seuil a un précédent au § 5.4 pour les jeux ancrés. M1 conserve la loi de questions du jeu initial. | à verser |
| Irit Dinur, Prahladh Harsha, Rakesh Venkat et Henry Yuen, *Multiplayer parallel repetition for expander games* | 2017 | M1 [6], p. 16. Le graphe de connexion motive le découpage du support des questions en composantes. La construction du vecteur quantique commun et sa borne sont propres à M1. | à verser |
| Wassily Hoeffding, *Probability inequalities for sums of bounded random variables* | 1963 | M1 [8], p. 19. Pour les copies indépendantes de la stratégie de complétude, le théorème 2 borne la probabilité d’obtenir trop peu de victoires. | à verser |
| OpenAI, *Ten advances in mathematics and theoretical computer science* | 2026 | M1 [13], p. 9–11. Du chapitre 6 viennent la purification par résolvante, le transport des mesures de réponse et l’argument de révélation pondérée que M1 adapte à un ordre fixé. | à verser |
| Dénes Petz, *Bregman divergence as relative operator entropy* | 2007 | M1 [14], p. 9. L’écart d’entropie pour des opérateurs définis positifs s’écrit comme moyenne des divergences de cet article. Le lemme 3.1 utilise une purification commune pour le contrôler. | à verser |
| Anup Rao, *Parallel repetition in projection games and a concentration bound* | 2011 | M1 [15], p. 3–5. Le § 8 fournit le précédent classique du passage d’un contrôle après conditionnement à la concentration au-dessus de la valeur du jeu. | à verser |
| Zhao Song, *Parallel repetition for entangled games with gap exponent three* | 2026 | M1 [17], p. 8. La proposition 2.4 importe le lemme 4.4 de Song. Son erreur de conditionnement en puissance un quart donne la puissance cinq dans la borne de seuil uniforme. | à verser |
| Henry Yuen, *A parallel repetition theorem for all entangled games* | 2016 | M1 [18], p. 3 et 5. Le tirage des coordonnées testées avec remise reprend le mode de sélection de la proposition 9 de la version longue. | à verser |

## Une identité de la preuve s’applique aux huit règles du cercle

**Fait du manuscrit.** Prenons $k$ indicateurs binaires de loi conjointe quelconque, et appelons $W$ le nombre de ceux qui valent 1. Tirons $\ell$ indices indépendamment, uniformément et avec remise, indépendamment des indicateurs. Une fois leurs valeurs fixées, la probabilité de ne tirer que des 1 vaut exactement $(W/k)^\ell$. La moyenne de cette quantité est donc la probabilité d’une intersection portant sur les indices tirés. Le lemme exploite cette identité pour sélectionner un ensemble de tests dont la réussite privilégie les réalisations à grand $W$, sous l’hypothèse que la queue supérieure a une probabilité positive. Seule l’identité de sa preuve est nécessaire ici. [M1, p. 6, lemme 2.2 et preuve]

**Fait du laboratoire.** CYC-0032 fournit deux instances, U et S. Les six lampes ont 20 réglages compatibles avec les contraintes du cercle avant d’ajouter huit règles. Les huit comptes individuels de violations et les 28 comptes par paire coïncident. Seules les règles 6, 7 et 8 peuvent être violées ensemble par un même réglage. Ce trio élimine conjointement un réglage dans U et aucun dans S. Au total, zéro réglage survit dans U et un dans S. [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Témoins et calcul du cycle]] · [Rapport CYC-0032](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md)

**Transfert vérifié.** Choisissons uniformément l’un des 20 réglages et posons $I_i=1$ s’il viole la règle $i$. L’identité de M1 s’applique avec $k=8$, même si plusieurs règles portent sur les mêmes lampes. Le tableau donne la probabilité exacte que toutes les règles tirées soient violées par le réglage choisi.

| Nombre de tirages avec remise | U | S |
|---|---:|---:|
| 1 | 29/160 | 29/160 |
| 2 | 49/1 280 | 49/1 280 |
| 3 | 95/10 240 | 89/10 240 |

Les six issues ordonnées qui créent l’écart sont les six permutations du trio $(6,7,8)$, chacune associée au réglage $\mathtt{001101}$. Les tirages à indice répété ne voient que des comptes individuels ou par paires, déjà identiques. Cela explique exactement à quel ordre la statistique des tirages sépare les deux instances. Pour décider sur ces témoins, le graphe du cycle désigne déjà le trio et un seul comptage ciblé suffit. La lecture n’établit aucun gain de coût. [Banc du laboratoire et clauses des deux témoins](../../../laboratoire/07_EXPERIMENTS/CYC-0032/essai.py)

## Verdict et contrôles

**Verdict.** L’identité du lemme 2.2 fournit une vérification exacte de l’information supplémentaire portée par le trio de CYC-0032. Le théorème de répétition traite des copies indépendantes d’un même jeu. Les huit règles évaluées sur un seul réglage du cercle ne remplissent pas cette hypothèse. Le calcul ne donne donc aucune borne exponentielle pour ces clauses, ni de nouvelle procédure de décision pour SAT.

Lecture du texte paginé de M1 (22 pages, bibliographie p. 21–22) et contrôle sur les images à 200 ppp des pages PDF 2, 6 et 19. La contre-lecture a porté sur le plafond entier, l’ordre des quantificateurs et la distinction entre indépendance des questions et dépendance des victoires. Pour le tableau, une énumération des 64 mots binaires a retrouvé les 20 mots légaux. Les comptes des trois lignes ont été recalculés de deux façons, en parcourant les suites d’indices et en sommant les puissances de $W$. L’index officiel fourni référence la déclaration Lean `OAI.ThresholdParallelRepetition.threshold_parallel_repetition` dans `OAI/Probability/EntangledGames/Main.lean`. Seule cette inscription a été contrôlée. La preuve Lean, sa compilation et l’estimation externe de Song n’ont pas été reproduites localement. La contre-lecture est celle du rédacteur unique. Un audit indépendant reste à faire.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-277/README.md`](../../../fiches/openai-math-277/README.md)
