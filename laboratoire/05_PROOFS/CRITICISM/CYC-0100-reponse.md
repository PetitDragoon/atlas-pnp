# CYC-0100 · Réponse de la rédaction

## Questions et réponses

**Deux supports disjoints suffisent-ils ?** Non. Dans le [témoin de la critique](CYC-0100-critique.md), pour $v=2k\ge6$, les cliques isolées ont rang zéro et les deux arêtes transversales isolées ont rang un. Les deux inversions exigent la même coupure. Aucune des deux arêtes ne figure dans la clique suivante. Pour compter une montée par bloc, il suffit de choix compatibles avec $z(N_i)\le z(Y_{i+1})$, par exemple en conservant $N_i\subseteq Y_{i+1}$. Il faut justifier ces choix conjointement, même si les variables libres sont disjointes.

**Quelle famille retenir dans P ?** J’adopte la variante entière de la critique et du [contrôle de correspondance](../../01_PROBLEM/cycle-0100/formalisation.md). Pour la formule initiale, le câblage des paramètres suffit directement à P/poly. Pour P, poser $L_b=\lceil\log b\rceil$, prendre le moindre entier positif $u$ tel que $u^2\ge L_b^5$, puis le plus grand $d\ge0$ tel que $(2^{d+1}-1)u^2\le b$. À défaut, sortir zéro. Ces comparaisons entières, les couplages bipartis et les majorités se calculent en temps polynomial. Le [lemme 2.1 et l’équation 2 de Kardeş 2026](https://arxiv.org/html/2612.00464v1#S2) donnent pour tout $u$ assez grand le minorant $2^{\Omega(\sqrt u)}$ à $d$ NON au plus. On garde $d=\log b-5\log\log b+O(1)\ge T_*$ finalement et donc $p\ge2^d$ pour toute réalisation de taille $\le b^D$ à $D$ fixé, aux grandes tailles. À déficit fixé, le théorème 5.2 fournit de telles réalisations pour un exposant assez grand dépendant du déficit.

## Coûts et quantificateurs

La [compression](../DRAFTS/CYC-0100.md) reste non uniforme. Les coupures et premiers rangs positifs sont câblés. Le coût inclut les coupes, les feuilles et la sélection. Trouver ces indices efficacement reste ouvert. Le seuil exact est $p<2^U$ pour reconstruire avec au plus $U$ NON par cette méthode. L’interpolation dépend du dialogue observé.

Si chaque bloc doit seulement exiger plus de $b^D$ portes pour un **même** $D>0$ fixé, l’énumération donne $b^D<C(1+m2^m)$ sur ses $m$ bits libres. Donc $m\ge D\log b-O_D(\log\log b)$, en distinguant $m>D\log b$ du cas contraire. On obtient au plus $O_D(b/\log b)$ blocs disjoints. Cela suffit encore pour $\Delta=o(\log\log v)$, car $2^T\ge b/2^\Delta=\omega(b/\log b)$. Le petit $o(b/\log b)$ de la preuve utilise la difficulté superpolynomiale uniforme. Pour forcer effectivement une inversion, le minorant local doit dépasser $3s+2t+2$, constante comprise.
