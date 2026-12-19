---
aliases:
  - "Méthode · Comment montrer qu’un ensemble qui évite une configuration est petit, quand compter les chevauchements perd trop ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-methode-polynomiale.md"
---

# Méthode · Comment montrer qu’un ensemble qui évite une configuration est petit, quand compter les chevauchements perd trop ?

Statut — Fiche de méthode du 29 novembre 2026. Les cas de Dvir et d’Ellenberg–Gijswijt sont lus dans leurs articles ; les autres cas et les limites en complexité sont écrits de mémoire et marqués comme tels.  
Relevé — 2026-11-29  
Mots-clés — méthode polynomiale, polynôme qui s’annule sur un ensemble, comptage de paramètres, monômes réduits, rang d’une matrice de polynômes, lemme de Croot–Lev–Pach, Kakeya sur les corps finis, cap set, Stepanov, Razborov–Smolensky, algébrisation, contradiction, combinatoire, grande taille forcée par une contrainte locale  
Concepts — transfert, borne, comptage
Repasse — 2026-12-02, GPT (repasse complète, lot 1)

## Questions et réponses

**Comment montrer qu’un ensemble qui évite une configuration, ou qui contient beaucoup de structures, a une taille forcée, quand compter les chevauchements perd trop ?** Remplacer l’ensemble par un polynôme de petit degré qui s’annule sur lui. Un tel polynôme existe dès que l’ensemble a moins de points que de monômes disponibles. La configuration imposée oblige le polynôme à s’annuler ailleurs, ou rend une matrice de ses valeurs de petit rang. On conclut par contradiction, ou en comptant des monômes au lieu de points.

**Que fait la méthode polynomiale, de Stepanov à Dvir et au lemme de rang de Croot, Lev et Pach ?** Elle a trois gestes. D’abord le comptage de paramètres, qui fabrique un polynôme nul sur l’ensemble. Ensuite la propagation des zéros, le long de droites ou par homogénéité. Enfin le rang, qui borne une matrice P(x + y) par le nombre de monômes de demi-degré. Dvir s’arrête au deuxième geste, Croot, Lev et Pach introduisent le troisième.

**Pourquoi ne sépare-t-elle pas, à elle seule, des classes de complexité générales ?** Elle repose sur des extensions de bas degré, et la barrière d’algébrisation montre que les arguments qui survivent à ces extensions ne tranchent pas P contre NP. En circuits, l’approximation par polynômes de Razborov et Smolensky s’arrête, de mémoire, aux portes modulo une puissance d’un premier.

## En mots simples

On veut prouver qu’un ensemble est gros parce qu’il contient beaucoup de structures, ou petit parce qu’il évite une structure. Compter directement échoue quand les structures se chevauchent de façon incontrôlable. La méthode remplace l’ensemble par une équation de petit degré que tous ses points vérifient. Une équation simple ne peut pas avoir trop de solutions ni s’annuler sur trop de droites. On compare alors deux nombres : les points de l’ensemble et les termes disponibles pour écrire l’équation.

## Fonctionnement

1. Choisir un degré d et un espace de polynômes (souvent les monômes réduits, d’exposants au plus q − 1 sur un corps à q éléments, qui représentent exactement les fonctions).
2. Si l’ensemble a moins de points que la dimension de l’espace, résoudre un système linéaire pour obtenir un polynôme non nul qui s’annule sur l’ensemble.
3. Utiliser la configuration : un polynôme d’une variable de degré inférieur au nombre de ses zéros est nul ; une matrice de valeurs P(x + y) a un rang au plus deux fois le nombre de monômes de degré au plus d/2.
4. Conclure par contradiction (le polynôme devient nul) ou par une inégalité entre la taille de l’ensemble et un nombre de monômes.
5. Estimer ce nombre de monômes, au besoin par un argument de grandes déviations.

## Hypothèses

- Un corps, de préférence fini et de taille bornée : le lien entre degré et nombre de zéros y est exact.
- Une configuration exprimable par des relations linéaires ou polynomiales entre points (droites, sommes, progressions).
- Un écart exploitable entre le nombre de points et le nombre de monômes de petit degré.

## Ce qui a débloqué

- **Familles** — algébrisation, contradiction
- **Sphère d’accueil** — algèbre (polynômes sur un corps fini)
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé (voir « Échecs connus et barrières » pour la discussion)

| Problème | Sphère de départ | Sphère d’accueil | Fiche |
|---|---|---|---|
| Kakeya sur les corps finis (Dvir, 2008) | combinatoire et graphes | algèbre | [[2 - Constatations du laboratoire/2026-11-29-resolution-kakeya-sur-les-corps-finis\|résolution]] |
| *Cap set* dans 𝔽₃ⁿ (Croot–Lev–Pach, Ellenberg–Gijswijt, 2016) | combinatoire et graphes | algèbre, probabilités pour le décompte | [[2 - Constatations du laboratoire/2026-11-29-resolution-cap-set-par-le-rang\|résolution]] |
| Hypothèse de Riemann pour les courbes sur un corps fini (Stepanov, 1969 ; Schmidt ; Bombieri) | théorie des nombres | algèbre (polynôme auxiliaire et Riemann–Roch) | de mémoire, pas encore de fiche |
| Bornes inférieures pour les circuits de profondeur constante avec portes modulo p (Razborov, Smolensky, 1987) | complexité et algorithmes | algèbre (approximation par polynômes de bas degré sur 𝔽_p) | de mémoire, pas encore de fiche |

## Échecs connus et barrières

- **Impossibilité démontrée, sur un autre terrain.** Dans les entiers, la construction de Behrend fournit des ensembles sans progression de taille N^{1−o(1)}. Aucune borne exponentielle analogue au *cap set* n’y est vraie ; ce n’est pas une tentative arrêtée.
- **Kakeya réel.** L’argument des corps finis utilise qu’une droite a exactement q points. Il ne se transporte pas tel quel à l’espace réel ; le cas réel demande d’autres outils (voir la [[3 - Veille OpenAI Math/openai-math-074|famille 074]]).
- **Barrière d’algébrisation.** Les arguments qui restent valides quand l’oracle est remplacé par son extension de bas degré ne peuvent pas séparer P de NP ([[1 - Fiches de fond/04-algebrisation|fiche 04]]). Une méthode polynomiale visant P contre NP doit donc utiliser autre chose que l’extension de bas degré.
- **Modules composés.** De mémoire, l’approximation polynomiale de Razborov et Smolensky ne traite pas les portes modulo 6. Williams a obtenu une borne contre ACC⁰ par une tout autre route, un algorithme SAT plus rapide ([[1 - Fiches de fond/06-williams|fiche 06]]). C’est un échec de la méthode, pas une impossibilité démontrée.

## Variantes et combinaisons

- Nullstellensatz combinatoire (Alon, 1999), partitionnement polynomial (Guth et Katz), rang de tranche (Tao, après Croot–Lev–Pach) : de mémoire, à ficher.
- Se combine avec les probabilités pour compter les monômes (Cramér dans le *cap set*) et avec l’homogénéité pour propager les zéros (Dvir).
- Côté preuves : les systèmes de preuve algébriques comme le Nullstellensatz et le calcul polynomial mesurent le degré d’un certificat d’impossibilité. C’est le terrain du [[2 - Constatations du laboratoire/2026-11-29-blocage-certificat-qui-paie-les-recouvrements|blocage du certificat qui paie les recouvrements]]. Rapprochement à lire, pas encore un lien.

## Sources

- Z. Dvir, [arXiv 0803.2336](https://arxiv.org/abs/0803.2336), sections 1.1 et 2 `[lu]`.
- J. S. Ellenberg et D. Gijswijt, [arXiv 1605.09223](https://arxiv.org/abs/1605.09223), proposition 2 et théorème 4 `[lu]` ; E. Croot, V. Lev et P. Pach, [arXiv 1605.01506](https://arxiv.org/abs/1605.01506) `[résumé seulement]`.
- Stepanov, Schmidt et Bombieri ; Razborov et Smolensky ; Alon ; Guth et Katz `[de mémoire]`.
- Veille : [[2 - Constatations du laboratoire/2026-11-29-bibliotheque-transversale-des-methodes|bibliothèque transversale des méthodes]].

## Liaisons

- compare : [[1 - Fiches de fond/04-algebrisation|L’algébrisation étend le test de l’oracle]] (rapproche ses extensions de bas degré de la barrière décrite dans)
- compare : [[1 - Fiches de fond/06-williams|Comment accélérer SAT donne une borne inférieure de circuits]] (compare l’échec des modules composés à la route algorithmique de)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-methode-polynomiale.md`](../../../fiches/2026-11-29-methode-polynomiale.md)
