---
aliases:
  - "Famille 299 · Le critère de Kirchberg–Rørdam et un certificat de contradiction entre deux gardes"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-299/README.md"
---

# Famille 299 · Le critère de Kirchberg–Rørdam et un certificat de contradiction entre deux gardes

Statut — Lecture ciblée. Appui local au certificat de CYC-0028.  
Relevé — 2026-11-28  
Mots-clés — algèbres de suites centrales, caractères, algèbre de Jiang–Su, certificat d’incompatibilité, parité  
Concepts — transfert, verification, restriction
Repasse — 2026-12-02, GPT (repasse complète, lot 44)

## Questions et réponses

**Comment savoir si ajouter un facteur à une algèbre d’opérateurs laisse sa structure intacte ?** Il suffit ici de déterminer si les suites qui commutent asymptotiquement avec tous les opérateurs admettent un caractère. En l’absence de caractère, la preuve construit dans l’algèbre de ces suites une image unitaire de l’algèbre de chute de dimension. Cette image vérifie le critère d’absorption [M1, p. 19, preuve du théorème 1.1].

**Où doit-on chercher les caractères pour détecter l’absorption de Jiang–Su ?** Dans l’algèbre des suites centrales en norme associée à un ultrafiltre libre. Pour une C*-algèbre séparable unitaire non nulle, l’absence de caractères y caractérise l’absorption.

**Que certifie l’argument de norme sur les deux gardes de CYC-0028 ?** Une fois le sous-ensemble de clauses repéré, il exclut que les deux gardes soient simultanément fausses et prouve ainsi leur disjonction. La recherche des clauses dans une entrée quelconque demeure séparée de cette vérification.

## En mots simples

On aimerait savoir si l’ajout d’un facteur change une algèbre. Pour le voir, on examine des suites qui finissent par commuter, à une erreur près, avec chaque élément fixé. Une façon de les évaluer par des nombres tout en respectant les opérations empêche l’absorption. En son absence, on peut construire à l’intérieur des suites un témoin qui garantit l’absorption.

## Ce qui a débloqué

- **Familles** — construction, réduction
- **Sphère de départ** — analyse
- **Sphère d’accueil** — analyse
- **Outil** — Construire une image unitaire de l’algèbre de chute de dimension parmi les suites centrales. — ancrage : « En l’absence de caractère, la preuve construit dans l’algèbre de ces suites une image unitaire de l’algèbre de chute de dimension. »
- **Hypothèse qui rend l’outil applicable** — L’étape tensorielle finie requiert une algèbre unitaire non nulle sans caractères. — ancrage : « L’étape finie vaut pour toute $C^*$-algèbre complexe $D$ non nulle, unitaire et sans caractères, même non séparable. »
- **Forme d’obstacle levé** — Il fallait détecter l’absorption à partir d’une propriété des suites centrales. — ancrage : « Pour une C*-algèbre séparable unitaire non nulle, l’absence de caractères y caractérise l’absorption. »
- **Ce que l’outil ne donne pas** — Le certificat booléen se vérifie après identification des clauses.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Pour une algèbre d’opérateurs $A$, *absorber* l’algèbre de Jiang–Su $\mathcal Z$ signifie que l’ajout de ce facteur par produit tensoriel minimal donne une algèbre isomorphe à $A$. Le manuscrit unique de la famille caractérise cette propriété à l’aide des suites centrales. Pour un ultrafiltre libre $\omega$ sur $\mathbb N$, $F_\omega(A)$ est formée des classes de suites bornées qui commutent asymptotiquement en norme, suivant $\omega$, avec chaque élément de $A$. Deux suites représentent la même classe si la norme de leur différence tend vers zéro suivant $\omega$. Un caractère est un $*$-homomorphisme non nul vers $\mathbb C$.

Pour **toute** $C^*$-algèbre complexe $A$ non nulle, unitaire et séparable, et pour **tout** tel $\omega$, $A\cong A\otimes_{\min}\mathcal Z$ si et seulement si $F_\omega(A)$ n’a aucun caractère. La simplicité et la nucléarité de $A$ ne figurent pas parmi les hypothèses. L’entrée est une algèbre abstraite et l’énoncé ne fixe aucune taille d’encodage fini. [M1, p. 1, théorème 1.1, et p. 19, démonstration]. [Manuscrit du 25 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kirchberg-Rordam-character-criterion-September-25-2026/paper.pdf)

L’étape finie vaut pour toute $C^*$-algèbre complexe $D$ non nulle, unitaire et sans caractères, même non séparable. Il existe un entier $m\geq 1$, dépendant de $D$, et un $*$-homomorphisme unitaire de $I(2,3)$ vers $D^{\otimes_{\max}m}$. L’algèbre $I(2,3)$ a des fibres matricielles de tailles 2 et 3 aux extrémités d’un intervalle, et 6 à l’intérieur. Même si le morphisme a un noyau, son image reste sans caractères. Lorsque $D$ est aussi séparable, sa puissance tensorielle **minimale infinie**, obtenue en passant d’un étage au suivant par $x\mapsto x\otimes 1_D$, absorbe $\mathcal Z$ et en contient une copie de même unité. [M1, p. 2, théorème 1.2 et corollaire 1.3, pp. 19–20, démonstrations].

## Le mécanisme réutilisable

Pour ramener l’absence de caractères à une sous-algèbre séparable de même unité, la preuve du lemme 6.1 exhibe une somme finie $S=\sum_{i=1}^{r} h_i[b_i,c_i]k_i$ telle que $\lVert 1-S\rVert<1$. Ici $b_i,c_i$ sont autoadjoints et $[b,c]=bc-cb$. Un caractère devrait annuler chaque commutateur, donc envoyer $1-S$ sur $1$. C’est impossible puisqu’un caractère ne peut augmenter la norme. La partie transportable consiste à combiner des défauts qui s’annuleraient tous sur un témoin admissible, puis à vérifier que leur combinaison reste partout à distance strictement inférieure à un de l’unité. [M1, p. 19, lemme 6.1, argument attribué à Kirchberg et Rørdam].

## Le témoin du laboratoire

Sur le tore à 1 605 clauses de CYC-0028, les deux gardes $p,q$ ne peuvent être fausses ensemble. À $p=q=0$, quatre clauses binaires imposent $x=y$ et $u\ne v$. Huit clauses ternaires imposent $t=x\oplus y$ et $t=u\oplus v$, où $\oplus$ désigne l’addition modulo deux. Les premières règles forcent ainsi les deux sorties de parité à être différentes et les suivantes les identifient à la même variable $t$. Les agents avaient démontré que leur sonde, limitée au résidu binaire après propagation, manquait la conséquence $p\lor q$. [Rapport de CYC-0028](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0028.md) · [Construction du témoin, § 7](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0028.md)

## Transfert et calcul

Dans l’algèbre des fonctions complexes sur les 32 réglages de $(x,y,u,v,t)$, l’évaluation en un réglage joue le rôle du caractère. Les commutateurs de cette algèbre commutative sont nuls. On les remplace, pour **l’argument de norme**, par les indicatrices de violation des quatre règles. Dans l’ordre ci-dessus, elles valent

$$
d_1=x\oplus y,\qquad d_2=1\oplus u\oplus v,\qquad
d_3=t\oplus x\oplus y,\qquad d_4=t\oplus u\oplus v .
$$

Leur XOR vaut toujours 1, car chaque variable apparaît deux fois. Leur somme **ordinaire** vaut donc 1 ou 3. En posant $S=(d_1+d_2+d_3+d_4)/2$, on obtient exactement $\lVert 1-S\rVert_\infty=1/2<1$. Un réglage satisfaisant donnerait $S=0$ et porterait cette distance à 1. Le certificat exclut donc $p=q=0$ à partir des douze clauses repérées, indépendamment des autres clauses du tore.

Le calcul direct sur le fichier DIMACS, avec $p=72$, $q=73$ et les cinq variables numérotées de 74 à 78, retrouve 16 réglages violant une clause et 16 en violant trois. Chaque groupe encodant une règle contribue au plus une violation. En gardant seulement les quatre clauses binaires résiduelles, huit réglages les satisfont toutes et $\lVert 1-(d_1+d_2)/2\rVert_\infty=1$. L’inégalité stricte distingue donc exactement les deux situations de ce test. [Fichier du témoin à 1 605 clauses](../../../laboratoire/07_EXPERIMENTS/CYC-0028/tore-1605.cnf)

**Verdict.** L’argument de norme donne un certificat vérifiable de la conséquence $p\lor q$ déjà établie par CYC-0028, une fois les clauses concernées identifiées. La reconnaissance automatique de ces clauses dans une entrée arbitraire et le coût d’une telle recherche restent ouverts dans cette comparaison.

## Portée de la vérification

Lecture du texte paginé du manuscrit, en particulier des constructions des §§ 4–6. Contrôle sur les images des pages PDF 1, 2 et 19 des quantificateurs, des produits tensoriels et du seuil strict. Contre-lecture du cas où le morphisme fini a un noyau et recalcul exhaustif des 32 valeurs à partir des clauses. L’index de formalisation répertorie la déclaration Lean `OAI.KirchbergRordam.character_criterion` dans `OAI/Analysis/CharacterCriterion/Main.lean`. La consultation de l’index n’atteste ni une compilation observée ici ni une formalisation du transfert booléen. Cette fiche a été relue par son auteur et n’a pas reçu d’audit indépendant. [Index officiel à la révision du manuscrit](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kirchberg-Rordam-character-criterion-September-25-2026/paper.pdf) et les passages où il emploie ces travaux.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Marius Dadarlat et Andrew S. Toms, [*Z-stability and infinite tensor powers of C∗-algebras*](<https://doi.org/10.1016/j.aim.2008.07.002>) | 2009 | [M1, réf. DT, p. 20](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kirchberg-Rordam-character-criterion-September-25-2026/paper.pdf#page=20). Le théorème 1.1 donne l’absorption dans la puissance tensorielle minimale infinie une fois la sous-algèbre sans caractères construite. | à verser |
| Xinhui Jiang et Hongbing Su, [*On a simple unital projectionless C∗-algebra*](<https://doi.org/10.1353/ajm.1999.0012>) | 1999 | [M1, réf. JS, p. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kirchberg-Rordam-character-criterion-September-25-2026/paper.pdf#page=1). Définit l’algèbre absorbée dans le théorème. | à verser |
| Eberhard Kirchberg et Mikael Rørdam, [*When central sequence C∗-algebras have characters*](<https://arxiv.org/abs/1409.1395v2>) | 2015 | [M1, réf. KR, p. 4–5, 19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kirchberg-Rordam-character-criterion-September-25-2026/paper.pdf#page=4). Le critère de sous-algèbre et la réindexation des copies commutantes ramènent l’absorption à un plongement dans les suites centrales. Le lemme 3.5 fournit la réduction séparable. | à verser |
| OpenAI, [*Nuclear dimension and Jiang–Su stability without elementary subquotients*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nuclear-dimension-and-Jiang-Su-stability-without-elementary-subquotients-September-23-2026/paper.pdf>) | 2026 | [M1, réf. OAI, p. 2, 4, 12](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kirchberg-Rordam-character-criterion-September-25-2026/paper.pdf#page=2). Le théorème 1.4 fournit deux éléments positifs pleins et orthogonaux dans une puissance finie. Le lemme 9.3 place des copies commutantes dans les suites centrales. | [[3 - Veille OpenAI Math/openai-math-291\|Famille 291]] |
| Leonel Robert et Mikael Rørdam, [*Divisibility properties for C∗-algebras*](<https://doi.org/10.1112/plms/pds082>) | 2013 | [M1, réf. RR, p. 18](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kirchberg-Rordam-character-criterion-September-25-2026/paper.pdf#page=18). Le lemme 6.1(i) inspire la comparaison par divisibilité tensorielle que le manuscrit vérifie pour le produit maximal. | à verser |
| Mikael Rørdam et Wilhelm Winter, [*The Jiang–Su algebra revisited*](<https://web.math.ku.dk/~rordam/manus/jiang-su-revisited.pdf>) | 2010 | [M1, réf. RW, p. 3–6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kirchberg-Rordam-character-criterion-September-25-2026/paper.pdf#page=3). Les propositions 2.5 et 5.1 relient les applications d’ordre zéro à un morphisme unitaire depuis l’algèbre de chute de dimension. | à verser |
| Wilhelm Winter et Joachim Zacharias, [*Completely positive maps of order zero*](<https://www.uni-muenster.de/FB10/mjm/vol_2/mjm_vol_2_14.pdf>) | 2009 | [M1, réf. WZ, p. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kirchberg-Rordam-character-criterion-September-25-2026/paper.pdf#page=3). Le corollaire 4.1 identifie les applications d’ordre zéro sur les matrices aux morphismes issus du cône. | à verser |
| Andrew S. Toms et Wilhelm Winter, [*Strongly self-absorbing C∗-algebras*](<https://doi.org/10.1090/S0002-9947-07-04173-6>) | 2007 | [M1, réf. TW, p. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kirchberg-Rordam-character-criterion-September-25-2026/paper.pdf#page=1). Donne le cadre des algèbres fortement auto-absorbantes dans lequel la preuve détecte l’absorption par des copies centrales. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-299/README.md`](../../../fiches/openai-math-299/README.md)
