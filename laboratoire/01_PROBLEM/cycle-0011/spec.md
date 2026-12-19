# CYC-0011 · Que reste-t-il de l’avantage après un masque quadratique ?

## Objets et conventions

Fixer n entier ≥2 et N=2ⁿ. Eⱼ contient une fois chaque fonction distincte F de n bits calculable par un DAG d’au plus j portes de la base B₂ (les seize fonctions binaires). Sources constantes 0 et 1 et sortie directement sur un fil sont gratuites. Profondeur et partage sont libres. Tirer F uniformément dans Eₘ. Aucune hypothèse de tirage efficace.

Les adresses pivots sont P={0,e₁,…,eₙ}. Soit L_F l’unique fonction affine coïncidant avec F sur P. Le quotient par les fonctions affines a r=N−n−1 coordonnées. Il est représenté par Q(F)=(F(x)⊕L_F(x)) pour x hors de P, dans l’ordre des adresses. Sa loi ν donne au syndrome s la masse |{F∈Eₘ : Q(F)=s}|/|Eₘ|. U désigne la loi uniforme sur les 2ʳ syndromes.

Tirer indépendamment des bits uniformes hᵢⱼ pour 1≤i<j≤n et poser H(x)=⊕ᵢ<ⱼ hᵢⱼxᵢxⱼ. H s’annule aux pivots. Noter W l’espace des Q(H) et η la loi de Q(F)⊕Q(H). La restriction aux adresses eᵢ+eⱼ restitue hᵢⱼ. Le tirage est donc uniforme sur les 2^binom(n,2) translations de W. La loi intermédiaire η sert à mesurer deux écarts. Seule la loi facile d’origine intervient dans le transfert vers la promesse.

Un test D est un DAG non uniforme, de profondeur et de partage libres, sur les r **bits du quotient déjà fournis**. Sa taille totale |D| compte chaque porte B₂ une fois. Pour des lois λ,λ′ sur les mêmes fils, noter

$$d_g(λ,λ′)=\max_{|D|\le g}\big|\Pr_{λ}[D=1]-\Pr_{λ′}[D=1]\big|.$$

Définir Bₙ=d_{nN}(ν,η) et Rₙ=d_{nN}(η,U). Bₙ et Rₙ peuvent être atteints par deux DAG différents.

## Lemme candidat

**Pour tout réel c≥1, tout réel β fixé dans (0,1/4], tout entier n₀≥2, il existe un entier n≥n₀ tel que**

$$a=\lfloor 2^{βn}/(cn)\rfloor,\quad b=\lfloor 2^{βn}\rfloor,\quad m=a-n-1\ge n,\qquad B_n+R_n\le 1/4.$$

Les deux maxima sont pris à cette même longueur et avec le même m. De façon équivalente, la somme des écarts absolus est au plus 1/4 pour toute paire de DAG (D₁,D₂) de taille individuelle au plus nN. Pour chaque couple c,β fixé, m/n tend vers l’infini. Le critère m≥n exclut seulement un préfixe fini.

## Ce qu’une preuve ou une réfutation livrerait

L’inégalité triangulaire donne d_{nN}(ν,U)≤Bₙ+Rₙ. Par fixation des pivots affines, l’avantage de tout test de la table masquée de CYC-0009 est au plus celui du meilleur test du quotient au même budget. Tout séparateur correct de Gap-MCSP[a,b] accepte Eₐ et rejette le complément de Eᵦ. Il distingue la table facile masquée de la table uniforme avec avantage ≥1−|Eᵦ|/2ᴺ, qui tend vers 1. Le lemme exclurait donc, aux longueurs retenues assez grandes, tous les séparateurs de taille ≤nN. La prémisse de magnification vers NP ⊄ P/poly et P ≠ NP demande, pour son c universel, un même ε>0 et le seuil N^(1+ε) pour tout β>0 assez petit. N log₂ N reste en deçà.

La négation du candidat exige un c, un β et un n₀ fixes tels qu’à **chaque** n≥n₀ avec m≥n, il existe deux tests du budget dont la somme des deux écarts est **strictement supérieure** à 1/4. Les deux tests peuvent dépendre de n. Cela réfuterait ce critère suffisant. Un excès de la somme ne donne en général ni un écart d_{nN}(ν,U)>1/4, ni un séparateur correct sur toute la promesse.

## Contrôles demandés

À n,m fixés, énumérer les tables intérieures distinctes, calculer Q, compter tous les masques quadratiques avec leurs multiplicités. Un témoin de dépassement donne les deux DAG, leurs tailles et les quatre probabilités rationnelles d’acceptation. Pour établir le seuil à une longueur, fournir un majorant commun couvrant tous les DAG. La variation totale est un majorant fini. Pour en déduire un maximum sous budget, exhiber un circuit qui l’atteint.

Éprouver la décomposition à n=3, m=1 puis m=2 comme calibrations. Examiner le contrôle antérieur c=1, β=1/4, n=44, m=1 et **au moins un cas où m≥n** à paramètres fixes, numériquement ou par une propriété démontrée. Distinguer le support d’une projection de ses probabilités et la taille d’un test de celle d’un circuit qui calculerait ses entrées. Si le lemme reste ouvert, identifier une obligation portant sur Bₙ ou Rₙ dans le régime de croissance.
