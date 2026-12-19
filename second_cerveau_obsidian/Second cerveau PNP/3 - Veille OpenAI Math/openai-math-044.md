---
aliases:
  - "Famille 044 · La conjecture cohomologique équivariante de Hikita pour les carquois"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-044/README.md"
---

# Famille 044 · La conjecture cohomologique équivariante de Hikita pour les carquois

Statut — Résultat démontré sur papier dans la prépublication. Aucun appui établi pour une conclusion P/NP du laboratoire.  
Relevé — 2026-11-28  
Mots-clés — carquois, variété de Nakajima, branche de Coulomb, schéma fixe, coupure de graphe  
Concepts — transfert, coupure, decision
Repasse — 2026-12-02, GPT (repasse complète, lot 20)

## Questions et réponses

**Comment savoir si deux algèbres construites à partir du même graphe orienté satisfont exactement les mêmes relations ?** Les paramètres du graphe donnent une application vers chaque algèbre. Sous les hypothèses de stabilité du manuscrit, les deux applications sont surjectives et ont le même noyau, même lorsque le lieu fixe possède des éléments nilpotents.

**Quelles algèbres compare la conjecture cohomologique de Hikita pour un carquois ?** Elle compare la cohomologie équivariante de la variété de Nakajima et les fonctions sur un lieu fixe de la branche de Coulomb. Le résultat admet les boucles et flèches multiples sous les hypothèses de stabilité indiquées.

**Que doit conserver une coupure de carquois pour tester l’orientation d’un réseau de glace ?** La coupure du manuscrit utilise les incidences avec leurs multiplicités. L’extension sur la glace dépend aussi du sens déjà imposé aux arêtes, indispensable pour tester le bilan de la coupe.

## En mots simples

Un même graphe donne deux façons de calculer avec des quantités géométriques. Pour les comparer, il faut savoir quelles expressions s’annulent dans chacune. Regarder seulement les valeurs aux points ferait perdre certaines quantités dont une puissance est nulle. En partant des mêmes paramètres des deux côtés, on retrouve exactement les mêmes expressions nulles.

## Ce qui a débloqué

- **Familles** — transformation, algébrisation
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Passer de la comparaison des points à celle des idéaux de relations dans un même anneau de coefficients.
- **Sphère d’accueil** — algèbre
- **Outil** — Comparer les noyaux des deux applications issues de l’anneau de coefficients. — ancrage : « Les deux applications issues du même anneau de coefficients $R=H^*_{G\times F}(\mathrm{pt};\mathbb C)$ sont alors surjectives et ont le même noyau. »
- **Hypothèse qui rend l’outil applicable** — Sur la fibre nulle, la semi-stabilité entraîne la stabilité et le stabilisateur est trivial. — ancrage : « Tout point semi-stable doit être stable, et son stabilisateur dans $G$ doit être trivial. »
- **Forme d’obstacle levé** — Reconnaître les mêmes relations tout en conservant les éléments nilpotents du lieu fixe. — ancrage : « Sous les hypothèses de stabilité du manuscrit, les deux applications sont surjectives et ont le même noyau, même lorsque le lieu fixe possède des éléments nilpotents. »
- **Ce que l’outil ne donne pas** — Le théorème n’évalue pas le coût de calcul d’une présentation.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où les auteurs emploient ces travaux. Les repères entre crochets renvoient à la numérotation des sources. [M1, p. 38–41](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-equivariant-cohomological-Hikita-conjecture-for-arbitrary-quivers-September-24-2026/main.pdf#page=38)

Le tableau reprend 7 travaux décisifs. La [liste complète des 20 travaux](../../../laboratoire/02_LITERATURE/hikita-carquois-travaux-anterieurs.md) donne le rôle de chacun.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Alexander Braverman, Michael Finkelberg et Hiraku Nakajima, *Towards a mathematical definition of Coulomb branches of 3-dimensional N = 4 gauge theories, II* | 2018 | M1 [4] · Localisation de l’algèbre de convolution, poids et formule minuscule (p. 7 et 11). | à verser |
| Michel Brion, *Equivariant cohomology and equivariant intersection theory* | 1998 | M1 [6] · Localisation par un sous-tore sur l’espace avant quotient pour retirer les boucles (p. 30). | à verser |
| Tamás Hausel, *Betti numbers of holomorphic symplectic quotients via arithmetic Fourier transform* | 2006 | M1 [16] · Calcul des nombres de Betti, y compris avec boucles, pour comparer les dimensions graduées (p. 27). | à verser |
| Shivang Jindal et Andrei Neguţ, *The loop-nilpotent cohomological Hall algebra* | 2026 | M1 [23] · Génération sur l’anneau des paramètres et support des générateurs en vecteurs de dimension (p. 32–35). | à verser |
| Kevin McGerty et Thomas Nevins, *Kirwan surjectivity for quiver varieties* | 2018 | M1 [32] · Surjectivité ordinaire et équivariante des classes tautologiques (p. 8–9 et 17). | à verser |
| Alexander Tsymbaliuk, *Difference operators via GKLO-type homomorphisms: shuffle approach and application to quantum Q-systems* | 2023 | M1 [41] · Morphismes vers les opérateurs aux différences, spécialisés aux paramètres polynomiaux (p. 32–33). | à verser |
| Alex Weekes, *Generators for Coulomb branches of quiver gauge theories* | 2019 | M1 [42] · Génération par les classes minuscules pour tout carquois (p. 7). | à verser |

## Ce que démontre le manuscrit

Un carquois est un graphe dont les flèches sont orientées. À partir du même carquois, on construit deux algèbres. La première décrit des classes topologiques sur un espace de représentations du graphe, la variété de Nakajima. La seconde décrit les fonctions sur le lieu fixe d'une symétrie dans un autre espace, la branche de Coulomb. La conjecture demande si les mêmes paramètres engendrent les deux algèbres et y satisfont exactement les mêmes relations. M1, unique manuscrit de la famille, établit cette identification. [M1, p. 1–2, §1.1 et théorème 1.1] [OpenAI, manuscrit du 24 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-equivariant-cohomological-Hikita-conjecture-for-arbitrary-quivers-September-24-2026/main.pdf)

Le théorème porte sur **tout carquois fini**, boucles et flèches multiples comprises, sur tous les vecteurs de dimension et de cadrage $v,w$, et sur tout tore algébrique $F$ agissant linéairement sur l'espace des représentations et commutant avec le groupe de changement de bases $G=\prod_i\mathrm{GL}(v_i,\mathbb C)$. Le caractère de stabilité $\nu$ doit satisfaire deux conditions sur la fibre nulle de l'application moment. Tout point semi-stable doit être stable, et son stabilisateur dans $G$ doit être trivial. Les deux applications issues du même anneau de coefficients $R=H^*_{G\times F}(\mathrm{pt};\mathbb C)$ sont alors surjectives et ont le même noyau. Elles induisent l'isomorphisme canonique d'algèbres graduées

$$H_F^*(X;\mathbb C)\ \cong\ \mathbb C[Y_{\mathfrak f}^{\nu}].$$

Ici $X$ est la variété de Nakajima et $Y_{\mathfrak f}^{\nu}$ le sous-schéma fixé par le sous-groupe à un paramètre associé à $\nu$. L'algèbre de droite conserve les éléments nilpotents, qui peuvent être non nuls tout en s'annulant en chaque point. Lorsque $X$ est vide, les deux anneaux sont nuls. Le nombre de sommets, le nombre de flèches et les rangs peuvent varier. L'énoncé ne donne ni encodage en bits ni coût de calcul d'une présentation de l'anneau. [M1, p. 1, (1.1)–(1.2), et p. 2, (1.5)–(1.6) et théorème 1.1]

La preuve identifie d'abord la cohomologie à l'anneau du lieu fixe du tore topologique entier. Elle montre séparément que le sous-groupe associé à $\nu$ définit le même sous-schéma fixe. Cette seconde étape importe même pour un caractère régulier. Dans l'exemple à deux sommets isolés, $v=w=(1,1)$ et $\nu=(1,-1)$. Le produit de deux classes de poids $1$ et $-1$ a poids zéro, mais il s'annule dans le quotient puisque chacun des deux facteurs appartient à l'idéal engendré par les poids non nuls. [M1, p. 31, théorème 7.4 et §8, p. 36, proposition 8.4, et p. 38, fin de la preuve]

## La coupure commune et la limite du transfert

**Dans M1**, un calcul intermédiaire associe à chaque coupure d'un multigraphe auxiliaire un produit de formes linéaires. Cette étape prend le tore de saveur trivial et suppose une boucle au moins à chaque sommet de dimension positive. On ajoute au graphe auxiliaire un sommet de cadrage. Les arêtes du bord d'un sous-ensemble fournissent les facteurs du produit, et les produits engendrent un idéal. **Calcul tiré de (5.3).** Avec un seul sommet de dimension un, une boucle et un cadrage de dimension deux, il y a un seul emplacement et deux arêtes vers le sommet de cadrage. La seule coupure non vide donne $x\cdot x=x^2$. Le quotient auxiliaire $\mathbb C[x]/(x^2)$ a une base $1,x$ et un seul point complexe. Sa dimension deux compte ici deux classes linéairement indépendantes. [M1, §5, p. 17, §5.1, p. 19, (5.3), et p. 20, interprétation graphique]

**Au laboratoire**, CYC-0026 utilise le même objet combinatoire, les arêtes entre un ensemble de sommets et son complément. Chaque site de glace doit avoir deux flèches entrantes et deux sortantes. Pour toute période paire $n\geq4$, la région construite a huit sommets de degré quatre et neuf arêtes internes. Son bord compte donc $4\times8-2\times9=14$ arêtes. L'équilibre impose sept sorties. Les huit sorties déjà prescrites rendent tout prolongement impossible, indépendamment du sens donné aux six arêtes restantes. [Démonstration de CYC-0026](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0026.md)

**Inférence.** Dans le calcul de M1, les facteurs du produit dépendent des incidences et de leurs multiplicités. Dans le témoin du laboratoire, la réponse dépend aussi du sens déjà imposé aux flèches. Pour transférer le théorème, il faudrait traduire ces prescriptions en données algébriques et prouver qu'une propriété identifiable du quotient équivaut à l'existence d'un prolongement. Pour conclure sur une décision en temps polynomial, il faudrait de plus borner le coût de la traduction et du test en fonction de la longueur de l'instance. Aucune de ces étapes n'est établie dans les pièces lues.

**Verdict —** La formule de coupure de M1 éclaire une ressemblance de construction, mais elle ne fournit ni le certificat d'orientation de CYC-0026 ni un algorithme ou une borne pour P contre NP.

## Contrôles de lecture

La pagination du texte extrait concorde avec les 41 numéros de page imprimés. La lecture ciblée a porté sur l'énoncé, les deux étapes de comparaison, le calcul des idéaux de coupure et la conclusion. Les pages PDF 2, 19 et 31 ont été relues en image à 200 dpi. La contre-lecture a porté en particulier sur la distinction entre poids zéro et classe survivant au quotient, sur les hypothèses propres au calcul intermédiaire et sur le sens de l'inégalité du témoin de glace. Les deux calculs élémentaires ci-dessus ont été refaits. Ces contrôles proviennent d'un seul lecteur. Les preuves géométriques et leurs dépendances n'ont pas fait l'objet d'un audit indépendant. L'index de formalisation fourni ne contient aucune entrée Hikita ou carquois pour M1. Aucune compilation Lean de ce théorème n'a été reproduite localement.

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-044/README.md`](../../../fiches/openai-math-044/README.md)
