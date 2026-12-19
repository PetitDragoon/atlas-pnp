---
aliases:
  - "Deux questions de parité sur les graphes cubiques · Rang des différences et choix successifs"
origine: "laboratoire"
releve: "2026-12-15"
source: "fiches/2026-12-15-deux-lectures-et-rang-des-differences.md"
---

# Deux questions de parité sur les graphes cubiques · Rang des différences et choix successifs

Statut — Proposition exploratoire à auditer. Notamment vérifier le lemme des paires disjointes et le contrôle du nombre de sommets actifs. Aucun cycle ouvert et aucun niveau attribué.  
Relevé — 2026-12-15  
Mots-clés — Mission Floki, Tseitin, graphe cubique, séparateur, questions simultanées, questions séquentielles, complexité en requêtes, forme quadratique, matrice alternée, différences secondes, degré, graphe des arêtes  
Concepts — borne, transfert, verification, decision  
Format — 2026-12-15, Codex

## Questions et réponses

**Savoir quelle question poser après la première réponse permet-il de calculer la même fonction avec moins de questions ?** Oui pour le séparateur cubique étudié ici. Sur $m$ arêtes, il demande $m$ questions de parité simultanées, ou exactement $\lfloor m/2\rfloor+1$ questions successives, au pire après avoir lu les écarts.

**Une deuxième question permet-elle de diminuer le degré du certificat ?** Pour les graphes simples connexes à trois arêtes par sommet et à partir de 32 sommets, le raisonnement proposé exclut tout gain, même si la première réponse guide la seconde. La preuve ne tranche pas toutes les petites tailles.

**Comment passer d’une contrainte locale à un obstacle global ?** Marquer les sommets où changer deux arêtes à la fois produit une interaction. Deux questions autorisent au plus quatre sommets marqués à la fois. Un certificat de degré au plus cinq obligerait chaque sommet à être marqué sur au moins un huitième des mots.

## En mots simples

Il y a deux décisions de nature différente. On peut choisir les parités à demander une fois les désaccords connus. On peut aussi attendre la première réponse pour formuler la deuxième question. Le calcul à degré trois profite de cette seconde liberté. Pour la limite à deux questions, les deux modèles ont la même borne à partir du seuil établi ci-dessous.

- **Familles** — algébrisation, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — algèbre

## Ce que le carnet savait déjà

Par les mots, « rang parité questions » donne notamment les contrôles de représentation, « écarts degré copies » le [[2 - Constatations du laboratoire/2026-12-15-separer-les-copies-du-degre-aux-valeurs-conservees|cadrage initial]]. Par le sens :

- « Une fonction dont les différences secondes ont petit rang se calcule-t-elle avec deux questions de parité ? » a donné la [[1 - Fiches de fond/16-coupures-affines|fiche 16]] en deuxième position. Son rang porte sur une matrice de communication, alors qu’ici il porte sur la forme polaire d’un polynôme quadratique.
- « Peut-on maintenir une contrainte locale après traduction en annulant les termes de degré deux dans une somme globale ? » et « Quelle mesure du nombre d'informations nécessaires reste valide si l'on choisit les lectures en fonction des incohérences ? » ont toutes deux donné le cadrage initial en premier.

## Énoncé et notations

Graphe simple connexe, $N$ sommets de degré trois, $m=3N/2$ arêtes. Les parités prescrites ont une somme impaire. À chaque sommet, coder les quatre triplets interdits par quatre clauses séparées. Un bit brut par occurrence. $P$ est le sous-espace des mots cohérents $p(x)$ répétant les valeurs d’arête, $Q$ l’ensemble des mots satisfaisant toutes les clauses sur leurs copies indépendantes. Le séparateur $h$ vaut 1 sur $P$ et 0 sur $Q$. On travaille sur $\mathbb F_2$ en polynômes multilinéaires.

Les écarts sont libres. Pour tout mot $w$, la fonction $x\mapsto h(w+p(x))$ est calculable avec le même nombre de questions de parité que sur la fibre d’écarts correspondante. Le décalage connu de l’origine ne change que des constantes. Le degré de $h$ lui-même se mesure sur les $12N$ bits bruts. Les preuves ci-dessous ne chiffrent pas le coût de détermination des questions.

## Résultat A. Budget exact au degré trois

Le [[2 - Constatations du laboratoire/2026-12-15-separer-les-copies-du-degre-aux-valeurs-conservees|cadrage initial, section sur le degré trois]] donne l’unicité du séparateur cubique, XOR des violations de toutes les clauses. Sur un translaté de $P$, chaque sommet contribue la parité des indicatrices de quatre points de trois bits, donc une fonction quadratique au plus. Inversement n’importe quel ensemble de deux ou quatre points est réalisable comme support local, de même que l’ensemble vide. Il suffit de compléter la liste par des paires identiques, puis de choisir séparément les copies brutes des quatre clauses. On peut ainsi réaliser un produit de deux bits, un bit isolé, ou le XOR d’un produit et du troisième bit.

**Majoration.** Une fonction quadratique de rang polaire $2r$ est une somme de $r$ produits de paires de coordonnées indépendantes, plus une forme affine. Pour le voir, choisir deux vecteurs de couplage 1, poursuivre sur leur orthogonal, puis constater que deux fonctions de même forme polaire diffèrent d’une fonction affine. Demander le premier bit de chaque paire, puis une seule parité pour toute l’expression restante. Cela coûte au plus $\lfloor m/2\rfloor+1$ questions successives. Les $m$ bits individuels suffisent en parallèle.

**Exemple imposant les deux maxima.** Attribuer chaque arête à l’un de ses sommets pour que tous les effectifs soient pairs sauf éventuellement un au sommet racine. Sur un arbre couvrant, attribuer d’abord les arêtes hors arbre, puis remonter des feuilles vers la racine en réglant la parité du sommet quitté avec son arête parente. Grouper les arêtes attribuées par paires. Chaque sommet peut réaliser son produit éventuel et ajouter le bit restant s’il y en a un. Sur une même fibre on réalise alors

$$f(x)=\sum_{j=1}^{\lfloor m/2\rfloor}x_{2j-1}x_{2j}+[m\text{ impair}]x_m.$$

Aucune translation non nulle ne laisse $f$ inchangée. Une translation sur une paire crée une partie linéaire non nulle dans la différence, et changer le dernier bit isolé ajoute 1. Le noyau d’un résumé simultané doit être nul.

Si $m=2r$, la somme des signes $(-1)^{f(x)}$ vaut $2^r$ par produit sur les paires. Le nombre de 1 vaut $2^{2r-1}-2^{r-1}$, non divisible par $2^r$. Un arbre de profondeur au plus $r$ aurait des feuilles non vides de tailles multiples de $2^r$, impossible. Si $m=2r+1$, toute feuille constante est affine et son espace de directions est isotrope pour la forme polaire. Il ne contient pas la direction du bit isolé. Sa projection sur les $2r$ premières coordonnées est donc injective, isotrope et de dimension au plus $r$ (elle est contenue dans son orthogonal). Il faut au moins $r+1$ questions. Ces arguments concernent la fonction cubique globale, qui devient quadratique sur chaque fibre.

## Résultat B. Deux questions ne descendent pas sous six à partir de 32 sommets

Supposons un séparateur de degré au plus cinq calculé par deux questions successives. À écarts fixés, la première réponse est affine $a$ et les deux sous-arbres ont pour résultats des fonctions affines $b_0,b_1$. La sortie vaut $b_0+a(b_0+b_1)$. Sa forme polaire est de rang au plus deux.

Pour une arête $e$, écrire $\Delta_e$ pour la différence par retournement de toutes ses copies. La matrice $H_{ef}(w)=\Delta_e\Delta_f h(w)$ est alternée. Chacune de ses entrées a degré au plus trois en $w$ et est invariante sous toutes les translations de $P$, car les restrictions de $h$ sont quadratiques. Un sommet est actif au mot $w$ si une paire de ses arêtes donne une entrée non nulle.

### 1. Deux arêtes sans sommet commun donnent toujours zéro

En coordonnées de littéraux faux, chaque monôme de $h$ contient les trois occurrences d’une même clause, car $h$ s’annule sur l’ensemble $Q$ stable par sous-support. Pour deux arêtes sans sommet commun, chaque clause contient au plus une des deux. Dans chaque clause, désigner une paire de coordonnées non touchées. Ces paires sont disjointes en occurrences. Tout monôme de $H_{ef}$ contient encore une paire désignée complète.

**Lemme des paires.** Un polynôme de degré au plus trois, invariant par retournement de toutes les copies de chaque variable, dont chaque monôme contient une paire désignée, est nul si ces paires sont disjointes et leurs deux coordonnées portent des variables distinctes.

En effet, supposons présent le monôme $y_i y_j y_k$ avec paire désignée $i,j$. La différence selon la variable de $i$ contient alors $y_j y_k$. Pour l’annuler, il faut un autre terme contenant $j,k$ et une troisième coordonnée sur la variable de $i$. Comme $j$ est déjà appariée à $i$, cette troisième coordonnée ne peut être que la partenaire de $k$. En prenant la différence selon la variable de $j$, cette même partenaire devrait porter la variable de $j$. C’est impossible. Il ne reste que des paires. Dans la différence selon la variable de $i$, la coordonnée $j$ ne peut provenir que de sa propre paire. Cela exclut également les termes quadratiques.

### 2. Chaque sommet doit pouvoir être actif

Supposons que les trois entrées d’un sommet soient identiquement nulles. Pour chaque mot, la restriction aux translations de ses trois arêtes est alors affine. On reprend localement le [[2 - Constatations du laboratoire/2026-12-15-separer-les-copies-du-degre-aux-valeurs-conservees|minorant du cadrage initial]].

Préserver une satisfaction extérieure indépendante de ces trois arêtes en exigeant qu’une des deux autres occurrences de chaque clause voisine soit vraie et que les autres clauses extérieures soient vraies. Sur un tel extérieur, une valeur non nulle du séparateur exige que les quatre translations interdites localement soient quatre points distincts d’un plan affine. En coordonnées $a,u,v,s$ du cadrage, il faut donc $s=0$, $u\ne0$, $v\ne0$. Les trois facteurs de $s=0$ et un bit de chacun de $u,v$ épuisent les cinq degrés. L’indépendance en $a$ qui en résulte contredit l’existence d’une translation locale satisfaisant toutes les clauses à extérieur fixé.

Ainsi tout monôme portant une clause entière $c$ de ce sommet doit aussi porter les deux occurrences non partagées d’une clause voisine $d$. C’est le seul moyen de ne pas s’annuler coefficient par coefficient sur les supports autorisés, avec deux degrés disponibles. La différence selon les deux arêtes de $c$ autres que l’arête commune laisse la copie commune de $c$ et la paire de $d$. Aucun autre monôme ne donne cette trace. Un autre terme portant $c$ devrait garder cette même paire. Un terme portant $d$ en entier conserverait les trois bits de $d$ car les deux directions de différence n’y figurent pas. Une troisième clause entière exigerait six bits avec la trace. Donc aucun monôme ne porte de clause entière de ce sommet.

Or on peut satisfaire toutes les charges sauf une, en inversant celle du sommet choisi et en résolvant sur un arbre couvrant. Le mot cohérent obtenu viole une seule clause à ce sommet. Tous les monômes seraient nuls sur ce mot, contradiction.

### 3. Au plus quatre sommets actifs simultanément

Pour une matrice de rang deux, étiqueter les arêtes par les deux bits des coefficients des formes linéaires $a$ et $b_0+b_1$. Une entrée est non nulle exactement pour deux étiquettes non nulles distinctes. Par l’étape 1, deux arêtes disjointes d’étiquettes non nulles ont la même étiquette.

Si tous les sommets actifs sont adjacents deux à deux, ils sont au plus quatre. Sinon prendre deux sommets actifs non adjacents, chacun avec deux arêtes d’étiquettes différentes. On peut mettre les deux paires en correspondance de façon à joindre des étiquettes différentes (parmi les deux permutations, au moins une convient). Les arêtes ainsi mises en correspondance se rencontrent donc. Cela donne un cycle de longueur quatre. Les arêtes opposées ont même étiquette et les deux paires opposées ont des étiquettes différentes. Toute autre arête d’étiquette non nulle doit rencontrer les deux arêtes d’au moins une paire opposée. Ses deux extrémités sont donc dans ce cycle. Les seuls sommets actifs possibles sont les quatre du cycle. Une matrice nulle n’active aucun sommet.

### 4. Compter sur le cube brut

Par l’étape 2, pour chaque sommet choisir une entrée non identiquement nulle. Un polynôme non nul de degré au plus trois vaut 1 sur au moins un huitième des mots. Fixer arbitrairement les variables extérieures à un monôme de degré maximal laisse ce monôme présent, donc au moins une valeur non nulle sur ses bits. Le nombre moyen de sommets actifs est ainsi au moins $N/8$. Par l’étape 3 il est strictement inférieur à quatre, car sur les mots cohérents la matrice est nulle. Donc $N<32$.

Sur un graphe sans cycle de longueur quatre, la borne par mot devient trois, et deux si le graphe n’a pas non plus de triangle. Les seuils suffisants correspondants sont 24 et 16 sommets. La construction de degré six à une question du cadrage initial donne l’autre sens.

## Contrôles et limites

Lancer `python3 -B experiences/lectures_rang_differences.py`. Le [programme](../../../experiences/lectures_rang_differences.py) utilise uniquement les listes d’arêtes des cinq exemples du premier calcul. Il contrôle l’exemple quadratique sur toutes les translations de chaque graphe et énumère les configurations d’étiquettes compatibles, à permutation des étiquettes non nulles près. Il contrôle aussi l’injectivité de la liste des différences sur les termes possibles pour 27 attributions de trois paires à trois axes avec trois coordonnées libres supplémentaires.

| Graphe | Arêtes | Rang obtenu | Étiquetages admis | Maximum actif |
|---|---:|---:|---:|---:|
| Complet à quatre sommets | 6 | 6 | 199 | 4 |
| Biparti complet 3 par 3 | 9 | 8 | 644 | 4 |
| Prisme triangulaire | 9 | 8 | 652 | 4 |
| Cube | 12 | 12 | 4 266 | 4 |
| Deux blocs joints par un pont | 15 | 14 | 33 013 | 4 |

Ces étiquetages satisfont les contraintes nécessaires de support. Ils ne sont pas tous certifiés réalisables par un séparateur. Les petits exemples testent les lemmes, pas la conclusion à partir de 32 sommets. Le seuil 32 est suffisant, son optimalité reste ouverte. Le rang de la forme polaire ne donne à lui seul ni la taille du circuit ni le nombre de lectures de bits individuels. L’antériorité des arguments de rang et de leur combinaison avec les clauses doit encore être examinée.

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-15-separer-les-copies-du-degre-aux-valeurs-conservees|Séparer des copies incohérentes · Combien de valeurs faut-il garder pour un certificat de faible degré ?]] (prolonge l’analyse à une lecture choisie après les écarts de)
- compare : [[1 - Fiches de fond/16-coupures-affines|Un système facile peut avoir un rang exponentiel sur toutes les coupures équilibrées]] (compare le rang des différences secondes au rang d’une matrice de communication dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-15-deux-lectures-et-rang-des-differences.md`](../../../fiches/2026-12-15-deux-lectures-et-rang-des-differences.md)
