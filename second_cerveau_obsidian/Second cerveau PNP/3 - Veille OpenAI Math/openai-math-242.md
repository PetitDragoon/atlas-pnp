---
aliases:
  - "Famille 242 · Une équation, un seul témoin pour chaque entrée acceptée"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-242/README.md"
---

# Famille 242 · Une équation, un seul témoin pour chaque entrée acceptée

Statut — Appui local pour reconstruire un témoin du cycle 47 et préciser la portée de la projection du cycle 36.
Relevé — 2026-11-28
Mots-clés — équations diophantiennes, témoin unique, indécidabilité, résolution, prolongements
Concepts — promesse, decision, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 38)

## Questions et réponses

**Comment écrire une équation qui admette un seul témoin en nombres entiers naturels pour chaque entrée acceptée par un calcul ?** On encode un calcul déterministe en fixant la base du codage et le premier instant d’arrêt. Toutes les valeurs intermédiaires sont alors imposées, y compris les auxiliaires. Réunir les équations en une somme de carrés préserve les témoins.

**La promesse d’au plus une solution rend-elle décidable une équation diophantienne sur les naturels ?** Le manuscrit déduit le contraire d’une représentation de tout ensemble récursivement énumérable avec exactement un tuple auxiliaire complet par membre et aucun pour un non-membre.

**Comment reconstruire un pivot déterministe au pas de résolution de CYC-0047 ?** Si A est vrai on choisit z = 0. Si A est faux et B vrai on choisit z = 1. Lorsque A et B sont faux, la ligne est rejetée. Les branches disjointes fixent un témoin sans prétendre compter tous les prolongements.

## En mots simples

Plusieurs descriptions d’un même calcul pourraient donner plusieurs solutions à l’équation finale. Il faut donc imposer aussi les valeurs qui servent seulement à décrire les étapes intermédiaires. Le premier arrêt fixe la durée du calcul et une horloge fixe la base dans laquelle on l’écrit. Quand une branche reste inactive, ses variables reçoivent toutes une valeur imposée. L’entrée acceptée garde ainsi une seule description complète.

## Ce qui a débloqué

- **Familles** — construction, algébrisation
- **Sphère de départ** — logique et preuve
- **Transformation** — Traduire l’historique déterministe en contraintes arithmétiques sans choix libre d’auxiliaires.
- **Sphère d’accueil** — théorie des nombres
- **Outil** — Encoder l’exponentiation à témoin unique, puis les bits du calcul déterministe — ancrage : « La fonction de croissance obtenue borne les solutions de deux équations de Pell et permet d’encoder l’exponentiation avec un seul témoin complet. Les puissances servent ensuite à contrôler les bits du codage d’un calcul déterministe. »
- **Hypothèse qui rend l’outil applicable** — Fixer l’encodage du calcul arrêté par son horloge et son premier arrêt — ancrage : « Une horloge fixe la base et le premier arrêt fixe la durée. »
- **Forme d’obstacle levé** — Empêcher que des coordonnées auxiliaires libres donnent plusieurs témoins pour un même calcul — ancrage : « Chaque calcul qui s’arrête détermine ainsi toutes ses coordonnées. »
- **Ce que l’outil ne donne pas** — L’unicité ne donne pas de borne polynomiale sur la longueur du témoin dans une traduction en problème fini.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages de preuve qui y renvoient, dans la révision du dépôt citée ci-dessous.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| D. Cantone, L. Cuzziol et E. G. Omodeo, *On Diophantine singlefold specifications* | 2024 | Présentation de la construction à témoin unique par équations de Pell, adaptée à la nouvelle borne de croissance. (M1, réf. 1) | à verser |
| Gregory J. Chaitin, *Algorithmic Information Theory* | 1987 | Choix de la base d’encodage à partir de l’entrée et de la durée du calcul. (M1, réf. 2) | à verser |
| J. P. Jones et Yu. V. Matiyasevich, *Register machine proof of the theorem on exponential Diophantine representation of enumerable sets* | 1984 | Masquage des bits d’un historique de machine à registres dans une base puissance de deux. (M1, réf. 4) | à verser |
| J. P. Jones et Yu. V. Matiyasevich, *Proof of recursive unsolvability of Hilbert’s tenth problem* | 1991 | Extraction de bits par parité binomiale et présentation du codage des registres. (M1, réf. 5) | à verser |
| Édouard Lucas, *Sur les congruences des nombres eulériens et des coefficients différentiels des fonctions trigonométriques suivant un module premier* | 1878 | Critère de parité du coefficient binomial employé dans le test des bits. (M1, réf. 6) | à verser |
| Yu. V. Matiyasevich, *The existence of non-effectivizable estimates in the theory of exponential Diophantine equations* | 1974 | Construction exponentielle à témoin unique par congruences sur les indices des équations de Pell. (M1, réf. 9) | à verser |
| Marvin L. Minsky, *Recursive unsolvability of Post’s problem of “tag” and other topics in theory of Turing machines* | 1961 | Jeu d’instructions de la machine à compteurs utilisée pour simuler un calcul. (M1, réf. 11) | à verser |
| Bjorn Poonen, *Using elliptic curves of rank one towards the undecidability of Hilbert’s tenth problem over rings of algebraic integers* | 2002 | Usage d’une courbe elliptique de rang un pour coder des indices entiers. (M1, réf. 12) | à verser |
| Julia Robinson, *Existential definability in arithmetic* | 1952 | Extraction d’un coefficient binomial dans une base assez grande. (M1, réf. 13) | à verser |
| J. C. Shepherdson et H. E. Sturgis, *Computability of recursive functions* | 1963 | Simulation par machine à registres servant au codage arithmétique. (M1, réf. 14) | à verser |
| Joseph H. Silverman, *The Arithmetic of Elliptic Curves* | 2009 | Hauteurs, descente et contrôle de la torsion de la courbe elliptique choisie. (M1, réf. 15) | à verser |

## Le résultat du manuscrit

Peut-on traduire un calcul en une équation de telle sorte que chaque entrée acceptée ait une seule solution, jusque dans les variables qui décrivent les étapes intermédiaires ? Dans l’unique manuscrit de la famille, OpenAI donne une telle représentation sur les entiers naturels, zéro compris. Pour tout entier $n\ge1$ et tout ensemble récursivement énumérable $S\subseteq\mathbb N^n$, il existe un entier $m\ge1$ et un polynôme à coefficients entiers $P$ tels que, pour tout $a\in\mathbb N^n$, l’équation $P(a,w)=0$ admet exactement un tuple $w\in\mathbb N^m$ si $a\in S$, et aucun sinon. Une machine peut donc reconnaître les membres de $S$ tout en tournant indéfiniment sur certaines autres entrées. L’unicité implique aussi la propriété dite *finite-fold*, qui exige seulement un nombre fini de témoins par entrée. [M1, p. 2, théorème 1.1 ; p. 21, §8]. [Manuscrit du 24 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Single-fold-Diophantine-representations-September-24-2026/paper.pdf)

La construction utilise une courbe elliptique de rang un pour sélectionner un indice entier par une comparaison de hauteurs. La fonction de croissance obtenue borne les solutions de deux équations de Pell et permet d’encoder l’exponentiation avec un seul témoin complet. Les puissances servent ensuite à contrôler les bits du codage d’un calcul déterministe. Une horloge fixe la base et le premier arrêt fixe la durée. Chaque calcul qui s’arrête détermine ainsi toutes ses coordonnées. La somme des carrés des équations en fait une seule en conservant exactement leurs solutions communes. [M1, p. 3–4, §1.1 ; p. 12, proposition 5.2 ; p. 15, proposition 6.1 ; p. 17, proposition 7.2 ; p. 20–21, §7.3].

**Conséquence sur la décision.** Il existe des entiers fixes $m,D\ge1$ pour lesquels aucun algorithme ne décide correctement, en s’arrêtant sur chaque entrée promise, si un polynôme entier $F$ en $m$ variables de degré total au plus $D$ possède un zéro naturel, même si on lui garantit qu’il en a au plus un. La preuve fixe un ensemble énumérable indécidable à un paramètre et spécialise $F_a(w)=P(a,w)$. Le nombre de variables et le degré restent bornés, tandis que la longueur en bits des coefficients peut croître avec $a$. Les valeurs numériques de $m,D$ et les coefficients du polynôme choisi ne sont pas donnés. La spécialisation est calculable une fois le code fini de $P$ fixé. [M1, p. 3, corollaire 1.2 ; p. 21, §8].

## Ce qui passe aux cycles du laboratoire

**Mécanisme du manuscrit.** Pour assembler des cas dont les domaines sont disjoints, le lemme 2.2 active un seul sélecteur $e_i$. Il impose $e_iF=0$ pour chaque équation locale $F=0$ du cas $i$, et $(1-e_i)z=0$ pour chaque variable $z$ propre à ce cas. Une branche inactive a donc une seule façon de remplir ses variables. Cette règle s’étend aux appels imbriqués. Pour composer des fonctions, chaque sortie intermédiaire et chacun de ses auxiliaires doivent être fixés par l’entrée. [M1, p. 4–5, lemme 2.2 ; p. 24, annexe B].

**Cycle 47 · Reconstruire un pivot.** Dans la preuve du laboratoire, éliminer une feuille revient à remplacer $(A\lor z)\land(B\lor\neg z)$ par $A\lor B$, où $z$ est privé et absent du reste de la formule. La preuve explique comment retrouver une valeur de $z$ à partir des autres variables. Si $A$ et $B$ sont tous deux vrais, les deux valeurs conviennent. [Démonstration du cycle 47, partie P](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0047.md)

**Transfert déduit.** Appliquons la règle des cas disjoints à cette étape. Si $A$ est vrai, choisir $z=0$. Si $A$ est faux et $B$ vrai, choisir $z=1$. Si tous deux sont faux, rejeter. La table suivante a été recalculée en essayant les deux valeurs du pivot pour chaque ligne.

| Valeur de $A$ | Valeur de $B$ | Valeurs admises de $z$ | Valeur retenue |
|---:|---:|---|---|
| 0 | 0 | aucune | aucune |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 |
| 1 | 1 | 0 ou 1 | 0 |

Pour une trace de contractions et une convention de signe fixées, rejouer les étapes à rebours choisit ainsi un seul prolongement sur les pivots éliminés pour chaque mot admis. Au moment de réintroduire un pivot, tous les arguments de $A$ et $B$ ont déjà une valeur. La règle certifie le choix du témoin. La dernière ligne montre exactement où se perdrait un modèle si l’on utilisait ce choix pour compter les affectations privées d’origine.

**Cycle 36 · Combien de modèles la projection retient-elle ?** La preuve locale donne $b_i=a_i$, fixe $a_1=x_2$ et $a_2=x_3$, et active le cycle d’implications $a_i\Rightarrow a_{i+1}$ quand $x_1=0$. Elle en déduit le support public $x_1\lor(x_2=x_3)$. On peut en déduire le nombre de prolongements du bloc pour chaque triplet fixé. Si $x_1=0$, le cycle force une valeur commune, d’où un prolongement lorsque les attaches coïncident et zéro sinon. Si $x_1=1$, il reste $k-2$ couples libres, d’où $2^{k-2}$ prolongements pour chacune des quatre paires d’attaches. À $k=3$, l’énumération des 64 affectations privées pour chacun des huit triplets, dans l’ordre de 000 à 111, redonne $(1,0,0,1,2,2,2,2)$. Ce calcul porte sur le bloc avant son raccord au contexte XOR. [Preuve du cycle 36, §1–2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0036.md)

**Verdict.** Le lemme 2.2 fournit un certificat déterministe pour le pas de résolution du cycle 47 et un critère pour distinguer support public et nombre de modèles au cycle 36. Le corollaire d’indécidabilité concerne des témoins naturels de taille non bornée. Pour passer à SAT, il manquerait notamment une borne polynomiale sur la longueur des certificats dans une traduction appropriée. Aucun niveau de cycle ni résultat sur P contre NP ne découle de cette lecture.

## Contrôles et portée

Lecture ciblée du texte paginé et des passages de preuve cités. Les énoncés, l’ordre des quantificateurs, les domaines, le degré, la règle des branches inactives et la spécialisation ont été vérifiés sur les pages PDF 2 à 5 et 21 rendues à 200 ppp. La contre-lecture a distingué « au plus un » de « exactement un » et confronté l’unicité d’un certificat choisi aux multiplicités des deux exemples booléens. Les deux énumérations figurant ci-dessus ont été exécutées. La descente elliptique de l’annexe A n’a pas été reproduite. L’index officiel signale la déclaration `OAI.SingleFold.main` dans `OAI/NumberTheory/SingleFold/Main.lean`. La vérification effectuée ici porte sur cette entrée d’index. Une compilation, par un tiers ou localement, et la correspondance détaillée entre la déclaration et les énoncés du PDF restent hors de ce contrôle. La contre-lecture est celle du même lecteur et aucun audit indépendant de cette fiche n’a été effectué.

## Liens Obsidian

- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-242/README.md`](../../../fiches/openai-math-242/README.md)
