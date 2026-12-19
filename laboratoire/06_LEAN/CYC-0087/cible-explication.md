# CYC-0087 · Cible Lean figée par la direction (7 décembre 2026)

## Questions et réponses

**Que dit la cible ?** Pour tous k, r ≥ 1, il existe une liste finie de termes « coefficient entier × monôme × axiome de P(G_{k,r}) », chacun de degré au plus 3, dont la somme vaut 2·T(C₀) − (2k + 1) en toute valeur entière des variables. T(C₀) = Σ_v Σ_a x_{v,a}·x_{v+1,a+1} est le nombre de pas « montants » sur le cycle de base.

**Pourquoi cela donne-t-il d_NS^{𝔽₂}(G_{k,r}) ≤ 3 ?** Une égalité de polynômes à coefficients entiers qui vaut en tout point de ℤ^m est une égalité dans ℤ[x], car ℤ est un anneau intègre infini. On la réduit modulo 2 : le membre de droite devient 1, et on obtient Σ g_p·p = 1 dans 𝔽₂[x] avec deg(g_p·p) ≤ 3. Ce passage, classique, reste hors de Lean ; l'auditeur le contrôle.

**Que ne dit-elle pas ?** Le minorant (« aucune réfutation de degré 2 ») n'est pas dans la cible : il garde le niveau de sa preuve écrite et calculée. Rien n'est dit sur ℚ.

## Codage

- Sommets : (v, i) ↦ i·(2k + 1) + v, pour v < 2k + 1 et i ≤ r ; z ↦ (r + 1)(2k + 1). Il y a donc (r + 1)(2k + 1) + 1 sommets.
- Couleurs : Fin 3, avec a + 1 calculé modulo 3.
- Un terme est (c, m, (étiquette, u, v, a, b)) :
  - étiquette 0 : S_u = x_{u,0} + x_{u,1} + x_{u,2} − 1, degré 1 ;
  - étiquette 1 : A = x_{u,a}·x_{v,a}, avec uv une arête de G_{k,r} ;
  - étiquette 2 : U = x_{u,a}·x_{u,b}, avec a ≠ b ;
  - étiquette 3 : B = x_{u,a}² − x_{u,a}.
- La condition de degré est longueur(m) + deg(axiome) ≤ 3.
- L'adjacence codée a été comparée par programme à la définition de M_r(C_{2k+1}) de l'énoncé, pour 1 ≤ k, r ≤ 5 : mêmes arêtes, (2k + 1)(2r + 2) arêtes, aucune boucle.

## Contrôles faits avant le gel

- La proposition s'élabore dans l'environnement de `correspondance_lean` (Lean 4.24.0, `import Lean`, `import Std`, `-DwarningAsError=true`) : code 0.
- Elle est vraie si l'identité entière du rapport C (§ 4) l'est : C a vérifié 2T(C₀) − n = Σ g_p·p par développement exact pour 1 ≤ k, r ≤ 12. C oriente t par a − 1 ; l'autre orientation diffère d'une somme de (E1), de degré 2, donc la cible ne dépend pas de ce choix.
- Les rapports A (D4) et B (D7) affirment la même appartenance W(C₀) ∈ I₃ sur ℤ, par une autre voie.
