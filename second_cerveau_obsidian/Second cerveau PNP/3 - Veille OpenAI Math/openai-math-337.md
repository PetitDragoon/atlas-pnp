---
aliases:
  - "Famille 337 · Quel volume peut tenir derrière un bord donné ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-337/README.md"
---

# Famille 337 · Quel volume peut tenir derrière un bord donné ?

Statut — Lecture ciblée de deux prépublications. Appui de méthode au certificat de coupure de CYC-0026.  
Relevé — 2026-11-28  
Mots-clés — Cartan–Hadamard, isopérimétrie, rigidité, remplissage intégral, flux, glace Ih  
Concepts — borne, coupure, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 47)

## Questions et réponses

**Dans un espace de courbure négative ou nulle, quel est le plus petit bord possible pour enfermer un volume donné ?** La boule de même volume dans le modèle à courbure constante donne la borne pour les ensembles de périmètre et de volume finis de M1. La preuve commence par contrôler la courbure d’un bord choisi par minimisation.

**Quel modèle donne la borne inférieure de périmètre sous une borne supérieure de courbure sectionnelle κ ≤ 0 ?** Sur une variété complète simplement connexe, le périmètre de tout ensemble de volume et de périmètre finis est au moins celui de la boule de même volume dans le modèle à courbure constante κ.

**Comment le témoin de quatorze liaisons traduit-il la formule de Gauss–Green ?** Le bilan des sommets de la région est nul et les arêtes intérieures s’annulent. Le flux net sur les quatorze arêtes du bord doit donc être nul, ce que huit sorties prescrites empêchent.

## En mots simples

Quand on fixe le volume d’une région, sa frontière peut encore prendre des formes très différentes. On cherche la plus petite taille que cette frontière puisse avoir. Pour la comparer à celle d’une boule, on fait varier une région qui minimise le périmètre à volume fixé dans une grande boule. Ces variations contrôlent la pente du périmètre minimal lorsque le volume change. En intégrant cette information, on obtient la borne du modèle.

## Ce que démontrent les manuscrits

**M1.** À volume fixé, une région d’un espace courbe peut-elle avoir moins de bord que la boule de référence ? Soient $d\ge2$, $\kappa\le0$ et une variété riemannienne lisse de dimension $d$, complète, simplement connexe, de courbure sectionnelle au plus $\kappa$. Pour tout ensemble mesurable de volume $V$ fini et de périmètre ambiant $P$ fini, $P$ est au moins l’aire du bord de la boule de volume $V$ dans le modèle de courbure constante $\kappa$. L’énoncé inclut les ensembles non bornés. Pour $\kappa=0$, il s’écrit $P\ge d\,\omega_d^{1/d}V^{(d-1)/d}$, où $\omega_d$ est le volume de la boule euclidienne unité. Si l’ensemble est borné et de volume strictement positif, l’égalité dans cette comparaison euclidienne équivaut à coïncider, à un ensemble de volume nul près, avec un ouvert isométrique pour sa métrique induite à une boule euclidienne ronde. Cette rigidité porte sur la région elle-même. [M1, p. 2, théorème 1.1 et p. 3, théorème 1.2] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Generalized-Cartan-Hadamard-isoperimetry-and-Euclidean-equality-rigidity-September-23-2026/paper.pdf)

**M2.** On part cette fois du bord et l’on cherche de quoi le remplir. Soit $X$ un espace géodésique CAT(0) propre. Ses triangles sont au plus aussi épais que leurs triangles de comparaison euclidiens et ses boules fermées bornées sont compactes. Pour tout entier $n\ge2$ et tout courant intégral $T$ de dimension $n$, à support compact et de bord nul, il existe un courant intégral $S$ de dimension $n+1$, à support compact, tel que

$$
\partial S=T,\qquad
\mathbf M(S)\le
\frac{\mathbf M(T)^{(n+1)/n}}{(n+1)^{(n+1)/n}\,\omega_{n+1}^{1/n}}.
$$

Un courant permet de compter des morceaux orientés avec multiplicité entière. Sa masse $\mathbf M$ mesure leur taille géométrique avec multiplicité. La constante est optimale, les multiplicités et la dimension ambiante sont libres. Dans une variété de Cartan–Hadamard de dimension $d=n+1$, le remplissage du bord d’un domaine lisse borné est unique parmi les courants de dimension $d$ à support compact. En effet, la différence de deux remplissages serait un courant de dimension maximale, fermé, à support compact, donc nul par le lemme 8.1. M2 retrouve ainsi la comparaison euclidienne pour ces domaines dès $d=3$. Les paramètres des deux articles sont des dimensions et des mesures géométriques. Les énoncés ne donnent aucune taille d’encodage ni aucun temps de calcul pour produire un remplissage. [M2, p. 1, théorème 1.1, p. 2, corollaire 1.2 et p. 44, lemme 8.1] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-integral-fillings-in-CAT(0)-spaces-September-23-2026/paper.pdf)

M1 minimise le périmètre ambiant à volume fixé dans une grande boule et intègre une inégalité différentielle sur le profil obtenu. [M1, p. 5, plan de la preuve et §§ 4–5]

## Ce qui a débloqué

- **Familles** — variations, optimisation
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Remplacer un bord arbitraire par le profil de périmètre minimal à volume fixé et étudier ses variations.
- **Sphère d’accueil** — analyse
- **Outil** — Minimiser le périmètre ambiant à volume fixé à l’intérieur d’une boule puis intégrer l’inégalité du profil. — ancrage : « M1 minimise le périmètre ambiant à volume fixé dans une grande boule et intègre une inégalité différentielle sur le profil obtenu. »
- **Hypothèse qui rend l’outil applicable** — La variété est complète, simplement connexe et sa courbure sectionnelle est majorée par celle du modèle de courbure non positive. — ancrage : « Soient $d\ge2$, $\kappa\le0$ et une variété riemannienne lisse de dimension $d$, complète, simplement connexe, de courbure sectionnelle au plus $\kappa$. »
- **Forme d’obstacle levé** — Un bord de forme quelconque se compare à celui d’une boule de modèle à volume égal. — ancrage : « Pour tout ensemble mesurable de volume $V$ fini et de périmètre ambiant $P$ fini, $P$ est au moins l’aire du bord de la boule de volume $V$ dans le modèle de courbure constante $\kappa$. »
- **Ce que l’outil ne donne pas** — Pour appliquer cette comparaison aux petites coupes du graphe, il faudrait mesurer son bord discret dans le modèle géométrique.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Du flux au certificat de glace

**Fait du manuscrit.** Pour contrôler les variations d’une région de périmètre fini, M1 utilise la formule de Gauss–Green. La divergence d’un champ lisse à support compact, intégrée dans la région, est égale à son flux sortant à travers le bord réduit. Une divergence nulle impose un flux total nul, quelle que soit la forme de la région. [M1, p. 14, §4.1]

**Fait du laboratoire.** Dans CYC-0026, chaque site du réseau de glace doit avoir deux flèches entrantes et deux sortantes. À toute période paire au moins égale à quatre, la construction distingue une région de huit sites avec neuf arêtes internes et prescrit huit sorties sur son bord. [Construction et preuve de CYC-0026](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0026.md)

**Inférence et test.** La traduction de Gauss–Green remplace le champ par les flèches et l’intégrale de divergence par la somme, sur les sites de la région, du nombre de sorties moins le nombre d’entrées. Chaque arête intérieure contribue $+1$ à une extrémité et $-1$ à l’autre. La somme compte donc exactement le flux du bord, qui doit être nul. Les quatre incidences de chacun des huit sites donnent $4\times8-2\times9=14$ arêtes de bord. Avec huit sorties imposées et six arêtes libres, le flux sortant vaut au minimum $8-6=2$. L’écart à zéro certifie l’impossibilité. Le calcul utilise seulement les incidences de la région fournie.

**Verdict.** L’identité de flux utilisée dans M1 explique et reproduit une étape précise de CYC-0026. Trouver la région témoin et borner la taille des petites coupes sont deux autres étapes. Pour cette seconde question, CYC-0046 exploite les intersections de cycles propres au graphe de période quatre. Appliquer l’isopérimétrie de M1 ou le remplissage de M2 demanderait une représentation qui relie exactement les arêtes coupées à un périmètre ou à la masse d’un courant. Les pièces examinées ne fournissent pas cette représentation. [[2 - Constatations du laboratoire/2026-11-28-glace-minimum-huit-periode-quatre|Calcul des petites coupes en période quatre]]

## Contrôles et portée

Lecture ciblée du texte paginé de M1 (p. 1–5 et 14–15) et M2 (p. 1–4 et 44). Contrôle visuel dans les deux PDF de M1 p. 2, 3 et 14 et M2 p. 1 et 44. La contre-lecture a porté sur le sens opposé des bornes de périmètre et de masse, la dimension du bord et les hypothèses supplémentaires du cas d’égalité. Sur la sphère unité de dimension deux, la borne de M2 vaut $(4\pi)^{3/2}/(6\sqrt\pi)=4\pi/3$, volume de la boule unité de dimension trois. Le second recalcul a porté sur le flux des quatorze arêtes. Les autres étapes analytiques des deux preuves et l’inventaire exhaustif du graphe n’ont pas été reproduits. Aucun des deux titres n’apparaît dans l’index de formalisation fourni. Aucune compilation Lean ni relecture par un auditeur indépendant pour cette fiche.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Generalized-Cartan-Hadamard-isoperimetry-and-Euclidean-equality-rigidity-September-23-2026/paper.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-integral-fillings-in-CAT(0)-spaces-September-23-2026/paper.pdf) et les passages où leurs preuves emploient chaque travail. Le [tableau complet des 31 travaux](../../../laboratoire/02_LITERATURE/isoperimetrie-et-remplissages-travaux-anterieurs.md) donne les autres emplois.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Mohammad Ghomi et Joel Spruck, [*Total curvature and the isoperimetric inequality in Cartan–Hadamard manifolds*](<https://arxiv.org/abs/1908.09814v7>) | 2022 | [M1, réf. 13, p. 5, 16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Generalized-Cartan-Hadamard-isoperimetry-and-Euclidean-equality-rigidity-September-23-2026/paper.pdf#page=5) · Fournit le minimiseur de périmètre dans une boule et la régularité nécessaire, y compris au contact du bord. | à verser |
| Bruce Kleiner, [*An isoperimetric comparison theorem*](<https://doi.org/10.1007/BF02100598>) | 1992 | [M1, réf. 16, p. 5, 25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Generalized-Cartan-Hadamard-isoperimetry-and-Euclidean-equality-rigidity-September-23-2026/paper.pdf#page=5) · Donne la stratégie du profil confiné et la comparaison utilisée en dimension trois. | à verser |
| Luigi Ambrosio et Bernd Kirchheim, [*Currents in metric spaces*](<https://doi.org/10.1007/BF02392711>) | 2000 | [M2, réf. 3, p. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-integral-fillings-in-CAT(0)-spaces-September-23-2026/paper.pdf#page=6) · Donne les cartes rectifiables, les tranches, la fermeture et la compacité des courants intégraux métriques. | à verser |
| Karl-Theodor Sturm, [*Probability measures on metric spaces of nonpositive curvature*](<https://doi.org/10.1090/conm/338/06080>) | 2003 | [M2, réf. 26, p. 42](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-integral-fillings-in-CAT(0)-spaces-September-23-2026/paper.pdf#page=42) · La comparaison de variance double la contribution moyenne des cordes et ferme la contradiction. | [[3 - Veille OpenAI Math/openai-math-257\|Emploi de la variance dans la famille 257]] |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-337/README.md`](../../../fiches/openai-math-337/README.md)
