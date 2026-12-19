---
aliases:
  - "Combien de choix faut-il faire pour ajouter des parités à une 2-CNF ?"
origine: "laboratoire"
releve: "2026-12-16"
source: "fiches/2026-12-16-clique-ponderee-implications-et-parites.md"
---

# Combien de choix faut-il faire pour ajouter des parités à une 2-CNF ?

Statut — Cadrage exploratoire interne, sans cycle ni niveau de validation. Démonstration à contre-auditer, antériorité du calcul pondéré ouverte.  
Relevé — 2026-12-16  
Mots-clés — 2-SAT, 2-CNF, XOR, parités, implications, antichaîne, rang, clique multicolore, clique pondérée, identité polynomiale, multiplication matricielle  
Concepts — decision, affine, compression, transfert, verification  
Format — 2026-12-16, Codex

## Questions et réponses

**Une solution peut-elle demander beaucoup de variables vraies alors qu’on ajoute une seule parité ?** Oui. Une chaîne d’implications peut les imposer toutes. Après changement d’origine, un seul choix en tête de chaîne suffit alors pour décrire une solution.

**Comment résoudre une 2-SAT si des sommes modulo deux doivent aussi être respectées ?** Pour des clauses à deux littéraux et des équations de parité, il suffit d’essayer des ensembles de générateurs de taille au plus égale au rang résiduel des équations. Chaque ensemble force d’autres changements par implication. S’il existe une solution, l’un des ensembles testés la fournit.

**Peut-on tester plusieurs groupes de choix à la fois ?** Oui. Le calcul devient une somme de poids sur des cliques. Un produit de matrices combine trois groupes. Un tirage dans un corps fini peut manquer une solution, avec une probabilité contrôlée.

## En mots simples

On part d’une affectation qui satisfait déjà les clauses binaires. Une décision de changer un bit peut obliger à en changer d’autres. On garde seulement les décisions dont aucune ne découle des autres. Pour tenir compte de tous les groupes possibles, on donne une variable formelle à chaque décision. Deux groupes différents gardent ainsi des noms différents, même si leur nombre total est pair.

- **Familles** — algébrisation, décomposition
- **Sphère de départ** — logique et preuve
- **Sphère d’accueil** — combinatoire et graphes

## Ce que le carnet savait déjà

Par le sens, « Que coûte à un décideur une petite quantité de croisements entre contraintes binaires et équations linéaires ? » a retrouvé notamment [[1 - Fiches de fond/16-coupures-affines|16]], [[1 - Fiches de fond/61-binaires-et-tomographie-du-cycle-attache|61]] et [[1 - Fiches de fond/17-clauses-mixtes|17]]. La première sépare le coût de Gauss du rang des tables de coupure. La deuxième garde une parité après projection d’un bloc. La troisième compte en énumérant les sous-ensembles de clauses ajoutées aux parités. Ici, le paramètre porte sur les parités ajoutées aux clauses binaires.

« Comment utiliser les opérations qui préservent les solutions pour choisir des témoins représentatifs au lieu de tous les compter ? » a retrouvé notamment [[1 - Fiches de fond/67-selection-deterministe-des-controles|67]], [[1 - Fiches de fond/26-recurrence-tests-et-largeur|26]] et [[1 - Fiches de fond/22-fusion-clauses-parites|22]]. On retient la distinction entre choisir des contrôles et les évaluer, puis la vérification des termes intermédiaires du recollement. Par les mots, « clauses parités » a retrouvé notamment 17, 19 et 22. « implications parités » a rendu notamment 57 et la [[2 - Constatations du laboratoire/2026-12-15-reutilisation-des-fils-et-decision-sat|fiche sur la réutilisation des fils]].

## 1. Point de départ et résultat visé

L’entrée explicite de longueur \(L\) est une 2-CNF et \(r\) équations affines sur \(\mathbb F_2\). On cherche une affectation commune. Dans [Brakensiek, Gopi et Guruswami 2019, fin du § 5, juste après la proposition 5.2](https://arxiv.org/pdf/1902.04740#page=41), prendre \(G=\mathbb F_2^r\), la contribution de la variable \(j\) égale à sa valeur multipliée par la colonne \(j\), et pour ensemble cible le singleton du second membre. Leur remarque donne déjà un temps \((n_0+m)^{O(r)}\) pour \(n_0\) variables et \(m\) contraintes binaires, avec en plus le coût de lecture des équations. La proposition générale porte sur un groupe abélien et donne un exposant en \(|G|\).

On cherche ici à expliciter les témoins et l’exposant. Après les simplifications ci-dessous, soient \(n\) le nombre de variables restantes, \(\rho\) le rang résiduel, \(\rho=3p+t\) avec \(0\le t<3\), et \(D=2(n-\rho+1)+1\). On obtient deux bornes de décision, chacune à un facteur polynomial en \(L\) près.

| Calcul | Borne | Garantie |
|---|---:|---|
| Énumération des ensembles de choix | \(\sum_{j=0}^{\rho}\binom nj\) | Déterministe, fournit un témoin |
| Somme de poids par trois blocs | \(D^{\omega p+t}\) | Aucun faux OUI, probabilité de faux NON au plus \(1/4\) |

Ici \(\omega\) désigne tout exposant réalisable uniformément pour la multiplication de matrices carrées en caractéristique deux. Si l’on prend l’infimum, il faut lui ajouter un \(\varepsilon>0\) fixé. À \(\rho\) fixé, le gain sur l’exposant de l’énumération intervient pour \(p>0\) et \(\omega<3\). La comparaison porte sur les facteurs affichés. Lorsque \(\rho\) grandit, les constantes élevées à la puissance \(\rho\) et le nombre réel de sous-ensembles comptent aussi.

## 2. Décrire les modèles de la base binaire

Résoudre d’abord la 2-CNF seule. Si elle est impossible, répondre NON. Sinon, avec un modèle \(x^0\), écrire \(x=x^0+y\) sur \(\mathbb F_2\) et ajuster le second membre des parités. Le zéro satisfait maintenant la base. Après simplification, il reste des implications \(y_i\Rightarrow y_j\), des exclusions \(\neg y_i\lor\neg y_j\) et des variables forcées à zéro. Une unité négative se traite comme une exclusion d’une variable avec elle-même.

Contracter les composantes fortement connexes des implications. Dans les équations, additionner modulo deux les colonnes d’une même composante. Écrire \(u\ge v\) si \(u\) force \(v\) par un chemin, trivial éventuellement. Pour \(A\) ensemble de composantes, poser \(\downarrow A=\bigcup_{u\in A}\{v:u\ge v\}\). Supprimer toute composante dont la clôture contient une exclusion entière. Elle vaut nécessairement zéro et tout prédécesseur qui la force est supprimé pour la même raison.

Deux composantes restantes sont **compatibles** si la réunion de leurs clôtures ne contient aucune exclusion entière. Tester les seules exclusions explicites entre elles serait insuffisant. Avec \(u\Rightarrow a\), \(v\Rightarrow b\) et l’exclusion de \(a,b\), on doit aussi éliminer le produit \(uv\).

Une réunion de clôtures est permise exactement quand ses générateurs sont compatibles deux à deux. En effet, toute exclusion violée a deux extrémités, chacune apportée par un générateur. Les modèles sont donc les ensembles fermés vers le bas sans exclusion, en bijection avec leurs éléments maximaux. Ceux-ci forment une **antichaîne compatible**, un ensemble de composantes compatibles dont aucune ne force une autre. L’antichaîne vide donne le modèle vide.

Réduire les équations par opérations sur les lignes. Une ligne \(0=1\) fait répondre NON. Écarter les lignes nulles satisfaites et noter \(Hy=b\) le système de rang plein en lignes restant. Si \(\rho=0\), le modèle d’origine convient. Toutes ces préparations ont un coût polynomial.

## 3. Un petit témoin et un critère de rang

Soit \(J\) un modèle commun minimal pour l’inclusion de son ensemble de composantes vraies. Si les colonnes de ses maximaux \(A\) sont dépendantes, une partie non vide de \(A\) a une somme de colonnes nulle. La retirer de \(J\) conserve la fermeture, les exclusions et les parités, en contradiction avec la minimalité. Donc \(|A|\le\rho\). Énumérer tous les ensembles de cette taille au plus, garder les antichaînes compatibles et tester leurs clôtures suffit. On reconstitue ensuite les bits initiaux par les substitutions inverses.

Pour regrouper les essais, former l’indicatrice des parités sur les bits

\[
P(y)=\prod_{i=1}^{\rho}\left(1+b_i+\sum_v H_{iv}y_v\right).
\]

Dans chaque monôme, oublier les répétitions. Annuler le monôme si deux composantes sont incompatibles. Sinon garder seulement les maximaux du support. Ces opérations préservent les valeurs sur tous les modèles de la base. Après regroupement modulo deux, on obtient

\[
R(Y)=\sum_{A} c_A\prod_{v\in A} Y_v,\qquad \deg R\le\rho,
\]

où \(A\) parcourt les antichaînes compatibles. Ces monômes sont indépendants sur les modèles. Sur \(\downarrow B\), celui de \(A\) vaut un exactement quand \(\downarrow A\subseteq\downarrow B\). Trier les clôtures par cardinal croissant donne une matrice triangulaire de diagonale unité. Ainsi **le problème a une solution si et seulement si \(R\) est formellement non nul**. On évalue la forme réduite pour tester cette propriété. Évaluer directement \(P\) sur des valeurs arbitraires oublierait la base.

Pour calculer un coefficient particulier, poser \(J=\downarrow A\) et noter \(\chi_J\) son vecteur indicateur. Alors

\[
c_A=\sum_{B\subseteq A}[H\chi_{J\setminus B}=b]\pmod 2
=[\operatorname{rang} H_A=|A|]\,[b+H\chi_J\in\operatorname{im}H_A].
\]

En effet, chaque \(J\setminus B\) est encore un modèle de la base. Dans la somme des évaluations de \(R\), un monôme de support \(C\subseteq J\) apparaît \(2^{|A\setminus C|}\) fois. Il survit exactement si \(A\subseteq C\), ce qui force \(C=A\) puisque \(C\) est une antichaîne. Le nombre de parties \(B\) qui conviennent est zéro ou \(2^{|A|-\operatorname{rang}H_A}\), d’où la seconde égalité. En particulier, une antichaîne compatible de \(\rho\) colonnes indépendantes suffit pour tout second membre. Pour un coefficient non nul, résoudre pour \(B\) fournit un témoin \(J\setminus B\).

## 4. Évaluer sans développer tous les monômes

Une position \(i\) représente un facteur de \(P\). Elle choisit une composante \(v\) de coefficient un, ou le symbole constant \(\ast\) si \(b_i=0\). Ignorer \(\ast\) dans les tests d’ordre. Après élimination des choix incompatibles, désigner, pour chaque composante maximale choisie, sa première occurrence. Si \(M\) est l’ensemble de ces positions, le poids voulu au point \(z\) est

\[
\prod_{i\in M}z_{v_i}
=\prod_{i\in M}\bigl(1+(z_{v_i}-1)\bigr)
=\sum_{S\subseteq M}\prod_{i\in S}(z_{v_i}-1).
\]

Cette identité permet d’imposer **seulement les déclarations positives**. Une position non marquée peut elle aussi représenter une première occurrence maximale. La forcer à justifier son absence de marque donnerait un autre calcul.

Construire un graphe avec une classe de sommets par position. Chaque choix de variable a deux états, sans marque de poids \(1\), ou marqué de poids \(z_v-1\). La constante n’a qu’un état sans marque de poids \(1\). Pour deux positions distinctes, autoriser une arête si les choix sont compatibles et si chaque position marquée \(i\) respecte les deux conditions suivantes face à l’autre position \(j\).

- Le choix de \(j\) ne force pas strictement celui de \(i\).
- Si les deux choix coïncident, alors \(i<j\).

Une constante ne gêne aucun choix. Les cliques prenant un sommet par position décrivent donc exactement les choix compatibles avec un sous-ensemble \(S\subseteq M\) de marques. La somme des produits de poids vaut \(R(z)\), y compris pour les répétitions d’une même variable. Le bit de marque est intégré au sommet, ce qui évite de relancer le calcul pour chacun des \(2^\rho\) sous-ensembles. En forme échelonnée réduite, une ligne utilise au plus son pivot et les \(n-\rho\) colonnes libres, d’où les \(D\) états au plus.

**Exemple.** Sous \(u\Rightarrow v\), le produit \(u(u+v)\) devient \(u+u=0\). Le choix \((u,u)\) permet la marque sur la première occurrence seulement. Le choix \((u,v)\) la permet sur \(u\) seulement. Chaque paire contribue \(z_u\), donc elles s’annulent. L’existence d’une clique sans tenir compte de sa contribution ne suffit pas.

## 5. Trois blocs et un test aléatoire

Énumérer les choix des \(t\) premières positions, en écartant les incompatibilités internes. Pour chaque choix fixé, filtrer les autres sommets par ses arêtes. Répartir les \(3p\) positions restantes en trois blocs de taille \(p\). Chaque bloc liste ses cliques internes avec leur poids produit \(w\). Deux entrées de blocs distincts sont liées quand toutes les arêtes croisées existent. Pour trois listes \(A,B,C\), former les matrices

\[
M_{AB}(a,b)=w(a)[a\text{ lié à }b],
\]

et de même pour \(M_{BC}\) et \(M_{CA}\). La trace de \(M_{AB}M_{BC}M_{CA}\) compte chaque triplet compatible une fois avec ses trois poids. Multiplier par le poids des positions fixées et sommer. Un seul produit matriciel suffit, suivi de la somme des produits entrée par entrée avec la transposée de la dernière matrice. Si \(p=0\), sommer directement les poids des choix fixés.

Chaque liste a au plus \(D^p\) entrées. Le remplissage demande au plus \(D^{2p}\) tests de coût polynomial par choix fixé, la multiplication au plus \(O(D^{\omega p})\) opérations de corps. C’est le principe de tripartition des contraintes binaires de [Williams 2005](https://doi.org/10.1016/j.tcs.2005.09.023), appliqué ici à une somme dans un corps. Le nombre d’entrées des matrices peut rester exponentiel en \(\rho\).

Pour \(\rho>0\), prendre \(q=2^s\) la plus petite puissance de deux au moins égale à \(4\rho\), puis tirer les \(z_v\) indépendamment et uniformément dans \(\mathbb F_q\). À cette taille, on peut trouver un polynôme irréductible de degré \(s\) en essayant les candidats et leurs diviseurs de degré au plus \(s/2\) en temps polynomial en \(L\). L’arithmétique du corps coûte un facteur polynomial. Une valeur non nulle certifie OUI. Si \(R\ne0\), la probabilité d’obtenir zéro est au plus \(\deg R/q\le1/4\) par [Schwartz 1980, lemme 1](https://pages.cs.wisc.edu/~cs787-1/Schwartz1980.pdf#page=2). Après \(h\) tirages indépendants, répondre NON seulement si tous échouent donne une erreur au plus \(4^{-h}\). Une instance impossible donne toujours zéro.

## 6. La clique multicolore résiste au changement de représentation

Dans un graphe aux \(k\) classes de couleurs non vides, créer un bit par sommet. Interdire par des clauses négatives toute paire d’une même couleur et toute paire de couleurs distinctes sans arête. Dans chaque couleur imposer une somme impaire des bits. Il faut alors exactement un sommet par couleur, et les sommets choisis forment une clique. Réciproquement chaque telle clique fournit une solution.

Avec l’origine nulle, les supports des \(k\) lignes sont disjoints et non vides, donc \(\rho=k\). Le polynôme réduit a précisément un monôme par clique multicolore. Un algorithme général en \(f(\rho)L^c\), avec \(c\) indépendant du rang, donnerait la même forme de borne pour cette recherche de clique. Cette réduction ne prouve aucune borne inférieure inconditionnelle. L’algorithme ci-dessus laisse le rang dans l’exposant et ne tranche pas P contre NP. La question ouverte pour cette transformation est de garder le coût de la contraction tout en remplaçant le tirage aléatoire par un test déterministe.

## 7. Contrôles finis

Exécuter [le programme](../../../experiences/clique_ponderee_implications_parites.py) avec `python3 -B experiences/clique_ponderee_implications_parites.py`. Il construit par intersections toutes les relations définissables par une 2-CNF sur deux ou trois bits et garde une présentation par relation. Une unité est réalisable avec deux binaires sur ces tailles. La relation vide est écartée. Pour chaque autre relation, il parcourt toutes les suites ordonnées d’équations de la longueur indiquée, constantes et répétitions comprises. Il compare le verdict brut aux coefficients obtenus par développement et par rang, puis les valeurs du polynôme à la somme pondérée.

| Variables | Équations | Bases non vides | Couples base et système | OUI | Évaluations dans \(\mathbb F_4\) |
|---:|---:|---:|---:|---:|---:|
| 2 | 3 | 15 | 7 680 | 1 863 | 55 296 |
| 3 | 2 | 165 | 42 240 | 25 719 | 84 480 |

Sur deux bits, tous les points de l’espace réduit sont testés. Sur trois bits, deux évaluations sont faites par système. Pour conserver les répétitions, le programme garde même les lignes dépendantes. Il ajoute 1 792 évaluations sur quatre variables avec zéro à six facteurs, dont trois blocs de deux positions. Enfin, sur les 4 096 graphes entre trois couleurs de deux sommets, les monômes coïncident avec les triangles multicolores, présents dans 2 397 graphes. Une évaluation supplémentaire par graphe porte le total à **145 664 comparaisons concordantes**. Ces essais utilisent la multiplication matricielle classique. Ils contrôlent les identités à de petites tailles et ne mesurent aucun gain asymptotique.

## Liaisons

- compare : [[1 - Fiches de fond/17-clauses-mixtes|Compter les interactions entre clauses après élimination des parités]] (compare les clauses binaires augmentées de parités à la combinaison inverse de)
- précise : [[1 - Fiches de fond/22-fusion-clauses-parites|Compter les solutions en réunissant deux sous-arbres de clauses]] (précise comment conserver les poids des choix lors de la fusion abordée dans)
- compare : [[1 - Fiches de fond/16-coupures-affines|Un système facile peut avoir un rang exponentiel sur toutes les coupures équilibrées]] (compare la taille des tables à la décision par rang de)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-16-clique-ponderee-implications-et-parites.md`](../../../fiches/2026-12-16-clique-ponderee-implications-et-parites.md)
