---
aliases:
  - "Famille 168 · Quand l’ordre de Bruhat détermine le polynôme de Kazhdan–Lusztig"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-168/README.md"
---

# Famille 168 · Quand l’ordre de Bruhat détermine le polynôme de Kazhdan–Lusztig

Statut — Prépublication mathématique. Appui local au contrôle des comptes de frontière dans CYC-0002 et CYC-0003.
Relevé — 2026-11-28
Mots-clés — ordre de Bruhat, groupes de Coxeter, polynômes de Kazhdan–Lusztig, positivité, tables de frontière
Concepts — comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 31)

## Questions et réponses

**Si l’on efface les étiquettes des arêtes et que l’on garde seulement l’ordre entre les éléments d’un intervalle, peut-on encore retrouver le polynôme associé ?** Les relations de couverture permettent de reconstruire les arêtes orientées. Une comparaison dans les deux sens montre ensuite que deux intervalles de même ordre ont le même polynôme à paramètres égaux.

**Quelle donnée détermine le polynôme de Kazhdan–Lusztig à paramètres égaux selon le manuscrit ?** Un isomorphisme d’intervalles de Bruhat préservant et reflétant l’ordre conserve le polynôme, y compris entre deux systèmes de Coxeter différents.

**Quand l’égalité du total final certifie-t-elle qu’aucune clé d’une table de frontière n’a été sous-comptée ?** Si les seules erreurs sont des déficits et si chaque clé a un poids extérieur strictement positif, la somme pondérée des déficits s’annule uniquement lorsqu’ils sont tous nuls.

## En mots simples

Deux listes d’éléments peuvent avoir le même ordre tout en portant des étiquettes différentes. On commence par relier les éléments qui se suivent sans intermédiaire. De petites configurations de ces liens permettent de retrouver les autres flèches. On peut alors comparer les contributions des flèches dans les deux listes. En faisant la comparaison dans les deux sens, on obtient le même polynôme.

## Ce que montre le manuscrit

Deux intervalles peuvent avoir exactement le même ordre même si l’on a effacé les noms des réflexions qui ont servi à les construire. Le polynôme attaché à chaque intervalle par Kazhdan et Lusztig change-t-il alors ? Dans l’unique manuscrit de la famille, OpenAI donne une preuve que l’ordre suffit. Pour deux systèmes de Coxeter quelconques et toute bijection entre leurs intervalles de Bruhat qui préserve et reflète l’ordre, les deux polynômes **à paramètres égaux** sont identiques. L’intervalle est fini même si le groupe est infini. Son rang est la différence de longueur des extrémités, et le degré du polynôme est strictement inférieur à la moitié de ce rang lorsque les extrémités sont distinctes. Au rang zéro, le polynôme vaut 1. Le résultat se restreint à chaque sous-intervalle et détermine aussi ses polynômes $R$. C’est un théorème d’invariance, sans borne de temps en fonction de la taille d’une présentation de l’intervalle. [M1, p. 2, théorème 1.1 et p. 29, corollaire 6.1] [Manuscrit du 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf).

La preuve commence par les relations de couverture, celles entre deux éléments sans intermédiaire. Six sommets distincts répartis sur quatre couches de tailles 1, 2, 2 et 1 permettent d’ajouter une flèche du premier au dernier dès que les huit flèches entre couches consécutives sont connues. Répéter cette règle reconstruit toutes les arêtes de réflexion orientées. Leurs étiquettes restent inconnues. Pour comparer les polynômes, l’auteur emprunte un ordre de réflexions au second système et compare les contributions de chaque arête dans le premier. Une décomposition en modèles de rang deux donne des majorations locales. La réciprocité, appliquée dans les deux sens, et la borne stricte sur le degré donnent l’égalité des polynômes. [M1, p. 4, §1.2, p. 12–13, théorème 3.4, et p. 28, §6.2.]

Un dernier argument explique comment l’égalité finale force l’exactitude à **chaque étape**. Pour un réel $0<q<1$, chaque écart entre la majoration d’une étape et sa valeur effective est un vecteur de coordonnées positives ou nulles. L’écart final est la somme de ces écarts après propagation. Les matrices successives ont des entrées positives ou nulles et gardent un 1 sur la diagonale. Une perte strictement positive survit donc jusqu’au bout sur sa propre coordonnée. L’égalité finale, coordonnée par coordonnée, impose la nullité de chaque perte. [M1, p. 28–29, équations (6.6)–(6.7).]

## Ce qui a débloqué

- **Familles** — invariants, décomposition
- **Sphère de départ** — algèbre
- **Transformation** — Reconstruire le graphe orienté de l’intervalle à partir de son ordre, puis comparer les contributions arête par arête.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Majorer les contributions dans des modèles de rang deux, puis appliquer la réciprocité et la borne de degré. — ancrage : « Une décomposition en modèles de rang deux donne des majorations locales. La réciprocité, appliquée dans les deux sens, et la borne stricte sur le degré donnent l’égalité des polynômes. »
- **Hypothèse qui rend l’outil applicable** — Les paramètres sont égaux et la bijection entre les intervalles préserve et reflète l’ordre. — ancrage : « Pour deux systèmes de Coxeter quelconques et toute bijection entre leurs intervalles de Bruhat qui préserve et reflète l’ordre, les deux polynômes **à paramètres égaux** sont identiques. »
- **Forme d’obstacle levé** — Retrouver toutes les arêtes orientées à partir des seules relations de couverture. — ancrage : « Répéter cette règle reconstruit toutes les arêtes de réflexion orientées. »
- **Ce que l’outil ne donne pas** — Un coût de calcul du polynôme à partir de l’intervalle présenté.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf) et les renvois dans sa démonstration.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| A. Björner et F. Brenti, *Combinatorics of Coxeter Groups* | 2005 | [M1 réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf#page=5) · P. 5–7 et 11–12, critère des sous-mots, échange et relèvement dans l’ordre de Bruhat. | à verser |
| T. Braden et R. MacPherson, *From moment graphs to intersection cohomology* | 2001 | [M1 réf. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf#page=8) · P. 8 et 22, construire le faisceau sur le graphe et le décomposer par descente sur ses sommets. | à verser |
| M. W. Davis, *The Geometry and Topology of Coxeter Groups* | 2008 | [M1 réf. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf#page=6) · P. 6, conjuguer un sous-groupe fini dans un sous-groupe parabolique fini pour vérifier la réalisation par réflexions. | à verser |
| V. V. Deodhar, *A note on subgroups generated by reflections in Coxeter groups* | 1989 | [M1 réf. 12](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf#page=3) · P. 3 et 10, décrire les sous-groupes engendrés par les réflexions dont les racines appartiennent à un même plan. | à verser |
| M. J. Dyer, *Hecke algebras and reflections in Coxeter groups* | 1987 | [M1 réf. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf#page=3) · P. 3, première formule de chemins de réflexions, employée dans sa formulation publiée à la p. 7. | à verser |
| M. Dyer, *Reflection subgroups of Coxeter systems* | 1990 | [M1 réf. 16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf#page=10) · P. 10, structure des sous-groupes de réflexions utilisée pour les modèles diédraux. | à verser |
| M. Dyer, *On the “Bruhat graph” of a Coxeter system* | 1991 | [M1 réf. 17](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf#page=10) · P. 10–12, reconstruction des arêtes depuis les couvertures et transport des classes diédriques, étendus aux systèmes arbitraires. | à verser |
| M. J. Dyer, *Hecke algebras and shellings of Bruhat intervals* | 1993 | [M1 réf. 18](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf#page=7) · P. 7 et 10, formule des chemins à étiquettes ordonnées et ordre des réflexions. | à verser |
| M. J. Dyer, *Rank two detection of singularities of Schubert varieties* | s. d. | [M1 réf. 19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf#page=15) · P. 15 et 18, modèle entier du graphe diédral et identité de somme des longueurs avec orientation inversée. | à verser |
| B. Elias et G. Williamson, *The Hodge theory of Soergel bimodules* | 2014 | [M1 réf. 20](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf#page=8) · P. 8–9 et 20, le théorème du caractère identifie les rangs gradués aux coefficients de la base canonique. | à verser |
| P. Fiebig, *Kazhdan–Lusztig combinatorics via sheaves on Bruhat graphs* | 2007 | [M1 réf. 22](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf#page=8) · P. 8, présentation par faisceaux de la correspondance utilisée dans le théorème 2.3. | à verser |
| P. Fiebig, *The combinatorics of Coxeter categories* | 2008 | [M1 réf. 23](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf#page=8) · P. 8–9 et 20, équivalence avec les bimodules et dualité des modules gradués des couches. | à verser |
| P. Fiebig, *Sheaves on moment graphs and a localization of Verma flags* | 2008 | [M1 réf. 24](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf#page=8) · P. 8, construction du faisceau et propriétés de ses filtrations. | à verser |
| D. Kazhdan et G. Lusztig, *Representations of Coxeter groups and Hecke algebras* | 1979 | [M1 réf. 27](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf#page=5) · P. 5, normalisation et réciprocité des polynômes utilisées dans la comparaison finale. | à verser |
| W. Soergel, *Kazhdan–Lusztig-Polynome und unzerlegbare Bimoduln über Polynomringen* | 2007 | [M1 réf. 31](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Combinatorial-Invariance-of-Kazhdan-Lusztig-Polynomials-September-24-2026/paper.pdf#page=8) · P. 8, catégorification par bimodules qui sous-tend l’identification du caractère du faisceau. | à verser |

## Ce que les agents ont établi

Le cycle 2 range dans chaque case de frontière le nombre d’affectations locales compatibles avec sa clé. Au recollement, chaque compte est pondéré par les prolongements possibles de l’autre côté. Sur un témoin de sensibilité, remplacer la table correcte $(1,0)$ par $(0,0)$ laisse le total final à zéro. Dans la clique du cycle 3, à l’inverse, chaque clé a un prolongement de chaque côté de toute coupure, car fixer à 1 les variables privées du côté considéré satisfait toutes ses clauses. [Expérience du cycle 2](../../../laboratoire/07_EXPERIMENTS/CYC-0002/bilan.md) · [Démonstration et mesures du cycle 3](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0003.md).

## Transfert et essai chiffré

Fixons une coupure et sa table extérieure exacte. Si une table intérieure omet $d_a\geq0$ affectations à la clé $a$, et si $w_a$ est le nombre exact de prolongements extérieurs de cette clé, la perte finale vaut $\sum_a w_a d_a$. C’est la version scalaire de l’argument de positivité du manuscrit. Quand tous les $w_a$ sont strictement positifs, retrouver le total de référence certifie qu’aucune case intérieure n’a été sous-comptée. Il faut une garantie préalable que les erreurs sont toutes dans le même sens.

Sur la coupure triangle–étoile de la clique à quatre sommets, une énumération des prolongements retrouve les huit clés et le total 545. Pour la clé $000$, le triangle a un seul prolongement et l’étoile en a neuf. Omettre celui du triangle fait tomber le total à $545-1\times9=536$. Sur le témoin du cycle 2, les clauses intérieures imposent $u=v=1$, donc $u\oplus v=0$, tandis que le contexte exige $u\oplus v=1$. La case omise a un poids extérieur nul. Exiger à la place $u\oplus v=0$ donne deux prolongements grâce au bit libre, et rend la même omission visible. [Témoin de sensibilité](../../../laboratoire/07_EXPERIMENTS/CYC-0002/campagne.py).

**Verdict.** L’argument de positivité de M1 précise quand un total de référence détecte une omission dans une table des agents. La clique satisfait ce critère à chaque coupure. Les tables générales de SAT peuvent comporter des clés sans prolongement, et des erreurs de signes opposés peuvent se compenser. Cette lecture n’apporte donc ni borne nouvelle sur la taille des tables ni décision sur P contre NP.

**Contrôles.** J’ai confronté le texte paginé de M1 aux images à 200 dpi des pages PDF 2, 12 et 28 pour vérifier les quantificateurs, les huit flèches et le sens des inégalités. J’ai recalculé par énumération les deux exemples de frontière et vérifié les références internes. L’index Lean fourni pour la révision figée ne répertorie aucune formalisation sous ce titre. Je n’ai compilé aucune preuve du manuscrit. Cette contre-lecture ciblée par le rédacteur laisse la preuve complète à un audit indépendant.

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-168/README.md`](../../../fiches/openai-math-168/README.md)
