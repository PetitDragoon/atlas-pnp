# CYC-0022 · Biais d’un coefficient cubique dans la boule entière

Pour tout entier n≥4, un circuit est un DAG non uniforme à n entrées, de profondeur et de partage libres, dont chaque porte à deux entrées calcule l’une des seize tables booléennes. Les constantes et la sortie sur un fil sont gratuites. La taille compte les portes. Eₘ(n) contient une fois chaque fonction de taille minimale au plus m. F est uniforme dans Eₘ(n). Soit t(F) le coefficient de x₁x₂x₃ dans le polynôme multilinéaire de F sur 𝔽₂. Il se lit par le XOR des huit valeurs obtenues en laissant varier les trois premières entrées et en fixant toutes les autres à zéro.

**Lemme candidat.** Pour tout réel c≥1, tout réel β∈(0,1/4] et tout entier n₀≥4, il existe un entier n≥n₀ tel que

$$
m=\lfloor 2^{\beta n}/(cn)\rfloor-n-1\ge n,\qquad
k=\lfloor(n-2)/2\rfloor,\qquad
\left|\Pr[t(F)=1]-\tfrac12\right|\le\frac1{8\sqrt{k}}.
$$

Écrire Aᵢ=|{F∈Eₘ(n) : t(F)=i}| et A=A₀+A₁. Le test entier est 16k(A₀−A₁)²≤A². Une réfutation demande un couple fixe (c,β) et une violation stricte à toute longueur recevable assez grande. Une mesure à c=1, β=1/4, n=52 donnerait m=104, k=25 et une fréquence cible entre 19/40 et 21/40, bornes incluses. La boule n=m=4 fournit un contrôle fini hors calendrier.

**Conséquence.** Pour Y, le vecteur des k coefficients de x₁x₂xᵢ d’indices 3 à k+2, et G tirée indépendamment dans la même boule, C-169 exige X=2ᵏ Pr[Y(F)=Y(G)]−1≤1/16. CYC-0017 a démontré X≥k(1−2 Pr[t(F)=1])². Le lemme proposé isole la condition de rang un. Les rangs supérieurs, la composante quadratique du quotient aux mêmes longueurs, les autres tests de taille n2ⁿ, puis la prémisse de magnification sur les circuits généraux de taille N^(1+ε) restent à traiter, avec N=2ⁿ. L’échec du certificat de collision laisserait ouverte la borne de variation totale.

**Jalon de recherche.** Donner une borne signée sur la population entière, une obstruction explicite à un argument de fréquence, ou une identité vérifiable isolant le terme encore inconnu. Préciser pour chaque résultat la population, le budget et le domaine en n.
