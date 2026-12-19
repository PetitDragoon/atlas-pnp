---
aliases:
  - "Famille 006 · La conjecture de Goldfeld et le mot manquant d’une parité gardée"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-006/README.md"
---

# Famille 006 · La conjecture de Goldfeld et le mot manquant d’une parité gardée

Statut — Deux prépublications d’OpenAI des 6 et 7 octobre 2026. Transfert combinatoire sous promesse vers CYC-0013.  
Relevé — 2026-11-28  
Mots-clés — courbes elliptiques, torsions quadratiques, rang analytique, Goldfeld, Chevalley–Warning, parité gardée, omission unique  
Concepts — comptage, transfert, promesse, verification, asymptotique
Repasse — 2026-12-02, GPT (repasse complète, lot 16)

## Questions et réponses

**Comment calculer une moyenne de rangs quand des rangs très grands pourraient peser lourd malgré leur rareté ?** Les fréquences limites des rangs zéro et un fixent la contribution des petits rangs. Le second manuscrit borne la somme des rangs dépassant un seuil, après division par la hauteur. Cette borne tend vers zéro avec l’inverse du seuil, ce qui donne la moyenne limite.

**Comment retrouver le mot omis d’une parité gardée sur au moins quatre coordonnées ?** Dans le support intact, le nombre de mots dont un bit fixé vaut 1 est pair. Après une omission unique, les coordonnées dont le compte est impair donnent exactement les bits à 1 du mot manquant.

**Pourquoi cette reconstruction impose-t-elle de compter les mots projetés distincts ?** La parité est celle de la somme d’un polynôme de degré au plus trois sur le cube visible. Pondérer chaque mot par son nombre de prolongements modifierait la somme.

## En mots simples

La moitié des courbes de la famille a, à la limite, un rang nul et l’autre moitié un rang égal à un. De rares exceptions pourraient encore changer la moyenne si leurs rangs étaient très grands. On fixe un seuil et on sépare les exceptions de part et d’autre. Les rangs compris entre deux et ce seuil ont une contribution moyenne qui disparaît. Pour les rangs plus élevés, une borne décroît quand on relève le seuil.

## Ce qui a débloqué

- **Familles** — décomposition, approximation
- **Sphère de départ** — théorie des nombres
- **Transformation** — Séparer le calcul de fréquence et l’estimation de la contribution des grands rangs.
- **Sphère d’accueil** — analyse
- **Outil** — Couper la somme à un seuil fixe, puis faire croître ce seuil. — ancrage : « À seuil \(R\) fixé, les rangs de 2 à \(R\) contribuent au plus \(R\) fois leur effectif, soit \(o(Y)\) par M1. »
- **Hypothèse qui rend l’outil applicable** — Le comptage porte sur les paramètres signés sans facteur carré d’une courbe fixée. — ancrage : « La population \(D(Y)\) réunit tous ces paramètres avec \(0<|d|\le Y\). »
- **Forme d’obstacle levé** — Contrôler le poids des exceptions dans la moyenne. — ancrage : « Même rares, de grands rangs pourraient peser dans la moyenne. »
- **Ce que l’outil ne donne pas** — Les moments supérieurs du corollaire concernent le rang algébrique.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict — Un argument de parité de M1 permet de retrouver directement le mot manquant du cycle 13 à partir des comptes déjà calculés, dès qu’une omission unique est garantie.** Les conclusions arithmétiques sur les courbes elliptiques ne donnent, à elles seules, aucune borne pour P contre NP.

## Ce que démontrent les deux manuscrits

On fixe une courbe elliptique \(E\) sur les rationnels. À chaque entier non nul \(d\) sans facteur carré, positif ou négatif, est associée une courbe apparentée, sa *torsion quadratique* \(E^{(d)}\). Son rang analytique \(a_d\) est l’ordre d’annulation de sa fonction \(L\) en \(s=1\). Il vaut zéro si cette fonction y est non nulle, un si elle y a un zéro simple. La population \(D(Y)\) réunit tous ces paramètres avec \(0<|d|\le Y\). La hauteur \(Y\) fixe l’étendue du comptage. [M1, p. 2, introduction ; M2, p. 1, introduction].

**M1 établit les fréquences.** Pour toute courbe \(E/\mathbb Q\) fixée et chaque \(j\in\{0,1\}\), la proportion des \(d\in D(Y)\) tels que \(a_d=j\) tend vers \(1/2\) lorsque \(Y\) tend vers l’infini. Les rangs au moins deux ont donc densité zéro. L’étape ponctuelle porte sur le groupe de Selmer associé à toutes les puissances de deux. Lorsque son corang vaut zéro ou un, le rang analytique et le rang du groupe des points rationnels valent ce corang, et le groupe de Tate–Shafarevich est fini. M1 associe cette implication à la distribution des corangs de Smith et justifie le passage des entiers signés aux entiers signés sans facteur carré. [M1, p. 2, théorèmes 1.1 et 1.2, et p. 123–124, §14]. [M1, manuscrit figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Goldfelds-analytic-density-conjecture-and-the-2-converse-for-elliptic-curves-October-7-2026/paper.pdf)

**M2 établit la moyenne.** Même rares, de grands rangs pourraient peser dans la moyenne. Pour chaque \(E\), M2 obtient une constante \(C_E>0\) et un entier \(R_E\ge1\) tels que, pour tout entier \(R\ge R_E\),

\[
\limsup_{Y\to\infty}\frac1Y
   \sum_{\substack{d\in D(Y)\\a_d>R}} a_d\ \le\ \frac{C_E}{R}.
\]

À seuil \(R\) fixé, les rangs de 2 à \(R\) contribuent au plus \(R\) fois leur effectif, soit \(o(Y)\) par M1. On fait ensuite tendre \(R\) vers l’infini. Comme \(|D(Y)|\) est asymptotiquement proportionnel à \(Y\), les rangs au moins deux ont une contribution moyenne nulle à la limite. Le rang un fournit alors la moyenne limite \(1/2\). Les moments d’ordre supérieur annoncés séparément au corollaire 1.3 concernent le rang **algébrique** et un ordre fixé. [M2, p. 1–2, théorèmes 1.1 et 1.2, corollaire 1.3 ; p. 38–39, §6.3–6.4]. [M2, manuscrit figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-mean-analytic-rank-of-quadratic-twists-of-elliptic-curves-October-6-2026/paper.pdf)

## Du cube binaire de M1 au cycle 13

**Fait du manuscrit.** Pour trouver un sommet non nul vérifiant des congruences simultanées, M1 utilise l’argument de Chevalley–Warning. Sur les mots de \(k\) bits, tout monôme de degré strictement inférieur à \(k\) omet une variable. Sa somme modulo deux vaut zéro, puisque les mots qui ne diffèrent que par cette variable contribuent par paires. La même annulation vaut pour tout polynôme de degré inférieur à \(k\). [M1, p. 83, preuve du lemme 11.4].

**Fait du laboratoire.** Le cycle 13 étudie le support projeté \(R\), l’ensemble des mots visibles ayant au moins un prolongement satisfaisant les clauses. Chaque mot compte une fois, même si plusieurs prolongements existent. Dans le modèle intact \(T\), une valeur du bit de garde laisse libres les autres bits et l’autre impose une parité. Le détecteur calcule le cardinal de \(R\) et, pour chaque bit, la différence entre les effectifs à un et à zéro. Il retrouve un éventuel mot manquant par comparaison exacte de diagrammes. [Démonstration du cycle 13](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md)

**Inférence de transfert.** L’objet commun est une somme modulo deux sur le cube des mots visibles. Sur \(\mathbb F_2\), l’indicatrice de \(T\) s’écrit \(1+A B\), où \(A\) indique que la garde est active et \(B\) que la parité des données est incorrecte. Les deux facteurs sont affines. Pour chaque coordonnée \(i\), le polynôme \(x_i(1+A B)\) a donc degré au plus trois. Dès que \(k\ge4\), sa somme est nulle modulo deux par l’argument de M1. Autrement dit, dans \(T\), le nombre de mots ayant leur bit \(i\) à un est pair, pour tout \(i\).

Si \(R=T\setminus\{w\}\), ce nombre devient impair précisément aux positions où \(w_i=1\). **Le XOR de tous les mots de \(R\) est donc \(w\)**, quelle que soit la garde. Pour l’obtenir sans énumérer les mots, il suffit de lire le cardinal \(N=|R|\) et les marges déjà calculées \(m_i=\#(x_i=1)-\#(x_i=0)\) dans \(R\). Le bit cherché est \(((N+m_i)/2)\bmod 2\). Avec plusieurs omissions ou des intrus, ce calcul donne le XOR de toutes les différences. La comparaison exacte conserve son rôle de certification et le coût de la projection préalable demeure à la charge du détecteur. [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Portée et limites du cycle 13]]

**Calcul refait.** Pour le témoin à quatre bits, la garde placée en dernier impose la parité paire lorsqu’elle vaut zéro. Les douze mots intacts ont pour effectifs à un \((6,6,6,8)\). Le retrait de \(1010\) donne \((5,6,5,8)\), dont les parités restituent \(1010\). J’ai aussi énuméré les modèles de 4 à 8 bits, en variant la position et la valeur active de la garde, la phase de parité et chaque mot admis à retirer. Le XOR des mots restants a retrouvé l’omission dans les 10 656 cas. La preuve de degré couvre tout \(k\ge4\). [Témoin à quatre bits du laboratoire](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0013-experience.md)

## Portée de la lecture

Lecture ciblée des énoncés, de la stratégie et des déductions finales dans M1, p. PDF 1–5, 83–84 et 123–124, et M2, p. PDF 1–4 et 38–39. Contrôle visuel à 200 ppp de M1, p. 2 et 83, et de M2, p. 1–2. La contre-lecture a vérifié les deux signes de \(d\), les deux dénominateurs \(Y\) et \(|D(Y)|\), l’ordre des limites et la promesse requise pour identifier un mot. L’index Lean fourni ne répertorie aucun des deux titres. Les contrôles ont été menés par un seul lecteur, sans compilation locale ni audit indépendant des preuves arithmétiques.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages qui appellent les travaux. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Goldfelds-analytic-density-conjecture-and-the-2-converse-for-elliptic-curves-October-7-2026/paper.pdf) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-mean-analytic-rank-of-quadratic-twists-of-elliptic-curves-October-6-2026/paper.pdf)

La [liste complète des 59 travaux](../../../laboratoire/02_LITERATURE/openai-math-006-travaux-anterieurs.md) donne le passage d’emploi dans chaque manuscrit. Les entrées ci-dessous portent sur les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Alexander Smith, *The Birch and Swinnerton-Dyer conjecture implies Goldfeld's conjecture* | 2025 | Donne les densités de corang zéro et un dans toute famille fixée de tordues. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Goldfelds-analytic-density-conjecture-and-the-2-converse-for-elliptic-curves-October-7-2026/build/sections/00-introduction.tex#L158) | à verser |
| Li Cai, Jie Shu et Ye Tian, *Explicit Gross–Zagier and Waldspurger formulae* | 2014 | Relie les hauteurs de points et le petit rang analytique au rang rationnel et à la finitude. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Goldfelds-analytic-density-conjecture-and-the-2-converse-for-elliptic-curves-October-7-2026/build/sections/03-heegner.tex#L21) | à verser |
| Claude Chevalley, *Démonstration d'une hypothèse de M. Artin* | 1935 | Donne l’argument de degré et de parité sur le cube, également repris dans le transfert de la fiche. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Goldfelds-analytic-density-conjecture-and-the-2-converse-for-elliptic-curves-October-7-2026/build/sections/02-binary-algebra.tex#L208) | à verser |
| Ewald Warning, *Bemerkung zur vorstehenden Arbeit von Herrn Chevalley* | 1935 | Donne l’argument de degré et de parité sur le cube, également repris dans le transfert de la fiche. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Goldfelds-analytic-density-conjecture-and-the-2-converse-for-elliptic-curves-October-7-2026/build/sections/02-binary-algebra.tex#L208) | à verser |
| OpenAI, *Goldfeld's analytic density conjecture and the 2-converse for elliptic curves* | 2026 | Fournit les fréquences limites des rangs analytiques zéro et un qui complètent la borne de queue. [M2, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-mean-analytic-rank-of-quadratic-twists-of-elliptic-curves-October-6-2026/build/sections/introduction.tex#L36) | [[3 - Veille OpenAI Math/openai-math-006\|Famille 006]] |
| Maksym Radziwiłł et Kannan Soundararajan, *Moments and distribution of central L-values of quadratic twists of elliptic curves* | 2015 | Fournit le signe et les moments de dérivées pour les tordues auxiliaires. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Goldfelds-analytic-density-conjecture-and-the-2-converse-for-elliptic-curves-October-7-2026/build/sections/01-preliminaries.tex#L119) Fournit le découpage en blocs de premiers et les exponentielles tronquées. [M2, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-mean-analytic-rank-of-quadratic-twists-of-elliptic-curves-October-6-2026/build/sections/model.tex#L120) | à verser |
| Peter Koymans et Alexander Smith, *Tamagawa Ratios and Unbounded Selmer Moments* | 2026 | Borne les moments du rang algébrique au corollaire sur les moments supérieurs. [M2, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-mean-analytic-rank-of-quadratic-twists-of-elliptic-curves-October-6-2026/build/sections/algebraic.tex#L31) | à verser |

## Liaisons

- résout : [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Retrouver la garde d’une parité et le mot qui manque]] (retrouve par la parité des marges le mot manquant étudié dans)

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-006/README.md`](../../../fiches/openai-math-006/README.md)
