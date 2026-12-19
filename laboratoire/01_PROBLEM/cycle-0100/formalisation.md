# CYC-0100 · Contrôle de correspondance

## Questions et réponses

**Que couvre la relecture ?** La compression et le transfert des minorants de la [preuve](../../05_PROOFS/DRAFTS/CYC-0100.md) au modèle de [l’énoncé](spec.md). Empreinte SHA-256 relue `00179ab3f9e69b3c9c8771ca1795c080cc4e03a1f6ccf033c80222df829970e9`.

**Quel niveau est accessible ?** Au plus 3 après audit. Aucune cible Lean figée, compilation ou vérification des axiomes.

## Obligations à formaliser

Pour chaque entier $v\ge4$, fixer les $b=\binom v2$ bits, une fonction monotone, un DAG correct et tout ordre topologique des $t\le T\le\lceil\log b\rceil$ NON. Pour chacun des $M=2^t$ mots, prouver par récurrence que le gel conserve les signaux jusqu’au premier désaccord inclus. On obtient la coupe même si la fibre est vide. Seule la feuille correspondante doit être exacte sur la fibre. Poser $P_M=0$.

Vérifier que chaque inversion entre incomparables impose une coupure dans $(z(Y),z(N)]$. Après choix du plus petit bord droit, chaque intervalle survivant a son bord gauche au moins égal au point choisi. Le minimum $p$ concerne les regroupements contigus sans inversion interne. Pour chaque morceau, utiliser le premier rang positif ou la constante zéro si aucun positif n’existe. Le cas $p=0$ donne une seule feuille et zéro NON, y compris si $t=0$.

Pour $j=\lceil\log(p+1)\rceil$, compléter par des fibres vides. Prouver l’unicité du préfixe actif à chaque profondeur. Les copies partagées et les feuilles coûtent au plus $M(s+t)+2(p+1)$ portes. La sélection ajoute au plus $4(2^j-1)+j+2^{j+1}$ portes, dont $j$ NON. Avec $g$ portes finales, les indices câblés tiennent dans $O((g+1)\log(b+g+2))$ bits. La preuve ne fournit aucune procédure polynomiale pour découvrir les coupures à partir du DAG.

## Portée asymptotique

Pour tout exposant naturel fixé $D$, il existe $v_0(D)$ valable pour les deux familles, tous $v\ge v_0$, budgets et circuits de taille $s\le b^D$. Comme $2^j\le M<2b$, le coût comprimé reste polynomial. Si $p<2^{T_*}$, alors $j\le T_*\le d$, contradiction sous les [minorants externes](litterature.md), à importer avec leurs arrondis et la projection pour les deux parités. Aucune existence de petit circuit pour $H$ n’en découle.

Le modèle non uniforme permet de câbler $u,d$. Pour garantir directement l’uniformité du témoin, on peut prendre $u=\lceil\sqrt{\lceil\log b\rceil^5}\rceil$ dans le lemme paramétré. Le résultat à déficit fixé autorise un exposant dépendant du déficit. Il ne donne aucune borne polynomiale uniforme pour un déficit divergent.

L’interpolation dépend du dialogue observé et ne couvre pas une fibre arbitraire. Le décompte par blocs suppose des bits libres disjoints et une difficulté minimale superpolynomiale sur tous les blocs. Sa limite pour $\Delta=o(\log\log v)$ concerne une seule montée comptée par bloc.
