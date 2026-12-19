# CYC-0080 · Audit

## Verdict

**Niveau recommandé : 3**, pour le seuil tw(G) dans les codages B et B° et pour les énoncés « ici ». Le tore L ≥ 5 et la conjecture (ii) avec δ = 1 restent conditionnels.

Décision : **valider au niveau 3 après trois corrections de statut** (variante (i), multigraphes, tableau d’expérience), puis clore. Le théorème central **retrouve** Neuen et Roberson (sur CFI(G^s)) et la séparation de Cai, Fürer et Immerman. L’obstacle P contre NP est inchangé. Question de réorientation : quel procédé sans ordre (logique avec rang, CPT) décide ces systèmes ?

## Maillons

| Maillon | Statut | Raison |
|---|---|---|
| Lemme 1 | redémontré par moi | Les gadgets de m_e ont deux sommets, et l’adjacence de CFI exige f(e) = a, donc INC. |
| Lemme 2 | redémontré par moi, avec F | ≥ par remplacement de m_e ; ≤ par une feuille {u, v, m_e}. F est lu sur une source secondaire. |
| Lemme des fibres | redémontré ; vérifié sur la source | N 4.3 (1) et la construction f = φ∘ψ fibre par fibre. Chaque paire de pions reste dans une fibre. |
| Théorème 1 | redémontré par moi | Bascule φ_F ; « choix cohérent » s’écrit dans la signature. |
| Th. 2, confusion | vérifié sur la source | N 4.4 avec k + 1 pions ; N 4.2 et 5.1 ; H lu (CFI 5.2, Hella cité par Lichter). |
| Th. 2, séparation | vérifié sur la source ; (M) redémontré | R 3.7 (1 ⇔ 3) sur G^s connexe, puis N 5.1. (M) : partitions plus fines à chaque tour. |
| Anneau | redémontré par moi | 1-WL : partition équitable. 2-WL : distance INC 2m contre ∞ pour les couples PAIR. |
| Grille | vérifié ; W sur source secondaire | tw ≤ L démontré ; tw = L lu sur Wikipédia, sans référence. |
| Tores 3 × 3, 4 × 4 | recalculé | tw = 5 et 6 par programmation dynamique exacte (b/tw.py rejoué). Seuil par le théorème 2. |
| Tore L ≥ 5 | prémisse non lue | T est une prépublication que je n’ai pas lue. |
| Codages A et C | redémontré par moi | A : couleur 1 au tour 0. C : clause sans littéral négatif seulement pour 1_v. |
| Variante (i) | vérifié, **statut à corriger** | SUCC est orientée : B + (i) n’est plus un graphe à sommets colorés, il faut H pour les structures. |
| Variante (ii) | redémontré par moi | N(y) se lit sur la diagonale. Aucune valeur n’a N = 0 chez 1_v (lemme des poignées de main). Il en existe chez 0. |
| Variante (iii) | redémontré par moi | χ(x, x) code le mot lu depuis x, d’où l’isomorphisme. Énoncé de définissabilité seulement. |
| Multigraphes | recalculé ; précisé | Seuil tw(G^s). Il vaut tw(G) sauf si le graphe simple sous-jacent est une forêt avec une arête multiple, auquel cas il vaut 2. Calculé : P₃ doublée, 2. |
| Non connexe | redémontré, avec N, R, H | hom additif pour une source connexe ; stratégie de N sur G_j, identité ailleurs. |
| Portée | lu (secondaire) ; « dans P » esquisse | FPC ⇒ C^{O(k)} lu chez Lichter. La reconnaissance des structures B en temps polynomial n’est pas rédigée. |

## Objections et expériences

- **C1, C2.** Levées. Mais la réponse limite H aux graphes à sommets colorés : vrai pour B, faux pour (i), dont SUCC est orientée. H pour les structures, lu en source secondaire, ferme la lacune. Pour B, le jeu de CFI (choix d’ensembles) se simule par le jeu bijectif : répondre f(A), puis f⁻¹(b).
- **C3.** Levée. Calculs : arête double 2, P₃ avec une arête doublée 2.
- **C4, C5, C8, C9, C10, F1 à F9.** Levées.
- **C6.** Levée. La ligne « cercle par tous les éléments » (niveau 1) mesure la différence des cercles, pas la charge : le rapport doit le dire.
- **C7.** Non levée, conjecture. Cas ajouté : C₄ avec deux arêtes pendantes, 1-WL sépare. Piste pour une feuille unique : son élément local marque une valeur, SUCC individualise toutes les valeurs, et l’histogramme des éléments locaux dépend alors de Σf. Avec plusieurs feuilles, les marques peuvent être périodiques.
- **Accord.** Les dix lignes du tableau B suivent tw(G). Le code de B omet BLOC. Recalculé avec BLOC : anneau à 5 sommets, 2 ; K₄, 3. Variante (ii) : K₄ et grille 3 × 3, 2. La ligne « B coloré par les noms » (3) illustre le lemme des fibres.
- **Non expliqué.** C′ sans signes retrouve les niveaux de B sur l’anneau à 6 sommets, K₄ et K₃,₃ : observation sans énoncé.

## Prémisses externes

- **N** (arxiv.org/html/2304.07011) : lu par moi, via un outil qui paraphrase. Lemme 4.4 : G connexe, tw(G) ≥ k ⇒ Duplicator gagne le jeu bijectif à k pions sur CFI(G), CFIx(G). Invariant : φ : CFI(G,{u}) ≅ CFI(G,{u₀}) préserve les fibres ; f = φ∘ψ fibre par fibre (4.3 (1)). Th. 4.2 : T_k ⇔ BP_{k+1}. Th. 5.1 : k-WL ⇔ T_k, k ≥ 1, en version folklore (k-uplet de couleurs par w), et par voisins pour k = 1. Lemme 3.2 lu. T_k n’est pas cité.
- **R** (arxiv.org/html/2206.10321) : lu par moi. Cor. 3.7 : G connexe ; |U| pair ⇔ G₀ ≅ G_U ⇔ hom(G, G₀) = hom(G, G_U). Graphes simples, sans degré minimal.
- **H** : lu par moi. CFI 1992, th. 5.2 (people.cs.umass.edu/~immerman/pub/opt.pdf) : graphes colorés, W-L de dimension k (*sift*, folklore) ⇔ C^{k+1} ⇔ jeu C_{k+1}. Jeu bijectif à k pions ⇔ C^k pour toute structure finie : Lichter (arXiv:2210.07869, préliminaires), citant Hella 1996, non lu.
- **FPC** : source secondaire, Lichter : une formule IFPC à k variables équivaut, à taille bornée, à une formule C^{O(k)}.
- **W, F, Helly** : Wikipédia, « Treewidth », sans référence.
- **T, ABD** : non lus par moi.
- **Convention sur k**, contrôlée à chaque emploi (N 4.4, 4.2, 5.1 ; CFI 5.2 ; Lichter ; b/cfi.py) : aucun décalage, le seuil est tw(G).

## Antériorité

- **Publié, retrouvé.** « k-WL sépare CFI(H, ∅) de CFI(H, {v}) ⇔ k ≥ tw(H), H connexe » se déduit directement de Neuen (4.4, 4.2, 5.1) et Roberson (3.7). La sortie de C^ω_{∞ω} et de FPC est le théorème de Cai, Fürer et Immerman (1992), repris par Atserias, Bulatov et Dawar. Le théorème 1 pour B° est N 3.2 = R 3.7.
- **Propre au cycle.** B° = CFI(G^s) (élémentaire, sans doute folklorique) ; transfert à B et à (i) par le lemme des fibres ; multigraphes ; codages A et C ; variantes (ii), (iii) ; non connexe ; expérience croisée.

## Énoncés pour le registre

1. « G simple, connexe, avec une arête ; v quelconque ; k ≥ 1 ; k-WL folklore (≡ C^{k+1}). k-WL confond B(G, 0) et B(G, 1_v) ⇔ k < tw(G), pour toute signature σ avec {INC} ⊆ σ ⊆ {VAL, LOC, INC, PAIR, BLOC}. » **Validé**, niveau 3, sous les prémisses N 4.2, 4.3, 4.4, 5.1 et R 3.7, et H pour σ ≠ {INC}.
2. « Idem avec le cercle (i) sur les inconnues, ordre commun, m ≥ 2. » **Validé**, niveau 3, avec H pour les structures (source secondaire).
3. « Multigraphe connexe sans boucle : seuil tw(G^s). Il vaut tw(G), sauf pour une forêt avec une arête multiple, où il vaut 2. » **Validé**, niveau 3. L’énoncé « seuil tw(G) pour tout graphe connexe » est **réfuté** : sur l’arête double, tw(G) = 1 mais le seuil est 2.
4. « G connexe, sans boucle : B(G, c) ≅ B(G, c′) ⇔ Σc ≡ Σc′ ; résoluble ⇔ choix cohérent ⇔ Σc pair. » **Validé**. Hors connexité, il faut que tout sommet isolé ait la charge 0.
5. « Anneau C_m, m ≥ 3 : niveau 2. » **Validé**, preuve autonome.
6. « Codage A, et codage C en CNF canonique (Δ ≤ 3) : 1-WL sépare, aux tours 0 et 1. » **Validé**.
7. « Variante (ii), ordre commun, G connexe avec une arête : 2-WL sépare ; 1-WL confond si δ ≥ 2. » **Validé**. « Niveau 1 si δ = 1 hors arbres » : **conjecture**, trois cas calculés.
8. « Variante (iii) : sur la classe des B(G, c) munies d’un successeur hamiltonien quelconque, 2-WL confond ⇔ isomorphes. » **Validé**. L’énoncé ne dit rien de la charge.
9. « Grille L × L, L ≥ 2 : seuil L. Tores 3 × 3 et 4 × 4 : 5 et 6. » **Validé**, avec W lu en source secondaire. « Tore L ≥ 5 : 2L − 1 » : **conditionnel** à T.
10. « Composantes ayant chacune une arête, v ∈ G_j : seuil tw(G_j). » **Validé**.
11. « La résolubilité sur B n’est définissable ni dans C^ω_{∞ω} ni dans FPC. » **Validé**, retrouve CFI 1992. « Elle est dans P sans ordre » : **conditionnel**, esquisse. Rien sur NP.

## Limites

- Tous les intervenants, auditeur compris, sont des contextes de la même famille de modèles : une relecture `autre-famille` ou `humain` reste à obtenir.
- N et R lus via un outil qui paraphrase ; CFI par extraction maison ; H et FPC en source secondaire ; W et F sur Wikipédia. Six consultations, dont une inutile (arXiv:1802.09377). T, ABD et Hella 1996 non lus.
- Recalcul d’une dizaine de lignes avec une copie de b/cfi.py ; code de A et C non audité. Pas de Lean.
