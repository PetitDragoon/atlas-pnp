<!-- CYC-0082, démonstrateur. Compte rendu de l'expérience du 2 décembre 2026. Non audité. -->

# CYC-0082 · Expérience du démonstrateur

## Questions et réponses

**Que reproduit le programme ?** Le recompte O1 (arités 3 à 6), les mesures O2 aux arités 5 à 7, les familles O4 (fonctions du poids, majorités signées corrigées, blocs (t, t+1) jusqu'à t = 13, (7, 8) qui dépend du bloc de 8), et les vérifications finies des énoncés démontrés de `laboratoire/05_PROOFS/DRAFTS/CYC-0082.md`.

**Comment les témoins sont-ils recontrôlés ?** Chaque table trouvée par le chemin « clauses » (génération des matrices, DPLL ou CaDiCaL) est recontrôlée par un code qui ne construit aucune clause : une rencontre au milieu sur les colonnes de la matrice, par ensembles de bits, ou, pour une fonction des poids de blocs, l'énumération des compositions. Tous les recontrôles ont réussi.

**Combien de temps ?** 171 secondes en mode complet sur un Apple M2 Pro (un seul cœur), 65 secondes en mode rapide.

## Commande

```
python3 -B laboratoire/07_EXPERIMENTS/CYC-0082/demo/cyc0082.py           # mode complet
python3 -B laboratoire/07_EXPERIMENTS/CYC-0082/demo/cyc0082.py rapide    # sans l'arité 7 par SAT ni les blocs t >= 11
```

Bibliothèque standard de Python (testé avec 3.14), `cadical`, et `kissat` pour un second avis sur les verdicts UNSAT. Le programme s'arrête avec le code 1 si un contrôle échoue. Relevé complet de l'exécution : `laboratoire/07_EXPERIMENTS/CYC-0082/demo/releve-complet.txt`.

Durées mesurées (mode complet) : identités et X_k, moins d'une seconde ; O1, 15 s (dont 14 s pour l'arité 6) ; O2 aux arités 5 et 6, 38 s ; arité 7 par SAT, 96 s (dont 81 s pour « influence totale ≥ 98/32 ») ; O4, 17 s ; minimiseurs, 5 s. Aucun calcul n'approche la limite de dix minutes.

## Résultats

### O1 · Recompte (mesuré, deux chemins)

| Arité | Symétries | Unates | Méthode |
|---|---|---|---|
| 3 | 7 | 7 | toutes les tables pliées idempotentes, contrôle direct ; même compte par clauses et DPLL |
| 4 | 56 | 52 | idem |
| 5 | 1 046 | 851 | idem (32 768 tables) |
| 6 | 46 816 | 33 496 | clauses (5 810 distinctes, sans retrait des sous-sumées) et DPLL énumérateur ; chacun des 46 816 modèles recontrôlé directement |

Majorité : symétrie aux arités 3, 5, 7 ; non aux arités impaires 9 à 15 (contrôle par compositions). Démontré pour toute arité : proposition 3 du document de démonstration.

### O2 · Mesures exactes, arités 5 et 6 (énumération complète)

| Loi | Arité 5 : influence totale min – max | Arité 5 : influence max min – max | Arité 6 : influence totale | Arité 6 : influence max |
|---|---|---|---|---|
| μ_{1/10} | 0,2430 – 2,9686 | 0,0486 – 1 | 0,2430 – 3,3620 | 0,0486 – 1 |
| μ_{1/4} | 1 – 2,6797 | 0,2109 – 1 | 1 – 3 | 0,2109 – 1 |
| μ_{2/5} | 1 – 2,8448 | 0,3456 – 1 | 1 – 3 | 0,3456 – 1 |
| μ_{4/9} | 1 – 2,8657 | 0,3658 – 1 | 1 – 3 | 0,3658 – 1 |
| μ_{1/2} | 1 – 23/8 | 3/8 – 1 | 1 – 3 | 3/8 – 1 |
| Shapley | 1 – 2,6 | 1/5 – 1 | 1 – 3 | 1/5 – 1 |

Nombre de coordonnées d'influence uniforme ≥ δ : de 1 à 5 (arité 5) pour δ = 1/10, 1/5, 3/10 ; de 1 à 6 (arité 6) pour δ = 1/10, 1/5, et de 1 à 5 pour δ = 3/10.

Mineurs 2-à-1, arité 6 vers 3 (les 15 couplages, toutes les symétries) : pour toute coordonnée d'influence uniforme ≥ 1/4, la proportion de couplages où l'image garde une influence ≥ 1/4 vaut au moins **1/5**, et 1/5 est atteint. Ces arités sont loin du seuil N non explicite du lemme 3.6 : c'est une indication, pas un contrôle du lemme.

### O2 · Arité 7 par SAT (mesuré)

49 161 clauses de symétrie distinctes ; une variable de pivot par classe d'arêtes (une arête et son image par la négation totale) ; compteur séquentiel de Sinz.

| Requête | Verdict | Témoin (recontrôlé directement) |
|---|---|---|
| toutes les influences ≤ 10/32 | SAT | unate, influences (5/16, 1/4, 5/16, 5/16, 1/4, 1/4, 5/16), total 2 |
| toutes les influences ≤ 9/32 | UNSAT (CaDiCaL, 14 s ; Kissat : UNSAT) | — |
| influence totale ≥ 97/32 | SAT | non unate, trois influences 31/32 et quatre de 1/32 (forme de X₄) |
| influence totale ≥ 98/32 | UNSAT (CaDiCaL, 81 s ; Kissat : UNSAT) | — |

Donc, au sens de la mesure : à l'arité 7, la plus petite influence maximale uniforme vaut 10/32 et la plus grande influence totale uniforme vaut 97/32. Les verdicts UNSAT ne sont pas accompagnés d'une preuve vérifiée. Les mesures sous μ_p et Φ à l'arité 7 ne sont pas refaites ici (voir les relevés de A et B).

### O4 · Familles très symétriques

- **Fonctions du seul poids** : aucune symétrie aux arités impaires 9 à 29, par énumération DPLL complète du programme (sans solveur externe).
- **Majorités signées corrigées M(a, b)** : exactement 18 symétries pour 3 ≤ a + b ≤ 25, la plus grande d'arité 13 (M(6,7)) ; contrôle des deux matrices explicites du théorème 8 (a ≥ 8 ; b ≥ a + 3) pour a < 120 ; les cas restants (arité ≤ 15) sont dans l'énumération. Les 12 couples à a > b sont ceux de B.
- **Blocs (t, t+1)** (CEGAR, chaque clause justifiée par deux compositions) : existe pour t = 2 à 7, chaque solution recontrôlée par compositions ; les solutions rendues pour (3, 4), (5, 6) et (7, 8) ignorent le grand bloc. N'existe pas pour t = 8 à 13 : CaDiCaL, puis pour t = 8 et 9 l'énumérateur DPLL interne sur le même système, pour t = 10 à 13 Kissat.
- **(7, 8) dépendant du bloc de 8** : UNSAT (CaDiCaL et DPLL interne). Toute symétrie (7, 8) ignore le bloc de 8.

### Point 2 · Minimiseurs connus (contrôle direct de chaque table)

| Fonction | Arité | Unate | Influence max uniforme | Influence totale uniforme | Shapley max | Shapley totale |
|---|---|---|---|---|---|---|
| Maj₇ | 7 | oui | 0,3125 | 2,1875 | 0,1429 | 1 |
| témoin SAT de B | 8 | oui | 0,2969 | 2,0000 | 0,4071 | 2,7571 |
| L(6,3) = Maj₉(x, ¬y) | 9 | oui | 0,2734 | 2,4609 | 0,2579 | 2,0952 |
| L(5,4) | 9 | oui | 0,2734 | 2,4609 | 0,4063 | 3,0635 |
| M(4,5) | 9 | oui | 0,2812 | 2,4531 | 0,4802 | 2,8413 |
| L(6,5) | 11 | oui | 0,2461 | 2,7070 | 0,3694 | 3,4329 |
| M(5,6) | 11 | oui | 0,2480 | 2,7051 | 0,4251 | 3,2511 |
| M(6,7) | 13 | oui | 0,2261 | 2,9321 | 0,3850 | 3,6200 |

« Unate » au sens de la monotonie de chaque coordonnée (une coordonnée niée est décroissante). Le témoin d'arité 8 n'a aucune paire de coordonnées interchangeables.

Borne de KKL ([OD, §9.6]) que donnerait C2 : si l'influence totale est ≤ 97/32, l'influence maximale est ≥ 1,25·10⁻³ (≥ 8,6·10⁻⁵ pour une borne 4, ≥ 6,1·10⁻⁶ pour une borne 5).

### Famille X_k

X_k est une symétrie non unate pour k = 1 à 5 (contrôle direct des 6ⁿ matrices) ; la réduction finie de la proposition 4 (63 parties × 216 triplets) passe. Influence uniforme totale exacte 5/2, 23/8, 3, 97/32, 97/32 pour k = 1 à 5, égale à la formule 3 + (k−3)/2^{k+1}. Influence de Shapley totale 2 ; 2,6 ; 3 ; 3,2857 ; 3,5 ; puis 3,6667 (k = 6), 3,9091 (k = 8), 4,0769 (k = 10), égale à 3 + 2(k−3)/(k+3).

## Coût

Mesuré : 171 s de calcul sur un cœur pour l'exécution complète. Aucun budget fixé n'a été atteint.

## Ce que l'expérience ne fait pas

- Elle ne recompte pas l'arité 7 en entier, et ne refait pas les arités 8 à 13 par SAT : les minimiseurs au-delà de 7 sont des témoins (bornes supérieures), pas des minima.
- Elle ne refait ni les symétries cycliques (C), ni la grille de blocs (B), ni les fonctions du poids au-delà de 29.
- Les verdicts UNSAT de CaDiCaL et Kissat ne sont pas certifiés par une preuve vérifiée ; seuls ceux confirmés par l'énumérateur DPLL interne (fonctions du poids, blocs (8, 9), (9, 10), (7, 8) dépendant) ont un second chemin entièrement écrit pour ce cycle.
