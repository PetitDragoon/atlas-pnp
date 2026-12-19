---
aliases:
  - "Famille 305 · Disques en dimension quatre et quota de deux lampes"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-305/README.md"
---

# Famille 305 · Disques en dimension quatre et quota de deux lampes

Statut — Appui local à CYC-0035, affirmation C-281  
Relevé — 2026-11-28  
Mots-clés — plongement de disques, conjecture de Wall, produit tensoriel, triplets de clauses, quota signé  
Concepts — transfert, comptage, restriction
Repasse — 2026-12-02, GPT (repasse complète, lot 44)

## Questions et réponses

**Peut-on garder les mêmes cercles au bord et supprimer tous les croisements des disques quand leurs nombres d’intersection le permettent ?** Le premier manuscrit construit un bord pour lequel c’est impossible, même en laissant libres les cadrages des nouveaux disques. La preuve choisit cinq blocs et suppose que les cercles prescrits bordent des disques plongés, localement plats et deux à deux disjoints. Des disques disjoints imposeraient des relations incompatibles entre les termes mixtes de trois blocs. [M1, p. 39–46, § 6 et p. 47, preuve du théorème 1.1].

**Les conditions d’intersection avec des sphères duales garantissent-elles des disques disjoints ayant les cercles prescrits ?** Le premier manuscrit construit une variété de dimension quatre où les conditions algébriques sont remplies et où ces cercles ne bordent aucune famille de disques propres plongés, localement plats et deux à deux disjoints.

**Pourquoi le compteur peut-il rejeter dès la troisième lampe à valeur interdite ?** Lorsque chaque triple de lampes marquées porte une clause à polarités cohérentes, trois valeurs interdites falsifient la clause de ce triple. Avec huit lampes marquées, seuls 37 réglages en ont au plus deux.

## En mots simples

On cherche à tendre des disques sur des cercles donnés sans qu’ils se coupent. Les nombres obtenus en comptant les intersections avec leur signe satisfont toutes les conditions demandées. Ils laissent pourtant échapper une contrainte qui porte sur trois morceaux à la fois. Dans l’exemple construit, des disques disjoints aux bords prescrits obligeraient un même produit à s’annuler et à rester non nul. Changer les disques à l’intérieur ne résout donc pas le problème.

## Ce qui a débloqué

- **Familles** — algébrisation, contradiction
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — algèbre
- **Outil** — Conserver les produits mixtes de trois blocs dans les identités imposées par un remplissage. — ancrage : « Des disques disjoints imposeraient des relations incompatibles entre les termes mixtes de trois blocs. »
- **Hypothèse qui rend l’outil applicable** — La contradiction porte sur la construction à cinq blocs et sur un remplissage des cercles par des disques disjoints localement plats. — ancrage : « La preuve choisit cinq blocs et suppose que les cercles prescrits bordent des disques plongés, localement plats et deux à deux disjoints. »
- **Forme d’obstacle levé** — Il fallait exhiber une incompatibilité qui subsiste quand seuls les cercles du bord sont imposés. — ancrage : « Malgré cela, aucune famille de disques propres, plongés, localement plats et deux à deux disjoints ne borde ces cercles, même en laissant libres le cadrage et les classes d’homotopie des disques cherchés. »
- **Ce que l’outil ne donne pas** — Dans la traduction par clauses, un triplet absent peut rendre admissibles des mots que le quota rejetterait.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Deux lemmes de cette famille expliquent pourquoi le compteur des agents peut écarter un réglage dès qu’une troisième lampe prend sa valeur interdite. L’argument s’applique quand **tous** les triplets de lampes marquées portent une clause et que chaque lampe garde le même signe dans toutes ses occurrences. Il intervient bien avant la conclusion topologique des manuscrits.

## Ce que démontrent les manuscrits

**M1 · Fixer les seuls cercles.** En dimension quatre, un disque immergé peut se recouper ou rencontrer un autre disque. Peut-on remplacer plusieurs disques par des disques sans ces intersections si les conditions algébriques de dualité sont remplies ? M1 construit une variété lisse compacte, connexe et orientée de dimension quatre à bord non vide, et une famille finie de \(k\ge1\) disques propres génériquement immergés \(f_i\) à cercles de bord plongés et disjoints. Ils admettent des sphères duales cadrées \(g_i\). Pour tous \(i,j\), l’intersection équivariante \(\lambda(f_i,g_j)\) vaut l’unité pour \(i=j\) et zéro sinon. De plus \(\lambda(g_i,g_j)=0\) et l’auto-intersection réduite \(\widetilde\mu(g_i)=0\). Malgré cela, aucune famille de disques propres, plongés, localement plats et deux à deux disjoints ne borde ces cercles, même en laissant libres le cadrage et les classes d’homotopie des disques cherchés. M1 en déduit que le groupe libre à deux générateurs et tout groupe qui le contient comme sous-groupe échouent à la condition de Freedman–Quinn dite de « bon groupe ». [M1, p. 3, théorème 1.1 et p. 4, corollaire 1.2] [PDF de M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-boundary-only-obstruction-to-four-dimensional-disk-embedding-September-24-2026/paper.pdf)

**M2 · Garder les cadrages et les termes mixtes.** M2 construit lui aussi un contre-exemple avec \(k\ge1\) disques et les mêmes égalités de dualité. Son théorème exclut les remplacements ayant les mêmes applications au bord **et** les cadrages normaux induits, quelle que soit leur classe d’homotopie. L’existence d’un remplacement produirait deux paramétrages formels de tangentes centrales injectives et complémentaires. Sur un corps de caractéristique zéro, avec \(m\ge5\) blocs actifs et des potentiels algébriques séparés par bloc, le théorème 3.1 exclut que ces paramétrages satisfassent simultanément les deux identités d’annulation des potentiels et les deux appartenances aux idéaux de gradients pour **chaque** triplet d’indices actifs distincts. Les paramètres \(t_i\) vérifient \(t_i^2=0\), mais les produits d’indices distincts subsistent dans l’anneau de paramètres. Le passage par les idéaux eux-mêmes conserve cette information. [M2, p. 2, théorème 1.1 et p. 16, théorème 3.1] [PDF de M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-marked-tensor-obstruction-to-four-dimensional-disk-embedding-September-24-2026/paper.pdf)

**M3 · La question de Wall.** La dualité de Poincaré est une condition nécessaire sur le groupe fondamental d’une variété fermée asphérique, c’est-à-dire dont le revêtement universel est contractile. M3 construit un groupe \(G\) de présentation finie qui possède déjà un espace classifiant fini, un complexe de Poincaré orienté de dimension quatre. Sa cohomologie \(H^i(G;\mathbb ZG)\) est nulle pour \(i\ne4\) et vaut \(\mathbb Z\) en degré quatre, avec action à droite triviale. Pourtant, aucune variété topologique fermée asphérique de dimension quatre n’a \(G\) pour groupe fondamental. L’argument reprend la construction marquée et le théorème tensoriel de M2. Un modèle de variété pour le complexe obtenu par réflexion donnerait un remplissage interdit d’une chambre avec son marquage au bord. Cet exemple suffit à réfuter la conjecture universelle en dimension quatre. [M3, p. 1–2, théorème 1.1 et p. 4, proposition 2.1] [PDF de M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-PD4-group-without-an-aspherical-manifold-model-September-24-2026/paper.pdf)

## L’étape du cycle 35 que l’on peut retrouver

**Fait du laboratoire.** Sur un cercle d’ordre donné, avec \(n\ge5\) lampes et des clauses ternaires explicites, C-281 reconnaît après dédoublonnage le bloc formé des \(\binom r3\) triplets de \(r\ge3\) lampes marquées, à polarités cohérentes. Une valeur est dite interdite à une lampe si elle rend son littéral faux. La programmation dynamique retient combien de lampes marquées ont déjà pris cette valeur, soit zéro, une ou deux, en plus de l’information nécessaire pour fermer le cercle. [C-281](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-281) · [Rapport du cycle 35](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0035.md)

**Inférence de transfert.** Pour chaque lampe marquée, prenons un espace à deux vecteurs de base, un par valeur. Soit \(P_i\) le projecteur qui conserve la valeur rendant le littéral faux et envoie l’autre sur zéro. Sur le vecteur de base d’une affectation, \(P_iP_jP_k\) conserve le vecteur exactement lorsque la clause de ce triplet échoue. Les solutions du bloc engendrent donc l’intersection des noyaux de ces produits. M1 donne cette intersection pour des opérateurs agissant chacun sur son propre facteur. M2 en explicite l’argument de support. Si trois facteurs sont hors de leur noyau dans un mot de base, le produit correspondant conserve ce mot. S’il y en a au plus deux, tous les produits triples l’annulent. Les lampes non marquées peuvent rester dans le facteur passif du lemme de M1. C’est la règle d’arrêt de C-281. Le seuil de cinq du théorème d’obstruction de M2 ne s’applique pas à ce lemme. [M1, p. 42, lemme 6.4, équation (6.12)] [M2, p. 21, lemme 3.7]

**Calcul et limite.** Sur les huit lampes impaires d’un cercle de seize, les 56 clauses positives complètes admettent \(1+8+\binom82=37\) réglages des huit lampes marquées avant les contraintes du cercle. J’ai énuméré les \(2^{16}=65\,536\) mots entiers. Parmi eux, 2 206 évitent trois bits consécutifs égaux, jonction comprise. Sur chacun, le test des 56 clauses et le quota donnent le même verdict, avec 205 mots acceptés. Retirer la seule clause sur les lampes 1, 3 et 5 porte le total à 209. Par exemple, le mot \(\texttt{0101001010101010}\) a précisément ces trois zéros parmi les positions impaires. Le compteur du cycle reste donc nécessaire pour intégrer le cercle, et le raccourci par quota exige tous les triplets avec une cible cohérente. [Banc du cycle 35](../../../laboratoire/07_EXPERIMENTS/CYC-0035/essai.py)

**Verdict.** Les lemmes de noyaux de M1 et M2 donnent une justification algébrique exacte du quota déjà établi en C-281. Ils n’apportent ni gain de complexité mesuré ni conclusion générale sur SAT. Les théorèmes topologiques portent sur des objets finis construits pour réfuter des assertions universelles, sans borne de temps en fonction de la taille d’une formule.

**Contrôles et portée.** Lecture ciblée des textes paginés de M1 (48 pages), M2 (53) et M3 (32), avec vérification sur les images de M1 p. 3 et 42, M2 p. 2, 16 et 21, M3 p. 1–2. La contre-lecture a distingué le cadrage en sortie, le seuil du théorème et celui du lemme, puis testé la perte d’un triplet sur le témoin du laboratoire. Les trois PDF sont ceux de la révision figée utilisée dans leurs liens. Aucun des trois titres ne figure dans l’index Lean fourni. Aucune compilation locale ni reproduction intégrale des preuves topologiques. Le même lecteur a effectué les trois passes et le recomptage. Aucun audit indépendant de cette fiche n’a été réalisé.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-boundary-only-obstruction-to-four-dimensional-disk-embedding-September-24-2026/paper.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-marked-tensor-obstruction-to-four-dimensional-disk-embedding-September-24-2026/paper.pdf) et [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-PD4-group-without-an-aspherical-manifold-model-September-24-2026/paper.pdf), ainsi que les passages où chacun emploie ces travaux.

La [liste complète des 33 travaux](../../../laboratoire/02_LITERATURE/disques-en-dimension-quatre-et-groupe-de-dualite-travaux-anterieurs.md) précise le rôle de chacun. Les travaux ci-dessous interviennent dans les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Alessandro De Stefani, Eloísa Grifo et Jack Jeffries, [*A Zariski–Nagata theorem for smooth Z-algebras*](<https://arxiv.org/abs/1709.01049v3>) | 2020 | [M1, réf. 2, p. 34](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-boundary-only-obstruction-to-four-dimensional-disk-embedding-September-24-2026/paper.pdf#page=34). Détecte l’appartenance à un idéal primaire par les opérateurs différentiels en coordonnées étales. | à verser |
| Nicholas M. Katz, *Nilpotent connections and the monodromy theorem: applications of a result of Turrittin* | 1970 | [M1, réf. 11, p. 40](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-boundary-only-obstruction-to-four-dimensional-disk-embedding-September-24-2026/paper.pdf#page=40). Fournit les classes différentielles en caractéristique positive qui survivent à la dérivation. | à verser |
| Michael Artin, [*Algebraic approximation of structures over complete local rings*](<https://doi.org/10.1007/BF02684596>) | 1969 | [M2, réf. 1, p. 18](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-marked-tensor-obstruction-to-four-dimensional-disk-embedding-September-24-2026/paper.pdf#page=18). Approche la solution formelle des équations du graphe par une solution algébrique conservant les jets prescrits. | à verser |
| Christopher Brav, Vittoria Bussi et Dominic Joyce, [*A Darboux theorem for derived schemes with shifted symplectic structure*](<https://arxiv.org/abs/1305.6302v4>) | 2019 | [M2, réf. 2, p. 31](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-marked-tensor-obstruction-to-four-dimensional-disk-embedding-September-24-2026/paper.pdf#page=31). Met la structure symplectique décalée en forme locale critique et annule la hessienne au point minimal. | à verser |
| OpenAI, [*A marked tensor obstruction to four-dimensional disk embedding*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-marked-tensor-obstruction-to-four-dimensional-disk-embedding-September-24-2026/paper.pdf>) | 2026 | [M3, réf. 16, p. 4–5, 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-PD4-group-without-an-aspherical-manifold-model-September-24-2026/paper.pdf#page=4). Fournit les identités de la chambre marquée et l’obstruction tensorielle au remplissage. | [Famille 305](#ce-que-démontrent-les-manuscrits) |
| Daniel Kasprowski et Markus Land, [*Topological 4-manifolds with 4-dimensional fundamental group*](<https://arxiv.org/abs/2007.03399v3>) | 2022 | [M3, réf. 11, p. 18–19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-PD4-group-without-an-aspherical-manifold-model-September-24-2026/paper.pdf#page=18). Transforme le bordisme normal en cobordisme simple pour le groupe construit. | à verser |
| Frank Quinn, *The stable topology of 4-manifolds* | 1983 | [M3, réf. 19, p. 19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-PD4-group-without-an-aspherical-manifold-model-September-24-2026/paper.pdf#page=19). Rend le cobordisme produit après stabilisations finies, relativement à une extrémité. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-305/README.md`](../../../fiches/openai-math-305/README.md)
