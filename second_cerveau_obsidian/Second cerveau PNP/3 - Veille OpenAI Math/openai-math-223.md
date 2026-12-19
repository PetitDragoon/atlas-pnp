---
aliases:
  - "Famille 223 · Comment les interfaces des amas aléatoires changent d’échelle"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-223/README.md"
---

# Famille 223 · Comment les interfaces des amas aléatoires changent d’échelle

Statut — Appui local au comptage du cycle 37 et à la vérification des fermetures du cycle 44.  
Relevé — 2026-11-28  
Mots-clés — amas de Fortuin–Kasteleyn, courbes SLE, boucles emboîtées, mesure d’occupation, poids de bord  
Concepts — modele, asymptotique, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 36)

## Questions et réponses

**Comment mesurer la place qu’occupe une courbe entre deux amas quand le quadrillage sur lequel on la suit devient de plus en plus fin ?** Dans le carré, M5 attribue à chaque traversée complète d’arête une masse qui dépend du pas de la grille et du poids des amas. Pour un poids fixé entre un inclus et quatre exclu, le comptage normalisé converge avec la courbe vers sa mesure d’occupation. La constante de normalisation existe sans que sa valeur numérique soit déterminée.

**L’interface critique sur le réseau carré a-t-elle toujours le paramètre 6 ?** Le paramètre dépend du poids q. Pour 1 ≤ q ≤ 4 il vaut 4π/arccos(−√q/2), et il vaut 6 à q = 1.

**Pourquoi faut-il repondérer les mots visibles du cycle 37 ?** Deux mots peuvent avoir des nombres différents de prolongements. Le comptage doit conserver ces multiplicités, comme le poids relatif des deux appariements change à la fermeture des arcs.

## En mots simples

Deux tracés peuvent se ressembler et pourtant demander des nombres de pas très différents. Il faut savoir quelle part du décompte revient à chaque région traversée. On attribue à chaque passage complet un poids qui diminue à mesure que le quadrillage s’affine. Le total recueilli dans chaque région décrit alors la place occupée par la même courbe à la limite.

## Ce qui a débloqué

- **Familles** — géométrisation, compacité et limite
- **Sphère de départ** — probabilités
- **Transformation** — Remplacer le nombre brut de traversées du réseau par une mesure qui converge avec la courbe.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Compter les traversées complètes avec une masse dépendant de la maille. — ancrage : « Dans le carré, M5 attribue à chaque traversée complète d’arête une masse qui dépend du pas de la grille et du poids des amas. »
- **Hypothèse qui rend l’outil applicable** — Le comptage concerne le carré unité et un poids fixé supérieur ou égal à un et strictement inférieur à quatre. — ancrage : « Dans le carré unité entre $(0,0)$ et $(1,1)$, pour chaque $1\le q<4$ fixé, il existe une constante déterministe $c(q)>0$ finie. »
- **Forme d’obstacle levé** — Connaître le tracé limite ne suffisait pas à déterminer la quantité de passages dans une région. — ancrage : « Deux tracés peuvent se ressembler et pourtant demander des nombres de pas très différents. »
- **Ce que l’outil ne donne pas** — La valeur du facteur de normalisation des passages reste indéterminée.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## La famille et ses six résultats

Sur un quadrillage, on tire un ensemble d’arêtes ouvertes. Dans le modèle de Fortuin–Kasteleyn (FK), chaque composante connexe apporte au poids de la configuration un facteur $q$. Si l’on relie entre eux les sommets d’un arc du bord et qu’on laisse libre l’arc complémentaire, une interface parcourt le domaine d’une extrémité à l’autre. Les manuscrits demandent quelle courbe aléatoire apparaît lorsqu’on raffine le quadrillage. SLE désigne ici la loi continue d’une courbe orientée entre deux points du bord, CLE celle d’un ensemble de boucles. Le paramètre de taille est la maille $\delta$ qui tend vers zéro, ou $1/n$ dans le carré de M5. Les résultats ci-dessous sont ceux qu’énoncent les manuscrits de la révision `3344da59991ed94f9ba711217b29c1d760badfa6`.

1. **M1 · L’interface critique et les boucles.** Pour chaque $1\le q<4$ fixé, dans tout domaine de Jordan borné à deux marques distinctes dont les bords marqués sont approchés uniformément selon (1.3), l’interface de Dobrushin converge en loi vers la SLE chordale de paramètre $\kappa(q)=4\pi/\arccos(-\sqrt q/2)$. La distance sur les courbes conserve l’ordre de parcours. Sous la loi libre en volume infini, l’ensemble des boucles à tous les niveaux d’emboîtement converge en loi vers la CLE du plan entier, avec leurs multiplicités. Ces deux assertions valent le long de toute suite de mailles. [M1, p. 5–6, théorème 1.1] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Square-lattice-FK-interfaces-and-nested-loops-for-1-leq-q-lt-4-September-23-2026/paper.pdf)
2. **M2 · Le régime inférieur à un.** Pour chaque $0<q<1$ fixé, au paramètre autodual $p=\sqrt q/(1+\sqrt q)$, toute suite admissible de polygones simples du réseau dont les bords paramétrés convergent uniformément vers le bord **lisse** d’un domaine de Jordan borné, avec convergence des deux marques, donne une interface convergeant en loi vers la SLE chordale de même formule, avec $6<\kappa<8$. Le théorème concerne la courbe orientée entière. Il part de la loi finie au point autodual, sans identification préalable du point critique en volume infini. [M2, p. 4–5, §1.1 et théorème 1.1] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Self-dual-random-cluster-interfaces-below-one-September-23-2026/paper.pdf)
3. **M3 · Un faible désordre fixé.** Pour FK–Ising ($q=2$), les couplages valent $1+\varepsilon\xi_e$, avec des signes indépendants et équiprobables. Il existe $\varepsilon_0>0$ indépendant du domaine tel que, pour chaque $0<\varepsilon<\varepsilon_0$ fixé et chaque approximation déterministe pleine satisfaisant (1.2) d’un domaine de Jordan borné marqué, à la température critique la loi de la courbe **conditionnelle à l’environnement** converge vers la loi SLE$_{16/3}$, en probabilité sur l’environnement. La force du désordre reste fixe pendant le raffinement. [M3, p. 2–3, équations (1.1)–(1.3) et théorème 1.1] [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quenched-SLE-Universality-for-Weakly-Disordered-FK-Ising-Interfaces-October-5-2026/quenched-fk-ising.pdf)
4. **M4 · Un écart thermique à l’échelle de la maille.** Pour FK–Ising, fixons une masse réelle $m\ne0$ et un domaine simplement connexe borné à deux bouts premiers distincts. Les approximations isoradiales convergent au sens marqué de Carathéodory, leurs demi-angles restent uniformément éloignés de $0$ et de $\pi/2$, et leur paramètre elliptique vérifie $r_\delta/\delta\to |m|/2$. Après transport normalisé au disque, la loi des courbes converge le long de toute la suite vers la SLE thermique massive. Pour $m>0$, la caractérisation du manuscrit est unique. Pour $m<0$, on renverse la courbe de masse $|m|$ à marques inversées en échangeant les bords primal et dual. [M4, p. 3–5, §2.1 et théorème 2.1] [Manuscrit M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Thermal-FK-Ising-interfaces-and-massive-SLE-October-5-2026/paper.pdf)
5. **M5 · Combien de pas faut-il pour parcourir la courbe ?** Dans le carré unité entre $(0,0)$ et $(1,1)$, pour chaque $1\le q<4$ fixé, il existe une constante déterministe $c(q)>0$ finie. Avec $d=1+\kappa(q)/8$, attribuer une masse $c(q)n^{-d}$ à chaque traversée complète d’une arête médiale donne, conjointement avec la courbe, la mesure de contenu de Minkowski de cette même SLE à la limite en loi. Ce contenu mesure la place prise par la courbe à petite échelle. Pour $N_n$ traversées, la masse totale $c(q)n^{-d}N_n$ converge elle aussi en loi, bord compris. La valeur numérique de $c(q)$ reste indéterminée dans cet énoncé. [M5, p. 1–2, équations (1.1)–(1.4) et théorème 1.1] [Manuscrit M5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Natural-Occupation-Measures-for-Critical-Square-Lattice-FK-Interfaces-October-5-2026/natural-occupation-measures-critical-square-lattice-fk-interfaces.pdf)
6. **M6 · Le cas terminal $q=4$.** Sous les hypothèses de bord marqué de M1, le théorème donne la SLE pour l’interface et la CLE emboîtée pour les boucles en volume infini pour chaque $1\le q\le4$ fixé. À $q=4$, les deux paramètres valent $4$. Le manuscrit traite ce cas à l’aide d’un résultat sur le champ de hauteur dans le plan entier et d’arguments supplémentaires dans le domaine exploré. Il précise qu’il ne revendique aucune uniformité en $q$. L’extension porte sur la courbe et les boucles. L’énoncé de M5 sur le nombre de pas garde la borne stricte $q<4$. [M6, p. 5, théorème 1.1 et paragraphe suivant] [Manuscrit M6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Conformal-Limits-of-Critical-Square-Lattice-Random-Cluster-Interfaces-October-5-2026/paper.pdf)

## Cycle 37 · Repondérer les mots visibles par leurs prolongements

**Fait du manuscrit.** Avec quatre marques de bord, deux appariements sont possibles. Si l’appariement primal a une probabilité $p$ avant fermeture, fermer séparément les deux arcs primaux ajoute une boucle à l’autre appariement par rapport au premier. Son poids est donc multiplié par $\sqrt2$ relativement au premier. La probabilité de traversée primale devient $p/[p+\sqrt2(1-p)]$. L’identité est finie, pour des rapports de poids d’arêtes positifs quelconques. Elle reste valable après une exploration qui révèle seulement les états rencontrés. [M3, p. 22, lemme 5.1 et preuve]

**Fait du laboratoire.** Sur le cercle de six lampes du cycle 37, chaque fenêtre de trois lampes consécutives doit contenir les deux valeurs. Les trois positions impaires servent de ports. Les mots de ports 000 et 111 ont un prolongement chacun, les six autres en ont trois chacun. [Audit du cycle 37, paragraphe Logique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0037-audit.md)

**Transfert et calcul.** La fermeture change le poids de chaque état de bord. Pour le cercle, ce poids est son nombre de prolongements. Sous la loi uniforme sur les huit mots de ports, la classe des deux mots constants a une masse $p=2/8$. Sous la loi uniforme sur les solutions complètes, appliquer le même calcul avec les facteurs locaux $1$ et $3$ donne $p/[p+3(1-p)]=1/10$. J’ai énuméré les $2^6=64$ mots et contrôlé les six fenêtres cycliques de chacun. On obtient $2\times1+6\times3=20$ solutions. Exiger en plus la clause positive sur les trois ports élimine l’unique prolongement de 000 et laisse **19 solutions**. Le changement de mesure explique exactement la correction de multiplicité. Les facteurs proviennent de l’énumération du cercle. Le lemme de M3 ne les fournit pas pour un câblage arbitraire. [Bilan et domaine du comptage](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

## Cycle 44 · Vérifier les égalités et les oppositions à la fermeture

**Fait du manuscrit.** Une fois des états d’arêtes fixés, M2 contracte les arêtes ouvertes et supprime les fermées. Les connexions imposées sont conservées dans une partition des sommets. Une arête restante de rapport de poids $v$ s’ouvre avec probabilité $v/(1+v)$ si ses extrémités sont déjà connectées, et $v/(q+v)$ sinon, conditionnellement à toutes les autres arêtes. [M2, p. 10, lemme 2.1]

**Fait du laboratoire.** Après fixation des ports, la branche affine du cycle 44 impose des égalités ou des oppositions entre bits. Une forêt propage les valeurs. Chaque liaison supplémentaire doit être compatible avec les valeurs déjà imposées le long du chemin entre ses extrémités. [Bilan du cycle 44](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0044.md)

**Transfert et contre-épreuve.** On peut réutiliser la contraction comme vérificateur fini en représentant chaque état $u$ par deux sommets $(u,0)$ et $(u,1)$. Pour $u\mathbin{\oplus}v=s$, identifier $(u,b)$ avec $(v,b\mathbin{\oplus}s)$ pour les deux bits $b$. Un chemin cumule les signes par XOR. Une boucle de signe impair identifie les deux valeurs de son point de départ, donc certifie le refus. Réciproquement, si aucune telle identification n’a lieu, une valeur par composante du graphe initial se propage sans ambiguïté. Cette construction signée est la traduction proposée ici. M2 fournit le passage au quotient par identifications.

Sur le petit cercle `cercle(2,1)` (20 clauses, quatre ports, six états internes), j’ai comparé les classes de connexité de cette construction, la satisfaction directe des clauses par énumération des états internes et la décision compilée du laboratoire, pour chacun des 16 mots. Les trois calculs donnent **huit OUI et huit NON**. Pour 0001, les douze sommets représentant les six états se retrouvent dans une seule classe, qui contient les deux valeurs de chaque état. Ce contrôle s’applique aux contraintes binaires signées pour un mot fixé. Une disjonction générale sur trois états exige une autre représentation. Aucun coût de compilation amélioré n’a été établi. [Générateur du cercle](../../../laboratoire/07_EXPERIMENTS/CYC-0044/instances44.py) · [Assembleur du laboratoire](../../../laboratoire/07_EXPERIMENTS/CYC-0044/assemblage.py)

## Verdict et portée des contrôles

**Deux appuis locaux.** La repondération de M3 explique le comptage par prolongements du cycle 37. La contraction de M2, traduite sur les deux valeurs possibles de chaque état, donne un contrôle de la cohérence du cycle 44. Les limites SLE et CLE portent sur des lois de courbes à maille décroissante. Les deux contrôles finis laissent ouverte la complexité de SAT en général.

Lecture ciblée des six textes paginés aux sections et énoncés cités. Comparaison visuelle à 200 ppp des pages PDF M1 p. 5, M2 p. 5 et 10, M3 p. 3 et 22, M4 p. 4 et 5, M5 p. 2 et M6 p. 5. La contre-lecture a porté sur les bornes en $q$, le sens de la convergence sur l’environnement, les deux signes de la masse, l’exposant négatif du comptage et le facteur attribué à l’appariement sans traversée. L’index Lean fourni ne comporte aucune entrée identifiée pour ces six manuscrits. Les seuls résultats reproduits ici sont les calculs finis décrits ci-dessus. La lecture et sa contre-passe ont été effectuées par le même lecteur, sans audit indépendant des preuves de convergence.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1, p. 106–110](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Square-lattice-FK-interfaces-and-nested-loops-for-1-leq-q-lt-4-September-23-2026/paper.pdf#page=106), [M2, p. 205–207](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Self-dual-random-cluster-interfaces-below-one-September-23-2026/paper.pdf#page=205), [M3, p. 48–49](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quenched-SLE-Universality-for-Weakly-Disordered-FK-Ising-Interfaces-October-5-2026/quenched-fk-ising.pdf#page=48), [M4, p. 50](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Thermal-FK-Ising-interfaces-and-massive-SLE-October-5-2026/paper.pdf#page=50), [M5, p. 58–59](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Natural-Occupation-Measures-for-Critical-Square-Lattice-FK-Interfaces-October-5-2026/natural-occupation-measures-critical-square-lattice-fk-interfaces.pdf#page=58), [M6, p. 125–127](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Conformal-Limits-of-Critical-Square-Lattice-Random-Cluster-Interfaces-October-5-2026/paper.pdf#page=125), à la révision `3344da59`, et les passages qui emploient ces travaux. Les pages indiquées dans le tableau sont celles des emplois.

[Liste complète des 81 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/openai-math-223-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Hugo Duminil-Copin, Ioan Manolescu et Vincent Tassion, [*Planar random-cluster model: fractal properties of the critical phase*](<https://arxiv.org/abs/2007.14707v2>) | 2021 | M1, p. 10, réf. [17]. La minoration dans les quadrilatères est uniforme en la partition du bord pour les poids strictement inférieurs à quatre. M2, p. 71, réf. [13]. La sélection d’une échelle d’anneau et la séparation à l’intérieur du domaine sont adaptées au régime inférieur à un. | à verser |
| Hugo Duminil-Copin, Karol Kajetan Kozlowski, Dmitry Krachun, Ioan Manolescu et Tatiana Tikhonovskaia, [*On the six-vertex model’s free energy*](<https://arxiv.org/abs/2012.11675v2>) | 2022 | M2, p. 127, réf. [14]. La formule périodique rigoureuse donne l’énergie libre des six sommets aux poids considérés. | à verser |
| OpenAI, [*Quenched SLE3 Universality for the Weak Random-Bond Ising Model*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quenched-SLE3-Universality-for-the-Weak-Random-Bond-Ising-Model-October-5-2026/quenched-sle3-weak-random-bond-ising.pdf>) | 2026 | M3, p. 6, réf. [18]. Les barrières locales en désordre binaire contrôlent l’influence de l’environnement. | [[3 - Veille OpenAI Math/openai-math-218\|Fiche 218]] |
| S. C. Park, [*Convergence of fermionic observables in the massive planar FK-Ising model*](<https://arxiv.org/abs/2103.04649v3>) | 2022 | M4, p. 8, réf. [6]. Les estimations sur l’observable massive à deux points contrôlent la limite hors criticité. | à verser |
| OpenAI, [*The Gaussian free field limit of the balanced six-vertex model with variance multiplier 1/arcsin(c/2)*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026/The-Gaussian-free-field-limit-of-the-balanced-six-vertex-model-with-variance-multiplier-1-over-arcsin-c-over-2-September-23-2026.pdf>) | 2026 | M5, p. 36, réf. [Ope26b]. La covariance à extrémités séparées du champ de hauteur fixe la normalisation dans le régime couvert. | [[3 - Veille OpenAI Math/openai-math-225\|Fiche 225]] |
| Gregory F. Lawler et Mohammad A. Rezaei, *Minkowski content and natural parameterization for the Schramm–Loewner evolution* | 2015 | M5, p. 56, réf. [LR15]. L’identité des moments du contenu géométrique identifie la mesure intérieure de la courbe. | à verser |
| Juhan Aru, Avelio Sepúlveda et Wendelin Werner, [*On bounded-type thin local sets of the two-dimensional Gaussian free field*](<https://arxiv.org/abs/1603.03362v3>) | 2019 | M6, p. 120, réf. [2]. L’ensemble local à deux valeurs identifie les boucles et les signes de ses trous au paramètre terminal. | à verser |
| OpenAI, [*Square-lattice FK interfaces and nested loops for 1 ≤ q < 4*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Square-lattice-FK-interfaces-and-nested-loops-for-1-leq-q-lt-4-September-23-2026/paper.pdf>) | 2026 | M2, p. 9, réf. [29]. Le calcul de la loi marginale vérifie la convention de câblage de la construction finie. M5, p. 29, réf. [Ope26a]. La description en bande et la convergence de la trace proviennent du compagnon critique. | [[3 - Veille OpenAI Math/openai-math-223\|Fiche 223]] |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-223/README.md`](../../../fiches/openai-math-223/README.md)
