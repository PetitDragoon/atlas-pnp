---
aliases:
  - "Famille 314 · Combien de directions manque-t-il pour atteindre tout le tore ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-314/README.md"
---

# Famille 314 · Combien de directions manque-t-il pour atteindre tout le tore ?

Statut — Appui local à CYC-0030 pour mesurer le défaut de génération des translations.  
Relevé — 2026-11-28  
Mots-clés — points fixes géométriques, hauteur chromatique, chaîne sous-normale, quotient cyclique, tore de translations  
Concepts — borne, transfert, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 45)

## Questions et réponses

**Quelle perte de hauteur faut-il autoriser pour que l’annulation aux points fixes d’un sous-groupe entraîne toujours celle aux points fixes du groupe entier ?** La longueur minimale d’une chaîne sous-normale à quotients cycliques donne la perte exacte. Chaque étape de la chaîne donne la majoration. Pour toute perte plus petite, il existe un spectre fini qui contredit l’implication.

**Quelle donnée du couple de groupes gouverne la perte minimale de hauteur aux points fixes géométriques ?** Pour un p-groupe fini et un sous-groupe, c’est la longueur minimale d’une chaîne les reliant où chaque terme est normal dans le suivant et chaque quotient cyclique.

**Combien de directions indépendantes manquent à des pas qui engendrent une droite du tore ?** Il manque une direction indépendante pour engendrer le plan entier. Les classes actuelles sont les translatés de la droite et tout pas extérieur à celle-ci les réunit.

## En mots simples

Quand on impose davantage de symétries, les points qui restent fixes peuvent changer. On voudrait savoir combien de niveaux de marge il faut prévoir pour transporter une annulation. On remonte du sous-groupe au groupe entier par les étapes les plus courtes possibles, avec un quotient cyclique à chaque fois. Leur nombre donne une marge suffisante. Un contre-exemple pour chaque marge plus petite montre qu’elle est exacte.

## Ce que démontre le manuscrit

M1 demande combien de hauteurs d’homologie on peut perdre en passant des points fixes d’un sous-groupe à ceux du groupe entier. Pour un nombre premier $p$, un groupe fini $G$ d’ordre une puissance de $p$, un sous-groupe $H\le G$ et une hauteur entière $n\ge0$, on cherche le plus petit entier $r\ge0$ qui garantisse l’implication suivante pour **tout** $G$-spectre équivariant véritable, fini et $p$-local $X$.

$$K(n+r)_*(\Phi^H X)=0\quad\Longrightarrow\quad K(n)_*(\Phi^G X)=0.$$

Ici $\Phi^H$ prend les points fixes géométriques et $K(i)$ désigne la théorie de Morava à hauteur $i$, rationnelle pour $i=0$. Le théorème identifie ce minimum $r_n(G,H)$ à la longueur $\ell(G,H)$ de la plus courte chaîne allant de $H$ à $G$ où chaque terme est normal dans le suivant et où chaque quotient successif est cyclique. Le résultat vaut à toute hauteur, y compris zéro. Pour **chaque** $r<\ell(G,H)$ avec $r\ge0$, il existe un spectre fini qui contredit l’implication. Le groupe peut être non abélien et $H$ peut être non normal dans $G$. La taille $|G|$ est libre. L’énoncé ne fixe aucun encodage algorithmique de $G$ ou de $X$. [M1, p. 1, équation (1.1) et théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026.pdf#page=1)

La majoration s’obtient en appliquant successivement le théorème de Smith cyclique. Pour établir l’optimalité, les auteurs supposent qu’une inclusion entre idéaux premiers existe à une hauteur trop basse. À la première hauteur fautive, leur argument scinderait l’adhérence d’un point en deux fermés disjoints non vides, en contradiction avec son irréductibilité. Le cas abélien, déjà connu et rappelé par M1, a une lecture élémentaire du côté des groupes. La longueur est le nombre minimal de générateurs de $G/H$. Ainsi, dans $G=C_{p^2}\times C_p$, les sous-groupes $pC_{p^2}\times0$ et $0\times C_p$ ont chacun $p$ éléments. Leurs quotients sont respectivement $C_p\times C_p$ et $C_{p^2}$, d’où les longueurs deux et un. [M1, p. 1–2, exemple et historique, p. 4–5, proposition 2.1, p. 28–29, théorème 7.4 et conclusion](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026.pdf#page=28)

## Ce qui a débloqué

- **Familles** — décomposition, contradiction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Mesurer la perte chromatique par une longueur de chaîne entre deux groupes finis.
- **Sphère d’accueil** — algèbre
- **Outil** — Itération du théorème cyclique le long de la chaîne pour la majoration. — ancrage : « La majoration s’obtient en appliquant successivement le théorème de Smith cyclique. »
- **Hypothèse qui rend l’outil applicable** — Le groupe est un groupe fini d’ordre une puissance du premier et l’entrée topologique est finie et locale en ce premier. — ancrage : « Pour un nombre premier $p$, un groupe fini $G$ d’ordre une puissance de $p$, un sous-groupe $H\le G$ et une hauteur entière $n\ge0$, on cherche le plus petit entier $r\ge0$ qui garantisse l’implication suivante pour **tout** $G$-spectre équivariant véritable, fini et $p$-local $X$. »
- **Forme d’obstacle levé** — L’optimalité exigeait d’exclure une perte plus petite que la longueur indiquée. — ancrage : « À la première hauteur fautive, leur argument scinderait l’adhérence d’un point en deux fermés disjoints non vides, en contradiction avec son irréductibilité. »
- **Ce que l’outil ne donne pas** — Dans le transfert aux translations, le diagnostic part des pas déjà connus.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie chaque travail. [M1, références p. 29](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026/Cyclic-Length-and-Chromatic-Fixed-Point-Loss-September-24-2026.pdf#page=29)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Paul Balmer et Beren Sanders, *The spectrum of the equivariant stable homotopy category of a finite group* | 2017 | Ramène l’inclusion de premiers équivariants à une inclusion pour un conjugué convenable. (réf. 2, p. 29) | à verser |
| Barthel et al., *The Balmer spectrum of the equivariant homotopy category of a finite abelian group* | 2019 | Borne la perte à chaque quotient cyclique et fournit les exemples abéliens optimaux. (réf. 3, p. 5) | à verser |
| Shay Ben-Moshe, *Higher semiadditivity in transchromatic homotopy theory* | 2024 | Donne la formule d’intégration qui assure l’intégralité locale des comptes de caractères. (réf. 4, p. 13) | à verser |
| Shachar Carmeli, Tomer M. Schlank et Lior Yanovski, *Ambidexterity in chromatic homotopy theory* | 2022 | Fournit l’ambidextrie et la compatibilité des normes avec les transferts finis. (réf. 5, p. 22) | à verser |
| Paul G. Goerss et Michael J. Hopkins, *Moduli spaces of commutative ring spectra* | 2004 | Réalise la théorie de coefficients par un spectre en anneaux commutatif. (réf. 7, p. 21) | à verser |
| Michael A. Hill, Michael J. Hopkins et Douglas C. Ravenel, *On the nonexistence of elements of Kervaire invariant one* | 2016 | Calcule les points fixes géométriques de la norme en préservant l’unité. (réf. 9, p. 8) | à verser |
| Michael J. Hopkins, Nicholas J. Kuhn et Douglas C. Ravenel, *Generalized group characters and complex oriented cohomology theories* | 2000 | Identifie les caractères et calcule le projecteur sur les caractères surjectifs. (réf. 10, p. 22) | à verser |
| Michael J. Hopkins et Jeffrey H. Smith, *Nilpotence and stable homotopy theory II* | 1998 | Détecte la nilpotence et décompose les modules sur le corps gradué de coefficients. (réf. 12, p. 21) | à verser |
| Nicholas J. Kuhn et Christopher J. R. Lloyd, *Chromatic fixed point theory and the Balmer spectrum for extraspecial 2-groups* | 2024 | Fournit la borne cyclique appliquée le long de la chaîne sous-normale. (réf. 15, p. 5) | à verser |
| Hirotaka Tamanoi, *Generalized orbifold Euler characteristic of symmetric products and equivariant Morava K-theory* | 2001 | Donne le comptage des sous-groupes utilisé pour tester le noyau. (réf. 17, p. 18) | à verser |
| Hirotaka Tamanoi, *Generalized orbifold Euler characteristics of symmetric orbifolds and covering spaces* | 2003 | Fournit le comptage pondéré des orbites dans la série exponentielle. (réf. 18, p. 15) | à verser |

## Le test de CYC-0030

**Fait du laboratoire.** Sur le tore de $p^2$ variables du cycle, pour $p$ premier impair, les pas des couches qui survivent à la simplification engendrent un sous-espace $U$ du plan $T=\mathbb F_p^2$. Le cycle démontre que les classes de variables du tore distinguées par le noyau d’incidence sont précisément les translatés $z+U$. En effet, chaque pas impose l’égalité des coordonnées le long de son orbite, et l’indicatrice d’une classe sépare celle-ci des autres. Le détecteur propose le tore entier exactement lorsque $U=T$. [Démonstration de CYC-0030](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0030.md) · [Bilan et témoin à pas parallèles](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md)

**Inférence de transfert.** Dans M1, prendre le groupe additif $G=T$ et le sous-groupe $H=U$. Le quotient étant un espace vectoriel sur $\mathbb F_p$, chaque nouveau pas augmente sa partie engendrée d’au plus une dimension. Relever une base de $T/U$ atteint cette borne. Il faut donc exactement $\ell(T,U)=2-\dim U$ directions supplémentaires bien choisies pour réunir toutes les classes, et celles-ci sont au nombre de $p^{\ell(T,U)}$. La longueur nulle caractérise l’arrêt. C’est une autre lecture du critère du cycle, applicable dès que les pas sont connus. La déduction des pas à partir des clauses et la vérification des clauses retirables restent assurées par le travail propre au laboratoire. Aucune estimation du temps de décision de SAT ne découle ici de la perte chromatique.

**Recalcul.** Sur le témoin $p=11$ du cycle, j’ai parcouru depuis l’origine les points atteignables par les huit pas $(j,0)$, pour $1\le j\le8$. Le parcours atteint 11 des 121 points, soit 11 classes et une direction manquante. Après l’ajout de $(0,1)$, il atteint les 121 points, soit une classe et zéro direction manquante. Ce calcul porte sur les translations du témoin. La campagne DIMACS n’a pas été réexécutée. [Attribution exacte des pas](../../../laboratoire/01_PROBLEM/cycle-0030/seuil-directions.md)

## Contrôles et verdict

Lecture ciblée du manuscrit unique de 30 pages, notamment du texte des p. 1–5 et 28–29, avec contrôle visuel de l’énoncé et de l’exemple p. 1 et de la conclusion p. 29. La contre-lecture a vérifié le sens de l’implication, le seuil strict des contre-exemples et le cas $H=G$, de longueur zéro. L’entrée correspondant au titre est absente du catalogue `formalization.yaml` fourni. Je n’ai reproduit aucune preuve Lean. Les passes sur les textes, les formules et le calcul du tore ont été faites par le même lecteur. Un audit indépendant de la preuve chromatique reste hors de cette lecture.

**Verdict.** Le cas abélien rappelé par M1 donne un diagnostic exact du nombre de directions manquantes dans CYC-0030. L’extension chromatique aux groupes non abéliens n’intervient pas dans cette conclusion locale.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-314/README.md`](../../../fiches/openai-math-314/README.md)
