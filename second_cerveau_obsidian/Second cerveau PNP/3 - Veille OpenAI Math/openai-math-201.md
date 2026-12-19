---
aliases:
  - "Famille 201 · Deux générateurs suffisent au contre-exemple de Kurosh"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-201/README.md"
---

# Famille 201 · Deux générateurs suffisent au contre-exemple de Kurosh

Statut — Fiche de lecture · appui local au contrôle du comptage de CYC-0037

Relevé — 2026-11-28

Mots-clés — problème de Kurosh, anneau à division, centre, mots cycliques, trace matricielle

Concepts — comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 34)

## Questions et réponses

**Deux générateurs peuvent-ils engendrer un espace de dimension infinie sur le centre alors que chaque élément satisfait sa propre équation ?** Oui. On traite une à une les expressions en deux générateurs, en imposant une équation à chacune sans perdre les identités déjà acquises. La croissance des algèbres et le passage au centre effectif préservent la dimension infinie.

**Comment deux éléments algébriques sur le centre engendrent-ils un contre-exemple de Kurosh ?** L’anneau à division construit est engendré comme algèbre par deux éléments sur son centre et a dimension infinie sur ce centre. Chaque élément satisfait sa propre équation polynomiale, dont le degré peut dépendre de cet élément.

**Pourquoi faut-il corriger la trace pour compter les mots circulaires indexés ?** Un mot périodique peut être lu depuis plusieurs départs du circuit. La trace doit être divisée par cette multiplicité, tout en gardant la clause aux positions prescrites. Pour le motif alterné sur six lampes, trois départs compatibles représentent une seule affectation admise.

## En mots simples

Si chaque élément vérifie sa propre équation, ses puissances restent dans un espace fini. Mais cet espace peut changer avec l’élément choisi. La construction traite à tour de rôle toutes les expressions que forment deux générateurs. À chaque étape, elle conserve les équations précédentes tout en augmentant la dimension disponible. L’anneau obtenu garde toutes ces équations et reste de dimension infinie sur son centre.

## Ce qui a débloqué

- **Familles** — construction, compacité et limite
- **Sphère de départ** — algèbre
- **Transformation** — Imposer les équations par relèvements successifs, réunir les relations par ultraproduit puis descendre les coefficients d’une éventuelle base finie sur le centre.
- **Sphère d’accueil** — algèbre
- **Outil** — Le relèvement ajoute une équation monique pour la série traitée tout en conservant les équations antérieures et en augmentant le degré. — ancrage : « Pour chaque série prescrite, le relèvement impose à son image une équation monique sur un corps dénombrable agrandi. Il préserve les identités polynomiales antérieures sur le corps de départ, rétablit les deux hypothèses et augmente strictement le degré de l’algèbre. »
- **Hypothèse qui rend l’outil applicable** — Le terme constant doit engendrer l’algèbre et les deux directions doivent être indépendantes modulo conjugaison. — ancrage : « Le terme constant du tuple de séries doit engendrer l’algèbre et ses deux directions linéaires doivent être indépendantes modulo les variations par conjugaison. »
- **Forme d’obstacle levé** — Il fallait satisfaire séparément toutes les équations sans enfermer les mots dans un espace fini. — ancrage : « Autrement dit, les puissances de chaque élément pris séparément satisfont une relation, alors que les mots en $x,y$ engendrent ensemble un espace de dimension infinie. »
- **Ce que l’outil ne donne pas** — Dans le transfert au comptage circulaire, le test de trace contrôle une orbite choisie. Le coût total sur un câblage disjoint arbitraire reste ouvert.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que construit le manuscrit

Dans un anneau à division, tout élément non nul a un inverse, et l’ordre des facteurs peut compter. Le centre regroupe les éléments qui commutent avec tous les autres. Si chaque élément satisfait une équation polynomiale à coefficients dans le centre, les produits de quelques générateurs tiennent-ils toujours dans un espace de dimension finie sur ce centre ?

L’unique manuscrit de la famille, par OpenAI, construit un anneau à division dénombrable $D$ de caractéristique zéro et deux éléments $x,y$ tels que, pour son centre effectif $F=Z(D)$,

$$D=F[x,y]=F(x,y),\qquad [D:F]=\infty.$$

Pour tout $a\in D$, il existe pourtant un polynôme non nul $q_a\in F[t]$ tel que $q_a(a)=0$. Le polynôme dépend de $a$, sans borne uniforme sur le degré. Autrement dit, les puissances de chaque élément pris séparément satisfont une relation, alors que les mots en $x,y$ engendrent ensemble un espace de dimension infinie. Le couple $\{x,y\}$ réfute ainsi la finitude locale. L’énoncé est existentiel et ne spécifie aucune taille d’entrée algorithmique. [M1, p. 2, théorème 1.1] [Manuscrit du 23 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Counterexample-to-Kuroshs-Division-Ring-Problem-September-23-2026/paper.pdf)

**Comment la construction se poursuit.** Le relèvement part d’une algèbre à division centrale de dimension finie sur un corps dénombrable de caractéristique zéro contenant toutes les racines de l’unité. Le terme constant du tuple de séries doit engendrer l’algèbre et ses deux directions linéaires doivent être indépendantes modulo les variations par conjugaison. Pour chaque série prescrite, le relèvement impose à son image une équation monique sur un corps dénombrable agrandi. Il préserve les identités polynomiales antérieures sur le corps de départ, rétablit les deux hypothèses et augmente strictement le degré de l’algèbre. On peut ainsi traiter successivement toutes les expressions polynomiales en deux générateurs. Un ultraproduit conserve les relations obtenues. Pour passer au centre effectif, les auteurs observent qu’une base finie sur celui-ci ne ferait intervenir qu’un nombre fini de coefficients pour multiplier ses vecteurs et exprimer $x,y$. Ces coefficients algébriques engendreraient une extension finie du corps central déjà construit, en contradiction avec la dimension infinie sur ce dernier. [M1, p. 4, théorème 2.1 et p. 6–8, §3]

## Un calcul de la preuve réutilisable sur les lampes

**Fait de M1.** Pour corriger des séries en deux lettres non commutatives, les auteurs doivent isoler les mots de même longueur qui se déduisent l’un de l’autre par rotation. Fixons un mot $u$ de longueur $n\geq1$. Plaçons ses lettres sur les arcs successifs d’un circuit orienté de $n$ sommets. Pour chaque lettre $b$, la matrice $S_b$ conserve les arcs portant $b$. Pour un autre mot $w$ de longueur $n$, la trace du produit des matrices correspondant à ses lettres compte les départs qui permettent de lire $w$. Elle vaut zéro hors de l’orbite $O(u)$ et vaut $h=n/|O(u)|$ pour chacun de ses mots distincts. Dans la preuve, ce facteur commun s’annule en caractéristique zéro. Cela isole, dans une identité de traces, la somme des coefficients d’erreur d’une seule orbite au premier degré non résolu. [M1, p. 28, théorème 9.1 et p. 33, preuve après (9.4)]

**Fait du laboratoire.** CYC-0037 compte des mots dont les positions sur le cercle sont numérotées. À six lampes, chaque fenêtre circulaire de trois bits doit contenir les deux valeurs, et la clause positive sur les positions 1, 3 et 5 exige qu’au moins une de ces lampes soit allumée. Le transfert à quatre états, qui mémorise les deux derniers bits, compte 19 mots. [Démonstration de CYC-0037, §1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

**Inférence et essai.** On peut contrôler ce total orbite par orbite en accolant aux deux derniers bits le sommet du circuit de M1. À chaque position, le bit lu doit convenir aux deux tests. On ferme la marche, on retire les parcours dont les trois ports sont éteints et on divise la trace obtenue par $h$. La clause reste attachée aux positions 1, 3 et 5 lors des rotations. Voici toutes les orbites donnant un compte positif.

| Mot représentant | Départs par rotation distincte $h$ | Trace après retrait | Affectations indexées |
|---|---:|---:|---:|
| 001001 | 2 | 6 | 3 |
| 001011 | 1 | 6 | 6 |
| 001101 | 1 | 6 | 6 |
| 010101 | 3 | 3 | 1 |
| 011011 | 2 | 6 | 3 |

Pour le motif alterné, les deux rotations sont 010101 et 101010. Seule la seconde allume un port impair, et trois départs permettent de la lire, d’où une affectation. Les neuf autres orbites ont un compte nul. On retrouve $3+6+6+1+3=19$. L’expérience contrôle la fermeture du cercle et la multiplicité des mots périodiques. Examiner une orbite choisie suffit pour ce diagnostic. Les parcourir toutes demanderait au moins $2^n/n$ orbites à longueur $n$.

**Verdict.** Le test de trace employé dans la preuve de Kurosh fournit un contrôle supplémentaire du décompte de CYC-0037. Le coût du comptage pour tout câblage disjoint demeure ouvert. [Rapport de CYC-0037](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

**Contrôles et portée.** Lecture ciblée dans le texte paginé de M1, comparaison sur les images du PDF à 200 ppp des théorèmes p. 2, 4 et 28 et du calcul p. 33. Calcul entier effectué sur les 64 mots et les 14 orbites, par produits des matrices de M1 puis par fermeture sur les 24 états combinés. Comparaison avec l’énumération directe et avec `compte_blocs(6, [(1, 3, 5)])` du laboratoire. Le catalogue Lean de la révision figée ne contient aucune entrée identifiée pour ce manuscrit. Cette lecture par un seul intervenant ne comporte ni compilation Lean ni audit indépendant de la preuve du relèvement. [Compteur local](../../../laboratoire/07_EXPERIMENTS/CYC-0037/cercle.py)

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 44–45](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Counterexample-to-Kuroshs-Division-Ring-Problem-September-23-2026/paper.pdf#page=44) et les passages qui emploient ces travaux.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Trinh Thanh Deo, Mai Hoang Bien et Bui Xuan Hai, *On weakly locally finite division rings* | 2019 | M1, réf. 3, p. 8 · La descente des coefficients d’une table de multiplication permet de passer du corps central construit au centre effectif. | à verser |
| Philippe Gille et Tamás Szamuely, *Central Simple Algebras and Galois Cohomology* | 2006 | M1, réf. 4, p. 38 · La présentation cyclique et son déploiement matriciel donnent l’algèbre centrale simple du relèvement. | à verser |
| Nathan Jacobson, *Abstract derivation and Lie algebras* | 1937 | M1, réf. 8, p. 41 · Toute dérivation linéaire de l’algèbre centrale simple est intérieure, ce qui exclut une dépendance des directions. | à verser |
| Dmitry S. Kaliuzhnyi-Verbovetskyi et Victor Vinnikov, *Foundations of free noncommutative function theory* | 2014 | M1, réf. 9, p. 14 · L’évaluation sur des matrices triangulaires par blocs permet d’extraire la réponse à une perturbation. | à verser |
| H. Jerome Keisler, *The ultraproduct construction* | 2010 | M1, réf. 10, p. 7 · L’ultraproduit conserve les équations imposées successivement aux expressions en deux générateurs. | à verser |
| Igor Klep et Špela Špenko, *A tracial Nullstellensatz* | 2014 | M1, réf. 11, p. 33 · Le test matriciel sur un circuit isole les coefficients à rotation près avec leur multiplicité. | à verser |
| James S. Milne, *Algebraic number theory* | 2020 | M1, réf. 13, p. 9 · L’extension de la valuation aux extensions finies permet d’y scinder les spectres. | à verser |
| James S. Milne, *Class field theory* | 2020 | M1, réf. 14, p. 41 · Les multiplications à gauche et à droite engendrent les endomorphismes linéaires de l’algèbre centrale simple. | à verser |
| James S. Milne, *Fields and Galois theory* | 2022 | M1, réf. 15, p. 38 · Le théorème du corps fixe fournit l’extension cyclique de degré prescrit. | à verser |
| Claudio Procesi, *The invariant theory of n × n matrices* | 1976 | M1, réf. 16, p. 28 · Les traces des mots matriciels et leur invariance par rotation fondent le test par orbites cycliques. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-201/README.md`](../../../fiches/openai-math-201/README.md)
