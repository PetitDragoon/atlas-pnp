# CYC-0074 · Audit

**Verdict.** Aucune erreur trouvée dans les maillons (i) à (v) ni dans la frontière de l'énoncé corrigé (`formalisation`). **Niveau recommandé : 3**, sous les deux acquis de CYC-0073 (dureté du problème général ; critère de parité équivalent à (B)), que je n'ai pas rejoués. **Décision : poursuivre** (clore le théorème ; traiter les réserves ci-dessous avant toute revendication de nouveauté). Aucune divergence avec l'expérience de la direction. Rien n'est conclu sur P contre NP.

Code entièrement neuf, entiers exacts, en mémoire (5 s). `deux_faces.py` ni importé, ni recopié, ni lu.

## Maillon par maillon

| Maillon | Statut | Raison |
|---|---|---|
| (i) fenêtre = deux clauses | redémontré | NAE(a,b,c) ⇔ (a∨b∨c)∧(¬a∨¬b∨¬c) ; toute position est lue, aucune variable isolée. |
| (i) croisement, logique | recalculé | 14 variables, 36 clauses, 2¹⁴ affectations : une extension par entrée, x′ = x, y′ = y. |
| (i) croisement, planéité | redémontré + recalculé | Les quatre triangles du XOR sont deux à deux d'intérieurs disjoints (axe séparateur, entiers) ; x, y, z sont sommets stricts de l'enveloppe, h est intérieur. Les trois secteurs sont disjoints ; w n'est qu'un sommet commun, atteint par chaque XOR dans son secteur. Les clauses binaires ne sont complétées qu'en (iii), une position par lecture : l'incidence plane est inchangée. |
| (i) routage en O(E²) | seulement lu | Argument standard, plausible, non exécuté. |
| (ii) contour | redémontré | Les arcs auxiliaires ne coupent aucune incidence ; le voisinage mince de l'arbre coupe chacune une fois, au ras de la variable ; les égalités restent dans le disque de leur variable ; Σ(r − 1) = m − v₊. Lecture double : une seule incidence. Composantes : concaténation licite, le non-croisement étant invariant par coupure. |
| (iii) parités, non-croisement | redémontré + recalculé | n = 4v + sd vérifié ; (B) vrai à d = 2, 4, 6, 12 sur mes cinq sources, faux à d = 3, fermeture comprise (dernier H₁ sur …, 0). |
| (iv) contraction | redémontré + recalculé | Somme aux ports avec I à la place des s matrices étirées = nombre de modèles, sur les cinq sources. |
| (v) extraction | redémontré + recalculé | (U⁶ − I)(U¹² − 18U⁶ + I) = 0 exactement, annulateur sans carré donc U⁶ diagonalisable ; tr U⁶ = 20, U⁶ ≠ I, d'où q, q⁻¹, 1, 1. p₀ = −1, degré 2s + 1. |
| Frontière | redémontré + recalculé | Voir ci-dessous. |

## Valeurs obtenues

- Compteur bit à bit contre énumération : 250 instances, n de 5 à 12, 0 écart. Sans clause : 10, 20, 28, 78, 122 ; formule de Lucas exacte pour n de 5 à 29. Borne 2^(⌊n/2⌋−t) : 0 violation, deux parités.
- Compteur bit à bit = somme aux ports (puissances de U) à d = 2 et d = 6, sur chaque source.
- Extraction (modèles / valeur formelle / extraite) :

| Source | s | Appels | n max | Résultat |
|---|---|---|---|---|
| x dedans, ¬x dehors | 8 | 17 | 820 | 0 / 0 / 0 |
| Quatre clauses binaires sur x, y, deux par côté (insatisfaisable, **absente** de l'expérience) | 16 | 33 | 3 176 | 0 / 0 / 0 |
| Trois variables, lues des deux côtés, une unaire | 18 | 37 | 4 008 | 2 / 2 / 2 |
| Contour, dérivé à la main, de (x₁∨x₂)(¬x₁∨x₃)(¬x₂∨¬x₃) : six copies (**absente**) | 39 | 79 | 18 510 | 2 / 2 / 2 |
| Cinq variables, emboîtements, une isolée | 30 | 61 | 11 000 | 6 / 6 / 6 |

- La première ligne redonne les s, appels et taille de la direction. À d = 2, c'est le cercle du contradicteur (n = 20) ; son mot est valide ; compte réel 10 604, valeur formelle 0.
- Coefficients : 151 bits pour s = 8, 3 250 pour s = 39, compatible avec O((s+1)²).
- Départage non inversé des fils parallèles : (B) échoue à tout écart, l'extraction donne encore 0. Confirme le défaut signalé par la direction.
- Frontière : DP d'intervalles = maximum brut 120/120 ; inclusion-exclusion (bits fixés, reste à une page) = énumération 120/120, dont 106 cas avec h ≥ 1, h jusqu'à 3. Blocs de six, r de 1 à 5 : (B) vrai, r conflits disjoints, h = r, trace des blocs = compteur.

## Réserves

1. Ma règle d'ordre des copies (distances horaires décroissantes, départage inversé à l'autre extrémité) satisfait (B) sur cinq sources ; cela ne prouve pas que la règle géométrique du demi-cercle s'automatise sans faute.
2. Contour automatique et routage global : exécutés par personne ; deux contours dérivés à la main (K₃,₂, 6-cycle).
3. (B) est contrôlé par le critère de parité, pas par un test de planarité du graphe complet.
4. La complétude est de Turing ; la borne 2^h est une condition suffisante, sans seuil nécessaire.
5. Écart de procédure : un fichier temporaire créé puis supprimé dans le dossier de travail.

## Reste ouvert

Antériorité du résultat et de la frontière ; références non relues (Hunt et al., numéros 3.2 et 3.8 ; corollaire 4.3) ; script NetworkX de la section 7 ; aucun Lean.

## Révisions du registre

**C-454@2 — recevable.** Recalculé : parités paires (arités 2, 3, 4) avec la garde x₁ ∨ (x₂ = x₃) conservent la constante 0 et elle seule ; parité impaire ternaire avec la même garde conserve la constante 1 et elle seule ; les deux parités ensemble, ou la garde x₁ ∨ (x₂ ≠ x₃), ne conservent rien. Le neuvième verdict dépend donc des signes (audit CYC-0072, section 2, lue) : partage 9/4 ou 8/5 selon la lecture. « Candidat » est le statut juste. Les huit autres verdicts : seulement lus. Condition de réexamen : relever les huit relations de la fiche 61.

**C-455@2 — recevable.** Théorème publié : **seulement lu** (par un autre contexte). Traduction redémontrée : signe d'occurrence τ = ±1, valeur f = ±1, littéral vrai ⇔ τf = +1 ; « moitié vraie » ⇔ Στf = 0 au site ; arête négative ⇔ deux occurrences de même signe ; la parité est invariante par négation d'un site de degré pair. Recalculé : 26 928 instances exhaustives (un et deux sites de degré 4), 6 000 aléatoires (trois et quatre sites), 0 écart. Réserve : en degré 4 le nombre d'arêtes est pair, les deux conventions de signe coïncident ; une boucle sur un site de degré 2 tranche pour « même signe ». Convention et boucles de l'article à confirmer à la lecture.
