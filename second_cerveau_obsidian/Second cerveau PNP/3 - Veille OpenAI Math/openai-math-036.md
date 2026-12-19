---
aliases:
  - "Famille 036 · Semi-amplitude numérique et modèles minimaux généralisés"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-036/README.md"
---

# Famille 036 · Semi-amplitude numérique et modèles minimaux généralisés

Statut — Aucun appui établi pour une conclusion des agents P/NP  
Relevé — 2026-11-28  
Mots-clés — géométrie birationnelle, semi-amplitude numérique, classe de Chern, modèle minimal, espace fibré de Mori  
Concepts — modele, transfert, uniforme
Repasse — 2026-12-02, GPT (repasse complète, lot 19)

## Questions et réponses

**Comment trouver un diviseur dont les sections définissent partout une application, en gardant les mêmes degrés sur toutes les courbes ?** Dans la situation projective de M2, on cherche un représentant dans la classe numérique de l’adjoint. L’exemple elliptique montre pourquoi il importe de pouvoir changer de représentant.

**Qu’identifie-t-on quand on travaille à équivalence numérique de diviseurs dans la famille sur les modèles minimaux ?** L’équivalence identifie des diviseurs ayant les mêmes degrés sur toutes les courbes. Les résultats de semi-amplitude numérique cherchent un représentant de la classe ayant la positivité voulue.

**Quelle information perd un quotient des montages par les deux marges d’allumage ?** Une même classe contient des montages équilibrés qui diffèrent par l’existence d’un état 11. Pour décider la coïncidence, l’équivalence choisie devrait conserver cette information.

## En mots simples

Mesurer le degré sur chaque courbe peut laisser indiscernables deux fibrés très différents. Sur une courbe, un fibré de degré nul peut ne porter aucune section, même si on le multiplie. Le fibré trivial a pourtant les mêmes degrés et possède une section non nulle partout. Les hypothèses de positivité permettent précisément de chercher un représentant qui ait cette propriété après multiplication.

## Ce qui a débloqué

Le représentant numérique provient de M1 et M2. M3 fournit un programme birationnel qui termine, et M4 réduit le cas de dimension numérique un à des tests sur des surfaces.

- **Familles** — transformation, invariants
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Remplacer le diviseur par un représentant de sa classe numérique.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — M2 combine abondance et existence de programmes birationnels qui terminent. — ancrage : « La preuve utilise un théorème compagnon de log-abondance et les programmes terminants de M3. »
- **Hypothèse qui rend l’outil applicable** — L’adjoint ordinaire est pseudo-effectif et le diviseur ajouté comme la somme sont nef. — ancrage : « On suppose $K_X+B$ pseudo-effectif. Si $M$ est un diviseur rationnel de Cartier nef sur $X$ et si $D=K_X+B+M$ est nef, il existe sur le même $X$ un diviseur rationnel de Cartier semi-ample $L$ tel que $D\equiv L$. »
- **Forme d’obstacle levé** — Il fallait obtenir des sections tout en conservant les degrés sur toutes les courbes. — ancrage : « Les résultats de semi-amplitude numérique cherchent un représentant de la classe ayant la positivité voulue. »
- **Ce que l’outil ne donne pas** — Des sections du fibré initial lorsque seule sa classe est conservée.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Les quatre prépublications étudient des variétés géométriques. M1 et M2 demandent si une information de positivité suffit à trouver un représentant de la même classe qui définisse une application vers un espace projectif. M3 et M4 cherchent un modèle birationnel, autrement dit une variété qui s’identifie à la variété initiale sur des ouverts denses et sur laquelle le diviseur étudié se comporte mieux. Dans le laboratoire, un « modèle » de clauses est une affectation de bits satisfaisant ces clauses. Passer de l’un de ces sens à l’autre demanderait une construction explicite.

## Ce que démontrent les manuscrits selon leurs énoncés

**M1 · Variétés kählériennes compactes.** Soit $X$ lisse, connexe, compacte et kählérienne. La frontière $B$ est un diviseur rationnel effectif à croisements normaux simples, de coefficients strictement inférieurs à un. Le fibré en droites rationnel $M$ est nef sur $X$, c’est-à-dire que sa première classe de Chern appartient à l’adhérence du cône kählérien. Si $K_X+B$ est pseudo-effectif et si $D=K_X+B+M$ est nef, il existe sur $X$ un fibré rationnel semi-ample $L$ tel que $c_1(L)=c_1(D)$ en cohomologie réelle de Bott–Chern de type $(1,1)$. Un multiple entier positif de $L$ est donc engendré partout par ses sections globales. Sur une courbe elliptique, un fibré $M$ de degré zéro non de torsion montre exactement la portée de cette égalité. Avec $B=0$ et $K_X$ trivial, sa classe est celle du fibré trivial, tandis que toutes ses puissances positives sont dépourvues de section non nulle. Pour passer du cas projectif au cas kählérien, M1 utilise la proposition 8.1 de M2, puis fait redescendre le représentant semi-ample sur $X$. [M1, p. 2, théorème 1.1 et exemple qui suit, p. 3, § 1.1, p. 49, § 7.4] · [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Numerical-semiampleness-of-nef-adjoint-classes-on-compact-Kahler-manifolds-October-6-2026/numerical-generalized-abundance.pdf)

**M2 · Variétés projectives.** Sur tout corps algébriquement clos de caractéristique zéro, soit $(X,B)$ une paire projective rationnelle à singularités *klt* (log terminales de Kawamata). On suppose $K_X+B$ pseudo-effectif. Si $M$ est un diviseur rationnel de Cartier nef sur $X$ et si $D=K_X+B+M$ est nef, il existe sur le même $X$ un diviseur rationnel de Cartier semi-ample $L$ tel que $D\equiv L$. L’équivalence signifie ici que, pour **toute** courbe intègre de $X$, les degrés de $D$ et de $L$ sur la courbe coïncident. La preuve utilise un théorème compagnon de log-abondance et les programmes terminants de M3. La proposition 8.1 utilisée dans M1 concerne la partie positive de l’adjoint après modification birationnelle, sur le corps des complexes. [M2, p. 1, théorème 1.1, p. 30, proposition 8.1, p. 37, réf. 28–29] · [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Numerical-Semiampleness-of-Nef-Adjoint-Divisors-October-3-2026/paper.pdf)

**M3 · Deux issues pour un programme birationnel.** Sur un corps algébriquement clos de caractéristique zéro, soit $(X,B+M)$ une paire rationnelle projective généralisée log canonique. La variété $X$ est normale et intègre, $B$ est une frontière rationnelle effective, $M$ est la trace d’un diviseur rationnel de Cartier nef sur un modèle supérieur et $D=K_X+B+M$ est rationnel de Cartier. Il existe un modèle projectif $Y$ qui conserve cette donnée nef. Si $D$ est pseudo-effectif, l’adjoint transformé $D_Y$ est nef. Sinon, il existe une contraction à fibres connexes vers $T$, avec $\dim T<\dim Y$, nombre de Picard relatif $\rho(Y/T)=1$ et $-D_Y$ ample relativement à $T$. Les discrépances logarithmiques augmentent au sens large pour tout diviseur premier au-dessus du corps de fonctions commun, au sens strict pour ceux de $X$ contractés. Le choix d’un programme qui termine suffit au théorème. La terminaison de tout choix et un coût en opérations binaires demeurent en dehors de cet énoncé. [M3, p. 2, théorème 1.1 et précision suivante] · [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Minimal-models-and-Mori-fibre-spaces-for-generalized-log-canonical-Q-pairs-September-24-2026/paper.pdf)

**M4 · Dimension numérique un.** Pour toute variété projective complexe lisse connexe $X$ de dimension $n\geq3$, si $K_X$ est pseudo-effectif et $\kappa_\sigma(X,K_X)=1$, il existe une suite finie de contractions divisorielles et de flips $K$-négatifs qui aboutit à une variété projective normale $Y$, terminale et $\mathbb Q$-factorielle, avec $K_Y$ nef. Le « un » porte sur la croissance des sections. Pour chaque exposant entier $k$ de $0$ à $n$, on cherche s’il existe un diviseur ample de Cartier $A$, **fixé avant** le passage à la limite, pour lequel $\limsup_{m\to\infty}h^0(X,mK_X+A)/m^k>0$. La dimension numérique est le plus grand $k$ admis. La valeur un exclut une limite supérieure quadratique positive pour tout tel $A$ et laisse ouverte une croissance dépassant un majorant linéaire. M4 donne une preuve spécialisée de l’existence par réduction à des surfaces. Son corollaire ajoute la semi-amplitude de $K_Y$ en invoquant séparément la log-abondance. [M4, p. 1, formule (1.1), p. 2, théorème 1.1 et corollaire 1.2, p. 13–14, preuve du théorème] · [Manuscrit M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Minimal-models-in-numerical-dimension-one-September-24-2026/paper.pdf)

## Confrontation avec le laboratoire

**Fait local.** Le cycle 18 transforme toute formule $F$ à clauses de largeur au plus trois en un montage où les lampes $U,V$ sont chacune allumées la moitié du temps. Le nombre de modèles où elles sont allumées ensemble vaut exactement le nombre de solutions de $F$. L’entrée comprend les clauses et les noms de variables. La construction s’exécute en temps polynomial en leur longueur écrite. [Démonstration et coût en bits du cycle 18](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Calcul de contrôle.** Sur trois variables, prenons les deux conjonctions de clauses unitaires $a\land b\land c\land\neg a$ et $a\land b\land c\land a$. Pour chacun des huit triplets et chacune des deux valeurs de $U$, le montage donne $V=U$ si la formule est vraie et $V=1-U$ sinon. L’énumération donne, dans l’ordre $00,01,10,11$, respectivement $(0,8,8,0)$ et $(1,7,7,1)$. Les quatre marges valent huit dans chaque cas, et la réponse à la coïncidence change. [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Exemples du cycle 18]]

**Inférence de transfert.** Le point commun est la question de ce qu’une classe d’équivalence permet de récupérer. En géométrie, on identifie des diviseurs par leurs degrés sur toutes les courbes, ou des fibrés par leur première classe de Chern. Dans le calcul précédent, regrouper les montages par leurs deux marges perd la réponse cherchée. Pour utiliser M3, par exemple, il faudrait encoder en temps polynomial les clauses par une paire géométrique dont la pseudo-effectivité équivaut à l’existence d’un double allumage, puis décider cette propriété dans le même modèle de calcul. Les textes analysés ne donnent ni cet encodage ni un coût en bits. Les dimensions géométriques et l’indice de multiple $m$ ne mesurent pas la longueur d’une formule booléenne.

**Verdict.** Aucun appui établi pour une conclusion du laboratoire sur P/NP. La famille établit, selon ses manuscrits, l’existence de représentants ou de modèles géométriques sous des hypothèses de positivité.

**Contrôles et portée.** Lecture ciblée des textes paginés et des passages cités. Les numéros indiquent les pages PDF. Les énoncés principaux ont été relus sur des agrandissements à 200 ppp de M1 p. 2, M2 p. 1, M3 p. 2 et M4 p. 1–2. La contre-lecture a porté sur la classe conservée, le choix du programme et l’ordre des quantificateurs. Le calcul à deux lampes a été réénuméré localement. L’index Lean officiel de la révision liée ne répertorie aucun de ces quatre manuscrits. Aucune compilation Lean n’a été reproduite ici. Les preuves géométriques intégrales et leurs résultats auxiliaires n’ont pas fait l’objet d’un audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des quatre manuscrits et les passages où ils emploient ces travaux, à la révision du dépôt citée dans la fiche.

La [liste complète des 86 travaux](../../../laboratoire/02_LITERATURE/openai-math-036-travaux-anterieurs.md) donne un passage d’utilisation par manuscrit concerné. Les entrées ci-dessous portent les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, *Numerical Semiampleness of Nef Adjoint Divisors* | 2026 | Fournit un représentant semi-ample de la partie positive sur un modèle projectif. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Numerical-semiampleness-of-nef-adjoint-classes-on-compact-Kahler-manifolds-October-6-2026/build/sections/02-preliminaries.tex#L251) | [[3 - Veille OpenAI Math/openai-math-036\|Famille 036]] |
| OpenAI, *Minimal models and Mori fibre spaces for generalized log canonical Q-pairs* | 2026 | Fournit le programme minimal terminant avec partie nef généralisée. [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Numerical-Semiampleness-of-Nef-Adjoint-Divisors-October-3-2026/build/sections/preliminaries.tex#L79) | [[3 - Veille OpenAI Math/openai-math-036\|Famille 036]] |
| OpenAI, *Log abundance in characteristic zero* | 2026 | Fournit la log-abondance de l’adjoint ordinaire, notamment pour conclure à la semi-amplitude dans le corollaire de M4. [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Numerical-Semiampleness-of-Nef-Adjoint-Divisors-October-3-2026/build/sections/frobenius.tex#L9) · [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Minimal-models-and-Mori-fibre-spaces-for-generalized-log-canonical-Q-pairs-September-24-2026/build/sections/01-introduction.tex#L72) · [M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Minimal-models-in-numerical-dimension-one-September-24-2026/build/sections/introduction.tex#L90) | [[3 - Veille OpenAI Math/openai-math-034\|Famille 034]] |
| OpenAI, *Orbifold and logarithmic Iitaka subadditivity* | 2026 | Apporte la sous-additivité logarithmique pour le terme provenant de la base. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Numerical-semiampleness-of-nef-adjoint-classes-on-compact-Kahler-manifolds-October-6-2026/build/sections/02-preliminaries.tex#L178) | [[3 - Veille OpenAI Math/openai-math-033\|Famille 033]] |
| Thomas Bauer, Frédéric Campana, Thomas Eckl, Stefan Kebekus, Thomas Peternell, Sławomir Rams, Tomasz Szemberg, Lorenz Wotzlaw, *A reduction map for nef line bundles* | 2002 | Construit la réduction nef à fibres connexes pour le diviseur considéré. [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Numerical-Semiampleness-of-Nef-Adjoint-Divisors-October-3-2026/build/sections/preliminaries.tex#L26) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-036/README.md`](../../../fiches/openai-math-036/README.md)
