---
aliases:
  - "Résolution · Comment minorer la profondeur d’un arbre de calcul algébrique sur les réels par la topologie de l’ensemble qu’il décide ?"
origine: "laboratoire"
releve: "2026-12-03"
source: "fiches/2026-12-03-resolution-arbres-algebriques-par-les-composantes-connexes.md"
---

# Résolution · Comment minorer la profondeur d’un arbre de calcul algébrique sur les réels par la topologie de l’ensemble qu’il décide ?

Statut — Résultat publié (Ben-Or, STOC 1983). Énoncé et preuve lus dans le brouillon d’Arora et Barak du 8 janvier 2007 (section 14.2, p. 14.4 à 14.8), par extraction de texte, le 3 décembre 2026 ; prolongements lus dans le résumé et les sections 1 à 2 de Gabrielov et Vorobjov (arXiv 1502.04341). L’article de Ben-Or et ceux de Milnor et de Thom n’ont pas été lus.  
Relevé — 2026-12-03  
Mots-clés — Ben-Or, arbre de calcul algébrique, arbre de décision algébrique, borne inférieure, composantes connexes, nombres de Betti, Milnor, Thom, Petrovskii, Oleinik, astuce de Rabinovitch, projection, distinction des éléments, sac à dos réel, Steele et Yao ; Yao 1997, Gabrielov et Vorobjov, géométrie algébrique réelle, invariants topologiques, compter les morceaux d’un ensemble, combinatoire  
Concepts — borne, comptage, modele, transfert

## Questions et réponses

**Comment prouver qu’un calcul sur des nombres réels, qui peut multiplier et diviser, a besoin d’au moins un certain nombre d’étapes ?** En comptant les morceaux de l’ensemble qu’il décide. Chaque chemin de l’arbre décrit un ensemble défini par peu d’équations de degré au plus deux, une par étape. Un théorème de topologie réelle borne le nombre de morceaux d’un tel ensemble. Comme l’arbre a au plus 2^d feuilles, un ensemble à beaucoup de composantes connexes exige une grande profondeur d.

**Que démontre Ben-Or ?** Pour tout W ⊆ ℝⁿ, la profondeur minimale d’un arbre de calcul algébrique qui décide W vérifie C(W) = Ω(log max{#(W), #(ℝⁿ − W)} − n), où #(S) compte les composantes connexes (Arora et Barak, théorème 14.15, p. 14.6). Pour la distinction de n réels, #(W) ≥ n! donne Ω(n log n) (théorème 14.14).

**Que ne donne-t-elle pas ?** Une borne pour les problèmes booléens ni pour P contre NP. La profondeur n’est pas la taille, et la version réelle du problème de sous-somme se décide en profondeur O(n⁵) (théorème 14.11). Arora et Barak notent que ce théorème « does not have any implication for P versus NP » (p. 14.5).

## En mots simples

On veut montrer qu’un calcul sur des nombres réels ne peut pas répondre vite à certaines questions. Le calcul a le droit d’additionner, multiplier, diviser, prendre des racines et comparer à zéro. Chaque suite de réponses possibles découpe une région de l’espace des entrées. Cette région se décrit par autant de petites équations que le calcul a fait d’étapes, à condition de nommer chaque résultat intermédiaire par une nouvelle inconnue. Un vieux théorème de topologie dit qu’un ensemble décrit par peu d’équations simples n’a pas beaucoup de morceaux séparés. Si la réponse « oui » occupe un très grand nombre de morceaux séparés, il faut beaucoup de régions, donc un calcul long. Il suffit alors de compter les morceaux de l’ensemble des « oui ».

## Ce qui a débloqué

- **Familles** — invariants, géométrisation
- **Sphère de départ** — complexité et algorithmes (arbres de calcul algébriques sur les réels)
- **Transformation** — remplacer la question de longueur d’un calcul par une question de topologie : chaque feuille devient la projection d’un ensemble algébrique réel défini par d équations de degré au plus 2 en n + d variables, et l’on compare le nombre de composantes connexes de l’ensemble décidé au nombre total que ces feuilles peuvent produire
- **Sphère d’accueil** — géométrie et topologie (géométrie algébrique réelle : composantes connexes et nombres de Betti des ensembles semi-algébriques)
- **Outil** — la borne de Milnor et Thom, dans la forme d’Arora et Barak : un ensemble de ℝⁿ défini par des contraintes de degré d, dont h inégalités, a au plus d(2d − 1)^{n+h−1} composantes connexes, quel que soit le nombre d’égalités (théorème 14.18 et remarque 14.19, p. 14.7) ; une projection ne crée pas de composante (p. 14.8, figure 14.3) — ancrage : « Un vieux théorème de topologie dit qu’un ensemble décrit par peu d’équations simples n’a pas beaucoup de morceaux séparés. »
- **Hypothèse qui rend l’outil applicable** — un arbre de profondeur d a au plus 2^d feuilles, et l’ensemble des entrées qui atteignent une feuille est la projection des solutions d’au plus d contraintes de degré au plus 2 en n + d variables, une nouvelle variable par nœud. L’astuce de Rabinovitch transforme une contrainte p ≠ 0 en 1 − z·p = 0 sans dépasser le degré 2 (lemme 14.16, p. 14.7) — ancrage : « à condition de nommer chaque résultat intermédiaire par une nouvelle inconnue »
- **Forme d’obstacle levé** — un calcul de profondeur d fabrique des polynômes de degré allant jusqu’à 2^d. La borne de Milnor appliquée directement aux tests de l’arbre ne dépend alors que faiblement de d et devient inutile. Il fallait mesurer chaque feuille avec un degré fixe, en payant le prix en variables plutôt qu’en degré `[Inférence]` — ancrage : « Cette région se décrit par autant de petites équations que le calcul a fait d’étapes »
- **Ce que l’outil ne donne pas** — des bornes sur la taille ni sur le temps des machines booléennes ; des bornes pour des problèmes à entrées booléennes, car un ensemble fini de 2ⁿ points n’a que 2ⁿ composantes, ce qui ne donne qu’une borne en O(n) `[Inférence]` ; des bornes au-delà du logarithme du nombre de composantes (ou, depuis Yao, des nombres de Betti) ; une borne exponentielle pour le sac à dos réel, puisqu’une profondeur O(n⁵) suffit (théorème 14.11)
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé (aucune source consultée ne se prononce. `[Inférence]` Le modèle est un modèle concret sur les réels, sans oracle, et l’argument ne porte pas sur des fonctions booléennes, ce qui rend les deux premières barrières probablement sans objet ; à confirmer)

## Comment la preuve marche

1. Modèle (définition 14.8, p. 14.4 à 14.5) : un arbre binaire dont chaque nœud de calcul pose y_v = y_u ∘ y_w avec ∘ ∈ {+, −, ×, ÷, √}, et chaque nœud de branchement teste y_u = 0, y_u ≥ 0 ou y_u ≤ 0. Dans la convention d’Arora et Barak, + et − sont gratuits ; ×, ÷ et √ coûtent une unité.
2. Une feuille, un système (lemme 14.16) : on associe une variable y_j à chaque nœud du chemin et une équation de degré au plus 2 à chaque nœud, par exemple y_v·y_w − y_u = 0 pour une division. Les points qui atteignent la feuille sont la projection sur ℝⁿ des solutions de ce système. L’astuce de Rabinovitch élimine les contraintes ≠.
3. Topologie (théorème 14.18) : le système d’une feuille, en n + d variables et de degré 2, a au plus 2·3^{n+d−1} ≤ 3^{n+d} composantes connexes (p. 14.8).
4. Projection : la projection d’un ensemble peut fusionner des composantes, jamais en créer (figure 14.3).
5. Somme : W est réunion des ensembles des feuilles acceptantes, donc #(W) ≤ 2^d·3^{n+d}, d’où d ≥ log #(W) − O(n). Le même calcul vaut pour le complémentaire.
6. Application (théorème 14.14) : l’ensemble des n-uplets de réels deux à deux distincts a au moins n! composantes, une par ordre, car passer d’un ordre à un autre force une différence x_i − x_j à s’annuler (valeurs intermédiaires). D’où Ω(n log n) pour la distinction des éléments, et l’optimalité du tri pour ce problème dans ce modèle.

## Travaux antérieurs employés

Liste établie d’après la preuve d’Arora et Barak et le rappel historique de Gabrielov et Vorobjov (§ 1). Les notes du chapitre 14 d’Arora et Barak sont vides dans ce brouillon, et la bibliographie de Ben-Or n’a pas été lue.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| J. Milnor, *On the Betti numbers of real varieties* | 1964 | Borne sur la somme des nombres de Betti d’une variété algébrique réelle, d’où la borne sur les composantes (théorème 14.18) | à verser |
| R. Thom, *Sur l’homologie des variétés algébriques réelles* | 1965 | Borne indépendante du même type | à verser |
| I. G. Petrovskii et O. A. Oleinik, *On the topology of real algebraic surfaces* | 1949 | Première borne de ce type, citée par Gabrielov et Vorobjov (remarque 2.2) avec Milnor et Thom | à verser |
| J. M. Steele et A. C. Yao, *Lower bounds for algebraic decision trees* | 1982 | Même méthode pour les arbres de décision dont les tests sont de degré borné, sans opérations `[de mémoire]` | à verser |
| D. Dobkin et R. J. Lipton, arbres de décision linéaires | 1979 | Cas où les tests sont linéaires `[de mémoire]` | non versé : cas particulier |

## Ce qui avait échoué avant

- **Tests de degré non borné.** `[Inférence]` Les bornes par comptage de composantes existaient pour des tests de degré fixé (Steele et Yao, `[de mémoire]`). Dans un arbre de calcul, le degré des polynômes testés croît exponentiellement avec la profondeur, ce qui rend inutilisable la borne de Milnor appliquée aux tests eux-mêmes. Le passage par une variable auxiliaire par nœud lève ce point.
- **Bornes booléennes.** Arora et Barak opposent ces modèles aux circuits booléens, pour lesquels les bornes inférieures se sont montrées très difficiles (p. 14.1 et 14.2). Ce n’est pas un échec de la méthode, c’est sa raison d’être : elle s’appuie sur la topologie du continu.

## Ce qui se transporte et ce qui ne se transporte pas

- **Se transporte** : le schéma « une feuille = un ensemble de complexité bornée ; une quantité additive sur les feuilles ; une valeur élevée de cette quantité pour l’ensemble cible ». Yao (1997) remplace le nombre de composantes par la somme des nombres de Betti de Borel–Moore, pour des ensembles bornés localement fermés. Gabrielov et Vorobjov (2015) minorent la hauteur d’un arbre qui décide un ensemble semi-algébrique par le logarithme de son m-ième nombre de Betti divisé par m + 1, sans hypothèse de fermeture locale, et donnent une variante par le nombre de Betti d’une projection (résumé) ; ils en tirent des bornes pour des problèmes précis, dont, d’après mes notes de lecture, Ω(n log m) pour un problème de parité d’entiers.
- **Ne se transporte pas** : la quantité topologique n’a de sens que sur un domaine continu. Sur {0,1}ⁿ, tous les ensembles sont finis et la borne tombe à O(n) `[Inférence]`. La profondeur se transporte mal en taille : un arbre peu profond peut être de taille exponentielle (Arora et Barak, p. 14.5).
- `[Inférence]` Pour le carnet, ce cas montre une transformation qui a réussi : un invariant du continu, compté sur les feuilles, borne la complexité. Il montre aussi sa limite exacte, la nature discrète des entrées booléennes. Un transport vers les circuits booléens demanderait un plongement des entrées dans un espace continu où l’ensemble des « oui » garde une topologie riche, ce qu’aucune source consultée ne propose.

## Sources

- S. Arora et B. Barak, *Computational Complexity: A Modern Approach*, brouillon web du 8 janvier 2007, chapitre 14, introduction et section 14.2 : définition 14.8, exemples 14.9 et 14.10, théorèmes 14.11, 14.14, 14.15 et 14.18, lemme 14.16, remarque 14.19, preuve du théorème 14.15, p. 14.1 à 14.8 (p. 255 à 262 de la numérotation continue) `[lu]` (PDF de la bibliothèque du carnet, extraction de texte).
- A. Gabrielov et N. Vorobjov, « On topological lower bounds for algebraic computation trees », [arXiv 1502.04341](https://arxiv.org/abs/1502.04341), résumé, § 1, remarque 2.2 `[lu]` (version HTML ar5iv, lecture en ligne).
- M. Ben-Or, « Lower bounds for algebraic computation trees », *STOC 1983*, p. 80-86, doi:10.1145/800061.808735 `[résumé seulement]` (par Arora et Barak, et Gabrielov et Vorobjov).
- J. Milnor, « On the Betti numbers of real varieties », *Proceedings of the AMS* 15, 1964, p. 275-280 `[de mémoire]` (page de l’éditeur refusée à la lecture automatique).
- R. Thom 1965 ; I. G. Petrovskii et O. A. Oleinik 1949 ; A. C. Yao, « Decision tree complexity and Betti numbers », *JCSS* 55, 1997, p. 36-43 `[résumé seulement]`, par Gabrielov et Vorobjov.
- J. M. Steele et A. C. Yao 1982 ; D. Dobkin et R. J. Lipton 1979 `[de mémoire]`.

## Ce que le carnet savait déjà

- `python3 -B memoire.py mots "Ben-Or"` : aucune fiche ne contient le mot ; les plus proches par mots rares sont des familles de la veille OpenAI sans rapport et la [[2 - Constatations du laboratoire/2026-12-01-resolution-maexp-hors-de-ppoly|résolution MA_EXP hors de P/poly]]. `"Milnor"` : familles 064, 009, 059, 256, 358, 249, 262, qui citent un autre Milnor (nombre de Milnor des singularités) ou d’autres travaux. `"composantes connexes"` et `"arbre de décision algébrique"` : aucune fiche sur ces modèles.
- `mots_sens.py` sur « borne inférieure pour un arbre de calcul algébrique par le nombre de composantes connexes » : la parité par groupes de portes (fiche 49), [[1 - Fiches de fond/08-comptage-bornes|comptage et bornes]], le surcoût des composantes XOR, la famille 109, le blocage de la partie multilinéaire ; aucune ne traite d’arbres de calcul sur les réels.
- Bilan : le carnet ne contenait rien sur Ben-Or, sur Milnor et Thom au sens de la géométrie réelle, ni sur les bornes topologiques. Aucune fiche de résolution n’existait. La fiche [[1 - Fiches de fond/08-comptage-bornes|comptage et bornes]] est la plus proche par la famille de méthodes.

## Autres questions

**Pourquoi la projection ne peut-elle pas augmenter le nombre de morceaux ?** Parce que l’image d’un ensemble connexe par une application continue est connexe. Chaque morceau de l’ensemble des solutions se projette donc dans un seul morceau de son image.

## Liaisons

- compare : [[1 - Fiches de fond/08-comptage-bornes|Du comptage de solutions à une borne pour un langage de temps exponentiel]] (compare une borne inférieure par comptage d'un invariant topologique sur les feuilles aux bornes par comptage de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-03-resolution-arbres-algebriques-par-les-composantes-connexes.md`](../../../fiches/2026-12-03-resolution-arbres-algebriques-par-les-composantes-connexes.md)
