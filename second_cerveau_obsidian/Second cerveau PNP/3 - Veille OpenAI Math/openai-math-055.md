---
aliases:
  - "Famille 055 · Symétrie de Gepner et stabilité à grand volume en dimension trois"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-055/README.md"
---

# Famille 055 · Symétrie de Gepner et stabilité à grand volume en dimension trois

Statut — Aucun appui établi aux conclusions P/NP du laboratoire.  
Relevé — 2026-11-28  
Mots-clés — Stabilité de Bridgeland, quintique, symétrie de Gepner, charge centrale, grand volume  
Concepts — borne, uniforme, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 21)

## Questions et réponses

**Comment décomposer un objet en morceaux de phases décroissantes quand une symétrie impose à toutes les phases la même rotation ?** La charge s’additionne lors d’une décomposition. Dans un bloc fixé, sa projection est strictement positive sur les facteurs non nuls et ne prend qu’un nombre fini de valeurs réalisables. C’est ce qui permet de borner la longueur des filtrations.

**Comment la charge centrale majore-t-elle la longueur des filtrations d’un bloc dans la preuve de stabilité ?** Une projection additive de la charge attribue une quantité strictement positive à tout facteur non nul. Dans le bloc fixé, les valeurs numériques réalisables forment un ensemble fini.

**Quelle donnée de stabilité serait nécessaire pour décider la coïncidence de sorties équilibrées ?** Il faudrait représenter chaque montage par des données géométriques de taille polynomiale et caractériser la présence de 11 par une propriété qu’on puisse effectivement calculer dans cette taille.

## En mots simples

On veut découper un objet en morceaux que l’on puisse ranger selon un angle. Une symétrie impose en outre que ces angles tournent tous du même pas. Dans un bloc fixé, chaque morceau non nul consomme une part strictement positive d’une quantité qui s’additionne. Les valeurs possibles y sont en nombre fini, ce qui borne le nombre de morceaux.

## Ce qui a débloqué

- **Familles** — invariants, construction
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — algèbre
- **Outil** — Dans le premier manuscrit, projeter la charge sur une quantité additive qui borne les filtrations d’un bloc. — ancrage : « Dans M1, une projection additive de la charge borne la longueur d’une filtration dans un bloc fixé, car chacun de ses facteurs non nuls consomme une quantité strictement positive. »
- **Hypothèse qui rend l’outil applicable** — La projection est strictement positive sur tout facteur non nul et ne prend qu’un nombre fini de valeurs dans le bloc. — ancrage : « Une projection additive de la charge attribue une quantité strictement positive à tout facteur non nul. Dans le bloc fixé, les valeurs numériques réalisables forment un ensemble fini. »
- **Forme d’obstacle levé** — Empêcher que les décompositions d’un même bloc se prolongent indéfiniment. — ancrage : « Dans M1, une projection additive de la charge borne la longueur d’une filtration dans un bloc fixé, car chacun de ses facteurs non nuls consomme une quantité strictement positive. »
- **Ce que l’outil ne donne pas** — L’argument d’existence du premier manuscrit laisse ouverte la recherche effective des sous-objets.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

Pour la seconde construction, M2 combine produit, restriction et déformation pour prescrire les deux charges avec support sur le groupe numérique entier dans le même secteur de grand volume [M2, §1, « Previous constructions », et théorème 1.1].

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits ([M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Gepner-stability-condition-on-every-smooth-quintic-threefold-September-24-2026/paper.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Prescribed-large-volume-charges-on-threefolds-with-trivial-canonical-bundle-September-24-2026/paper.pdf)) et les passages qui emploient ces travaux. Les renvois dans le tableau ouvrent le passage du manuscrit à la révision citée. La [liste complète des 37 travaux](../../../laboratoire/02_LITERATURE/stabilite-des-varietes-de-dimension-trois-travaux-anterieurs.md) détaille leur rôle pour chaque manuscrit.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Bayer, Macrì et Toda, *Bridgeland stability conditions on threefolds I: Bogomolov–Gieseker type inequalities* | 2014 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Gepner-stability-condition-on-every-smooth-quintic-threefold-September-24-2026/build/sections/aisles.tex#L125) Argument noethérien pour le premier cœur basculé. [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Prescribed-large-volume-charges-on-threefolds-with-trivial-canonical-bundle-September-24-2026/build/02-tilt.tex#L320) Dualité des objets de pente basculée finie et construction par basculements. | à verser |
| Toda, *Gepner point and strong Bogomolov–Gieseker inequality for quintic 3-folds* | 2013 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Gepner-stability-condition-on-every-smooth-quintic-threefold-September-24-2026/build/sections/aisles.tex#L7) Point de départ des deux basculements qui réalisent la charge prescrite. | à verser |
| Xu, *Stronger Bogomolov–Gieseker type inequality on quintic threefold* | 2026 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Gepner-stability-condition-on-every-smooth-quintic-threefold-September-24-2026/build/sections/aisles.tex#L39) Inégalité de pente sur la quintique assurant une marge stricte. | à verser |
| Li et al., *Stability conditions and moduli spaces on projective families* | 2026 | [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Prescribed-large-volume-charges-on-threefolds-with-trivial-canonical-bundle-September-24-2026/build/06-ambient.tex#L141) Critère de restriction le long d’un morphisme fini et induction pour le support. | à verser |
| Langer, *Semistable sheaves in positive characteristic* | 2004 | [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Prescribed-large-volume-charges-on-threefolds-with-trivial-canonical-bundle-September-24-2026/build/03-analysis.tex#L87) Inégalité de restriction qui contrôle les pentes extrêmes. | à verser |

## Ce que construisent les deux manuscrits

Une condition de stabilité attribue aux objets géométriques une *charge centrale*, un nombre complexe qui s’additionne lors des décompositions. Elle garantit aussi que chaque objet possède une filtration finie dont les morceaux semi-stables ont des phases décroissantes. La phase mesure l’angle de la charge en unités de $\pi$. Les deux articles construisent une telle organisation en dimension complexe trois. Le premier impose l’action d’une symétrie sur les morceaux. Le second prescrit la valeur exacte de la charge lorsque le volume grandit. [M1, p. 1, introduction] [M2, p. 2–3, §1.1]

**M1 · Une rotation imposée sur toute quintique lisse.** Pour toute hypersurface lisse de degré cinq $X\subset\mathbb P^4_{\mathbb C}$, il existe une condition de stabilité numérique $(Z,\mathcal P)$ sur la catégorie dérivée bornée des faisceaux cohérents de $X$, avec propriété de support sur le groupe numérique réel tout entier. Appliquons à un objet $E$ la transformation $\Phi$ qui le tensorise par $\mathcal O_X(1)$, puis lui applique le twist sphérique en $\mathcal O_X$. Pour tout $E$, sa charge devient $Z(\Phi E)=e^{2\pi i/5}Z(E)$. Pour toute phase réelle $\phi$, la catégorie des semi-stables $\mathcal P(\phi)$ est envoyée exactement sur $\mathcal P(\phi+2/5)$. La normalisation fixe $Z(\mathcal O_x)=-1$ pour tout point fermé $x$. Cinq passages ajoutent $5(2/5)=2$ à la phase, soit un tour entier de la charge, conformément au décalage cohomologique $\Phi^5\simeq[2]$. [M1, p. 2, théorème 1.1 et p. 3, lemme 2.1] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Gepner-stability-condition-on-every-smooth-quintic-threefold-September-24-2026/paper.pdf)

**M2 · Un seuil commun pour deux charges.** Soit $X$ une variété projective complexe lisse de dimension trois, de fibré canonique trivial. Pour toute classe réelle de diviseur $B_*$ et toute direction ample $H_*$, il existe des voisinages ouverts $V,W$ et un seuil $T>0$. Pour **tous** $B\in V$, $H\in W$ et $t\ge T$, chacune des deux charges prescrites donne une condition de stabilité avec support sur tout le groupe numérique réel, et les faisceaux des points sont stables de phase 1. La charge ordinaire utilise le cœur obtenu par deux basculements successifs. La seconde insère le facteur de Todd $1+c_2(X)/24$ dans l’intégrale de charge et utilise le cœur construit au §2. L’uniformité porte sur ce voisinage d’un couple fixé. [M2, p. 3, théorème 1.1 et p. 20, proposition 3.6]

Un résultat indépendant s’applique même lorsque le fibré canonique est quelconque. Fixons $X$, un diviseur ample entier $H$ et une classe rationnelle $B_0$. Il existe $k\in\mathbb Q_{\ge0}$ et $R_*>0$ tels que pour tout $a>0$, tout $b\in\mathbb R$ et tout objet du premier cœur basculé, semi-stable de pente $\nu_{a,b}=0$, on ait $\mathrm{ch}_3^B(E)\le(a^2/6+k)H^2\mathrm{ch}_1^B(E)$, avec $B=B_0+bH$. Les $\mathrm{ch}_j^B$ sont les composantes du caractère de Chern tordu. Dès que $a>R_*$, le même majorant vaut avec le terme $k$ supprimé, simultanément pour tout $b$ et tout objet admissible. [M2, p. 4, théorème 1.2 et p. 45, preuve] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Prescribed-large-volume-charges-on-threefolds-with-trivial-canonical-bundle-September-24-2026/paper.pdf)

## Ce qu’exigerait un transfert au laboratoire

**Fait local.** Au cycle 18, deux lampes sont chacune allumées dans la moitié des états autorisés. Décider si elles peuvent l’être ensemble suffit à décider 3-SAT. Sur les deux exemples à trois entrées de la fiche, le recomptage des seize états donne respectivement $(1,7,7,1)$ et $(0,8,8,0)$ pour les sorties $00,01,10,11$. Les mêmes comptes individuels laissent donc ouverte la question d’existence. [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Fiche des deux lampes]]

**Inférence.** Le rapprochement tient au rôle d’un invariant numérique. Dans M1, une projection additive de la charge borne la longueur d’une filtration dans un bloc fixé, car chacun de ses facteurs non nuls consomme une quantité strictement positive. Le maximum porte sur un ensemble fini de valeurs numériques réalisables. Pour exploiter cela au cycle 18, il faudrait traduire les clauses en données géométriques de taille polynomiale, caractériser le double allumage par une propriété décidable de ces données et borner le coût de cette décision en bits. M1 ne donne pas de procédure pour trouver les sous-objets réalisant le maximum. Dans M2, le seuil porte sur un paramètre géométrique réel. Aucun des deux énoncés ne définit la taille binaire d’une instance ni le coût d’un calcul sur celle-ci. **La famille n’apporte donc aucun appui établi à un décideur polynomial ou à une borne inférieure pour P/NP.** [M1, p. 15, lemme 4.4] [M2, p. 3–4, théorèmes 1.1–1.2]

**Portée des contrôles.** Lecture ciblée des énoncés, de leurs conditions et de leurs reprises dans les preuves. Les numéros cités sont ceux des PDF. Les passages de M1 aux pages 2, 3 et 15, et de M2 aux pages 3 et 4, ont été inspectés en image à 200 ppp. La contre-lecture a porté sur l’ordre de $\Phi$, la rotation, les deux cœurs et les seuils $t\ge T$ et $a>R_*$. L’index de formalisation fourni ne comporte aucune entrée sous ces deux titres. Les calculs de cohérence ci-dessus ont été refaits localement. Les démonstrations complètes n’ont fait l’objet ni d’une reproduction en Lean ni d’un audit indépendant dans cette lecture.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-055/README.md`](../../../fiches/openai-math-055/README.md)
