# Contre-épreuve indépendante du plafond d’incidences par source

28 novembre 2026. Périmètre de lecture limité au bilan et à la démonstration du cycle 27. Modèle de circuits à portes binaires quelconques, constantes et partage autorisés.

## Classe entière et survie des incidences

Prendre des ensembles disjoints de coordonnées, le fond sur h coordonnées, les b contrôles B et les d entrées fictives D. Soit H de taille exacte r=M−b, avec r≥2. Poser F=H·∏_{i∈B}x_i. Fixer successivement chaque contrôle à 1 restitue H. Chaque fixation retire une entrée essentielle et le résidu dépend encore d’au moins deux entrées. Une première porte qui lit l’entrée fixée se simplifie en constante ou en opérateur unaire, et celui-ci s’absorbe dans les tables des consommateurs. Le nombre de portes diminue d’au moins un. La construction par b portes ET atteint cette borne et donne s(F)=M. Les coordonnées fictives ne réduisent aucun minimum puisque les fixer restitue la même table sur les entrées restantes.

Choisir x,y parmi B et w parmi D. Écrire F=xyK(z), avec s(K)=r+b−2=M−2 par les mêmes restrictions. La section d’origine de F sur ce triple est indépendante de w, donc de poids pair. Sa classe contient exactement les 256 tables G=xyK(z)⊕v(x,y,w). Chaque face du représentant normalisé R=xy(K(z)⊕K(0)) est indépendante de w, donc ρ_R=1.

Une tentative d’appariement nécessiterait une source de coût M de poids impair sur la face d’origine. Son v serait de poids impair, donc dépendrait de w. Plus généralement tout v dépendant de w rend w essentielle dans G. Fixer w à zéro laisse x essentielle, car à y=1 sa dérivée en x est K(z)⊕c pour une constante c. Après x=1, la dérivée en y vaut encore K(z)⊕c′. Fixer enfin y=1 donne K ou son complément. Ce dernier a le même coût que K, obtenu en ajustant la table de la porte de sortie. Chaque résidu contient K ou son complément comme restriction et dépend encore d’au moins deux entrées. Ces trois éliminations forcent s(G)≥s(K)+3=M+1. Ainsi aucune des 128 sections impaires ne peut fournir la source recherchée, y compris lorsque son couple de contrôles varie par rapport à celui du témoin.

Pour a=(1,1,0) et (1,1,1), poser ℓ_a(w)=1[w=a₃]. Le partenaire de F vaut xy(K⊕ℓ_a(w)). Il coûte au plus s(K)+3, la complémentation de w éventuelle s’absorbe dans la table XOR. Sa dépendance en w certifie l’égalité par l’argument précédent. Les deux arêtes sortent donc de F vers la couche M+1. Elles sont positives et survivent à tout appariement interne à la classe. La preuve certifie deux mintermes par triple, sans préjuger du coût des six autres.

Les triples avec deux contrôles et un fictif sont distincts, de même que les deux mintermes de chacun. On obtient m(F)≥2·binom(b,2)·d. Le comptage porte sur les incidences (triple,minterme) pour une seule fonction F.

## Coût exact et quantificateurs du calendrier

Pour chaque c≥1 et 0<β≤1/4 fixés, prendre à titre de construction uniforme b=d=⌊n/5⌋, h=n−2b, t=⌊h/2⌋ et r=M(n)−b. Pour tout n suffisamment grand, r−t+1≥2. Le nombre des descriptions sur t entrées d’au plus r portes est majoré par

    N=(r+1)(t+r+2)[16(t+r+2)²]^r.

On a log₂N=O(2^{βn}) tandis que 2^t=2^{(3/10)n+O(1)}. Il existe donc une table de coût supérieur à r, puisque les tables sont au nombre de 2^{2^t}. Depuis la table nulle, retourner un bit après l’autre jusqu’à cette table. Chaque pas ajoute au plus t portes, par réalisation d’un minterme puis XOR. Le prédécesseur du premier dépassement a un coût u compris entre r−t+1 et r. Les h−t≥t entrées disponibles permettent d’ajouter r−u entrées par XOR. Chaque ajout coûte exactement une porte par restriction de cette entrée, puisque u≥2. On obtient H au coût exact r.

Ainsi, pour chaque couple fixé et **à toute longueur assez grande**, il existe une source au rayon effectif M(n) telle que, pour toute collection d’appariements internes, m(F)/binom(n,3)≥2·binom(b,2)·d/binom(n,3)→6/125 (la limite porte sur le minorant). Le plafond proposé est 1/(6√k)→0. Ce témoin contredit la borne uniforme par source. L’effet du nombre de fonctions exceptionnelles sur le double comptage reste à estimer, ainsi que le solde global de C-238.

## Repères entiers pour (c,β)=(1,1/4)

| n | M | b | d | h | t | r | bits de N | 2^t | triples garantis | incidences garanties | q | k |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|49|49|20|9|20|10|29|438|1024|1710|3420|18424|23|
|52|104|20|10|22|11|84|1458|2048|1900|3800|22100|25|

Les minorants r−t+1 sont respectivement 20 et 74. Les deux comparaisons exactes 36 k m_min² > q² confirment la violation à ces longueurs. À 49, le choix b=19,d=10 conserve h=20, les 1710 triples et les 3420 incidences, avec r=30 et une borne de descriptions sur 454 bits. Les repères utilisent des partages explicites, indépendants du partage asymptotique choisi ci-dessus.

Calcul reproductible, Python standard, sans approximation du rayon.

```python
from math import comb, isqrt

for n, b, d in [(49, 20, 9), (52, 20, 10), (49, 19, 10)]:
    M = isqrt(isqrt((1 << n) // n**4)) - n - 1
    h = n - b - d
    t, r = h // 2, M - b
    N = (r + 1) * (t + r + 2) * (16 * (t + r + 2)**2)**r
    triples = comb(b, 2) * d
    k, q = (n - 2) // 2, comb(n, 3)
    incidences = 2 * triples
    assert r - t + 1 >= 2 and N.bit_length() <= 2**t
    assert 36 * k * incidences**2 > q**2
    print(n, M, b, d, h, t, r, N.bit_length(), 2**t, triples, incidences, q, k)
```
