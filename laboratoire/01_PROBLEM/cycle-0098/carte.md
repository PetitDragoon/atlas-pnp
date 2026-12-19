# CYC-0098 · Carte des obligations

Chaque obligation dit ce qu'il faut établir, ce qui est déjà acquis et ce qui compterait comme preuve. Les notations sont celles de l'énoncé figé. D_p(n) est pair (graduation).

| Code | Obligation | Acquis | Ce qui la remplit |
|---|---|---|---|
| L0 | Réduction par la graduation et les symétries : monômes équilibrés ; action de GL_n (X ↦ XG, Y ↦ G⁻¹Y), des permutations simultanées des lignes de X et des colonnes de Y, et de la transposition (X, Y) ↦ (Yᵀ, Xᵀ) | La graduation (cycle 96) | Un énoncé de réduction démontré : le certificat ou le témoin peut être pris invariant, ou équilibré, sans perte de degré |
| L1 | Majorant 2(n + 1) sur tout corps | Certificat déterminantiel cité (Kunisky et Yu 2026 ; Galesi et coauteurs 2023, § 3.2) | Un certificat explicite, vérifié pour n ≤ 4 |
| L2 | Minorant 2(n + 1) quand p > n, et sur ℚ | n = 2 (cycle 96, témoin moitié-moitié) ; n = 3 et 4 calculés | Un témoin dual explicite pour tout n, avec la condition exacte sur p sous laquelle il est licite |
| L3 | Majorant < 2(n + 1) quand p ≤ n | Certificats calculés pour (n, p) ∈ {(3, 2), (3, 3), (4, 2), (4, 3)} | Une famille explicite de certificats, pour tout n ≥ p, avec son degré |
| L4 | Table exacte de la question 1 | Les cases de l'énoncé | Certificat et témoin pour chaque case, ou la mention « non atteint » et sa raison |
| L5 | Loi de croissance à p fixé | Minorant n/2 + 1 du calcul polynomial (Galesi et coauteurs 2023, théorème 3.5) | Une formule, ou deux bornes démontrées pour tout n avec un écart explicite |
| L6 | Transport vers ℚ | — | Un témoin rationnel exact, ou un argument de réduction modulo p valide |
| L7 | Facultatif : XY = I_{2n} | — | Au moins une valeur exacte, comparée à I_{n+1} |
| L8 | Lien avec la conjecture C-559 pour les tenseurs généraux | C-559 (conjecture, cycle 96) | Une remarque : ce que le cas matriciel démontre ou réfute de C-559 |

## Points de contrôle

- **Le corps des certificats.** Un certificat sur 𝔽_p doit être vérifié sur 𝔽_p. Un certificat entier doit être vérifié sur ℤ, puis réduit.
- **Les témoins duaux.** Ils sont contrôlés sur tous les monômes du degré visé. Un calcul de rang doit dire sur quel corps il vaut.
- **Une valeur dite « observée »** ne remplit ni L2, ni L3, ni L5.
