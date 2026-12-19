---
aliases:
  - "Famille 016 · Combien de rencontres exceptionnelles sur une courbe ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-016/README.md"
---

# Famille 016 · Combien de rencontres exceptionnelles sur une courbe ?

Statut — Aucun appui établi pour une conclusion P/NP du laboratoire.  
Relevé — 2026-11-28  
Mots-clés — Zilber–Pink, intersections atypiques, variétés abéliennes, espace de Siegel, finitude  
Concepts — decision, comptage, uniforme, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 17)

## Questions et réponses

**Comment montrer qu’une courbe ne rencontre qu’un nombre fini de points exceptionnels quand on autorise une infinité de courbes spéciales ?** Dans l’espace des surfaces abéliennes principalement polarisées, les manuscrits traitent séparément trois types de courbes spéciales. Leur classification et la finitude des points spéciaux sur la courbe générique permettent de réunir ces conclusions.

**Pourquoi la finitude des intersections exceptionnelles exige-t-elle de contrôler toute une famille de courbes spéciales ?** Deux courbes fixées dans un espace de dimension trois ont une intersection attendue de dimension −1. Même si chaque intersection exceptionnelle est finie, une infinité de courbes peut en fournir une infinité au total.

**La finitude par courbe permet-elle de décider la non-vacuité d’une intersection de conditions SAT ?** Pour les deux lampes, il faudrait traduire la formule en données géométriques préservant la non-vacuité et la décider en temps polynomial dans la taille des clauses.

## En mots simples

Deux courbes peuvent se rencontrer en un nombre fini de points. Cela laisse ouverte la possibilité qu’une infinité de courbes différentes fournissent chaque fois un nouveau point. Les manuscrits regroupent les rencontres possibles en un petit nombre de types. Pour une courbe qui satisfait les hypothèses, ils montrent que même en faisant varier toutes les courbes d’un type, on ne recueille qu’un nombre fini de points.

## Ce qui a débloqué

- **Familles** — décomposition, combinatoire
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Pour les courbes de M2 à M4, séparer les rencontres par type d’endomorphismes et comparer la taille des orbites arithmétiques au comptage des points.
- **Sphère d’accueil** — théorie des nombres
- **Outil** — M4 réunit le cas des carrés elliptiques, les deux théorèmes compagnons et le cas des points spéciaux à l’aide de la classification. — ancrage : « Ce troisième résultat, les deux résultats compagnons, la classification des courbes spéciales et le théorème d’André–Oort pour les points spéciaux donnent ensemble la finitude de l’intersection de $C$ avec la réunion de **toutes** les sous-variétés spéciales de dimension au plus un, translatées de Hecke comprises. »
- **Hypothèse qui rend l’outil applicable** — Pour M2 à M4, la courbe algébrique sur les nombres algébriques est irréductible et générique au sens de Hodge. — ancrage : « Dans les trois énoncés, $C$ est une courbe algébrique non vide, fermée, réduite et irréductible, définie sur les nombres algébriques $\overline{\mathbb Q}$. Elle est générique au sens de Hodge, c’est-à-dire qu’aucune sous-variété spéciale propre de $\mathcal A_2$ ne la contient. »
- **Forme d’obstacle levé** — Il fallait borner la réunion des rencontres quand la seconde courbe varie. — ancrage : « Même si chaque rencontre donne peu de points, leur réunion pourrait en donner une infinité. »
- **Ce que l’outil ne donne pas** — Dans le cadre abélien de M1, la finitude des composantes maximales ne donne pas de borne sur leur nombre que l’on sache calculer.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet


## Ce que démontrent les manuscrits

Deux courbes dans un espace de dimension trois peuvent se manquer entièrement. Le calcul de dimension attendue donne $1+1-3=-1$, si bien qu’un seul point commun est déjà exceptionnel. La difficulté apparaît quand on fixe la première courbe et qu’on fait varier la seconde parmi une infinité de courbes spéciales. Même si chaque rencontre donne peu de points, leur réunion pourrait en donner une infinité. M2 à M4 établissent la finitude de cette réunion dans l’espace de Siegel. M1 traite la notion apparentée d’intersection atypique à l’intérieur d’une variété abélienne. [M2, p. 1, introduction] [M4, p. 3, théorème 1.3]

**M1 · Les composantes exceptionnelles maximales.** Soient un corps de nombres $K$, une variété abélienne $A$ sur $K$ de dimension quelconque et une sous-variété fermée irréductible $X$ sur la clôture algébrique de $K$. On appelle spéciale une sous-variété abélienne translatée par un point d’ordre fini. Soit $S$ la plus petite sous-variété spéciale contenant $X$. Pour chaque sous-variété spéciale $T$ de $S$, une composante irréductible $Y$ de $X\cap T$ est atypique si $\dim Y>\dim X+\dim T-\dim S$. Quand $T$ varie, il n’y a qu’un nombre fini de composantes atypiques maximales pour l’inclusion. Elles peuvent avoir une dimension positive et la liste peut être vide. Le texte précise que le théorème ne donne aucune borne effective ou uniforme sur leur nombre. [M1, p. 2, formule (1.2) et théorème 1.1] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Abelian-Zilber-Pink-Conjecture-September-24-2026/paper.pdf)

**Le cadre des trois autres manuscrits.** Un point $s$ de l’espace de Siegel $\mathcal A_2$ représente une surface abélienne principalement polarisée $A_s$. Dans les trois énoncés, $C$ est une courbe algébrique non vide, fermée, réduite et irréductible, définie sur les nombres algébriques $\overline{\mathbb Q}$. Elle est générique au sens de Hodge, c’est-à-dire qu’aucune sous-variété spéciale propre de $\mathcal A_2$ ne la contient. Aucune rencontre de $C$ avec le bord d’une compactification n’est requise. [M2, p. 1, théorème 1.1] [M4, p. 2–3, théorèmes 1.1–1.3]

- **M2 · Deux facteurs elliptiques.** Pour toute telle $C$, seuls un nombre fini de ses points algébriques représentent un produit de deux courbes elliptiques à isogénie près, dont au moins une admet la multiplication complexe. Les deux peuvent l’admettre. Une isogénie est un morphisme de groupes surjectif à noyau fini. Son degré peut varier et elle n’a pas à préserver la polarisation. Dans le cas mixte où exactement un facteur admet la multiplication complexe, le théorème 1.2 minore la taille de l’orbite de Galois par une constante positive fois la complexité arithmétique du point à la puissance $1/42$. Cette complexité est le maximum du degré minimal d’isogénie depuis un produit et de la valeur absolue du discriminant de l’ordre du facteur à multiplication complexe de ce produit minimal. La constante dépend de $C$ et de son corps de définition fixé. [M2, p. 1–2, théorèmes 1.1 et 1.2] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-E-times-CM-Component-of-Zilber-Pink-for-Curves-in-A2-September-24-2026/paper.pdf)
- **M3 · La branche quaternionique.** Pour toute telle $C$, seuls un nombre fini de ses points algébriques ont pour algèbre rationnelle *entière* des endomorphismes géométriques de $A_s$ une algèbre de quaternions à division sur $\mathbb Q$, déployée sur $\mathbb R$. L’égalité avec l’algèbre entière est indispensable. Un plongement dans une algèbre plus grande ne suffit pas. Le discriminant et l’ordre peuvent varier. [M3, p. 2, théorème 1.1 et p. 43, fin de la preuve] [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quaternionic-Division-Points-on-Curves-in-the-Siegel-Threefold-September-24-2026/paper.pdf)
- **M4 · Les carrés elliptiques et la réunion finale.** Pour toute telle $C$, seuls un nombre fini de ses points algébriques représentent une surface isogène au carré d’une courbe elliptique sans multiplication complexe. Ici l’algèbre rationnelle des endomorphismes est celle des matrices $2\times2$ sur $\mathbb Q$. Ce troisième résultat, les deux résultats compagnons, la classification des courbes spéciales et le théorème d’André–Oort pour les points spéciaux donnent ensemble la finitude de l’intersection de $C$ avec la réunion de **toutes** les sous-variétés spéciales de dimension au plus un, translatées de Hecke comprises. [M4, p. 2, théorème 1.1, p. 3, théorème 1.3 et p. 51–52, § 8.5] [Manuscrit M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Elliptic-Squares-and-Zilber-Pink-for-Curves-in-A2-September-24-2026/paper.pdf)

## Ce que demande le cycle des deux lampes

**Fait du laboratoire.** Le cycle 18 construit, à partir d’une formule $F$, deux lampes $U,V$ équilibrées sur les états complets du montage. $U$ est libre. $V$ copie $U$ si $F$ est vraie et prend sa valeur opposée sinon. Le nombre de doubles allumages est exactement le nombre de solutions de $F$. L’entrée informatique est la liste des clauses. Le coût de la traduction est polynomial en sa longueur. [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Construction et témoins du cycle 18]]

**Test refait.** Pour $F=a\land b\land c\land a$, l’énumération des seize quadruplets $(a,b,c,U)$ donne respectivement $1,7,7,1$ états pour les sorties $00,01,10,11$. Remplacer le dernier $a$ par $\neg a$ donne $0,8,8,0$. Les deux ensembles de doubles allumages sont finis. L’un est vide, l’autre contient un état.

**Inférence et verdict.** L’objet commun est une intersection, celle de deux conditions d’allumage dans le cycle. Les quatre manuscrits quantifient sur des objets géométriques, sans fixer de longueur d’entrée binaire. Pour en déduire un décideur pour le cycle 18, il faudrait traduire les clauses en données géométriques en préservant la non-vacuité, puis décider cette non-vacuité en temps polynomial en la taille des clauses. La finitude par courbe et la borne inférieure sur une orbite de Galois laissent ces deux étapes ouvertes. **Aucun appui établi pour une conclusion P/NP.**

## Contrôles et portée

Lecture ciblée du texte paginé des introductions et des passages de conclusion de M1 (p. 39–40), M3 (p. 43) et M4 (p. 51–52). Vérification visuelle à 200 ppp de M1 p. 2, M2 p. 1–2, M3 p. 2 et M4 p. 2–3. La contre-lecture a porté sur l’inégalité stricte, la maximalité, le corps de base, l’exposant d’orbite, l’égalité des algèbres et la portée du mot « toutes » dans la réunion. L’index Lean fourni ne répertorie aucun des quatre titres à la révision citée. Un seul lecteur a contrôlé ces passages et énuméré les deux montages, sans compilation Lean, reproduction intégrale des preuves ni audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Abelian-Zilber-Pink-Conjecture-September-24-2026/paper.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-E-times-CM-Component-of-Zilber-Pink-for-Curves-in-A2-September-24-2026/paper.pdf), [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quaternionic-Division-Points-on-Curves-in-the-Siegel-Threefold-September-24-2026/paper.pdf), [M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Elliptic-Squares-and-Zilber-Pink-for-Curves-in-A2-September-24-2026/paper.pdf) et les passages qui citent ces travaux. Les références de la variante effective de M2 sont signalées comme telles. La finitude n’exige pas cette variante.

La [liste complète des 83 travaux](../../../laboratoire/02_LITERATURE/openai-math-016-travaux-anterieurs.md) donne les renvois pour chaque manuscrit. Les travaux suivants interviennent dans les étapes principales.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Fabrizio Barroero et Gabriel A. Dill, *On the Zilber–Pink conjecture for complex abelian varieties* | 2022 | M1 [2], p. 40 — Le théorème 1.9 ramène la finitude des sous-variétés optimales à celle de points optimaux dans des quotients. | à verser |
| Christopher Daw et Martin Orr, *Unlikely intersections with E×CM curves in A2* | 2021 | M2 [3], p. 13 — La minoration de l’orbite implique la finitude sur le lieu mixte par le théorème 1.2 dans sa version corrigée. | à verser |
| Christopher Daw et Martin Orr, *Quantitative reduction theory and unlikely intersections* | 2022 | M4 [DO22], p. 50 — La réduction quantitative contrôle la taille des données d’endomorphismes nécessaires au comptage. | à verser |
| Gabriel A. Dill, *Generalized Vojta–Rémond inequality* | 2020 | M1 [7], p. 18 — L’inégalité de hauteurs à seuils distincts traite les facteurs dont les hauteurs sont séparées. | à verser |
| David W. Masser et Gisbert Wüstholz, *Endomorphism estimates for abelian varieties* | 1994 | M3 [MW94], p. 22 — La borne d’endomorphismes dépend polynomialement de la hauteur et du degré du corps de définition. | à verser |
| OpenAI, *Quaternionic division points on curves in the Siegel threefold* | 2026 | M4 [Ope26a], p. 52 — Le théorème compagnon traite les points dont toute l’algèbre d’endomorphismes est quaternionique à division. | [[3 - Veille OpenAI Math/openai-math-016\|Fiche de famille 016]] |
| OpenAI, *The E×CM component of Zilber–Pink for curves in A2* | 2026 | M4 [Ope26b], p. 52 — Le théorème compagnon traite les produits elliptiques ayant un facteur à multiplication complexe. | [[3 - Veille OpenAI Math/openai-math-016\|Fiche de famille 016]] |
| Jonathan Pila et Jacob Tsimerman, *The André–Oort conjecture for the moduli space of abelian surfaces* | 2013 | M4 [PT13], p. 52 — La finitude des points spéciaux sur une courbe générique complète le traitement des courbes spéciales. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-016/README.md`](../../../fiches/openai-math-016/README.md)
