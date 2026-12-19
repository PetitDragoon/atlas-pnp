---
aliases:
  - "Famille 322 · Prolonger une isométrie de la sphère"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-322/README.md"
---

# Famille 322 · Prolonger une isométrie de la sphère

Statut — Lecture ciblée d’une prépublication. Appui de méthode au contrôle du bord de CYC-0026.  
Relevé — 2026-11-28  
Mots-clés — problème de Tingley, espace de Banach réel, isométrie, prolongement radial, lemme de Sperner, incidences, glace Ih  
Concepts — transfert, verification, coupure
Repasse — 2026-12-03, GPT (repasse complète, lot 46)

## Questions et réponses

**Si une correspondance conserve les distances sur toute la sphère unité, comment savoir ce que deviennent les distances entre deux points de rayons différents ?** La formule radiale donne la seule image possible de chaque vecteur. Le manuscrit montre que le plus grand écart entre les distances, s’il était positif, imposerait un alignement de cordes incompatible avec les estimations de convexité.

**Les seules distances sur la sphère unité déterminent-elles une isométrie linéaire de tout l’espace ?** Pour des espaces de Banach réels non nuls, toute isométrie surjective entre leurs sphères unités admet un unique prolongement linéaire isométrique surjectif.

**Pourquoi le calcul de la coupe en parité doit-il être suivi d’un bilan entier ?** La parité identifie les arêtes ayant exactement une extrémité dans la région. Le bilan entier détecte ensuite l’excédent de deux sorties que la parité laisserait passer.

## En mots simples

La correspondance est donnée sur la sphère de rayon un. Pour l’étendre, on garde l’image de chaque direction et on multiplie sa longueur par le rayon voulu. Il reste à comparer des points pris à deux distances différentes du centre. Si une distance était déformée, on pourrait réaliser un écart maximal et aligner deux cordes de la sphère. Les contraintes que leur impose la convexité excluent cet écart.

## Ce qui a débloqué

- **Familles** — contradiction, compacité et limite
- **Sphère de départ** — analyse
- **Transformation** — Mesurer le défaut entre deux rayons et, si son supremum est positif, le réaliser dans des espaces agrandis.
- **Sphère d’accueil** — analyse
- **Outil** — Un point fixe aligne deux cordes extrémales pour que les estimations de convexité s’appliquent. — ancrage : « Un point fixe aligne alors deux cordes extrémales. »
- **Hypothèse qui rend l’outil applicable** — L’application préserve les distances et couvre toute la sphère cible de l’espace réel non nul. — ancrage : « Pour tous espaces de Banach réels non nuls $X,Y$, de dimension quelconque, toute application $f$ de la sphère unité de $X$ **sur** celle de $Y$ qui préserve toutes les distances admet un unique prolongement linéaire. »
- **Forme d’obstacle levé** — Prouver que l’extension imposée sur chaque direction préserve aussi les distances entre rayons distincts. — ancrage : « La difficulté tient aux distances entre deux rayons différents. »
- **Ce que l’outil ne donne pas** — Dans le transfert du comptage des incidences, la région doit être donnée pour que son bord puisse être calculé.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

Que sait-on d’un espace à partir des seules distances entre ses vecteurs de norme un ? M1, unique manuscrit de la famille, donne une réponse au problème de Tingley. Pour tous espaces de Banach réels non nuls $X,Y$, de dimension quelconque, toute application $f$ de la sphère unité de $X$ **sur** celle de $Y$ qui préserve toutes les distances admet un unique prolongement linéaire. C’est une isométrie surjective. Elle envoie zéro sur zéro et, pour $x\ne0$, envoie $x$ sur $\|x\|f(x/\|x\|)$. La formule fixe donc l’image de tout vecteur dès que l’on connaît celle de sa direction. Pour des espaces complexes considérés sur les réels, la conclusion porte sur la linéarité réelle. L’énoncé ne fixe aucune taille d’entrée finie ni aucun coût de calcul. [M1, p. 1, théorème 1.1] [Manuscrit du 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-positive-solution-to-Tingleys-problem-September-23-2026/paper.pdf)

La difficulté tient aux distances entre deux rayons différents. Pour $x,y$ unitaires et $0\le q\le1$, le défaut signé est $D_q(x,y)=\|f(x)-qf(y)\|-\|x-qy\|$. Il vaut zéro aux deux extrémités de l’intervalle et vérifie $|D_q(x,y)|\le2\min(q,1-q)$. Si le supremum de sa valeur absolue était positif, le lemme 3.1 le ferait atteindre, avec signe positif et rayon strictement intérieur, dans des espaces éventuellement agrandis [M1, p. 3, équations (1) à (4)]. Un point fixe aligne alors deux cordes extrémales. Des estimations de support et de convexité rendent cet alignement incompatible avec un défaut positif [M1, p. 4, proposition 4.2 et p. 8–9, proposition 5.3]. Une fois toute distance préservée, l’argument de réflexion aux milieux donne la linéarité [M1, p. 9, §6].

## Le certificat du laboratoire

Dans CYC-0026, chacun des huit sites d’une région du réseau de glace doit recevoir deux flèches et en émettre deux. Toute liaison intérieure contribue donc une entrée et une sortie au bilan cumulé. Le cycle construit, pour toute période paire à partir de quatre, une région à quatorze liaisons de bord. Huit d’entre elles sont déjà orientées vers l’extérieur, alors que l’équilibre en autorise exactement sept. [Démonstration de CYC-0026](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0026.md)

## Le calcul qui se transfère

L’annexe du manuscrit utilise le lemme de Sperner pour obtenir un point fixe sur un simplexe. Dans une triangulation compatible avec les faces et étiquetée selon la condition de Sperner, elle compte modulo deux les incidences avec certaines facettes. Une facette intérieure figure deux fois, une facette du bord une seule fois [M1, p. 10, preuve du lemme A.2]. **Inférence de transfert.** On peut employer cette annulation pour retrouver les liaisons du bord du certificat, une par une. Pour chaque site de la région donnée, on inscrit ses liaisons incidentes et on bascule leur présence dans un ensemble. Toute liaison intérieure est basculée deux fois et disparaît. Les liaisons encore présentes forment exactement la coupure.

J’ai comparé cet ensemble à celui obtenu en testant directement si chaque liaison a exactement une extrémité dans la région. Aux périodes 4, 6, 8, 12 et 16, les deux ensembles coïncident. À la période 4, les huit sites fournissent 32 incidences et les neuf liaisons intérieures en absorbent 18. Il reste les liaisons **4, 9, 16, 23, 25, 34, 38, 68, 69, 80, 82, 85, 86 et 151**. Le signe des flèches s’examine ensuite dans les entiers. Même orientées vers l’intérieur, les six liaisons libres laissent un excédent de $8-6=2$ sorties. Ce dernier calcul vient de la règle de la glace. La parité seule laisserait passer un excédent de deux. [Motif et numérotation du cycle](../../../experiences/glace_motif_transportable.py)

**Verdict.** Le comptage d’incidences de l’annexe fournit un second calcul exact de la coupure d’une région déjà donnée. L’étape de découverte de cette région reste à la charge du laboratoire. Le théorème sur les isométries ne donne ici aucune borne pour SAT.

## Contrôles et portée

Lecture du texte paginé de M1, sections 1 à 6 et annexe A, avec contrôle sur les images des pages PDF 1, 3 et 10. La contre-lecture a porté sur la surjectivité, le corps des scalaires, le passage du supremum au maximum et le changement de calcul entre parité et bilan orienté. Le test des cinq périodes utilise le constructeur de réseau du laboratoire. La preuve à toute période paire relève de CYC-0026. L’index Lean de la révision figée répertorie la déclaration `OAI.Tingley.tingley_sphere_isometry_full` dans `OAI/Analysis/SphereIsometry/Extension.lean`. L’inspection a porté sur l’index, sans contrôle d’un journal de compilation ni compilation locale. Cette lecture par un seul intervenant ne constitue pas un audit indépendant de la preuve. [Index de formalisation](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie et les passages de démonstration de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-positive-solution-to-Tingleys-problem-September-23-2026/paper.pdf). Les repères entre crochets reprennent les entrées de la bibliographie.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| S. Banach, *Sur les fonctionnelles linéaires* | 1929 | [1] · Le lemme 2.1 reprend le prolongement d’une forme d’appui en dimension finie avec la même borne de norme. | à verser |
| D. Dacunha-Castelle, *Ultraproduits d’espaces de Banach* | 1972 | [4] · L’ultrapuissance du lemme 3.1 réalise le supremum du défaut comme une valeur atteinte. | à verser |
| G. Darbo, *Punti uniti in trasformazioni a codominio non compatto* | 1955 | [5] · Le théorème 4.1, redémontré en annexe, donne le point fixe qui aligne deux cordes extrémales. | à verser |
| C. Kuratowski, *Sur les espaces complets* | 1930 | [11] · La mesure de non-compacité par recouvrements intervient dans le théorème 4.1 et dans sa preuve en annexe. | à verser |
| S. Mazur et S. Ulam, *Sur les transformations isométriques d’espaces vectoriels normés* | 1932 | [13] · Le §6 retrouve la linéarité de l’isométrie surjective qui fixe zéro par la conservation des milieux. | à verser |
| B. Nica, *The Mazur–Ulam theorem* | 2012 | [16] · Le §6 suit sa présentation courte de l’argument de réflexion. | à verser |
| J. Schauder, *Der Fixpunktsatz in Funktionalräumen* | 1930 | [17] · Le cas compact du théorème de point fixe est redémontré sur un convexe dans l’annexe A. | à verser |
| E. Sperner, *Neuer Beweis für die Invarianz der Dimensionszahl und des Gebietes* | 1928 | [18] · L’étiquetage du simplexe et la parité des incidences donnent le point fixe en dimension finie. | à verser |
| J. Väisälä, *A proof of the Mazur–Ulam theorem* | 2003 | [22] · Le §6 lui attribue, avec Vogt, l’argument de réflexion qu’il reprend dans la présentation de Nica. | à verser |
| A. Vogt, *Maps which preserve equality of distance* | 1973 | [23] · Le §6 le crédite, avec Väisälä, pour l’argument de réflexion aux milieux. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-322/README.md`](../../../fiches/openai-math-322/README.md)
