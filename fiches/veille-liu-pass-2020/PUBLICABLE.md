# Que révèle la longueur du plus court programme sur les fonctions à sens unique ?

## Questions et réponses

**Une fonction facile à calculer peut-elle être difficile à inverser ?** C’est l’hypothèse des fonctions à sens unique. Yanyi Liu et Rafael Pass démontrent en 2020 qu’elle équivaut à une difficulté de mesure. Si l’on tire une suite de bits à pile ou face et qu’on demande la longueur du plus court programme qui l’écrit dans un temps prescrit, toute méthode probabiliste de temps polynomial se trompe avec une probabilité au moins inversement polynomiale. [Théorème 3.1, p. 9](https://eccc.weizmann.ac.il/report/2020/052/revision/2/download/#page=10)

**Que veut dire « inverser » si plusieurs entrées donnent la même sortie ?** Il suffit d’en retrouver une. Par exemple, la fonction qui efface le dernier bit envoie $110$ et $111$ sur $11$. Renvoyer $110$ réussit dans les deux cas. Ajouter un zéro à la sortie inverse ainsi cette fonction sur toute image. [Définition 2.1, p. 7](https://eccc.weizmann.ac.il/report/2020/052/revision/2/download/#page=8)

**Que compte-t-on si les bits forment la table d’une fonction booléenne ?** Un programme peut produire la table entière. Un circuit booléen reçoit des bits d’adresse et donne la valeur de la fonction à cette adresse. Les longueurs des programmes se mesurent en bits, la taille des circuits en portes. [Kabanets et Cai, définition de MCSP, p. 1](https://www2.cs.sfu.ca/~kabanets/papers/mincircuit.pdf#page=1)

## Tirer une chaîne ou tirer un antécédent

Pour définir $K^t(x)$, on fixe une machine universelle et un budget $t(n)$, où $n$ désigne la longueur de $x$. Parmi les descriptions binaires qui produisent exactement $x$ en au plus $t(n)$ étapes du calcul décrit, on retient la longueur minimale. Un algorithme qui estime $K^t$ reçoit directement une chaîne uniforme $X_n$ de $n$ bits. Il doit rendre un entier. [Définition de $K^t$, § 2.2, p. 8](https://eccc.weizmann.ac.il/report/2020/052/revision/2/download/#page=9)

L’expérience d’inversion commence aussi par $X_n$ uniforme. L’inverseur reçoit sa longueur en unaire et **l’image** $f(X_n)$. Une sortie qui a beaucoup d’antécédents de longueur $n$ est donc plus fréquente. Pour une fonction à sens unique, le calcul de $f$ prend un temps polynomial et, pour chaque inverseur probabiliste polynomial $A$ et chaque polynôme positif $q$, la probabilité que $A$ trouve une préimage est inférieure à $1/q(n)$ pour tout $n$ suffisamment grand. C’est le sens de « succès négligeable ». Le tirage inclut les choix aléatoires de $A$. [Définition 2.1, p. 7](https://eccc.weizmann.ac.il/report/2020/052/revision/2/download/#page=8)

## Deux marges différentes

Fixons une constante $\varepsilon>0$ puis un polynôme de temps $t(n)\ge(1+\varepsilon)n$. Pour ce $t$, l’existence d’une fonction à sens unique équivaut à la condition suivante. Il existe un polynôme positif $p$ tel que, pour **chaque** heuristique probabiliste polynomiale $H$, à **toute** longueur $n$ suffisamment grande pour cette heuristique,

$$
\Pr[H(X_n)\ne K^t(X_n)]>1/p(n).
$$

La probabilité porte sur la chaîne et le hasard de $H$. Tous les algorithmes partagent le même $p$. Réciproquement, pour construire une fonction à sens unique, il suffit d’établir cette condition pour un seul polynôme positif $t$. Les auteurs construisent d’abord une fonction dont chaque inverseur efficace échoue avec une probabilité au moins inversement polynomiale, puis utilisent une amplification qui rend son succès négligeable. L’existence effective d’une fonction à sens unique reste l’hypothèse cryptographique. [Définition 2.4, p. 8](https://eccc.weizmann.ac.il/report/2020/052/revision/2/download/#page=9) · [Théorèmes 3.1 et 4.1, p. 9–10](https://eccc.weizmann.ac.il/report/2020/052/revision/2/download/#page=10)

Dans l’autre sens, l’existence d’une fonction à sens unique donne davantage. Pour tous $d,\varepsilon>0$ constants et tout $t$ admissible, la probabilité d’échec reste supérieure à $1/p(n)$ pour un certain polynôme positif $p$, même si l’on compte comme succès toute réponse entre $K^t(X_n)-d\log_2 n$ et $K^t(X_n)+d\log_2 n$, bornes comprises. Ici encore, $p$ est fixé avant le choix de $H$. Pour $n=1024$ et $d=1$, une estimation à dix bits près est correcte dans les deux directions. La fréquence réelle des erreurs à cette longueur dépend aussi de l’heuristique. [Définition 2.5, p. 8](https://eccc.weizmann.ac.il/report/2020/052/revision/2/download/#page=9) · [Théorème 3.1(c), p. 9](https://eccc.weizmann.ac.il/report/2020/052/revision/2/download/#page=10)

## Du programme qui écrit au circuit qui répond

La table $0001$, dans l’ordre $00,01,10,11$, se lit à l’aide d’une porte ET. Pour décrire un circuit quelconque de $s$ portes binaires sur $k$ entrées, il faut enregistrer le type de chaque porte et les numéros de ses deux prédécesseurs. On obtient un code de $O((s+1)\log_2(s+k+2))$ bits. Le programme qui décode ce circuit et l’évalue à chacune des $2^k$ adresses produit bien la table. Son temps peut dépasser le budget $t(2^k)$ choisi au départ. Dans l’autre sens, dérouler un programme qui écrit la table, puis en sélectionner le bit demandé, coûte des portes en fonction de son temps d’exécution et de la longueur de la table. [Modèle des circuits de Kabanets et Cai, p. 1](https://www2.cs.sfu.ca/~kabanets/papers/mincircuit.pdf#page=1) · [Discussion de Liu et Pass sur MCSP, p. 3](https://eccc.weizmann.ac.il/report/2020/052/revision/2/download/#page=4)

Pour transporter la difficulté moyenne à la minimisation des circuits, il faudrait montrer comment une bonne réponse sur la taille des circuits permet d’estimer $K^t$ avec la précision et la fréquence de succès du théorème. La distribution des tables interrogées compte aussi. Par exemple, ajouter des zéros à une chaîne pour atteindre une longueur puissance de deux concentre toutes les requêtes sur des tables à suffixe fixé. Les garanties d’une heuristique sur des tables uniformes peuvent y perdre toute leur force. [Les deux modèles comparés par les auteurs, § 1.1, p. 3](https://eccc.weizmann.ac.il/report/2020/052/revision/2/download/#page=4)

Yanyi Liu et Rafael Pass, *On One-way Functions and Kolmogorov Complexity*, FOCS 2020. Les numéros de page renvoient à la pagination imprimée de la révision 2 du rapport ECCC, datée du 24 septembre 2020. [Notice et historique des versions](https://eccc.weizmann.ac.il/report/2020/052/) · [Publication IEEE](https://doi.org/10.1109/FOCS46700.2020.00118)
