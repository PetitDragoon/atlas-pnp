# CYC-0099 · Critique indépendante

## Questions et réponses

**La simulation résiste-t-elle au partage ?** Oui, pour chacun des deux marquages principaux.

**Les deux assouplissements échouent-ils partout ?** Les réfutations numériques portent sur \(G\). Pour \(F_2\), la borne tient même sans condition dès \(t=1\).

## 1. Objection de portée sur \(F_2\)

Réduire le domaine annoncé ouvert. Chaque permission est essentielle par suppression dans un minimal qui la contient. Le DAG connexe utile, avec au plus \(2S\) arêtes, donne \(S+1\ge4\binom n2\). Pour \(1\le t\le n\), \(2^t\binom nt\ge2n\) (traiter \(t=n\) séparément).

Sur les interdictions, éliminer successivement une variable \(x\). Conserver les clauses qui l'évitent, ajouter tous les résolvants de \(x\lor a,\neg x\lor b\), puis oublier les parents contenant \(x\). Les résolvants expriment exactement l'absence de demandes opposées sur \(x\), donc la possibilité de prolonger. Avec \(m\) variables restantes, \(a,b\) sont des littéraux ou faux pour une unité. Ignorer les \(2m\) tautologies. Chaque paire coûte au plus un ET et un OU vers la présence du résultat, clause vide comprise. À la fin, dualiser la présence de la clause vide. Ainsi

\[
M+1\le1+\sum_{m=0}^{n-1}2(4m^2+2m+1)
=1+8n^3/3-2n^2+4n/3\le4n^2(n-1).
\]

À \(t=0\), les fixations séparées coïncident avec la fixation commune. Seul l'affaiblissement du marquage laisse alors la question ouverte ici sur \(F_2\). Vérification indépendante de l'élimination contre énumération des témoins sur 3 000 mots par taille \(n=4,5,6\) (graine 99), sans désaccord.

## 2. Objection sur l'optimalité et la découverte

Même pour des traces fixées, \(\chi\) peut dépasser le nombre de copies nécessaires à l'effacement. Conjoindre au OU exhaustif des termes minimaux \(p\lor\neg p\), où \(p\) est une permission. Les deux classes selon \(p\) donnent \(\chi=2\) sous les deux marquages. Une copie effacée suffit puisque chaque terme minimal reste entier. Distinguer compatibilité, correction et taille optimale. La sélection des traces et la coloration sont existentielles. Le coût annoncé mesure les portes produites.

## 3. Objection sur les échanges

Préciser que le test compare les fils, sans leur contexte. Le préfixe partagé valide les échanges internes, même à chaque ET, grâce au minterme privé fixe. La répétition du contrôle \(123\) invalide l'extension au contexte. Dans le piège \(H\), la branche redondante garde la négation disponible sur \(Y\), puis son effacement autorise une table vide sur \(X\setminus\{q\}\). Cela attaque seulement la construction. Le plus bas ancêtre commun dans l'arbre déplié rétablit la garantie générale, même pour deux emplois du même fils.

L'acceptation des minimaux et le rejet de tous les NON suffisent pour la simulation. Elle n'utilise jamais l'acceptation des autres OUI par le DAG signé. En revanche, vérifier seulement les minimaux laisserait passer la constante vraie, qui n'a aucune négation à marquer et accepte le mot vide. Sans monotonie de la cible, la copie peut accepter à tort un majorant, comme pour la fonction à un bit \(\neg p\) sous marquage des conflits.

## 4. Contrôle du transfert affine

Le minorant externe est pris tel qu'énoncé, sans vérification bibliographique indépendante. Les triplets ordonnés se fusionnent dans le budget indiqué. Même \(iii\) donne une unaire. Les quatre noms frais imposent \(u=v\) aux solutions, sans cette contrainte sur les prolongements servant aux marques. Dualité et substitution vers \(F_3\) transportent les tailles dans le sens annoncé. Elles ne transportent pas les justifications. L'élimination signée coûte bien \(O(n^5)\) et la coupe ajoute sept portes hors copies. Reconstruction vérifiée sur tous les témoins pour \(5\le n\le7\). À quatre variables, sommer les trois parités contenant \(i\) redonne \(x_i\). Aucun de ces petits cas ne démontre la séparation asymptotique.
