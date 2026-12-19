---
aliases:
  - "Famille 370 · Quand deux équations de Lane–Emden excluent toute solution positive"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-370/README.md"
---

# Famille 370 · Quand deux équations de Lane–Emden excluent toute solution positive

Statut — Appui local à la formule d’appariement de CYC-0048. Le solde des classes de circuits encore inconnues reste ouvert.  
Relevé — 2026-11-28  
Mots-clés — Hénon–Lane–Emden, hyperbole critique, recouvrement d’intervalles, appariement par rang  
Concepts — borne, comptage, transfert, asymptotique
Repasse — 2026-12-03, GPT (repasse complète, lot 51)

## Questions et réponses

**Quand deux fonctions positives, dont chacune impose la courbure de l’autre, ne peuvent-elles exister sur tout l’espace ?** Sous l’inégalité stricte de l’énoncé, la dilatation conserverait les équations mais ferait croître une énergie positive au-delà d’une borne uniforme. La continuité à l’origine et la régularité hors de l’origine font partie des hypothèses.

**Quelle inégalité exclut un couple de solutions positives entières du système de Hénon–Lane–Emden étudié ?** Pour les exposants et poids de l’énoncé, il suffit que (n+A)/(p+1) + (n+B)/(q+1) soit strictement supérieur à n−2, avec continuité à l’origine et régularité de classe C² hors de l’origine.

**Pourquoi l’appariement trié atteint-il le coût huit sur le type 111 ?** Au premier seuil, la différence des effectifs est 24−32 et au deuxième elle est nulle. Tous les autres seuils sont vides. Les intervalles terminaux triés réalisent simultanément le recouvrement maximal à chaque seuil.

## En mots simples

Deux quantités positives varient dans tout l’espace, chacune suivant une règle qui dépend de l’autre et de la distance au centre. Si une telle paire existe, on peut changer l’échelle des distances pour en obtenir une autre qui respecte les mêmes règles. Dans le régime étudié, son énergie dans une boule fixe finirait par dépasser toute valeur donnée. Or la preuve impose le même plafond à toutes les paires de ce régime.

## Ce qui a débloqué

- **Familles** — transformation, contradiction
- **Sphère de départ** — équations et dynamique
- **Transformation** — Changer l’échelle d’une solution pour comparer son énergie sur une boule fixe à une borne indépendante de la solution.
- **Sphère d’accueil** — analyse
- **Outil** — Appliquer aux solutions une dilatation qui conserve le système. — ancrage : « Or une dilatation centrée à l’origine conserve les équations. »
- **Hypothèse qui rend l’outil applicable** — La stricte inégalité entre les paramètres rend positive la puissance de dilatation de l’énergie. — ancrage : « Sous l’inégalité stricte, l’énergie de la solution dilatée sur cette boule croîtrait sans borne, puisque l’énergie initiale y est strictement positive. »
- **Forme d’obstacle levé** — Établir une borne d’énergie sur la boule unité qui reste la même lorsqu’on change de solution à paramètres fixés. — ancrage : « Dans le domaine restant, elle borne l’énergie sur la boule unité par une constante commune à toutes les solutions de mêmes paramètres. »
- **Ce que l’outil ne donne pas** — Le calcul transporté donne le coût à histogrammes fixés. Il ne détermine pas leur distribution sur les classes restantes.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Deux fonctions positives $u,v$ sont couplées sur l’espace entier. La courbure de chacune, mesurée par l’opposé de son laplacien, est imposée par la valeur de l’autre et par la distance à l’origine. Pour tout entier $n\ge2$, tous réels $p,q>0$ et tous poids $A,B\in\mathbb R$, le système

$$
-\Delta u=|x|^A v^p,\qquad -\Delta v=|x|^B u^q\qquad(x\ne0)
$$

ne possède aucun couple de solutions dès que

$$
\frac{n+A}{p+1}+\frac{n+B}{q+1}>n-2.
$$

Les fonctions considérées sont strictement positives et continues sur tout $\mathbb R^n$, origine comprise, et deux fois continûment différentiables hors de l’origine. Le résultat vaut même sans symétrie radiale ni condition de croissance à l’infini. Ici $n$ désigne une dimension spatiale. L’énoncé porte sur des fonctions réelles et ne comporte aucune taille d’entrée binaire. Avec $A=B=0$, on retrouve le cas classique de Lane–Emden. [M1, p. 1, équation (1.1) et p. 2, théorème 1.1 et corollaire 1.2]. [OpenAI, manuscrit du 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Subcritical-Henon-Lane-Emden-Conjecture-September-24-2026/paper.pdf)

La preuve exclut d’abord $n=2$, les cas où l’un des poids vaut au plus $-2$, puis $pq\le1$. Dans le domaine restant, elle borne l’énergie sur la boule unité par une constante commune à toutes les solutions de mêmes paramètres. Or une dilatation centrée à l’origine conserve les équations. Sous l’inégalité stricte, l’énergie de la solution dilatée sur cette boule croîtrait sans borne, puisque l’énergie initiale y est strictement positive. Pour $n\ge3$ et $A,B>-2$, le manuscrit joint à sa preuve de non-existence un théorème antérieur de Bidaut-Véron et Giacomini. Quand la somme est **inférieure ou égale** à $n-2$, il existe alors un couple que l’on peut choisir radial. C’est dans ce domaine qu’on obtient une classification dans les deux sens. [M1, p. 3, lemme 2.1, p. 5, lemme 2.3, p. 17, proposition 6.1, et p. 18–19, corollaire 6.2 et preuve].

## Un calcul de la preuve qui se transporte

**Dans le manuscrit.** Pour deux intervalles bornés $I,J$ d’une droite, la densité des différences $s-s'=h$ de points pris avec la mesure de longueur sur $I\times J$ vaut la longueur de $I\cap(J+h)$. Elle ne dépasse jamais la longueur du plus petit intervalle et atteint ce maximum quand il est contenu dans le plus grand. Le manuscrit se sert de la variation du recouvrement avec la distance des centres pour fixer le signe d’un terme d’intégrale. [M1, p. 12, preuve du lemme 4.1 après (4.2)].

**Dans le laboratoire.** CYC-0048 compare deux listes de 128 degrés, correspondant aux corrections de parité paire et impaire d’une même classe de circuits. Un degré entre 0 et 8 compte les basculements vers la couche de coût visée, avec un zéro sur les positions écartées. Il faut apparier toutes les positions des deux listes en minimisant la somme des écarts absolus de degré. Pour chaque seuil entier $t$ de 1 à 8, les effectifs de degré au moins $t$ sont $p_t$ et $q_t$. [Preuve locale, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0048.md)

**Transfert.** Représentons chaque rang trié par une case de longueur un. Au seuil $t$, les deux ensembles de cases au-dessus du seuil forment des intervalles terminaux qui finissent tous deux au rang 128. Leur recouvrement a donc longueur $\min(p_t,q_t)$, y compris si l’un est vide. Tout appariement a au plus autant de paires au-dessus du seuil des deux côtés. Le tri par rang atteint ce maximum **aux huit seuils à la fois**. Une paire de degrés $j,k$ contribue un à chaque seuil séparant $j$ et $k$, soit $|j-k|$ au total. Le calcul de recouvrement redonne ainsi le prix minimal du cycle,

$$
W=\sum_{t=1}^8\bigl(p_t+q_t-2\min(p_t,q_t)\bigr)=\sum_{t=1}^8|p_t-q_t|.
$$

Sur le type $h=111$ du relevé local, les deux premiers seuils ont pour effectifs $(24,32)$ et $(8,8)$, puis les six autres sont vides. Les recouvrements maximaux valent 24 et 8. Il en résulte un prix libre $W=8$ et un solde signé $-8$. Le relevé donne **40** quand seules les translations par un octet de poids impair sont autorisées. Cette contrainte sur les partenaires retire la liberté de trier les deux côtés. [Histogrammes et prix enregistrés](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0048-ecarts.txt)

**Verdict.** Le recouvrement des intervalles justifie une étape déjà acquise de CYC-0048, le calcul exact du meilleur appariement à histogrammes donnés. La distribution de ces histogrammes dans les classes restantes est précisément la donnée qui manque pour borner le solde global. [Bilan du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048.md)

## Contrôles et portée

Lecture ciblée du texte paginé de l’unique manuscrit, avec contrôle sur les images des pages PDF 2, 12 et 18. La contre-lecture a porté sur les conditions à l’origine, les poids, l’égalité au seuil critique et l’hypothèse de libre appariement. Dans l’exemple pondéré de la page 2, pour $n=5$, $p=q=4$, $A=B=3$, la somme vaut $16/5>3$. En retirant les poids, elle devient $2<3$. Côté circuits, le recalcul à partir des six lignes d’histogrammes couvrant les 64 types publiés retrouve dans chaque cas le solde et le prix libre enregistrés. Ce contrôle reprend les histogrammes fournis et laisse leur production par énumération hors du rejeu.

L’index officiel fourni signale la déclaration Lean `OAI.HenonLaneEmden.main_nonexistence` dans `OAI/Analysis/HenonEmden/Main.lean`. Cette entrée concerne la non-existence. La lecture du catalogue ne vérifie ni un journal de compilation externe ni la compilation locale. Les contrôles de la présente fiche ont été effectués par un seul lecteur, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1, les renvois sur l’identité intégrale et la dilatation (§§ 2–3), et la preuve de l’existence radiale au corollaire 6.2. [Manuscrit et références](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Subcritical-Henon-Lane-Emden-Conjecture-September-24-2026/paper.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Marie-Françoise Bidaut-Véron et Hector Giacomini, *A new dynamical approach of Emden–Fowler equations and systems* | 2010 | M1 [1] · Le th. 1.4(i) fournit l’existence radiale lorsque la somme pondérée est inférieure ou égale à la dimension moins deux, sous les hypothèses du cor. 6.2. | à verser |
| Quoc Hung Phan, *Liouville-type theorems and bounds of solutions for Hardy-Hénon elliptic systems* | 2012 | M1 [13] · La prop. B précise l’existence radiale dans la classe de solutions du cor. 6.2. L’identité pondérée est un antécédent de celle du § 3. | à verser |
| Hang Li, *A Liouville theorem for the Hénon–Lane–Emden system in four and five dimensions* | 2022 | M1 [8] · Le § 2 fournit l’argument de dilatation qui transforme une borne locale uniforme d’énergie en non-existence. | à verser |
| Enzo Mitidieri, *A Rellich type identity and applications* | 1993 | M1 [11] · Antécédent de l’identité intégrale de type Rellich du § 3, réécrite avec noyau et poids. | à verser |
| Philippe Souplet, *The proof of the Lane–Emden conjecture in four space dimensions* | 2009 | M1 [16] · Le § 3 rattache le bilan intégral pour le système à l’identité de Rellich utilisée en dimension quatre. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-370/README.md`](../../../fiches/openai-math-370/README.md)
