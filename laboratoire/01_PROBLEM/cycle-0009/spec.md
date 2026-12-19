# CYC-0009 · Une distribution de tables faciles face à N log₂ N portes

## Modèle et distribution

Fixer n ≥ 1, N=2ⁿ. Une table est un vecteur de N bits indexé par x ∈ F₂ⁿ dans l’ordre lexicographique. Eⱼ est l’ensemble des **tables distinctes** calculables par un DAG intérieur d’au plus j portes sur n entrées. Toutes les fonctions binaires de la base B₂ sont permises. Les sources constantes 0 et 1 sont gratuites, comme une sortie directement sur un fil. Le partage et la profondeur sont libres. Un DAG extérieur D, non uniforme, lit les N bits de la table dans le même modèle. |D| compte **chaque porte**, affine ou non affine, une seule fois. Gap-MCSP[a,b] exige 1 sur Eₐ et 0 hors de Eᵦ, avec réponse libre entre les deux seuils.

Fixer c ≥ 1 et 0 < β ≤ 1/4. À la longueur n poser a=⌊2^(βn)/(cn)⌋, b=⌊2^(βn)⌋. Pour les longueurs admissibles a ≥ n+1, poser m=a−n−1. Tirer F uniformément sur Eₘ, puis λ uniformément sur F₂ⁿ et d uniformément sur F₂, indépendamment. Le vecteur T a pour coordonnées

$$T(x)=F(x)\oplus\langle\lambda,x\rangle\oplus d.$$

Désigner sa loi par μ et par U la loi uniforme sur les 2ᴺ tables. Les différents triples (F,λ,d) conservent leurs multiplicités. Aucune efficacité d’échantillonnage de Eₘ n’est supposée.

## Lemme candidat à établir ou réfuter

**Pour tout réel c ≥ 1, pour tout réel β fixé dans (0,1/4], pour tout entier n₀ ≥ 1, il existe un entier n ≥ n₀ avec a ≥ n+1 tel que, pour tout DAG booléen général D sur N entrées de taille totale |D| ≤ nN,**

$$
\left|\Pr_{T\sim\mu}[D(T)=1]-\Pr_{R\sim U}[D(R)=1]\right|\le\tfrac14 .
$$

La même distribution et la même longueur doivent convenir à **tous** les circuits du budget à cette longueur. D est un test arbitraire et peut être incorrect sur la promesse. Aucune condition d’uniformité ne relie les circuits de longueurs différentes. Les paramètres 1/4 pour l’avantage et pour la borne supérieure de β sont deux choix distincts de ce cycle.

## Transfert et portée

Justifier que T ∈ Eₐ pour tout tirage, en budgétant le masque et la porte qui le combine à F. Pour tout séparateur correct D, établir l’avantage au moins 1−|Eᵦ|/2ᴺ. Majorer |Eᵦ| en dénombrant des descriptions de circuits intérieurs, sortie comprise, pour obtenir |Eᵦ|/2ᴺ=o(1) aux paramètres fixés. Ainsi le lemme forcerait |D|>nN=N log₂ N pour **tous** les séparateurs corrects aux longueurs retenues. Le couplage du même test D aux deux lois ne requiert aucune décomposition du circuit en formules et autorise tous les partages.

La prémisse de magnification demande, pour son c universel, un **même ε>0**, puis tout β>0 assez petit et des longueurs arbitrairement grandes où tout séparateur a plus de N^(1+ε) portes. Elle impliquerait NP ⊄ P/poly, puis SAT ∉ P et P ≠ NP. Le budget nN est strictement inférieur à N^(1+ε) à partir d’un rang pour chaque ε fixé. Le cycle vise un premier minorant superlinéaire, qui à lui seul ne déclenche pas cette implication.

## Vérification et abandon

À n,m et budget fixés, l’assertion d’avantage est une inégalité rationnelle finie. Énumérer les tables intérieures en dédupliquant les fonctions, garder le poids de chaque masque puis évaluer le DAG des deux côtés. Un certificat de violation locale donne n,m, le DAG, son nombre total de portes, les nombres d’acceptations sous les deux lois et un écart strictement supérieur à 1/4. On peut tester le calcul de la loi à des m jouets indépendants des paramètres asymptotiques. Pour valider la majoration à une longueur, il faudrait un argument couvrant tous les DAG du budget ou une énumération exhaustive avec justification.

Pour réfuter le lemme tel qu’il est quantifié, produire **un** c ≥ 1, **un** β ∈ (0,1/4] et **un** n₀ tels qu’à **chaque** longueur admissible n ≥ n₀ il existe un test de taille au plus nN et d’avantage >1/4. Les longueurs non admissibles sont en nombre fini pour chaque couple fixé. Un test adverse isolé ne réfute que la propriété locale. Une réfutation incriminerait la loi μ choisie. Elle ne fournirait pas immédiatement un séparateur correct sur toute la promesse.

Deux contrôles communs sont demandés. À n=3, prendre successivement m=1 et m=2 et éprouver les tests de parité de coordonnées, dont la parité des huit bits. Traiter aussi un test dont les fils sont partagés. Donner la portée de chaque témoin et isoler ce qu’il faudrait encore établir sur les circuits généraux.
