---
aliases:
  - "Famille 193 · Pourquoi la multiplicité d’intersection de Serre est positive"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-193/README.md"
---

# Famille 193 · Pourquoi la multiplicité d’intersection de Serre est positive

Statut — Prépublication mathématique. Appui local à la condition de Hall de CYC-0037.  
Relevé — 2026-11-28  
Mots-clés — multiplicité d’intersection de Serre, longueur, générateurs, clauses disjointes, couplage de Hall  
Concepts — borne, transfert, comptage, restriction
Repasse — 2026-12-02, GPT (repasse complète, lot 34)

## Questions et réponses

**Pourquoi la multiplicité d’une intersection isolée reste-t-elle positive quand les corrections entrent avec des signes opposés ?** Pour des modules non nuls de type fini sur un anneau local régulier noethérien, le produit tensoriel doit être de longueur finie et les dimensions doivent être complémentaires. Sous ces hypothèses, la somme alternée qui mesure l’intersection est strictement positive. La preuve ramène son signe à une minoration du terme de degré zéro.

**Sous quelles conditions la multiplicité d’intersection de Serre est-elle strictement positive ?** Sur un anneau local régulier noethérien de dimension $d$, les deux modules doivent être non nuls de type fini, leur produit tensoriel de longueur finie et la somme de leurs dimensions égale à $d$. La somme alternée des longueurs des groupes Tor est alors positive.

**Quelle borne de capacité redonne Hall pour les clauses disjointes du cycle 37 ?** Un ensemble de $k$ clauses occupe $3k$ positions distinctes, et chaque bloc en contient au plus trois. Il faut donc au moins $k$ blocs. Dans la traduction algébrique, la longueur est $3k$ et chaque générateur peut en porter au plus trois.

## En mots simples

Deux courbes peuvent se rencontrer en un seul point et y compter plusieurs fois. Dans le cas général, on ajoute certaines contributions et on en retranche d’autres. Il faut exclure que les retraits effacent tout. La preuve se ramène à un compte où chaque générateur ne peut porter qu’une quantité bornée. Si la longueur totale reste positive après normalisation, le nombre de générateurs doit lui aussi rester assez grand.

## Ce qui a débloqué

- **Familles** — réduction, compacité et limite
- **Sphère de départ** — algèbre
- **Transformation** — Passer par deux quotients intègres et par des sommes sur les conjugués pour isoler un terme que la longueur permet de minorer.
- **Sphère d’accueil** — algèbre
- **Outil** — Minoration du terme de degré zéro par une borne de longueur par générateur. — ancrage : « Si $\beta_0(M_j)$ est leur nombre minimal de générateurs, chacun de ces générateurs contribue au plus $\ell_B(B/\mathfrak m_B^a)$ à la longueur. »
- **Hypothèse qui rend l’outil applicable** — Une puissance fixe de l’idéal maximal annule tous les modules intervenant dans la minoration. — ancrage : « Pour le minorer, le manuscrit construit des modules de longueur finie $M_j$ sur un anneau local $B$, tous annulés par une même puissance $\mathfrak m_B^a$ de l’idéal maximal. »
- **Forme d’obstacle levé** — Il fallait exclure l’annulation de la somme malgré les corrections de signes opposés. — ancrage : « Le second calcul ramène la positivité à celle du terme de degré zéro. »
- **Ce que l’outil ne donne pas** — L’énoncé algébrique ne mesure pas le coût d’un calcul de ce nombre.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Deux courbes peuvent se rencontrer en un seul point et y compter plusieurs fois. Par exemple, la droite $y=0$ et la parabole $y=x^2$ ont au point de tangence une multiplicité de deux. Dans l’anneau des séries formelles $R=K[{}[x,y]{}]$ sur un corps $K$, imposer les deux équations donne $K[{}[x]{}]/(x^2)$, de base $1,x$. La multiplication par $y$ sur le module de la parabole revient à multiplier par $x^2$, application injective. Le terme correctif de degré un est donc nul. C’est un calcul d’illustration de cette fiche.

En général, ces corrections peuvent intervenir avec l’un ou l’autre signe. Le manuscrit unique, *Positivity of Serre’s Intersection Multiplicity*, donne l’énoncé suivant. Pour tout anneau local régulier noethérien commutatif $R$ de dimension $d$ et tous $R$-modules non nuls de type fini $M,N$, si $M\otimes_R N$ est de longueur finie et si $\dim_R M+\dim_R N=d$, alors

$$\chi^R(M,N)=\sum_{i=0}^{d}(-1)^i\,\ell_R\!\left(\operatorname{Tor}^R_i(M,N)\right)>0.$$

La longueur $\ell_R$ compte les facteurs simples d’une suite de composition. Le terme de degré zéro mesure le produit tensoriel, les termes suivants mesurent les corrections homologiques. Les dimensions sont celles des supports. La conclusion couvre aussi la caractéristique mixte ramifiée. L’énoncé porte sur des anneaux et des modules abstraits et ne spécifie aucune taille d’encodage ni durée de calcul. [M1, p. 1, théorème 1.1] [Manuscrit du 23 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positivity-of-Serres-Intersection-Multiplicity-September-23-2026/paper.pdf)

## L’inégalité qui sert dans la preuve

Une fois le problème réduit à deux quotients intègres, M1 compare des sommes sur les conjugués de deux extensions finies. Le second calcul ramène la positivité à celle du terme de degré zéro. Pour le minorer, le manuscrit construit des modules de longueur finie $M_j$ sur un anneau local $B$, tous annulés par une même puissance $\mathfrak m_B^a$ de l’idéal maximal. Si $\beta_0(M_j)$ est leur nombre minimal de générateurs, chacun de ces générateurs contribue au plus $\ell_B(B/\mathfrak m_B^a)$ à la longueur. En effet, envoyer le vecteur unité de chaque copie de $B/\mathfrak m_B^a$ sur le générateur correspondant donne une surjection de leur somme directe sur $M_j$. Il en découle

$$\ell_B(M_j)\ \le\ \beta_0(M_j)\,\ell_B(B/\mathfrak m_B^a).$$

Comme le facteur de droite par générateur est fixe, une limite strictement positive des longueurs divisées par les entiers de normalisation $s_j$ impose une limite strictement positive pour $\beta_0(M_j)/s_j$ lorsque cette limite existe, comme l’établit le lemme. Cette minoration intervient dans la positivité de chaque évaluation du second calcul. Les comparaisons portent sur les sommes de conjugués. [M1, p. 24, lemme 5.2, p. 26–27, lemme 5.4 et sa preuve, p. 29, lemme 5.6 et équation (5.18)]

## Du nombre de générateurs au nombre de blocs de lampes

**Fait du laboratoire.** CYC-0037 considère un cercle ordonné de $n\ge5$ lampes. Trois lampes consécutives doivent contenir les deux valeurs. Les clauses supplémentaires ont chacune trois positions distinctes et leurs supports sont deux à deux disjoints. Le cycle partitionne le cercle en blocs de deux lampes, avec un bloc de trois si $n$ est impair. Il attribue à chaque clause un bloc distinct qu’elle touche. L’alternance des bits à l’intérieur de chaque bloc permet alors de rendre vrai un littéral choisi par clause tout en respectant les fenêtres du cercle. L’étape à justifier est la condition de Hall pour **tout** sous-ensemble de $k$ clauses. [Démonstration de CYC-0037, § 5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Affirmation C-296, version 1](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-296)

**Transfert.** Les $k$ clauses occupent $3k$ positions. Pour chaque bloc touché $b$, soit $r_b$ son nombre de positions occupées. Représentons-le par $B/(z^{r_b})$ sur $B=K[{}[z]{}]$, puis prenons la somme directe de ces modules. Sa longueur est $\sum_b r_b=3k$. Son quotient modulo $z$ a exactement une dimension par bloc touché, donc son nombre minimal de générateurs est le nombre $h$ de ces blocs. Comme $r_b\le3$, la puissance $z^3$ annule la somme entière. L’inégalité finie de la page 27, avec $\ell_B(B/(z^3))=3$, donne $3k\le3h$. Voilà la condition de Hall $h\ge k$. L’argument du manuscrit retrouve ainsi la justification combinatoire déjà donnée par les agents. Le couplage et la construction du mot viennent de CYC-0037.

**Contrôle calculé.** Sur sept lampes, prenons les blocs $123,45,67$ et les deux supports $123,456$. Le premier support touche un bloc, le second en touche deux. Ensemble, ils occupent respectivement $3,2,1$ positions par bloc, soit une longueur de six et trois générateurs. La borne donne $6\le9$ et Hall demande au moins deux blocs. Une énumération de tous les ensembles de $3k$ positions, $k\ge1$, aux tailles $5$ à $9$ a aussi vérifié la borne sur $10+21+42+84+169=326$ ensembles. Les signes n’interviennent pas à cette étape.

**Verdict.** La borne de capacité utilisée dans le lemme 5.4 redonne une étape précise de C-296. Si les clauses peuvent partager des positions, l’égalité $\sum_b r_b=3k$ peut échouer. Le transfert laisse ouverts le comptage exact sur tout câblage disjoint et la question P contre NP. [Bilan de CYC-0037](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

**Portée des vérifications.** Lecture ciblée du texte paginé de M1, contre-lecture des conditions du théorème et de l’annulateur commun, examen des pages PDF 1, 27 et 29 rendues à 200 ppp. Le calcul des 326 ensembles contrôle uniquement la condition de voisinage. L’index de formalisation de la révision citée ne répertorie pas ce manuscrit. Cette lecture par un seul agent ne comporte ni compilation Lean ni audit indépendant de la preuve.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 30–31](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positivity-of-Serres-Intersection-Multiplicity-September-23-2026/paper.pdf#page=30) et les passages qui emploient ces travaux. [Liste complète des 23 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/positivite-multiplicite-intersection-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| H. Cai, S. Lee, L. Ma, K. Schwede et K. Tucker, *Perfectoid signature, perfectoid Hilbert–Kunz multiplicity, and an application to local fundamental groups* | 2026 | M1, réf. 6, p. 9 · La longueur normalisée annule les homologies positives des paramètres et restitue la multiplicité au degré zéro. | à verser |
| H. Gillet et C. Soulé, *Intersection theory using Adams operations* | 1987 | M1, réf. 11, p. 23 · L’annulation en dimensions non complémentaires élimine les facteurs de dimension inférieure. | à verser |
| M. Land et G. Tamme, *On the K-theory of pullbacks* | 2019 | M1, réf. 18, p. 10–11, 22 · La descente et la compatibilité des quotients exacts au changement de scalaires permettent la comparaison avec coefficients. | à verser |
| L. Ma, *Lech’s conjecture in dimension three* | 2017 | M1, réf. 19, p. 8 · Le théorème 2.4 donne la forme de l’estimation d’homologie sous Frobenius utilisée en caractéristique positive. | à verser |
| OpenAI, *Lech’s multiplicity conjecture* | 2026 | M1, réf. 21, p. 7 · Le théorème 3.1 fournit le modèle de longueur qui détecte la multiplicité des paramètres et annule l’homologie positive. Le manuscrit en précise les propriétés aux étages finis. | [[3 - Veille OpenAI Math/openai-math-194\|Famille 194]] |
| P. Roberts, *The vanishing of intersection multiplicities of perfect complexes* | 1985 | M1, réf. 22, p. 23 · Le théorème d’annulation justifie le passage par filtrations premières aux quotients intègres de dimensions complémentaires. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-193/README.md`](../../../fiches/openai-math-193/README.md)
