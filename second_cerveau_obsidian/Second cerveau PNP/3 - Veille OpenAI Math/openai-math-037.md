---
aliases:
  - "Famille 037 · Le volume maximal d’un point singulier"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-037/README.md"
---

# Famille 037 · Le volume maximal d’un point singulier

Statut — Aucun appui établi aux conclusions P/NP du laboratoire.  
Relevé — 2026-11-28  
Mots-clés — volume normalisé, point double ordinaire, singularité klt, Gap-MCSP  
Concepts — borne, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 19)

## Questions et réponses

**Quel est le plus grand volume local possible en un point singulier, et que révèle le cas où ce volume est atteint ?** Pour les germes à bord nul de la fiche, le maximum en dimension quatre vaut 162. Seul le point double ordinaire l’atteint. Dans cette dimension, un volume au moins égal au seuil oblige le germe singulier à être une hypersurface.

**Quelle borne de volume normalisé distingue un point singulier klt d’un point lisse en dimension quatre ?** Sous les hypothèses du manuscrit, avec bord nul, un point singulier a volume normalisé au plus 162. Le volume au point lisse est 256.

**Quel lien serait nécessaire entre ce volume local et les circuits pour Gap-MCSP ?** Le volume utilise les termes dominants de longueurs de quotients puis un infimum sur les valuations. Le cycle 7 compte les tables exactes dans les fibres d’un circuit, qui devraient être reliées à ces germes.

## En mots simples

On mesure la croissance du nombre de fonctions locales qui restent distinctes quand on néglige celles qui s’annulent à un ordre élevé. On cherche la plus grande valeur que cette mesure puisse donner en un point singulier. En dimension quatre, atteindre le seuil force le voisinage du point à être décrit par une seule équation. Un résultat sur ces équations donne alors le maximum et reconnaît la forme du point qui l’atteint.

## Ce qui a débloqué

Le passage à une seule équation est celui de M2 en dimension quatre. M1 emploie ensuite cette dimension comme base et majore une densité par un supremum dans son étape de récurrence.

- **Familles** — réduction, invariants
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Au seuil en dimension quatre, ramener le germe au cas d’une intersection complète locale.
- **Sphère d’accueil** — algèbre
- **Outil** — M2 applique la borne de Liu après réduction au cas d’une seule équation. — ancrage : « Le théorème antérieur de Liu sur les intersections complètes locales donne la borne et le cas d’égalité. »
- **Hypothèse qui rend l’outil applicable** — Au seuil de volume en dimension quatre, la dimension de plongement est au plus cinq. — ancrage : « L’étape propre à la preuve montre qu’un volume **au moins** égal à 162 force une dimension de plongement **au plus** égale à cinq. »
- **Forme d’obstacle levé** — Il fallait contraindre les équations locales à partir du seul volume. — ancrage : « Le point singulier est alors défini localement par une seule équation. »
- **Ce que l’outil ne donne pas** — Une borne sur le nombre de tables binaires dans une fibre de circuit.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat des manuscrits

Un germe décrit une variété au voisinage d’un point. En dimension complexe quatre, un point lisse a un volume normalisé de 256. Si le point est singulier et satisfait les hypothèses ci-dessous, son volume descend à 162 au plus. La valeur 162 suffit pour reconnaître sa forme locale, à changement analytique de coordonnées près. [M2, p. 1, introduction et théorème 1.1]

**M1 établit la borne en toute dimension.** Pour tout entier $n\ge 2$ et tout point fermé singulier $x$ d’une variété algébrique complexe normale $X$ de dimension $n$, on suppose que le diviseur canonique $K_X$ est $\mathbb Q$-Cartier et que $X$ est klt près de $x$, avec bord nul. La condition klt impose la positivité des log-discrépances. Alors $\widehat{\mathrm{vol}}(x,X)\le 2(n-1)^n$. L’égalité a lieu si et seulement si le germe analytique est, à l’origine de $\mathbb C^{n+1}$, l’hypersurface d’équation $z_0^2+\cdots+z_n^2=0$, appelée *point double ordinaire*. La borne couvre aussi les singularités non isolées. [M1, p. 3, théorème 1.1] [M2, p. 4, §2] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-ordinary-double-point-gap-in-every-dimension-September-24-2026/paper.pdf)

Le volume provient d’un comptage local. Une valuation $v$ centrée en $x$ attribue aux fonctions un ordre d’annulation. En négligeant les fonctions d’ordre au moins $t$, on obtient un quotient de longueur finie. Sa croissance en $t$ définit $\mathrm{vol}(v)$. Le volume normalisé est l’infimum de $A_X(v)^n\mathrm{vol}(v)$ sur **toutes** les valuations réelles centrées en $x$, où $A_X(v)$ est la log-discrépance. La dimension $n$ est un paramètre géométrique. Les théorèmes ne fixent aucune longueur binaire pour décrire le germe. [M1, p. 2, introduction] [M2, p. 1, introduction]

**M2 fournit la base en dimension quatre.** Sous les mêmes hypothèses avec $n=4$, M2 établit la borne 162 et caractérise l’égalité dans les deux sens. L’étape propre à la preuve montre qu’un volume **au moins** égal à 162 force une dimension de plongement **au plus** égale à cinq. Le point singulier est alors défini localement par une seule équation. Le théorème antérieur de Liu sur les intersections complètes locales donne la borne et le cas d’égalité. [M2, p. 1, théorème 1.1, p. 2, équation (1.1), et p. 18, preuve du théorème 1.1] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-normalized-volume-gap-in-dimension-four-September-24-2026/paper.pdf)

M1 s’appuie sur les dimensions deux et trois déjà traitées et sur M2, puis procède par récurrence à partir de cinq. Pour contrôler une tranche de même dimension, les auteurs majorent sa densité par le supremum des densités singulières en cette dimension. Le passage au supremum dans leur inégalité redonne la borne cherchée sans supposer ce supremum atteint. Une étape distincte identifie le germe d’origine en cas d’égalité. [M1, p. 5, §1.2, p. 48, théorème 7.7, et p. 52, §8.2]

**Contrôle numérique.** En dimension quatre, $2(4-1)^4=162$, soit un écart de $4^4-162=94$ avec le point lisse. M2 rappelle une borne antérieure de $4096/27$ pour les singularités non isolées. Comme $162-4096/27=278/27>0$, celles-ci ne peuvent réaliser l’égalité. [M2, p. 1, après le théorème 1.1]

## Comparaison avec le laboratoire

**Fait local.** Dans CYC-0007, le « volume » d’une fibre acceptée compte des tables de vérité distinctes. Un circuit extérieur lit $N=2^m$ bits, la table d’une fonction de $m$ variables. En fixant des fils du circuit, le laboratoire obtient des fibres affines disjointes sur le corps à deux éléments. Additionner leurs cardinaux donne une borne inférieure sur le nombre de portes non affines. Le minorant issu de ce comptage plafonne à $N-1$. La magnification exigerait une borne superlinéaire sur le nombre total de portes. [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0007/spec.md) · [Résultat et plafond démontré](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0007.md)

**Inférence de transfert.** L’objet commun le plus proche est une quantité obtenue par comptage. Dans M1 et M2, on prend le terme dominant de longueurs de quotients d’un anneau local complexe, puis un infimum sur les valuations. Dans CYC-0007, on compte exactement des tables binaires dans des fibres d’un circuit donné. Pour déduire une borne de portes, il faudrait associer ces fibres à des germes admissibles et montrer comment la borne de volume contrôle leurs cardinaux en fonction de la taille du circuit. Aucune correspondance de ce type n’apparaît dans les résultats examinés. **Verdict — aucun appui établi à la borne de circuits ni à une conclusion sur P contre NP.**

## Portée de la vérification

Les paginations des PDF et des extractions concordent sur les 57 pages de M1 et les 20 pages de M2. Lecture ciblée en texte des introductions et des fins de preuve citées, puis contre-lecture des hypothèses, des deux sens de l’égalité et de la dépendance de M1 envers M2. Les pages 3 et 5 de M1 ainsi que 1 et 2 de M2 ont aussi été examinées en image à 200 ppp. Le calcul en dimension quatre a été refait en arithmétique exacte. L’index de formalisation de la révision fournie ne répertorie aucun des deux titres. Aucune compilation Lean ni reproduction intégrale des preuves n’a été effectuée. Ces contrôles sont ceux d’un seul lecteur.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages où ils emploient ces travaux, à la révision du dépôt citée dans la fiche.

La [liste complète des 45 travaux](../../../laboratoire/02_LITERATURE/openai-math-037-travaux-anterieurs.md) donne un passage d’utilisation par manuscrit concerné. Les entrées ci-dessous portent les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, *The normalized-volume gap in dimension four* | 2026 | Établit la borne et le cas d’égalité en dimension quatre, nécessaires au départ de la récurrence. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-ordinary-double-point-gap-in-every-dimension-September-24-2026/build/sections/02-cone-reduction.tex#L228) | [[3 - Veille OpenAI Math/openai-math-037\|Famille 037]] |
| Yuchen Liu, *K-stability of cubic fourfolds* | 2022 | Donne la borne et la caractérisation de l’égalité pour les intersections complètes locales. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-ordinary-double-point-gap-in-every-dimension-September-24-2026/build/sections/02-cone-reduction.tex#L221) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-normalized-volume-gap-in-dimension-four-September-24-2026/build/paper.tex#L780) | à verser |
| Yuchen Liu, Chenyang Xu, *K-stability of cubic threefolds* | 2019 | Donne le cas lisse et la borne en dimension trois pour le volume normalisé. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-ordinary-double-point-gap-in-every-dimension-September-24-2026/build/sections/02-cone-reduction.tex#L68) | à verser |
| Chenyang Xu, Ziquan Zhuang, *Stable degenerations of singularities* | 2025 | Assure la génération finie de la dégénérescence stable et préserve le volume normalisé du germe. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-ordinary-double-point-gap-in-every-dimension-September-24-2026/build/sections/02-cone-reduction.tex#L58) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-normalized-volume-gap-in-dimension-four-September-24-2026/build/paper.tex#L163) | à verser |
| Harold Blum, *Existence of valuations with smallest normalized volume* | 2018 | Assure l’existence d’une valuation qui atteint le minimum du volume normalisé. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-ordinary-double-point-gap-in-every-dimension-September-24-2026/build/sections/01-introduction.tex#L145) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-normalized-volume-gap-in-dimension-four-September-24-2026/build/paper.tex#L95) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-037/README.md`](../../../fiches/openai-math-037/README.md)
