---
aliases:
  - "Famille 208 · Représenter les catégories tensorielles dans la tour de Verlinde"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-208/README.md"
---

# Famille 208 · Représenter les catégories tensorielles dans la tour de Verlinde

Statut — Fiche de lecture. Appui local au contrôle du comptage de CYC-0002.

Relevé — 2026-11-28

Mots-clés — foncteur fibre, catégorie de Verlinde, norme de groupe, orbite libre, multiplicité à la racine

Concepts — comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 35)

## Questions et réponses

**Comment représenter tous les objets d’une catégorie dans un même étage tout en préservant les produits et les suites exactes ?** Pour une catégorie tensorielle symétrique finie sur un corps algébriquement clos de caractéristique positive, un même étage suffit. Le foncteur est exact et fidèle, et la hauteur de l’étage peut dépendre de la catégorie.

**Le foncteur fibre vers la tour de Verlinde requiert-il un étage différent pour chaque objet ?** Pour chaque catégorie tensorielle symétrique finie sur un corps algébriquement clos de caractéristique $p>0$, un même étage $\mathrm{Ver}_{p^n}$ accueille toute la catégorie par un foncteur exact, fidèle et tensoriel symétrique. L’entier $n$ peut dépendre de la catégorie.

**Pourquoi chaque évaluation visible retenue apporte-t-elle $2^{d-r}$ solutions à la racine ?** Le noyau des formes visibles de rang $r$ sur les $d$ paramètres libres agit par translations. Chaque fibre non vide est une orbite libre et transitive, donc de taille $2^{d-r}$. Former explicitement la matrice de norme sur toutes les solutions présuppose leur énumération.

## En mots simples

On veut traduire toutes les opérations dans un même modèle en gardant la possibilité de distinguer deux applications différentes. Une première traduction laisse subsister une partie de la catégorie de départ. On suit ce qui peut rester de cette partie à chaque répétition. Une grandeur ne peut pas augmenter le long du parcours, et une boucle ne permet plus d’en sortir. Comme il n’y a qu’un nombre fini de types simples, un nombre borné de répétitions suffit.

## Ce qui a débloqué

- **Familles** — construction, flot et potentiel
- **Sphère de départ** — algèbre
- **Transformation** — Suivre la première composante du foncteur sur le graphe fini des objets simples.
- **Sphère d’accueil** — algèbre
- **Outil** — Suivre les simples de la première composante en utilisant leur dimension non croissante. — ancrage : « Pour éliminer le facteur restant, on suit les objets simples qui peuvent apparaître dans cette première composante. Leur dimension de Frobenius–Perron ne croît pas le long d’une flèche. »
- **Hypothèse qui rend l’outil applicable** — Le nombre de classes simples est fini et tout circuit dans leur graphe est sans sortie. — ancrage : « Chaque circuit est donc sans sortie. Avec $N$ classes simples, tout chemin de $N$ flèches se termine dans cette sous-catégorie. »
- **Forme d’obstacle levé** — Éliminer la composante qui appartient encore à la catégorie initiale. — ancrage : « La preuve construit d’abord un foncteur de Frobenius supérieur exact dont la cible contient encore un facteur $\mathcal C$. »
- **Ce que l’outil ne donne pas** — Le théorème porte sur les catégories finies.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Peut-on traduire tous les objets et toutes les opérations d’une catégorie dans un même modèle, en préservant les produits tensoriels, leurs symétries et les suites exactes, tout en distinguant deux morphismes différents ? L’unique manuscrit de la famille répond oui pour les catégories tensorielles symétriques finies en caractéristique positive. Pour tout nombre premier $p$, tout corps algébriquement clos $k$ de caractéristique $p$ et toute telle catégorie $\mathcal C$ sur $k$, il existe un entier $n\geq1$ et un foncteur fibre de $\mathcal C$ vers $\mathrm{Ver}_{p^n}(k)$. Ce foncteur est $k$-linéaire, exact, fidèle et fortement monoïdal symétrique. Le même étage accueille toute la catégorie. Sa hauteur peut dépendre de celle-ci. Le théorème inclut $p=2$ et laisse ouverte l’extension aux catégories non finies de croissance modérée. L’entrée mathématique est une catégorie, avec notamment un nombre fini de classes d’objets simples et assez de projectifs. L’énoncé ne fixe aucune longueur d’encodage en bits. [M1, p. 2, théorème 1.1.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Fiber-functors-for-finite-symmetric-tensor-categories-in-positive-characteristic-September-24-2026/paper.pdf)

La preuve construit d’abord un foncteur de Frobenius supérieur exact dont la cible contient encore un facteur $\mathcal C$. L’exactitude est obtenue **pour un choix** de rang et de plongement du groupe abélien élémentaire [M1, p. 16, théorème 6.5]. Pour éliminer le facteur restant, on suit les objets simples qui peuvent apparaître dans cette première composante. Leur dimension de Frobenius–Perron ne croît pas le long d’une flèche. Une égalité impose un unique successeur et place le simple de départ dans la sous-catégorie où le Frobenius ordinaire est exact. Chaque circuit est donc sans sortie. Avec $N$ classes simples, tout chemin de $N$ flèches se termine dans cette sous-catégorie. C’est une borne sur le nombre d’itérations dans la preuve [M1, p. 18, lemme 7.2, et p. 19, « The finite graph »].

## Le lemme utilisable au laboratoire

**Dans le manuscrit.** Soit $H$ un groupe fini d’ordre une puissance de $p$, agissant sur un espace vectoriel $M$ de dimension finie sur $k$. Dans les coinvariants $M_H$, on identifie un vecteur à ses translatés. Les invariants $M^H$ sont les vecteurs que le groupe fixe. La norme $\nu_H:M_H\to M^H$ envoie la classe d’un vecteur sur la somme de ses translatés. Le lemme 5.1 caractérise les modules projectifs par l’inversibilité de cette application. Le cas qui sert ici se lit au début de sa preuve. Sur une orbite où $H$ agit librement et transitivement, la norme envoie un représentant sur la somme de tous les vecteurs de base de l’orbite, chacun une fois. Son image a dimension un [M1, p. 12, lemme 5.1 et preuve].

**Dans CYC-0002.** À la racine de l’arbre fourni, le compteur a déjà distingué les évaluations que les clauses peuvent voir. Si les paramètres libres forment un espace binaire de dimension $d$ et si les formes visibles engendrent un espace de dimension $r$, chaque évaluation retenue se prolonge de $2^{d-r}$ manières. Le laboratoire obtient ce facteur par le théorème du rang. [Démonstration de CYC-0002, passage à la racine](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0002.md)

**Inférence de transfert.** Le noyau $H$ des formes visibles agit par translations sur l’ensemble $X$ des solutions. Chaque fibre non vide de la projection est une orbite libre et transitive. Dans l’espace vectoriel de base $X$, en caractéristique deux, des orbites distinctes ont des sommes de supports disjoints. Le calcul de M1 donne donc un rang de norme égal au nombre d’évaluations retenues à la racine. En multipliant ce rang entier par $|H|=2^{d-r}$, on retrouve le nombre de solutions. La liberté de l’action est essentielle. Un point fixé par un groupe d’ordre deux contribuerait deux fois le même vecteur à sa norme, donc zéro en caractéristique deux.

**Test sur le témoin du contradicteur.** Parmi les 32 mots $(h,u,v,t,s)$, j’ai énuméré ceux qui vérifient $t=1\oplus u\oplus v$ et les trois clauses $h\lor u,\ h\lor v,\ t$. Les triplets retenus $(h,u,v)$ sont $011,100,111$. Chacun impose $t=1$ et admet les deux valeurs de $s$. Échanger ces valeurs définit l’action de $\mathbb Z/2$. Dans la base des six solutions rangées par paires, l’opérateur somme de l’identité et de l’échange donne trois blocs $2\times2$ remplis de uns sur la diagonale, avec des zéros ailleurs. L’élimination binaire donne un rang de trois et le compte $2\times3=6$. [Témoin à cinq bits](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0002-critique.md)

**Verdict.** Le calcul de norme fournit une seconde justification du facteur de multiplicité à la racine. Construire sa matrice sur une base indexée par toutes les solutions exige déjà de disposer de ces solutions. Ce contrôle n’améliore donc pas la borne de fusion du cycle et ne décide pas SAT en temps polynomial. [Bilan de CYC-0002](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0002.md)

**Contrôles de lecture.** Texte paginé consulté pour l’énoncé, les étapes de preuve et les conséquences de M1. Pages PDF 2, 12 et 19 relues en image à 200 dpi pour les quantificateurs, le sens de la norme et la condition d’arrêt. Contre-lecture de l’hypothèse d’action libre et calcul du petit témoin par le même lecteur. L’index Lean fourni pour la révision citée ne contient aucune entrée au titre de M1. Aucune compilation Lean ni reproduction intégrale de la preuve catégorique n’a été réalisée pour cette fiche. Un audit indépendant reste à faire.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui appellent ses références. [M1, p. 24](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Fiber-functors-for-finite-symmetric-tensor-categories-in-positive-characteristic-September-24-2026/paper.pdf#page=24).

La [liste complète des 18 travaux](../../../laboratoire/02_LITERATURE/foncteurs-fibres-tour-verlinde-travaux-anterieurs.md) donne les renvois pour chaque étape. Les travaux suivants interviennent dans les arguments décrits ci-dessus.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Dave Benson, Pavel Etingof, Victor Ostrik, *New incompressible symmetric tensor categories in positive characteristic* | 2023 | M1 [2] · Construit les étages de la tour et fournit le lemme sur les modules basculants à poids bornés. | à verser |
| Leo G. Chouinard, II, *Projectivity and relative projectivity over group rings* | 1976 | M1 [5] · Fournit le théorème de détection de la projectivité par les sous-groupes abéliens élémentaires. | à verser |
| Kevin Coulembier, Pavel Etingof, Victor Ostrik, *On Frobenius exact symmetric tensor categories* | 2023 | M1 [8] · Détecte le défaut de projectivité par le symétriseur. | à verser |
| Kevin Coulembier, Johannes Flake, *Towards higher Frobenius functors for symmetric tensor categories* | 2026 | M1 [11] · Construit les foncteurs supérieurs et donne la factorisation fidèle de la restriction stable. | à verser |
| Pavel Etingof, Shlomo Gelaki, *Finite symmetric tensor categories with the Chevalley property in characteristic 2* | 2021 | M1 [16] · Étend le foncteur fibre à une catégorie dont tous les objets simples appartiennent à la sous-catégorie considérée. | à verser |
| Pavel Etingof, Victor Ostrik, *On the Frobenius functor for symmetric tensor categories in positive characteristic* | 2021 | M1 [18] · Caractérise l’exactitude par l’image d’un projectif et traite la sous-catégorie où le foncteur ordinaire est exact. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-208/README.md`](../../../fiches/openai-math-208/README.md)
