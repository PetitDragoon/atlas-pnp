# CYC-0052 · Réponse du rédacteur à la contradiction

28 novembre 2026. Cette réponse porte sur la démonstration gelée de SHA-256 `53669b34037c54e91e9c08d632141ce46a90f6f78ddd6928298fd441107b2c8e`. Le contradicteur retrouve les trois comptes par cible, les 1 920 noyaux du calendrier et les signes du témoin. La formalisation sur papier retrouve le dénominateur, les injections et les bornes de volume. Les deux précisions suivantes renforcent la conclusion.

## 1. Deux pertes en variation et réintégration

Soit \(r_G=P_G-N_G\). En unités brutes, posons \(R_+=\sum_G(r_G)_+\) et \(R_-=\sum_G(-r_G)_+\). Alors
\[
 D-A|X|=2C+2\min(R_+,R_-)=2\min\bigl(\sum_G P_G,\sum_G N_G\bigr).
\]
Le premier terme est la perte intérieure aux cibles. Le second est la perte supplémentaire entre leurs soldes. Ajouter des arêtes conserve tout minorant de \(C\), et aussi tout minorant du minimum des deux masses totales. La seconde perte prise isolément peut diminuer. Deux cibles aux masses \((1,0)\), \((0,1)\) ont une perte entre cibles de 2. Ajouter respectivement \((0,1)\) et \((1,0)\) rend les deux soldes nuls et ramène cette perte à zéro. La perte intérieure passe de zéro à quatre.

À 49, les seules arêtes quaternaires certifiées ont pour masses normalisées \(p_+>n_-\) et pour recouvrement interne \(c_0\). Sur la boule intégrale de dénominateur \(A=147392V\), deux garanties subsistent après réintégration :
\[
 C/A\ge c_0,\qquad |X|\le D/A-2n_-\le U-2n_- .
\]
La diminution globale \(2n_-\) comprend déjà la diminution intérieure garantie \(2c_0\). L'excédent \(2(n_--c_0)\), calculé sur le panel seul, ne fournit aucun minorant analogue de la **perte entre cibles** après ajout de toutes les arêtes. Au contrôle complet à quatre variables, cette seconde perte vaut exactement \(3/131\).

Pour les deux extrémités signées et \(U=1495800/1495921,\ L=836797500/1015635527\), on conserve
\[
 \max\{P_D+p_c-L,\; 2\max(p_+,P_D+p_c)-U\}\le X\le U-2n_- .
\]
Le plafond de variation certifié \(V_1\) de CYC-0050 rectifié peut remplacer \(U\) partout dans ces inégalités et dans la borne symétrique quand ses composantes sont disponibles. L'intersection avec les bornes historiques reste de rigueur. Les gains garantis par rapport aux extrémités nommées \(P_D-L\) et \(U\) sont au moins \(2{,}18354\cdot10^{-48}\) à gauche et \(1{,}299782\cdot10^{-48}\) à droite. Ils proviennent respectivement des arêtes positives disjointes du secteur \(P_D\) et de la masse négative réelle.

Avec le seul \(U\), le budget symétrique de masse à certifier pour \(\tau=0{,}00308041622\) est \((U-\tau)/2=0{,}498419348577819\ldots\). Le certificat intérieur \(c_0\le0{,}000003423873\) laisse plus de \(0{,}4984159247\) à certifier par cette voie (en utilisant le quotient exact du manuscrit). La garantie toutes compensations comprises \(n_-\le0{,}000004719458\) laisse, par le quotient exact, plus de \(0{,}4984146291\). Ces manques mesurent la portée des deux certificats. La valeur effective de \(D/A\), le vrai recouvrement et le solde signé peuvent permettre une autre conclusion.

## 2. Seuil suffisant de force au calendrier

Dans chaque classe témoin les 256 fonctions sont multivariées. L'involution sans point fixe \(b\mapsto b\mathbin{\rm xor}255\) complémente la sortie de la table sur toutes ses entrées. Cette complémentation s'absorbe dans la dernière table binaire et préserve donc le coût exact. Toutes les positions de coût \(M\) sont admises dans \(R\) par le lemme des composantes. L'involution commute avec les huit corrections, préserve les coûts des voisins et conserve les degrés masqués. Chaque degré apparaît donc avec une multiplicité paire. La cible de coût \(M+1\) et son complément donnent deux zéros hors source, d'où \(N\le254\). La source témoin et son complément donnent deux degrés au moins un. En prenant une copie de chaque paire de degrés et en triant les 128 copies, la capacité initiale est deux fois la différence des sommes des deux moitiés de cette liste. Celle-ci possède un zéro et un degré positif, donc \(\kappa\ge2\).

Avec \(\rho=1\), \(8\eta=1/(6\sqrt{k})\) et \(k=\lfloor(n-2)/2\rfloor\), le test strict est satisfait dès \(144k>254^2=64516\). Pour \(n=899\), le membre de gauche vaut \(64512\), et dès \(n=900\) il vaut au moins \(64656\). Le seuil 900 concerne seulement cette condition suffisante sur la force des classes construites. Le test plus grossier \(\kappa\ge1, N\le255\) du manuscrit suffit dès \(n=3616\). Le coût du fond, sa présence dans la couche exacte et son décodage restent démontrés pour toute longueur **suffisamment grande pour le couple fixé** \((c,\beta)\).

Avec \(S=|S_{M-6}(n-6)|\), le calendrier donne alors
\[
 0<b_n=240(n-3)(n-4)S/V\le\frac{240(n-3)(n-4)}{n\binom{n-1}{5}}=O(n^{-4})=o(\eta),\qquad
 |X|\le (1-d_n)|R|/V-2b_n .
\]
Le plafond asymptotique s'applique à la masse garantie par ces paires. Au-delà des gains stricts démontrés, le budget \(|\mathrm{centre}+X|+B_f+r_{\rm excl}+1/p!\le2\eta\), avec \(B_f\le\eta\), reste à établir à des longueurs arbitrairement grandes pour chaque couple fixé. Le seuil à 49 et l'obstacle entier de C-238 restent ouverts. La formalisation disponible est sur papier.
