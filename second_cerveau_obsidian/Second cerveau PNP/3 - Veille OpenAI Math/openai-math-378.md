---
aliases:
  - "Famille 378 — Compter les solutions de SAT et conserver leur multiplicité après projection"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-378/README.md"
---

# Famille 378 — Compter les solutions de SAT et conserver leur multiplicité après projection

Statut — Prépublication d’OpenAI, portée de la formalisation relue, test de transfert reproduit par énumération.  
Relevé — 2026-11-28  
Mots-clés — OpenAI, famille 378, #SAT, 3-SAT, ETH, espace polynomial, contraction de tenseurs, multiplicité, circuits booléens, CYC-0038  
Concepts — comptage, decision, compression, asymptotique, borne, transfert, verification
Repasse — 2026-12-03, GPT (repasse complète, lot 51)

## Questions et réponses

**Comment compter exactement tous les choix qui satisfont une formule à clauses courtes sans examiner un à un tous les choix possibles ?** À largeur fixée, le manuscrit annonce un comptage déterministe en temps sous-exponentiel en nombre de variables, à un facteur polynomial près, et en espace polynomial. Les branches ont des ensembles de solutions disjoints et les variables déclarées mais absentes gardent leur multiplicité.

**Quelle garantie le manuscrit annonce-t-il pour le comptage exact de SAT à largeur de clause fixée ?** Pour $n$ variables déclarées et $m$ clauses de largeur au plus $k$ fixé, le temps annoncé est $(n+m)^{O_k(1)}2^{o(n)}$ et l’espace polynomial. Le compte inclut les variables déclarées absentes des clauses. Sa positivité décide la satisfaisabilité.

**Pourquoi la projection existentielle du bloc gardé fait-elle passer le compte de 12 à 8 ?** Elle donne un poids un à chaque mot de ports admissible, alors que certains ont deux prolongements privés. Si les privés du bloc et du contexte sont disjoints à ports fixés, sommer les produits de leurs nombres de prolongements pour chaque mot redonne 12.

## En mots simples

Quand on partage une formule en plusieurs cas, une même solution risque de se retrouver dans deux comptes. Le découpage choisi range chaque solution dans un seul cas. Dans chaque cas, les contraintes sont écrites sous forme de tables que l’on combine pour compter les choix compatibles. Chaque variable déclarée qui ne figure dans aucune contrainte double encore le résultat.

## Ce qui a débloqué

- **Familles** — décomposition, algébrisation
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Partager les modèles en feuilles disjointes, puis traduire le comptage des feuilles en contractions de réseaux.
- **Sphère d’accueil** — algèbre
- **Outil** — Ramener chaque feuille à des systèmes polynomiaux creux au moyen de tests de parité. — ancrage : « Des tests de parité ramènent le comptage d’une feuille à des systèmes polynomiaux creux dont les réseaux utilisent $O_k(n\log\log n)$ fils. »
- **Hypothèse qui rend l’outil applicable** — La largeur maximale des clauses est fixée avant le choix de l’algorithme. — ancrage : « La largeur maximale $k\ge2$ est fixée avant de choisir l’algorithme. »
- **Forme d’obstacle levé** — Conserver chaque solution une fois dans une décomposition qui s’applique aussi aux formules denses. — ancrage : « À densité quelconque, la sparsification partage les modèles en feuilles disjointes. »
- **Ce que l’outil ne donne pas** — La borne supérieure annoncée pour la contraction à densité bornée dépasse tout polynôme en la taille de l’entrée. Le remplacement local par une table pondérée demande aussi de trouver les blocs et de borner le coût de leurs combinaisons.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

**[Source]** La famille 378 contient un manuscrit, *The Exponential Time Hypothesis is False*, daté du 17 octobre 2026 et révisé le 25 octobre. Le théorème 1.1 donne un algorithme déterministe qui compte exactement les affectations satisfaisantes à largeur de clause fixée. Tester si le résultat est positif décide en particulier 3-SAT en temps sous-exponentiel, à un facteur polynomial en la taille de la formule près. Les auteurs en déduisent la réfutation d’ETH. [Catalogue, entrée 378](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/CONTENTS.md#L9154-L9163) · [Manuscrit, p. 1–2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf)

## Trois bornes et leurs hypothèses

**[Source]** Le manuscrit compte les affectations des $n$ variables **déclarées**, y compris celles qui n’apparaissent dans aucune des $m$ clauses. La largeur maximale $k\ge2$ est fixée avant de choisir l’algorithme. Les deux premières lignes du tableau sont les garanties d’un même algorithme pour $n\ge20$. Les tailles inférieures se traitent par énumération. Dans la troisième ligne, $L$ est la longueur en bits de l’encodage canonique de la formule. [Théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/main_full_version.tex#L54-L94) · [Proposition 6.4 et petites tailles](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/main_full_version.tex#L3567-L3584) · [Notice Lean](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/378.md)

| [Source] Entrées et méthode | Temps | Espace |
|---|---|---|
| Toute densité, contraction | $(n+m)^{O_k(1)}2^{O_k(n\log\log n/\sqrt{\log n})}$ opérations binaires | $(n+m)^{O_k(1)}$ bits |
| $m\le Dn$ pour une constante $D>0$, contraction | $(n+m)^{O_{k,D}(1)}2^{O_{k,D}(n/\sqrt{\log n})}$ opérations binaires | $(n+m)^{O_k(1)}$ bits |
| Largeur au plus $k$, machine décrite dans la notice Lean | $(L+1)^{O_k(1)}2^{O_k(n(\log\log n)^2/\sqrt{\log n})}$ pas | $(L+1)^{O_k(1)}$ cases visitées, sur l’ensemble des rubans et à tout préfixe d’exécution |

**[Source]** À densité bornée, chaque clause apporte sa table de vérité et les copies d’une même variable sont reliées par des contraintes d’égalité. Une affectation des variables présentes détermine tous les bits de ces égalités. La somme des produits des entrées de tables compte ainsi chaque modèle une fois. On multiplie par $2^u$ pour les $u$ variables déclarées inutilisées. Le plus petit résidu positif ou nul modulo $2^{n+1}$ restitue le compte entier, compris entre zéro et $2^n$. Une clause vide donne zéro et une formule sans clause donne $2^n$. À densité quelconque, la sparsification partage les modèles en feuilles disjointes. Des tests de parité ramènent le comptage d’une feuille à des systèmes polynomiaux creux dont les réseaux utilisent $O_k(n\log\log n)$ fils. Le lemme 6.3, p. 43, précise « The input count is the sum of the leaf counts. » [Annexe D.1–D.3, p. 53–57](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-reduction.tex)

**[Source]** Le corollaire 1.4 donne un langage $W\in\mathrm E^{\mathrm{NP}}$ et une constante $c>0$ tels que $C_W(t)>ct\sqrt{\log t}$ pour une infinité de longueurs $t$. La taille compte les portes hors entrée, avec au plus deux entrées par porte et réutilisation libre des sorties. L’annexe C.1 code la violation d’une clause par un circuit candidat en une 3-CNF d’au plus $5V$ clauses sur $V$ variables. Le solveur à densité bornée est assez rapide pour contredire la hiérarchie de temps non déterministe si les petits circuits candidats existent à toute longueur assez grande. $\mathrm E^{\mathrm{NP}}$ autorise $2^{O(t)}$ pas et un oracle NP. [Corollaire 1.4, p. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/main_full_version.tex#L179-L193) · [Démonstration, p. 51–52](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/build/quantitative-circuits.tex) · [[1 - Fiches de fond/08-comptage-bornes|Fiche 08 du carnet]]

## Test de transfert sur le bloc gardé de CYC-0038

**[Source locale]** CYC-0038 remplace un bloc à six configurations de bord admises par la relation $x_1\lor(x_2=x_3)$. Le cycle a vérifié l’existence de prolongements pour chaque mot public. Pour conserver le compte de la formule, il faut savoir combien de prolongements privés correspondent à chaque mot. [Énoncé de CYC-0038](../../../laboratoire/01_PROBLEM/cycle-0038/spec.md) · [[1 - Fiches de fond/62-composantes-privees-et-projection-par-resolution|Fiche 62 sur la projection]] · [[1 - Fiches de fond/26-recurrence-tests-et-largeur|Fiche 26 sur la fusion des comptes]]

**[Inférence testée]** J’ai construit la variante `variante(3, 3, "etat")`, avec trois ports, trois couples privés dans l’anneau et une copie extérieure d’un état XOR. Pour les 27 clauses initiales, j’ai énuméré les $2^{13}=8\,192$ affectations. Pour les 16 clauses après projection, j’ai énuméré les affectations des sept variables conservées. Les huit colonnes suivent l’ordre lexicographique des ports $x_1x_2x_3$. Les lignes du bloc et du contexte ont été recomptées séparément, en laissant libres leurs variables privées respectives. [Générateur de la variante](../../../laboratoire/07_EXPERIMENTS/CYC-0038/instances.py) · [Construction de l’anneau](../../../laboratoire/07_EXPERIMENTS/CYC-0033/cycle_xor.py) · [Deux attaches](../../../laboratoire/07_EXPERIMENTS/CYC-0036/mesures.py)

| [Inférence testée] Nombre de prolongements | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Bloc seul $b$ | 1 | 0 | 0 | 1 | 2 | 2 | 2 | 2 |
| Contexte seul $h$ | 2 | 0 | 0 | 2 | 0 | 2 | 2 | 0 |
| Formule brute | 2 | 0 | 0 | 2 | 0 | 4 | 4 | 0 |
| Contexte avec projection existentielle | 2 | 0 | 0 | 2 | 0 | 2 | 2 | 0 |

**[Inférence]** Les quatre mots publics admis sont identiques. Le compte total passe de **12 à 8**. Pour des privés disjoints une fois les ports $p$ fixés, chaque prolongement du bloc se combine avec chacun des prolongements du contexte. La formule correcte est donc $\#F=\sum_p b(p)h(p)$, qui redonne **12**. Sur l’anneau intact à $r$ couples, on peut même lire le poids sur ses clauses. Si $x_1=0$, les implications en cycle rendent tous les sites égaux et les deux attaches imposent $x_2=x_3$, d’où un prolongement quand cette égalité tient. Si $x_1=1$, ces implications disparaissent. Deux sites sont fixés et les $r-2$ autres sont libres, d’où $2^{r-2}$ prolongements. L’énumération a vérifié $r=3$. Le cas général est ici une déduction de la construction, sans nouvel audit de cycle. [Clauses de l’anneau](../../../laboratoire/07_EXPERIMENTS/CYC-0033/cycle_xor.py) · [Garantie et limites de la découverte](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0038.md)

**[Inférence] Verdict pour P contre NP.** Le remplacement booléen seul échoue comme réduction conservant le nombre de modèles. La table pondérée suffit pour le comptage de ce bloc séparé. Pour en déduire une décision polynomiale de toute 3-CNF, il manque une méthode uniforme qui découvre les blocs nécessaires et borne par un polynôme le coût total de construction, des produits et des sommes, y compris sur les formules sans cet anneau. L’exposant $n/\sqrt{\log n}$ reste lui-même asymptotiquement supérieur à tout multiple de $\log n$ sur les entrées de densité bornée. Dans l’autre direction, le corollaire sur les circuits fournit un minorant superlinéaire dans $\mathrm E^{\mathrm{NP}}$. Une séparation par cette voie demanderait un langage de NP de complexité en circuits superpolynomiale. [[1 - Fiches de fond/11-sat-sous-exponentiel|Fiche 11 sur ETH]] · [[1 - Fiches de fond/14-limites-compression|Fiche 14 sur les limites de modes d’évaluation particuliers]]

## Étendue du contrôle

**[Contrôle effectué]** Le catalogue a été lu jusqu’à l’entrée suivante. Les corollaires sur Max-SAT, les graphes et l’inversion locale appartiennent au même manuscrit et restent hors du test de transfert. Lecture ciblée du TeX de l’introduction, de la proposition 6.4 et des annexes C.1 et D. Les pages imprimées 2, 3, 52, 53, 54 et 57 du PDF de 67 pages ont été rendues à 200 ppp et comparées visuellement aux passages utilisés. Le test local est une énumération directe. Le solveur asymptotique du manuscrit n’a pas été exécuté.

**[Contrôle effectué]** Le manifeste, la notice, le type de `exact_count_and_sat` et son fichier de preuve ont été consultés. Le `sorry` du fichier comparateur marque la cible. Le manifeste désigne pour la preuve `SqrtLogSpace/Final.lean`, qui invoque des résultats importés. Aucune recompilation Lean ni vérification transitive des imports n’a été effectuée pour cette fiche. Les deux exposants affinés par contraction et le corollaire quantitatif sur les circuits relèvent du manuscrit. [Comparateur](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/SubexponentialSAT.lean) · [Déclaration de la preuve](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/Algorithms/SubexponentialSAT/SqrtLogSpace/Final.lean#L74-L102) · [Manifeste](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml#L1827-L1829)

**[Contrôle du 29 novembre 2026]** Lecture de l’énoncé Lean par la direction, sans recompilation. L’énoncé de référence (`ComparatorChallenges/SubexponentialSAT.lean`, 220 lignes, Mathlib seule) dit bien qu’une machine unique, choisie pour chaque largeur k ≥ 2, compte exactement les solutions en temps sous-exponentiel et en espace polynomial, sans promesse de densité ni oracle. Le théorème démontré (`SqrtLogSpace/Final.lean`) a le même énoncé ; ses 35 définitions sont identiques à celles de la référence. Dans les 3 977 fichiers du développement (710 320 lignes), aucun `sorry`, aucun axiome ajouté, aucun `native_decide` ; la configuration du dépôt n’autorise que `propext`, `Quot.sound` et `Classical.choice`. La réfutation d’ETH elle-même n’est pas un énoncé Lean : elle s’en déduit hors machine. Une recompilation locale a été lancée puis arrêtée à la demande de l’auteur du carnet (234 modules compilés sur environ 2 560) : compilation présumée par l’éditeur, non rejouée.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit révisé le 25 octobre 2026, ses §§ 1 et 3–6 et ses annexes B–D. Les emprunts du comptage, de la contraction et du corollaire sur les circuits figurent ci-dessous. [Manuscrit et références](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf)

La [liste complète des 29 travaux](../../../laboratoire/02_LITERATURE/eth-deformation-interpolation-travaux-anterieurs.md) est commune à cette famille et à la fiche de résolution sur le même manuscrit.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Holger Dell, Thore Husfeldt, Dániel Marx, Nina Taslaman et Martin Wahlén, *Exponential Time Complexity of the Permanent and the Tutte Polynomial* | 2014 | M1 [DHM+14] · Réduction à densité bornée et annexe de sparsification. Le branchement disjoint conserve le compte exact. | à verser |
| Chris Calabro, Russell Impagliazzo et Ramamohan Paturi, *A Duality between Clause Width and Clause Density for SAT* | 2006 | M1 [CIP06] · Réduction générale et annexe de sparsification. Le décompte des insertions borne quantitativement la taille de l’arbre. | [[1 - Fiches de fond/68-sparsification-partition-et-recouvrement\|Fiche 68, sparsification]] |
| Michael Sipser et Daniel A. Spielman, *Expander Codes* | 1996 | M1 [SS96] · Construction des tests de parité. L’expansion du graphe et la distance du code local forcent un grand support des violations résiduelles. | à verser |
| Prabhakar Raghavan, *Probabilistic Construction of Deterministic Algorithms: Approximating Packing Integer Programs* | 1988 | M1 [Rag88] · Choix des tests complémentaires et annexe D. Des espérances conditionnelles déterminisent des choix dont la moyenne est contrôlée. | à verser |
| Richard Beigel et Jun Tarui, *On ACC* | 1994 | M1 [BT94] · Lemme sur l’indicatrice de parité. Le complément du polynôme d’amplification du module détecte les valeurs paires. | à verser |
| Joachim von zur Gathen et Jürgen Gerhard, *Modern Computer Algebra* | 2013 | M1 [vzGG13] · Annexe D. Le calcul dans les séries tronquées et l’interpolation multipoint permettent la contraction aux précisions requises. | à verser |
| Ryan Williams, *Improving Exhaustive Search Implies Superpolynomial Lower Bounds* | 2013 | M1 [Wil13] · Corollaires sur les circuits. L’implication du théorème 6.1 et l’argument des circuits témoins convertissent l’accélération en borne. | à verser |
| Hamid Jahanjou, Eric Miles et Emanuele Viola, *Local Reductions* | 2013 | M1 [JMV13] · Annexe sur les circuits. La réduction locale fournit le décodeur des clauses indexées avec peu de bits d’entrée par sortie. | à verser |
| Stanislav Žák, *A Turing Machine Time Hierarchy* | 1983 | M1 [Žák83] · Même annexe. La hiérarchie en temps non déterministe fournit le langage unaire qui interdit la simulation trop rapide. | à verser |

## Liaisons

- éprouve : [[1 - Fiches de fond/62-composantes-privees-et-projection-par-resolution|Retrouver le bloc gardé quand le contexte contient des binaires]] (teste la multiplicité des prolongements lors du remplacement étudié dans)

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-378/README.md`](../../../fiches/openai-math-378/README.md)
