---
aliases:
  - "Le masque rend le prolongement idempotent muet · Consolidation de la proposition M et du théorème sur H et G_a"
origine: "laboratoire"
releve: "2026-12-15"
source: "fiches/2026-12-15-le-masque-rend-le-prolongement-idempotent-muet.md"
---

# Le masque rend le prolongement idempotent muet · Consolidation de la proposition M et du théorème sur H et G_a

Statut — Consolidation de la direction, demandée par l'auteur du carnet le 15 décembre 2026. Aucun cycle ouvert. Elle fait suite à la [[2 - Constatations du laboratoire/2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler|passe sur l'objet manquant]]. Les preuves du noyau ont été relues une fois, sans formalisation. Consolidé depuis par le cycle CYC-0097, clos au niveau 3 le 15 décembre 2026 : sept phrases de cette fiche ont été corrigées d'après son audit, et les énoncés audités sont au registre (C-560 à C-569) ; voir la [[2 - Constatations du laboratoire/2026-12-15-cycle-97-le-prolongement-masque-reste-muet-borne-affinee-et-restitution-exacte|fiche du cycle 97]]. Résultat local sur des lectures du calcul dans un semi-anneau idempotent, pas sur P contre NP.
Relevé — 2026-12-15
Mots-clés — Mission Floki, proposition M, semi-anneau idempotent, addition idempotente, ordre naturel, famille irrédondante, largeur d'un demi-treillis, sous-sommes, codage à deux rails, masque des termes croisés, prolongement d'une fonction booléenne, témoins visibles, préfixes, simulation par requêtes, boîte noire, épreuve de somme, Fortnow–Sipser, algébrisation, extension multiquadratique, Bloniarz–Hunt–Rosenkrantz, équivalence de formules, 3-SAT, extraction de témoin, scission, tropical tronqué, Lean, Mathlib, IdemCommSemiring
Concepts — barriere, oracles, transfert, borne, verification
Repasse — 2026-12-15, direction (Claude Opus), fiche écrite au format de la repasse

## Questions et réponses

**Si l'on prolonge une fonction booléenne hors du cube dans un monde où 1 + 1 = 1, une évaluation en un point quelconque en dit-elle plus long que quelques valeurs de la fonction ?** Non, pourvu qu'on prolonge avec le bon masque. Une évaluation ne voit qu'un petit nombre de témoins, au plus la largeur du semi-anneau, et elle se simule exactement par autant de lectures de la fonction. Dans une chaîne, c'est une seule lecture.

**Qu'apporte ce masque par rapport à la proposition M de la passe du 11 décembre ?** La proposition M comparait deux fonctions qui avaient la même somme sur le cube. Le masque H donne deux prolongements dont les sommes valent 0 et 1. On obtient ainsi une affirmation vraie et une affirmation fausse qu'aucun vérificateur en boîte noire ne sépare à bon compte. Le masque rend aussi le prolongement muet : sans lui, une seule évaluation lit « il existe » sur tout le cube.

**Ces énoncés sont-ils nouveaux ?** On ne le sait pas. La largeur, la difficulté coNP de l'équivalence, le codage à deux rails et l'argument de l'aiguille sont publiés. Le masque des termes croisés, l'irrédondance des témoins visibles, le test exact par préfixes, la simulation exacte et l'extraction en un point quelconque n'ont été retrouvés dans aucune des sources lues. « Non retrouvé » ne veut pas dire « nouveau ».

## En mots simples

Dans un monde où 1 + 1 = 1, additionner, c'est seulement dire « au moins un ». On veut prolonger une fonction booléenne hors du cube et l'interroger en des points bien choisis, dans l'espoir d'apprendre beaucoup en peu de questions, comme le font les preuves IP = PSPACE et PCP sur un corps.

La réponse est négative, et elle tient en une image. Chaque point d'interrogation est un phare qui n'éclaire qu'un petit nombre de bateaux, au plus la largeur du semi-anneau. Le masque H, c'est la brume : tout bateau que le phare n'éclaire pas seul disparaît dedans. Pour trouver un bateau caché parmi 2ⁿ, il faut donc environ 2ⁿ coups de phare, divisés par la largeur.

Ce n'est pas un nouveau mur, et cela ne dit rien d'un vérificateur qui lit le plan du navire, c'est-à-dire le circuit. Le théorème décrit précisément le mur de la boîte noire, dans le cadre idempotent.

## Ce qui a débloqué

- Familles : algébrisation, combinatoire · sphère de départ : complexité et algorithmes (épreuve de somme en boîte noire, prolongement d'un oracle booléen) · sphère visée : algèbre (semi-anneaux idempotents, largeur d'un demi-treillis)
- **Transformation** — Lire une évaluation hors du cube comme une somme de monômes dans l'ordre naturel du semi-anneau. Lire un témoin visible comme un élément non absorbé de cette somme.
- **Outil** — Irrédondance et largeur d'un demi-treillis. Scission : x ⊕ y ≤ h si et seulement si x ≤ h et y ≤ h.
- **Forme d'obstacle levé** — La proposition M bornait des désaccords entre deux fonctions de même somme. Elle ne donnait ni affirmation fausse pour une épreuve de somme, ni borne hors des semi-anneaux séparés par des chaînes.

## L'énoncé, en trois étages

**Cadre.**
- S est un semi-anneau commutatif dont l'addition est idempotente : x ⊕ x = x.
- On ordonne S par x ≤ y quand x ⊕ y = y.
- Une famille est irrédondante si aucun élément n'est ≤ la somme des autres.
- La largeur additive β(S) est la taille maximale d'une famille irrédondante.

### Étage 1 — La proposition M d'origine

**Hypothèses.**
- φ₁, …, φ_K sont des morphismes de S vers des semi-anneaux idempotents totalement ordonnés, qui séparent les points de S.
- Une fonction monotone f se prolonge par ses mintermes : f♯(x) = ⊕_m ∏_{i∈m} xᵢ.
- On pose k = ⌊n/2⌋ et f = Thr_k. Pour |a| = k, g_a est f privée du minterme a.

**Énoncé.** Pour toute loi μ sur Sⁿ, Σ_{|a|=k} Pr_μ[f♯(x) ≠ g_a♯(x)] ≤ K. Il existe donc un a dont la probabilité vaut au plus K/C(n, k).

**Preuve.** Chaque φ_j désigne au plus un a, celui dont le monôme est strictement le plus grand.

### Étage 2 — La généralisation par les sous-sommes

- On note x_a = ∏_{i∈a} xᵢ. Comme f♯ = x_a ⊕ g_a♯, le désaccord en a équivaut à x_a ≰ ⊕_{b≠a} x_b.
- Les monômes des désaccords forment donc une famille irrédondante. Leurs sous-sommes sont deux à deux distinctes.
- Pour toute loi μ, la somme des probabilités de désaccord est au plus β(S). Cela vaut K pour K chaînes séparantes, et ⌊log₂|S|⌋ si S est fini.
- Hypothèses utilisées : idempotence et distributivité, sans ordre total ni finitude.
- Contrôle en mémoire dans 𝒫(ℤ₃), muni de la réunion et de la somme de Minkowski : |S| = 8 et au plus 2 désaccords simultanés sur 20 000 tirages.
- **Limite commune aux étages 1 et 2 :** f et g_a ont la même somme booléenne, 1.

### Étage 3 — Le masque H et les prolongements G_a

**Notations.**
- Entrées à deux rails : Z_{i,0} et Z_{i,1}.
- u_a = ∏ᵢ Z_{i,aᵢ}.
- H = ⊕_{a≠b} u_a u_b.
- f̂ = H ⊕ ⊕_{f(a)=1} u_a², et G_a = f̂ pour f = δ_a.
- Témoins visibles en z : A(z) = {a : G_a(z) ≠ H(z)} = {a : u_a(z)² ≰ H(z)}.

**Les neuf points.**
1. **Sommes différentes.** Au point cohérent w, où Z_{i,c} = [wᵢ = c], on a u_a(w) = [a = w], H(w) = 0 et f̂(w) = f(w). Donc ⊕_w H(w) = 0 et ⊕_w G_a(w) = 1, dès que 0 ≠ 1.
2. **Taille.** f̂ est homogène de degré 2n, de degré individuel au plus 2. H a un circuit de 7n − 5 portes pour n ≥ 2 (une porte pour n = 1).
3. **Localisation.** f̂(z) = H(z) ⊕ ⊕_{a∈A(z), f(a)=1} u_a(z)².
4. **Irrédondance.** Si a ∈ A(z), alors u_a(z) ≰ ⊕_{b≠a} u_b(z). Donc |A(z)| ≤ ν(S) ≤ β(S) : au plus 1 pour une chaîne, au plus K pour K applications additives séparantes vers des chaînes, au plus ⌊log₂|S|⌋ si S est fini. Ici ν(S) est la taille maximale d'une famille dont aucun carré n'est sous la somme des produits croisés. ν n'est pas toujours atteint (𝒫(ℤ₄) : ν = 3, au plus 2 témoins), β non plus (Λ, 𝒫(ℤ₃)) (CYC-0097). La borne est atteinte dans 𝔹^K pour K ≤ 2ⁿ. Le masque et les carrés sont tous deux nécessaires.
5. **Préfixes.** Soit U_p la somme des u_a qui prolongent le préfixe p. Alors U_p(z)² ⊕ H(z) ≠ H(z) si et seulement si A(z) contient un prolongement de p. On obtient A(z) en O(n(1 + |A(z)|)) opérations et tests d'égalité, sans aucune requête à f.
6. **Simulation.** Le calcul exact de f̂(z) par requêtes à f coûte |A(z)| requêtes au pire cas déterministe, atteint quand f est nulle sur A(z).
7. **Boîte noire.** q évaluations de f̂ valent au plus qβ requêtes à f. Distinguer f ≡ 0 des δ_a avec une erreur ε demande q ≥ (1 − 2ε)·2ⁿ/β. C'est une borne, pas l'erreur optimale.
8. **Version interactive, en boîte noire.** Le vérificateur accède à g par q évaluations et accepte « ⊕ H = 0 » avec probabilité c. Le prouveur honnête pour H, qui ne dépend pas de a, fait accepter « ⊕ G_a = 0 » avec une probabilité moyenne sur a d'au moins c − qβ/2ⁿ.
9. **3-SAT.** On attribue un bit à chaque occurrence. P_F est la somme des u_a sur les affectations cohérentes, Q_F la somme sur celles qui satisfont chaque clause, et G_F = H ⊕ P_F Q_F. Ces objets ont une taille O(r + m), m clauses (clauses vides comprises). On a G_F = f̂ pour f l'indicatrice des solutions. Donc G_F ≡ H si et seulement si F est insatisfaisable, et tout point qui les distingue certifie la satisfaisabilité.

## L'ordre des quantificateurs

- ∀z, |A(z)| ≤ β, et pourtant ∀a ∃z, a ∈ A(z) (prendre z = w = a). Aucun point ne voit tout, mais chaque témoin est vu quelque part.
- ∀μ ∃a : Pr_μ[a ∈ A(z)] ≤ β/2ⁿ, où a dépend de μ. La forme forte est en moyenne : E_{a uniforme} Pr_μ[a ∈ A(z)] ≤ β/2ⁿ.
- Ces deux ordres sont faux : ∃a ∀μ, et ∀a ∀μ. La masse de Dirac en w = a les réfute.
- Dans la version interactive, le vérificateur est fixé, puis le prouveur est choisi sans dépendre de a, puis a est tiré.
- La proposition M se lit : ∀S séparé par K chaînes, ∀μ, ∃a. Le contre-exemple tropical se lit : ∃S, ∃ une paire, ∃μ, avec une distance grande. Il réfute un énoncé universel sur les paires, sans contredire M.

## Correction du contre-exemple tropical : les égalités entre tirages

**Le cadre.** S_M = ({0, …, M} ∪ {∞}, min, +). On compare a = {1..k} aux b_i = (a ∖ {1}) ∪ {i}. Le désaccord est l'inégalité stricte x₁ < xᵢ pour tout i ∉ a.

**L'erreur.** Avec des xᵢ uniformes sur {0, …, B}, les valeurs ne sont pas presque sûrement distinctes, et une égalité annule le désaccord. Pour k = n/2, la valeur exacte est :

Pr = Σ_{m=0}^{B} m^k / (B + 1)^{k+1}, et (B/(B+1))^{k+1}/(k+1) ≤ Pr < 1/(k+1).

**Conséquences.**
- La valeur 1/(k + 1) n'est qu'une limite quand B → ∞.
- Dès B ≥ k + 1, on a Pr ≥ 1/(e(k + 1)). Le rapport à Δ(D) = 2⁻ⁿ reste donc au moins 2ⁿ/(e(n/2 + 1)).
- Vérification exhaustive : (n, B) = (4, 3), (4, 6), (6, 3), (6, 5) et (8, 2) donnent l'égalité exacte, par exemple 7/32 pour (4, 3).

**Même correction en max-plus.** A(z) = {a} exige z_{i,aᵢ} > z_{i,1−aᵢ} strictement pour tout i. Sous la loi uniforme sur {0, …, B} par entrée, Pr[A(z) ≠ ∅] = (B/(B+1))ⁿ.

## Taille de l'univers et taille des valeurs

- β(S) et log₂|S| mesurent l'univers, ou le sous-demi-treillis engendré, et non les valeurs manipulées.
- **Contre-exemple : les fonctions booléennes en forme canonique** (diagramme de décision ordonné), avec z_{i,b} = « xᵢ = b ».
  - Chaque u_a(z) est un minterme de taille O(n), et H(z) = 0.
  - Une seule évaluation voit donc les 2ⁿ témoins avec des valeurs courtes.
  - Il n'y a pas de contradiction : log₂|S| = 2ⁿ.
- **Hypothèse correcte :** si tout élément du sous-demi-treillis engendré par les u_a(z) a un nom canonique de longueur au plus L, alors |A(z)| ≤ L.
- **Exemple tropical corrigé :** B = k + 1 suffit. L'univers a O(n²) éléments et les valeurs tiennent sur O(log n) bits.

## Portée

**Simulation exacte au pire cas.**
- Le coût |A(z)| est un pire cas, pas un coût pour chaque f.
- Hors des semi-anneaux séparés par des morphismes (qui respectent ⊕ et ⊗) vers des chaînes, et des treillis distributifs, la valeur peut ne pas déterminer f sur A(z). Des applications seulement additives ne suffisent pas : Π₃ (CYC-0097). Exemple : dans les plats affines de 𝔽₃², avec n = 1, on a H ⊕ u₀² = H ⊕ u₁².
- Avec des morphismes séparants vers des chaînes, toute f coûte |A(z)| requêtes.

**Extraction depuis 3-SAT, sans ordre total.**
- On décompose P_F variable par variable, au même point z. La scission garantit qu'une branche reste non absorbée.
- La branche finale porte un a qui satisfait F.
- Hypothèses : idempotence, distributivité et test d'égalité exact dans S ; ni ordre total ni finitude. La scission n'utilise pas la commutativité, mais le coût en O(r + m) opérations passe par les circuits factorisés de P_F et Q_F, qui la demandent (faux dans les matrices booléennes 2 × 2). Sans commutativité, l'extraction en boîte noire sur G_F tient en r évaluations (CYC-0097).

**Coût en opérations.** O(r + m) opérations de S et exactement v tests d'égalité, v comptant les variables qui ont au moins une occurrence ; commutativité requise.

**Coût en bits.** Il dépend de la représentation des éléments, en trois régimes :
- éléments canoniques courts : une évaluation voit au plus β témoins ;
- formes canoniques riches : tout est visible, mais G_F(z) est une compilation de F, en général exponentielle ;
- éléments symboliques : les opérations sont bon marché, mais chaque test d'égalité est coNP-difficile.

**Encadrement effectif.** Il faudrait un S à opérations et égalité polynomiales, avec une loi qui distingue G_F de H avec probabilité 1/poly pour toute F satisfaisable.
- Un tel S donnerait une recherche aléatoire polynomiale pour SAT.
- Réciproquement, P = NP en fournit un : les éléments sont des circuits, et l'égalité se décide par l'algorithme de SAT.
- Chercher un tel S revient donc à chercher un algorithme pour SAT. Ce n'est pas une transformation.

**Quand le vérificateur lit le circuit.**
- Le point 8 repose sur un pas : la vue du vérificateur ne dépend pas de a. Ce pas tombe dès que le vérificateur lit le circuit, qui contient a ou F.
- Aucun énoncé général n'est alors possible : IP contient coNP en quittant S pour un corps (Lund, Fortnow, Karloff et Nisan 1992).
- Le théorème est relativisé. Il ne fonde aucune sûreté.
- Il ne touche que l'affirmation « ⊕ = 0 ». « ⊕ = 1 » reste sûre, car le prouveur envoie le témoin.
- Il ne vaut que pour f̂. Il ne tient plus sans le masque, sans les carrés, pour un prolongement polynomial quelconque, ni en bas degré sur un corps, où joue Schwartz–Zippel.

## Antériorité

Bilan à la date de la fiche. « Non retrouvé » ne veut pas dire « nouveau ».

| Question | Phénomène général | Construction précise | Lecture |
|---|---|---|---|
| Témoins visibles en un point | Corollaire de la largeur d'un demi-treillis (Choi, Ghandehari et Pham 2020, déf. 4.3 et 4.5 ; Birkhoff 1967, exercice cité). Voisin : polynômes de treillis déterminés par le cube (Couceiro et Marichal 2010, d'après Goodstein 1967), pour f monotone seulement | Non retrouvé : l'irrédondance des témoins visibles, qui vient du masque et des carrés | Choi et coauteurs et Couceiro–Marichal lus en texte intégral (versions arXiv) ; Birkhoff et Goodstein non lus |
| Découverte par préfixes | Schéma publié : arbre des préfixes et masse d'un préfixe par une somme de carrés (Goldreich et Levin 1989 ; Kushilevitz et Mansour 1993) | Non retrouvé : l'identité exacte, où l'idempotence remplace Parseval | Sources lues dans des notes de cours seulement |
| Simulation par requêtes booléennes | Point 8 : corollaire de Fortnow et Sipser 1988 (théorème 1, p. 2 de la version de l'auteur), une fois la simulation acquise. Voisin très proche : Aaronson et Wigderson 2009 (lemme 4.3, p. 18-19), avec une extension multiquadratique **adverse** sur un corps, qui cache chaque point non interrogé ; voir aussi Juma, Kabanets, Rackoff et Shpilka 2009 | Non retrouvé : un prolongement **canonique fixé** qui reste muet, et la simulation exacte en \|A(z)\| requêtes. Sur un corps, le prolongement canonique multilinéaire est au contraire révélateur | Fortnow–Sipser et Aaronson–Wigderson lus en texte intégral ; Juma et coauteurs sur résumé |
| Réduction depuis 3-SAT | Déjà publié : difficulté coNP de l'équivalence dans tout semi-anneau à addition idempotente où 0 ≠ 1. Bloniarz, Hunt et Rosenkrantz 1984, théorème 3.1 (p. 887), affirmation 3.1.1 (p. 888), corollaire 3.7 (p. 893). Leur réduction contient déjà le codage à deux rails, la formule de référence fixe (x₁ + y₁)···(xₙ + yₙ), la somme des monômes satisfaisants et le point du cube qui distingue. Voir aussi Reith 2003b pour les formules monotones | Voisin, étape manquante : le masque des termes croisés, qui permet de partir d'une forme conjonctive. Non retrouvé : l'extraction en un point quelconque, par scission | BHR lu en texte intégral ; Reith sur notice |

**Ce que la lecture de BHR précise.**
- Leur F(f) est exactement le prolongement sans masque, ⊕_{f(a)=1} u_a. Une seule évaluation, toutes entrées à 1, y lit « il existe » sur tout le cube.
- Le masque joue donc un double rôle : il sépare les sommes, 0 contre 1, et il rend le prolongement muet. C'est le meilleur candidat à l'originalité, encore à confirmer.

**Encore à lire :**
- Hunt, Rosenkrantz et Bloniarz 1987, sur les treillis ;
- Reith 2003b, en texte intégral ;
- les travaux qui citent BHR ;
- les travaux sur l'équivalence de polynômes tropicaux (Grigoriev et Podolskii 2020 en est le voisin éloigné : il compte des racines, pas des témoins).

## Cible Lean à figer avant toute preuve

Rien de ce qui suit n'a été compilé.

**Constat préalable.** Le projet Lean du laboratoire (`laboratoire/06_LEAN`, chaîne v4.24.0) n'a pas de dépendance Mathlib. Il faut l'ajouter, ou écrire un développement autonome. Les noms ci-dessous ont été lus dans la source de Mathlib à la révision `fc4f59e5`, sans exécution.

**Définitions et énoncés** (S de classe `IdemCommSemiring`, affectations `Fin n → Bool`, entrées `Fin n → Bool → S`) :
- `u z a := ∏ i, z i (a i)` ;
- `H z := ∑ p ∈ univ.offDiag, u z p.1 * u z p.2` ;
- `G z a := H z + u z a ^ 2` ;
- `A z := univ.filter (fun a => G z a ≠ H z)`, avec `[DecidableEq S]`.

| Lemme | Énoncé visé | Hypothèses en plus |
|---|---|---|
| `mem_A_iff` | `a ∈ A z ↔ ¬ u z a ^ 2 ≤ H z` | `DecidableEq S` |
| `irredondance` | `a ∈ A z → ¬ u z a ≤ ∑ b ∈ univ.erase a, u z b` | `DecidableEq S` |
| `borne_finie` | `2 ^ (A z).card ≤ Fintype.card S` | `Fintype S`, `DecidableEq S` |
| `test_famille` | `(∑ a ∈ E, u z a) ^ 2 + H z = H z ↔ ∀ a ∈ E, a ∉ A z` | `DecidableEq S` |
| `test_prefixe` | Cas où E est l'ensemble des prolongements d'un préfixe `p : Fin m → Bool`, via `Fin.castLE` | `m ≤ n` |

Facultatifs : la borne 1 sous l'hypothèse de totalité `∀ x y, x ≤ y ∨ y ≤ x`, la borne K par morphismes `S →+* T j`, les valeurs sur le cube, puis la localisation. Les points 7 et 8 ne sont pas à formaliser d'abord, car ils demandent un modèle d'arbres de décision et de protocoles.

**Noms vérifiés dans la source :**
- `Mathlib/Algebra/Order/Kleene.lean` :
  - classes `IdemSemiring` et `IdemCommSemiring` ;
  - `add_eq_left_iff_le`, `add_eq_right_iff_le`, `add_le_iff`, `add_le`, `add_idem` ;
  - instances `IdemSemiring.toMulLeftMono` et `toMulRightMono`.
- `Finset.sum_mul`, `Finset.mul_sum`, `Finset.sum_mul_sum`, `Finset.prod_univ_sum`.
- `Finset.offDiag`, `Finset.mem_offDiag`, `Finset.diag_union_offDiag`.
- `Finset.card_powerset`, `Finset.card_le_card_of_injOn`, `Fintype.card_le_of_injective`, `Fintype.decidableForallFintype`.
- `pow_two`, `mul_le_mul'`, `Finset.induction_on`.

**Noms à vérifier :**
- les noms additifs produits par `to_additive` (`sum_erase_add`, `sum_union`) ;
- `Fin.castLE`, qui est dans le cœur de Lean ;
- `Finset.sum_le_sum_of_subset`.

**Noms non trouvés :** `mul_le_mul_left'`, et un lemme « somme = sup » général dans un `IdemSemiring`.

## Ce qui reste en attente

- **Erreur optimale à q évaluations.** Traitée depuis dans la [[2 - Constatations du laboratoire/2026-12-15-erreur-optimale-a-q-evaluations-du-prolongement-masque|fiche de l'erreur optimale]] : elle vaut (N − C_q)/(2N − C_q) quand les points autorisés sont stables par l'échange des deux rails, où C_q est la plus grande réunion de q ensembles de témoins visibles. La borne du point 7 n'est qu'une borne. Le carnet traitait déjà une question voisine, le coût de décision du mot manquant (voir ci-dessous).
- **Antériorité.** Lire les textes listés plus haut avant toute annonce.
- **Troisième porte de la passe du 11 décembre.** Elle est à reformuler : les formes canoniques riches la franchissent pour G_a, et l'extension à 3-SAT la ramène à un algorithme pour SAT (voir « Portée »).

## Ce que le carnet savait déjà

Requêtes par les mots et le sens (`mots_sens.py -k 10`, index du 13 décembre 2026) :
- « prolongement idempotent d'une fonction booléenne interrogé hors du cube, nombre de témoins visibles » : des fiches de veille d'OpenAI sans rapport direct, la [[2 - Constatations du laboratoire/2026-12-11-la-borne-d-etirement-au-dela-du-degre-n|borne d'étirement]] et le [[2 - Constatations du laboratoire/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits|blocage sur la lecture algébrique des bits]]. Rien sur un prolongement idempotent.
- « épreuve de somme sur un semi-anneau idempotent en boîte noire, Fortnow Sipser » : la [[2 - Constatations du laboratoire/2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler|passe sur l'objet manquant]], qui contient la proposition M, la [[2 - Constatations du laboratoire/2026-12-01-resolution-ip-pspace-par-l-arithmetisation|résolution d'IP = PSPACE par l'arithmétisation]] et la [[3 - Veille OpenAI Math/openai-math-284|famille 284]]. Cette dernière borne par couplage le coût de décision du mot manquant de CYC-0013.
- « équivalence de formules sur un semi-anneau idempotent coNP-difficile, Bloniarz Hunt Rosenkrantz » : la passe du 11 décembre et la fiche de fond [[1 - Fiches de fond/39-detection-parite-masquee|39]], qui traite d'une difficulté coNP sur un support à deux ports. Bloniarz, Hunt et Rosenkrantz n'étaient pas au carnet.
- « largeur d'un demi-treillis, famille irrédondante, sous-sommes distinctes » : rien de pertinent.

## Sources

- Bloniarz, Hunt et Rosenkrantz 1984, *J. ACM* 31(4), p. 879-904, doi:10.1145/1634.1639 : théorème 3.1, affirmation 3.1.1, corollaire 3.7.
- Fortnow et Sipser 1988, *Information Processing Letters* 28(5), p. 249-251 : théorème 1.
- Aaronson et Wigderson 2009, *ACM Transactions on Computation Theory* 1(1) ; ECCC TR08-005 : définition 4.1, lemmes 4.2 et 4.3, théorème 4.4, section 11.
- Juma, Kabanets, Rackoff et Shpilka 2009, *Computational Complexity* 18(1).
- Choi, Ghandehari et Pham 2020, *Semigroup Forum*, doi:10.1007/s00233-020-10147-w ; arXiv 1901.00082 : définitions 4.3 et 4.5.
- Birkhoff 1967, *Lattice Theory*, 3ᵉ édition.
- Couceiro et Marichal 2010, arXiv 0808.2619 : proposition 3, corollaires 5 et 6.
- Goodstein 1967, résolution d'équations dans un treillis.
- Goldreich et Levin 1989 ; Kushilevitz et Mansour 1993.
- Reith 2003b, MFCS 2003, LNCS 2747, p. 632-641.
- Hunt, Rosenkrantz et Bloniarz 1987, *SIAM J. Comput.* 16(1), p. 129-148.
- Lund, Fortnow, Karloff et Nisan 1992.
- Grigoriev et Podolskii 2020.

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler|L'objet manquant · Garder « il existe », c'est additionner sans cumuler, et alors rien ne s'amplifie]] (prolonge la proposition M à tout semi-anneau idempotent, et lui ajoute le masque qui sépare les sommes 0 et 1, après la passe consignée dans)
- précise : [[2 - Constatations du laboratoire/2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide|Inventaire des transformations globales · Ce qui n'a jamais été évoqué, et pourquoi c'est vide]] (précise la troisième loi (sans soustraction, pas d'amplification) par une simulation exacte en boîte noire, pour la loi énoncée dans)
- compare : [[2 - Constatations du laboratoire/2026-12-01-resolution-ip-pspace-par-l-arithmetisation|Résolution · Un vérificateur rapide peut-il se laisser convaincre de tout ce que calcule l’espace polynomial ?]] (compare le prolongement idempotent qui reste muet hors du cube à l'arithmétisation sur un corps, qui ne l'est pas, décrite dans)
- compare : [[3 - Veille OpenAI Math/openai-math-284|Famille 284 · Combien de lectures faut-il pour trouver un mot manquant ?]] (rapproche sa borne de décision en boîte noire du coût de décision du mot manquant établi dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Tester une preuve avec accès à une boîte noire|Tester une preuve avec accès à une boîte noire]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-15-le-masque-rend-le-prolongement-idempotent-muet.md`](../../../fiches/2026-12-15-le-masque-rend-le-prolongement-idempotent-muet.md)
