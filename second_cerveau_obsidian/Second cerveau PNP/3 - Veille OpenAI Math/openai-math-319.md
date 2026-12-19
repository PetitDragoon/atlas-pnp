---
aliases:
  - "Famille 319 · Une construction impossible à hauteur deux, un pivot qui explique l’échec du détecteur du tore"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-319/README.md"
---

# Famille 319 · Une construction impossible à hauteur deux, un pivot qui explique l’échec du détecteur du tore

Statut — Appui local à CYC-0021 pour expliquer la perte du dernier vecteur du noyau d’incidence.  
Relevé — 2026-11-28  
Mots-clés — hauteur chromatique, génération finie, recollement, pivot, incidence des clauses  
Concepts — transfert, verification, borne
Repasse — 2026-12-03, GPT (repasse complète, lot 46)

## Questions et réponses

**Un spectre peut-il réussir tous les tests de finitude en hauteur deux tout en échappant à toute construction finie à partir du générateur fixé ?** Oui, pour tout nombre premier suffisamment grand. Le manuscrit construit un spectre de fp-type exactement deux pour lequel même les deux comparaisons de localisation attendues restent valables.

**Que manque-t-il au critère de fp-type deux pour la construction de Hahn–Wilson ?** Pour tout premier assez grand, le manuscrit produit un spectre connectif p-complet de fp-type exactement deux qui échappe à la sous-catégorie épaisse engendrée par la forme standard choisie de BP tronqué en hauteur deux.

**Pourquoi la clause impliquée sur les noms 1, 7 et 11 fait-elle disparaître le vecteur du détecteur ?** Seul le nom 11 appartient aux 25 auxiliaires que sélectionne le vecteur. Le produit scalaire de la nouvelle ligne avec ce vecteur vaut un, ce qui l’exclut du noyau.

## En mots simples

On part d’un objet et on se donne une liste précise d’opérations pour en fabriquer d’autres. On voudrait reconnaître les objets ainsi accessibles à l’aide d’un test de finitude. Les auteurs assemblent un objet qui réussit ce test. À mesure que l’on observe davantage de coefficients, le nombre de paires conservées dépasse la borne imposée par toute construction finie autorisée.

## Ce qui a débloqué

- **Familles** — construction, algébrisation
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Traduire la génération finie des spectres en une contrainte de croissance sur les noyaux d’opérateurs.
- **Sphère d’accueil** — algèbre
- **Outil** — Recollement par appariement du noyau et du conoyau sur les séries de Laurent. — ancrage : « La construction recolle des morceaux en appariant des directions du noyau et du conoyau d’un opérateur sur des séries de Laurent. »
- **Hypothèse qui rend l’outil applicable** — Choisir le premier assez grand pour satisfaire simultanément les deux inégalités sur l’entier impair de la construction. — ancrage : « Pour construire son opérateur, M1 choisit en outre un entier impair $M\ge81$ tel que $p>16M^2$ et $2\lfloor M/8\rfloor>p^{1/3}$. »
- **Forme d’obstacle levé** — Écarter à la fois toutes les tours finies et tous leurs rétractes par une seule borne de croissance. — ancrage : « Une borne en $O(N^{1/3})$ sur certains noyaux conjoints permet alors d’exclure toute tour finie et ses rétractes. »
- **Ce que l’outil ne donne pas** — Dans le transfert au détecteur, le test de rang suppose que la ligne à examiner est déjà connue.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

La conjecture de Hahn–Wilson demandait si un test de finitude permet de reconnaître tous les spectres que l’on peut construire en un nombre fini d’étapes à partir d’un générateur donné. À hauteur deux, la réponse de M1 est négative. Pour tout nombre premier $p$ suffisamment grand, il existe un spectre connectif et $p$-complet $X$ de fp-type **exactement deux** qui échappe à la sous-catégorie épaisse engendrée par la forme standard choisie de $BP\langle2\rangle^\wedge_p$. Les opérations autorisées sont les équivalences, les sommes finies, les décalages entiers, les suites de cofibre et les rétractes. Le même $X$ vérifie les deux comparaisons de localisation $L^f_2X\simeq L_2X$ et $L_{T(2)}X\simeq L_{K(2)}X$. [M1, p. 1, §1.1 et p. 2, théorème 1.1]

Le test global exige qu’après produit avec tout spectre fini $p$-local de type trois, les groupes d’homotopie soient finis et nuls sauf en un nombre fini de degrés. Le test analogue de type deux échoue pour $X$. La borne $p>8$ sert à comparer deux catégories. Pour construire son opérateur, M1 choisit en outre un entier impair $M\ge81$ tel que $p>16M^2$ et $2\lfloor M/8\rfloor>p^{1/3}$. La construction recolle des morceaux en appariant des directions du noyau et du conoyau d’un opérateur sur des séries de Laurent. À toute précision $N$ assez grande, elle conserve au moins $cN^\beta$ paires, avec $c>0$ et $\beta>1/3$. Une borne en $O(N^{1/3})$ sur certains noyaux conjoints permet alors d’exclure toute tour finie et ses rétractes. La précision $N$ compte des coefficients de séries. [M1, p. 3–4, §1.3, p. 32, (4.8), et p. 40–41, lemme 5.3.] [Manuscrit unique, OpenAI, 26 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Counterexamples-to-the-Hahn-Wilson-conjecture-at-height-two-September-26-2026/paper.pdf)

## Le pivot du manuscrit et la clause du laboratoire

**Fait de M1.** Comment savoir si une entrée de matrice crée un pivot ? Le lemme 4.5 traite une matrice triangulaire. Dans sa preuve, on isole une entrée de coin $c$ et on appelle $B$ le bloc restant après suppression de sa ligne et de sa colonne. Si rajouter seulement la ligne ou seulement la colonne conserve le rang de $B$, une unique valeur de $c$ conserve ce rang dans le bloc complet. Toute autre valeur l’augmente de un. La preuve écrit la ligne restante sous la forme $r=\rho B$ et la colonne sous la forme $u=B\eta$. La valeur exceptionnelle est $\rho B\eta$. Ces opérations sur les lignes et les colonnes valent sur tout corps et pour un bloc rectangulaire fini. [M1, p. 34, lemme 4.5 et démonstration]

**Fait du laboratoire.** Sur le tore tout ternaire de CYC-0021, la matrice binaire $A$ enregistre quels noms apparaissent dans chaque clause, indépendamment de leurs signes. Son noyau est engendré par l’indicatrice $h$ des 25 auxiliaires. La clause supplémentaire $(\neg1\lor7\lor11)$ est déjà impliquée par le fichier. Après son ajout, fixer les 25 auxiliaires à vrai satisfait encore les 251 clauses qui les touchent. Pourtant le détecteur ne propose plus ce domaine. [Démonstration de CYC-0021, témoin à une clause](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0021.md)

**Transfert et calcul.** On fait varier un seul coefficient de la nouvelle ligne d’incidence, celui du nom 11. Les noms 1 et 7 restent présents. Sur le fichier de 1 592 clauses et 71 noms, j’ai calculé par élimination sur $\mathbb F_2$ les rangs suivants. [Fichier DIMACS du tore](../../../laboratoire/07_EXPERIMENTS/CYC-0021/tore-ternaire.cnf)

| Matrice | Rang |
|---|---:|
| $B$, ancienne matrice privée de la colonne 11 | 70 |
| $B$ avec seulement la colonne 11 rétablie | 70 |
| $B$ avec seulement la nouvelle ligne sur les noms 1 et 7 | 70 |
| Bloc complet, coefficient du nom 11 égal à 0 | 70 |
| Bloc complet, coefficient du nom 11 égal à 1 | 71 |

Les trois premiers rangs vérifient l’hypothèse du calcul de coin. La valeur exceptionnelle est zéro. En effet, seule la coordonnée 11 des trois noms appartient au support de $h$. Le produit de la nouvelle ligne avec $h$ vaut donc précisément le coefficient du nom 11. Avec la clause réellement ajoutée, ce produit vaut un et le noyau devient nul. Le certificat signé et la découverte par incidence répondent ici à deux questions différentes. [Bilan du cycle et limite de la recherche par omission](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0021.md)

**Verdict.** Le calcul de coin du lemme 4.5 donne un contrôle exact de l’échec déjà constaté sur ce fichier. Il suppose la ligne à tester connue. Trouver plusieurs clauses qui cachent le domaine exige encore une règle de découverte. Le résultat chromatique porte sur la génération de spectres et ne donne aucune borne sur le temps de décision de SAT.

**Contrôles et portée.** Lecture ciblée du texte paginé, contre-lecture des quantificateurs, confrontation aux images PDF des p. 2, 4, 32 et 34, et recalcul des cinq rangs sur le DIMACS. Le recalcul porte sur l’incidence. Le certificat des 251 retraits provient du laboratoire. La présente lecture, menée par un seul lecteur, ne reproduit pas toute la preuve homotopique et ne constitue pas un audit indépendant. L’index Lean fourni à la révision citée ne répertorie pas M1. Aucune compilation locale pour M1.

## Travaux antérieurs employés

Liste établie d’après la bibliographie et les passages de démonstration de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Counterexamples-to-the-Hahn-Wilson-conjecture-at-height-two-September-26-2026/paper.pdf). Les repères entre crochets reprennent les entrées de la bibliographie. Les 22 travaux figurent dans [le relevé complet](../../../laboratoire/02_LITERATURE/hauteur-deux-generation-finie-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Yvette Amice, *Interpolation p-adique* | 1964 | [1] · Le lemme 4.2 adapte l’interpolation sur des suites bien réparties à l’action de groupe choisie. | à verser |
| Maria J. Asensio, Michel Van den Bergh, Freddy Van Oystaeyen, *A new algebraic approach to microlocalization of filtered rings* | 1989 | [3] · Le lemme 6.4 adapte la microlocalisation par anneaux de Rees tronqués et établit la platitude requise. | à verser |
| Manjul Bhargava, *The Factorial Function and Generalizations* | 2000 | [9] · Les ordres et les factorielles généralisées inspirent le choix des nœuds et la base de polynômes à valeurs entières. | à verser |
| J. Daniel Christensen, *Ideals in triangulated categories: phantoms, ghosts and skeleta* | 1998 | [11] · Le critère du §5 adapte le test des tours finies par des applications invisibles en homologie. | à verser |
| David Jongwon Lee et Piotr Pstrągowski, *The monochromatic Hahn–Wilson conjecture* | 2026 | [21] · La génération en hauteur un exclut un fp-type inférieur à deux. La classification locale s’applique ensuite au spectre localisé. | à verser |
| Mark Mahowald et Charles Rezk, *Brown–Comenetz duality and the Adams spectral sequence* | 1999 | [22] · La proposition 3.2 convertit la finitude totale après produit en fp-finitude pour la couverture connective. | à verser |
| Piotr Pstrągowski, *Chromatic homotopy theory is algebraic when p > n²+n+1* | 2021 | [27] · Le §7 emploie le corollaire 6.9 de la version v2 pour transporter l’objet et les triangles en hauteur deux sous la borne sur le premier. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-319/README.md`](../../../fiches/openai-math-319/README.md)
