# CYC-0099 · Audit indépendant de la simulation monotone

## Questions et réponses

**La borne demandée est-elle démontrée ?** Oui, pour les trois fonctions et les deux marquages principaux. Je recommande le niveau 3.

**Que réfutent les exemples ?** Sur \(G\), chacun des deux assouplissements invalide la borne numérique. Le OU partagé, pris isolément, réfute seulement l’effacement aveugle.

## Correspondance avec l’énoncé

J’ai relu les six dépôts d’énoncé, littérature, démonstration, expérience, critique et formalisation, ainsi que la [réponse du rédacteur](CYC-0099-reponse.md) de SHA-256
`5f1d134e4694ddea55af68c15ffbceb954ae2de84d78d93ff239c189b99dd339`.
Aucune cible Lean figée ni vérification formelle.

Les choix par minimal précèdent le marquage global. Le support positif satisfait la trace initiale, donc égale le minimal. Compléter chaque fixation selon son témoin jusqu’à \(t\) coordonnées donne des classes compatibles, car chaque témoin de la classe prolonge la même fixation. Cela couvre \(n=4\), \(t=0\) et \(t=n\).

Dans une copie, restaurer les OU contractés et les signes avant de chercher un conflit. Deux feuilles opposées auraient bifurqué aux deux positions d’un ET dans l’arbre déplié, même si leurs parcours se rejoignent dans le DAG. La négation serait marquée dans l’union globale. Les traces de la couleur qui fournissent ces feuilles seraient alors incompatibles. Le support positif restauré est donc accepté. Rejeter tous les NON suffit pour le déclarer OUI, puis la monotonie couvre ses majorants. Accepter les minimaux garantit la couverture inverse.

Les raccordements coûtent \(\chi-1\) OU, d’où
\[
M+1\le(S+1)\chi\le(S+1)2^t\binom nt.
\]
La coloration minimise les groupes compatibles pour ces traces. Le facteur \(p\lor\neg p\) de la critique impose deux couleurs malgré une seule copie correcte après effacement. Aucun coût de recherche des choix n’est garanti.

## Source et réfutations

J’ai vérifié [Göös 2019, §§1.1–1.2, théorème 1 et §3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol124-itcs2019/LIPIcs.ITCS.2019.38/LIPIcs.ITCS.2019.38.pdf). Les \(2r^3\) bits indiquent les équations présentes sur triplets ordonnés avec répétition. La sortie 1 signifie incohérence. Le minorant monotone \(2^{r^{\Omega(1)}}\) survit aux \(2r^3\) portes de fusion au plus et aux quatre variables ajoutées. Même \(iii\) donne une unaire. Les contraintes imposent \(u=v\) aux solutions, sans restreindre les prolongements libres des justifications. L’inversion des valeurs interdites puis la dualité donnent le bon sens du transfert. L’identification par parité donne \(M(G)\le M(F_3)\).

L’élimination signée coûte \(O(n^5)\). Sur \(G\), trois coordonnées par occurrence suffisent. Pour les échanges à largeur zéro, les mintermes privés fixent le fils opposé à chaque préfixe partagé. La reconstruction locale vaut dès \(n=5\), ce qui suffit asymptotiquement. L’expérience vérifie les 32 minimaux. La répétition du contrôle \(123\) montre pourquoi cette réfutation exclut le contexte extérieur.

## Réserves et contrôles

La réponse corrige la réserve initiale sur \(F_2\). Les résolvants expriment exactement la possibilité de prolonger. Unités comprises et tautologies omises, le coût majorant vaut
\[
1+\sum_{m=0}^{n-1}2(4m^2+2m+1)
=1+(8n^3+4n)/3-2n^2\le4n^2(n-1).
\]
Les entrées essentielles imposent \(S+1\ge4\binom n2\), et le facteur vaut au moins \(2n\) dès \(t=1\) et jusqu’à \(n\). Restent ouverts ici les échanges à zéro sur \(F_2\) et les assouplissements en général sur \(F_3\).

Sur \(G,F_3\), pour \(S\) polynomial, \(\log_2\chi\ge n^\delta-\log_2(S+1)\) pour un \(\delta>0\), quels que soient les choix de traces. Toute justification simultanée donne \(\log_2\chi\le t\log_2(2en/t)\) par la borne binomiale, avec prolongement nul en zéro. Ainsi \(t=\Omega(n^\delta/\log n)\). Même le reconnaisseur des seuls minimaux de \(F_3\) satisfait ces contraintes grâce à la variante d’exactitude ci-dessus. Aucune séparation de P et NP n’en découle.

Rejeu de `controle.py` sous Python 3.14.8, assertions actives et empreintes conformes. Indépendamment, chaque ensemble de tables à valeur unique, les autres pleines, admet \(2^{\mathrm{rang}}\) seconds membres réalisables. La somme redonne 81 et 23 137 OUI affines, puis 3 073 systèmes satisfaisables avec les unaires à quatre variables. Les tests d’effacement portent sur les circuits choisis. La validité du marquage global repose sur la preuve.
