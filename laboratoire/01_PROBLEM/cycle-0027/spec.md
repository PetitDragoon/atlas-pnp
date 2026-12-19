# CYC-0027 · Orientations du passage de M à M+1

Pour n≥4, un circuit est un DAG non uniforme à n entrées, de profondeur et partage libres, à portes binaires choisies parmi les seize tables booléennes. Les constantes et la sortie sur un fil sont gratuites. Soient s(F) la taille minimale, Eᵣ(n) l’ensemble des fonctions distinctes de taille au plus r et Vᵣ son cardinal. Le coefficient t(F) de x₁x₂x₃ dans la forme normale algébrique est la parité des huit valeurs obtenues en fixant à zéro les n−3 autres entrées. L’involution T(F)=F⊕x₁x₂x₃ retourne t. Elle modifie s d’au plus trois portes.

Pour b∈{0,1}, P_b(n,M) compte les fonctions F telles que s(F)=M, s(TF)=M+1 et t(F)=b. Chaque paire compte une fois par son extrémité intérieure. Posons Δ₀₁=P₀−P₁. Le dénominateur est V_M, y compris les fonctions absentes de ce passage.

**Lemme candidat.** Pour tout c≥1, tout β∈(0,1/4] fixés et tout entier n₀≥4, il existe un entier n≥n₀ tel que

$$
M=\lfloor 2^{\beta n}/(cn)\rfloor-n-1\ge n,\quad
k=\lfloor(n-2)/2\rfloor,\qquad
\frac{|\Delta_{01}(n,M)|}{V_M}\le\frac{1}{24\sqrt{k}}.
$$

Le test entier est 576kΔ₀₁²≤V_M². Pour réfuter ce lemme, il faut un couple fixe et une violation stricte à toute longueur recevable assez grande. À (c,β)=(1,1/4), les repères n=49 et n=52 ont respectivement M=49 et M=104. Une borne sur la masse d’une sous-famille ou une compensation en son sein demande un décompte du reste pour décider le test.

**Portée.** Pour i≥0, j≥1, i+j≤3, définir Δᵢⱼ comme le même solde avec s(F)=M−i et s(TF)=M+j. Pour chaque longueur, D_M=∑_{F∈E_M}(−1)^t(F) est exactement la somme des six Δᵢⱼ. C-208 demande |D_M|/V_M≤1/(4√k). La direction retient un sixième de ce seuil comme cible de travail pour Δ₀₁. Si les six bornes de cette taille tiennent aux mêmes longueurs, C-208 y est satisfaite. Les signes des six termes peuvent se compenser. Le seul passage adjacent, dans l’un ou l’autre sens du test, laisse ouverts C-208, C-169 et le seuil de magnification vers P ≠ NP.

**Objet recherché.** Établir une borne relative de ce passage ou isoler une contribution signée contrôlable avec ses longueurs, son budget exact et sa population. Un témoin individuel devra certifier les deux tailles minimales.
