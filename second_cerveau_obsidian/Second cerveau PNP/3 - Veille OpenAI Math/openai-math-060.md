---
aliases:
  - "Famille 060 · Une coquille sphérique globale sur les surfaces de classe VII"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-060/README.md"
---

# Famille 060 · Une coquille sphérique globale sur les surfaces de classe VII

Statut — Prépublication de géométrie complexe lue sur pièces. Aucun appui établi pour P/NP.  
Relevé — 2026-11-28  
Mots-clés — coquille sphérique globale, surfaces complexes, courbes rationnelles, revêtement cyclique, 3-SAT  
Concepts — promesse, decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 21)

## Questions et réponses

**Comment trouver sur une surface un voisinage de sphère que l’on puisse retirer en laissant le reste connexe ?** Si un diviseur effectif non nul a une auto-intersection nulle, un premier critère donne la coquille. Dans l’autre cas, un comptage sur les revêtements force la présence du nombre de courbes rationnelles requis par un second critère.

**Quelles surfaces de classe VII possèdent une coquille sphérique globale d’après M1 ?** Le résultat concerne les surfaces complexes compactes connexes minimales dont le premier nombre de Betti est un, le second strictement positif et la dimension de Kodaira moins l’infini.

**Pourquoi la présence de cette coquille donne-t-elle un test constant sur une traduction de SAT qui vérifie toujours ces hypothèses ?** Toute surface ainsi produite possède la coquille. Pour distinguer les deux formules du test, leur traduction devrait faire varier une propriété géométrique avec la satisfaisabilité.

## En mots simples

On cherche une région qui entoure une sphère et dont le retrait laisse la surface en un seul morceau. Dans un premier cas, une courbe ou une somme de courbes suffit à garantir cette région. Dans l’autre cas, on compte des classes indépendantes sur des revêtements de plus en plus grands. S’il y avait trop peu de courbes sur la surface, leurs relevés ne pourraient pas fournir toutes ces classes. Le nombre de courbes ainsi obtenu assure l’existence de la région cherchée.

## Ce qui a débloqué

- **Familles** — contradiction, invariants
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Comparer la croissance du rang sur les revêtements avec le nombre d’orbites de courbes relevées. — ancrage : « Choisir $n$ tel que $n(b-r)>C_0$ donne $d>nr$, ce qui contredit la non-dégénérescence de l'accouplement d'intersection »
- **Hypothèse qui rend l’outil applicable** — Le défaut dans le nombre de classes indépendantes est borné indépendamment du degré du revêtement. — ancrage : « Pour chaque degré de revêtement fini $n\geq 1$, la construction fournit $d\geq nb-C_0$ classes indépendantes, avec une constante $C_0$ indépendante de $n$ »
- **Forme d’obstacle levé** — Forcer suffisamment de courbes rationnelles sur la surface pour conclure à l’existence de la coquille. — ancrage : « Les $b$ courbes rationnelles ainsi obtenues permettent d’appliquer le critère de Dloussky, Oeljeklaus et Toma »
- **Ce que l’outil ne donne pas** — La présence de la coquille est constante sur la classe de surfaces couverte.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit ([M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-Spherical-Shells-on-Minimal-Surfaces-of-Class-VII-September-24-2026/paper.pdf)) et les passages qui emploient ces travaux. Les renvois dans le tableau ouvrent le passage du manuscrit à la révision citée. La [liste complète des 19 travaux](../../../laboratoire/02_LITERATURE/coquilles-spheriques-globales-travaux-anterieurs.md) détaille leur rôle pour chaque manuscrit.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Dloussky, Oeljeklaus et Toma, *Class VII₀ surfaces with b₂ curves* | 2003 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-Spherical-Shells-on-Minimal-Surfaces-of-Class-VII-September-24-2026/build/sections/conclusion.tex#L234) Déduit la coquille de l’existence du nombre requis de courbes rationnelles. | à verser |
| Enoki, *Surfaces of class VII₀ with curves* | 1981 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-Spherical-Shells-on-Minimal-Surfaces-of-Class-VII-September-24-2026/build/paper.tex#L173) Donne la coquille en présence d’un diviseur effectif non nul de carré zéro. | à verser |

## Ce que démontre le manuscrit

Peut-on retirer d'une surface complexe une région qui entoure une sphère de dimension trois, tout en laissant le reste connexe ? M1, seul manuscrit de la famille, établit cette propriété pour toute surface complexe compacte et connexe $X$ dont les nombres de Betti vérifient $b_1(X)=1$ et $b_2(X)>0$, dont la dimension de Kodaira est $-\infty$, et qui est minimale. La minimalité exclut les courbes rationnelles lisses d'auto-intersection $-1$. La région recherchée doit conserver la structure complexe du modèle. Plus précisément, il existe un voisinage ouvert $U$ de la sphère unité $S^3$ dans $\mathbb C^2\setminus\{0\}$, un ouvert $\Sigma$ de $X$ et un biholomorphisme de $U$ sur $\Sigma$ tels que $X\setminus\Sigma$ soit connexe. [M1, p. 1, théorème 1.1]. [Manuscrit d’OpenAI du 24 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-Spherical-Shells-on-Minimal-Surfaces-of-Class-VII-September-24-2026/paper.pdf)

Si $X$ possède un diviseur effectif non nul d'auto-intersection zéro, un critère d’Enoki donne la coquille [M1, p. 5, proposition 2.1(i)]. Dans l'autre cas, le manuscrit construit des diviseurs sur un revêtement cyclique infini. Une étape analytique montre que chacune de leurs composantes irréductibles est compacte et a pour normalisation la droite projective complexe. Un même diviseur peut toutefois avoir une infinité de composantes [M1, p. 33, théorème 6.6 et p. 34, début du §7].

Écrivons $b=b_2(X)$. Pour chaque degré de revêtement fini $n\geq 1$, la construction fournit $d\geq nb-C_0$ classes indépendantes, avec une constante $C_0$ indépendante de $n$ [M1, p. 8–9, lemme 3.1]. S'il n'existait sur $X$ que $r<b$ courbes rationnelles, leurs relevés fourniraient au plus $nr$ orbites sous la translation de $n$ périodes. Choisir $n$ tel que $n(b-r)>C_0$ donne $d>nr$, ce qui contredit la non-dégénérescence de l'accouplement d'intersection [M1, p. 36, proposition 7.3]. Dans cette branche, l'indépendance des classes de courbes donne aussi la borne supérieure $b$. Les $b$ courbes rationnelles ainsi obtenues permettent d’appliquer le critère de Dloussky, Oeljeklaus et Toma [M1, p. 37, lemme 7.4 et fin de la preuve].

## Ce que mesure le laboratoire

Dans CYC-0029, l'objet fourni est une liste finie de clauses. Sur un cercle de contraintes complété par $t$ clauses supplémentaires, les agents bornent le temps de reconnaissance du cercle et de décision de la satisfaisabilité par $2^t$ fois un polynôme en la longueur encodée. Lorsque $t$ est libre, une réduction transporte toute instance de 3-SAT dans cette famille. [Rapport CYC-0029](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0029.md)

**Contrôle sur dix variables.** J'ai énuméré les $2^{10}=1\,024$ affectations du témoin. Ses 21 clauses ont 101 solutions. En imposant les huit clauses signées possibles sur les variables 1, 4 et 7, on obtient 28 clauses distinctes et zéro solution. L'une des huit était déjà présente et chaque affectation du trio en viole exactement une. Le même cercle figure donc dans une instance satisfaisable et dans une instance insatisfaisable. [Témoin DIMACS du cycle](../../../laboratoire/07_EXPERIMENTS/CYC-0029/temoin-10.cnf)

## Verdict et portée des contrôles

**Aucun appui établi pour une conclusion P/NP.** Le rapprochement porte sur l'existence d'une structure globale. Pour utiliser la présence d'une coquille comme réponse à SAT, il faudrait traduire les clauses en données géométriques de taille contrôlée et obtenir deux réponses distinctes pour les deux instances ci-dessus. Or toute surface qui vérifie les hypothèses du théorème possède une coquille. Une traduction envoyant les deux instances dans cette classe donnerait deux réponses positives. Le degré $n$ du revêtement sert à la démonstration et ne mesure aucune longueur d'entrée booléenne.

La lecture ciblée a porté sur l'énoncé, les deux branches de la preuve et l'argument de rang dans le texte paginé. J'ai comparé les hypothèses, les inégalités et la condition sur le complément aux images des pages PDF 1, 8, 36 et 37. Le contrôle d'énumération concerne uniquement le témoin et sa variante. L'index Lean fourni ne répertorie pas ce manuscrit. Aucune compilation Lean ni reproduction des estimations analytiques n'a été effectuée. La contre-lecture relève de la même lecture individuelle, sans audit indépendant.

## Liens Obsidian

- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-060/README.md`](../../../fiches/openai-math-060/README.md)
