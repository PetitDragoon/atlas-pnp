# Isoler une solution pour décider s’il en existe une

## Questions et réponses

**Que garantit le lemme d’isolation pour les k-CNF ?** À partir d’une formule satisfaisable, un tirage peut produire une formule ayant exactement une solution sur les mêmes variables. Les auteurs bornent la largeur des nouvelles clauses et la probabilité de réussite.

**Puis-je conserver un seul témoin sans perdre le verdict ?** Une solution conservée certifie que la formule d’origine était satisfaisable. Un tirage peut aussi éliminer toutes ses solutions. Une entrée impossible reste impossible à chaque essai.

**Le coût des tentatives annule-t-il le gain ?** Cela dépend du prix de chaque appel au solveur spécialisé et de la probabilité d’isoler un témoin. Pour les grandes largeurs, les auteurs bornent le surcoût dans l’exposant. Pour une largeur fixée à trois, ils donnent une implication entre temps sous-exponentiels.

## Ce que reçoit le solveur

Une $k$-CNF est une conjonction de clauses d’au plus $k$ littéraux. Sous la promesse *Unique k-SAT*, le solveur doit répondre NON à zéro solution et OUI à une solution. À partir de deux solutions, sa réponse est libre. Dans la convention probabiliste de l’article, il répond toujours NON sur une entrée impossible et répond OUI avec probabilité au moins $1/2$ sur une entrée à solution unique. [Article, p. 387–388](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/CalabroImpagliazzoKabanetsPaturi_2008_jcss.pdf#page=2)

Le lemme 3 transforme une formule $F$ sur $n$ variables en ajoutant des contraintes. Si $F$ a zéro solution, toute sortie en a zéro. Si $F$ en a une, la sortie garde cette solution ou la perd. Si $F$ en a plusieurs, la sortie peut en garder zéro, une ou plusieurs. Pour toute entrée satisfaisable et tout $0<\varepsilon<1/4$, l’édition publiée garantit

$$
k'=\max\left(k,\left\lceil\varepsilon^{-1}\ln(1/\varepsilon)\right\rceil\right),
\qquad
\Pr[\text{exactement une solution}]\ \geq\
p_0=\frac{2^{-3h(2\varepsilon)n}}{32n}.
$$

Ici $k'$ est la largeur maximale de sortie et $h(t)=-t\log_2t-(1-t)\log_2(1-t)$. Le nombre de variables reste **exactement $n$**. Pour $k,\varepsilon$ fixés, un essai prend un temps polynomial. Il tire une estimation de l’ordre de grandeur du nombre de solutions, impose des équations de parité aléatoires sur au plus $k'$ variables, puis fixe des coordonnées au hasard. Les premières contraintes peuvent concentrer les survivants dans une petite boule de Hamming. La dernière restriction peut y distinguer un seul point. [Lemme 3 et preuve, p. 389–390](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/CalabroImpagliazzoKabanetsPaturi_2008_jcss.pdf#page=4)

## Le coût d’une décision

Avec un oracle exact sur la promesse, $O(1/p_0)$ tirages indépendants suffisent pour une probabilité de réussite constante. Avec le solveur de l’article, un essai complet réussit avec probabilité au moins $p_0/2$ sur une entrée satisfaisable. On accepte dès le premier OUI. Si l’entrée est impossible, toutes les sorties sont négatives et dans la promesse. Si elle est satisfaisable, un OUI sur une sortie à plusieurs solutions est aussi une bonne réponse. Après $r$ essais, la probabilité de manquer une entrée satisfaisable est au plus $(1-p_0/2)^r$. Cette garantie laisse inconnus le taux réel de succès sur une formule donnée et le nombre d’essais réellement nécessaires. [Conventions, p. 388, et amplification, lemme 5, p. 390–391](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/CalabroImpagliazzoKabanetsPaturi_2008_jcss.pdf#page=5)

La comparaison avec Valiant–Vazirani porte sur deux ressources. Leur hachage isole un témoin avec probabilité $\Omega(1/n)$, ce qui autorise $O(n)$ essais. Les parités peuvent y être denses. Leur traduction ordinaire en clauses courtes avec auxiliaires peut porter le nombre de variables à l’ordre de $n^2$. Un solveur en $2^{aN}$ sur $N$ variables paie cet agrandissement dans son exposant à chaque essai. Le lemme 3 conserve $n$ en acceptant une largeur $k'$ et une garantie de succès plus faible. [Comparaison des auteurs, § 1.1–1.2, p. 387–388](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/CalabroImpagliazzoKabanetsPaturi_2008_jcss.pdf#page=2)

## La largeur trois et la limite des grandes largeurs

Les auteurs notent $s_k$ et $\sigma_k$ les infimums des exposants de temps aléatoire pour la décision générale et sous promesse. Pour $k$ suffisamment grand, le choix $\varepsilon=\ln(k)/k$ permet de garder $k'=k$. Le lemme 5 donne $0\le s_k-\sigma_k\le O((\ln k)^2/k)$. Le théorème 1 en déduit l’égalité des **limites** quand $k$ tend vers l’infini. [Théorème 1, p. 388, et lemme 5, p. 390–391](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/CalabroImpagliazzoKabanetsPaturi_2008_jcss.pdf#page=3)

Pour **3-SAT**, le corollaire 2 affirme que si Unique 3-SAT admet un algorithme aléatoire en $O(2^{\eta n})$ pour tout $\eta>0$, alors il en va de même pour tout $k$-SAT de largeur fixée $k\ge3$. La preuve raréfie les clauses, applique l’isolation puis recode la sortie en 3-CNF avec un prolongement unique des variables auxiliaires. Elle obtient au plus $C(k,\varepsilon)n$ variables. L’égalité $s_3=\sigma_3$ pour des exposants positifs reste une conjecture dans cet article. Le lemme 3 seul ne conserve pas simultanément la largeur trois et les $n$ variables pour son intervalle de paramètres. [Corollaire 2, p. 388, preuve p. 391, questions ouvertes § 5](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/CalabroImpagliazzoKabanetsPaturi_2008_jcss.pdf#page=6)

L’unicité peut même enlever un avantage à un algorithme de recherche. Pour la procédure de Paturi, Pudlák et Zane analysée au théorème 8, le majorant du temps moyen pour trouver un témoin sur une formule satisfaisable à $s$ solutions est $\operatorname{poly}(n)(2^n/s)^{1-1/k}$. Ce majorant décroît quand $s$ augmente. [Théorème 8, p. 392](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/CalabroImpagliazzoKabanetsPaturi_2008_jcss.pdf#page=7)

Chris Calabro, Russell Impagliazzo, Valentine Kabanets et Ramamohan Paturi, *The Complexity of Unique k-SAT: An Isolation Lemma for k-CNFs*, **Journal of Computer and System Sciences** 74(3), 386–393, 2008. [Page des auteurs](https://www2.cs.sfu.ca/~kabanets/Research/cikp.html) · [Édition publiée](https://doi.org/10.1016/j.jcss.2007.06.015)
