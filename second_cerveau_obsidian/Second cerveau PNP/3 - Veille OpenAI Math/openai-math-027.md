---
aliases:
  - "Famille 027 · Points entiers sur les variétés de caractères des courbes"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-027/README.md"
---

# Famille 027 · Points entiers sur les variétés de caractères des courbes

Statut — Aucun appui établi pour une conclusion des cycles P/NP.  
Relevé — 2026-11-28  
Mots-clés — densité de Zariski, monodromie, points entiers, profils cubiques  
Concepts — transfert, comptage
Repasse — 2026-12-02, GPT (repasse complète, lot 18)

## Questions et réponses

**Comment produire des points entiers dans chaque région ouverte d’un espace de représentations tout en imposant exactement les matrices au bord ?** La construction procède par récurrence sur le rang de diagrammes de surfaces. Elle sélectionne ensuite sur le quotient les classes de bord exactes, qui peuvent changer lors de la semi-simplification.

**Que garantit la densité de Zariski des points entiers sur la variété de caractères étudiée ?** Sous les conditions de conjugaison prescrites, avec valeurs propres racines de l’unité, les points arithmétiques de la construction rencontrent tout ouvert de Zariski non vide du lieu considéré.

**Pourquoi rencontrer chaque ouvert ne donne-t-il pas les fréquences des profils cubiques ?** Les fréquences dépendent du nombre de fonctions distinctes réalisant chaque profil à un budget de portes fixé. La densité de Zariski exprime une propriété de présence.

## En mots simples

On cherche des solutions entières à des équations de matrices sur une surface. Certaines matrices sont prescrites autour des points manquants de la surface. En passant aux classes de solutions, on risque de perdre une partie de ces prescriptions. On construit d’abord des solutions par rang croissant, puis on conserve celles dont les matrices au bord ont exactement la forme demandée.

## Ce qui a débloqué

- **Familles** — construction, décomposition
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Construire les solutions par récurrence sur le rang des diagrammes de surfaces. — ancrage : « La preuve construit des solutions entières par récurrence sur le rang de diagrammes de surfaces. »
- **Hypothèse qui rend l’outil applicable** — Les valeurs propres des matrices de bord prescrites sont des racines de l’unité. — ancrage : « Sous les conditions de conjugaison prescrites, avec valeurs propres racines de l’unité, les points arithmétiques de la construction rencontrent tout ouvert de Zariski non vide du lieu considéré. »
- **Forme d’obstacle levé** — Retenir les classes exactes malgré la diminution possible des blocs au passage au quotient. — ancrage : « Elle sélectionne ensuite les classes exactes sur le quotient, car la semi-simplification peut réduire la taille des blocs de Jordan au bord. »
- **Ce que l’outil ne donne pas** — La densité porte sur la présence. La fiche donne séparément la limite pour une construction effective.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

À chaque lacet d’une courbe, on peut associer une matrice de déterminant un, en respectant la composition des lacets. La variété de caractères décrit les représentations semi-simples ainsi obtenues, à changement de base près. La question est de savoir si les solutions arithmétiques rencontrent tout ouvert de Zariski non vide de l’espace étudié, y compris lorsqu’on prescrit la matrice à conjugaison près autour de chaque point manquant.

M1 est l’unique prépublication de cette famille. Pour toute courbe algébrique complexe lisse et connexe $X$, tout rang $r\ge 1$ et toutes classes de conjugaison prescrites dans $\mathrm{SL}_r(\mathbb C)$ dont les valeurs propres sont des racines de l’unité, on note $Y$ le lieu des caractères satisfaisant ces conditions. Pour tout corps de nombres $K\subset\mathbb C$ contenant ces valeurs propres, il existe une extension finie $L/K$ telle que $M_r(X)(\mathcal O_L)\cap Y(\mathbb C)$ soit dense pour la topologie de Zariski dans chaque composante irréductible de $Y$. Le même $L$ sert à toutes les composantes. L’intégralité se mesure dans la variété ambiante, sur l’anneau entier de $L$. La forme de Jordan exacte est prescrite sur les matrices complexes, qui peuvent avoir des blocs non diagonaux [M1, p. 2, théorème 1.1]. [Manuscrit original figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Integral-points-on-character-varieties-of-curves-September-25-2026/paper.pdf)

La preuve construit des solutions entières par récurrence sur le rang de diagrammes de surfaces. Elle sélectionne ensuite les classes exactes sur le quotient, car la semi-simplification peut réduire la taille des blocs de Jordan au bord. Le théorème couvre aussi les polynômes caractéristiques prescrits à racines de l’unité. Pour une courbe non projective sans condition au bord, les entiers ordinaires suffisent [M1, p. 9, théorème 4.1 et p. 25, équation (12) et fin de la preuve]. Le rang et les données de bord paramètrent l’énoncé. Celui-ci ne fixe aucun codage d’entrée ni coût de construction en bits.

## Ce que mesure le laboratoire

CYC-0017 considère les fonctions booléennes à $n$ entrées calculables par au plus $m$ portes. Chaque fonction compte une fois. Le cycle en tire deux indépendamment, uniformément et avec remise, puis étudie la probabilité que leurs profils cubiques coïncident. Dans le contrôle à $n=m=4$, hors du calendrier asymptotique, le rapport compte 5 080, 6 560 et 1 984 fonctions portant respectivement zéro, un et deux coefficients actifs sur la paire étudiée. Par symétrie, un coefficient donné vaut 1 avec probabilité $p=(6\,560+2\times1\,984)/(2\times13\,624)=658/1\,703$. Pour ce bit, l’excès de collision normalisé vaut donc $2(p^2+(1-p)^2)-1=149\,769/2\,900\,209<1/16$. Les effectifs de chaque classe interviennent dans ce calcul. [Énoncé de CYC-0017](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md) · [Effectifs et contrôle du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

## Verdict et portée du contrôle

Le rapprochement porte sur les réalisations d’un profil fixé. Pour appliquer M1 au cycle, il faudrait relier les fonctions de taille bornée aux représentations et estimer la proportion de chaque profil pour le tirage uniforme du laboratoire. Rencontrer tout ouvert de Zariski non vide ne donne aucune de ces proportions. Même le comptage sur corps finis de M1 sert à établir l’irréductibilité d’une fibre d’une équation de matrices [M1, p. 20, § 6.2]. **Aucun appui établi** pour la borne de collision de CYC-0017 ou pour une conclusion sur P contre NP.

La lecture ciblée a porté sur l’énoncé, le mécanisme de preuve et la sélection des classes. Les pages PDF 2 et 25 ont été contrôlées sur image, et le calcul à quatre entrées a été refait à partir des effectifs publiés. L’index Lean mentionne la déclaration `OAI.IntegralCharacterVarieties.SurfacePresentation.Diagram.producedMarkedValues_allSeams`. Cette entrée seule ne certifie pas le théorème 1.1 dans toute sa portée. Cette lecture n’a vérifié ni compilation tierce ni reproduction locale de la preuve Lean. La contre-lecture a été effectuée par le rédacteur, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui citent ces travaux. [M1, p. 26–27](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Integral-points-on-character-varieties-of-curves-September-25-2026/paper.pdf#page=26).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Bate, Martin, Röhrle et Tange, *Complete reducibility and conjugacy classes of tuples in algebraic groups and Lie algebras* | 2011 | M1 [1], p. 5. Identifie les orbites fermées de tuples de matrices aux représentations semi-simples. | à verser |
| Coccia et Litt, *Density of integral points in the Betti moduli of quasi-projective varieties* | 2025 | M1 [2], p. 25. Donne aussi le cas du rang deux, que le manuscrit compare à sa construction générale. | à verser |
| Franjou et van der Kallen, *Power reductivity over an arbitrary base* | 2010 | M1 [5], p. 5. Assure la génération finie sur les entiers de l’anneau des invariants. | à verser |
| Goldman, *Invariant functions on Lie groups and Hamiltonian flows of surface group representations* | 1986 | M1 [8], p. 21. Fournit le modèle des torsions de surface réalisées ici par multiplication dans le centralisateur. | à verser |
| Guralnick et Sethuraman, *Commuting pairs and triples of matrices and related varieties* | 2000 | M1 [10], p. 18. Fournit la preuve par centralisateur régulier de la densité des couples commutants simultanément diagonalisables. | à verser |
| Lang et Weil, *Number of points of varieties in finite fields* | 1954 | M1 [11], p. 20. Relie le terme dominant du comptage sur les extensions finies aux composantes de dimension maximale. | à verser |
| Liebeck et Shalev, *Fuchsian groups, finite simple groups and representation varieties* | 2005 | M1 [12], p. 19–20. Donne le comptage par caractères et le contrôle des contributions non triviales pour la fibre de surface fermée. | à verser |
| Milne, *Algebraic number theory* | 2020 | M1 [16], p. 7. Donne la génération finie du groupe des unités, qui permet de choisir une extension commune contenant leurs racines. | à verser |
| Motzkin et Taussky, *Pairs of matrices with property L. II* | 1955 | M1 [17], p. 18. Établit la densité des couples commutants simultanément diagonalisables utilisée en genre un. | à verser |
| Mumford et Suominen, *Introduction to the theory of moduli* | 1972 | M1 [18], p. 5. Caractérise l’unique orbite fermée d’une fibre du quotient affine. | à verser |
| Poonen, *Rational points on varieties* | 2017 | M1 [19], p. 20. Donne aussi la forme de l’estimation du nombre de points utilisée pour déduire l’irréductibilité. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-027/README.md`](../../../fiches/openai-math-027/README.md)
