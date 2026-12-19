---
aliases:
  - "CLIQUE · comparer deux bornes avec le même graphe, la même clique et les mêmes négations"
origine: "laboratoire"
releve: "2026-12-07"
source: "fiches/2026-12-07-clique-negations-a380-et-kardes.md"
---

# CLIQUE · comparer deux bornes avec le même graphe, la même clique et les mêmes négations

Statut — Comparaison mathématique de CYC-0092. La preuve, le contrôle du modèle et la décision sont consignés dans le bilan du cycle.  
Relevé — 2026-12-07  
Mots-clés — CLIQUE, demi-clique, HALF-CLIQUE, circuits à négations limitées, portes NON, budget de négations, projection monotone, remplissage, incidence affine, Kardeş, Andrades, OpenGoat, A-363, A-380, Fischer  
Concepts — transfert, borne, barriere, verification

## Questions et réponses

**Comment comparer des bornes quand les deux articles cherchent des cliques de tailles différentes ?** On transforme les bits du même graphe en ajoutant une clique de sommets universels puis des sommets isolés. Le premier ajout relève le seuil, le deuxième ajuste la taille de l'entrée. Les portes NON disponibles restent exactement les mêmes.

**La contribution de pequalnp se voit-elle encore sur une demi-clique ordinaire ?** Oui. Le lemme L-clb-470 donne une borne de taille superpolynomiale sur la demi-clique, même au-delà du budget couvert par le théorème 4.2 de Kardeş. Un même triplet sépare les garanties écrites des deux méthodes.

**Qui avait déjà trouvé le coefficient proche de deux ?** Andrades l'annonçait dans sa prépublication du 30 novembre. Le 5 décembre, le résultat A-363 du site permettait déjà, par remplissage, d'atteindre toute fraction fixe inférieure à deux fois le logarithme du nombre de sommets. A-380 apporte notamment une autre démonstration et une inégalité finie à paramètres explicites.

## En mots simples

Deux travaux bornent la taille des mêmes circuits, qui n'ont droit qu'à peu de portes de négation, mais ils ne cherchent pas des cliques de même taille dans des graphes de même taille. Pour les comparer, on agrandit le graphe : on lui joint une clique toute faite, qui relève la taille de clique cherchée, puis des sommets isolés, qui ajustent le nombre de sommets. Chaque case du grand graphe recopie une case du petit ou vaut une constante, si bien qu'un circuit pour le grand problème donne un circuit pour le petit, avec les mêmes négations. Une borne inférieure passe donc du petit problème au grand. Sur la demi-clique, la borne tirée du lemme du site est plus forte que celle de l'article, et elle vaut même au-delà du nombre de négations que couvre l'article. Le cas des circuits sans restriction sur les négations reste ouvert.

## Ce que le carnet savait déjà

La requête « clique négations » retrouve la [[2 - Constatations du laboratoire/2026-12-04-pequalnp-portes-non-cliques-et-plan-projectif|veille du 4 décembre]]. La question par le sens sur le transport d'une taille de clique à une autre retrouve également la [[2 - Constatations du laboratoire/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation|fiche sur les circuits monotones]]. La [bibliographie du cycle](../../../laboratoire/01_PROBLEM/cycle-0092/litterature.md) donne les requêtes et les rangs de la seconde recherche effectuée par le bibliothécaire.

## La transformation

Si une famille source a m sommets et demande une clique de taille r, on peut viser exactement v sommets et une clique de taille k dès que r≤k et m+k−r≤v. On joint une clique de taille k−r au graphe source puis on complète par des sommets isolés. Chaque bit du grand graphe vaut un bit d'origine, 0 ou 1. Un circuit du grand problème se restreint en un circuit du petit problème au même budget. Une borne inférieure va donc du petit vers le grand.

- Familles : réduction, combinatoire · sphère de départ : complexité et algorithmes (circuits à négations limitées, clique de taille r sur m sommets) · sphère visée : complexité et algorithmes (même modèle, clique de taille k sur v sommets) · `[Inférence]` annotation de forme du 11 décembre 2026 (chantier 1), tirée de cette section

## Comparaisons que l'on peut réutiliser

- À toute grande taille v, sur la demi-clique et avec au plus ⌊(5/4)log₂ v⌋ NON, 470 donne au moins 2^{Ω(v^{1/24}√log v)} portes. Au budget plus petit du théorème 4.2, cette même borne s'applique aussi, en regard de la minoration 2^{Ω((log v)^{1+ε/4})} de Kardeş, pour ε fixé. Il s'agit de deux minorants démontrés de la même taille optimale.
- Au seuil historique a=⌊(log₂ v)^{3√log₂ v}⌋ et au budget ⌊(log₂ a)/4⌋, les exposants démontrés sont Ω(a^{3/8}) par le corollaire 4.3 et Ω(√(a log v)) en instanciant 470.
- On peut aussi faire varier les paramètres avec v. Pour la demi-clique, fixer L=⌈log₂ v⌉, q=L⁸, prendre un premier entre ⌊v/(4q)⌋ et son double, et choisir ℓ=L, r=4L³. Le budget atteint 2log₂ v−16log₂log₂ v−O(1) tandis que le logarithme de la taille est Ω(log v log log v). Ces déductions mathématiques du cycle utilisent l'énoncé externe de 470. Le code Lean du site porte sur ses unités sources.

Le calcul sur les circuits sans restriction reste ouvert. Pour b=v(v−1)/2 bits, le niveau de simulation de Fischer est ⌈log₂(b+1)⌉. Un écart additif croissant demeure même lorsque le rapport des budgets tend vers un.

## Sources et vérification

[Bilan de CYC-0092](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0092.md) · [Calcul reproductible](../../../laboratoire/07_EXPERIMENTS/CYC-0092/experience.md) · [A-380, notice du 6 décembre](https://data.pequalnp.com/data/article/A-380.fdcd21b08648.json) · [Kardeş, § 4](https://arxiv.org/html/2612.00464v1#S4) · [Andrades, version du 30 novembre](https://arxiv.org/html/2611.41792v1#S1) · [A-363, notice du 5 décembre](https://data.pequalnp.com/data/article/A-363.34a8c9cb1d50.json)

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-04-pequalnp-portes-non-cliques-et-plan-projectif|Ce que pequalnp.com apporte le 4 décembre 2026 : portes NON et cliques, plan projectif, somme nulle]] (prolonge la comparaison des bornes à négations limitées par une projection conservant le budget, au-delà de la restriction de sommets de)
- précise : [[2 - Constatations du laboratoire/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation|Résolution · Pourquoi aucun petit circuit sans négation ne détecte-t-il une grande clique, et comment cette borne devient-elle une borne sur la longueur des preuves ?]] (précise comment la borne sur une approximation monotone intervient après avoir limité les négations, en lien avec)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-07-clique-negations-a380-et-kardes.md`](../../../fiches/2026-12-07-clique-negations-a380-et-kardes.md)
