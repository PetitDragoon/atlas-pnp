# CYC-0097 · Que voit une évaluation hors du cube d'un prolongement idempotent masqué, et quelle est l'erreur optimale à q évaluations en boîte noire ?

## Question

On prolonge une fonction booléenne f hors du cube, dans un semi-anneau où 1 ⊕ 1 = 1, par une formule fixée f̂ (définie plus bas). On n'accède à f que par des évaluations de f̂ en des points quelconques. On demande ce qu'une évaluation apprend sur f, et ce que q évaluations permettent de décider.

1. **Indices distingués par un point.** Pour z fixé, soit D(z) l'ensemble des a tels que G_a(z) ≠ H(z). Donner la meilleure majoration de |D(z)| dans chacun des cas suivants, et dire si elle est atteinte :
   - (a) l'ordre naturel de S est total ;
   - (b) K morphismes de S vers des semi-anneaux idempotents totalement ordonnés séparent les points de S ;
   - (c) S est fini, sans autre hypothèse ;
   - (d) S est quelconque : exprimer la borne par un invariant de S.
2. **Ce que vaut une évaluation.** Pour f quelconque et z fixé :
   - de quelles valeurs de f la valeur f̂(z) dépend-elle ?
   - peut-on déterminer ces valeurs utiles sans interroger f, et à quel coût en opérations de S et en tests d'égalité ?
   - quel est le nombre exact de requêtes à f nécessaires, au pire cas déterministe, pour calculer f̂(z) ?
   - la valeur f̂(z) détermine-t-elle toujours f sur les indices dont elle dépend ?
3. **Erreur optimale de la décision.** Un algorithme adaptatif et aléatoire fait au plus q évaluations de f̂, en des points d'un ensemble 𝒵 de points autorisés. Il doit distinguer f ≡ 0 des fonctions δ_a (un seul témoin a, inconnu).
   - Donner la plus petite erreur possible au pire cas, exactement si possible, sinon par le meilleur encadrement.
   - Dire si un seul paramètre numérique de la famille des ensembles D(z), z ∈ 𝒵, suffit à déterminer cette erreur. Si cela dépend d'une hypothèse sur 𝒵, la donner, avec un contre-exemple quand elle manque.
   - Dire ce que l'adaptativité et l'aléa apportent.
4. **Restitution du témoin.** Même cadre, mais l'algorithme doit rendre a sur δ_a et « aucun » sur f ≡ 0. Donner la plus petite erreur possible. Dire si elle coïncide avec celle de la question 3, et sinon ce qui les sépare.
5. **Version interactive.** Un vérificateur accède à g ∈ {H} ∪ {G_a} par au plus q évaluations et dialogue avec un prouveur sur l'affirmation « ⊕_w g(w) = 0 ». Décrire l'ensemble des couples (complétude c, erreur de sûreté s) réalisables. Dire ce que le prouveur et le nombre de tours apportent.
6. **Extension à 3-SAT.** Pour une formule F, avec les objets P_F, Q_F et G_F définis plus bas :
   - ces objets ont-ils des circuits de taille polynomiale, constructibles depuis F ?
   - quelle est la relation exacte entre la satisfaisabilité de F et l'identité G_F = H ?
   - que certifie un point z où G_F(z) ≠ H(z) ? Peut-on en extraire une affectation satisfaisante, sous quelles hypothèses sur S, et à quel coût ?
7. **Nécessité des ingrédients.** Que deviennent les réponses aux questions 1 à 3 :
   - si l'on retire le masque H (prolongement ⊕_{f(a)=1} u_a) ;
   - si l'on retire les carrés (prolongement H ⊕ ⊕_{f(a)=1} u_a) ;
   - si l'addition de S n'est pas idempotente ?

## Objets et conventions

**Semi-anneau.** S = (S, ⊕, ⊗, 0, 1) est un semi-anneau commutatif, avec 0 ≠ 1, 0 absorbant, et x ⊕ x = x pour tout x. Son ordre naturel est x ≤ y quand x ⊕ y = y. Une somme vide vaut 0, un produit vide vaut 1. Un morphisme respecte ⊕ et ⊗.

**Entrées à deux rails.** Pour n ≥ 0, il y a 2n entrées Z_{i,0} et Z_{i,1}, i = 1, …, n. Un point est un z ∈ S²ⁿ. Pour a ∈ {0,1}ⁿ, on pose

  u_a = ⊗_{i=1}^{n} Z_{i,aᵢ}.

**Masque et prolongement.** On note N = 2ⁿ.

  H = ⊕_{a≠b} u_a ⊗ u_b (somme sur les couples ordonnés d'indices distincts),

  f̂ = H ⊕ ⊕_{a : f(a)=1} u_a ⊗ u_a, pour f : {0,1}ⁿ → {0,1},

  G_a = H ⊕ u_a ⊗ u_a, c'est-à-dire f̂ pour f = δ_a (δ_a vaut 1 en a seulement).

**Points cohérents.** À w ∈ {0,1}ⁿ correspond le point cohérent où Z_{i,c} = [wᵢ = c]. La somme booléenne d'un polynôme g est ⊕_w g(w), prise sur les points cohérents.

**Modèle de requêtes (questions 2 à 5).**
- Une requête à f donne f(a) pour un a choisi.
- Une évaluation donne f̂(z) ∈ S pour un z ∈ 𝒵 choisi, où 𝒵 ⊆ S²ⁿ est l'ensemble des points autorisés. L'algorithme connaît S, n et H, pas f. Le calcul entre deux évaluations est libre et n'est pas compté.
- L'erreur d'un algorithme de décision est le maximum, sur f ≡ 0 et sur les N fonctions δ_a, de la probabilité d'une réponse fausse. Pour la restitution, la réponse juste est « aucun » sur f ≡ 0 et a sur δ_a.
- Version interactive : le vérificateur est probabiliste et fait au plus q évaluations de g. Le prouveur est sans borne de calcul et connaît g. La complétude est c s'il existe un prouveur qui fait accepter g = H avec probabilité ≥ c. L'erreur de sûreté est s si, pour tout a et tout prouveur, g = G_a est accepté avec probabilité ≤ s.

**3-SAT (question 6).** F est une formule en forme normale conjonctive, à clauses d'au plus trois littéraux. Les clauses répétées, les variables répétées dans une clause, les polarités opposées et la clause vide sont permises. F a r occurrences de variables et v variables. On attribue un bit à chaque occurrence, qui code la valeur de la variable à cette occurrence, et l'on prend n = r.
- A_F est l'ensemble des affectations des r bits où toutes les occurrences d'une même variable ont la même valeur.
- B_F est l'ensemble des affectations des r bits où chaque clause contient une occurrence dont le bit rend son littéral vrai (bit 1 pour un littéral positif, bit 0 pour un littéral négatif).
- P_F = ⊕_{a∈A_F} u_a, Q_F = ⊕_{b∈B_F} u_b, G_F = H ⊕ P_F ⊗ Q_F.

**Semi-anneaux témoins.**
- 𝔹 = ({0, 1}, ou, et).
- C₃ : la chaîne à trois éléments 0 < m < 1, avec ⊕ = max et ⊗ = min.
- ℤ_max : (ℤ ∪ {−∞}, max, +), de zéro −∞ et d'unité 0.
- 𝔹² : le produit de deux copies de 𝔹.
- Λ = 𝔹[ε]/(ε²) : quatre éléments 0, 1, ε, 1 ⊕ ε, avec ε ⊗ ε = 0.
- Π₃ : les plats affines de 𝔽₃, soit ∅, {0}, {1}, {2} et 𝔽₃. La somme est le plus petit plat contenant la réunion. Le produit est la somme de Minkowski, avec ∅ absorbant. Le zéro est ∅, l'unité {0}.
- 𝒫(ℤ₃) : les parties de ℤ/3ℤ, avec la réunion pour somme et la somme de Minkowski pour produit.

## Ce qui compterait comme réponse

- **Pour chaque question :** un énoncé avec ses hypothèses exactes et une preuve, ou un contre-exemple vérifié. Une borne se donne avec un exemple qui l'atteint, ou avec la mention qu'on ne sait pas si elle est atteinte.
- **Pour la question 3 :** une minoration valable pour tout algorithme adaptatif et aléatoire, et une stratégie qui l'atteint. Un encadrement non serré est une réponse partielle, à signaler comme telle.
- **Valeurs exactes sur les témoins**, par énumération exhaustive de tous les points, pour n = 1 et n = 2 :
  - le maximum de |D(z)| dans chacun des six semi-anneaux finis ci-dessus (𝔹, C₃, 𝔹², Λ, Π₃, 𝒫(ℤ₃)) ;
  - l'erreur optimale de la décision et celle de la restitution, pour 𝒵 = S²ⁿ et q = 1, 2, 3, comme nombres rationnels exacts ;
  - dans ℤ_max, une description exacte des points z où D(z) n'est pas vide.

  Ces valeurs servent de témoin et ne remplacent pas une preuve.
- **Pour la question 6 :** l'énoncé doit rester juste sur la formule vide, la clause vide, une clause tautologique, une variable répétée dans une clause et des clauses répétées.

## Hors du périmètre

- Un vérificateur qui lit la description du circuit, sauf comme remarque sur la limite des réponses.
- Les requêtes quantiques.
- Les conséquences pour P contre NP.
- Le coût en bits des éléments de S, sauf comme remarque sur la portée des réponses.
