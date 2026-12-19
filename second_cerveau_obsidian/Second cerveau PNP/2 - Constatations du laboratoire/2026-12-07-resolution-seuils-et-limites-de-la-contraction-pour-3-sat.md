---
aliases:
  - "Résolution · À partir de quelle taille la contraction récursive bat-elle les algorithmes connus pour 3-SAT, et pourquoi si tard ?"
origine: "laboratoire"
releve: "2026-12-07"
source: "fiches/2026-12-07-resolution-seuils-et-limites-de-la-contraction-pour-3-sat.md"
---

# Résolution · À partir de quelle taille la contraction récursive bat-elle les algorithmes connus pour 3-SAT, et pourquoi si tard ?

Statut — Résultat annoncé. Prépublication de Majdoddin 2026 (arXiv:2610.41622v1, 30 octobre 2026, 56 pages), non relue par des pairs ; les valeurs numériques viennent de scripts de l'auteur, non exécutés ici. Lue en entier le 7 décembre 2026 par un agent Claude Opus : texte extrait de bout en bout, 46 pages relues sur l'image (liste dans « Sources »).  
Relevé — 2026-12-07  
Mots-clés — 3-SAT, #3-SAT, Max-3-SAT, point de croisement, seuil explicite, somme sur une clique, réseau de tenseurs du graphe complet, arbre de contraction, rang de bord, plancher d'aplatissement, fonctionnelles quantiques, Signed Network Sums, réécrire et fusionner, exposant par bit d'arête, sparsification, invariants, combinatoire, décroissance polylogarithmique, porte ouverte  
Concepts — transfert, contraction_tensorielle, comptage, borne, asymptotique, modele, barriere

## Questions et réponses

**Pourquoi un comptage de solutions en temps sous-exponentiel ne bat-il les méthodes connues qu'à des tailles qu'on ne pourra jamais écrire, et peut-on montrer que ce retard ne tient pas aux constantes ?** Le gain par étage décroît trop lentement avec le nombre de nœuds : si l'exposant par bit ne baisse que comme une puissance du logarithme du nombre de nœuds, la taille seuil est exponentielle en une puissance de l'inverse de la barre à battre. On le prouve pour une classe qui contient toutes les constructions connues, en minorant leur exposant par des invariants de tenseurs.

**Que calcule et que prouve Majdoddin 2026 sur l'algorithme d'Anthropic ?** À densité un, le seuil de #3-SAT descend de 2^33858 à environ 2^417 clauses par des changements prouvés ; pour 3-SAT général, de 2^{2,2·10^12} à une estimation de 2^{8,6·10^9} variables. Tout algorithme en grille de la classe « réécrire et fusionner » a un exposant au moins 1/log₂ K par bit d'arête, d'où aucun gain pour 3-SAT général sous environ 2^6000 ; avec deux fusions équilibrées homogènes, au moins (log₂ K)^{−3}. À quatre nœuds, le modèle passe sous le plancher N⁴ des méthodes de rang un et des arbres, si ω = 2 ou sur la courbe des prépublications.

**Quelle porte reste ouverte, et que ne bornent pas les outils ?** Les configurations qui touchent trois groupes ou plus d'une fusion, nécessaires à un seuil utilisable selon l'auteur, mais pas suffisantes. Rangs, aplatissements et fonctionnelles quantiques bornent les pièces, pas leur combinaison au-delà de paires de groupes : pour le modèle entier, aucune barrière n'est connue.

## En mots simples

Un algorithme compte les solutions d'une formule en ramenant le calcul à une grande somme de produits sur un réseau très connecté, qu'il découpe et regroupe étage après étage. Chaque étage gagne un peu, mais il faut des réseaux immenses pour que ce gain dépasse celui des meilleures méthodes classiques. Il fallait expliquer pourquoi aucun réglage des constantes ne rapproche le seuil d'une taille utilisable, alors qu'on savait seulement calculer le seuil de la construction écrite. La réponse est un comptage : seules les liaisons à cheval sur quatre cases de deux découpages peuvent répartir leur coût entre les deux, et elles sont trop rares si les groupes sont petits. Une seule sortie reste, des morceaux qui touchent trois groupes à la fois, et personne ne sait en construire.

## Ce qui a débloqué

- **Familles** — invariants, combinatoire
- **Sphère de départ** — complexité et algorithmes (comptage exact de 3-SAT, seuils explicites)
- **Transformation** — Lire l'algorithme comme un modèle de calcul sur la somme de clique, contraction du réseau de tenseurs du graphe complet, et ramener le seuil à la vitesse de décroissance de l'exposant par bit d'arête en fonction du nombre de nœuds.
- **Sphère d'accueil** — algèbre (rang de tenseurs, aplatissements, fonctionnelles quantiques), combinatoire et graphes (arêtes dans les cellules de deux partitions)
- **Outil** — Fonctionnelles quantiques et comptage des configurations à quatre cellules — ancrage : « Les fonctionnelles quantiques de Christandl, Vrana et Zuiddam montrent qu'une configuration posée sur au plus trois des quatre cellules découpées par deux fusions ne peut pas échanger de coût entre elles »
- **Hypothèse qui rend l'outil applicable** — L'algorithme appartient à la classe définie par l'auteur — ancrage : « Une fusion n'est utilisable que si chaque configuration touche au plus deux de ses groupes, et construire une table coûte au moins son nombre d'entrées. »
- **Forme d'obstacle levé** — Expliquer un retard qui ne tient pas aux constantes — ancrage : « Il fallait expliquer pourquoi aucun réglage des constantes ne rapproche le seuil d'une taille utilisable, alors qu'on savait seulement calculer le seuil de la construction écrite. »
- **Ce que l'outil ne donne pas** — Rien sur les configurations qui touchent trois groupes d'une fusion ni sur le modèle entier ; rien au-dessus du plancher d'entrée à nombre de nœuds fixé ; l'exposant 3 de la classe générale n'est pas abaissé à 1.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Ce que dit l'article

### Point de croisement et seuils (section 3)

Le point de croisement est la taille à partir de laquelle une borne prouvée passe sous celle du meilleur algorithme connu. L'auteur calcule le seuil du terme principal, plus petite taille où ce terme passe sous la « barre », l'exposant du meilleur algorithme connu par unité de taille ; c'est une borne inférieure du vrai point de croisement (définition 3.1, p. 19). Barres : min{0,5283 m ; 0,711 n} à densité bornée (Peng 2025 ; Kutzkov 2026), 2^{0,4092 n} pour 3-SAT général (Liu 2018).

Seuils log₂ m* de #3-SAT à densité un (tableau 4, p. 20, tous prouvés) : 33858 pour l'article tel qu'écrit, 417 avec tous les changements ; à densité 4,26, de 552042 à 10766. 3-SAT général (tableau 5, p. 21) : 2,2·10^12 prouvé, 8,6·10^9 estimé, 5,0·10^8 sous deux conditions. Spectre de Max-3-SAT : de 68364 à 1016 à densité un (tableau 6, p. 29). Pour OpenAI 2026, voir plus bas. Colonnes, barres et leviers sont détaillés dans [l'annexe des tableaux](../../../laboratoire/02_LITERATURE/seuils-contraction-3sat-details.md).

### Le modèle à nombre de nœuds fixé (section 2)

La somme de clique porte une chaîne de λ bits sur chaque arête du graphe complet à K nœuds et une table arbitraire en chaque nœud ; sa valeur est la contraction du réseau de tenseurs du graphe complet de dimension de lien N = 2^λ. Le temps s'écrit 2^{eS}, avec S = C(K, 2)λ bits d'arête : e est l'exposant par bit d'arête (p. 7). Une méthode de rang un décompose le tenseur du graphe ; elle inclut les algorithmes par rang de bord ou rang asymptotique, dont le coût est au moins ce rang (définition 2.2). Une Signed Network Sum est une somme signée de réseaux tirés des tables, chacun contracté dans son propre ordre, de coût au moins le nombre d'entrées matérialisées (définition 2.3).

Planchers (proposition 2.4, p. 8) : e ≥ 2/K pour tout algorithme ; e ≥ ⌊K²/4⌋/C(K, 2), qui tend vers ½, pour toute méthode de rang un (plancher d'aplatissement) ; e ≥ c(K − c)/C(K, 2), c = ⌈K/3⌉, qui tend vers 4/9, pour tout arbre. À trois nœuds, le modèle se réduit au rang un, e ≥ ω/3 (théorème 2.5). À quatre nœuds, l'identité des huit carrés donne N^{23/6} si ω = 2, soit e(4) ≤ 23/36 contre 2/3 (théorème 2.7), et N^{3,9305} sur la courbe des prépublications Amanov 2026 et Uznański 2026 ; sur la courbe relue (Vassilevska Williams et coauteurs, 2023), rien sous N⁴ (corollaire 2.8). À six, neuf et seize nœuds, à ω = 2, les constructions à un niveau battent tout arbre ; à K = 6 sur la courbe actuelle, le meilleur arbre trouvé mais pas la borne de largeur (p. 14-15). En fonction de K, elles restent à une fraction à peu près constante sous l'arbre tandis que leur écart au plancher d'entrée grandit (tableau 3, p. 16).

### La récursion et ses leviers (section 3)

Un niveau place g² nœuds en grille, récrit chaque croisée en pièces, fusionne lignes ou colonnes, regroupe et recommence : K_{ℓ+1} = (s_ℓ K_ℓ)², e_{ℓ+1} = (ρ + 3ζ_ℓ) e_ℓ + 3/K_ℓ, avec ρ = 1/√2 (p. 18). Leviers prouvés : plus petite taille de groupe admissible (proposition 3.2), constante des pièces c = 30 (lemme 3.4), base par arbre e₀ = 0,2554 (lemme 3.7), total exact des bits d'arête, lemme de regroupement qui fait tomber l'exposant d'équilibrage q de 9 vers 2 (lemme 3.8), C₀ ≤ 810 (proposition 3.10). Aucun ne change l'échelle, car log K double à chaque niveau tandis que e ne baisse que du facteur ρ (p. 29) ; la récursion n'agit qu'au-delà de 2^56 clauses, pour tout problème (proposition 3.12). Avec des tables entières, elle calcule le spectre de Max-3-SAT en 2^{O(km/√log m)} (proposition 3.11) ; cela réfute l'hypothèse Sparse Max-3-SAT d'Alman 2020, ce qui suivait déjà de l'une ou l'autre réfutation par la réduction d'Impagliazzo 2001 (p. 28). Le facteur log log n de la borne générale est log Δ, la densité de la sparsification à l'exposant cible (proposition 3.15).

### Les limites (section 4)

**La dichotomie** (proposition 4.1, p. 34). Si e(K) ≥ C(log₂ K)^{−α′}, alors log₂ m* ≥ q(C/barre)^{1/α′} ; si e(K) ≤ CK^{−β}, alors log₂ m* ≤ (q/β) log₂(C/barre) + q. Pour 3-SAT général, la barre estimée vaut 3,2·10^{−4} par bit d'arête. L'élévation au carré de K à chaque niveau ne donne qu'une décroissance polylogarithmique.

**La classe** (définition 4.2, p. 35). Un niveau partitionne les arêtes en configurations, récrites bloc par bloc par des identités exactes en au plus 2^{o(m)} pièces ; chaque terme est évalué sous une fusion, et une pièce à cheval sur deux groupes coûte le log₂ de son rang à travers eux. Une fusion n'est utilisable que si chaque configuration touche au plus deux de ses groupes, et construire une table coûte au moins son nombre d'entrées. RM₂^bh : deux fusions au plus par niveau, équilibrées et homogènes. Le niveau d'Anthropic y est, sans payer plus que dans son propre article ; l'annexe D d'OpenAI n'y est pas (remarque 4.3). Sans équilibre, la borne tombe (remarque 4.4).

**Ce qui peut s'échanger** (p. 36-39). Toute identité a une pièce chère à travers une coupure donnée (proposition 4.6) ; partager le calcul entre termes ne descend pas sous la taille des tables (proposition 4.7) ; deux fusions donnent au mieux ρ ≥ ½ (proposition 4.8) ; peu d'arêtes sont dans des configurations à quatre cellules (proposition 4.9). Les fonctionnelles quantiques de Christandl, Vrana et Zuiddam montrent qu'une configuration posée sur au plus trois des quatre cellules découpées par deux fusions ne peut pas échanger de coût entre elles (lemme 4.11). Les aplatissements seuls n'y suffisent pas (exemple 4.10, un triangle).

**Décroissance** (p. 39-45). Théorème 4.12 : dans RM₂^bh, si les méthodes de base ont un exposant au moins (log₂ n)^{−3}, l'exposant est au moins (log₂ K)^{−3} sur les instances uniformes ; aucun temps 2^{n^{1−c′}}, mais le seuil n'est minoré que par 2^29 (corollaire 4.21). Théorème 4.13 : tout algorithme en grille a un exposant au moins 1/log₂ K, d'où log₂ m* ≥ q/barre ≈ 6,2·10³ pour 3-SAT général (corollaire 4.15), récursion telle qu'écrite comprise (corollaire 4.19).

**Taille et échappatoires** (p. 45-48). Les constructions restent à 3,7 % à 6,6 % de leur plancher de taille à K = 4, 6 et 9. Trois échappatoires échouent sur une coupure de rang plein : une configuration du plan affine à neuf points (ρ = 1, proposition 4.23), des tables fusionnées structurées (argumenté), d'autres profils dans la forme de l'annexe B (ρ ≥ 2/3, proposition 4.24).

**Ce qui reste ouvert** (section 4.8). Le cas général à quatre cellules, les niveaux non homogènes, trois fusions ou plus, et la porte ouverte : les configurations hyperarêtes. Elles devraient en plus être réalisables, constructibles près de leur taille et peu nombreuses par bloc. Aucune construction ne suggère une décroissance polynomiale.

### Les sept problèmes ouverts (section 5, p. 49-50)

1. **La fenêtre à quatre nœuds** : des pièces à quatre pattes de facteur ρ < 1/√2, construites près de leur taille ? Sous 2/3, il faut une autre forme que l'annexe B.
2. **Séparation à tout K** : battre tout arbre à tout K ≥ 4 sur la courbe actuelle, pas seulement à ω = 2.
3. **Le lemme à quatre cellules** : une telle configuration n'échange-t-elle que son contenu en rectangles ? Plus petit cas ouvert : K₄ moins une diagonale.
4. **Robustesse et fusions multiples** : niveaux équilibrés non homogènes (les niveaux 2 × b restent ouverts) et trois fusions ou plus.
5. **La porte ouverte** : une identité exacte à configurations touchant trois groupes ou plus, à pièces bon marché ? Seul problème qui pourrait donner un seuil utilisable dans le modèle.
6. **Une élimination de taille linéaire** : écarter les affectations très violantes avec O(n) bits d'arête, ce qui ôterait le facteur log log n.
7. **Regroupement du réseau des variables** : la condition des lignes G4 et G7.

### Outils de borne inférieure et ce qu'ils ne bornent pas

Rangs et aplatissements, fonctionnelles quantiques, inégalité de rang à quatre parties (Song 2021). D'après l'auteur, ils ne dépassent pas N³ à K = 4, une borne au-delà valant une borne superlinéaire pour un polynôme explicite de degré 4 (remarque 2.9) ; ils ne peuvent pas montrer qu'une élimination demande plus d'environ 2n bits (remarque 3.14) ; ils ne bornent pas la combinaison des pièces au-delà de paires de groupes (section 4.8).

### Ce que l'article dit, et ne dit pas, de la voie d'OpenAI

Il dit (p. 4 et 30) : la route principale, par interpolation rationnelle, est une recherche exhaustive sous 2^{1,09·10^10} variables (Szeider 2026) ; la route de l'annexe D a un seuil estimé log₂ s* ≈ 4,4·10^10 à densité un, 3,7·10^5 à 5,9·10^5 avec des améliorations non prouvées ; la voie polynomiale a « la meilleure forme », polynomiale en l'inverse de la barre, mais une constante 10² à 10⁴ fois trop grande. L'annexe D n'est pas dans la classe (remarque 4.3). Il ne dit rien des mesures partagées, du rang de la correction, de l'interpolation de Hermite, ni d'aucune borne inférieure pour cette voie.

## Comment la preuve marche

1. Poser la somme de clique et l'échelle des planchers (section 2.1, p. 7-9).
2. Rendre la récursion explicite et abaisser les seuils levier par levier (sections 3.4 à 3.7, p. 21-27).
3. Montrer que seul le type de décroissance de e(K) décide de l'ordre du seuil (proposition 4.1, p. 34).
4. Définir la plus petite classe qui contient les constructions connues, sans charger plus que l'article d'origine (p. 35-36).
5. Ramener tout échange entre deux fusions à un tenseur de multigraphe sur quatre cellules (p. 37-38).
6. Exclure les échanges sur trois cellules par une fonctionnelle quantique de poids (½, ½, 0) (lemme 4.11, p. 39).
7. Compter les arêtes à quatre cellules et conclure par récurrence forte sur K (théorèmes 4.12 et 4.13, p. 40-41).
8. `[Inférence]` La récursion d'Anthropic donne aussi log₂ m* en puissance de 1/ē (log₂ m* ≈ q(3x₀ + 6)(c′/ē)², p. 29) ; la « meilleure forme » de la voie polynomiale n'est pas détaillée par l'article.

## Travaux antérieurs employés

Liste établie d'après la bibliographie de l'article (34 entrées, p. 50-52). La [liste complète](../../../laboratoire/02_LITERATURE/seuils-contraction-3sat-travaux-anterieurs.md) donne le rôle de chacune ; ci-dessous, les décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Claude (Anthropic), *A 2^{o(n)} time algorithm for 3-SAT* | 2026 | La récursion chiffrée et bornée. | [[1 - Fiches de fond/11-sat-sous-exponentiel\|fiche 11]] · à verser |
| OpenAI, *The Exponential Time Hypothesis is false* | 2026 | Seconde réfutation, seuils estimés en section 3.9. | [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation\|résolution ETH]] |
| M. Christandl, P. Vrana, J. Zuiddam, *Universal points in the asymptotic spectrum of tensors* | 2018 | Fonctionnelles quantiques du lemme 4.11. | à verser |
| Z. Song, L. Chen, Y. Sun, M. Hu, *A complete picture of the four-party linear inequalities in terms of the 0-entropy* | 2021 | Troisième coupure à K = 4. | à verser |
| V. Vassilevska Williams, Y. Xu, Z. Xu, R. Zhou, *New bounds for matrix multiplication: from alpha to omega* | 2023 | Courbe relue, base par arbre. | à verser |
| S. Szeider, *OpenAI's claimed refutation of ETH: exhaustive search below 2^131071* | 2026 | Seuil de la route principale d'OpenAI. | à verser |

## Ce qui avait échoué avant

- L'article d'Anthropic ne chiffre son seuil que contre la recherche exhaustive (« log m > 8000 ») et laisse ses constantes non numériques : comptabilité non faite, pas impossibilité.
- Szeider 2026 et Tulsyan 2026 comparent aussi à la recherche exhaustive seulement ; Tulsyan emploie à titre heuristique deux changements que l'article prouve.
- Les leviers qui changeraient l'échelle (ρ → ½, croissance de K d'un facteur constant) sont fermés dans la classe : impossibilité démontrée dans ce modèle seulement.

## Ce que le carnet savait déjà

- Par les mots : `memoire.py mots "point de croisement seuil contraction 3-SAT"` rend la seule famille 379, hors sujet ; `memoire.py mots "Majdoddin"` rend le blocage « accélérer 3-SAT » et la fiche des mesures partagées ; `rg -i` sur « majdoddin », « crossover », « signed network », « réécrire et fusionner » et « quantum functional » ne trouve que ces deux fiches, les dossiers T et P et la littérature du cycle 89.
- Par le sens (`mots_sens.py`, k = 10), quatre questions : sur le seuil astronomique (blocage, section T3 ; fiches 11 et 69 ; famille 378 ; résolution ETH) ; sur une borne inférieure pour la classe (magnification, portes non cliques, partie multilinéaire, sans rapport direct) ; sur la contraction à quatre nœuds sous le rang d'aplatissement (blocage, famille 265, résolution VP ≠ VNP) ; sur le spectre de Max-3-SAT (fiche 11, résolution ETH, muettes sur ce point).
- Lues en entier : [[1 - Fiches de fond/11-sat-sous-exponentiel|fiche 11]], [[1 - Fiches de fond/69-existence-et-annulations-dans-la-contraction|fiche 69]], [[3 - Veille OpenAI Math/openai-math-378|famille 378]], [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|blocage « accélérer 3-SAT »]], [[2 - Constatations du laboratoire/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation|mesures partagées]], [[2 - Constatations du laboratoire/2026-11-29-resolution-eth-par-deformation-et-interpolation|résolution ETH]], dossiers [T](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-07/T-rang-de-bord-et-tenseurs.md) et [P](../../../laboratoire/02_LITERATURE/route-3sat-2026-12-07/P-lecture-des-quatre-pdf.md).

Bilan. Le carnet savait, par T, que l'article range le rang de bord parmi les méthodes de rang un, pose le plancher d'aplatissement et annonce les bornes 1/log₂ K et (log₂ K)^{−3} ; par P, que la porte ouverte est celle des configurations à trois groupes et qu'aucune barrière n'est connue pour le modèle entier. Il ne savait ni les seuils et leurs leviers, ni la définition exacte de la classe, ni le lemme des trois cellules, ni le spectre de Max-3-SAT, ni le lien entre sparsification et facteur log log n, ni les sept problèmes ouverts.

## Sources

- Majdoddin 2026, arXiv:2610.41622v1, accès gratuit `[lu]`. Sur l'image : pages 1, 3-5, 7-9, 11, 13-21, 23-50 et 53. En texte extrait seulement : pages 2, 6, 10, 12, 22, 51, 52 et 54-56 (sommaire, plan, preuve de la construction à huit carrés, hybride de recouvrement, preuve de la proposition 3.2, références, annexes).
- Travaux cités par l'article `[non lus]`. [Annexe des tableaux](../../../laboratoire/02_LITERATURE/seuils-contraction-3sat-details.md) · [Travaux antérieurs](../../../laboratoire/02_LITERATURE/seuils-contraction-3sat-travaux-anterieurs.md).

## Non vérifié

- Les valeurs calculées viennent des scripts de l'auteur, non exécutés ; les valeurs de recherche numérique sont des estimations basses.
- Pour 3-SAT général, tout sauf G0 est estimé ou conditionnel, barre 3,2·10^{−4} comprise ; la courbe actuelle de multiplication matricielle repose sur deux prépublications.
- Les énoncés que l'auteur dit « argumentés » ne sont pas des preuves complètes ; l'étape 8 ci-dessus est une inférence du rédacteur.

## Liaisons

- précise : [[1 - Fiches de fond/11-sat-sous-exponentiel|Compter les solutions de SAT en temps sous-exponentiel]] (précise que les gains annoncés n'agissent qu'à des tailles astronomiques : seuils log₂ m* de 417 à 2,2·10¹² selon le cas pour la récursion d'Anthropic, et recherche exhaustive à toute taille écrivable pour la voie principale d'OpenAI d'après Szeider 2026, absents de)
- prolonge : [[2 - Constatations du laboratoire/2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant|Blocage · Pourquoi le comptage de 3-SAT s’arrête-t-il à un exposant en n/√log n, et que faudrait-il pour une garantie polynomiale en la longueur ?]] (complète la section T3 du cadrage par le théorème 4.13, le lemme des trois cellules et les sept problèmes ouverts, lus depuis en entier, que résumait d'après trois sections)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Préserver les annulations pendant une contraction tensorielle|Préserver les annulations pendant une contraction tensorielle]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-07-resolution-seuils-et-limites-de-la-contraction-pour-3-sat.md`](../../../fiches/2026-12-07-resolution-seuils-et-limites-de-la-contraction-pour-3-sat.md)
