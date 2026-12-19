---
aliases:
  - "Famille 303 · Quand plusieurs copies d’un opérateur peuvent tenir dans une seule"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-303/README.md"
---

# Famille 303 · Quand plusieurs copies d’un opérateur peuvent tenir dans une seule

Statut — Appui de preuve local au critère de fermeture de CYC-0044
Relevé — 2026-11-28
Mots-clés — algèbre de Cuntz, infinitude pure, compression de mots, parité, cercle de lampes
Concepts — transfert, compression, decision, restriction
Repasse — 2026-12-02, GPT (repasse complète, lot 44)

## Questions et réponses

**Si un paquet de copies de chaque élément positif peut être doublé dans lui-même, peut-on aussi doubler une seule copie ?** Oui, si l’algèbre est exacte et si la taille du paquet est la même pour tous les éléments. Dans la preuve, un élément de carré nul fournit deux morceaux positifs orthogonaux équivalents, tous deux détectables sur la tranche de quotients considérée. [M1, p. 43, preuve du théorème 1.2].

**Le nombre de copies dans le critère de propre infinitude peut-il dépendre de l’élément ?** La prémisse fixe un même entier n pour tous les éléments positifs de la C*-algèbre exacte. Si les n copies de chacun sont proprement infinies, chaque élément l’est déjà.

**Quel vecteur suffit à tester la fermeture du cercle de transitions binaires ?** L’identité conserve le vecteur (1,−1) et l’échange le multiplie par −1. La fermeture équivaut à un produit total de signe positif.

## En mots simples

On sait faire tenir deux paquets dans la place d’un seul quand chaque paquet contient assez de copies identiques. Il reste à descendre à une copie. Le nombre de copies de départ doit convenir à tous les éléments à la fois. Dans chaque partie où l’élément reste visible, la preuve construit deux morceaux de même taille qui ne se recouvrent pas. En répétant ce passage, elle ramène le doublement à l’élément lui-même.

## Ce qui a débloqué

- **Familles** — décomposition, construction
- **Sphère de départ** — analyse
- **Sphère d’accueil** — analyse
- **Outil** — Produire à partir d’un élément de carré nul deux positifs équivalents et orthogonaux sur une même tranche de quotients. — ancrage : « Dans la preuve, un élément de carré nul fournit deux morceaux positifs orthogonaux équivalents, tous deux détectables sur la tranche de quotients considérée. »
- **Hypothèse qui rend l’outil applicable** — Il faut l’exactitude et un même nombre de copies pour tous les éléments positifs. — ancrage : « La prémisse fixe un même entier n pour tous les éléments positifs de la C*-algèbre exacte. »
- **Forme d’obstacle levé** — Il fallait redescendre du paquet à l’élément isolé. — ancrage : « Si les n copies de chacun sont proprement infinies, chaque élément l’est déjà. »
- **Ce que l’outil ne donne pas** — Le passage du paquet à une copie reste ouvert sans exactitude en général.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Peut-on reconnaître qu’un opérateur positif contient deux copies de lui-même en examinant d’abord un paquet de copies identiques ? La comparaison de Cuntz donne un sens précis à « contient ». On écrit $u\precsim v$ si, après passage à des matrices stabilisées, une suite $x_j^* v x_j$ converge vers $u$ en norme. Un élément positif $h$ est proprement infini si $h\oplus h\precsim h$. Le manuscrit inclut zéro dans cette définition. [M1, p. 1, §1.1]

Dans l’unique manuscrit de la famille, le théorème 1.2 suppose que $C$ est une $C^*$-algèbre complexe exacte et qu’il existe **un entier** $n\ge 1$ tel que, **pour tout** $h\in C_+$, la somme de $n$ copies $h^{\oplus n}$ soit proprement infinie. Alors chaque $h$ est lui-même proprement infini. Le choix de $n$ précède celui de $h$. L’article ne tranche pas cette implication pour une algèbre non exacte quelconque. L’entrée est ici une algèbre avec une propriété universelle. Le texte n’attribue ni longueur de codage ni coût de décision à cette donnée. [M1, p. 2, théorème 1.2]

Le théorème 1.1 montre ensuite comment traiter deux éléments simultanément. Si tous les positifs sont proprement infinis, alors, pour tous $a,b\in C_+$, tout $c\in C$ et tout $\varepsilon>0$, il existe $s,t\in C$ tels que $\|s^*as-a\|<\varepsilon$, $\|t^*bt-b\|<\varepsilon$ et $\|s^*ct\|<\varepsilon$. Ce passage à l’infinitude pure forte vaut même sans exactitude. Si l’algèbre $A$ est séparable et nucléaire, l’hypothèse du même $n$ donne l’absorption $A\cong A\otimes_{\min}\mathcal O_\infty$, même si $A$ est non unitaire ou non simple. Ici $\mathcal O_\infty$ est l’algèbre de Cuntz engendrée par une famille dénombrable d’isométries d’images orthogonales. [M1, p. 2, théorème 1.1 et §1.1 ; p. 3, corollaire 1.3] [Manuscrit du 25 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weak-pure-infiniteness-and-O-infinity-absorption-September-25-2026/paper.pdf)

## Un argument de la preuve réutilisable sur le cercle

**Fait du manuscrit.** Pour évaluer sur un vecteur un mot d’opérateurs, la preuve du lemme 7.3 conserve l’espace engendré par les vecteurs intermédiaires. Elle y inclut toutes les images des composantes du vecteur test par les mots en $T,T^*$ de longueur au plus le degré étudié, mot vide compris. Quand on applique un mot depuis la droite, le vecteur de chaque suffixe est déjà dans cet espace. La projection orthogonale intermédiaire le laisse donc intact. La preuve obtient ainsi les tests de norme par matrices finies. Ce petit argument de compression s’applique aussi à un mot donné dès qu’on a identifié un espace contenant les images de ses suffixes. [M1, p. 32, preuve du lemme 7.3]

**Fait du laboratoire.** Sur le cercle canonique de CYC-0044, le mot public fixe les transitions entre deux états binaires. Une transition conserve ou échange ces états. Les $2r$ bits publics sont utilisés chacun $d$ fois, avec $r\ge 2$ et $d\ge 1$ impair. Le cycle démontre qu’une affectation se prolonge tout autour du cercle exactement lorsque le mot a une parité paire. Il traite aussi le coût de la découverte des blocs dans les clauses. [Démonstration du cycle, §4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0044.md) · [Rapport CYC-0044](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0044.md)

**Inférence de transfert.** On peut vérifier la fermeture du cercle sur une droite. Appelons $I$ l’identité sur les deux états et $S$ la matrice qui les échange. Sur le vecteur $v=(1,-1)$, on a $Iv=v$ et $Sv=-v$. Chaque suffixe du produit de transitions envoie donc $v$ dans la droite qu’il engendre. L’argument du lemme 7.3 autorise la compression exacte à cette droite. Après un tour, le signe obtenu vaut $(-1)^{d\sum_i w_i}$, où $w_i$ parcourt les bits du mot. Le vecteur constant $(1,1)$ est, lui, fixé dans tous les cas. La trace du produit, qui compte les états de départ retrouvés en fin de tour, vaut donc $1+(-1)^{d\sum_i w_i}$. Elle vaut deux pour un mot pair et zéro pour un mot impair. Cette seconde dérivation utilise uniquement les transitions déjà reconnues. Pour une relation binaire qui autorise plusieurs successeurs, les deux matrices $I,S$ ne décrivent plus tous les cas.

## Contrôles et verdict

J’ai comparé sur les seize mots à quatre bits, pour $r=2$ et $d=1$ puis $d=3$, le parcours direct des deux états de départ et le test du signe. Pour chaque répétition, huit mots ferment le cercle et huit échouent, sans écart entre les deux calculs. Pour $0001$, le tour échange les deux états et le signe vaut $-1$. Le contrôle porte sur les transitions canoniques déjà extraites. Il ne chronomètre ni le décodage du fichier de clauses ni la reconnaissance des blocs.

Lecture ciblée du PDF de 52 pages et de son texte paginé, avec vérification visuelle des définitions p. 1, des deux théorèmes p. 2, du corollaire p. 3 et de l’argument sur les suffixes p. 32. En contre-lecture, le lemme de fusion du même article conserve un signal détecté par **au moins un** des deux éléments, alors que la fermeture du cercle exige une affectation commune à toutes les transitions [M1, p. 26, lemme 6.6, formule (6.13), vérifiée sur l’image]. L’index de formalisation fourni ne répertorie pas ce manuscrit. Aucune preuve Lean de M1 n’a été compilée pour cette fiche. La contre-lecture a été effectuée par le même lecteur.

**Verdict.** L’argument des suffixes explique pourquoi un seul signe suffit à décider la fermeture déjà démontrée dans CYC-0044. L’absorption de $\mathcal O_\infty$ n’intervient pas dans cette vérification et aucun gain de complexité supplémentaire n’est établi.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weak-pure-infiniteness-and-O-infinity-absorption-September-25-2026/paper.pdf) et les passages où il emploie ces travaux.

La [liste complète des 17 travaux](../../../laboratoire/02_LITERATURE/infinitude-pure-et-amplification-travaux-anterieurs.md) précise le rôle de chacun. Les travaux ci-dessous interviennent dans les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Bruce E. Blackadar et Joachim Cuntz, [*The structure of stable algebraically simple C∗-algebras*](<https://doi.org/10.2307/2374206>) | 1982 | [M1, réf. 3, p. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weak-pure-infiniteness-and-O-infinity-absorption-September-25-2026/paper.pdf#page=15). Construit une isométrie à projection de défaut non nulle à partir d’un élément d’échelle. | à verser |
| Kristin Courtney et David Sherman, [*The universal C∗-algebra of a contraction*](<https://arxiv.org/abs/1811.04043v3>) | 2020 | [M1, réf. 6, p. 31–32](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weak-pure-infiniteness-and-O-infinity-absorption-September-25-2026/paper.pdf#page=31). Donne le test de norme universel et la compression des mots en matrices finies. | à verser |
| Richard V. Kadison, [*Irreducible operator algebras*](<https://doi.org/10.1073/pnas.43.3.273>) | 1957 | [M1, réf. 9, p. 26](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weak-pure-infiniteness-and-O-infinity-absorption-September-25-2026/paper.pdf#page=26). Prescrit des valeurs réelles sur un système fini de vecteurs orthogonaux dans une représentation irréductible. | à verser |
| Eberhard Kirchberg, [*Central sequences in C∗-algebras and strongly purely infinite algebras*](<https://abelsymposium.no/symp2004/preprints/kirchberg.pdf>) | 2006 | [M1, réf. 10, p. 29](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weak-pure-infiniteness-and-O-infinity-absorption-September-25-2026/paper.pdf#page=29). Fait passer de l’infinitude pure forte au plongement unitaire dans les suites centrales. | à verser |
| Eberhard Kirchberg et Mikael Rørdam, [*Infinite non-simple C∗-algebras: absorbing the Cuntz algebra O∞*](<https://web.math.ku.dk/~rordam/manus/pi23.pdf>) | 2002 | [M1, réf. 12, p. 2–3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weak-pure-infiniteness-and-O-infinity-absorption-September-25-2026/paper.pdf#page=2). Relie l’absorption du facteur infini à l’infinitude pure forte dans le cas séparable nucléaire du corollaire. | à verser |
| Gilles Pisier, [*Exact operator spaces*](<https://www.numdam.org/item/AST_1995__232__159_0/>) | 1995 | [M1, réf. 18, p. 21–23](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weak-pure-infiniteness-and-O-infinity-absorption-September-25-2026/paper.pdf#page=21). Développe le test de non-exactitude par compressions finies et la coupure sur un élément fixé. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-303/README.md`](../../../fiches/openai-math-303/README.md)
