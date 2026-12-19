# CYC-0091 · Carte des obligations

Direction, 7 décembre 2026. Transmise à l'explorateur B avec l'énoncé. Chaque lemme porte sa dépendance, sa difficulté et le test qui pourrait le réfuter. Notations de l'énoncé : G_{k,r} = M_r(C_{2k+1}), codage booléen (B), (S), (U), (A), d_NS^F et d_PC^F.

## Ce que le carnet savait déjà et qui touche les obligations

- **Cycle 87** (clos le 7 décembre 2026 ; [fiche de résultat](../../../fiches/2026-12-07-degre-de-refutation-de-la-3-coloration-sur-les-mycielski-generalises.md) ; brouillon `laboratoire/05_PROOFS/DRAFTS/CYC-0087.md`).
  - Sur 𝔽₂, le degré vaut 3 : la majoration est vérifiée en Lean, et elle découle déjà de De Loera et al. 2010 et de Li, Lowenstein et Omar 2016.
  - Majorants : 4r + 7 sur tout corps (proposition 2.6) ; min(2k + 4, r + 5) sur ℚ.
  - Minorant : au moins 5 sur ℚ, au niveau 2.
  - Obstruction 2-adique (proposition 3.1) : tout design sur ℚ a un dénominateur pair.
  - Lemme ouvert L(d), avec ses quatre contraintes (§ 3).
  - Monotonie par homomorphisme (C-501, niveau 2). Le cas des sous-graphes est déjà publié (Li, Lowenstein et Omar 2016, lemme 3.3).
- **Solveurs du cycle 87**, réutilisables : `laboratoire/07_EXPERIMENTS/CYC-0087/` (C/ns_degre.py, B/ns_orbites.py, auditeur/audit_cyc87.py, auditeur/hom_recherche.py). Les relire avant de les relancer ; ce sont des programmes du laboratoire.
- **Krajíček 2019**, § 20.5.1 et p. 349, extraction locale `bibliotheque/.extraits/krajicek-2019/pages/` (p0366, p0472). Quand un système défini dans une structure munie d'une caractéristique d'Euler a une solution, on obtient des minorants de degré pour le Nullstellensatz et le calcul polynomial ; les bornes connues sont en log n et log log n.

## Lemmes

| Nº | Énoncé | Dépend de | Difficulté | Test qui pourrait le réfuter |
|---|---|---|---|---|
| L0 | **Transfert entre corps.** Pour tout graphe G, il existe un ensemble fini E(G) de premiers tel que d_NS^{𝔽_p}(G) = d_NS^ℚ(G) pour p ∉ E(G). | — | faible | Calculer d_NS sur 𝔽₃, 𝔽₅, 𝔽₇, un grand premier et ℚ pour les petits G_{k,r} ; repérer les premiers exceptionnels (2 en est un). |
| L1 | **Monotonie.** Si G → H est un homomorphisme, alors d_NS^F(G) ≥ d_NS^F(H). Homomorphismes G_{k,r} → G_{k',r} (k' ≤ k) et G_{k,r} → G_{k,r−2}. | — | faible | Rejouer `hom_recherche.py` ; vérifier qu'un design de H se tire en arrière en un design de G. |
| L2 | **Uniformisation.** La diagonale N ↦ G_{N+1,N} (ou une famille qui la contient par homomorphisme) se définit au premier ordre, par une seule taille N, dans une structure fixée. | — | faible à moyenne | Écrire les formules ; vérifier sur N ≤ 6 qu'elles redonnent exactement les arêtes. |
| L3 | **Admissibilité.** Le critère de minorant par caractéristique d'Euler s'applique à une famille définie avec des relations intégrées : un successeur cyclique et un ordre discret des niveaux. | L2 | moyenne (lecture, puis preuve si le cadre publié est trop étroit) | Le cadre publié n'admet que le langage pur d'un univers [n] : on cherche alors à redémontrer le critère pour une structure ordonnée, ou on conclut à l'issue (a). |
| L4 | **Lemme central.** Pour une infinité de premiers impairs p et tout ν ≥ 1, il existe une structure D, munie d'une caractéristique d'Euler forte à valeurs dans ℤ/p^ν (règle des fibres comprise), où le graphe défini a une infinité de niveaux et une 3-coloration propre définissable. | L2, L3 | élevée | **Cohérence :** avec un nombre fini r de niveaux, une telle structure contredirait la majoration 4r + 7 ; elle doit donc échouer pour r fixé. Modulo 2, elle doit échouer, puisque χ(C) = 2χ(E). |
| L5 | **Conclusion.** L0 + L1 + L4 donnent une fonction f qui tend vers l'infini et l'ensemble 𝒫 de la question 1 ; on en déduit L(d) pour tout d sur ℚ. | L0, L1, L4 | faible | Contrôler la gestion des classes de résidus modulo p^ν par les homomorphismes. |
| L6 | **Forme de la croissance.** Si le degré croît, il croît au plus comme log r. Modèle : la chaîne ordonnée des niveaux se comporte comme le principe d'induction (degré du Nullstellensatz en log n). | — | moyenne | Valeurs exactes de D_r = lim_k d sur 𝔽_p pour r = 1 à 6. Une croissance linéaire nette réfute L6. Un découpage dichotomique des niveaux qui donne une réfutation de degré O(log r) le confirme. |
| L7 | **Repli direct (si L3 ou L4 échoue).** Construire, pour p impair, des designs sur 𝔽_p de degré d pour G_{k,r}. Ils doivent annuler les trois voies de majoration du cycle 87 : K₀·μ, W(C₀)·μ et (2y₀ − 1)·μ. | L1 | élevée | Le design calculé au degré d pour G_{4,3} sur 𝔽₃ ou 𝔽₅ ; l'absence de design signale une réfutation. |
| L8 | **Petits cas.** Valeurs exactes de d_NS^{𝔽_p}(G_{k,r}) pour p ∈ {3, 5, 7} et un grand premier : en priorité G_{4,3} au degré 6, puis tout couple accessible. | — | coût de calcul | Certificats : une réfutation au degré d, et le rang qui l'interdit au degré d − 1. |

## Ordre conseillé

L1 et L0 d'abord : ils sont faibles, et la question 2 en dépend. L8 se calcule en parallèle, sous un plafond. Ensuite L2 et L3, qui décident si l'issue (a) du cadrage s'applique. L4 est le cœur ; L6 et L7 sont les replis, et L6 dit déjà si l'issue (b) menace.
