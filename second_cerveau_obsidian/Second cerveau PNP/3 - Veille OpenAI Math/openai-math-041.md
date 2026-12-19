---
aliases:
  - "Famille 041 · Quand la base d’une fibration est un espace projectif"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-041/README.md"
---

# Famille 041 · Quand la base d’une fibration est un espace projectif

Statut — Aucun appui établi pour une conclusion des cycles P/NP.  
Relevé — 2026-11-28  
Mots-clés — géométrie hyperkählérienne, conjecture SYZ forte, fibration lagrangienne, semi-amplitude, projection de solutions, transformation, réduction, élimination des singularités  
Concepts — transfert, decision
Repasse — 2026-11-29, Claude (agent de repasse 2) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**Quand un fibré en droites dont le carré s’annule sur une variété symplectique holomorphe compacte définit-il une fibration à fibres lagrangiennes, et quelle base cette fibration peut-elle avoir ?** Si sa classe est non nulle, de carré nul et dans l’adhérence du cône kählérien, une puissance du fibré est engendrée par ses sections globales et donne une application surjective à fibres connexes vers une base projective normale de dimension moitié. Lorsque l’application est projective, cette base est l’espace projectif complexe. La construction passe par un tore obtenu après déformation et rendu holomorphe par rotation de la structure complexe ; l’identification élimine les singularités possibles de la base avant d’appliquer un théorème sur les bases lisses.

**Quand une fibration lagrangienne projective a-t-elle pour base l’espace projectif de dimension n ?** M1 suppose une source symplectique holomorphe irréductible de dimension 2n, une base projective normale de dimension n, la surjectivité et des fibres connexes dont les composantes de dimension n sont lagrangiennes.

**Pourquoi classifier cette base ne détecte-t-il pas un mot de bord exclu d’un bloc SAT ?** Chaque point de la base a déjà une fibre non vide par surjectivité. Le mot du cycle est choisi dans tout le cube visible, où certains mots n’admettent aucun prolongement.

## En mots simples

On cherche à découper un espace géométrique compact en morceaux de même dimension, rangés au-dessus d’un second espace appelé base. Il faut d’abord savoir quand une donnée simple, un fibré dont le carré est nul, suffit à produire ce découpage, puis reconnaître la base obtenue. Le premier pas déforme l’espace et tourne sa structure, ce qui fait apparaître un tore, puis revient à l’espace de départ. Le second pas élimine les défauts possibles de la base pour la ramener au cas lisse, déjà classé. Quand ce découpage est projectif et que sa base l’est aussi, la base est alors toujours l’espace projectif de la bonne dimension.

## Ce qui a débloqué

- **Familles** — transformation, réduction
- **Sphère de départ** — géométrie et topologie (variétés kählériennes compactes symplectiques holomorphes irréductibles)
- **Transformation** — construire un tore après déformation, le rendre holomorphe par rotation de la structure complexe, puis ramener la semi-amplitude à la variété initiale [M2, p. 4, § 1.2] ; pour la base, éliminer ses singularités possibles [M1, p. 3].
- **Sphère d’accueil** — géométrie et topologie (géométrie algébrique, bases projectives lisses)
- **Outil** — semi-amplitude de $L$ [M2, p. 2, théorème 1.1] ; théorème de Hwang sur les bases lisses, appliqué après l’élimination des singularités [M1, p. 3, théorème 1.1]. — ancrage : « La preuve élimine les singularités possibles de $B$ avant d’appliquer le théorème de Hwang sur les bases lisses. »
- **Hypothèse qui rend l’outil applicable** — $\ell=c_1(L)$ non nulle, dans l’adhérence du cône kählérien, avec $q_X(\ell)=0$ ; pour identifier la base, un morphisme **projectif**, surjectif, à fibres connexes, dont les composantes des fibres ont dimension $n$ et sont lagrangiennes. — ancrage : « Si sa classe est non nulle, de carré nul et dans l’adhérence du cône kählérien, une puissance du fibré est engendrée par ses sections globales et donne une application surjective à fibres connexes vers une base projective normale de dimension moitié. Lorsque l’application est projective, cette base est l’espace projectif complexe. »
- **Forme d’obstacle levé** — il fallait tirer une application d’une donnée dont on ne connaît qu’une classe, puis reconnaître une base qui pouvait être singulière, alors qu’on savait seulement classer les bases lisses. — ancrage : « La construction passe par un tore obtenu après déformation et rendu holomorphe par rotation de la structure complexe ; l’identification élimine les singularités possibles de la base avant d’appliquer un théorème sur les bases lisses. »
- **Ce que l’outil ne donne pas** — sans projectivité du morphisme, M1 ne s’applique pas ; la finitude des types de déformation lisse demande en plus $b_2(X)\geq 5$ [M2, p. 2, corollaires 1.2 et 1.3].
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1 et M2 et les passages où les deux manuscrits utilisent ces résultats. M1 emploie la semi-amplitude de M2 pour construire une seconde fibration. M2 utilise la classification de M1 dans un corollaire, après sa preuve de semi-amplitude. [M1, p. 3 et 95–98](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Projective-Space-Bases-of-Lagrangian-Fibrations-September-23-2026/main.pdf#page=95) · [M2, p. 30–32](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Strong-Hyperkahler-SYZ-Conjecture-September-23-2026/main.pdf#page=30)

L’[annexe des 86 travaux distincts](../../../laboratoire/02_LITERATURE/fibrations-lagrangiennes-famille-041-travaux-anterieurs.md) indique chaque emploi, y compris les cinq travaux communs. Les étapes décisives sont les suivantes.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| M2 [48] · Yuguang Zhang, *Collapsing of Calabi–Yau manifolds and special Lagrangian submanifolds* | 2017 | P. 16. L’argument de persistance des tubes de tores lagrangiens spéciaux permet de perturber le tore de la limite. | à verser |
| M2 [33] · Robert C. McLean, *Deformations of calibrated submanifolds* | 1998 | P. 16. L’opérateur linéarisé des déformations lagrangiennes spéciales donne l’équation sur les formes du tore. | à verser |
| M2 [17] · Reese Harvey et H. Blaine Lawson, Jr., *Calibrated geometries* | 1982 | P. 26. Le cas d’égalité dans l’inégalité de Wirtinger rend le tore complexe pour la structure tournée. | à verser |
| M2 [15] · Daniel Greb, Christian Lehn et Sönke Rollenske, *Lagrangian fibrations on hyperkähler manifolds—on a question of Beauville* | 2013 | P. 28. La fibration par tores lagrangiens et la construction du fibré de réduction algébrique donnent une base projective et une classe semi-ample. | à verser |
| M2 [40] · Andrey Soldatenkov et Misha Verbitsky, *The abundance and SYZ conjectures in families of hyperkähler manifolds* | 2025 | P. 28. La semi-amplitude en un point de la famille se transporte au fibré nef isotrope sur la variété initiale. | à verser |
| M1 [44] · OpenAI, *The strong hyperkähler SYZ conjecture* | 2026 | P. 3 et 73. Le théorème 1.1 et le lemme 4.2 de M2 fournissent la semi-amplitude et le contrôle de la polarisation pour construire une seconde fibration. | [Famille 041](#ce-que-montrent-les-deux-manuscrits) |
| M1 [52] · Junliang Shen et Qizheng Yin, *Topology of Lagrangian fibrations and Hodge theory of hyper-Kähler manifolds* | 2022 | P. 6. Le théorème 0.4 détermine la cohomologie de la base et l’image de la restriction à une fibre. | à verser |
| M1 [26] · Jun-Muk Hwang, *Base manifolds for fibrations of projective irreducible symplectic manifolds* | 2008 | P. 95. Une fois la base démontrée lisse, le théorème 1.2 l’identifie à l’espace projectif. | à verser |
| M2 [36] · OpenAI, *Projective-space bases of Lagrangian fibrations* | 2026 | P. 30. Une fois la semi-amplitude établie, le théorème de M1 identifie la base projective du corollaire et donne l’assertion sur les multiplicités. | [Famille 041](#ce-que-montrent-les-deux-manuscrits) |

## Ce que montrent les deux manuscrits

Une fibration associe à chaque point d’un espace un paramètre. Les points qui partagent le même paramètre forment une *fibre*, et les paramètres forment la *base*. Dans cette famille, M2 demande quand un fibré en droites permet de construire une telle application. M1 détermine quelle base peut apparaître lorsque l’application est projective.

**M2 · Construire la fibration.** Pour tout entier $n\geq 1$, soit $X$ une variété kählérienne compacte symplectique holomorphe irréductible de dimension complexe $2n$. Soit $L$ un fibré en droites holomorphe dont la première classe de Chern $\ell=c_1(L)$ est non nulle, appartient à l’adhérence du cône kählérien et vérifie $q_X(\ell)=0$ pour la forme quadratique de Beauville–Bogomolov–Fujiki. Le théorème affirme qu’il existe un entier $m>0$ tel que les sections globales de $L^{\otimes m}$ l’engendrent en tout point de $X$. C’est la semi-amplitude. Elle donne une application holomorphe surjective $f:X\to B$ à fibres connexes vers une base projective normale de dimension $n$, avec $L^{\otimes m}\simeq f^*A$ pour un fibré ample $A$ sur $B$. Chaque composante irréductible de chaque fibre a dimension $n$ et la forme symplectique s’annule sur sa partie lisse. Le manuscrit construit un tore après déformation, le rend holomorphe par rotation de la structure complexe, puis ramène la semi-amplitude à la variété initiale. [M2, p. 2, théorème 1.1 et p. 4, § 1.2.] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Strong-Hyperkahler-SYZ-Conjecture-September-23-2026/main.pdf)

**M1 · Identifier la base.** Pour tout $n\geq 1$, avec $X$ et sa forme symplectique comme ci-dessus, on se donne un morphisme holomorphe **projectif**, surjectif et à fibres connexes vers une variété projective normale $B$ de dimension $n$. On suppose que chaque composante irréductible de chaque fibre a dimension $n$ et que la forme symplectique s’annule sur sa partie lisse. Alors $B\simeq\mathbb P^n_{\mathbb C}$. La preuve élimine les singularités possibles de $B$ avant d’appliquer le théorème de Hwang sur les bases lisses. Pour tout diviseur premier $D$ de $B$, le manuscrit en déduit aussi que les multiplicités des composantes de $f^*D$ ont pour plus grand commun diviseur 1. [M1, p. 3, théorème 1.1 et sa suite, et p. 95, § 12.] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Projective-Space-Bases-of-Lagrangian-Fibrations-September-23-2026/main.pdf)

**Dépendance entre les résultats.** M1 utilise le théorème 1.1 et le lemme 4.2 de M2 pour construire une seconde fibration dans sa preuve. En sens inverse, M2 invoque M1 *après* avoir démontré la semi-amplitude. Lorsque $X$ est projective, le morphisme obtenu dans M2 est lui-même projectif, ce qui autorise l’identification de sa base. L’hypothèse supplémentaire $b_2(X)\geq 5$ concerne un autre corollaire de M2, la finitude des types de déformation lisse en dimension fixée. [M1, p. 3, après le théorème 1.1. M2, p. 2, corollaires 1.2 et 1.3, et p. 30, § 5.6.]

## Ce que mesure le laboratoire

Dans CYC-0004, l’entrée est une formule de longueur binaire $N$ et un arbre de clauses. Pour un mot fixé sur les variables du bord, la question est de savoir s’il possède au moins un prolongement aux variables privées qui satisfait les clauses. Le support est l’ensemble des mots qui en possèdent un. CYC-0038 donne un calcul concret sur trois ports. Le bloc de 871 clauses se projette sur la relation $x_1\lor(x_2=x_3)$. En énumérant les deux autres bits, on obtient deux paires admises pour $x_1=0$ et quatre pour $x_1=1$, soit six mots sur huit. Les deux mots exclus, 001 et 010 dans l’ordre $(x_1,x_2,x_3)$, ont chacun une fibre vide. [Énoncé de CYC-0004](../../../laboratoire/01_PROBLEM/cycle-0004/spec.md) · [Rapport de CYC-0038](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0038.md)

## Pourquoi le transfert s’arrête

L’objet commun est la fibre au-dessus d’une valeur prescrite. Dans M1, chaque point de $B$ a déjà une fibre non vide par hypothèse de surjectivité. M2 produit une application sur sa propre image, puis la factorise pour obtenir les fibres connexes [M2, p. 29, § 5.5]. Or le cycle reçoit un mot choisi dans *tout* l’espace des affectations visibles, y compris les deux mots exclus de l’exemple. Décrire la base des fibres réalisées laisse entière la question de savoir si le mot fourni y appartient. Pour transférer le théorème, il faudrait traduire la formule et ce mot en données géométriques de taille polynomiale en $N$, prouver l’équivalence des réponses et borner le coût de lecture de la réponse. Les théorèmes quantifient sur des variétés de dimension $2n$ et des fibrés en droites. Ils ne donnent ni cet encodage, ni un coût en bits.

**Verdict.** Les deux prépublications établissent selon leurs auteurs une existence et une classification géométriques. Aucun de ces résultats n’étaye la décision des fibres booléennes vides ni une conclusion sur P contre NP.

**Contrôles effectués.** Les textes paginés comportent respectivement les 98 et 32 repères attendus. La lecture ciblée a porté sur les introductions, la clôture de M1 p. 95 et la construction finale de M2 p. 29–30. Les deux théorèmes principaux ont été relus sur les images originales de M1 p. 3 et M2 p. 2, rendues à 200 dpi, notamment pour vérifier l’adhérence du cône et l’hypothèse de projectivité. Le décompte des huit mots a été refait à partir de la relation du rapport. L’index Lean fourni ne répertorie aucun des deux titres. Cette contre-lecture par un seul lecteur porte sur les énoncés et leur usage. Elle ne constitue ni une vérification intégrale des démonstrations, ni un audit indépendant, ni une reproduction Lean locale.

## Corrections

- 3 décembre 2026 : signalé par la repasse GPT (lot 56), vérifié sur le corps de la fiche et corrigé par la conduite du pilote Opus. « En mots simples » ne posait que la projectivité de la base ; la question 2 suppose aussi la fibration projective.

- 2 décembre 2026 : signalé par la repasse GPT (lot 54), vérifié sur le corps de la fiche et corrigé par la conduite du pilote Opus qui avait écrit cette section. « En mots simples » concluait « La base est alors toujours l’espace projectif » sans l’hypothèse d’une base projective, que pose la question 2.

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-041/README.md`](../../../fiches/openai-math-041/README.md)
