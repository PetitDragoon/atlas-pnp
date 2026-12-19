---
aliases:
  - "Famille 294 · Une paire qui révèle le défaut d’additivité des quasitraces"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-294/README.md"
---

# Famille 294 · Une paire qui révèle le défaut d’additivité des quasitraces

Statut — Appui local au certificat de couplage de CYC-0037 par une identité de trace.  
Relevé — 2026-11-28  
Mots-clés — quasitrace, algèbre d’opérateurs, finitude stable, trace matricielle, condition de Hall  
Concepts — verification, decision, transfert, restriction
Repasse — 2026-12-02, GPT (repasse complète, lot 43)

## Questions et réponses

**Peut-on trouver deux éléments positifs dont la somme révèle un défaut d’additivité pour toutes les quasitraces normalisées à la fois ?** Le manuscrit construit une algèbre qui possède une telle quasitrace et une paire commune à toutes ses quasitraces normalisées de niveau deux. Sur cette paire, le défaut est au moins égal à un cent quarante-quatrième.

**Le produit tensoriel minimal conserve-t-il toujours la finitude stable de deux C*-algèbres simples unitaires ?** Le manuscrit construit un produit proprement infini, même avec l’algèbre réduite du groupe libre F₂ pour l’un des facteurs.

**Que doit vérifier tout ensemble de clauses pour que le certificat de Hall de CYC-0037 s’applique ?** Le nombre de blocs qu’il rencontre doit être au moins son nombre de clauses. Le couplage associe alors chaque clause à un bloc distinct, sous les hypothèses de capacité et de disjonction du cycle.

## En mots simples

Une règle de mesure peut être additive sur les éléments qui commutent entre eux. Pour montrer que cette règle échoue ailleurs, il faut d’abord garantir qu’il existe au moins une mesure admissible. Une obstruction géométrique empêche l’apparition des deux isométries qui excluraient ces mesures. Une même paire positive fait ensuite apparaître un écart de même signe pour chacune d’elles.

## Ce qui a débloqué

- **Familles** — construction, invariants
- **Sphère de départ** — analyse
- **Transformation** — Garantir l’existence d’une quasitrace par une obstruction de fibrés, puis rendre son défaut mesurable sur une paire fixée.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Classe de Chern qui interdit le sous-fibré trivial associé à une paire d’isométries approchée. — ancrage : « Une classe de Chern non nulle interdit le sous-fibré trivial que fournirait cette approximation. »
- **Hypothèse qui rend l’outil applicable** — La même famille de générateurs doit satisfaire les deux relations qui donneraient des masses incompatibles pour une trace. — ancrage : « Le point de départ est une algèbre $B$ où 24 générateurs satisfont $\sum_i x_i^*x_i=1$ et $\sum_i x_ix_i^*\le(2/3)1$. »
- **Forme d’obstacle levé** — Il fallait assurer l’existence d’une quasitrace sur l’algèbre construite à partir des générateurs. — ancrage : « Pour établir l’existence d’une 2-quasitrace, les auteurs excluent deux isométries à images orthogonales dans chaque taille de matrice sur $B$. »
- **Ce que l’outil ne donne pas** — Le manuscrit exclut l’infinitude propre en toute taille sur l’algèbre de départ. Sa finitude stable reste ouverte.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que construit le manuscrit

Une trace normalisée vaut un sur l’identité, est linéaire et donne la même valeur à $x^*x$ et à $xx^*$. Une quasitrace conserve cette dernière égalité et la positivité, mais sa linéarité n’est exigée que sur les sous-algèbres commutatives, avec une règle pour séparer parties réelle et imaginaire. Pour une **2-quasitrace**, il faut en outre un prolongement au niveau des matrices deux par deux, qui redonne la fonction initiale dans le coin supérieur gauche. Cette exigence suffit-elle pour obtenir une trace partout ? [M1, p. 4, § 2]

Le manuscrit unique d’OpenAI apporte un contre-exemple. Il existe une $C^*$-algèbre complexe séparable unitaire $A$ qui possède au moins une 2-quasitrace normalisée. Il existe dans $A$ deux éléments positifs $a,b$, chacun de norme au plus un, tels que **toute** 2-quasitrace normalisée $\tau$ de $A$ vérifie

$$\tau(a+b)-\tau(a)-\tau(b)\ \ge\ 1/144.$$

La même paire témoigne donc du défaut pour toutes les quasitraces visées. Par une équivalence antérieure rappelée dans le manuscrit, il existe un facteur $AW^*$ de type $\mathrm{II}_1$ qui n’est pas une algèbre de von Neumann. [M1, p. 2, théorème 1.1 et p. 15, § 6] [Manuscrit du 23 septembre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Kaplanskys-quasitrace-conjecture-September-23-2026/paper.pdf)

Le point de départ est une algèbre $B$ où 24 générateurs satisfont $\sum_i x_i^*x_i=1$ et $\sum_i x_ix_i^*\le(2/3)1$. Une trace normalisée donnerait la même valeur aux deux sommes et obligerait à écrire $1\le2/3$. Pour établir l’existence d’une 2-quasitrace, les auteurs excluent deux isométries à images orthogonales dans chaque taille de matrice sur $B$. Pour chaque taille $m\ge1$ et chaque longueur de mot $R\ge1$, un test topologique empêche l’approximation d’une telle paire par des polynômes de degré au plus $R$. Une classe de Chern non nulle interdit le sous-fibré trivial que fournirait cette approximation. Les 24 générateurs sont communs à tous ces tests. Les paramètres $m,R$ quantifient les témoins mathématiques à exclure et ne mesurent aucune entrée SAT. Dans $A=M_{48}(B)$, une somme télescopique par blocs diagonaux donne le défaut annoncé. Avec $N=24$ et $c=2/3$, sa borne est $(1-c)/(2N)=1/144$. [M1, p. 4, théorème 2.1, p. 8, proposition 4.1, p. 11, théorème 5.1 et p. 13–14, lemme 5.2]

Le corollaire distingue trois exemples. Deux algèbres simples unitaires **stablement finies** (toute isométrie dans chacune de leurs algèbres de matrices est unitaire) ont un produit tensoriel minimal proprement infini (il contient deux isométries à images orthogonales). Un des facteurs peut être l’algèbre réduite du groupe libre à deux générateurs $C_r^*(\mathbb F_2)$. Avec l’algèbre séparable explicite $B$ ci-dessus, le produit par ce même facteur perd toute 2-quasitrace normalisée. Pour $B$ seule, le manuscrit exclut l’infinitude propre de chaque algèbre de matrices et laisse sa finitude stable indéterminée. Enfin, une sous-algèbre séparable unitaire du facteur de type $\mathrm{II}_1$ est stablement finie et sans état tracial. [M1, p. 2, corollaire 1.2 (i)–(iii) et p. 15, preuve]

## Quelle étape du laboratoire peut-on vérifier ?

**Fait du laboratoire.** Dans CYC-0037, les $n\ge5$ lampes d’un cercle sont groupées par deux, avec un bloc de trois si $n$ est impair. Des clauses signées portent chacune sur trois positions et leurs supports sont disjoints. Il suffit d’attribuer à chaque clause un bloc distinct qui contient l’un de ses littéraux. On peut ensuite orienter chaque bloc pour rendre ce littéral vrai, tout en respectant les fenêtres du cercle. Le laboratoire obtient l’attribution par le théorème de Hall, après avoir établi que tout ensemble de clauses rencontre au moins autant de blocs. [Démonstration de CYC-0037, § 5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

**Inférence de transfert.** L’opération commune est de mesurer la même masse à la source et à l’arrivée d’une famille d’applications. C’est l’égalité de trace utilisée pour les deux sommes du théorème 5.1. Fixons un sous-ensemble $U$ de clauses, et appelons $N(U)$ les blocs rencontrés. Pour chaque occurrence d’une lampe de la clause $j$ dans le bloc $k$, prenons une matrice rectangulaire $X$ dont l’unique entrée non nulle vaut $1/\sqrt3$, en ligne $k$, colonne $j$. Chaque clause apporte trois occurrences. Ainsi $\sum X^*X=I_U$. La diagonale de $\sum XX^*$ contient, pour chaque bloc, son nombre d’occurrences divisé par trois. Par disjonction des supports, ce nombre est au plus la taille du bloc, donc au plus trois. En prenant les traces ordinaires, on retrouve

$$|U|=\sum\operatorname{Tr}(X^*X)=\sum\operatorname{Tr}(XX^*)\le |N(U)|.$$

Cette égalité redonne le certificat de Hall déjà établi. **Contrôle sur six lampes.** Pour les clauses de supports $(1,3,5)$ et $(2,4,6)$, les trois blocs consécutifs de deux lampes reçoivent chacun $2/3$. La somme vaut $2$ et les deux clauses touchent trois blocs. Cet exemple délimite aussi l’usage du lemme de normalisation de M1, qui suppose un doublement de dimension pour *tout* sous-espace. Ici les deux colonnes n’ont ensemble que trois lignes disponibles, alors qu’un doublement en exigerait quatre. Sur cinq lampes, une seule clause couvrant le premier bloc de trois lui attribue exactement $1$. [M1, p. 6, lemme 3.2] [Rapport de CYC-0037](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

**Verdict.** Le calcul par trace fournit une seconde écriture de la condition de Hall pour la décision promise de CYC-0037. Il repose sur les capacités des blocs et la disjonction des clauses. Il ne donne ni le nombre de prolongements d’un couplage, ni un gain de complexité, ni une conclusion sur P contre NP.

## Contrôles et portée

Lecture du texte paginé de M1 et contrôle visuel des pages PDF 2, 6, 11 et 13 à 200 ppp. La contre-lecture a porté sur la paire fixée avant le choix de $\tau$, les trois algèbres du corollaire, les adjoints et le sens des inégalités. La constante $1/144$ et les charges des deux exemples du cercle ont été recalculées en fractions exactes. L’index officiel à la révision citée déclare `OAI.Kaplansky.kaplansky_quasitrace_counterexample` dans `OAI/Analysis/Kaplansky/Main.lean`. Ce repérage établit la présence de la déclaration dans l’index. Aucune compilation tierce n’a été vérifiée ici et aucune compilation locale n’a été exécutée. Ces contrôles sont ceux du rédacteur, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Kaplanskys-quasitrace-conjecture-September-23-2026/paper.pdf) et les passages où la démonstration emploie ces travaux. Les numéros de page renvoient au manuscrit citant.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Bruce Blackadar et David Handelman, *Dimension functions and traces on C∗-algebras* | 1982 | [M1, réf. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Kaplanskys-quasitrace-conjecture-September-23-2026/paper.pdf#page=4) — Correspondance entre quasitraces et fonctions de dimension semi-continues, p. 4. | à verser |
| Bruce Blackadar et Mikael Rørdam, *Extending states on preordered semigroups and the existence of quasitraces on C∗-algebras* | 1992 | [M1, réf. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Kaplanskys-quasitrace-conjecture-September-23-2026/paper.pdf#page=4) — Prolongement des états sur le semi-groupe sous-jacent au critère d’existence, p. 4. | à verser |
| Alec Gow, [*On the quasitrace problem and a characterization of W∗-algebras*](<https://arxiv.org/abs/2601.04431>) | 2026 | [M1, réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Kaplanskys-quasitrace-conjecture-September-23-2026/paper.pdf#page=15) — Simplicité du facteur fini utilisée dans le corollaire sur le produit tensoriel, p. 15. | à verser |
| Leonid Gurvits, [*Classical deterministic complexity of Edmonds’ problem and quantum entanglement*](<https://arxiv.org/abs/quant-ph/0303055>) | 2003 | [M1, réf. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Kaplanskys-quasitrace-conjecture-September-23-2026/paper.pdf#page=6) — Potentiel déterminant pour normaliser des familles d’opérateurs, adapté p. 6. | à verser |
| Uffe Haagerup, [*Quasitraces on exact C∗-algebras are traces*](<https://arxiv.org/abs/1403.7653>) | 2014 | [M1, réf. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Kaplanskys-quasitrace-conjecture-September-23-2026/paper.pdf#page=15) — Critère fini d’absence de trace donnant les éléments du corollaire, p. 15. | à verser |
| Allen Hatcher, *Vector Bundles and K-Theory* | 2017 | [M1, réf. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Kaplanskys-quasitrace-conjecture-September-23-2026/paper.pdf#page=9) — Formule de somme et normalisation des classes de Chern qui excluent un sous-fibré trivial, p. 9. | à verser |
| Henning Olai Milhøj et Mikael Rørdam, [*Around traces and quasitraces*](<https://arxiv.org/abs/2309.17412>) | 2023 | [M1, réf. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Kaplanskys-quasitrace-conjecture-September-23-2026/paper.pdf#page=4) — Critères d’existence des quasitraces et d’infinitude propre du produit tensoriel, p. 4 et 15. | à verser |
| Robert T. Powers, [*Simplicity of the C∗-algebra associated with the free group on two generators*](<https://doi.org/10.1215/S0012-7094-75-04213-1>) | 1975 | [M1, réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Kaplanskys-quasitrace-conjecture-September-23-2026/paper.pdf#page=15) — Simplicité de l’algèbre réduite du groupe libre dans le corollaire, p. 15. | à verser |
| Mikael Rørdam, [*A simple C∗-algebra with a finite and an infinite projection*](<https://doi.org/10.1007/BF02392697>) | 2003 | [M1, réf. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Kaplanskys-quasitrace-conjecture-September-23-2026/paper.pdf#page=8) — Obstruction à la comparaison par classes caractéristiques, adaptée p. 8. | à verser |
| Arthur Sard, [*The measure of the critical values of differentiable maps*](<https://doi.org/10.1090/S0002-9904-1942-07811-6>) | 1942 | [M1, réf. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Kaplanskys-quasitrace-conjecture-September-23-2026/paper.pdf#page=5) — Nullité de la mesure de l’image dans le calcul de dimension, p. 5. | à verser |
| Jesper Villadsen, [*On the stable rank of simple C∗-algebras*](<https://doi.org/10.1090/S0894-0347-99-00314-8>) | 1999 | [M1, réf. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Kaplanskys-quasitrace-conjecture-September-23-2026/paper.pdf#page=8) — Obstruction topologique par une classe caractéristique non nulle, p. 8. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-294/README.md`](../../../fiches/openai-math-294/README.md)
