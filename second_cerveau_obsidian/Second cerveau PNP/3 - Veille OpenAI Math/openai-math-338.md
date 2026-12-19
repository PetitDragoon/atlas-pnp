---
aliases:
  - "Famille 338 · Des coordonnées complexes globales sous l’hypothèse de courbure de Yau"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-338/README.md"
---

# Famille 338 · Des coordonnées complexes globales sous l’hypothèse de courbure de Yau

Statut — Lecture ciblée d’une prépublication. Aucun appui établi pour retrouver le mot manquant de CYC-0013.  
Relevé — 2026-11-28  
Mots-clés — uniformisation de Yau, géométrie kählérienne, courbure bisectionnelle, ellipsoïde de contact, parité gardée  
Concepts — transfert, compression, verification
Repasse — 2026-12-03, GPT (repasse complète, lot 47)

## Questions et réponses

**Comment obtenir des coordonnées qui couvrent tout l’espace complexe quand on sait d’abord les construire sur un ouvert ?** La preuve contrôle les degrés des changements de coordonnées composés sur une sous-suite. Si l’image omettait des points, les boules centrées à l’origine qu’elle contient auraient un rayon maximal fini au sens du supremum, que le contrôle obtenu permettrait de dépasser.

**Quelles hypothèses donnent des coordonnées globales dont l’image remplit ℂⁿ ?** Pour une variété complexe connexe non compacte munie d’une métrique kählérienne complète à courbure bisectionnelle holomorphe strictement positive, le manuscrit donne un biholomorphisme avec ℂⁿ.

**Pourquoi un ellipsoïde centré manque-t-il la disparition du mot 0000 ?** Les mots 0000 et 1111 donnent des vecteurs opposés et la même contrainte quadratique. Comme 1111 reste présent, enlever 0000 laisse toutes les contraintes de l’ellipsoïde intactes.

## En mots simples

On cherche un seul jeu de coordonnées pour décrire tout un espace courbe. On commence par faire évoluer sa métrique et par construire de petites cartes qui se contractent. Les cartes réunies donnent des coordonnées sur un ouvert, qui pourrait encore laisser des points de côté. En contrôlant les changements de carte successifs, on montre qu’aucune boule centrée à l’origine ne fixe de limite à l’image. Les coordonnées atteignent ainsi l’espace complexe entier.

## Ce que démontre le manuscrit

Peut-on choisir un seul système de coordonnées complexes sur toute une variété, dont les valeurs remplissent l’espace complexe entier ? Dans l’unique manuscrit de la famille, OpenAI donne une réponse affirmative à la conjecture d’uniformisation de Yau. Pour tout entier $n\geq1$, toute variété complexe connexe et non compacte de dimension complexe $n$ qui admet une métrique kählérienne lisse et complète à courbure bisectionnelle holomorphe strictement positive est biholomorphe à $\mathbb C^n$. Cela signifie que les coordonnées et leur inverse sont holomorphes. La métrique initiale peut être courbe. La positivité est exigée en chaque point pour toute paire de directions, sans minimum strictement positif commun, borne supérieure de courbure ou hypothèse de croissance du volume. La dimension $n$ décrit la variété. Le théorème ne spécifie aucun codage fini de la métrique ni coût de calcul des coordonnées. [M1, p. 2, théorème 1.1 et commentaire, p. 5, §1.3] [Manuscrit du 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniformization-of-complete-Kahler-manifolds-with-positive-bisectional-curvature-September-23-2026/paper.pdf)

Les auteurs font évoluer la métrique par le flot de Kähler–Ricci. Les estimations obtenues donnent des cartes holomorphes qui se contractent. La preuve construit d’abord une application injective sur un ouvert de $\mathbb C^n$. Pour établir que cet ouvert remplit tout l’espace, elle majore le degré de compositions polynomiales sur une sous-suite. Si les boules centrées à l’origine contenues dans l’image avaient un rayon maximal fini au sens du supremum, l’estimation ferait entrer dans l’image une boule plus grande. [M1, p. 4–5, §1.2, p. 73–74, §9.4]

## Ce qui a débloqué

- **Familles** — flot et potentiel, contradiction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Faire évoluer la métrique pour obtenir des cartes contractantes, puis contrôler leurs compositions.
- **Sphère d’accueil** — équations et dynamique
- **Outil** — Borner le degré de compositions polynomiales sur une sous-suite pour étendre l’image. — ancrage : « Pour établir que cet ouvert remplit tout l’espace, elle majore le degré de compositions polynomiales sur une sous-suite. »
- **Hypothèse qui rend l’outil applicable** — La métrique complète sur la variété complexe connexe et non compacte a une courbure bisectionnelle holomorphe strictement positive. — ancrage : « Pour tout entier $n\geq1$, toute variété complexe connexe et non compacte de dimension complexe $n$ qui admet une métrique kählérienne lisse et complète à courbure bisectionnelle holomorphe strictement positive est biholomorphe à $\mathbb C^n$. »
- **Forme d’obstacle levé** — L’hypothèse d’un rayon maximal fini pour les boules contenues dans l’image conduit à une boule encore plus grande. — ancrage : « Si les boules centrées à l’origine contenues dans l’image avaient un rayon maximal fini au sens du supremum, l’estimation ferait entrer dans l’image une boule plus grande. »
- **Ce que l’outil ne donne pas** — Le théorème ne chiffre pas le calcul des coordonnées. Dans le transfert fini, l’ellipsoïde centré conserve les mêmes contraintes après le retrait d’un mot.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Un certificat de contact face au mot manquant

**Dans M1.** À un point et à un instant fixés, les auteurs cherchent l’ellipsoïde centré de volume minimal contenant le sous-niveau de leur enveloppe de disques holomorphes. Il correspond à l’unique matrice hermitienne définie positive $D$ de déterminant maximal soumise à $\xi^*D\xi\leq v(x,\xi,t)$ pour toute direction cotangente $\xi$. Ici $v$ est l’enveloppe au point $x$ et au temps $t$, et l’étoile désigne la transposée conjuguée. Dans les coordonnées où l’optimum est l’identité, un nombre fini de directions unitaires de contact $\xi_i$ et de poids $\alpha_i>0$ vérifient $\sum_i\alpha_i\xi_i\xi_i^*=I$. Prendre la trace donne $\sum_i\alpha_i=n$. Ces contacts justifient l’optimum de l’ellipsoïde. [M1, p. 42, lemme 6.1, formules (6.2) et (6.4), p. 43, preuve]

**Au laboratoire.** Dans le témoin de CYC-0013, trois bits de données doivent être de parité paire quand le quatrième bit, la garde, vaut zéro. Ils sont libres quand la garde vaut un. L’agent doit distinguer le support entier de celui auquel manque le mot 0000. Il y parvient en comparant les diagrammes exacts des mots prolongeables. [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Fiche du mot manquant]] · [Démonstration de CYC-0013](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md)

**Test de transfert.** Pourrait-on remplacer ce diagramme par l’ellipsoïde centré qui contient les mots autorisés, en codant chaque bit par un signe ? Soit $z(b)=(2b_1-1,\ldots,2b_4-1)/2$ le vecteur unitaire d’un mot. Les mots 0000 et 1111 donnent deux vecteurs opposés. Ils imposent donc exactement la même contrainte $z^*Dz\leq1$ à tout ellipsoïde centré. Or 1111 appartient à la branche libre et reste présent après le retrait de 0000. L’énumération des 16 mots donne **12 mots autorisés avant, 11 après, et les mêmes 8 matrices distinctes $zz^*$ dans les deux cas**. Aucun calcul de l’ellipsoïde à partir de ces contraintes ne peut donc révéler cette omission. Le calcul porte sur ce codage précis et sur les contraintes sans multiplicité.

**Verdict.** Le lemme 6.1 explique comment certifier un optimum par quelques directions de contact. Son adaptation par un ellipsoïde centré perd précisément la distinction entre deux mots dont CYC-0013 a besoin. Aucun appui à la détection du mot manquant n’est établi.

## Contrôles et portée

Lecture ciblée du PDF de 77 pages, de son texte paginé aux pages 1–5, 42–43, 68–69 et 73–74, et des rendus des pages 2 et 42 pour l’énoncé, le sens de l’inégalité et les projecteurs de contact. La contre-lecture a distingué strict et uniforme, injection et surjection, liste de contraintes distinctes et comptage des mots. Le petit calcul d’énumération a été exécuté pour cette fiche. L’index de formalisation fourni ne comporte pas d’entrée identifiée pour ce manuscrit. Aucune compilation Lean ni reproduction intégrale de la démonstration. Ces vérifications ont été menées par le seul lecteur de la fiche. L’audit indépendant reste à faire.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniformization-of-complete-Kahler-manifolds-with-positive-bisectional-curvature-September-23-2026/paper.pdf) et les passages où le manuscrit emploie chaque travail. Le [tableau complet des 45 travaux](../../../laboratoire/02_LITERATURE/uniformisation-et-courbure-bisectionnelle-travaux-anterieurs.md) donne les autres emplois.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| A. Chau et L.-F. Tam, [*On the Steinness of a class of Kähler manifolds*](<https://arxiv.org/abs/math/0610535v2>) | 2008 | [M1, réf. 9, p. 60](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniformization-of-complete-Kahler-manifolds-with-positive-bisectional-curvature-September-23-2026/paper.pdf#page=60) · Donne la construction des transitions holomorphes locales entre cartes contractantes. | à verser |
| J.-P. Demailly, [*Estimations L² pour l’opérateur ∂̄ d’un fibré vectoriel holomorphe semi-positif au-dessus d’une variété kählérienne complète*](<https://doi.org/10.24033/asens.1434>) | 1982 | [M1, réf. 19, p. 7, 25, 54](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniformization-of-complete-Kahler-manifolds-with-positive-bisectional-curvature-September-23-2026/paper.pdf#page=7) · Donne les estimations pondérées qui corrigent les cartes en résolvant l’équation de Cauchy–Riemann. | à verser |
| F. John, [*Extremum problems with inequalities as subsidiary conditions*](<https://doi.org/10.1007/978-3-0348-0439-4_9>) | 1948 | [M1, réf. 30, p. 42](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniformization-of-complete-Kahler-manifolds-with-positive-bisectional-curvature-September-23-2026/paper.pdf#page=42) · Fournit le principe des directions de contact pour l’ellipsoïde optimal, adapté aux matrices hermitiennes. | à verser |
| J.-P. Rosay et W. Rudin, [*Holomorphic maps from ℂⁿ to ℂⁿ*](<https://doi.org/10.2307/2001110>) | 1988 | [M1, réf. 48, p. 61](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniformization-of-complete-Kahler-manifolds-with-positive-bisectional-curvature-September-23-2026/paper.pdf#page=61) · Fournit la normalisation polynomiale et l’itération inverse pour traiter un bassin d’attraction. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-338/README.md`](../../../fiches/openai-math-338/README.md)
