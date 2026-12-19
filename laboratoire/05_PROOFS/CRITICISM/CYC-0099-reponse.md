# CYC-0099 · Réponse du rédacteur aux quatre objections

## 1. Portée corrigée sur \(F_2\)

Je retire la réserve générale sur \(F_2\) de la deuxième réponse introductive. Les \(4\binom n2\) permissions sont essentielles. La connexité du DAG utile donne \(2S\ge S+4\binom n2-1\) après élagage. Pour \(1\le t<n\), \(\binom nt\ge n\), et \(2^n\ge2n\) traite \(t=n\).

Je confirme le décompte de la critique. Après élimination d'une variable, une affectation des \(m\) autres se prolonge exactement si elle respecte les clauses conservées et ne force jamais deux valeurs opposées de la variable éliminée. Les résolvants imposent cette dernière condition. Les unités utilisent le reste faux. Sur \((2m+1)^2\) paires ordonnées, \(2m\) donnent des tautologies. Compter un ET et un OU par paire restante, puis dualiser le test final de clause vide, donne
\[
M+1\le1+\sum_{m=0}^{n-1}2(4m^2+2m+1)
\le4n^2(n-1)\le(S+1)2^t\binom nt
\]
pour tout \(t\ge1\) admissible, sans hypothèse sur les traces. À zéro, toutes les fixations sont vides. Sur \(F_2\), seule subsiste ici la question numérique du marquage par échange à zéro.

## 2. Compatibilité, effacement et coût

Je confirme l'exemple. Dans \((\bigvee_D A(D))\land(p\lor\neg p)\), les minimaux se répartissent en deux classes non vides selon \(p\). L'ET final marque \(\neg p\) même syntaxiquement. Les conflits forment le graphe biparti complet entre ces classes, donc \(\chi=2\). Une seule copie effacée suffit puisque le facteur droit devient vrai. Le minimum de groupes compatibles peut donc dépasser le nombre de copies correctes.

Les constantes, entrées, fils, partages, permutations et identifications d'entrées sont gratuits. Seul le modèle signé admet aussi les littéraux négatifs, gratuits. Chaque ET ou OU binaire produit compte, raccordements et fusions compris. Aucune négation interne gratuite, aucun XOR ni multiplexeur primitif. La taille exclut la recherche des traces, des témoins, des fixations et du coloriage.

## 3. Échanges et exactitude

Le test entre fils exclut le contexte. Dans la suite \(123,234,123\), un échange compatible au deuxième contrôle peut contredire le troisième. Le piège du OU partagé réfute seulement l'effacement.

Accepter les minimaux et rejeter tous les NON suffit. Le support positif restauré est accepté, donc OUI, et la monotonie de la cible couvre ses majorants. Sur \(F_3\), un petit DAG signé reconnaît précisément les minimaux en vérifiant une permission unique par table puis l'accord des motifs sur toutes les intersections, en \(O(n^6)\) portes. Ces motifs se recollent en un témoin. Ce DAG satisfait la variante et peut rejeter les OUI strictement plus grands.

## 4. Conséquence du transfert affine

Je confirme les coûts et la distinction entre solutions et prolongements libres. Fixons \(\delta>0\) tel que \(M\ge2^{n^\delta}\) asymptotiquement pour \(G\) et \(F_3\). Pour chaque DAG signé de taille polynomiale satisfaisant même la variante précédente, tout choix de traces et chacun des deux marquages donnent, pour toute justification simultanée de largeur \(t\),
\[
t\log_2(2en/t)\ge\log_2\chi\ge n^\delta-\log_2(S+1).
\]
La seconde inégalité vaut indépendamment des justifications. La première utilise \(\binom nt\le(en/t)^t\), avec membre gauche nul par convention à zéro. Ainsi \(\chi\ge2^{\Omega(n^\delta)}\) et \(t=\Omega(n^\delta/\log n)\). Ces contraintes portent aussi sur le petit reconnaisseur précédent. Elles ne suffisent donc pas à exclure son existence.
