---
aliases:
  - "Famille 125 · Combien de centres ouvrir, et quelles moyennes conserver ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-125/README.md"
---

# Famille 125 · Combien de centres ouvrir, et quelles moyennes conserver ?

Statut — Fiche de lecture. Appui ciblé au certificat du cycle 32.  
Relevé — 2026-11-28  
Mots-clés — k-médiane métrique, approximation, réduction du support, moments, cercle de lampes  
Concepts — borne, compression, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 27)

## Questions et réponses

**Comment limiter la distance totale parcourue par les clients sans ouvrir plus de centres que permis ?** On peut partir de choix fractionnaires, les arrondir en conservant certaines moyennes, puis éliminer les ouvertures en trop. Pour une métrique rationnelle où la liste des sites candidats est donnée, le second manuscrit garantit ainsi un coût au plus égal à $(1+2/e+\varepsilon)\mathrm{OPT}_k$ pour toute précision $\varepsilon>0$ fixée.

**Quel objectif minimise la k-médiane métrique lorsque clients et sites sont donnés séparément ?** On ouvre au plus k sites et on somme pour chaque client la distance au site ouvert le plus proche.

**Les moments individuels et par paires des règles du cercle déterminent-ils son verdict ?** Les deux formules de six lampes ont les mêmes comptes de ces ordres et des verdicts différents. Préserver ces moyennes lors d’une réduction du support laisse possible un écart d’ordre supérieur.

## En mots simples

Chaque client rejoint le centre ouvert le plus proche. Ouvrir quelques centres de plus peut raccourcir les trajets, mais viole le budget. On cherche d’abord des choix partiels qui donnent de petites distances en moyenne. Le calcul conserve les moyennes dont il a besoin en transformant ces choix et retire les ouvertures excédentaires. Il borne ainsi la distance totale d’une solution qui respecte le budget.

## Ce qui a débloqué

- **Familles** — optimisation, approximation
- **Sphère de départ** — optimisation
- **Transformation** — Dans M1, partir des sites proposés et exploiter l’existence de représentants distincts pour la plupart des groupes, sans connaître ces représentants. L’analyse du prix d’ouverture complète cette récupération. Dans M2, arrondir les ouvertures en préservant les moyennes qui contrôlent les raccordements.
- **Sphère d’accueil** — optimisation
- **Outil** — L’arrondi et la réduction du surplus convertissent une solution fractionnaire en choix déterministe de sites. — ancrage : « Il arrondit une solution fractionnaire, conserve certaines moyennes pour rendre les choix déterministes, puis élimine un surplus constant de sites par la réduction de Li et Svensson. »
- **Hypothèse qui rend l’outil applicable** — Le problème porte sur une métrique rationnelle finie, avec des sites candidats et un quota admissible. — ancrage : « Pour chaque $\varepsilon>0$ fixé, un algorithme déterministe, polynomial en la longueur binaire de l’entrée rationnelle, renvoie au plus $k$ sites de coût total au plus $(1+2/e+\varepsilon)\mathrm{OPT}_k$, pour tout $1\le k\le |F|$, où $F$ est la liste des sites. »
- **Forme d’obstacle levé** — Il fallait supprimer le surplus de centres tout en gardant la garantie sur la distance totale. — ancrage : « Il arrondit une solution fractionnaire, conserve certaines moyennes pour rendre les choix déterministes, puis élimine un surplus constant de sites par la réduction de Li et Svensson. »
- **Ce que l’outil ne donne pas** — La famille établit l’infimum des facteurs sous l’hypothèse de difficulté énoncée. L’algorithme admet une perte arbitrairement petite au-dessus du seuil.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Les deux manuscrits

Une collectivité doit ouvrir au plus $k$ centres parmi une liste de sites possibles. Chaque client rejoint le centre ouvert le plus proche. L’objectif est de minimiser la **somme** des distances. Les clients et les sites sont spécifiés séparément. On note $N$ leur nombre total et $\mathrm{OPT}_k$ le coût minimal. Les deux prépublications d’OpenAI sont datées du 24 septembre 2026. Révision lue — `3344da59991ed94f9ba711217b29c1d760badfa6`.

**M1. Retrouver une bonne solution à partir de sites déjà choisis.** On fournit un ensemble de $h\ge1$ sites. Supposons qu’il existe une solution de comparaison de même taille, de coût $P>0$. Les clients sont affectés à leur site de comparaison le plus proche, avec un ordre fixé pour les égalités. Sauf pour au plus $L_0\log N$ groupes, chacun a un représentant distinct dans l’ensemble fourni. Envoyer les clients de ces bons groupes à leurs représentants coûte en tout au plus leur coût initial augmenté de $\mu P$. Pour $\varepsilon>0$, $L_0>0$ fixés et $\mu$ rationnel fixé avec $0<\mu\le\min(1/4,\varepsilon/12)$, l’algorithme ouvre toujours au plus $h$ sites. Son coût est au plus $(1+2/e+\varepsilon)P$ avec probabilité au moins $1-\zeta$, pour tout $0<\zeta<1$. Il ignore la solution de comparaison et ses représentants. Le temps est polynomial en $N$ et en $\log(1/\zeta)$ sous l’hypothèse précise du théorème : indices des clients et des sites disjoints, distances entières strictement positives entre indices distincts, diamètre borné par un polynôme fixé en $N$. La dépendance simplement exponentielle en nombre d’exceptions rend le régime logarithmique accessible. [M1, p. 2, théorème 1.1, et p. 33, preuve](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Single-Exponential-Recovery-and-Bounded-Price-Strictness-for-Metric-k-Median-September-24-2026/paper.pdf#page=2)

M1 combine cette récupération avec une seconde méthode. Dans une même exécution, on garde fixes le prix d’ouverture et les longueurs des copies de sites. Sous les conditions de prix du lemme 8.1, les budgets des clients permettent alors de réduire strictement le coefficient 2 du coût de raccordement tout en conservant le paiement d’ouverture entier. Pour toute métrique rationnelle finie du modèle général, il existe une constante absolue $\sigma>0$ telle que, pour chaque $a>0$ fixé, un algorithme aléatoire polynomial en la taille binaire ouvre toujours au plus $k$ sites. Il atteint un coût au plus $(2-\sigma)\mathrm{OPT}_k$ avec probabilité au moins $1-(N+2)^{-a}$ et respecte la même borne en espérance. C’est la garantie générale de M1. [M1, p. 3–4, théorème 1.2, et p. 43, lemme 8.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Single-Exponential-Recovery-and-Bounded-Price-Strictness-for-Metric-k-Median-September-24-2026/paper.pdf#page=3)

**M2. Le seuil d’approximation.** Pour chaque $\varepsilon>0$ fixé, un algorithme déterministe, polynomial en la longueur binaire de l’entrée rationnelle, renvoie au plus $k$ sites de coût total au plus $(1+2/e+\varepsilon)\mathrm{OPT}_k$, pour tout $1\le k\le |F|$, où $F$ est la liste des sites. Il arrondit une solution fractionnaire, conserve certaines moyennes pour rendre les choix déterministes, puis élimine un surplus constant de sites par la réduction de Li et Svensson. Pour la borne opposée, le manuscrit reprend un écart de difficulté connu pour la couverture par $k$ ensembles. Si un choix couvre $c$ des $m$ éléments, la métrique d’incidence donne le coût exact $3m-2c$. Sous $P\ne NP$, l’infimum des facteurs déterministes polynomiaux vaut donc $1+2/e$ dans ce modèle. L’atteinte de la valeur exacte reste ouverte dans cet énoncé. [M2, p. 1, théorème 1.1, p. 2, corollaire 1.2, et p. 35, fin de preuve](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Approximation-Threshold-for-Metric-k-Median-September-24-2026/main.pdf#page=1)

**Le lemme réutilisable.** Étant donnée une liste explicite d’états de poids rationnels positifs ou nuls et de somme un, on fixe $d$ statistiques rationnelles de chaque état. Le lemme 6.1 de M2 conserve exactement les $d$ moyennes en redistribuant les poids sur au plus $d+1$ états de la liste. Une dépendance affine entre les vecteurs de statistiques fournit une direction dans laquelle déplacer les poids jusqu’à en annuler un, en conservant leur somme et leur positivité au sens large. Le calcul est polynomial en la longueur binaire de **la liste fournie** et de ses vecteurs. Le manuscrit attribue le principe à l’argument classique de Carathéodory et précise quelles statistiques son arrondi doit conserver. [M2, p. 28–29, lemme 6.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Approximation-Threshold-for-Metric-k-Median-September-24-2026/main.pdf#page=28)

## Ce que cela apporte au cercle de six lampes

**Fait du laboratoire.** Dans les deux formules U et S de CYC-0032, chacun des 20 mots permis par le cercle peut enfreindre certaines des huit clauses supplémentaires. Les huit comptes par clause et les 28 comptes par paire sont identiques dans les deux formules. Seules les clauses 6, 7 et 8 peuvent être enfreintes toutes les trois par un même mot. En U, cela se produit sur le mot `001101`. En S, leur intersection est vide. Les agents ont montré que U est insatisfaisable et que S a pour unique modèle `001001`. [Preuve locale, § 3–4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md) · [Rapport et portée du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md)

**Inférence de transfert.** Prenons pour état un mot du cercle et pour $r$ le nombre de clauses qu’il enfreint. Ici $0\le r\le3$. Pour conserver le nombre de modèles, il suffit de conserver les moyennes de $r$, de $\binom r2$ et de $\binom r3$ sous la loi uniforme des mots. En effet, l’indicatrice d’un modèle vaut $1-r+\binom r2-\binom r3$ pour ces quatre valeurs de $r$. Le lemme de M2 donne donc une liste pondérée d’au plus quatre mots préservant ce calcul. Sur les deux listes explicites, le regroupement des mots de même $r$ donne déjà trois représentants par formule.

| Nombre de clauses enfreintes $r$ | U · représentant et poids sur 20 | S · représentant et poids sur 20 |
|---|---|---|
| 0 | aucun | `001001` × 1 |
| 1 | `001001` × 12 | `001011` × 9 |
| 2 | `010010` × 7 | `001101` × 10 |
| 3 | `001101` × 1 | aucun |

En passant de S à U, la variation des quatre effectifs est $(-1,3,-3,1)$. Sa somme est nulle, tout comme ses produits scalaires avec les vecteurs de valeurs de $r$ et de $\binom r2$. Son produit avec le vecteur de $\binom r3$ vaut un. On retrouve ainsi concrètement la direction qu’ignorent les deux premières statistiques. Dans chaque formule, les deux premières sommes valent 29 et 10. La dernière vaut 1 dans U et 0 dans S, d’où $20-29+10-1=0$ et $20-29+10-0=1$. Les trois représentants conservent ces **sommes agrégées**. L’égalité des 36 observations étiquetées a été vérifiée sur les listes complètes.

**Limite et verdict.** M2 fournit un appui exact à une étape déjà close de CYC-0032. Il permet de condenser les données servant au certificat du cercle et de préciser quelle mesure conserver. Pour contrôler un résumé proposé à partir des seules clauses, il faut encore justifier ses poids ou recalculer ses trois sommes. Le laboratoire calcule les intersections depuis les clauses sans énumérer les états. Construire d’abord la liste de tous les mots peut coûter exponentiellement cher. Avec les huit clauses pour sites et les vingt mots pour clients, l’ouverture de tous les sites donne les coûts exacts 20 et 22 d’après la formule de couverture de M2. Leur rapport $22/20=1{,}1$ est inférieur à $1+2/e$, si bien que la seule garantie multiplicative ne sépare pas ces deux coûts. Les promesses d’ancrage de M1 n’interviennent pas dans le certificat du cercle. Cette comparaison porte sur le témoin déjà audité de CYC-0032.

## Contrôles et portée de lecture

Lecture ciblée des deux textes paginés (53 et 46 pages). Les hypothèses d’ancrage et les formules de probabilité, de prix, de seuil et d’élimination affine ont été relues sur des extraits des pages PDF rendus à 200 ppp (M1, p. 2–4 et 43 ; M2, p. 1–2 et 28–29). À partir des huit règles de chaque formule, une énumération des 64 mots binaires a retrouvé les 20 mots licites, les 36 comptes et les effectifs du tableau. La contre-lecture a porté sur la taille de la liste d’entrée, sur le passage des moments à une décision exacte et sur la différence entre infimum et facteur atteint. L’index Lean fourni associe à la récupération la déclaration `OAI.MetricKMedianRecovery.global_application`. Il s’agit d’un repérage dans l’index. Aucune compilation locale ni attestation de compilation tierce n’a été vérifiée. Un seul lecteur a effectué ces contrôles ciblés, sans audit indépendant des deux démonstrations.

## Travaux antérieurs employés

Liste établie d’après les notices bibliographiques et leurs renvois dans le texte de [M1, bibliographie p. PDF 51–53](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Single-Exponential-Recovery-and-Bounded-Price-Strictness-for-Metric-k-Median-September-24-2026/paper.pdf#page=51) et [M2, bibliographie p. PDF 44–46](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Approximation-Threshold-for-Metric-k-Median-September-24-2026/main.pdf#page=44).

La [liste complète des 22 travaux](../../../laboratoire/02_LITERATURE/mediane-metrique-travaux-anterieurs.md) détaille aussi les autres étapes de la preuve.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Gruia Călinescu, Chandra Chekuri, Martin Pál et Jan Vondrák, *Maximizing a monotone submodular function subject to a matroid constraint* | 2011 | L’optimisation continue sous contrainte de partition et son arrondi fournissent la maximisation finie des économies (M1, §5.1). | à verser |
| Vincent Cohen-Addad, Fabrizio Grandoni, Euiwoong Lee, Chris Schwiegelshohn et Ola Svensson, *[A (2+ε)-approximation algorithm for metric k-median](https://arxiv.org/abs/2503.10972v2)* | 2026 | La fusion des séquences valides et l’analyse duale constituent l’entrée externe du théorème 7.1. La récupération reprend aussi représentants et boules (M1, §§3–7). | à verser |
| Vincent Cohen-Addad, Anupam Gupta, Amit Kumar, Euiwoong Lee et Jason Li, *Tight FPT approximations for k-median and k-means* | 2019 | Les boules proposées et les économies sous-modulaires donnent le schéma de complétion des centres manquants (M1, §5). | à verser |
| Uriel Feige, *[A threshold of ln n for approximating set cover](https://doi.org/10.1145/285055.285059)* | 1998 | L’écart de couverture à complétude parfaite fournit le seuil inférieur conditionnel (M2, §1, théorème 5.3 cité). | à verser |
| Jarosław Byrka, Yuhao Guo, Yang Hu, Shi Li, Chengzhang Wan et Zaixuan Wang, *[k-clustering via iterative randomized rounding](https://arxiv.org/abs/2604.06046v1)* | 2026 | L’ouverture par lots et l’effacement des voisins structurent les mises à jour de l’arrondi (M2, §§3 et 5). | à verser |
| Christian Bayer et Josef Teichmann, *[The proof of Tchakaloff’s theorem](https://arxiv.org/abs/math/0502473v2)* | 2006 | La réduction de support à moments fixés fournit le principe de l’élimination affine exacte (M2, lemme 6.1). | à verser |
| Shi Li et Ola Svensson, *[Approximating k-median via pseudo-approximation](https://tcs.nju.edu.cn/shili/papers/KM-SIMPCOMP2016.pdf)* | 2016 | La réduction à partir d’un surplus constant de sites supprime les dernières ouvertures excédentaires (M2, théorème 2.2 et p. 35). | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-125/README.md`](../../../fiches/openai-math-125/README.md)
