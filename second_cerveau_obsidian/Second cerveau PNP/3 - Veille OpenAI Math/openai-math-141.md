---
aliases:
  - "Famille 141 · Compter les mots du bord qui n’ont aucun prolongement"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-141/README.md"
---

# Famille 141 · Compter les mots du bord qui n’ont aucun prolongement

Statut — Appui théorique à la vérification et à la localisation d’une omission dans CYC-0013.  
Relevé — 2026-11-28  
Mots-clés — quantification réelle, fibre vide, hiérarchie de comptage, parité gardée, mot manquant  
Concepts — bord_vide, comptage, oracles, recherche, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 28)

## Questions et réponses

**Comment vérifier qu’un choix de paramètres réels exclut tous les contre-exemples possibles ?** On code les contre-exemples par les zéros réels d’un polynôme non négatif. Une description courte doit désigner au moins un point, et aucun point qu’elle désigne ne doit admettre de contre-exemple. Ces deux vérifications conduisent à un niveau de comptage fixe.

**Comment encoder l’existence d’un mot visible admis par le candidat mais sans témoin privé ?** On quantifie existentiellement le mot x et universellement les privés z, avec T(x) vrai et F(x,z) faux pour tout z booléen. En quantification réelle, b(b−1)=0 restreint chaque bit à zéro ou un.

**Comment localiser le mot absent sous promesse d’omission unique par des comptes de préfixes ?** Vérifier le nombre de mots absents et d’intrus. Puis, pour chaque préfixe v du témoin, choisir zéro si la fibre des omissions de préfixe v0 a cardinal un, et un sinon.

## En mots simples

On cherche des paramètres pour lesquels aucun contre-exemple ne peut se produire. Une fois les paramètres fixés, les contre-exemples sont les solutions d’une équation. Il faut donc trouver des valeurs qui laissent cette équation sans solution. On peut les décrire en peu de place à condition de vérifier que la description désigne bien au moins un point.

## Ce qui a débloqué

- **Familles** — algébrisation, réduction
- **Sphère de départ** — logique et preuve
- **Transformation** — Remplacer le bloc universel par la vacuité d’une fibre de zéros réels, puis tester une description courte du paramètre.
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Coder les contre-exemples par les zéros d’un polynôme non négatif de degré au plus quatre. — ancrage : « Le lemme 6.1 construit en temps polynomial un polynôme non négatif \(Q(x,z)\) de degré au plus quatre. Pour **chaque** \(x\) fixé, un contre-exemple à \(\Phi(x,y)\) existe exactement lorsque \(Q(x,\cdot)\) possède un zéro réel. »
- **Hypothèse qui rend l’outil applicable** — La correspondance entre contre-exemple et zéro réel doit valoir pour chaque paramètre fixé. — ancrage : « Pour **chaque** \(x\) fixé, un contre-exemple à \(\Phi(x,y)\) existe exactement lorsque \(Q(x,\cdot)\) possède un zéro réel. »
- **Forme d’obstacle levé** — Écarter à la fois les descriptions vides et celles qui désignent un point admettant un contre-exemple. — ancrage : « Pour une description candidate, il faut vérifier à la fois qu’elle désigne au moins un point et qu’aucun point désigné n’admet de contre-exemple. »
- **Ce que l’outil ne donne pas** — Le décompte des appels avec oracle ne mesure pas leur temps d’exécution ordinaire.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

Existe-t-il un choix de paramètres réels qui satisfait une condition pour **toutes** les valeurs d’un second groupe de variables réelles ? Le manuscrit unique M1 (OpenAI, 4 octobre 2026) place la décision exacte dans un niveau fixe de la hiérarchie de comptage. Plus précisément, **il existe** un entier absolu \(j\) tel que **toute** phrase \(\exists x\in\mathbb R^r\,\forall y\in\mathbb R^s\;\Phi(x,y)\) du modèle se décide dans \(C_jP\). Les variables sont listées. La formule combine par ET, OU et NON des tests \(p=0\) et \(p>0\). Les polynômes sont donnés par des circuits acycliques à portes \(+, -, \times\), avec partage et constantes entières binaires signées. La taille \(N\) compte tous les bits de l’encodage. Le niveau est indépendant de \(N,r,s\), des degrés et des coefficients. Chaque niveau ajoute une machine à seuil de majorité stricte munie d’un oracle du niveau précédent. Pour le seul bloc existentiel, l’annexe donne explicitement \(\mathrm{ETR}\in C_{26}P\). [M1, p. 2, théorème 1.1, et p. 30, théorème A.1, PDF à la révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Existential-universal-real-sentences-in-the-counting-hierarchy-October-4-2026/etr-counting-hierarchy.pdf)

Le lemme 6.1 construit en temps polynomial un polynôme non négatif \(Q(x,z)\) de degré au plus quatre. Pour **chaque** \(x\) fixé, un contre-exemple à \(\Phi(x,y)\) existe exactement lorsque \(Q(x,\cdot)\) possède un zéro réel. On cherche donc une fibre vide. La preuve décrit les coordonnées d’un bon paramètre au moyen d’étiquettes de racines de longueur polynomiale. Pour une description candidate, il faut vérifier à la fois qu’elle désigne au moins un point et qu’aucun point désigné n’admet de contre-exemple. La première élimine les descriptions vides qui réussiraient le second test par vacuité. [M1, p. 16, proposition 4.1, p. 25, lemme 6.1, et p. 29, équations (6.15)–(6.16)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Existential-universal-real-sentences-in-the-counting-hierarchy-October-4-2026/etr-counting-hierarchy.pdf#page=29)

## Le problème du laboratoire

Pour une 3-CNF \(F(x,z)\), le cycle 13 connaît les \(k\) bits du bord \(x\). Son support \(R\) contient les mots qui ont au moins un prolongement privé \(z\). Le cycle cherche tous les modèles de parité gardée \(T\) qui coïncident avec \(R\) ou qui en diffèrent par un unique mot attendu et absent. Sa méthode projette les clauses dans un diagramme de décision, vérifie l’égalité exacte et restitue le mot en cas d’omission. Les diagrammes intermédiaires peuvent atteindre une taille exponentielle. [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0013/spec.md) · [Démonstration et coût de la projection](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md)

## Transfert et coût

Pour un candidat \(T\) fixé, l’existence d’une omission s’écrit \(\exists x\in\{0,1\}^k\,[T(x)\land\forall z\in\{0,1\}^h\;\neg F(x,z)]\), où \(h\) est le nombre de privés. La traduction vers M1 est polynomiale en la taille des clauses et du bord. Chaque bit réel vérifie \(b(b-1)=0\). On impose ces égalités à \(x\) et on les utilise comme prémisse de l’implication universelle sur \(z\). La parité se calcule par un circuit partagé de taille \(O(k)\), avec \(u\oplus v=u+v-2uv\) sur les bits. Le théorème 1.1 donne ainsi une décision avec oracle pour cette question.

**Le lemme 2.1 suffit déjà sur les bits.** Pour chaque préfixe \(v\), comptons les mots de \(T\setminus R\) commençant par \(v\), et appelons ce nombre \(D(v)\). Le premier appel au lemme, pour \(x\) fixé, teste si le nombre de prolongements privés est nul. Le second compte les mots du bord satisfaisant ce test et les conditions sur \(T\) et \(v\). Chaque mot compte une fois, quel que soit son nombre de prolongements. Dans la notation du manuscrit, \(D(v)\) appartient à \(\mathcal F_2\), le temps polynomial déterministe avec un oracle fixe de \(C_2P\). Le même raisonnement compte les intrus \(|R\setminus T|\). [M1, p. 4–5, définition de \(\mathcal F_a\) et lemme 2.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Existential-universal-real-sentences-in-the-counting-hierarchy-October-4-2026/etr-counting-hierarchy.pdf#page=5)

Le candidat est exact si les deux comptes sont nuls. Il a une omission unique si \(D(\varnothing)=1\) et le compte d’intrus est nul, avec \(\varnothing\) pour le préfixe vide. Dans ce cas, après le préfixe \(v\), le bit suivant est 0 si \(D(v0)=1\), et 1 sinon. Il suffit de deux comptes initiaux et d’au plus \(k\) comptes de préfixe par candidat. Les \(4k\) choix de garde, valeur active et phase peuvent tous être essayés. Cette borne porte sur des appels à des fonctions avec oracle. Elle ne mesure ni leur exécution en temps ordinaire ni un gain sur les diagrammes du laboratoire.

## Contrôle sur le bloc historique

J’ai énuméré les 16 mots du bord et toutes leurs affectations privées. Pour les 19 clauses du bloc historique, les \(16\cdot2^6=1\,024\) affectations donnent 12 mots distincts, aucun intrus et aucune omission. L’ajout des deux clauses historiques \((x_1\lor x_2\lor z_{18})\) et \((\neg z_{18}\lor x_3\lor x_4)\) porte le total à \(16\cdot2^7=2\,048\) affectations. Il reste 11 mots, aucun intrus et \(D(\varnothing)=D(0)=D(00)=D(000)=D(0000)=1\). On retrouve donc **0000** dans l’ordre du bord fourni. [Clauses d’origine, premières 19](../../../laboratoire/07_EXPERIMENTS/CYC-0012/contre-exemple-3-donnees.cnf) · [Résultats du cycle sur la variante](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0013-experience.md)

**Verdict.** Le lemme de comptage donne un vérificateur théorique du diagnostic de CYC-0013 et une recherche exacte du mot par préfixes. Son bénéfice en temps de calcul ordinaire reste indéterminé. J’ai confronté le texte paginé aux pages rendues 2, 5, 25 et 30 du PDF, vérifié l’ordre des quantificateurs, la portée du niveau 26 et le cas des intrus. L’index Lean fourni ne répertorie pas ce manuscrit. Le calcul local porte sur les deux petits blocs ci-dessus. L’audit indépendant de la preuve générale reste à faire.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où les auteurs emploient ces travaux. [M1, p. 34–35](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Existential-universal-real-sentences-in-the-counting-hierarchy-October-4-2026/etr-counting-hierarchy.pdf#page=34).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Eric Allender, Peter Bürgisser, Johan Kjeldgaard-Pedersen et Peter Bro Miltersen, *On the complexity of numerical analysis* | 2009 | M1, p. 2 et 4. Produits modulaires et reconstruction approchée du signe permettent de calculer avec des entiers trop grands pour être écrits. | à verser |
| Saugata Basu, Richard Pollack et Marie-Françoise Roy, *Algorithms in Real Algebraic Geometry* | 2006 | M1, p. 17, 21 et 27. Signes des dérivées pour distinguer les racines, points critiques et déformations pour échantillonner après spécialisation. | à verser |
| Richard Beigel, Nick Reingold et Daniel Spielman, *PP is closed under intersection* | 1995 | M1, p. 18. Les produits géométriques donnent une approximation rationnelle du signe dont on peut éliminer les dénominateurs positifs. | à verser |
| Eduardo Cattani, Alicia Dickenstein et Bernd Sturmfels, *Computing multidimensional residues* | 1996 | M1, p. 11 et 14. La formule de résidu et la reconstruction des coefficients à partir des traces rendent le calcul du déterminant implicite. | à verser |
| Mohamed Elkadi et Bernard Mourrain, *Symbolic-numeric methods for solving polynomial equations and applications* | 2005 | M1, p. 11. La propriété de bases duales du bézoutien intervient dans l’identité entre traces et résidus. | à verser |
| Günter Scheja et Uwe Storch, *Über Spurfunktionen bei vollständigen Durchschnitten* | 1975 | M1, p. 11. L’identité entre trace et résidu est établie sous la forme nécessaire aux coefficients arbitraires et aux zéros multiples. | à verser |
| Jacob T. Schwartz, *Fast probabilistic algorithms for verification of polynomial identities* | 1980 | M1, p. 17. L’évaluation polynomiale permet de distinguer de longues suites de signes par des empreintes courtes. | à verser |
| Klaus W. Wagner, *The complexity of combinatorial problems with succinct input representation* | 1986 | M1, p. 2. La définition de la hiérarchie fixe le modèle de décision et l’interprétation du niveau constant. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Représenter le vrai ou le faux après élimination de la dernière variable|Représenter le vrai ou le faux après élimination de la dernière variable]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Tester une preuve avec accès à une boîte noire|Tester une preuve avec accès à une boîte noire]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-141/README.md`](../../../fiches/openai-math-141/README.md)
