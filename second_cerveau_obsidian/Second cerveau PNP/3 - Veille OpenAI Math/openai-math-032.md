---
aliases:
  - "Famille 032 · La conjecture de Hodge rationnelle pour les variétés abéliennes à multiplication complexe"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-032/README.md"
---

# Famille 032 · La conjecture de Hodge rationnelle pour les variétés abéliennes à multiplication complexe

Statut — Résultats géométriques annoncés dans cinq prépublications. Aucun appui établi à une conclusion P/NP.  
Relevé — 2026-11-28  
Mots-clés — conjecture de Hodge, multiplication complexe, surfaces K3, correspondance de Kuga–Satake, sommes par colonne, lampes équilibrées  
Concepts — transfert, restriction, comptage, decision
Repasse — 2026-12-02, GPT (repasse complète, lot 18)

## Questions et réponses

**Comment construire des cycles algébriques qui représentent toutes les classes rationnelles du type prescrit sur une variété abélienne à multiplication complexe ?** M1 traite d’abord une relation équilibrée entre quatre facteurs en construisant une période non nulle sur une surface. En composant les correspondances ainsi obtenues, il passe à un nombre arbitraire de facteurs. Les autres manuscrits précisent les constructions ou les hypothèses nécessaires sur d’autres variétés.

**Quelles classes de Hodge M1 représente-t-il par des cycles algébriques ?** Sur toute variété abélienne complexe à multiplication complexe, y compris ses puissances, chaque classe rationnelle de type (p,p) provient d’un cycle de codimension p à coefficients rationnels.

**Pourquoi conserver les sommes par colonne ne fixe-t-il pas la coïncidence des deux lampes ?** Les sommes donnent les deux marges. Permuter les valeurs dans une colonne peut conserver ces marges et changer le nombre de lignes 11, qui détermine le verdict du cycle 18.

## En mots simples

Certaines données d’un espace ont le type attendu pour provenir de sous-variétés définies par des équations. Il reste à construire des sous-variétés dont les classes réalisent effectivement ces données. Quand la variété possède les symétries requises, on peut commencer par une relation entre quatre facteurs. Un calcul sur une surface donne la correspondance cherchée dans ce premier cas. En composant de telles correspondances, on traite ensuite autant de facteurs que nécessaire.

## Ce qui a débloqué

- **Familles** — construction, décomposition
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Établir l’algébricité à quatre facteurs au moyen d’une période de surface non nulle. — ancrage : « Pour en établir l’algébricité, les auteurs construisent une période non nulle sur une surface. »
- **Hypothèse qui rend l’outil applicable** — Les quatre fonctions de signes ont la même somme de part et d’autre en chaque élément du groupe. — ancrage : « Dans la démonstration, quatre fonctions de signes impaires sur le groupe de Galois d’un corps CM galoisien satisfont $v_1+v_2=v_3+v_4$ en chaque élément du groupe. »
- **Forme d’obstacle levé** — Passer de relations à quatre facteurs aux classes comportant un nombre arbitraire de facteurs. — ancrage : « Ils composent ensuite ces correspondances à quatre facteurs pour traiter un nombre arbitraire de facteurs. »
- **Ce que l’outil ne donne pas** — La réduction de M5 exige au départ une correspondance non nulle.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

La conjecture de Hodge demande si certaines données de cohomologie, qui décrivent la géométrie d’un espace, proviennent de sous-variétés définies par des équations. Plus précisément, chaque classe rationnelle de type $(p,p)$ doit être une combinaison à coefficients rationnels de classes de sous-variétés de codimension $p$. Le premier manuscrit traite les variétés abéliennes complexes qui ont suffisamment de symétries algébriques, dites à multiplication complexe (CM). Les quatre autres étudient des extensions ou des réductions de problèmes apparentés. Le point de contact avec le laboratoire se trouve dans une étape élémentaire de M1 où l’on compare deux tableaux de signes colonne par colonne.

## Ce que disent les cinq manuscrits

**M1 · Le résultat CM.** Pour toute variété abélienne complexe CM $A$ et tout entier $p\geq 0$, l’application qui associe à un cycle rationnel de codimension $p$ sa classe de cohomologie atteint toutes les classes de Hodge rationnelles de degré $2p$. La dimension de $A$ est arbitraire. Les produits finis de telles variétés et toutes leurs puissances sont inclus. Dans la démonstration, quatre fonctions de signes impaires sur le groupe de Galois d’un corps CM galoisien satisfont $v_1+v_2=v_3+v_4$ en chaque élément du groupe. L’égalité donne le type $(2,2)$ de la droite tensorielle associée dans chaque conjugué. Pour en établir l’algébricité, les auteurs construisent une période non nulle sur une surface. Ils composent ensuite ces correspondances à quatre facteurs pour traiter un nombre arbitraire de facteurs. Ils déduisent également les énoncés de Hodge généralisé pour les variétés abéliennes CM, de Tate pour les variétés abéliennes sur les corps finis et de Hodge standard pour les variétés abéliennes en caractéristique arbitraire. [M1, p. 1, théorème 1.1, p. 3, p. 8–10, théorème 2.5 et proposition 2.6, p. 49–50, corollaires 8.2–8.4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/paper.pdf)

**M2 · Les surfaces K3.** Pour une surface K3 projective complexe $S$, il suffit qu’un cycle algébrique réalise **un** tenseur standard précis de Kuga–Satake dans la construction de Clifford paire complète. Les conjectures de Hodge rationnelle et généralisée suivent alors dans tout degré de toute puissance $S^m$, $m\geq1$. La seconde conjecture demande un support algébrique de la codimension prédite pour une sous-structure entière de cohomologie. Le manuscrit construit le cycle pour **tout** choix standard admissible si l’espace transcendant de $S$, muni de sa forme d’intersection, se plonge isométriquement sur les rationnels dans la somme orthogonale de deux plans hyperboliques et de quatre droites de carré $-1$. La signature de cette cible est $(2,6)$. Le critère concerne la forme rationnelle elle-même. [M2, p. 1–3, théorèmes 1.1 et 1.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Algebraic-Kuga-Satake-correspondences-and-Hodge-conjectures-on-a-K3-quadratic-locus-September-30-2026/paper.pdf)

**M3 · Une action quadratique imaginaire.** M3 utilise M1 pour obtenir la conjecture rationnelle en toute codimension sur toute puissance $A^m$, $m\geq1$, dans deux cas. En dimension au plus cinq, il suffit qu’un corps quadratique imaginaire agisse sur la variété abélienne complexe $A$. En dimension six, le théorème exige aussi une polarisation compatible dont la forme hermitienne rationnelle est hyperbolique de signature $(3,3)$. Concrètement, elle doit posséder un sous-espace totalement isotrope de dimension trois sur le corps quadratique. Le résultat inclut les variétés non simples et celles ayant des endomorphismes supplémentaires. [M3, p. 3, théorèmes 1.1 et 1.2, p. 4–5 pour le rôle de M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weil-classes-and-Hodge-classes-on-abelian-powers-October-6-2026/paper.pdf)

**M4 · Les revêtements abéliens et la correspondance de Gale.** Fixons un revêtement abélien topologique connexe de courbes et faisons varier toute la structure complexe marquée. À tout paramètre $s$ générique pour les tenseurs de Hodge, la conjecture rationnelle vaut en toute codimension sur $(\operatorname{Jac}(C_s)\times M)^N$ pour **toute** variété abélienne complexe CM $M$ et tout $N\geq1$. Le même $s$ convient pour tous les choix de $M$. Par la correspondance de Gale, M4 traite aussi les puissances des intersections complètes diagonales lisses, à coordonnées étiquetées, définies par au plus deux équations d’un même degré $n\geq2$. Pour toute dimension $d\geq0$, il exclut au plus une réunion dénombrable de fermés algébriques propres dans la famille des paramètres. Il n’y a aucune exception à exclure pour zéro ou une équation, ou si $d=0$. M4 utilise M1 et des outils tensoriels de M3. [M4, p. 2–3, théorèmes 1.1 et 1.2, p. 4–5 pour les dépendances](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-October-6-2026/paper.pdf)

**M5 · Une réduction conditionnelle pour les K3.** Pour une K3 munie d’une polarisation ample primitive, supposons que le groupe de Hodge de sa cohomologie primitive $V$ coïncide avec le groupe spécial orthogonal de sa forme d’intersection. L’existence d’un cycle algébrique de codimension deux sur $S\times B$, pour une variété abélienne $B$, induisant une application **non nulle** de $V$ dans $H^2(B,\mathbb Q)$ équivaut alors à la réalisation de la correspondance complète de Kuga–Satake prescrite, pour tout choix de données standard. Si l’existence initiale est établie hors d’une réunion dénombrable de fermés analytiques propres dans les cartes de périodes d’une composante polarisée de degré fixé, la conclusion s’étend à chaque point de cette composante. L’existence initiale demeure une hypothèse. M2, lui, construit le tenseur sur le lieu quadratique décrit ci-dessus. [M5, p. 2–3, théorèmes 1.1 et 1.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Conditional-Reduction-for-Algebraic-Kuga-Satake-Correspondences-September-10-2026/paper.pdf)

## Le test des deux lampes

**Fait du laboratoire.** Dans CYC-0018, chaque ligne représente un état complet autorisé, et deux colonnes donnent les bits des lampes. Chacune est allumée dans la moitié des états. Pour une formule source $F$, le montage laisse le premier bit $U$ libre. Le second copie $U$ si le réglage satisfait $F$ et l’inverse sinon. Un décideur uniforme polynomial de la présence d’une ligne $11$ sur tous les montages promis existe si et seulement si P = NP. [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Fiche des deux lampes]] · [Construction et équivalence, CYC-0018](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Recalcul.** J’ai énuméré les huit réglages des trois variables $a,b,c$ et les deux valeurs de $U$. Pour la formule $a\land b\land c\land a$, les sorties $00,01,10,11$ apparaissent respectivement $1,7,7,1$ fois. En remplaçant le dernier $a$ par $\neg a$, elles apparaissent $0,8,8,0$ fois. Chaque colonne contient huit uns dans les deux tableaux. Pourtant, une ligne $11$ existe seulement dans le premier. [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Exemples du cycle 18]]

**Inférence de transfert.** L’objet combinatoire commun est un tableau à deux valeurs dont on conserve les sommes par colonne. Dans M1, les colonnes représentent des paires de plongements conjugués. Permuter deux signes dans une colonne, avec la permutation conjuguée correspondante, relie deux listes ayant les mêmes sommes. Le but est de construire une correspondance algébrique entre elles. Dans le cycle 18, cette permutation peut justement créer ou effacer la ligne $11$ recherchée. Pour transférer le théorème, il faudrait encoder les clauses de $F$ en données CM de taille polynomiale, caractériser la présence d’un double allumage dans ces données et lire cette information en temps polynomial. Les dimensions, codimensions et exposants de puissance des cinq énoncés sont des paramètres géométriques. Aucune borne sur la taille en bits d’un tel encodage ou sur le temps de cette lecture n’en découle. **Verdict — aucun appui établi à la décision de coïncidence, à sa difficulté générale ou à une conclusion P/NP du laboratoire.**

## Portée des contrôles

Les repères ci-dessus sont des pages PDF. Les cinq textes paginés ont respectivement 53, 63, 94, 47 et 25 pages, en accord avec leurs PDF. Les énoncés principaux et leurs restrictions ont été relus dans le texte et sur des extraits des pages rendus à 200 ppp (M1 p. 1 et 8, M2 p. 2–3, M3 p. 3, M4 p. 2–3, M5 p. 3). La contre-lecture a porté en particulier sur le passage d’« un » à « tout » dans M2, l’hyperbolicité rationnelle dans M3, les exceptions de M4 et l’existence supposée dans M5. Le calcul des lampes est une reproduction locale du petit exemple. Les démonstrations géométriques complètes n’ont pas fait l’objet d’un audit indépendant.

L’index Lean de la révision figée répertorie pour M1 la déclaration `HodgeCM.hodge_conjecture_for_cm_abelian_varieties` dans `ComparatorChallenges/HodgeConjectureCMAbelianVarieties/Solution.lean`. Aucune entrée propre aux titres M2 à M5 n’a été repérée dans cet index. La présente lecture a vérifié l’entrée du catalogue. Elle ne comporte ni examen du code et de ses hypothèses, ni journal de compilation par un tiers, ni compilation locale. [Index officiel des formalisations](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages qui citent ces travaux. [M1, p. 51–53](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/paper.pdf#page=51) · [M2, p. 61–63](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Algebraic-Kuga-Satake-correspondences-and-Hodge-conjectures-on-a-K3-quadratic-locus-September-30-2026/paper.pdf#page=61) · [M3, p. 92–94](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weil-classes-and-Hodge-classes-on-abelian-powers-October-6-2026/paper.pdf#page=92) · [M4, p. 46–47](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-October-6-2026/paper.pdf#page=46) · [M5, p. 24–25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Conditional-Reduction-for-Algebraic-Kuga-Satake-Correspondences-September-10-2026/paper.pdf#page=24). La [liste complète des 119 travaux](../../../laboratoire/02_LITERATURE/classes-de-hodge-et-puissances-abeliennes-travaux-anterieurs.md) détaille leur emploi.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Hazama, *On the general Hodge conjecture for abelian varieties of CM-type* | 2003 | M1 [16], p. 8, 47. Fournit la réduction aux relations à quatre signes et le précédent du passage aux supports. | à verser |
| Kudla, *Splitting metaplectic covers of dual reductive pairs* | 1994 | M1 [19], p. 20. Fournit le scindage local du revêtement métaplectique des paires unitaires. | à verser |
| Milne, *Lefschetz motives and the Tate conjecture* | 1999 | M1 [25], p. 49–50. Déduit la conjecture de Tate sur les corps finis de l’algébricité des classes CM. | à verser |
| Buskin, *Every rational Hodge isometry between two K3 surfaces is algebraic* | 2019 | M2 [9], p. 9, 54, 60. Rend algébriques les isométries rationnelles de Hodge entre les cohomologies de surfaces K3. | à verser |
| Zarhin, *Hodge groups of K3 surfaces* | 1983 | M2 [43], p. 8. Détermine le groupe de Hodge de la partie transcendante, préalable au calcul des invariants. | à verser |
| Markman, *Cycles on abelian 2n-folds of Weil type from secant sheaves on abelian n-folds* | 2025 | M3 [25], p. 13, 24, 33. Fournit l’algébricité du plan de Weil en dimension six déployée et la construction par faisceaux sécants reprise dans la preuve directe. | à verser |
| OpenAI, *The rational Hodge conjecture for CM abelian varieties* | 2026 | M3 [30], p. 4, 6. Rend algébriques les relèvements des tenseurs équilibrés sur les facteurs CM. M4 [17], p. 4–5, 45. Réalise algébriquement les classes rationnelles sur tous les facteurs abéliens CM. | [[3 - Veille OpenAI Math/openai-math-032\|Famille 032]] |
| OpenAI, *Weil classes and Hodge classes on abelian powers* | 2026 | M4 [18], p. 5–7. Décompose les tenseurs équilibrés et permet de transporter les classes par correspondances. | [[3 - Veille OpenAI Math/openai-math-032\|Famille 032]] |
| Shioda et Katsura, *On Fermat varieties* | 1979 | M4 [21], p. 9. Donne la domination des hypersurfaces de Fermat utilisée pour obtenir les correspondances sources. | à verser |
| van Geemen, *Kuga–Satake varieties and the Hodge conjecture* | 2000 | M2 [37], p. 3, 50. Décrit le module de Clifford et ses deux facteurs de demi-spin. M5 [6], p. 6, 22. Décrit le plongement dans la construction de Clifford et en précise les facteurs. | à verser |
| Grothendieck, *Techniques de construction et théorèmes d’existence en géométrie algébrique IV: les schémas de Hilbert* | 1961 | M2 [21], p. 44, 55. Donne les schémas de Hilbert projectifs à polynôme fixé pour paramétrer les cycles. M3 [19], p. 89. Fournit les schémas de Hilbert à polynôme fixé avec leur sous-schéma universel. M5 [8], p. 14, 23. Fournit la famille universelle de sous-schémas et sa réalisation dans une grassmannienne. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-032/README.md`](../../../fiches/openai-math-032/README.md)
