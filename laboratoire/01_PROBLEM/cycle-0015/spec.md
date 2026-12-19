# CYC-0015 · Compter les fonctions dans les profils quadratiques et cubiques

## Modèle et tirage

Pour n≥4 entier, N=2ⁿ. Eₘ est l’ensemble des **fonctions distinctes** de n variables calculables par un DAG intérieur non uniforme d’au plus m portes. La base B₂ contient les seize fonctions binaires. Les constantes et la sortie sur un fil sont gratuites, la profondeur et le partage sont libres. F est uniforme dans Eₘ. Écrire tₛ pour le coefficient du monôme d’indice S dans son unique polynôme multilinéaire sur le corps binaire. Soustraire la fonction affine qui interpole F en 0 et aux vecteurs unités préserve ces coefficients pour |S|≥2.

Reprendre **la projection mixte** de CYC-0011. Poser k=⌊(n−2)/2⌋, K=2ᵏ, I={3,…,k+2}. Pour i∈I lire Zᵢ=t_{1i} et Yᵢ=t_{12i}. La loi de (Z,Y) est ρ, et sa marginale en Y est ρᵧ. Après l’ajout d’un polynôme quadratique homogène à coefficients équitables indépendants, la loi projetée est Uₖ×ρᵧ. Sur un syndrome uniforme les deux vecteurs sont indépendants uniformes. Uₖ désigne l’uniforme sur k bits. Tous les événements de la projection sont accessibles à des DAG extérieurs B₂ de taille totale ≤nN sur les fils du quotient, par extraction des k cubiques en 3k XOR puis disjonction de mintermes sur 2k bits. Chaque test a son propre budget.

## Lemme de masse candidat

Pour une fonction de Eₘ, relever **s**=|Y|, **u**=nombre de positions où Yᵢ=Zᵢ=1 et **v**=nombre de positions où Yᵢ=0, Zᵢ=1. Soit hₛᵤᵥ l’effectif de ces fonctions, Hₛ=∑ᵤ,ᵥ hₛᵤᵥ et A=|Eₘ|. Les indices satisfont 0≤s≤k, 0≤u≤s et 0≤v≤k−s. Poser wₛᵤᵥ=binom(s,u)·binom(k−s,v) et former les deux entiers

$$D_1=\sum_{s,u,v}\big|K h_{suv}-w_{suv}H_s\big|,\qquad
D_2=\sum_{s=0}^k\big|K H_s-\tbinom{k}{s}A\big|.$$

**Pour tout c réel ≥1, tout β réel fixé dans (0,1/4], tout entier n₀≥4, il existe un entier n≥n₀ tel que**

$$m=\lfloor 2^{\beta n}/(cn)\rfloor-n-1\ \ge n,\qquad 2(D_1+D_2)\le K A.$$

Les deux entiers, les effectifs et le seuil sont pris au **même n** et au **même m**. Le seuil bas de Gap-MCSP est a=m+n+1 et le seuil haut b=⌊2^(βn)⌋. À c et β fixés, m/n tend vers l’infini. La seule condition de recevabilité supplémentaire est m≥n, satisfaite à partir d’un rang.

## Vérification et portée

Établir pourquoi les permutations des indices de I conservent Eₘ et rendent la masse d’un profil constant à l’intérieur de chaque classe (s,u,v). Comparer alors (D₁+D₂)/(2KA) à la somme des variations totales TV(ρ,Uₖ×ρᵧ)+TV(ρᵧ,Uₖ), avec TV(P,Q)=½∑|P−Q|. Cette somme mesure exactement les maxima **restreints à la projection** et minore la somme générale Bₙ+Rₙ de CYC-0011. Une preuve du candidat fermerait cette condition nécessaire. Elle laisserait à contrôler les tests qui lisent le reste du quotient. Une réfutation fournirait un c, un β et un n₀ tels que pour chaque n≥n₀ recevable, 2(D₁+D₂)>KA. Elle réfuterait aussi le critère suffisant de CYC-0011. Elle ne construirait pas un séparateur correct de la promesse. Même le succès du critère complet de CYC-0011 ne donnerait que le seuil N log₂ N, inférieur au N^(1+ε) de la magnification vers P ≠ NP.

Pour contrôler un calcul fini, donner n,m,k et A, les effectifs des classes, les deux distances rationnelles et le verdict au seuil. Chaque fonction compte une fois même lorsque plusieurs DAG la calculent. Une propriété de support ou un tirage uniforme de descriptions ne fournit pas ces effectifs. Examiner n=6 avec m=1,2 comme calibrations et une propriété quantitative vérifiable pour le couple c=1, β=1/4, n=52, m=104. Si la fréquence asymptotique reste ouverte, isoler les masses qu’il faudrait encore borner. Une violation à une longueur isolée porte sur cette longueur.
