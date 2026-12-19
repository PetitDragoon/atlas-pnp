# CYC-0083 · Confrontation des explorations A, B et C (3 décembre 2026)

Rapports ouverts ensemble à la phase 5 : A (`CYC-0083-A.md`, empreinte 669681c0…, énoncé et littérature), B (`CYC-0083-B.md`, eaba909e…, énoncé et carte), C (`CYC-0083-C.md`, d118a025…, énoncé seul, scellé jusqu'à cette phase). Seconde recherche avec les mots de C : `02_LITERATURE/CYC-0083-recherche-c.md`.

## Verdicts

| | A | B | C |
|---|---|---|---|
| Énoncé démontré | aucune symétrie cyclique pliée idempotente pour n impair ≥ 11 et 3 ∤ n | aucune pour tout n impair ≥ 13 | aucune pour n ≥ 15 **si** cinq longueurs d'arcs sont hors de F (lemme des intervalles ouvert) |
| Arités restantes | 9, 15, 21 par les certificats du test cyclique, puis tous les multiples de 3 par la proposition 6 du cycle 82 | 9 à la main (trois matrices), 11 par énumération de 2⁸ cas | — |
| Conclusion | tout n impair ≥ 9 (corollaire B) | tout n impair ≥ 9 | absence certifiée de 9 à 251 (LRAT, deux vérificateurs, recalcul des clauses) |
| Couverture calculée | 31 certificats de 11 à 101 (3 ∤ n) ; pas de la preuve contrôlés de 11 à 1 001 | 28 certificats de 9 à 63 (trois vérificateurs) ; pas de la preuve contrôlés de 3 à 301 | 122 certificats de 9 à 251 |
| Idempotence | nécessaire : ¬MAJ_n est pliée, cyclique, symétrie à toute arité impaire | même constat, argument de pondération (1, ½, ½) | même constat, autre témoin à l'arité 9, contrôle exhaustif des 6⁹ choix |

**Contrôle de la direction.**
- J'ai relu à la main, pour m et ℓ littéraux, toutes les étapes de A (règle G, points, transitivité des paires et translaté disjoint, sous-groupe et table de parité, récurrence sur les intervalles, lignes des matrices Ta, Tb, Tc, Td, K) et de B (lemme 1, matrices G1, G2, G3 avec k, b, L, q, matrices M1 à M4, règle du complément (x₁, y₁, x₂, y₂) ↦ (y₁, x₂, y₂, x₁)). Je n'ai trouvé aucune erreur.
- J'ai relancé les deux contrôles sans solveur : `verifier_preuve.py 3 151` (B) et `preuve_uniforme.py balayage 9 301` (A). Les deux réussissent, et A refuse comme prévu les multiples de 3.
- Cette relecture n'est pas la critique : la direction a écrit la carte et rédige cette confrontation. La critique et l'audit restent à faire par des intervenants distincts.

## Prémisse commune

Les trois explorateurs ont trouvé indépendamment le même premier pas : **F = f⁻¹(1) est fermée par union disjointe** (A, étape 2(b) ; B, lemme 1 ; C, lemme 1 sous la forme « T est additif »). C'est le germe du test cyclique, lu comme une règle de fermeture : les colonnes a1, a2, a3 sur P, Q et le reste donnent les lignes ∅, ¬P, ¬Q, P∪Q, P∪Q. **C'est le seul endroit où l'idempotence sert, dans les trois rapports.**

## Mécanismes distincts

1. **Forcer la majorité sur les arcs.** Les trois montrent, ou visent, f(I_ℓ) = 0 pour ℓ ≤ m.
   - A passe par les **paires** : la relation « {x, y} ∈ F » est une congruence modulo un sous-groupe H, et un argument de parité exclut |H| ≥ 5. Le cas |H| = 3 n'est pas exclu, d'où l'hypothèse 3 ∤ n. Puis une récurrence d'une matrice par longueur.
   - B passe par la **fermeture itérée** : I_{kℓ} ∈ F par 1b, puis trois matrices G1, G2, G3 avec L = n − kℓ. La preuve n'a aucune condition de divisibilité.
   - C ramène tout à l'ensemble T des longueurs et le laisse ouvert : son « lemme des intervalles » est exactement le lemme 2 de B (et le lemme 3 de A sous 3 ∤ n).
2. **Tuer la majorité.** Trois chaînes finales différentes, toutes sur des ensembles à au plus deux plages :
   - A : cinq matrices (intervalle + point), m ≥ 5 ;
   - B : quatre matrices (deux arcs), n ≥ 13 ;
   - C : huit clauses (lemme 3) et six clauses (lemme 4), n ≥ 13 et n ≥ 15.
   Toutes trois partent d'une matrice proche de la loi q* = (1, 1, 3, 0, 2, 2)/9, qui met les cinq lignes au biais 4/9 : B le dit pour M1, C pour C1.
3. **Le seuil 9.** B donne la raison exacte : avec le certificat dual y = (3, 2, 2, 1, 1)/9 du bibliothécaire, une matrice à cinq lignes de poids ≤ m n'existe que pour n ≥ 9. La majorité survit donc à 7. A et C constatent que leurs gabarits demandent m ≥ 5 ou n ≥ 13.

**Assemblage.** Le lemme 2 de B ferme l'étape ouverte de C : avec h(4) = h(6) = h(k+2) = h(k+3) = 0 (n = 2k + 7 ≥ 13), le lemme 3 de C conclut. On dispose donc, pour n ≥ 13, de trois fins indépendantes, à partir d'un forçage des arcs fourni par deux preuves indépendantes (A sous 3 ∤ n, B sans condition).

## Doublons et dépendances

- Le corollaire B de A dépend des certificats 9, 15, 21 et de la proposition 6 ; la preuve de B n'en dépend pas (9 à la main, 11 par énumération finie). **On retient la preuve de B comme démonstration principale**, celle de A comme seconde preuve indépendante pour n ≥ 11 et 3 ∤ n, et les certificats de C comme contrôle calculé jusqu'à 251.
- Les certificats de A instancient les matrices de sa preuve : ils ne sont pas indépendants d'elle. Ceux de B et C viennent de générateurs de familles (cinq plages, deux plages courtes) écrits sans la preuve.
- Les inférences de A sur la portée (pas finiment traitable par Asimi et Barto, BLP par Barto, Bulín, Krokhin et Opršal) reposent sur des énoncés relevés par le bibliothécaire, non relus sur les textes.

## Idée de C

Seconde recherche (`02_LITERATURE/CYC-0083-recherche-c.md`, empreinte 671dba5b…) : **non retrouvée après la seconde recherche**. Ni le carnet ni les sources ne réduisent les polymorphismes cycliques aux colliers à une ou deux plages, ni ne réfutent pour tout n une famille de formules de polymorphismes par des gabarits affines en n. Les méthodes voisines (k-induction, anneaux paramétrés à seuil de coupure, model checking régulier, Walnut, familles uniformes en complexité des preuves, cercle de Katona) ne s'appliquent pas telles quelles, car la fonction inconnue change avec n.

Apport de la seconde recherche, [Inférence] du bibliothécaire relue par la direction : l'ensemble S = {0} ∪ T ∪ ]n, ∞[ des longueurs d'arcs où f vaut 1 est un **semigroupe numérique symétrique de nombre de Frobenius n**. La stabilité vient de la règle des trois arcs ; une somme égale à n est impossible puisque T contient exactement un élément de chaque paire {x, n − x}. Il en existe à toute arité impaire : les contraintes sur les arcs seuls ne réfutent donc rien, et toute réfutation passe par des ensembles à deux plages. Les trois preuves le confirment : leurs chaînes finales utilisent toutes des unions de deux arcs (ou intervalle + point).

**Test proposé et état.** Le test demande trois choses : la restriction aux matrices à au plus cinq blocs reste insatisfiable de 9 à 23 avec certificat, la majorité la satisfait à 7, et les arités 25 et 29 sont réfutées par des noyaux affines en n. **Il est passé avant d'être posé** : la famille à cinq plages de B est insatisfiable et certifiée de 9 à 63, satisfiable à 7. Les matrices de la proposition 3 de B et des lemmes 3 et 4 de C sont des gabarits à cinq blocs, affines en n. L'idée de C, colliers à deux plages et gabarits paramétrés, est donc la forme commune des trois démonstrations. C l'a trouvée sans carnet ni littérature, et elle n'a pas d'antécédent repéré.

Ce que l'idée apporte au-delà du cycle : un procédé général. Restreindre une formule de polymorphismes cycliques aux mots à peu de blocs, puis lire dans les noyaux des gabarits affines en n, qui deviennent des lemmes pour tout n. C'est un candidat d'outil pour le second cerveau, à éprouver sur un autre couple.

## Choix de la piste

On retient l'énoncé : **pour tout n impair ≥ 9, aucune symétrie de (A, OU₅) n'est pliée, idempotente et cyclique**, avec la preuve de B comme démonstration (lemme 1, lemme 2, proposition 3, arités 9 et 11 par vérification finie), et en annexe la seconde preuve de A (n ≥ 11, 3 ∤ n) et la fin de C (lemmes 3 et 4). La phase 6 rédige la démonstration unique et l'expérience. L'expérience réunit `verifier_preuve.py` (B), `preuve_uniforme.py` (A), les certificats de B et de C et leurs vérificateurs, copiés dans `07_EXPERIMENTS/CYC-0083/`. La critique visera en priorité les lignes des matrices génériques et la récurrence du lemme 2 de B.

Motif : la preuve de B est la seule qui couvre toutes les arités sans calcul extérieur à n ≥ 13 et sans divisibilité, et elle est la plus courte (sept matrices génériques). Les deux autres mécanismes la contrôlent indépendamment.

## Portée, à confirmer par la critique

- Le contre-exemple cyclique à la méthode de Banakh et Michno (proposition 6 du cycle 82) est fermé à toutes les arités. La condition 2-à-1 aléatoire, la borne C2 et la dureté conditionnelle restent ouvertes.
- [Inférence] fiPCSP(A, OU₅) n'est pas finiment traitable, et BLP ne le résout pas : à vérifier sur les textes (Asimi et Barto, théorème 6 ; caractérisation de BLP).
- Outil réutilisable : « fermeture par union disjointe, puis forçage de la majorité sur les arcs, puis chaîne finale sur des ensembles à deux plages ». Les trois rapports proposent de le transporter, à d'autres couples (A, OU_k) (B) ou à d'autres groupes transitifs (A).

## Coût mesuré

Bibliothécaire 266 000 tokens ; A 326 000 tokens et 6 min de calcul ; B 332 000 tokens et 1 h 15 de calcul ; C 305 000 tokens et 1 h 30 de calcul. Total des explorations et de la littérature : environ 1,23 million de tokens, sous le plafond de 1,5 million fixé pour le cycle entier. Les phases 6 à 8 le dépasseront.
