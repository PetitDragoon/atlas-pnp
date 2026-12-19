---
aliases:
  - "Famille 373 · Pourquoi le transport optimal de trois particules doit parfois partager la masse"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-373/README.md"
---

# Famille 373 · Pourquoi le transport optimal de trois particules doit parfois partager la masse

Statut — Appui local au contrôle des multiplicités de CYC-0037.  
Relevé — 2026-11-28  
Mots-clés — transport de Monge, couplage de Kantorovich, coût de Coulomb, sélection déterministe, poids des prolongements  
Concepts — comptage, modele, restriction, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 51)

## Questions et réponses

**Pour minimiser la répulsion de trois particules de même loi, suffit-il de fixer les deux dernières positions dès que la première est connue ?** Il existe une densité lisse pour laquelle cette règle peut approcher le minimum aussi près que voulu. Pour l’atteindre, il faut partager la masse entre plusieurs destinations.

**Un transport optimal pour trois particules avec coût de Coulomb peut-il exiger de partager la masse ?** Le manuscrit construit sur ℝ³ une densité lisse à support compact pour laquelle un couplage optimal existe et aucune sélection déterministe de type Monge ne réalise ce minimum.

**Combien de prolongements perd-on en gardant un témoin par mot de ports dans l’exemple à six lampes ?** Le mot 111 a un prolongement et chacun des six mots mixtes en a trois, soit 19 en tout. Ne garder qu’un témoin par mot réalisable n’en conserve que sept.

## En mots simples

Trois particules doivent chacune occuper les mêmes régions dans les mêmes proportions. Elles se repoussent davantage quand elles sont proches. Une région centrale contient plus de masse que chacune des images où un choix optimal pourrait l’envoyer. Un partage réalise le coût minimal, tandis qu’un choix unique pour chaque position de départ envoie trop de masse sur sa propre image.

## Ce qui a débloqué

- **Familles** — construction, contradiction
- **Sphère de départ** — optimisation
- **Transformation** — Construire un couplage optimal puis examiner la masse envoyée par chaque choix individuel sur sa propre image.
- **Sphère d’accueil** — optimisation
- **Outil** — Comparer la masse d’une partie de la boule centrale à celle de son image par une branche injective. — ancrage : « Au contraire, si une fonction préservant $\mu$ choisit $H$ sur $S$, toute la masse de $S$ arrive dans $H(S)$. »
- **Hypothèse qui rend l’outil applicable** — Pour chaque branche extérieure et chaque partie mesurable de la boule centrale, l’image ne porte que la moitié de la masse de départ. — ancrage : « Quatre applications injectives $H$ vers quatre composantes extérieures disjointes donnent chacune, pour tout borélien $S\subset B$, une masse $\mu(H(S))=\nu(S)/6$, contre $\mu(S)=\nu(S)/3$. »
- **Forme d’obstacle levé** — Écarter tout choix déterministe optimal en imposant le bilan de masse sur chaque ensemble de choix. — ancrage : « Les quatre ensembles de choix seraient tous de mesure nulle, alors qu’ils doivent couvrir presque tout $B$. »
- **Ce que l’outil ne donne pas** — Le contrôle de la masse explique la perte d’un comptage par témoin unique. Il laisse les multiplicités à calculer sur d’autres câblages.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

On tire trois positions dans l’espace. Chacune doit suivre la même loi de probabilité $\mu$, et l’on veut minimiser le coût moyen de leur répulsion. Le coût de Coulomb d’un triplet est la somme des inverses de ses trois distances, avec coût infini en cas de coïncidence. Un couplage de Kantorovich est une loi conjointe ayant les trois marginales demandées. Un plan de Monge impose une règle supplémentaire. Une fois la première position $x$ tirée, deux fonctions boréliennes fixent les deux autres, chacune en conservant la loi $\mu$.

**M1, seul manuscrit de la famille.** Il existe sur $\mathbb R^3$ une densité de probabilité $\rho$ dont la densité et la racine carrée sont lisses à support compact, telle que le coût minimal $E_*$ pour $\mu=\rho\,dx$ est fini et atteint par un couplage. **Toute** paire de fonctions boréliennes préservant $\mu$ donne un coût strictement supérieur à $E_*$. Pourtant, pour tout $\varepsilon>0$, une paire de coût fini se situe à moins de $\varepsilon$ de cet optimum. Pour le coût $\sum_{i<j}|x_i-x_j|^{-s}$, la même conclusion vaut pour tout entier $d\ge 2$ et tout réel $s>0$, avec une densité qui peut dépendre de $(d,s)$. Le problème porte sur trois positions continues. Le manuscrit ne fixe aucune taille de codage d’une entrée discrète. [M1, p. 1, théorème 1.1, p. 9, proposition 6.1 et p. 12, théorème 7.1] · [Manuscrit original, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-the-Monge-ansatz-for-the-three-marginal-Coulomb-cost-September-25-2026/paper.pdf)

**Où le choix déterministe échoue.** La probabilité de référence $\nu$ est concentrée sur une boule centrale $B$, et la marginale $\mu$ donne à $B$ le tiers de cette masse : $\mu(S)=\nu(S)/3$ pour tout borélien $S\subset B$. Quatre applications injectives $H$ vers quatre composantes extérieures disjointes donnent chacune, pour tout borélien $S\subset B$, une masse $\mu(H(S))=\nu(S)/6$, contre $\mu(S)=\nu(S)/3$. Une minoration du coût par une somme de potentiels force l’égalité à l’optimum. Elle laisse exactement deux familles de triplets, à permutation près. Choisir une famille au hasard puis permuter les trois positions uniformément réalise l’optimum. Au contraire, si une fonction préservant $\mu$ choisit $H$ sur $S$, toute la masse de $S$ arrive dans $H(S)$. Il faudrait donc $\nu(S)/3\le\nu(S)/6$. Les quatre ensembles de choix seraient tous de mesure nulle, alors qu’ils doivent couvrir presque tout $B$. La comparaison porte sur chaque ensemble de choix, même si l’on a équilibré les totaux par composante. Les plans approchants peuvent, eux, redistribuer la masse à l’intérieur de cellules de diamètre décroissant tout en gardant les particules séparées. [M1, p. 3–4, lemme 2.1, p. 6, proposition 4.1, p. 8, preuve du théorème 1.1 et p. 9–10, preuve de la proposition 6.1]

## Le témoin du laboratoire

Dans CYC-0037, chaque fenêtre de trois lampes consécutives sur un cercle doit contenir les deux valeurs. Prenons six lampes étiquetées et ajoutons la clause positive sur les positions 1, 3 et 5, appelées *ports*. Le cycle établit qu’un réglage admissible de ces trois ports peut avoir un ou trois prolongements aux six lampes. Le nombre de prolongements intervient dans le comptage, même si un seul suffit pour produire une solution. [Démonstration de CYC-0037, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Rapport de CYC-0037, affirmation C-299](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

## Transfert du contrôle de masse

J’ai énuméré les $2^6=64$ mots, écarté ceux qui violent la clause ou l’une des six fenêtres circulaires, puis regroupé les mots restants par ports. Le mot de ports 000 a zéro prolongement, 111 en a un et chacun des six mots mixtes en a trois. Il reste donc $1+6\times3=19$ solutions. Sous la loi uniforme sur ces solutions, le réglage 001 a une probabilité de $3/19$. Toute règle qui le prolonge de façon déterministe verse ces $3/19$ sur une seule solution dont la probabilité requise est $1/19$. On retrouve exactement l’objection du lemme 2.1 sur l’image d’un ensemble. Tirer uniformément parmi les trois prolongements envoie bien $(3/19)(1/3)=1/19$ à chacun.

**Verdict.** Le lemme apporte à CYC-0037 un contrôle précis de la perte de multiplicité quand on remplace une fibre de solutions par un témoin. Les poids 1 et 3 proviennent des clauses du laboratoire. Le calcul de ces poids pour un câblage disjoint arbitraire reste ouvert, de même que P contre NP.

**Contrôles et portée.** Lecture du texte paginé de M1, vérification visuelle des pages PDF 1, 3, 4, 9 et 12, puis contre-lecture des quantificateurs, du sens de l’inégalité et de l’égalité des infima. Les quatre masses extérieures et la masse centrale totalisent $4/6+1/3=1$. Le test fini reproduit le témoin à six lampes. L’index officiel fourni ne répertorie aucune déclaration Lean pour ce manuscrit. Cette lecture à un seul intervenant ne comporte ni compilation Lean ni audit indépendant.

## Corrections

- **3 décembre 2026, direction, sur signalement de GPT pendant la repasse complète (lot 51).** Dans « Où le choix déterministe échoue », « une boule centrale B porte le tiers d'une probabilité ν concentrée sur B » confondait les deux mesures. La probabilité de référence ν est entièrement concentrée sur B ; c'est la marginale μ qui donne à B le tiers de la masse, μ(S) = ν(S)/3. La phrase le dit maintenant. Les masses ν(S)/6 des images et le reste du témoin sont inchangés.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1, la description du partage de masse en introduction et les preuves du § 6 sur les cartes approchantes. [Manuscrit et références](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-the-Monge-ansatz-for-the-three-marginal-Coulomb-cost-September-25-2026/paper.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Augusto Gerolin, Anna Kausamo et Tapio Rajala, *Nonexistence of optimal transport maps for the multimarginal repulsive harmonic cost* | 2019 | M1 [8] · Mécanisme de partage sur une composante commune, adapté d’un coût harmonique répulsif au coût coulombien. | à verser |
| Maria Colombo et Simone Di Marino, *Equality between Monge and Kantorovich multi-marginal problems with Coulomb cost* | 2015 | M1 [3] · La prop. 6.1 reprend le découpage en cellules et la majoration de l’oscillation du coût pour construire des cartes approchant l’infimum. | à verser |
| Murray Rosenblatt, *Remarks on a multivariate transformation* | 1952 | M1 [10] · Au § 6, les distributions conditionnelles successives envoient une densité sur le cube uniforme et permettent de redistribuer la masse dans les cellules. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-373/README.md`](../../../fiches/openai-math-373/README.md)
