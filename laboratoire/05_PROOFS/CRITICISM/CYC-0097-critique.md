# CYC-0097 · Critique

Contradicteur du cycle (contradicteur-cyc97, modèle claude-opus-5-5), 15 décembre 2026. Pièces lues : l'[énoncé figé](../../01_PROBLEM/cycle-0097/spec.md) et la [démonstration](../DRAFTS/CYC-0097.md), version 1, lue ligne à ligne. Rien d'autre du cycle n'a été lu, ni les programmes du rédacteur. Programmes propres, écrits à partir des définitions de l'énoncé : `laboratoire/05_PROOFS/CRITICISM/CYC-0097-temoins/` (liste et sorties à la fin).

## Questions et réponses

**La démonstration résiste-t-elle à l'attaque ?** Oui. Chaque déduction des sept parties a été refaite. Aucun pas n'est faux. Les valeurs témoins ont toutes été retrouvées par un calcul indépendant : un jeu exact, résolu en rationnels sur tous les arbres adaptatifs. La preuve de ρ(𝒫(ℤ₄)) = 2 pour tout n est juste, et un calcul exhaustif pour n = 3 (16,8 millions de points) la confirme. Les objections portent sur des hypothèses mal attribuées, sur une phrase trop forte et sur des lacunes à déclarer.

**Quelle hypothèse est mal placée ?** L'absorption par 0. Le texte l'invoque pour L0.6 et L0.8, mais le tableau des hypothèses n'a pas de colonne pour elle. Or les conclusions de L0.6 et de L0.8 tiennent sans elle : 0 ⊗ 0 = 0 découle de la monotonie, et un indice éteint est absorbé par un terme croisé. Dans les 38 semi-anneaux commutatifs idempotents de taille 3 ou 4 où 0 n'est pas absorbant, aucun énoncé testé ne tombe. La commutativité, elle, est bien placée : dans les matrices booléennes 2 × 2, la récurrence de H et les circuits factorisés de P_F et Q_F échouent, et tout le reste tient.

**Qu'est-ce qui reste ouvert et devrait être dit ?** Trois points. Le nombre optimal de tests pour calculer D(z) n'est connu qu'entre n + 1 et 1 + 2n|D(z)|. Sans symétrie, la minoration de la restitution n'est pas atteinte, même renforcée par ε*. Enfin, on ne sait pas calculer ρ(S) pour S fini, faute d'un rang n à partir duquel il se stabilise.

## Verdicts, preuve par preuve

Liste fermée : juste / juste après correction / faux / non démontré.

| Pièce | Verdict | Contrôle |
|---|---|---|
| L0.1 à L0.5 (ordre, monotonie, scission, D par les carrés, termes croisés) | juste | Refait. L0.5 tient sans commutativité (les deux ordres sont dans H). |
| L0.6 points cohérents | juste | La parenthèse « 0 absorbant » est superflue : 0 ⊗ 0 ≤ 0 ⊗ 1 = 0 par L0.2, et les produits de 0 et de 1 restent dans {0, 1}. Vérifié dans 38 tables non absorbantes (O1). |
| L0.7 translation | juste | Aucune hypothèse algébrique. |
| L0.8 extinction | juste | La première puce (u_a(z^R) = 0 hors de Av) demande l'absorption, mais la conclusion D(z) ∩ Av ⊆ D(z^R) ⊆ Av n'en a pas besoin (O1). |
| L0.9 monotonie en n | juste | Utilise l'absorption (u_{(a,1)} = u_a ⊗ 0 = 0) ; aucun défaut trouvé sans elle pour n ≤ 2. |
| 1.1 irrédondance | juste | Contrôlé aussi sans commutativité (matrices 2 × 2). |
| 1.2 chaîne ρ ≤ ν ≤ β ≤ ⌊log₂\|S\|⌋ | juste | Injectivité de I ↦ ⊕_I y refaite. ν, β recalculés pour huit semi-anneaux. |
| 1.3 cas (a) | juste | |
| 1.4 cas (b), additivité seule | juste | L'argument revient à β ≤ K. Pour sept semi-anneaux, le K minimal d'applications additives séparantes vers des chaînes a été calculé (par chaînes d'idéaux) : toujours max\|D\| ≤ β ≤ K. Π₃ demande K = 3 > β = 2. |
| 1.4 atteinte dans 𝔹^K | juste | Refait composante par composante. |
| 1.5 cas (c), L_s = 𝔹^K surmonté d'une chaîne | juste | Axiomes vérifiés pour s = 2 à 12. ν = β = max\|D\| = ⌊log₂ s⌋ (n = 2, s ≤ 9 exhaustif ; n = 3, s = 5 et 8 exhaustif). |
| 1.6 ρ ≥ min(2, ν), treillis distributifs, Λ, 𝒫(ℤ₃), parties finies de ℤ | juste | Développement distributif refait. Base 3 sans retenue refaite. |
| 1.7 𝒫(ℤ₄) : ν = 3, ρ = 2 pour tout n | juste | Les six pas ont été refaits. Le pas 2 (un rail de c est une classe de {0, 2}) est correct. Liste des triplets admissibles retrouvée : exactement {0},{2},{1,3} et {1},{3},{0,2}. Calcul : max\|D\| = 2 pour n = 3 (exhaustif), et pour n = 4 à 6 (recherche locale et 2,5 × 10⁸ tirages). |
| 1.8 ℤ_max | juste | 1 332 points de la boîte {−∞, −2, …, 2}, n ≤ 2 : aucun écart. |
| 1.9 réponse à (d) | juste | Lacune à déclarer sur la calculabilité de ρ (O6). |
| 2.1 localisation | juste | Contrôlé aussi sans commutativité. |
| 2.2 descente par préfixes | juste | Exact pour *ce* procédé ; l'optimum reste ouvert (O4). Le procédé reste correct sans commutativité. |
| 2.3 circuit de H en 7n − 5 | juste | Recompté par mon propre circuit : 9, 16, 23, 30, 37, 44, 51, 58 portes. Faux sans commutativité, comme le texte l'annonce. |
| 2.4 nombre exact de requêtes \|D(z)\| | juste | Adversaire refait. |
| 2.5 critère de détermination, cas (b) multiplicatif, treillis, Π₃ | juste | Le contre-exemple Π₃ prouve aussi que la multiplicativité est nécessaire : Π₃ est séparé par trois applications additives vers des chaînes, et la détermination y échoue (O7). |
| 3.2 chemin fixe ; 3.3 minoration ; 3.4 stratégie | juste | Cas limites refaits : q = 0, 𝒵 vide, indice jamais couvert, réponse à l'aveugle, mélanges, répétitions, arrêt anticipé. Jeu exact sur 400 familles abstraites non symétriques (N ≤ 8, q ≤ 3, 0 à 4 points) : la valeur coïncide avec (1 − κ_q)/(2 − κ_q) dans 400 cas sur 400. |
| 3.5 symétrie | juste | |
| 3.6 C_q insuffisant ; Fano contre triples | juste | κ₁ = 3/10 pour les deux ; κ₂ = 5/9 contre 3/5 ; ε*(2) = 4/13 contre 2/7, retrouvés par le jeu exact. Réalisation de toute partie de taille ≤ 3 dans 𝔹³ vérifiée. |
| 3.7 adaptativité et aléa | juste | |
| 4.2 faits de base ; 4.3 minoration | juste | Elle n'est pas atteinte sans symétrie, même renforcée par ε* (O3). |
| 4.4 valeur exacte sous symétrie | juste | 300 familles abstraites closes par translation (N ≤ 8) : valeur exacte = L_q, 300 sur 300. |
| 4.5 injectivité ⇒ M_q = C_q | juste | |
| 4.6 extinction | juste | Le cas a_i = 1 ajouté par le rédacteur est nécessaire et correct. |
| 4.7 Π₃, adaptativité | juste | Jeu exact : 1/5 contre 2/5 (q = 2), 0 contre 1/5 (q = 3) ; translatés seuls : 3/5, puis 1/2. |
| 5.2 nécessité ; 5.3 suffisance | juste | Un prouveur honnête qui dépendrait de g autrement que par la transcription ne change rien : la complétude ne porte que sur g = H, et P* rejoue la stratégie prévue pour H. |
| 6.1 circuits | juste après correction | Comptes exacts retrouvés. Colonne de l'idempotence (O2) et sens de v (O5) à corriger. |
| 6.2 identité, bijection | juste après correction | La bijection est fausse si v compte une variable déclarée sans occurrence (O5). L'équivalence avec l'insatisfaisabilité est juste. |
| 6.3 certificat ; 6.4 extraction avec circuits ; 6.5 boîte noire ; 6.6 cas dégénérés | juste | 10 formules dégénérées et 150 formules aléatoires, dans neuf semi-anneaux dont ℤ_max : 0 échec en 981 couples. Résultats contrôlés : sommes brutes, comptes de portes, identité, extraction en exactement v tests, extraction en boîte noire en exactement r évaluations. 6.5 et 6.2 tiennent aussi dans les matrices 2 × 2. |
| 7.0 ce qui survit | juste après correction | La phrase de tête de l'énoncé est trop large (O8). |
| 7.1 à 7.3 | juste | Portée en bits à déclarer (O9). |
| Tableau des hypothèses | juste après correction | O1, O2. |
| Valeurs témoins (𝒵 = S²ⁿ, n = 1, 2, q = 1, 2, 3) | juste | Les 36 triplets de valeurs (six semi-anneaux, deux n, trois q) ont été retrouvés par le jeu exact : décision et restitution, en adaptatif et en non adaptatif. (M_q, M′_q) de Π₃ retrouvés. |

## Objections

**O1 · L'absorption par 0 : absente du tableau, et invoquée là où elle ne sert pas. [à corriger]**
- *Endroits.* L0.6 (« 0 absorbant, 1 neutre »), L0.8 (« 0 absorbant des deux côtés »), tableau des hypothèses (pas de colonne), et la mention « 0 absorbant » de « Objets et conventions ».
- *Argument.*
  - Dans un semi-anneau idempotent, 0 ⊗ 0 ≤ 0 ⊗ 1 = 0 par L0.2. Les points cohérents ne font donc intervenir que 0 et 1, et L0.6 tient sans absorption.
  - Pour L0.8, soit a ∉ Av(R), avec (i, aᵢ) ∈ R, et b l'indice obtenu en basculant i. Alors u_a(z^R) = y ⊗ 0 ⊗ y′, et u_a² ≤ u_a u_b par L0.2 (0 ≤ Z_{i,bᵢ}), donc a ∉ D(z^R). L'inclusion H(z^R) ≤ H(z) vient aussi de L0.2.
- *Témoin.* `t5_hyp.py` énumère les semi-anneaux commutatifs idempotents de taille 3 et 4 où 0 n'est pas absorbant : il y en a 38 (tables, isomorphismes compris). Dans aucun, L0.6, L0.8 (une ou deux extinctions, n = 2), la borne |D| ≤ ν, ρ ≥ min(2, ν), la croissance de n = 1 à n = 2, l'équivalence « F satisfaisable ⇒ G_F ≠ H » ou l'extraction 6.5 ne tombent.
- *Ce qui la lèverait.* Ajouter une colonne « 0 absorbant » au tableau. Elle sert dans les preuves écrites de L0.9 et de 1.6 (rails (1, 0)). Pour les conclusions testées, elle ne sert pas. Corriger les deux parenthèses.

**O2 · Idempotence pour les circuits de P_F et Q_F. [mineure]**
- *Endroit.* Tableau des hypothèses, ligne « 6.1 circuits, 6.4 extraction avec circuits ».
- *Argument.* Le développement de P_F rencontre chaque a ∈ A_F une seule fois. Les motifs de Q_C forment une partition. Ni l'un ni l'autre n'a besoin de l'idempotence. Seuls le circuit de H (2.3) et l'extraction 6.4 (absorption par H) en ont besoin.
- *Ce qui la lèverait.* Scinder la ligne.

**O3 · Restitution sans symétrie : l'écart à la minoration est réel, pas seulement inconnu. [mineure]**
- *Endroits.* Partie 4, point 1, et « Ce qui n'est pas démontré », puce sur la restitution.
- *Témoin.* `t3_jeux.py` calcule la valeur exacte par un programme linéaire sur tous les arbres adaptatifs.
  - Plus petit cas : 𝔹, n = 1, 𝒵 = {(0, 1)}, q = 1. Valeur exacte 1/2, L_q = 1/3, ε* = 1/2. La minoration L_q seule n'est pas atteinte.
  - Même max(L_q, ε*) ne suffit pas : sur 400 familles abstraites non symétriques, la valeur exacte le dépasse dans 105 cas. Exemple : N = 4, un seul point, D = {1}, q = 2. La valeur exacte vaut 3/4, alors que L_q = 3/5 et ε* = 1/2.
- *Ce qui la lèverait.* Écrire que la minoration L_q (et même max(L_q, ε*)) n'est pas atteinte en général sans symétrie, avec ce témoin. La valeur exacte reste calculable pour 𝒵 fini (programme linéaire fini sur les arbres) ; ce qui manque, c'est une formule fermée.

**O4 · Coût en tests du calcul de D(z) : seul un procédé est compté, l'optimum est ouvert. [mineure]**
- *Endroits.* Partie 2, point 2 ; 2.2.
- *Argument.* « Exactement 1 + 2·Σ|π_k(D)| » est le coût de ce procédé, pas le coût minimal. La minoration n + 1 vaut tout procédé, et l'écart va jusqu'à un facteur 2|D|. Dans une chaîne, où l'on sait d'avance que |D| ≤ 1, on n'a pas besoin de tester l'enfant 1 quand l'enfant 0 est vivant. On obtient alors n + 1 tests, ce qui atteint la minoration. Le procédé du texte en fait jusqu'à 1 + 2n.
- *Ce qui la lèverait.* Ajouter à « Ce qui n'est pas démontré » que le nombre optimal de tests n'est connu qu'entre n + 1 et 1 + 2n|D(z)|, et qu'il dépend de ce qu'on sait de S. Préciser aussi que le compte d'opérations n'est donné que pour n ≥ 2.

**O5 · « v variables » : une variable déclarée sans occurrence casse la bijection. [à corriger]**
- *Endroits.* Partie 6, points 2 et 4 ; 6.2 (« en bijection avec les affectations satisfaisantes des v variables ») ; 6.4 (« exactement v tests »).
- *Témoin.* F = (x₀), avec les variables déclarées {x₀, x₁}. Les affectations satisfaisantes des deux variables sont 2, mais |A_F ∩ B_F| = 1 (`t4_sat.py`, dernière ligne). Dans 6.4, la variable sans occurrence donne Φ_x^1 = Φ_x^0 = 1 : son test est inutile.
- *Ce qui la lèverait.* Définir v comme le nombre de variables qui ont au moins une occurrence, ou bien écrire « en bijection, à un facteur 2^{(variables sans occurrence)} près ». La satisfaisabilité n'est pas touchée.

**O6 · Calculabilité de ρ(S) pour S fini : la lacune n'est pas nommée. [mineure]**
- *Endroits.* 1.9 ; « Ce qui n'est pas démontré », première puce.
- *Argument.* max_z |D(z)| croît en n et se stabilise sous ν(S), mais aucune borne sur le rang de stabilisation n'est connue. On ne sait donc pas calculer ρ(S), même pour S fini : l'énumération à n fixé ne donne qu'une minoration. Le texte dit « on ne sait pas à partir de quel n » sans en tirer cette conséquence.
- *Observation hors du texte.* 𝒫(ℤ₅) a aussi ν = 3 (cinq triplets admissibles, translatés les uns des autres) et max|D| = 2 pour n = 2 (exhaustif) et n = 3, 4 (recherche locale). La non-atteinte de ν n'est donc probablement pas propre à 𝒫(ℤ₄). C'est un calcul, pas un théorème.
- *Ce qui la lèverait.* Une phrase dans « Ce qui n'est pas démontré ».

**O7 · La multiplicativité est nécessaire à la détermination sous (b) : un témoin existe dans le texte sans être exploité. [mineure]**
- *Endroits.* Partie 2, point 5 ; 2.5.
- *Témoin.* Π₃ est séparé par trois applications additives vers des chaînes (K minimal = 3, `t1_partie1.py`), et la détermination y échoue en z = ({0}, {1}). La borne (b) tient avec l'additivité seule ; la détermination, non.
- *Ce qui la lèverait.* Ajouter cette phrase sous 2.5. Elle justifie aussi la case « oui (morphismes multiplicatifs) » du tableau.

**O8 · Partie 7, phrase de tête : « Les théorèmes de jeu (parties 3 à 5) valent pour tout prolongement ». [mineure]**
- *Argument.* 7.0 précise, à juste titre, que seules 3.2 à 3.7, 4.3, 4.4, 5.2 et 5.3 survivent. Le point 4.5 (injectivité) et le point 4.6 (extinction, L0.8) dépendent du prolongement. Pour les trois variantes de la partie 7, l'argument de 4.6 se refait (par l'extinction des rails), mais ce n'est pas écrit.
- *Ce qui la lèverait.* Remplacer « parties 3 à 5 » par la liste de 7.0.

**O9 · Portée en bits des exemples de la partie 7 et de « ν infini ». [mineure]**
- *Endroits.* 7.3 (ℕ, Z_{i,1} = 2^{2^{i−1}}) ; 1.6 (parties finies de ℤ, Z_{i,1} = {3^{i−1}}).
- *Argument.*
  - Dans 7.3, les rails ont jusqu'à 2^{n−1} + 1 bits, et f̂(z) en a de l'ordre de 2N. « Une évaluation lit f entière » repose sur des éléments de taille exponentielle. Avec des éléments de b bits, une évaluation rend au plus b bits, et il faut au moins N/b évaluations pour lire f.
  - Dans l'exemple « ν infini », H(z) est une partie de taille de l'ordre de N².
  - L'exemple ℤ_max de 7.2 utilise, lui, des entiers de O(n) bits : il n'est pas touché.
- *Ce qui la lèverait.* Une phrase dans « Portée ». Le coût en bits est hors du périmètre, mais la conclusion de 7.3 en dépend.

**O10 · « Questions et réponses » : « K pour K morphismes séparants ». [mineure]**
- *Endroit.* Première réponse.
- *Argument.* K est une majoration atteinte dans 𝔹^K, pas la valeur dans tout semi-anneau de la classe : une chaîne séparée par K copies de l'identité a ρ = 1 (texte, 1.4).
- *Ce qui la lèverait.* « au plus K ».

Aucune objection bloquante.

## Portée des garanties

| Garantie | Hors des semi-anneaux commutatifs | Autre prolongement que f̂ | Vérificateur qui lit le circuit | Coût en bits des éléments |
|---|---|---|---|---|
| Partie 1 : \|D\| ≤ ν ≤ β ≤ log₂\|S\|, cas (a) à (d) | **Transfert.** Les preuves n'utilisent pas la commutativité. Dans les matrices booléennes 2 × 2 : ν = 3, β = 4, max\|D\| = 2 (n ≤ 2, exhaustif), irrédondance vérifiée. | **Ne se transporte pas.** Sans masque ou sans carrés, \|D\| = N (7.1, 7.2), dans ℤ_max et dans Λ. | Sans objet (énoncé sur les valeurs). | Transfert : l'énoncé ne compte pas les bits. Les exemples d'atteinte infinie (parties finies de ℤ) utilisent des éléments de taille exponentielle (O9). |
| 2.1 localisation, 2.4 coût exact \|D(z)\| en requêtes | **Transfert,** vérifié dans les matrices 2 × 2. | Faux pour les variantes : sans masque, le coût est N au point « tout à 1 » (7.1). | Sans objet. | Transfert. |
| 2.2 calcul de D(z) sans requête | **Transfert** du procédé (contrôlé dans les matrices 2 × 2). Le compte d'opérations utilise le circuit commutatif de H, à refaire. | Le test « H ⊕ U_p² ≠ H » repose sur l'absorption par H : ouvert pour un autre prolongement. | Sans objet. | Les tests d'égalité coûtent la taille des éléments, non comptée. |
| Reconnaissance : D(z), un point distinguant, un S à ν petit | D(z) : oui, ≤ 1 + 2n\|D\| tests. Un point distinguant a : le point cohérent de a, si 𝒵 le contient. | — | — | ν(S) : calculable pour S fini, par énumération exponentielle en β. ρ(S) : **étape ouverte** (O6). |
| Partie 3 : ε* = (1 − κ_q)/(2 − κ_q) | **Transfert :** aucune propriété algébrique ne sert. | **Transfert** (7.0), avec D_g. | **Ne se transporte pas.** Le circuit de G_a = H ⊕ u_a² nomme a ; un lecteur du circuit décide avec une erreur 0, sans évaluer. | Transfert : le modèle compte les évaluations, pas les bits. |
| Partie 4 : L_q, valeur sous symétrie | Transfert (4.3, 4.4). 4.6 utilise L0.8, qui tient sans commutativité. | 4.3 et 4.4 : transfert. 4.5 et 4.6 : à refaire pour chaque prolongement (O8). | Ne se transporte pas (même raison). | Transfert. |
| Partie 5 : région s ≥ c(1 − κ_q) | Transfert. | Transfert. | Ne se transporte pas. Un prouveur peut alors pointer un monôme dans le circuit. | Transfert. |
| 6.2 identité, 6.3 certificat, 6.5 extraction en boîte noire | **Transfert,** vérifié dans les matrices 2 × 2, avec P_F et Q_F définis par leurs sommes. | Sans objet. | Hors du modèle. | r évaluations ; le coût en bits de H(z^{(p)}) n'est pas compté. |
| 6.1 circuits polynomiaux, 6.4 extraction par circuits | **Ne se transporte pas tel quel.** Dans les matrices 2 × 2, les circuits factorisés diffèrent des sommes en 36 points sur 265, et la récurrence de H échoue. L'existence de circuits polynomiaux est une **étape ouverte**, comme le texte le dit. | Sans objet. | Sans objet. | Taille linéaire en portes ; les bits ne sont pas comptés. |

## Limites

- **Domaine des essais exhaustifs.**
  - n = 1 et 2 pour 𝔹, C₃, 𝔹², Λ, Π₃, 𝒫(ℤ₃), 𝒫(ℤ₄), 𝔹³ et les matrices 2 × 2.
  - n = 3 pour 𝒫(ℤ₄) (16 777 216 points) et pour L₅ et L₈.
  - Axiomes des L_s pour s ≤ 12.
  - ℤ_max sur la boîte {−∞, −2, …, 2}.
  - Semi-anneaux non absorbants de taille ≤ 4.
- **Essais par échantillon ou recherche locale.**
  - 𝒫(ℤ₄) pour n = 4 à 6, et 𝒫(ℤ₅) pour n = 3 et 4.
  - Jeux sur familles abstraites (N ≤ 8, q ≤ 3, au plus 4 points de base, translatés compris sous symétrie).
  - 3-SAT : r ≤ 9 et au plus 4 clauses, sur des points tirés au hasard.
- **Familles abstraites.** Les jeux portent sur des partitions arbitraires de D(z), sans vérifier qu'elles se réalisent dans un semi-anneau. C'est légitime pour les parties 3 et 4, dont les preuves n'utilisent que cette structure. En revanche, ces jeux ne témoignent de rien pour la partie 1.
- **Non vérifié.**
  - La forme publiée des résultats cités. Je n'ai lu aucune source.
  - La formule non commutative de H attribuée à B.
  - La dualité forte κ_q = 1/τ*, que le texte n'utilise pas.
  - L'antériorité.
  - Les questions de mesurabilité (parties 3 à 5) pour S infini.
- **Applications additives du cas (b).** K minimal n'a été calculé que pour sept semi-anneaux de taille ≤ 8, via les chaînes d'idéaux.
- **Pas de preuve à la main de la liste des triplets admissibles de 𝒫(ℤ₄).** Je l'ai seulement recalculée.

## Programmes et sorties

Dans `laboratoire/05_PROOFS/CRITICISM/CYC-0097-temoins/`. Relance : `python3 -I -B <script>`. Le programme C se compile avec `cc -O2 t2_pzm.c`.

- `semi.py` : semi-anneaux par tables (𝔹, C₃, 𝔹^K, Λ, Π₃, 𝒫(ℤ_m), L_s, matrices 2 × 2), axiomes, u_a, H, D, ν et β.
- `jeux.py` : valeur exacte des jeux de décision et de restitution, par génération de colonnes. Un simplexe exact en rationnels (règle de Bland) est confronté à la meilleure réponse, calculée par programmation dynamique sur tous les arbres, adaptatifs ou non. Le module calcule aussi κ_q et (M_q, M′_q).
- `t1_partie1.py` → `sortie_t1.txt` : axiomes, ν, β, max|D| ; L_s ; ℤ_max ; K minimal du cas (b).
- `t2_pzm.c` → `sortie_t2.txt` : 𝒫(ℤ₄) n = 2, 3 exhaustif, n = 4 à 6 par échantillon et recherche locale ; 𝒫(ℤ₅).
- `t3_jeux.py` → `sortie_t3.txt` :
  - valeurs témoins, en adaptatif et en non adaptatif ;
  - l'exemple 4.7 ;
  - Fano contre triples ;
  - 400 familles sans symétrie pour la décision, et 400 pour la restitution (O3) ;
  - 300 familles symétriques.
- `t4_sat.py` → `sortie_t4.txt` : circuits comptés, sommes brutes, identité, extractions 6.4 et 6.5, dix cas dégénérés, 150 formules aléatoires, variable sans occurrence (O5).
- `t5_hyp.py` → `sortie_t5.txt` : matrices 2 × 2 (commutativité), 38 semi-anneaux non absorbants (O1), semi-anneau nul.
