# CYC-0017 · Collisions du profil cubique dans la boule entière

Pour tout entier n≥4, poser N=2ⁿ, k=⌊(n−2)/2⌋, K=2ᵏ. Un circuit intérieur est un DAG non uniforme sur n entrées, à portes binaires arbitraires (les seize tables B₂), avec constantes et sortie sur un fil gratuites, profondeur et partage libres. Eₘ(n) contient une fois chaque fonction booléenne calculable avec au plus m portes. F et G sont tirées indépendamment et uniformément **avec remise** dans Eₘ(n). Elles peuvent coïncider. Dans la forme normale algébrique de F sur le corps binaire, Y(F) relève les k coefficients de x₁x₂xᵢ, i=3,…,k+2. Le passage au quotient affine conserve ces coefficients. Uₖ désigne l’uniforme sur les k bits.

**Lemme candidat.** Pour tout réel c≥1, tout réel β∈(0,1/4] et tout entier n₀≥4, il existe un entier n≥n₀ tel que
$$
m=\lfloor 2^{\beta n}/(cn)\rfloor-n-1\ge n,\qquad
X_n=2^k\Pr[Y(F)=Y(G)]-1\le 1/16 .
$$
Le budget et la longueur sont les mêmes pour les deux fonctions. Pour tout couple fixé, m/n tend vers l’infini. Si A=|Eₘ(n)| et aᵧ=|{F∈Eₘ(n) : Y(F)=y}|, le seuil exact est 16 K ∑ᵧ aᵧ² ≤17 A². Le critère d’abandon est un couple fixe et un rang après lequel l’inégalité stricte opposée vaut à **chaque** longueur recevable.

**Portée.** Cauchy–Schwarz donne TV(loi(Y),Uₖ)≤√Xₙ/2. Un succès garantirait l’écart cubique ≤1/8 aux longueurs retenues. Pour C-145 il faudrait encore un écart quadratique conditionnel ≤1/8 à ces mêmes longueurs, ou une autre répartition donnant la somme ≤1/4. Une réfutation du candidat porterait sur le certificat par collisions. La variation totale pourrait encore satisfaire 1/8. C-145 elle-même concerne une projection des tests sur le quotient accessibles à des DAG extérieurs d’au plus nN portes. Le critère complet de CYC-0011 et la prémisse N^(1+ε) de magnification vers P ≠ NP restent des obligations distinctes.

**Contrôles attendus.** Reconstituer les collisions de la boule entière à n=m=4 (hors calendrier). Vérifier au moins une conséquence ou obstruction calculable dans le régime du calendrier, notamment c=1, β=1/4, n=52, m=104. Toute restriction du tirage à une sous-famille doit être signalée. Donner l’énoncé quantifié exact du progrès, son coût en portes si un circuit intervient et l’obligation de fréquence encore ouverte.
