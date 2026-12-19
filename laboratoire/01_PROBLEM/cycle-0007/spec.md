# CYC-0007 · Quelles portes doivent varier entre plusieurs tables OUI de Gap-MCSP ?

## Modèle et ensembles de tables

Pour un entier n ≥ 1, écrire N = 2ⁿ. Une table t ∈ F₂ᴺ décrit une fonction booléenne sur n variables en ordre lexicographique. Sa taille s(t) est le nombre minimal de portes d’un circuit intérieur à une sortie sur n bits. La base B₂ contient les seize fonctions binaires. Les sources constantes 0 et 1 sont disponibles, la profondeur et le partage sont libres, une sortie sur une source coûte zéro. Pour chaque entier j ≥ 0, poser Eⱼ = {t : s(t) ≤ j}. Pour deux entiers 0 ≤ a ≤ b, les OUI sont Eₐ et les NON sont le complément de Eᵦ. Poser M = |Eᵦ|.

Un séparateur extérieur D est un DAG dans la même base, sur les N bits de la table, sans uniformité entre longueurs. Il vaut 1 sur Eₐ et 0 hors de Eᵦ. Entre les deux seuils, sa réponse est libre. q(D) compte les portes dont la fonction binaire locale est non affine sur F₂. Une telle porte est comptée une seule fois quel que soit le nombre de consommateurs de son fil.

## Lemme candidat

Pour chaque ensemble non vide Y ⊆ Eₐ, définir deux entiers.

- κᵦ(Y) est le plus petit nombre de blocs d’une partition de Y en parties non vides B telles que l’enveloppe affine de B sur F₂ soit contenue dans Eᵦ. L’enveloppe peut contenir des points hors de Y. Les enveloppes de blocs différents peuvent se recouvrir. Le minimum ne dépend d’aucun circuit extérieur.
- vᴅ(Y) est le nombre de portes non affines de D dont **chacun des deux fils d’entrée** prend les valeurs 0 et 1 quand D est évalué sur Y. Les deux variations peuvent être attestées par des paires différentes de tables. Ainsi q(D)−vᴅ(Y) compte les portes pour lesquelles on peut fixer une même entrée à une même valeur sur tout Y.

**Énoncé à établir ou réfuter.** Pour tout n ≥ 1, tous entiers 0 ≤ a ≤ b, tout séparateur général D correct sur la promesse entière et tout Y non vide inclus dans Eₐ, simultanément

$$
\kappa_b(Y)\ \le\ 2^{v_D(Y)},\qquad
\kappa_b(Y)\,2^{\max\{0,N-q(D)-1\}}\ \le\ M.
$$

La première inégalité borne le nombre de portes non affines qui peuvent avoir une entrée constante commune sur Y par q(D)−⌈log₂ κᵦ(Y)⌉. La seconde donnerait q(D) ≥ N−1−⌊log₂(M/κᵦ(Y))⌋. Ces conclusions portent sur un seul et même DAG à partage libre et sur tout choix correct de ses réponses dans la zone intermédiaire. Une porte dont les deux fils varient peut encore servir toutes les tables. L’objet mesuré est la possibilité de lui imposer une valeur commune sur un fil.

## Épreuves et critère d’abandon

Fournir un argument valable pour toute taille ou un quadruplet de paramètres (n,a,b,Y) avec un DAG explicite qui viole l’une des deux inégalités. Pour une réfutation finie, établir la correction de D sur toute la promesse, fournir les valeurs des fils sur Y et justifier la valeur de κ, ou une minoration qui suffit à la violation. Un témoin sur une entrée de la zone libre ne suffit pas à contredire la correction.

Comme épreuve non triviale, traiter n=2, a=b=0 et Y=E₀, les deux constantes et les deux projections. Comparer la borne en q avec celle obtenue en remplaçant κ par 1. Attaquer aussi Y singleton, l’absence d’instances NON, les fils réutilisés et, à n=3, (a,b)=(0,1) avec Y=E₀. Distinguer une partition de Y, le comportement de D hors des ancres et un éventuel recouvrement d’espaces affines.

## Portée pour P ≠ NP

Aux paramètres a=⌊2^(βn)/(cn)⌋ et b=⌊2^(βn)⌋, préciser ce que peuvent donner les deux bornes sachant que 1 ≤ κᵦ(Y) ≤ |Y| ≤ M ≤ 2ᴺ. La prémisse de magnification demande, pour le c universel du théorème 1.4, un même ε > 0 et un β₀ > 0 tels que, pour chaque 0 < β < β₀ et tout n₀, il existe n ≥ n₀ où tout circuit général de taille totale au plus N^(1+ε) commet une erreur sur une table promise. Atteindre ce seuil impliquerait NP ⊄ P/poly, donc SAT ∉ P et P ≠ NP. Le jalon scientifique du cycle est le contrôle de partage exprimé dans les deux inégalités.
