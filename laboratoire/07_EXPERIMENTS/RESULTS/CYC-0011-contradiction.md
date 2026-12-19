# CYC-0011 · Contrôles de contradiction dans le régime de croissance

Le rédacteur a éliminé les tests répétés de la première expérience cubique. Il parcourt i<j et k hors de la paire et accepte si la première ligne est nulle, la seconde nulle ou les deux égales. Pour chaque triple fixé, les deux lignes cubiques ont 1 035 bits indépendants sous U. Il y a 55 272 triples, trois conditions par triple et trois XOR par coefficient cubique à extraire. Les deux constructions reconnaissent le même événement. La construction du rédacteur coûte 228 881 351 portes et la somme des probabilités des conditions vaut 165816/2¹⁰³⁵. La probabilité exacte de leur union est définie par inclusion-exclusion dans la démonstration.

**Témoin de la direction à n=127.** Numéroter les variables par les vecteurs i non nuls de sept bits. Pour i≠j, mettre le coefficient de xᵢxⱼ à i·j dans le corps binaire. Pour trois indices distincts i,j,k, mettre le coefficient cubique à 1 lorsque i⊕j⊕k=0. Tous les autres coefficients sont nuls. Le support de chaque ligne du graphe contient au moins 63 arêtes. Deux lignes diffèrent hors de leurs deux indices sur au moins 62 arêtes. Pour i fixé, les paires {ℓ,t} telles que ℓ⊕t=i forment un appariement de 63 arêtes sur les autres indices. Retirer j et k en efface au plus deux. Les appariements de i et de j n’ont aucune arête en commun. Le test quadratique et le test cubique, prolongés à 127 variables par leurs mêmes règles, rejettent cette fonction. Après tout masque quadratique, le second continue à la rejeter.

**Portée.** Pour c=1, β=1/4, le coût intérieur du polynôme est inférieur à m. Cette table facile réfute l’extension aux m croissants de l’acceptation certaine de ces deux tests particuliers. Elle a une masse positive dans le tirage de fonctions distinctes. Le certificat ne détermine pas sa fréquence ni l’avantage du meilleur circuit. L’argument porte sur le test cubique de la direction et sur le test quadratique de A. Le protocole de rang distinct de C est étudié dans la preuve.

Depuis la racine du laboratoire PNP, exécuter le bloc suivant.

```sh
python3 -B - <<'PY'
from itertools import combinations
from math import comb, isqrt

n = 49
couples = comb(n, 2) * (n-2)
largeur = comb(n-3, 2)
taille = 3*comb(n, 3) + 4*couples*largeur-1
assert (taille, 3*couples, largeur) == (228881351, 165816, 1035)
assert taille < n*2**n
print("49 :", taille, "portes,", 3*couples, "conditions de rang", largeur)

n = 127
b = isqrt(isqrt(2**n))
a = b // n
m = a-n-1
indices = tuple(range(1, n+1))
voisins = {i: {j for j in indices if j != i and (i & j).bit_count() % 2}
           for i in indices}
degre = min(map(len, voisins.values()))
distance = min(len((voisins[i] ^ voisins[j]) - {i, j})
               for i, j in combinations(indices, 2))
aretes = sum(map(len, voisins.values())) // 2
liens = {i: {(j, j ^ i) for j in indices if j < (j ^ i)} for i in indices}
assert all(len(paires) == 63 and len({u for p in paires for u in p}) == 126
           for paires in liens.values())
assert all(liens[i].isdisjoint(liens[j]) for i, j in combinations(indices, 2))
triangles = sum(map(len, liens.values())) // 3
portes = 2*aretes + 3*triangles-1
assert (aretes, triangles, portes) == (4032, 2667, 16064)
assert (degre, distance) == (63, 62)
assert b**4 <= 2**n < (b+1)**4 and portes <= m
print("127 : a, b, m =", a, b, m)
print("Degré et distance minimale :", degre, distance)
print("Arêtes, triples, portes intérieures :", aretes, triangles, portes)
PY
```

```text
49 : 228881351 portes, 165816 conditions de rang 1035
127 : a, b, m = 28437973 3611622602 28437845
Degré et distance minimale : 63 62
Arêtes, triples, portes intérieures : 4032 2667 16064
```

## Masses des profils quadratiques et cubiques lorsque m croît

Posons p=binom(n,2), t=binom(n,3), d=2p+3t. Pour m≥d, soient θ=|Eₘ₋d|/|Eₘ| et π la projection sur tous les coefficients de degré deux et trois. En écrivant Uπ pour leur uniforme, on a pour **chaque événement** A de cette projection

$$\Pr_{F\sim\mathrm{Unif}(E_m)}[\pi(F)\in A]\ \ge\ \theta\,U_\pi(A).$$

En effet, tirer un polynôme H par ses coefficients quadratiques et cubiques indépendants et uniformes. Pour chaque H fixé, la translation G↦G⊕H est injective de Eₘ₋d dans Eₘ. Former ses monômes par des ET puis les ajouter à G coûte au plus 2p+3t portes, y compris l’addition finale. Pour chaque G, π(G⊕H) est uniforme en H. En moyennant sur H le nombre de G dont l’image est dans A, on obtient |Eₘ₋d| Uπ(A), tandis que chaque comptage à H fixé est au plus le nombre cible dans Eₘ. Le comptage porte sur les fonctions distinctes.

La projection de ν est donc θUπ+(1−θ)σ pour une loi σ lorsque θ<1. Le cas θ=1 donne directement l’uniforme. Après le masque quadratique, la même composante θUπ subsiste. Sur les tests lisant seulement ces coefficients, les deux écarts absolus sont, simultanément, au plus 1−θ, même si le test peut dépenser un nombre arbitraire de portes. Pour les tests qui lisent aussi les degrés supérieurs, le contrôle de R demeure ouvert. Pour c et β fixés, m/n³ tend vers l’infini et m≥d à partir d’un rang. Le dossier ne détermine pas la taille du rapport θ. Une borne numérique assez forte sur ce rapport resterait nécessaire pour en tirer un petit avantage. Pour B sur **tous** les tests, le recouvrement par les seules translations quadratiques donne le majorant distinct 1−|Eₘ₋₂ₚ|/|Eₘ|.

## Retour au test direct à n=49

Un excès de B+R peut en général provenir de deux tests différents. Ici le test cubique a la même sortie avant et après toute translation quadratique. Son avantage direct entre ν et U est donc lui aussi au moins 1−165816/2¹⁰³⁵. Le relèvement de CYC-0009 ajoute au plus 2N−n−2 portes, ce qui conserve un coût inférieur à 49N à cette longueur. Cet argument utilise l’invariance de ce test précis. Le rédacteur propose aussi de prendre le ET des tests quadratique et cubique, en 236 508 887 portes. Sous ν, chacun accepte sûrement. Sous U, les coefficients quadratiques et cubiques sont indépendants. La probabilité d’acceptation est alors au plus (170569/2⁴⁸)(165816/2¹⁰³⁵).

Même à n=49, ce test accepte des tables NON de la promesse. Si tous les coefficients de degrés zéro à trois sont fixés à zéro, il accepte quelles que soient les valeurs des coefficients de degrés supérieurs. Il existe 2^(N−1−49−1176−18424) telles tables. Le codage de Eᵦ par des descriptions de b=4870 portes avec leur fil de sortie donne log₂|Eᵦ|≤(2b+1)log₂(49+b+2)+4b, en complétant par des portes inutilisées. Ce majorant est inférieur à 150 000, loin sous N−19650. Certaines tables acceptées ont donc une complexité supérieure à b.

## Deux objections du contradicteur

Le test de rang accepte notamment si les 64 parités du premier groupe de cubes s’annulent. Sous U, cet événement seul a probabilité 2⁻⁶⁴, supérieure à 165816/2¹⁰³⁵. Cette dernière borne d’erreur appartient au DAG cubique. La borne garantie par le DAG de rang est 49/2⁶⁴+552769350/2¹²⁸. Quant aux seuils entiers, 4870⁴<2⁴⁹<4871⁴ établit b=4870 indépendamment du calcul de a.

Le second contrôle traduit le polynôme du contradicteur en un DAG à une seule source répétée, la troisième. La paire de feuilles désignée a des lignes cubiques distinctes tant que l’on garde les colonnes contenant cette source. Cela justifie son exclusion dans la preuve de factorisation. Le test global parcourt toutes les paires.

```sh
python3 -B - <<'PY'
from itertools import combinations
import sys
sys.path.insert(0,"laboratoire/07_EXPERIMENTS")
from certificats_gap_mcsp import Circuit, ET, XNOR, XOR
from partage_des_avantages import coefficient

dag = Circuit(49)
# 4 = table binaire de x ET (NON y). Les six indices i,j,k,l,a,b sont 0 à 5.
g = dag.ajouter(XOR, dag.ajouter(4, 0, 2), 1)
h = dag.ajouter(XNOR, 3, dag.ajouter(ET, 4, 5))
valeur = dag.ajouter(XOR, dag.ajouter(ET, g, h), 2)
for s in range(6,49):
    valeur = dag.ajouter(XOR, valeur, s)
def f(x):
    return dag.evaluer(x, valeur)
assert len(dag.portes) == 49
for i in range(49):
    assert any(f(x) != f(x ^ (1 << i)) for x in range(64))
assert [coefficient(f, (i, j)) for i,j in [(0,3),(1,3),(0,2),(1,2)]] == [1,1,1,0]
assert [coefficient(f,s) for s in [(0,4,5),(1,4,5),(0,2,3),(1,2,3)]] == [1,1,1,0]
for u,v in combinations(range(3,49), 2):
    assert coefficient(f,(0,u,v)) == coefficient(f,(1,u,v))
assert 165816 * 2**64 < 2**1035
assert [n for n in range(2,50) if (n*(2*n+1))**4 <= 2**n] == [49]
print("49 portes, 49 variables essentielles, colonnes hors k vérifiées.")
print("Première longueur du couple avec m>=n : 49. Les erreurs des deux tests R diffèrent.")
PY
```

```text
49 portes, 49 variables essentielles, colonnes hors k vérifiées.
Première longueur du couple avec m>=n : 49. Les erreurs des deux tests R diffèrent.
```
