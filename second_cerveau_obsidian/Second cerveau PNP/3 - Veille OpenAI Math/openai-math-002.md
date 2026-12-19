---
aliases:
  - "Famille 002 · La formule complète de Birch et Swinnerton-Dyer en petit corang de Selmer"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-002/README.md"
---

# Famille 002 · La formule complète de Birch et Swinnerton-Dyer en petit corang de Selmer

Statut — Résultat arithmétique sous hypothèse de petit corang, présenté dans trois prépublications  
Relevé — 2026-11-28  
Mots-clés — courbes elliptiques, groupes de Selmer, rang, formule de Birch et Swinnerton-Dyer, P contre NP  
Concepts — promesse, comptage, decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 16)

## Questions et réponses

**Comment déterminer le premier coefficient non nul d’une fonction quand on connaît seulement une donnée arithmétique en un nombre premier ?** Pour la courbe considérée, un corang égal à zéro ou un en un seul premier suffit à déterminer l’ordre d’annulation. Le manuscrit compare ensuite le coefficient prévu et le coefficient analytique à chaque premier. Leur quotient positif vaut alors un.

**Quelle hypothèse de Selmer donne accès à la formule complète de Birch et Swinnerton-Dyer ?** Pour une courbe elliptique sur les rationnels, le petit corang, zéro ou un, porte sur le groupe de Selmer à toutes les puissances d’un premier. Connaître seulement le rang de Mordell–Weil laisse cette hypothèse à vérifier.

**L’ordre du groupe de Tate–Shafarevich pourrait-il compter directement les doubles allumages ?** Toute courbe possède l’élément neutre de ce groupe, alors que certaines formules promises ont zéro double allumage. Une réduction aurait besoin d’une autre façon de lire la réponse.

## En mots simples

On cherche le premier coefficient qui subsiste lorsqu’une fonction s’annule en un point. Une information sur la courbe en un seul nombre premier permet déjà de savoir à quel ordre il faut regarder. Pour fixer la valeur exacte, on vérifie la puissance de chaque nombre premier dans le quotient de deux quantités. Ce quotient est une fraction positive. Une fois la fraction simplifiée, aucun premier ne divise son numérateur ni son dénominateur.

## Ce qui a débloqué

- **Familles** — local-global, invariants
- **Sphère de départ** — théorie des nombres
- **Transformation** — Ramener l’égalité exacte de deux rationnels positifs à l’égalité de leurs valuations en chaque premier.
- **Sphère d’accueil** — théorie des nombres
- **Outil** — Comparer le facteur en deux de M3 et les facteurs impairs de M1. — ancrage : « Avec M3, le quotient \(Q_E/\#\operatorname{Sha}(E/\mathbb Q)\) est donc un rationnel positif de valuation nulle à tout premier. »
- **Hypothèse qui rend l’outil applicable** — La courbe est définie sur les rationnels et le corang complet vaut zéro ou un à un premier. — ancrage : « Pour toute courbe \(E/\mathbb Q\), il suffit qu’**un seul** premier \(q\) vérifie \(s_q(E)\in\{0,1\}\). »
- **Forme d’obstacle levé** — Reconstituer la valeur du quotient en assemblant toutes ses valuations. — ancrage : « Écrit en fraction irréductible, son numérateur et son dénominateur n’ont aucun facteur premier. »
- **Ce que l’outil ne donne pas** — Connaître le seul rang du groupe des points rationnels laisse le corang à contrôler.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict — Aucun appui établi pour conclure que P = NP ou que P ≠ NP.** La famille détermine un coefficient analytique exact à partir des invariants d’une courbe elliptique. Il manque une traduction qui relie ce résultat à la réponse d’une instance de SAT et dont le coût soit maîtrisé en fonction de la longueur des clauses.

## Ce que disent les manuscrits

Pour une courbe elliptique \(E\) sur les rationnels, le **rang** compte les générateurs indépendants du groupe des points rationnels, une fois écartés les points d’ordre fini. Le **rang analytique** est l’ordre d’annulation de la fonction \(L(E,s)\) en \(s=1\). La question est double. Peut-on déterminer cet ordre, puis la valeur du premier coefficient non nul du développement de \(L\) en ce point ? La famille part du groupe de Selmer complet, construit avec toutes les puissances d’un premier \(q\) et les conditions locales de Kummer à chaque place. On note \(s_q(E)\) son corang sur \(\mathbb Z_q\). Tous les numéros de page ci-dessous sont ceux des PDF. [M1, p. 3, § 1.1]

**M1 — La formule complète.** Pour toute courbe \(E/\mathbb Q\), il suffit qu’**un seul** premier \(q\) vérifie \(s_q(E)\in\{0,1\}\). Alors le rang et le rang analytique valent tous deux \(r=s_q(E)\), le groupe de Tate–Shafarevich \(\operatorname{Sha}(E/\mathbb Q)\) est fini et
\[
\frac{L^{(r)}(E,1)}{r!}
=
\frac{\Omega_E\,\operatorname{Reg}_E\,\#\operatorname{Sha}(E/\mathbb Q)
      \prod_{\ell\ \mathrm{premier}}c_\ell(E)}
     {(\#E(\mathbb Q)_{\mathrm{tors}})^2}.
\]
À gauche, on lit \(L(E,1)\) en rang zéro et \(L'(E,1)\) en rang un. À droite, la période \(\Omega_E\) comprend toutes les composantes réelles. Le régulateur est calculé sur une base de tout le groupe libre et vaut \(1\) en rang zéro. Les \(c_\ell(E)\) sont les nombres de Tamagawa aux places finies. L’ordre du groupe de torsion figure **au carré au dénominateur**. Le théorème couvre tous les types de réduction, la torsion rationnelle, les isogénies, la multiplication complexe et les représentations résiduelles sans hypothèse supplémentaire. La seule connaissance d’un rang de Mordell–Weil au plus un ne suffit pas à invoquer son énoncé. [M1, p. 3, théorème 1.1 et formule (1.2)] · [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/exact-bsd-low-selmer-corank.pdf)

**M2 — Le rang et la finitude.** Pour tout \(E/\mathbb Q\), tout premier \(p\), y compris \(2\), et tout \(r\in\{0,1\}\), l’égalité \(s_p(E)=r\) entraîne l’égalité des deux rangs à \(r\) et la finitude du **groupe entier** de Tate–Shafarevich. La suite exacte de Kummer donne ensuite \(s_\ell(E)=r\) à chaque premier \(\ell\). C’est ce qui permet à M1 de passer du premier de l’hypothèse au premier \(2\). Une application concrète de M2 porte sur tout premier \(\ell\equiv4,7,8\pmod 9\) : la cubique \(X^3+Y^3=\ell Z^3\) a rang un et \(\ell\) est somme de deux cubes rationnels. Pour \(\ell=7\), on vérifie directement \(2^3+(-1)^3=7\). Ce calcul vérifie la représentation dans un cas. [M2, p. 3, théorème 1.1 et suite de Kummer] [M2, p. 69–70, corollaire 10.1] · [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/main.pdf)

**M3 — Le facteur au premier \(2\).** Appelons \(Q_E\) la quantité obtenue en isolant \(\#\operatorname{Sha}(E/\mathbb Q)\) dans la formule de M1. Pour tout \(E/\mathbb Q\) tel que \(s_2(E)\leq1\), M3 établit les conclusions de rang et de finitude, puis \(Q_E\in\mathbb Q_{>0}\) et
\[
v_2(Q_E)=v_2\!\left(\#\operatorname{Sha}(E/\mathbb Q)\right).
\]
Autrement dit, les deux quantités contiennent exactement la même puissance de \(2\). Le corollaire 1.2 accepte un petit corang à un premier quelconque grâce à M2. Sa conclusion sur le coefficient reste celle au premier \(2\). Pour les tordues quadratiques d’une courbe fixée, paramétrées par les entiers non nuls sans facteur carré des deux signes et ordonnés par valeur absolue, M3 donne aussi une densité de \(1/2\) pour chacun des corangs \(0\) et \(1\). [M3, p. 4, théorème 1.1 et corollaire 1.2] [M3, p. 159–160, corollaire 16.1] · [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-two-primary-Birch-Swinnerton-Dyer-formula-in-Selmer-corank-at-most-one-October-6-2026/paper.pdf)

**Le passage à l’égalité exacte.** M1 apporte l’égalité des valuations à **chaque premier impair** \(p\), indépendamment du premier \(q\) de départ. Avec M3, le quotient \(Q_E/\#\operatorname{Sha}(E/\mathbb Q)\) est donc un rationnel positif de valuation nulle à tout premier. Écrit en fraction irréductible, son numérateur et son dénominateur n’ont aucun facteur premier. Le quotient vaut donc \(1\). [M1, p. 7, théorèmes 2.1–2.2] [M1, p. 91, proposition 10.4] [M1, p. 92, preuve du théorème 1.1]

## Le test du laboratoire et la limite du transfert

**Fait du laboratoire.** Le cycle 18 transforme en temps polynomial toute 3-CNF \(F\) en un montage satisfaisable à deux lampes individuellement équilibrées. Le nombre de modèles qui allument les deux lampes est exactement le nombre de solutions de \(F\). Le cycle démontre qu’un décideur uniforme polynomial sur **tous** les montages promis existe si et seulement si P = NP. Son temps se mesure en bits de l’entrée explicite, clauses et noms des lampes compris. [Énoncé du cycle 18](../../../laboratoire/01_PROBLEM/cycle-0018/spec.md) · [Démonstration et coût de la réduction](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Calcul sur le témoin local.** J’ai énuméré les huit affectations de \(a,b,c\) et les deux valeurs de la première lampe. Pour \(a\land b\land c\land a\), les effectifs des sorties \(00,01,10,11\) sont \((1,7,7,1)\). Remplacer le dernier \(a\) par \(\neg a\) donne \((0,8,8,0)\). Chaque lampe s’allume toujours dans huit modèles sur seize, mais le nombre de doubles allumages passe de \(1\) à \(0\). Cette réfutation porte sur la lecture des marges. Un décideur du cycle reçoit les clauses entières. [Mémoire des réfutations, C-182](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md)

**Inférence de transfert.** L’objet commun le plus précis est un cardinal fini. Une différence suffit à écarter l’identification directe des deux comptes : \(\operatorname{Sha}(E/\mathbb Q)\) contient toujours son élément neutre, donc son ordre est au moins \(1\), tandis que le nombre de doubles allumages peut être nul. Pour exploiter autrement la formule, il faudrait construire, pour chaque entrée booléenne, une courbe satisfaisant la condition de corang, puis montrer comment en lire la réponse en temps polynomial dans la longueur de cette entrée. Les trois manuscrits ne fournissent ni cette réduction, ni une borne de coût en bits pour une telle décision, ni une borne inférieure sur les circuits du laboratoire.

## Portée des contrôles

J’ai contrôlé la continuité de la pagination des trois textes en cache (94, 82 et 164 pages), relevé les quantificateurs avant rédaction et confronté les énoncés aux fins de preuve. J’ai regardé les rendus à 200 dpi de M1 p. 3, 91 et 92, M2 p. 3 et 69, et M3 p. 4, 159 et 160. La contre-lecture a porté sur le premier de l’hypothèse, les premiers de la conclusion, la finitude du groupe entier et les normalisations de la formule. Ces contrôles ciblés par un seul lecteur laissent les démonstrations intermédiaires et leurs dépendances sans audit indépendant.

L’index officiel `formalization.yaml` fourni avec la révision `3344da59991ed94f9ba711217b29c1d760badfa6` ne répertorie de déclaration principale pour aucun des trois manuscrits. Aucune compilation Lean de leur théorème BSD n’est donc attestée par cet index et je n’en ai reproduit aucune. Pour le cycle 18, le laboratoire consigne séparément une compilation réussie des lemmes sur les sorties des lampes. Cette compilation a été rapportée par ses auteurs, sans réexécution pour cette fiche. [Périmètre et reçu Lean du cycle 18](../../../laboratoire/06_LEAN/CYC-0018/formalisation.md)

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages qui appellent les travaux. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/exact-bsd-low-selmer-corank.pdf) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/main.pdf) · [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-two-primary-Birch-Swinnerton-Dyer-formula-in-Selmer-corank-at-most-one-October-6-2026/paper.pdf)

La [liste complète des 103 travaux](../../../laboratoire/02_LITERATURE/openai-math-002-travaux-anterieurs.md) donne le passage d’emploi dans chaque manuscrit. Les entrées ci-dessous portent sur les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, *Goldfeld's analytic density conjecture and the 2-converse for elliptic curves* | 2026 | Fournit la densité de tordues qui permet de choisir les corps quadratiques auxiliaires. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/build/sections/02-classical.tex#L110) Donne la réciproque au premier deux et les tordues auxiliaires de rang analytique prescrit. [M2, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/build/sections/01-introduction.tex#L127) Donne les densités de corang pour le corollaire sur les tordues. [M3, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-two-primary-Birch-Swinnerton-Dyer-formula-in-Selmer-corank-at-most-one-October-6-2026/build/sections/01-introduction.tex#L99) | [[3 - Veille OpenAI Math/openai-math-006\|Famille 006]] |
| OpenAI, *The Selmer converse for elliptic curves at every prime* | 2026 | Donne la réciproque du petit corang à tout premier et le calcul local thêta réutilisé. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/build/sections/02-classical.tex#L36) Transporte à deux le petit corang connu en un premier quelconque dans le corollaire. [M3, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-two-primary-Birch-Swinnerton-Dyer-formula-in-Selmer-corank-at-most-one-October-6-2026/build/sections/01-introduction.tex#L85) | [[3 - Veille OpenAI Math/openai-math-002\|Famille 002]] |
| OpenAI, *The two-primary Birch–Swinnerton-Dyer formula in Selmer corank at most one* | 2026 | Donne l’égalité de valuations au premier deux. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/build/sections/01-introduction.tex#L66) | [[3 - Veille OpenAI Math/openai-math-002\|Famille 002]] |
| A. A. Burungale et M. Flach, *The conjecture of Birch and Swinnerton-Dyer for certain elliptic curves with complex multiplication* | 2024 | Donne la formule exacte pour les courbes à multiplication complexe dans le cas maximal requis. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/build/sections/10-center.tex#L181) Fournit les unités elliptiques normiquement compatibles et leur normalisation. [M3, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-two-primary-Birch-Swinnerton-Dyer-formula-in-Selmer-corank-at-most-one-October-6-2026/build/sections/11-cm.tex#L134) | à verser |
| Kazuya Kato, *p-adic Hodge theory and values of zeta functions of modular forms* | 2004 | Fournit la loi de réciprocité des classes de zêta et la non-annulation cyclotomique utilisée. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/build/sections/05-single.tex#L340) Donne la réciprocité explicite qui identifie la période de la classe. [M3, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-two-primary-Birch-Swinnerton-Dyer-formula-in-Selmer-corank-at-most-one-October-6-2026/build/sections/05-positive-determinant.tex#L432) | à verser |
| Ph. Satgé, *Quelques résultats sur les entiers qui sont somme des cubes de deux rationnels* | 1987 | Calcule les deux groupes de descente de dimension un pour l’application aux sommes de cubes. [M2, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/build/sections/10-sylvester-cube-sums.tex#L62) | à verser |
| Benedict H. Gross et Don B. Zagier, *Heegner points and derivatives of L-series* | 1986 | Déduit l’égalité des rangs et la finitude du groupe de défaut en petit rang analytique. [M1, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/build/sections/02-classical.tex#L66) Identifie les coordonnées CM et les hauteurs des traces de points de Heegner. [M2, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Selmer-converse-for-elliptic-curves-at-every-prime-October-7-2026/build/sections/03-tame-deformation.tex#L800) Exprime les hauteurs de Heegner avec la normalisation absolue requise. [M3, passage](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-two-primary-Birch-Swinnerton-Dyer-formula-in-Selmer-corank-at-most-one-October-6-2026/build/sections/02-classical.tex#L75) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-002/README.md`](../../../fiches/openai-math-002/README.md)
