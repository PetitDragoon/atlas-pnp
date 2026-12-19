# CYC-0097 · Carte des obligations

## Questions et réponses

**Que faut-il prouver pour répondre aux questions 1 et 2 ?** Un seul fait d'ordre : un indice distingué en z n'est jamais sous la somme des autres. Tout le reste en découle par la monotonie du produit et la scission d'une somme.

**Que faut-il prouver pour l'erreur optimale ?** Deux choses séparées. D'abord que tout algorithme, sur la fonction nulle, suit un chemin fixe et ne voit rien d'un témoin non couvert. Ensuite la valeur d'un jeu de couverture, et la condition qui la ramène à un seul nombre.

**Quel calcul départage le plus vite ?** L'énumération de tous les points des six semi-anneaux finis de l'énoncé, pour n = 1 et 2, puis la valeur exacte du jeu de couverture par un programme linéaire en arithmétique rationnelle.

## Ce que le carnet savait déjà

- Le dépôt `litterature` du bibliothécaire (empreinte c9b916a4…b8c7) a interrogé le carnet par le sens avec quatre requêtes (erreur exacte de la recherche d'une aiguille ; prolongement dans un semi-anneau idempotent et test d'identité en boîte noire ; preuve interactive en boîte noire ; décider contre restituer) et par les mots (« group testing », « largeur demi-treillis », « tropical identité », « Bloniarz », « Fortnow Sipser »). Elles ont rendu les deux fiches du 15 décembre (masque, erreur optimale), la passe du 11 décembre, la résolution d'IP = PSPACE et la famille 284.
- **Acquis du carnet.** La borne par la largeur et la localisation (fiche du masque) ; la valeur de l'erreur, la restitution et la région (c, s) (fiche de l'erreur optimale) ; leurs preuves par un seul lecteur (rapport O) ; la borne de décision q ≥ N/2 à erreur 1/3 pour une lecture mot par mot (famille 284).
- **Acquis du dépôt de littérature, à contrôler par les explorateurs.**
  - La largeur d'un demi-treillis et 2^largeur ≤ |S| sont publiés (Ditor 1984, § 4 ; Notaro 2025, définition 8 et lemme 9). L'irrédondance des indices distingués n'est pas retrouvée : c'est le pas propre au cycle (L2).
  - Le passage de κ_q à C_q/N sous symétrie est un corollaire d'une proposition sur les hypergraphes transitifs (Scheinerman et Ullman 1997, proposition 1.3.4, connue par une citation). La valeur (1 − κ_q)/(2 − κ_q) n'est pas retrouvée ; elle est sans doute du folklore pour la fonction OU.
  - Bloniarz, Hunt et Rosenkrantz 1984 ont déjà le prolongement sans masque, les deux rails et la difficulté coNP de l'équivalence. Le masque et l'extraction par scission ne sont pas retrouvés.
  - Fortnow et Sipser 1988 donnent l'oracle où coNP n'a pas de preuve interactive. La région exacte (c, s) n'est pas retrouvée.
  - Aucun PDF n'a été ouvert : ces verdicts reposent sur des résumés et des pages partielles.

## Obligations

Dans l'énoncé, D(z) = {a : G_a(z) ≠ H(z)}.

| Lemme | Énoncé | Dépend de | Difficulté | Test qui le réfuterait |
|---|---|---|---|---|
| L0 · Ordre | Dans S idempotent : x ≤ y ⇒ wx ≤ wy ; x ⊕ y ≤ h si et seulement si x ≤ h et y ≤ h ; a ∈ D(z) si et seulement si u_a(z)² ≰ H(z). | aucun | facile | aucun (définitions) |
| L1 · Cube | En un point cohérent w, u_a(w) = [a = w], H(w) = 0, f̂(w) = f(w). Les sommes booléennes de H et de G_a valent 0 et 1. | aucun | facile | énumération pour n ≤ 3 dans les sept semi-anneaux de l'énoncé |
| L2 · Irrédondance | Si a ∈ D(z), alors u_a(z) ≰ ⊕_{b∈D(z)∖{a}} u_b(z). | L0 | facile | un point z d'un semi-anneau fini où un u_a, a ∈ D(z), est sous la somme des autres |
| L3 · Bornes | \|D(z)\| ≤ β(S), taille maximale d'une famille irrédondante. β = 1 pour une chaîne ; ≤ K pour K morphismes séparants vers des chaînes ; ≤ ⌊log₂\|S\|⌋ si S est fini. | L2 | facile à moyenne (le cas fini demande l'injection des parties) | maximum de \|D(z)\| par énumération dans 𝔹, C₃, 𝔹², Λ, Π₃, 𝒫(ℤ₃), n = 1 et 2 |
| L4 · Optimalité et non-optimalité | La borne K est atteinte dans 𝔹^K pour K ≤ 2ⁿ. β(S) n'est pas toujours atteint. | L3 | facile | Λ : β = 2, à comparer au maximum énuméré |
| L5 · Localisation | f̂(z) = H(z) ⊕ ⊕_{a∈D(z), f(a)=1} u_a(z)². | L0 | facile | énumération de toutes les f pour n = 2 |
| L6 · Préfixes | Pour un préfixe p, avec U_p la somme des u_a qui le prolongent : U_p(z)² ≰ H(z) si et seulement si D(z) contient un prolongement de p. D(z) se trouve en O(n(1 + \|D(z)\|)) tests, sans requête à f. | L0 | moyenne (identité du carré d'une somme) | comparaison avec l'énumération brute, n ≤ 4 |
| L7 · Coût exact d'une évaluation | Le calcul exact de f̂(z) par requêtes à f coûte \|D(z)\| requêtes au pire cas déterministe. La valeur ne détermine pas toujours f sur D(z). | L5 | moyenne (la minoration demande un argument d'adversaire) | Π₃ et 𝒫(ℤ₃) : deux fonctions distinctes sur D(z) de même valeur |
| L8 · Chemin fixe | Sur f ≡ 0, un algorithme déterministe suit un chemin fixe, de réunion U. Sur δ_a avec a ∉ U, il suit le même chemin et rend la même réponse. | L0 | facile | aucun (récurrence) |
| L9 · Valeur du jeu | L'erreur optimale de la décision vaut (1 − κ_q)/(2 − κ_q), où κ_q est la meilleure couverture garantie à tous les témoins par une loi sur les réunions de q ensembles D(z), z ∈ 𝒵. | L8 | moyenne (minoration par conditionnement, stratégie par égalisation) | programme linéaire exact sur les six témoins, q = 1, 2, 3 ; recherche d'une stratégie meilleure par énumération pour n = 1 |
| L10 · Symétrie | L'échange des deux rails de la coordonnée i envoie D(z) sur D(z) ⊕ eᵢ et laisse H inchangé. Si 𝒵 est stable par ces échanges, κ_q = C_q/N, avec C_q la plus grande réunion. | L0 | facile | n = 1, un seul point autorisé : C₁ = 1 mais erreur 1/2 |
| L11 · Restitution | L'erreur de restitution est ≥ (N − C_q)/(N + 1). Elle est atteinte sous symétrie si la réponse en z désigne le témoin dans D(z). Sinon elle peut être strictement plus grande. | L8, L10 | moyenne | Π₃, n = 1, q = 1 : valeur exacte par énumération des stratégies ; valeurs pour n = 2 inconnues |
| L12 · Région interactive | Les couples (c, s) réalisables sont ceux où s ≥ c·(1 − κ_q). Le prouveur et le nombre de tours n'apportent rien. | L8, L9 | moyenne (le prouveur honnête pour H ne dépend pas de a) | un protocole à un tour qui ferait mieux sur 𝔹, n = 2, q = 1 |
| L13 · Identité 3-SAT | P_F ⊗ Q_F ⊕ H = H ⊕ ⊕_{a∈A_F∩B_F} u_a². Donc G_F ≡ H si et seulement si F est insatisfaisable, et tout z où ils diffèrent certifie la satisfaisabilité. P_F, Q_F et H ont des circuits de taille O(r). | L0, L1 | facile à moyenne | formule vide, clause vide, tautologie, variable répétée, clauses répétées ; formules aléatoires r ≤ 7 |
| L14 · Extraction | D'un z où G_F(z) ≠ H(z), on tire une affectation satisfaisante en O(r) opérations et v tests d'égalité, dans tout S idempotent muni d'un test d'égalité. | L0, L13 | moyenne | semi-anneaux qui ne sont pas des chaînes : 𝔹³ × ℤ_max, 𝒫(ℤ₇) |
| L15 · Nécessité | Sans masque, une évaluation peut lire « il existe » sur tout le cube. Sans carrés, une évaluation peut distinguer les 2ⁿ indices dans une chaîne. Sans idempotence, sur un corps, deux prolongements distincts diffèrent presque partout. | aucun | facile | les trois exemples explicites |

## Dépendances

- L0 porte tout. L2 porte les questions 1 et 2 (L3 à L7).
- L8 porte les questions 3 à 5 (L9 à L12) ; L10 ne sert qu'à passer de κ_q à C_q.
- L13 et L14 (question 6) ne dépendent que de L0 et L1.

## Ce qui est le plus exposé

1. **L9.** La minoration conditionne par la réponse sur la fonction nulle. Vérifier qu'elle couvre les algorithmes qui répondent « non nul » sans avoir rien vu, et ceux qui s'arrêtent avant q évaluations.
2. **L11.** La borne (N − C_q)/(N + 1) n'est pas atteinte sans injectivité. La vraie valeur dans Π₃ et 𝒫(ℤ₃) pour n = 2 n'est pas connue.
3. **L7.** La minoration vaut pour le pire cas. Un énoncé « toute f coûte \|D(z)\| » est faux hors des semi-anneaux séparés par des chaînes.
4. **L3, cas (b).** « Séparé par K morphismes » : vérifier que chaque morphisme désigne au plus un indice, même quand le produit de la chaîne d'arrivée n'est pas simplifiable.
