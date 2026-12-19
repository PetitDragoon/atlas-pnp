---
aliases:
  - "Famille 255 · Reconnaître les groupes virtuellement polycycliques à grande échelle"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-255/README.md"
---

# Famille 255 · Reconnaître les groupes virtuellement polycycliques à grande échelle

Statut — Lecture ciblée. Appui à une étape de comptage déjà établie dans CYC-0027.  
Relevé — 2026-11-28  
Mots-clés — quasi-isométrie, polycyclicité virtuelle, hauteur, moyenne par translations, circuits booléens  
Concepts — asymptotique, uniforme, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 40)

## Questions et réponses

**Si deux groupes ont des géométries comparables à grande échelle, comment savoir si tous deux possèdent un sous-groupe d’indice fini à quotients cycliques successifs ?** La comparaison des distances conserve, à erreur bornée près, les hauteurs que l’on lit dans les variations de volume. Ce contrôle permet de retrouver la propriété algébrique dans le second groupe.

**Être virtuellement polycyclique dépend-il seulement de la classe de quasi-isométrie parmi les groupes de type fini ?** Oui selon le manuscrit. Un groupe de type fini quasi isométrique à un groupe de type fini virtuellement polycyclique possède lui aussi un sous-groupe polycyclique d’indice fini.

**Pourquoi le cycle 27 peut-il remplacer une moyenne en l’adresse 111 par une moyenne sur les huit adresses ?** Dans le cube, chaque adresse est l’image de 111 par une unique translation. Un double comptage sur toutes les translations restitue donc la normalisation de la moyenne.

## En mots simples

Deux groupes peuvent se ressembler de loin alors que la multiplication de leurs éléments est présentée tout autrement. Dans certaines directions, le volume accessible change à un rythme exponentiel. Ces variations donnent une hauteur dont la déformation reste bornée après correction. Le contrôle des déplacements à hauteur constante permet alors de remonter à la structure du groupe.

## Ce qui a débloqué

- **Familles** — invariants, géométrisation
- **Sphère de départ** — algèbre
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Lire les directions de hauteur dans la croissance du volume. — ancrage : « La preuve repère les directions dans lesquelles un déplacement change le volume accessible à un taux exponentiel. »
- **Hypothèse qui rend l’outil applicable** — Comparer deux groupes de type fini dont l’un est virtuellement polycyclique. — ancrage : « Un groupe de type fini quasi isométrique à un groupe de type fini virtuellement polycyclique possède lui aussi un sous-groupe polycyclique d’indice fini. »
- **Forme d’obstacle levé** — Retrouver une structure algébrique à partir des seules distances à grande échelle. — ancrage : « Un groupe de type fini quasi isométrique à un groupe de type fini virtuellement polycyclique possède lui aussi un sous-groupe polycyclique d’indice fini. »
- **Ce que l’outil ne donne pas** — L’énoncé d’existence ne chiffre pas le coût d’une reconnaissance algorithmique.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que reconnaît le manuscrit

M1 est l’unique manuscrit de la famille, signé OpenAI et daté du 24 septembre 2026. Dans un groupe muni d’un nombre fini de générateurs, la distance entre deux éléments compte le nombre minimal de pas pour passer de l’un à l’autre. Une quasi-isométrie déforme ces distances dans des limites fixes et atteint, à distance bornée près, tout le groupe d’arrivée. Un groupe est polycyclique s’il admet une suite sous-normale finie à quotients cycliques. Il est *virtuellement* polycyclique si un de ses sous-groupes d’indice fini est polycyclique. Pour tout groupe virtuellement polycyclique de type fini \(P\) et tout groupe de type fini \(H\), la quasi-isométrie de \(H\) avec \(P\) implique que \(H\) est virtuellement polycyclique. Dans la formulation par les réseaux, le groupe de Lie ambiant peut changer. L’énoncé porte sur l’existence d’une quasi-isométrie et ne fixe aucune taille de fichier ni durée de reconnaissance [M1, p. 2, théorème 1.1 et corollaire 1.2, précision p. 3]. [Manuscrit à la révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/quasi-isometric-recognition-of-virtually-polycyclic-groups-September-24-2026/paper.pdf)

La preuve repère les directions dans lesquelles un déplacement change le volume accessible à un taux exponentiel. Sur le modèle de Lie \(G\) connexe, simplement connexe, unimodulaire et triangularisable sur les réels, ces directions définissent une hauteur \(\pi:G\to W\). Pour les métrique et norme fixées, il existe un groupe fini \(\mathcal A_G\) de transformations linéaires de \(W\). Pour tous \(K\ge1\) et \(C\ge0\), il existe une borne \(B(G,K,C)\) telle que chaque auto-quasi-isométrie \(F\) de constantes \((K,C)\) admette un \(A_F\in\mathcal A_G\) satisfaisant, pour **tout** \(g\in G\),

\[
\|\pi(F(g))-\pi(F(1))-A_F\pi(g)\|\le B(G,K,C).
\]

Ce contrôle donne une erreur bornée le long des chemins du noyau du morphisme de hauteur construit sur un sous-groupe d’indice fini de \(H\). Le manuscrit en déduit que tout sous-groupe de type fini de ce noyau est à croissance polynomiale. La preuve conclut par la moyennabilité élémentaire, des propriétés de finitude et la dualité de Poincaré. Si \(W=0\), le modèle est nilpotent et le raisonnement par croissance polynomiale s’applique directement [M1, p. 4, théorème 1.4 et §1.3, p. 66, lemme 11.2, p. 69, preuve du théorème 1.1].

## L’opération commune avec le cycle 27

**Dans M1.** Le lemme 10.4 compare la masse de compacts de volume positif à leur volume de Haar dans un groupe de Lie nilpotent connexe et simplement connexe. Il suppose que, pour chaque compact \(E_j\), *toutes* ses translations ont une masse comprise entre \(a_j/K\) et \(Ka_j\), pour un même \(K\ge1\). La preuve somme la masse de \(zE_j\) sur les translations \(z\) d’une grande boule. En échangeant les intégrales, elle compte pour chaque point les translations qui le contiennent. Le contrôle du bord de la boule conduit à des rapports \(a_j/\mu(E_j)\) comparables uniformément en \(j\). Passer aux logarithmes sert ensuite à borner l’erreur de hauteur [M1, p. 63, lemme 10.4 et équation (10.7), p. 64, équation (10.8)].

**Au laboratoire.** Le cycle 27 compte les fonctions dont le coût minimal passe de \(M\) à \(M+1\) lorsque l’on retourne les valeurs d’une table à l’adresse 111 des trois entrées choisies, pour toutes les valeurs des autres entrées. Chaque fonction de départ compte avec le signe de son coefficient cubique, au sens du poids \((-1)^t\) pour le coefficient \(t\in\{0,1\}\). Dans le modèle à portes binaires générales, les translations des entrées préservent les couches de coûts utilisées. Le cycle moyenne donc sur les huit translations des trois entrées choisies, puis sur les translations des entrées restantes. [Démonstration de CYC-0027, section « Identité sur le passage entier »](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0027.md)

**Transfert.** On peut reprendre exactement le changement d’ordre de comptage qui ouvre la preuve du lemme 10.4. Dans le groupe fini des huit adresses, on moyenne sur le groupe entier et il n’y a aucun bord à estimer. Fixons une fonction de coût \(M\) et appelons \(E\) l’ensemble des adresses dont le basculement porte son coût à \(M+1\). Chaque adresse de \(E\) est l’image de 111 par une unique translation \(b\). Son poids moyen vaut donc

\[
\frac18\sum_{b\in\{0,1\}^3}\mathbf1_E(111\mathbin\oplus b)=\frac{|E|}{8}.
\]

L’identité s’applique séparément aux contributions positives et négatives. Elle explique le facteur \(1/8\) dans la somme signée du cycle. Le comptage fini se démontre directement sans hypothèse de groupe de Lie. Il reste à connaître les adresses qui franchissent effectivement le seuil et les signes rencontrés sur les autres faces. L’hypothèse de masses uniformément comparables du lemme 10.4 ne donne aucune estimation de cette corrélation. [Rapport et limite de CYC-0027](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0027.md)

## Contrôle et verdict

J’ai testé la formule sur les 256 sous-ensembles possibles des huit adresses et rejoué le programme du laboratoire. Sa sortie reproduit à l’octet près le relevé archivé. À quatre entrées et au rayon quatre, la somme pondérée sur les huit adresses donne \(10\,496/8=1\,312\), égal au solde direct \(2\,896-1\,584\). Rapporté aux \(13\,624\) fonctions de la boule, cela donne \(164/1\,703\). Ce test porte sur un rayon hors du calendrier asymptotique de la conjecture C-238. [Programme](../../../laboratoire/07_EXPERIMENTS/classes_passage_adjacent.py) · [Relevé numérique](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0027-classes.txt)

La lecture ciblée a porté sur les énoncés, le plan de la preuve, les estimations de volume et la déduction finale dans le texte paginé. J’ai contrôlé sur des rendus du PDF à 200 dpi les passages des pages 2, 4 et 63, en particulier l’ordre des quantificateurs et les deux sens de l’encadrement. L’index officiel fourni ne contient pas d’entrée au titre ni au chemin de M1. Aucune compilation Lean n’a été effectuée. Les théorèmes externes invoqués à la fin de M1 n’ont pas été revérifiés. La contre-lecture a été faite par le même lecteur.

**Verdict.** Le double comptage de M1 retrouve la normalisation d’une étape close de CYC-0027. La contribution signée aux grandes tailles, nécessaire pour C-238, reste ouverte.

## Travaux antérieurs employés

Liste établie d’après la bibliographie et les passages d’emploi du manuscrit [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/quasi-isometric-recognition-of-virtually-polycyclic-groups-September-24-2026/paper.pdf). Le tableau retient les étapes décisives. La [liste complète des 21 travaux](../../../laboratoire/02_LITERATURE/famille-255-reconnaissance-des-groupes-polycycliques-travaux-anterieurs.md) précise les autres emprunts.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Yves Cornulier et Romain Tessera, *Geometric presentations of Lie groups and their Dehn functions* | 2017 | Le modèle triangularisable et ses coordonnées permettent de travailler sur un groupe de Lie simplement connexe. (M1 [3] · M1, p. 65–66) | à verser |
| Mikhael Gromov, *Groups of polynomial growth and expanding maps* | 1981 | La croissance polynomiale donne la nilpotence virtuelle, notamment lorsque la hauteur est nulle. (M1 [18] · M1, p. 69) | à verser |
| Xin Li, *Dynamic characterizations of quasi-isometry and applications to cohomology* | 2018 | L’invariance grossière transfère les conditions de finitude homologique au groupe comparé. (M1 [23] · M1, p. 69) | à verser |
| P. H. Kropholler, C. Martínez-Pérez et B. E. A. Nucinkis, *Cohomological finiteness conditions for elementary amenable groups* | 2009 | La finitude cohomologique du groupe élémentairement moyennable fournit un sous-groupe résoluble d’indice fini de type de finitude approprié. (M1 [21] · M1, p. 69) | à verser |
| Robert Bieri, *Homological Dimension of Discrete Groups* | 1981 | Le théorème 9.23 conclut qu’un groupe résoluble à dualité entière est polycyclique. (M1 [1] · M1, p. 69) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-255/README.md`](../../../fiches/openai-math-255/README.md)
