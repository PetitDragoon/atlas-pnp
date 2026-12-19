# CYC-0097 · Notes de la direction (transmises à aucun explorateur)

## Origine

Ouvert le 15 décembre 2026 sur décision de l'auteur du carnet. Cycle de consolidation : il soumet à des intervenants distincts deux résultats obtenus hors cycle, pour pouvoir les inscrire au registre des affirmations dans leur rédaction auditée.
- Le théorème sur le masque H et les prolongements G_a : [fiche du masque](../../../fiches/2026-12-15-le-masque-rend-le-prolongement-idempotent-muet.md).
- L'erreur optimale à q évaluations : [fiche de l'erreur optimale](../../../fiches/2026-12-15-erreur-optimale-a-q-evaluations-du-prolongement-masque.md).
- Preuves complètes : [rapport du contre-auditeur O](../../02_LITERATURE/passe-objet-manquant-2026-12-11/O-contre-audit.md).

Transformation d'origine : lire une évaluation hors du cube comme une somme dans l'ordre naturel d'un semi-anneau idempotent. Elle vient de la [passe sur l'objet manquant](../../../fiches/2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler.md), elle-même issue de l'[inventaire des transformations globales](../../../fiches/2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide.md).

## Séparation des rôles

La direction de ce cycle a écrit le rapport O. Elle n'écrit donc ni la démonstration, ni la critique, ni la formalisation, ni l'audit. Le rapport O et les deux fiches sont des pièces du carnet : le bibliothécaire les lit, A les reçoit par la littérature, C ne les voit pas.

## Ce que la direction sait et que l'énoncé ne dit pas

L'énoncé note D(z) ce que les fiches notent A(z), pour ne pas le confondre avec A_F.

- **Question 1.** Réponse attendue : |D(z)| ≤ β(S), la largeur du demi-treillis additif (taille maximale d'une famille dont aucun élément n'est ≤ la somme des autres). Valeurs : 1 pour une chaîne, K pour K morphismes séparants, ⌊log₂|S|⌋ si S est fini. Atteinte dans 𝔹^K pour K ≤ 2ⁿ. Non atteinte en général : 𝔹[ε₁..ε_K]/(εᵢε_j) a β = K + 1 et |D(z)| ≤ 1.
- **Question 2.** Localisation f̂(z) = H(z) ⊕ ⊕_{a∈D(z), f(a)=1} u_a(z)² ; découverte de D(z) par l'arbre des préfixes, en au plus 1 + 2n|D(z)| tests ; coût exact |D(z)| requêtes ; pas d'injectivité en général (plats affines).
- **Question 3.** Erreur optimale (1 − κ_q)/(2 − κ_q), où κ_q est la meilleure couverture garantie à tous les témoins par une loi sur les réunions de q ensembles D(z). Si 𝒵 est stable par l'échange des deux rails de chaque coordonnée, κ_q = C_q/N et l'erreur vaut (N − C_q)/(2N − C_q), où C_q est la taille maximale d'une telle réunion. Contre-exemple sans symétrie : n = 1, un seul point autorisé.
- **Question 4.** Minoration (N − C_q)/(N + 1), atteinte sous symétrie et injectivité de la réponse sur D(z). Dans Π₃, n = 1, q = 1 : décision 0, restitution 1/3.
- **Question 5.** Région s ≥ c·(1 − κ_q). Le prouveur n'apporte rien.
- **Question 6.** G_F = f̂ pour f l'indicatrice de A_F ∩ B_F ; extraction par scission d'une somme, en O(r) opérations et v tests, sans ordre total.
- **Question 7.** Sans masque, z = (1, 1) partout lit « il existe » sur tout le cube. Sans carrés, z ≡ −1 dans ℤ_max fait voir les 2ⁿ indices. Sans idempotence, sur un corps, Schwartz–Zippel joue en sens inverse.
- **Valeurs attendues sur les témoins** (n = 2, N = 4) : max |D(z)| = 1 dans 𝔹, C₃ et Λ ; 2 dans 𝔹², Π₃ et 𝒫(ℤ₃). C₁, C₂, C₃ = 1, 2, 3 dans les premiers et 2, 4, 4 dans les seconds. Erreurs de décision 3/7, 1/3, 1/5 et 1/3, 0, 0.

## Fragilités à faire éprouver

- Les preuves n'ont eu qu'un lecteur par résultat. Le noyau de la fiche du masque a été relu une fois par la direction de la consolidation.
- La valeur du jeu κ_q n'a jamais été recalculée par programme linéaire : elle repose sur la preuve. L'expérimentateur doit la recalculer exactement sur les témoins.
- La restitution dans Π₃ et 𝒫(ℤ₃) : la valeur 1/3 pour n = 1 est établie à la main ; les valeurs pour n = 2 ne sont pas connues de la direction.
- L'égalité κ_q = C_q/N sous symétrie repose sur A(σ_e z) = A(z) ⊕ e. À faire vérifier sur un semi-anneau non commutatif si l'on veut retirer la commutativité.
- Antériorité : Bloniarz, Hunt et Rosenkrantz 1984 contient déjà le prolongement sans masque ; Fortnow et Sipser 1988 et le lemme 4.3 d'Aaronson et Wigderson 2009 donnent la borne relative. La valeur exacte en C_q n'a été cherchée dans aucune source. Si elle est publiée, les affirmations correspondantes s'inscrivent comme résultat reproduit.

## Décision de recherche annoncée

1. **Si les deux résultats sont confirmés** par la démonstration, la critique et l'audit : ils entrent au registre dans leur rédaction auditée, la troisième porte de la fiche du 11 décembre est reformulée, et la piste « prolongement idempotent en boîte noire » se clôt comme outil local. On ne lui consacre plus de cycle.
2. **Ce qui ferait prendre une autre direction :** un semi-anneau idempotent où |D(z)| dépasse la largeur, ou une stratégie qui bat (N − C_q)/(2N − C_q) sous symétrie. L'un ou l'autre rouvrirait la question d'une amplification sans soustraction, donc la troisième loi de l'inventaire.
3. **Idée de C.** C part de l'énoncé seul. Une preuve différente de la même borne est conservée comme seconde démonstration. Une réponse différente se juge d'abord sur les valeurs exactes des témoins.

## Cible Lean

Le cycle vise le niveau 3. La [fiche du masque](../../../fiches/2026-12-15-le-masque-rend-le-prolongement-idempotent-muet.md) liste une cible (`mem_A_iff`, `irredondance`, `borne_finie`, `test_famille`), mais le projet Lean du laboratoire n'a pas Mathlib. Le formaliseur tente un développement autonome du lemme d'irrédondance et de la borne 2^{|D(z)|} ≤ |S|, ou documente la lacune. Aucune cible n'est figée à l'ouverture ; la direction décidera avant la phase 6, d'après la littérature et la carte.

## Plafond

Protocole 3, en version courte, sans générateurs : bibliothécaire, C, A, B, seconde recherche, rédacteur, expérimentateur, contradicteur, formaliseur, auditeur. Plafond : 12 appels d'agents. Coût attendu, d'après les trois derniers cycles de cette forme : 2,2 à 2,6 millions de tokens.
