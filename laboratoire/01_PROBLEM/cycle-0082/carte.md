# CYC-0082 · Carte des obligations

Rédigée par la direction à partir de l'énoncé et du rapport du bibliothécaire (`02_LITERATURE/CYC-0082-sources.md`). Notations : « symétrie » désigne un polymorphisme plié et idempotent de (A, OU₅) ; Ω est une loi raisonnable au sens de Banakh et Michno (BM), en pratique μ_p avec p ∈ (0, 1/2] (une symétrie pliée vérifie Inf^(p) = Inf^(1−p)) ou la loi de Shapley Φ. La chaîne visée est : (H1), (H2), (H3), puis la recette de la proposition 4.5 de BM avec le lemme 3.6, puis le théorème 3.4, d'où la NP-dureté sous la conjecture Rich 2-to-1.

| nº | Obligation | Dépend de | Statut à l'ouverture | Ce qui la ferait tomber |
|---|---|---|---|---|
| O1 | **Recompte.** Nombre de symétries aux arités 3, 4, 5 (et 6 si faisable), nombre de symétries unates, arité où la majorité cesse d'être une symétrie. | — | annoncé deux fois (7, 56, 1 046 ; 7, 52, 851 ; majorité perdue à 9) par deux programmes non audités | un troisième programme indépendant qui trouve d'autres nombres |
| O2 | **Mesures.** Aux arités 5 à 9, sous μ_{1/2}, quelques μ_p et Φ : influence maximale minimale, influence totale maximale, nombre de coordonnées d'influence ≥ δ pour quelques δ ; énumération complète si faisable, sinon témoins extrêmes cherchés par SAT (dire comment) ; contrôle de chaque témoin par un recalcul indépendant des contraintes. | O1 | à faire | désaccord entre la mesure et un recalcul |
| O3 | **(H1), le point dur.** Existe-t-il δ > 0 tel que toute symétrie, à toute arité, a une coordonnée d'influence Ω au moins δ ? Prouver, ou exhiber une famille de symétries dont l'influence maximale tend vers 0. | O2 | ouvert ; aucune source pour un minion non unate | une famille explicite, vérifiée, à influence maximale → 0 |
| O4 | **Familles bloc-symétriques.** AHM (§8.1) signalent des symétries bloc-symétriques (7, 8) pour ce prédicat. Existe-t-il des symétries bloc-symétriques (t, t+1), ou d'autres familles très symétriques, pour des t plus grands ? Une telle famille à toute arité aurait de petites influences et mettrait (H1) en défaut. Le calcul se fait sur la table réduite (valeur selon le nombre de uns dans chaque bloc). | O1 | inconnu au-delà de (7, 8) | — (c'est un test de O3) |
| O5 | **(H2).** Influence totale sous-linéaire en l'arité, uniformément sur les symétries, ou bornée par une constante. | O2 | ouvert | une famille dont l'influence totale est une fraction fixe de l'arité |
| O6 | **(H3).** Nombre borné de coordonnées d'influence ≥ τ, pour tout τ > 0, uniformément. Une influence totale bornée par une constante donne (H2) et (H3) ensemble. | O5 | ouvert | une famille avec un nombre non borné de coordonnées d'influence ≥ τ |
| O7 | **Assemblage.** Vérifier que la preuve de la proposition 4.5 de BM n'utilise que les trois faits annoncés, et qu'on peut remplacer le corollaire 3.8 par le lemme 3.6 pour un minion booléen quelconque. Écrire la déduction complète (H1)+(H2)+(H3) ⇒ condition 2-à-1 aléatoire ⇒ NP-dureté sous Rich 2-to-1. | — | inférence du bibliothécaire, **à vérifier sur le texte de BM** | une étape de la preuve de la proposition 4.5 qui utilise la forme polynomiale |
| O8 | **Portée.** Ce qu'un résultat positif donne : dureté conditionnelle, et les 81 prédicats dépendants d'AHM. Ce qu'un résultat négatif exclut : cette méthode seulement. Barrières : non analysé dans toutes les sources. | O3, O7 | à rédiger | — |
| O9 | **Expérience.** Un programme, bibliothèque standard et solveurs installés, qui reproduit O1, O2 et O4 ; chaque témoin SAT recontrôlé par un recalcul indépendant. | O1 | à écrire | désaccord entre deux implantations |

## Points durs

- **O3 contre O4.** La plus petite affectation fixante vaut ⌈n/2⌉ aux arités 5 à 9 : les symétries extrêmes se comportent comme des votes. Un vote à n électeurs de poids comparables a des influences de l'ordre de 1/√n sous la loi uniforme et de 1/n sous Φ. Si de tels votes existent à toute arité, (H1) tombe. La majorité simple cesse d'être une symétrie à l'arité 9 ; il faut savoir si des votes pondérés ou bloc-symétriques la remplacent.
- **Constantes non explicites.** N, γ et τ du lemme 3.6 ne sont pas explicites : aucun calcul à arité fixée ne vérifie (H2). Seule une preuve à toute arité, ou une famille qui met une hypothèse en défaut, décide.
- **Arité paire.** La condition 2-à-1 ne porte que sur les arités paires ; les mesures doivent les distinguer.

## Cas à calculer en priorité

Arité 5 en entier ; arités 6 et 7 en entier si l'énumération tient, sinon les extrêmes par SAT ; symétries bloc-symétriques (t, t+1) pour t = 3 à 10 ; la majorité aux arités 3 à 9 ; la symétrie non unate exhibée par le bibliothécaire.
