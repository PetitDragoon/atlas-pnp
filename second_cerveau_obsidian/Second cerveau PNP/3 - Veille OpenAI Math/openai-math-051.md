---
aliases:
  - "Famille 051 · La conjecture de Kobayashi sur l’amplitude du fibré canonique"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-051/README.md"
---

# Famille 051 · La conjecture de Kobayashi sur l’amplitude du fibré canonique

Statut — Prépublication mathématique · aucun appui établi aux cycles P/NP  
Relevé — 2026-11-28  
Mots-clés — hyperbolicité de Brody, variété kählérienne, fibré canonique, plongement projectif  
Concepts — borne, uniforme, decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 20)

## Questions et réponses

**Comment obtenir un plongement projectif quand on sait seulement que toutes les courbes holomorphes définies sur le plan entier sont constantes ?** Sur la variété kählérienne lisse, compacte et connexe du manuscrit, les disques ont une dérivée bornée au centre. La variation de disques choisis en pénalisant leur aire donne une borne de volume strictement positive pour les métriques approchant la classe canonique. Une puissance du fibré canonique fournit alors le plongement.

**Quelle hypothèse sur les courbes entières entraîne l’amplitude du fibré canonique ?** Sur une variété kählérienne lisse, compacte et connexe, M1 suppose que toute application holomorphe depuis ℂ est constante. L’hypothèse autorise encore des disques holomorphes non constants.

**Le plongement projectif ainsi obtenu peut-il servir de verdict pour la coïncidence des lampes ?** Ce plongement existe pour chaque variété du domaine du théorème. Un encodage des clauses devrait produire une propriété capable de distinguer une fibre 11 vide d’une fibre habitée.

## En mots simples

L’absence de courbes non constantes définies sur le plan entier laisse encore passer des disques. On peut cependant borner la vitesse de ces disques en leur centre. En les faisant varier, on obtient une limite inférieure positive pour le volume, valable tout au long de l’approximation. Le volume ne peut donc pas s’effondrer et les formes de degré maximal finissent par donner un plongement projectif après passage à une puissance.

## Ce qui a débloqué

- **Familles** — variations, approximation
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Remplacer la recherche directe de sections par une minoration de volume, obtenue en faisant varier des disques holomorphes.
- **Sphère d’accueil** — analyse
- **Outil** — Faire varier des disques extrémaux avec pénalité d’aire pour minorer le volume. — ancrage : « La variation de disques choisis en pénalisant leur aire donne une borne de volume strictement positive pour les métriques approchant la classe canonique. »
- **Hypothèse qui rend l’outil applicable** — Sur la variété compacte du théorème, toute courbe entière est constante. — ancrage : « Sur une variété kählérienne lisse, compacte et connexe, M1 suppose que toute application holomorphe depuis ℂ est constante. »
- **Forme d’obstacle levé** — Éviter que le volume s’annule à la limite d’une suite de métriques approchant la classe canonique. — ancrage : « Il empêche le volume des métriques utilisées pour approcher la classe canonique de tendre vers zéro. »
- **Ce que l’outil ne donne pas** — La borne explicite en dimension deux concerne la génération des fibres.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où les auteurs emploient ces travaux. Les repères entre crochets renvoient à la numérotation des sources. [M1, p. 30–31](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Canonical-ampleness-of-compact-hyperbolic-Kahler-manifolds-September-23-2026/canonical-ampleness.pdf#page=30)

Le tableau reprend 7 travaux décisifs. La [liste complète des 24 travaux](../../../laboratoire/02_LITERATURE/amplitude-canonique-hyperbolicite-travaux-anterieurs.md) donne le rôle de chacun.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Robert Brody, *Compact manifolds and hyperbolicity* | 1978 | M1 [4] · Reparamétrage des disques pour borner la dérivée au centre (p. 5). | à verser |
| Jean-Pierre Demailly, *Champs magnétiques et inégalités de Morse pour la d′′-cohomologie* | 1985 | M1 [7] · Les inégalités de Morse transforment le contrôle du volume en abondance de sections (p. 24–25). | à verser |
| Simone Diverio et Stefano Trapani, *Quasi-negative holomorphic sectional curvature and positivity of the canonical bundle* | 2019 | M1 [10] · Passage du caractère gros à l’amplitude sans courbe rationnelle (p. 25). | à verser |
| Barbara Drinovec Drnovšek et Franc Forstnerič, *The Poletsky–Rosay theorem on singular complex spaces* | 2012 | M1 [11] · Familles de disques à points fixés et enveloppe plurisousharmonique (p. 13 et 20). | à verser |
| Osamu Fujino, *Fundamental theorems for the log minimal model program* | 2011 | M1 [13] · Théorème du cône et critère d’amplitude pour le perturbé du diviseur canonique (p. 25–26). | à verser |
| Damin Wu et Shing-Tung Yau, *Negative holomorphic curvature and positive canonical bundle* | 2016 | M1 [31] · Stratégie par équation de Monge–Ampère et volume cohomologique (p. 23). | à verser |
| Shing Tung Yau, *On the Ricci curvature of a compact Kähler manifold and the complex Monge–Ampère equation. I* | 1978 | M1 [33] · Existence des métriques d’approximation par l’équation de Monge–Ampère (p. 23). | à verser |

## Résultat du manuscrit

Peut-on décrire une variété complexe dans un espace projectif à partir d’une seule restriction sur les courbes qu’elle contient ? L’unique manuscrit de la famille répond à cette question pour toute variété kählérienne lisse, compacte et connexe $X$ de dimension complexe $n\geq 1$. Il suppose que **toute application holomorphe du plan complexe $\mathbb C$ vers $X$ est constante**. Alors le fibré canonique $K_X$, celui des formes holomorphes de degré maximal, est ample. Autrement dit, il existe un entier $m>0$ tel que les sections globales de $K_X^{\otimes m}$ définissent un plongement de $X$ dans un espace projectif complexe. La projectivité de $X$ est donc une conclusion. [M1, p. 1, théorème 1.1] [OpenAI, manuscrit du 23 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Canonical-ampleness-of-compact-hyperbolic-Kahler-manifolds-September-23-2026/canonical-ampleness.pdf)

L’hypothèse sur le plan entier laisse subsister des applications holomorphes du disque unité. Pour une métrique de référence $k$ fixée, la preuve borne par une constante $D>0$ le carré de la norme de leur dérivée au centre. En faisant varier des disques qui maximisent une fonctionnelle pénalisant leur aire, elle obtient, pour toute forme kählérienne lisse $h$ dont la forme de Ricci vérifie $R_h\geq-h$, la minoration ponctuelle

$$
h^n\ \geq\ e^{-D}\left(\frac{n}{2n+D}\right)^n k^n.
$$

Le facteur est strictement positif et vaut pour toutes ces métriques $h$ sur le même $(X,k)$. Il empêche le volume des métriques utilisées pour approcher la classe canonique de tendre vers zéro. La preuve en déduit une auto-intersection canonique strictement positive, établit la projectivité puis utilise l’absence de courbes rationnelles pour conclure à l’amplitude. [M1, p. 5, lemme 3.1 · p. 22, proposition 7.1 · p. 23–24, proposition 8.2 · p. 25–26, proposition 9.3]

Une borne explicite du manuscrit concerne une propriété plus faible que le plongement. En dimension $n=2$, le corollaire 10.1 donne $m\geq 2+2=4$ pour que les sections globales engendrent chaque fibre de $K_X^{\otimes m}$. Cela garantit qu’en chaque point une section au moins est non nulle. Le corollaire ne donne pas $m=4$ comme exposant de plongement. [M1, p. 26, corollaire 10.1]

## Confrontation avec le laboratoire

**Fait du cycle 18.** L’entrée est une formule booléenne explicite dont les clauses ont au plus trois littéraux. Parmi ses affectations satisfaisantes, chacune de deux sorties désignées vaut 1 une fois sur deux. La question est de savoir si elles peuvent valoir 1 ensemble. Sur les deux exemples à trois variables sources du laboratoire, il y a $2\times 2^3=16$ modèles complets et chaque lampe est allumée dans $8$ modèles. Le nombre de doubles allumages passe pourtant de $1$ à $0$. Le cycle démontre l’équivalence entre l’existence d’un décideur polynomial uniforme pour toute la classe promise et $\mathrm P=\mathrm{NP}$. [Énoncé du cycle 18](../../../laboratoire/01_PROBLEM/cycle-0018/spec.md) · [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Comptes des deux exemples]]

**Verdict de transfert — aucun appui établi.** Les deux textes posent une question d’existence sous hypothèse, mais les témoins diffèrent. Un plongement projectif existe pour *chaque* variété vérifiant les hypothèses de M1. Pour décider la coïncidence, il faudrait associer aux clauses une donnée géométrique distinguant les cas de zéro et d’au moins un double allumage, puis lire cette distinction en temps polynomial en la longueur des clauses. Les pièces examinées ne fournissent cette traduction dans aucun sens. La dimension $n$ et la constante $D$ ne mesurent ni la longueur d’une formule ni le temps de décision.

## Portée des vérifications

Le PDF compte 31 pages. La lecture ciblée du texte paginé a porté sur l’énoncé, le plan de preuve, les estimations de dérivée et de volume, le passage à l’amplitude et les corollaires. Une contre-lecture sur les images des pages PDF 1, 22 et 26, rendues à 200 ppp, a contrôlé les quantificateurs, les signes de la formule de volume et la distinction entre génération et plongement. L’index Lean fourni ne recense pas M1 sous son titre ou son chemin. Aucune compilation Lean de M1 n’a été reproduite. Ces vérifications par un seul lecteur ne constituent pas un audit indépendant de la démonstration.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-051/README.md`](../../../fiches/openai-math-051/README.md)
