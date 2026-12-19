---
aliases:
  - "Famille 297 · Une seule classe de représentations suffit-elle à reconnaître les opérateurs compacts ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-297/README.md"
---

# Famille 297 · Une seule classe de représentations suffit-elle à reconnaître les opérateurs compacts ?

Statut — Appui local au cycle CYC-0018 sur le prolongement unique d’un réglage  
Relevé — 2026-11-28  
Mots-clés — problème de Naimark, états purs, prolongement unique, fibres, lampes équilibrées  
Concepts — restriction, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 43)

## Questions et réponses

**Une seule classe de représentations irréductibles suffit-elle à reconnaître l’algèbre des opérateurs compacts ?** Le manuscrit construit une algèbre unitaire de dimension infinie avec une seule classe, qui possède en outre une trace fidèle. Elle se distingue des compacts en dimension infinie par son unité et en dimension finie par sa dimension.

**Quelle hypothèse ensembliste ajoute le contre-exemple au problème de Naimark ?** Il est construit dans ZFC. L’algèbre est simple, unitaire, de dimension infinie, possède une trace fidèle et une seule classe unitaire de représentations irréductibles non nulles.

**Pourquoi peut-on oublier les fils internes d’un montage du cycle 18 sans changer ses poids ?** Une fois les entrées fixées, les clauses des portes et les clauses finales déterminent tous les fils et la seconde lampe. Chaque réglage a exactement un prolongement complet.

## En mots simples

On voudrait reconnaître une algèbre à partir des représentations irréductibles qu’elle admet. La construction choisit deux classes et les réunit à l’étape suivante. Chaque ancien état pur garde pourtant un seul prolongement, ce qui permet de suivre les états et de distinguer ceux qui étaient différents. En répétant ce passage, on obtient une seule classe dans une algèbre unitaire de dimension infinie.

## Ce qui a débloqué

- **Familles** — construction, invariants
- **Sphère de départ** — analyse
- **Transformation** — Adjoindre un unitaire qui réunit exactement deux classes choisies et préserve le prolongement unique des anciens états purs, puis itérer.
- **Sphère d’accueil** — analyse
- **Outil** — Adjonction unitaire qui conserve le prolongement unique des anciens états purs. — ancrage : « L’adjonction d’un opérateur unitaire donne à **chaque** ancien état pur un unique prolongement parmi tous les états. »
- **Hypothèse qui rend l’outil applicable** — Les projections isolant les deux états ont les mêmes traces à chaque rang, strictement décroissantes vers zéro. — ancrage : « Leurs traces coïncident à chaque rang et décroissent strictement vers zéro. »
- **Forme d’obstacle levé** — Il fallait réunir les deux classes choisies en préservant la distinction des autres classes. — ancrage : « Deux anciens états ont désormais des représentations équivalentes exactement lorsqu’elles l’étaient déjà ou qu’ils appartenaient aux deux classes choisies, une à chacun. »
- **Ce que l’outil ne donne pas** — Dans l’application finie, l’unicité du prolongement doit être établie avant d’oublier des fils.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le contre-exemple du manuscrit

Une représentation réalise les éléments d’une algèbre comme des opérateurs sur un espace de Hilbert. Elle est irréductible si elle est non nulle et ne préserve aucun sous-espace fermé autre que zéro et l’espace entier. Pour les opérateurs compacts, toutes les représentations irréductibles sont équivalentes par un changement unitaire de coordonnées. Naimark demandait si cette propriété suffisait à reconnaître leur algèbre.

**M1, seul manuscrit de la famille.** OpenAI construit dans ZFC une C*-algèbre complexe simple, unitaire, de dimension infinie, munie d’un état tracial fidèle, dont toutes les représentations irréductibles non nulles sont unitairement équivalentes. Pourtant, pour tout espace de Hilbert complexe $H$, cette algèbre diffère, à isomorphisme près, de celle des opérateurs compacts sur $H$. En effet, en dimension infinie l’identité n’est pas compacte, et en dimension finie l’algèbre des compacts est elle-même de dimension finie. Le manuscrit attribue déjà la conclusion d’existence à Tanaka et fournit une autre démonstration. [M1, p. 2, théorème 1.1 et historique] [Manuscrit du 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/naimark-counterexample-zfc.pdf)

La construction réunit deux classes choisies à la fois. Le théorème 4.1 part d’une algèbre unitaire à état tracial fidèle, sans représentation irréductible de dimension finie. Deux suites décroissantes de projections partent de l’identité et isolent deux états purs de classes distinctes. Leurs traces coïncident à chaque rang et décroissent strictement vers zéro. L’adjonction d’un opérateur unitaire donne à **chaque** ancien état pur un unique prolongement parmi tous les états. Deux anciens états ont désormais des représentations équivalentes exactement lorsqu’elles l’étaient déjà ou qu’ils appartenaient aux deux classes choisies, une à chacun. Les états de ces deux classes restent distinguables par leur restriction. La récurrence finale a pour longueur le cardinal successeur de celui du continu. Cette longueur décrit la construction d’un objet infini, sans paramètre de taille d’entrée algorithmique. [M1, p. 12, théorème 4.1 et p. 21–22, preuve du théorème 1.1]

## Le lemme qui s’applique aux deux lampes

**Fait du manuscrit.** Dans une inclusion unitale d’algèbres $B\subseteq C$, considérons une suite décroissante de projections appartenant à $B$. Si, parmi tous les états de $C$, un seul état $H$ vaut 1 sur chacune de ces projections, alors elles isolent aussi sa restriction à $B$. Tout prolongement de cette restriction doit encore valoir 1 sur chacune et coïncide donc avec $H$. L’hypothèse d’isolement se vérifie dans la grande algèbre. [M1, p. 4, lemme 2.3]

**Fait du laboratoire.** Pour toute formule source à $n$ variables déclarées, le montage du cycle 18 offre une seconde entrée libre $U$. Chaque réglage des $n+1$ bits détermine tous les fils. Les clauses de chaque porte imposent sa sortie dans les deux sens, puis les clauses finales imposent la seconde lampe $V$. Cette preuve d’un prolongement unique permet aux agents de compter les réglages sans surcompter les fils cachés. [Preuve de la bijection de CYC-0018](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Transfert.** Prenons pour $C$ les fonctions complexes sur l’ensemble fini des modèles complets du montage et pour $B$ celles qui dépendent uniquement des entrées visibles $(x,U)$. Un état est ici une distribution de probabilité, et une projection est l’indicatrice d’un ensemble de modèles. Pour une entrée fixée, retenons successivement les modèles qui ont le bon premier bit, puis les deux premiers, et ainsi de suite. Le dernier ensemble est répété pour former une suite décroissante. La preuve des portes garantit que ce dernier ensemble contient un seul modèle. La seule distribution donnant probabilité 1 à tous ces tests est donc la masse concentrée sur ce modèle. Le lemme 2.3 s’applique aussi si l’on garde, en plus des entrées, un sous-ensemble quelconque des fils cachés. Chaque réglage des entrées compte toujours une seule fois après cet oubli partiel. Le lemme justifie ce passage une fois les fibres uniques établies. Il ne détermine pas leur taille à partir de clauses quelconques.

**Contrôle sur les clauses.** J’ai énuméré les $2^9=512$ affectations des neuf variables de chacun de deux montages de 14 clauses produits par le générateur du cycle. Pour la source $(a)\land(b)\land(c)\land(a)$, chacun des 16 réglages de $(a,b,c,U)$ a exactement un prolongement. Les effectifs observés pour $(U,V)$ dans l’ordre 00, 01, 10, 11 sont $(1,7,7,1)$. En remplaçant la dernière clause par $(\neg a)$, les 16 fibres d’entrée restent de taille un et les effectifs deviennent $(0,8,8,0)$. Oublier les entrées et garder seulement les lampes peut donc réunir huit modèles dans une même fibre, même si chaque lampe est équilibrée. [Générateur des deux montages](../../../laboratoire/07_EXPERIMENTS/CYC-0018/lampes.py)

**Verdict.** Le lemme 2.3 éclaire une étape précise du comptage de CYC-0018, la conservation du poids un quand on oublie des fils déterminés par les entrées. L’existence d’un décideur polynomial de la coïncidence des lampes sur tous les montages promis reste ouverte. [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Bilan du cycle]]

**Portée de la vérification.** Lecture ciblée du texte paginé, en particulier de l’introduction, des énoncés 2.3, 4.1, 5.5 et 5.6 et de la construction finale. Pages PDF 2, 4 et 12 examinées en image à 200 dpi. La contre-lecture a vérifié le sens de l’implication du lemme 2.3 et la différence entre égalité des états et équivalence de leurs représentations. Le calcul fini porte sur les deux montages indiqués. L’index Lean fourni ne contient aucune entrée au nom de Naimark. Cette lecture individuelle ne comporte ni compilation Lean, ni audit indépendant de la preuve analytique.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/naimark-counterexample-zfc.pdf) et les passages où la démonstration emploie ces travaux. Les numéros de page renvoient au manuscrit citant.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Charles Akemann, Simon Wassermann, Nik Weaver, [*Pure states on free group C∗-algebras*](<https://doi.org/10.1017/S0017089509990383>) | 2010 | [M1, réf. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/naimark-counterexample-zfc.pdf#page=20) — Restriction pure à une sous-algèbre séparable dans l’itération, p. 20. | à verser |
| Charles Akemann et Nik Weaver, [*Consistency of a counterexample to Naimark’s problem*](<https://doi.org/10.1073/pnas.0401489101>) | 2004 | [M1, réf. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/naimark-counterexample-zfc.pdf#page=6) — Excision croisée séparant deux états purs inéquivalents, p. 6. | à verser |
| Charles A. Akemann, Joel Anderson, Gert K. Pedersen, [*Excising states of C∗-algebras*](<https://doi.org/10.4153/CJM-1986-063-7>) | 1986 | [M1, réf. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/naimark-counterexample-zfc.pdf#page=5) — Excision d’un état pur par un filet décroissant, p. 5. | à verser |
| Étienne F. Blanchard et Kenneth J. Dykema, [*Embeddings of reduced free products of operator algebras*](<https://doi.org/10.2140/pjm.2001.199.1>) | 2001 | [M1, réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/naimark-counterexample-zfc.pdf#page=8) — Espérances et représentations fidèles du produit libre amalgamé réduit, p. 8. | à verser |
| Daniel Calderón et Ilijas Farah, [*Can you take Akemann–Weaver’s ♢ℵ1 away?*](<https://arxiv.org/abs/2006.06886>) | 2023 | [M1, réf. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/naimark-counterexample-zfc.pdf#page=3) — Stratégie par sous-algèbres séparables déterminantes et amalgamation à prolongement unique, p. 3. | à verser |
| Richard V. Kadison, [*Irreducible operator algebras*](<https://doi.org/10.1073/pnas.43.3.273>) | 1957 | [M1, réf. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/naimark-counterexample-zfc.pdf#page=4) — Transitivité dans une représentation irréductible pour prescrire l’action sur un espace fini, p. 4. | à verser |
| Akitaka Kishimoto, Narutaka Ozawa, Shôichirô Sakai, [*Homogeneity of the pure state space of a separable C∗-algebra*](<https://doi.org/10.4153/CMB-2003-038-3>) | 2003 | [M1, réf. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/naimark-counterexample-zfc.pdf#page=21) — Automorphisme transportant deux états purs de même noyau, p. 21. | à verser |
| Som A. Naimpally et James F. Peters, *Preservation of continuity* | 2013 | [M1, réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/naimark-counterexample-zfc.pdf#page=14) — Convergence uniforme d’un filet monotone sur un compact, p. 14. | à verser |
| Yoshimichi Ueda, [*A relationship between HNN extensions and amalgamated free products in operator algebras*](<https://arxiv.org/abs/math/0601706>) | 2008 | [M1, réf. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/naimark-counterexample-zfc.pdf#page=8) — Construction de l’extension réduite comme coin d’un produit libre amalgamé, p. 8. | à verser |
| Yoshimichi Ueda, [*Remarks on HNN extensions in operator algebras*](<https://doi.org/10.1215/ijm/1254143997>) | 2008 | [M1, réf. 12](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Naimarks-problem-in-ZFC-September-24-2026/naimark-counterexample-zfc.pdf#page=8) — Réalisation de l’adjonction unitaire par le produit libre amalgamé, p. 8. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-297/README.md`](../../../fiches/openai-math-297/README.md)
