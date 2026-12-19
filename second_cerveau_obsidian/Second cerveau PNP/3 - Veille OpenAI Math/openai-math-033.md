---
aliases:
  - "Famille 033 · Sous-additivité d’Iitaka, variation des fibres et additivité logarithmique"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-033/README.md"
---

# Famille 033 · Sous-additivité d’Iitaka, variation des fibres et additivité logarithmique

Statut — Aucun appui établi à une conclusion des agents P/NP.  
Relevé — 2026-11-28  
Mots-clés — dimension de Kodaira, fibration, fibre très générale, variation birationnelle, comptage sur une frontière  
Concepts — borne, asymptotique, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 19)

## Questions et réponses

**Que peut-on déduire sur la croissance des formes d’un espace quand on connaît celle de sa base et de ses fibres ?** Les formes de la fibre et de la base donnent ensemble un minorant. Pour les bords réduits compatibles, si la famille et toutes les strates du bord sont lisses au-dessus de la base ouverte, l’inégalité inverse donne l’égalité.

**Qu’étudie la sous-additivité d’Iitaka lorsqu’une application organise une variété en fibres ?** Elle met en relation la dimension de Kodaira de l’espace total avec les invariants de la fibre et de la base. Cette dimension reflète la croissance des sections pluricanoniques.

**Quelle information sur les fibres SAT manque même quand on connaît les deux valeurs de bord possibles ?** Dans l’exemple du cycle 2, les deux valeurs ont respectivement trois et deux prolongements. Leur seule présence sur le bord ne donne pas ces poids pour la fusion.

## En mots simples

Un espace est réparti en fibres au-dessus d’une base. On voudrait savoir combien de directions les formes de l’espace entier distinguent quand leur degré augmente. Une fibre multiple oblige à tenir compte de la façon dont elle se projette. Sous les conditions de lissité précisées pour le bord, deux inégalités en sens opposés déterminent exactement la dimension cherchée.

## Ce qui a débloqué

M1 et M3 donnent les deux sens de la comparaison logarithmique pour des bords compatibles. M2 ajoute la variation de la fibre entière, M4 traite le cas projectif ordinaire et M5 étudie la semi-amplitude de la partie des modules.

- **Familles** — local-global, invariants
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Comparer la croissance des sections sur la fibre, la base et l’espace total.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — La sous-additivité logarithmique de M1 donne à M3 le sens inférieur de l’inégalité. — ancrage : « Pour les bords réduits compatibles de M3, le corollaire 6.2 donne la borne inférieure avec la dimension logarithmique de la base. »
- **Hypothèse qui rend l’outil applicable** — M3 impose la lissité au-dessus de l’ouvert aussi aux strates du bord. — ancrage : « Sur $V=Y\setminus\operatorname{Supp}D$, on exige la lissité de $X$ sur $V$ et aussi celle de chaque composante irréductible de chaque intersection non vide de composantes de $E$, restreinte au-dessus de $V$. »
- **Forme d’obstacle levé** — Il fallait aussi majorer la croissance sur l’espace total. — ancrage : « Pour une fibre très générale $F$ au-dessus de $V$, le théorème majore $\kappa(X,K_X+E)$ par $\kappa(Y,K_Y+D)+\kappa(F,K_F+E|_F)$. »
- **Ce que l’outil ne donne pas** — Le calcul des effectifs d’une fibre de données discrètes.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que comparent les cinq manuscrits

Une application $f:X\to Y$ organise un espace $X$ en fibres, une au-dessus de chaque point de $Y$. La dimension de Kodaira $\kappa(X)$ mesure combien de directions indépendantes les formes pluricanoniques de $X$ permettent de distinguer. On considère pour cela les multiples positifs du diviseur canonique $K_X$. Si tous leurs espaces de sections sont nuls, on pose $\kappa(X)=-\infty$. Un point a pour dimension de Kodaira zéro. Pour un espace ouvert, la version logarithmique $\bar\kappa$ autorise des pôles le long du bord d’une compactification lisse. La question d’Iitaka demande ce que les formes de la base et de la fibre permettent de conclure sur celles de l’espace total. [M1, p. 1 et 3] [M2, p. 1]

**M1 — Une borne inférieure avec multiplicités.** Soit $X$ une variété complexe lisse, compacte et connexe, biméromorphe à un espace kählérien compact (classe de Fujiki $\mathcal C$). Soit $f:X\to Y$ holomorphe surjective à fibres connexes, avec $Y$ complexe, normal, compact et irréductible. Le bord $\Delta$ a des croisements normaux simples et des coefficients rationnels dans $[0,1]$. Pour une fibre lisse très générale $F$ et $\Delta_F=\Delta|_F$, le manuscrit obtient

$$\kappa(X,K_X+\Delta)\ \ge\ \kappa(F,K_F+\Delta_F)+\kappa(f\mid\Delta).$$

« Très générale » autorise l’exclusion d’une réunion dénombrable de sous-ensembles analytiques fermés propres. Le dernier terme tient compte des fibres multiples. Sur chaque modèle lisse, on prend, pour chaque diviseur premier de la base, le minimum des multiplicités pondérées des diviseurs qui le dominent. On prend ensuite l’infimum des dimensions de Kodaira orbifoldes sur les modèles équivalents au sens du texte. Pour les bords réduits compatibles de M3, le corollaire 6.2 donne la borne inférieure avec la dimension logarithmique de la base. [M1, p. 2, formules (1.1)–(1.3) et p. 3, théorème 1.1 et p. 40, corollaire 6.2] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Orbifold-and-logarithmic-Iitaka-subadditivity-September-26-2026/paper.pdf)

**M2 — La contribution de la variation des fibres.** Soit $f:U\to V$ un morphisme projectif surjectif à fibres connexes entre variétés complexes quasi-projectives, lisses et connexes. Si $\bar\kappa(V)\ge 0$, alors, pour la fibre générique géométrique $F$,

$$\bar\kappa(U)\ \ge\ \kappa(F)+\max\{\bar\kappa(V),\operatorname{Var}(f)\}.$$

La variation est le nombre minimal de paramètres algébriquement indépendants nécessaires pour définir à équivalence birationnelle près la **fibre entière**. Le minimum porte sur les sous-corps algébriquement clos de $\overline{\mathbb C(V)}$ contenant $\mathbb C$ sur lesquels existe un tel modèle. Le morphisme peut avoir des fibres singulières. Le texte utilise M1 pour la contribution de la base et doit en outre établir la descente de la fibre entière pour la contribution de la variation. [M2, p. 2, formule (1.1) et théorème 1.1] [M2, p. 3, §1.1] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Logarithmic-Kodaira-dimension-and-whole-fiber-variation-September-26-2026/paper.pdf)

**M3 — L’inégalité inverse et l’égalité.** Soit $f:X\to Y$ surjectif à fibres connexes entre variétés complexes projectives, lisses et connexes. Les bords $E$ de $X$ et $D$ de $Y$ sont réduits, à croisements normaux simples, avec $\operatorname{Supp}(f^*D)\subseteq\operatorname{Supp}(E)$. Sur $V=Y\setminus\operatorname{Supp}D$, on exige la lissité de $X$ sur $V$ et aussi celle de chaque composante irréductible de chaque intersection non vide de composantes de $E$, restreinte au-dessus de $V$. Pour une fibre très générale $F$ au-dessus de $V$, le théorème majore $\kappa(X,K_X+E)$ par $\kappa(Y,K_Y+D)+\kappa(F,K_F+E|_F)$. Avec M1, le corollaire donne **l’égalité**. Si un des termes de droite vaut $-\infty$, l’espace total n’a aucune section pluricanonique logarithmique non nulle, en tout degré entier positif. [M3, p. 2, théorème 1.1 et corollaire 1.2] [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-reverse-logarithmic-Kodaira-inequality-and-additivity-September-26-2026/paper.pdf)

**M4 — Le cas projectif ordinaire.** Sur tout corps algébriquement clos de caractéristique zéro, pour tout morphisme projectif surjectif $f:X\to Z$ à fibres connexes entre variétés projectives lisses et connexes, la fibre générique géométrique $F$ vérifie $\kappa(X)\ge\kappa(F)+\kappa(Z)$. Ce manuscrit donne une preuve projective par positivité d’une droite de Hodge, pour des variétés sans bord et en toute dimension. Avec la convention $(-\infty)+a=-\infty$, la borne inférieure devient automatique si la base ou la fibre a dimension de Kodaira $-\infty$. [M4, p. 1, introduction et p. 2, théorème 1.1] [Manuscrit M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Projective-Hodge-lines-and-ordinary-Iitaka-subadditivity-September-27-2026/paper.pdf)

**M5 — Une droite sur la base.** Soit $f:Y\to X$ holomorphe surjective à fibres connexes entre variétés kählériennes compactes, lisses et connexes. Supposons que le bord rationnel effectif $\Delta$ ait des croisements normaux simples, des coefficients dans $[0,1]$, et que $K_Y+\Delta\sim_{\mathbb Q} f^*L$ pour une classe de fibrés en droites rationnelle $L$ sur $X$. La partie de modules $M$ est définie en retranchant à l’image réciproque de $L$ le diviseur canonique de la base et le discriminant donné par les seuils log-canoniques. **Il existe** une modification kählérienne lisse compacte $S\to X$ telle que, **pour toute** modification kählérienne lisse compacte $\nu:S_1\to S$, on ait $M_{S_1}=\nu^*M_S$ dans $\operatorname{Pic}(S_1)\otimes\mathbb Q$. **Un certain entier** $m>0$ donne un fibré $mM_S$ engendré partout par ses sections holomorphes globales. Cette semi-amplitude vaut aussi en présence de composantes horizontales de coefficient un. M5 traite une question de positivité voisine avec son propre discriminant, défini par des seuils. [M5, p. 2, formules (1.1)–(1.3) et p. 3, théorème 1.1 et paragraphe suivant] [Manuscrit M5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/B-semiampleness-for-compact-log-smooth-Kahler-fibrations-September-10-2026/paper.pdf)

## Le test du laboratoire

**Fait local.** Au cycle 2, projeter les affectations d’un sous-arbre de clauses sur leur valeur de frontière décompose aussi un ensemble en fibres. La table doit contenir **l’effectif exact de chacune**. Pour un arbre fourni, le cycle donne un temps déterministe $O(4^w\,\mathrm{poly}(N))$, où $N$ est la longueur binaire de l’entrée explicite et $w$ la dimension maximale de l’intersection des espaces linéaires à une coupure. [Énoncé du cycle 2](../../../laboratoire/01_PROBLEM/cycle-0002/spec.md) · [Bilan et témoin du contradicteur](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0002.md)

**Recalcul.** Dans le témoin de ce bilan, les clauses $(h\lor u)$ et $(h\lor v)$ laissent les quatre couples $(u,v)$ quand $h=1$, et seulement $(1,1)$ quand $h=0$. Au bord $b=u\oplus v$, cela donne trois affectations pour $b=0$ et deux pour $b=1$. La contrainte suivante impose $t=1\oplus b=1$, donc $b=0$. Le bit libre $s$ double le compte retenu, soit $2\times3=6$. L’énumération des seize quadruplets $(h,u,v,s)$ redonne 6. [Témoin du cycle 2](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0002.md)

**Inférence de transfert.** Le geste commun est de fixer une valeur dans la base et d’étudier ses antécédents. Au cycle 2, savoir que les deux valeurs ont des antécédents laisse encore à calculer les poids 3 et 2. Pour exploiter M1–M5 ici, il faudrait coder la formule et sa frontière par une fibration satisfaisant les hypothèses, retrouver chaque effectif à partir des données géométriques, puis borner le coût de ces opérations en fonction de $N$ et $w$. Les manuscrits contrôlent la croissance de sections en fonction de leur degré ou l’existence d’un multiple engendré par ses sections. Aucune longueur binaire d’entrée ni borne de calcul de ces poids n’intervient dans les énoncés relevés. Cette famille n’établit donc aucun appui au comptage du cycle 2 ni à une décision de P contre NP.

## Portée des vérifications

Lecture ciblée des définitions et énoncés dans les cinq textes paginés. Les numéros cités sont ceux des PDF. Les passages déterminants ont été relus sur des rendus à 200 ppp de M1, p. 2, 3 et 40, M2, p. 2, M3, p. 2, M4, p. 2, et M5, p. 2–3. La contre-lecture a porté sur le minimum de M1, le maximum et le signe de l’hypothèse de M2, les strates et les deux sens de l’inégalité de M3, la caractéristique du corps de M4 et l’ordre des quantificateurs de M5. L’index Lean fourni à la révision figée ne répertorie aucun des cinq manuscrits. Aucune compilation Lean locale ni reproduction intégrale des démonstrations. La vérification des énoncés et le recalcul du témoin proviennent de la même lecture, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des cinq manuscrits et les passages où ils emploient ces travaux, à la révision du dépôt citée dans la fiche.

La [liste complète des 88 travaux](../../../laboratoire/02_LITERATURE/openai-math-033-travaux-anterieurs.md) donne un passage d’utilisation par manuscrit concerné. Les entrées ci-dessous portent les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Frédéric Campana, *Orbifoldes géométriques spéciales et classification biméromorphe des variétés kählériennes compactes* | 2011 | Définit les multiplicités orbifoldes sur des modèles adaptés de la fibration. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Orbifold-and-logarithmic-Iitaka-subadditivity-September-26-2026/build/sections/applications.tex#L293) | à verser |
| OpenAI, *Orbifold and logarithmic Iitaka subadditivity* | 2026 | Apporte la sous-additivité logarithmique pour le terme provenant de la base. [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Logarithmic-Kodaira-dimension-and-whole-fiber-variation-September-26-2026/build/sections/02-parameter.tex#L37) · [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-reverse-logarithmic-Kodaira-inequality-and-additivity-September-26-2026/build/sections/nonvanishing.tex#L646) | [[3 - Veille OpenAI Math/openai-math-033\|Famille 033]] |
| Sándor J. Kovács, Zsolt Patakfalvi, *Projectivity of the moduli space of stable log-varieties and subadditivity of log-Kodaira dimension* | 2017 | Donne les résultats de positivité et de changement de base pour les familles stables. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Orbifold-and-logarithmic-Iitaka-subadditivity-September-26-2026/build/sections/general-type-addition.tex#L452) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Logarithmic-Kodaira-dimension-and-whole-fiber-variation-September-26-2026/build/sections/05-model-comparison.tex#L115) · [M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Projective-Hodge-lines-and-ordinary-Iitaka-subadditivity-September-27-2026/build/sections/07-ordinary.tex#L27) | à verser |
| Benjamin Bakker, Stefano Filipazzi, Mirko Mauri, Jacob Tsimerman, *Baily–Borel compactifications of period images and the b-semiampleness conjecture* | 2025 | Contrôle le prolongement et la positivité de la droite des modules associée aux périodes. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Orbifold-and-logarithmic-Iitaka-subadditivity-September-26-2026/build/sections/period-positivity.tex#L25) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Logarithmic-Kodaira-dimension-and-whole-fiber-variation-September-26-2026/build/sections/03-root-hodge.tex#L149) · [M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Projective-Hodge-lines-and-ordinary-Iitaka-subadditivity-September-27-2026/build/sections/03-limits.tex#L84) · [M5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/B-semiampleness-for-compact-log-smooth-Kahler-fibrations-September-10-2026/build/sections/periods.tex#L246) | à verser |
| OpenAI, *Projective Hodge lines and ordinary Iitaka subadditivity* | 2026 | Fournit la construction tensorielle qui rend fidèle la monodromie projective. [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Logarithmic-Kodaira-dimension-and-whole-fiber-variation-September-26-2026/build/sections/03-root-hodge.tex#L950) | [[3 - Veille OpenAI Math/openai-math-033\|Famille 033]] |
| Shin-ichi Matsumura, Juanyong Wang, Xiaojun Wu, Qimin Zhang, *Compact Kähler manifolds with nef anti-canonical bundle* | 2025 | Donne la décomposition en produit de la paire lisse après un revêtement fini. [M5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/B-semiampleness-for-compact-log-smooth-Kahler-fibrations-September-10-2026/build/sections/spreading.tex#L159) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-033/README.md`](../../../fiches/openai-math-033/README.md)
