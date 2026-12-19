---
aliases:
  - "Famille 304 · Quand le nombre de parts égales exclut une action fidèle"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-304/README.md"
---

# Famille 304 · Quand le nombre de parts égales exclut une action fidèle

Statut — Appui arithmétique limité au contrôle des effectifs du cycle 15.

Relevé — 2026-11-28

Mots-clés — Hilbert–Smith, entiers p-adiques, divisibilité, profils de circuits

Concepts — comptage, uniforme, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 44)

## Questions et réponses

**Comment exclure qu’un groupe infini de résidus compatibles agisse fidèlement sur une variété de dimension finie ?** Une telle action donnerait, pour chaque puissance du premier, autant de parts égales d’un total fixé. Le dénominateur commun des parts est borné avant le choix de la puissance. En choisissant assez de parts, on obtient sur cette échelle entière une part strictement comprise entre zéro et un.

**Que révèle une action fidèle et continue sur une variété topologique connexe de dimension finie positive ?** Sous les hypothèses de compacité locale, de séparation et de base dénombrable de l’énoncé, le groupe agissant est un groupe de Lie.

**Pourquoi les 164 fonctions du témoin ne peuvent-elles se répartir uniformément sur seize profils ?** 164 laisse un reste de quatre après division par seize. Une équipartition exigerait 10,25 fonctions par profil, ce qui est impossible pour des effectifs entiers.

## En mots simples

Une action fidèle devrait permettre de partager le même total non nul en un nombre toujours plus grand de parts égales. Or toutes les parts doivent être des multiples d’une même unité de mesure. Cette unité est fixée avant de choisir combien de parts on veut obtenir. Passé un certain nombre, une part serait positive et plus petite que la plus petite valeur positive permise.

## Ce qui a débloqué

- **Familles** — invariants, contradiction
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — algèbre
- **Outil** — Comparer la somme des parts permutées à la grille de dénominateur fixé par la dimension. — ancrage : « Le dénominateur commun des parts est borné avant le choix de la puissance. »
- **Hypothèse qui rend l’outil applicable** — La contradiction suppose une action fidèle qui produit à tout ordre des parts égales de même somme. — ancrage : « Une action fidèle produirait, pour chaque $k\geq1$, des classes dont les $p^k$ images rationnelles sont égales et de somme $4$ dans cette unité. »
- **Forme d’obstacle levé** — Il fallait exclure une part positive arbitrairement petite sur une échelle entière fixée. — ancrage : « En choisissant assez de parts, on obtient sur cette échelle entière une part strictement comprise entre zéro et un. »
- **Ce que l’outil ne donne pas** — Le test d’équipartition exacte des profils ne borne pas leur écart à l’uniformité aux grandes tailles.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

Une symétrie agit fidèlement si tout élément autre que l’identité déplace au moins un point. Des points peuvent donc être fixes. Le seul manuscrit de la famille affirme que, pour tout entier fini $n\geq 1$, un groupe localement compact, séparé et à base dénombrable qui agit fidèlement et conjointement continûment sur une variété topologique connexe de dimension $n$, séparée, à base dénombrable et sans bord, est un groupe de Lie. Autrement dit, la seule continuité de l’action impose au groupe une structure différentiable compatible avec ses opérations. La variété peut être non compacte et non orientable. En dimension zéro, une variété connexe réduite à un point admet pour seul groupe agissant fidèlement le groupe trivial. La dimension désigne ici celle de la variété, sans codage en entrée ni borne de temps [M1, p. 2, théorème 1.1 et paragraphe suivant]. [Manuscrit d’OpenAI, version du 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf)

La réduction classique ramène ce résultat à l’exclusion suivante. Pour tout nombre premier $p$, toute action conjointement continue du groupe additif des entiers $p$-adiques sur une telle variété a un noyau non nul et se factorise par un quotient fini [M1, p. 2, théorème 1.2 et p. 40, fin de sa preuve]. Les entiers $p$-adiques enregistrent des résidus compatibles modulo $p,p^2,p^3,\ldots$.

Le pas transposable tient à l’ordre des choix. Pour une dimension impaire $d>n$ avec $d\geq3$, le manuscrit fixe une puissance de deux $L_d$ telle que les coefficients rationnels des classes intégrales de son invariant sur la sphère, mesurés dans l’unité d’orientation, appartiennent tous à $(1/L_d)\mathbb Z$. Une action fidèle produirait, pour chaque $k\geq1$, des classes dont les $p^k$ images rationnelles sont égales et de somme $4$ dans cette unité. L’égalité provient d’une permutation des parts associées aux caractères, après localisation du test et passage à un degré positif que l’on simplifie sur les rationnels. Le dénominateur $L_d$ reste le même. Il faudrait donc que $4L_d/p^k$ soit entier. Choisir $p^k>4L_d$ le place strictement entre zéro et un, y compris pour $p=2$ [M1, p. 25, théorème 4.7, équation (4.1), et p. 39–40, proposition 6.7 et théorème 6.8].

## L’épreuve sur les profils du cycle 15

**Fait du laboratoire.** Le cycle compte une fois chaque fonction booléenne réalisable avec un budget de portes donné. Il lit sur sa table un profil de coefficients quadratiques et cubiques. Dans une classe complète, ajouter les polynômes de correction parcourt chaque profil exactement une fois. La restriction au budget peut tronquer une classe. Sur le cas d’étalonnage à six variables et au plus une porte, les agents dénombrent 164 fonctions distinctes, avec deux bits quadratiques et deux bits cubiques observés, soit 16 profils possibles. [Rapport du cycle 15](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0015.md) · [Effectifs du calcul d’ouverture](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0015-ouverture.txt)

**Inférence et test.** Dans la dernière étape de la preuve topologique, on peut porter toutes les parts sur une échelle entière puis tester la divisibilité du total. Pour les effectifs du cycle, cette échelle est déjà celle des entiers. Ici $164=16\times10+4$. Une répartition exactement uniforme exigerait $10{,}25$ fonctions par profil. Le total suffit ainsi à certifier l’existence d’une classe partielle avant de voir le détail des fibres. Même la distribution entière la plus proche de l’uniforme doit avoir quatre fibres de 11 et douze de 10. Sa distance de variation totale à l’uniforme vaut $4(11-10{,}25)/164=3/164$, un minorant pour les données réelles. C’est un contrôle de cohérence utilisable dès que le total est connu.

**Verdict.** La divisibilité fournit un certificat fini de défaut d’équipartition dans CYC-0015. Le seuil ouvert du cycle concerne une proximité à l’uniforme à de grandes longueurs, mesurée par une somme de deux distances. Le calcul ci-dessus porte sur une taille hors calendrier et sur l’uniformité exacte du profil conjoint. Quand le nombre de profils varie avec la taille, l’effectif total varie aussi. Le manuscrit n’apporte ni contrôle du poids des classes partielles ni estimation du coût pour obtenir ce total. [Obligation restante de CYC-0015](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0015.md)

**Vérifications.** Lecture ciblée du texte paginé et comparaison sur les images des pages PDF 2, 25 et 40. Contre-lecture de la fidélité de l’action, du choix de $L_d$ avant $k$ et de la distinction entre égalité rationnelle et intégralité des classes. Division euclidienne et minorant $3/164$ recalculés sur les effectifs publiés par le laboratoire. L’énumération des circuits et les constructions de faisceaux n’ont pas été reproduites. Aucune entrée Hilbert–Smith repérée dans l’index Lean fourni et aucune compilation locale. Ces contrôles relèvent d’un seul lecteur.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf) et les passages où il emploie ces travaux.

La [liste complète des 28 travaux](../../../laboratoire/02_LITERATURE/actions-p-adiques-en-dimension-finie-travaux-anterieurs.md) précise le rôle de chacun. Les travaux ci-dessous interviennent dans les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Paul Balmer et Charles Walter, [*A Gersten–Witt spectral sequence for regular schemes*](<https://www.numdam.org/article/ASENS_2002_4_35_1_127_0.pdf>) | 2002 | [M1, réf. 2, p. 18–19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf#page=18). Fournit la suite exacte de localisation et son morphisme de bord sans hypothèse supplémentaire de simplification. | à verser |
| M. H. A. Newman, *A theorem on periodic transformations of spaces* | 1931 | [M1, réf. 22, p. 28](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf#page=28). Empêche une transformation périodique non triviale d’être identique sur un ouvert. | à verser |
| John Pardon, [*The Hilbert–Smith conjecture for three-manifolds*](<https://www.math.stonybrook.edu/~jpardon/manuscripts/08_hilbertsmith.pdf>) | 2013 | [M1, réf. 23, p. 28, 40](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf#page=28). Localise une action fidèle et réduit la conclusion générale à l’exclusion d’un sous-groupe p-adique. | à verser |
| Jean-Pierre Serre, *Homologie singulière des espaces fibrés. applications* | 1951 | [M1, réf. 29, p. 32](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf#page=32). Assure la finitude des groupes d’homotopie d’une sphère impaire au-dessus de sa dimension. | à verser |
| Jean-Pierre Serre, *Groupes d’homotopie et classes de groupes abéliens* | 1953 | [M1, réf. 30, p. 32](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf#page=32). Décrit l’effet d’une application de degré pair convenable sur une classe d’homotopie de torsion. | à verser |
| Jon Woolf, *Witt groups of sheaves on topological spaces* | 2008 | [M1, réf. 37, p. 11, 41](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf#page=11). Fixe les conventions de dualité décalée et les identités de cônes qui déterminent les signes. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-304/README.md`](../../../fiches/openai-math-304/README.md)
