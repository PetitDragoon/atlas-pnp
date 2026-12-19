---
aliases:
  - "Famille 195 · Un anneau local complet sans petit module de Cohen–Macaulay"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-195/README.md"
---

# Famille 195 · Un anneau local complet sans petit module de Cohen–Macaulay

Statut — Appui local à CYC-0030 pour certifier la séparation du tore en lignes.  
Relevé — 2026-11-28  
Mots-clés — module de Cohen–Macaulay, surface projective, forme linéaire, directions du tore  
Concepts — transfert, verification, borne
Repasse — 2026-12-02, GPT (repasse complète, lot 34)

## Questions et réponses

**Comment exclure tous les modules de profondeur maximale sur un anneau local complet, même ceux qui ne portent pas de graduation ?** L’anneau est construit au sommet d’un cône sur une surface. Un tel module non nul de type fini imposerait une inégalité entre les nombres de la surface. Le revêtement choisi pour le paramètre sept viole cette inégalité.

**Comment la surface du cône exclut-elle un petit module de Cohen–Macaulay ?** L’existence d’un module non nul de type fini et de profondeur maximale imposerait $K_X^2-2c_2(X)\le6H^2$. Pour le paramètre premier $n=7$, la construction donne 13 377 à gauche et 10 290 à droite, en contradiction avec cette condition.

**Quel certificat linéaire sépare les classes du tore du cycle 30 ?** Une forme linéaire non nulle qui annule chaque pas survivant reste constante sur les classes accessibles. Pour les huit pas horizontaux modulo 11, la coordonnée $y$ est une telle forme. L’extraction des pas depuis les clauses relève du détecteur du cycle.

## En mots simples

On cherche un anneau où aucun module non nul de type fini ne puisse atteindre la profondeur maximale. Examiner les modules un à un laisserait de côté ceux que l’on ne sait pas décrire. La preuve associe au sommet d’un cône une surface dont on peut calculer plusieurs nombres. L’existence d’un seul des modules recherchés imposerait une inégalité entre ces nombres. Sur la surface choisie, le calcul la contredit.

## Ce qui a débloqué

- **Familles** — géométrisation, contradiction
- **Sphère de départ** — algèbre
- **Transformation** — Traduire l’existence du module sur le cône complété en une condition numérique sur sa surface de base.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Encadrement des pentes d’un faisceau sur le diviseur, puis majoration de leur variance. — ancrage : « Le lemme 5.1, puis la borne $1/4$ sur la variance de ces pentes, donnent le majorant qui entraîne l’inégalité [M1, p. 7–10]. »
- **Hypothèse qui rend l’outil applicable** — Le cône est construit sur une surface lisse munie d’une polarisation ample engendrée par ses sections. — ancrage : « La base du cône est une surface projective complexe lisse et intègre $X$, munie d’un diviseur ample $H$ engendré par ses sections globales. »
- **Forme d’obstacle levé** — Une condition nécessaire commune permet d’exclure tous les modules candidats par un seul calcul. — ancrage : « Pour le paramètre premier $n=7$, la construction donne 13 377 à gauche et 10 290 à droite, en contradiction avec cette condition. »
- **Ce que l’outil ne donne pas** — Le paramètre du revêtement n’est pas une taille d’entrée pour un calcul.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Peut-on toujours trouver, sur un anneau local complet intègre et noethérien, un module non nul de type fini dont la profondeur atteint la dimension de l’anneau ? La profondeur mesure la longueur maximale d’une suite d’éléments de l’idéal maximal qui agissent successivement de manière injective sur les quotients du module. En algèbre, « petit » signifie ici *engendré par un nombre fini d’éléments*, quel que soit ce nombre. OpenAI construit un anneau normal de dimension trois, contenant les complexes et de corps résiduel complexe, sur lequel **tout** module non nul de type fini a une profondeur strictement inférieure à trois. Cela inclut les modules dépourvus de graduation. M1, unique manuscrit de la famille, donne la construction et la preuve [M1, p. 2, théorème 1.1]. [Prépublication du 23 septembre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Complete-Local-Domain-Without-a-Small-Cohen-Macaulay-Module-September-23-2026/paper.pdf)

L’anneau est celui du sommet d’un cône, complété en ce sommet. La base du cône est une surface projective complexe lisse et intègre $X$, munie d’un diviseur ample $H$ engendré par ses sections globales. Pour **tout** tel couple, l’existence du module impose $K_X^2-2c_2(X)\leq 6H^2$, où $K_X$ est le diviseur canonique, $c_2(X)$ le second nombre de Chern et $H^2$ l’auto-intersection de $H$ [M1, p. 3, théorème 1.2]. Le lemme 3.1 resserre les pentes des facteurs d’un faisceau dans un intervalle de longueur au plus un. Le lemme 4.1 donne un minorant nul pour une expression en classes de Chern. Le lemme 5.1, puis la borne $1/4$ sur la variance de ces pentes, donnent le majorant qui entraîne l’inégalité [M1, p. 7–10].

Pour chaque premier $n\geq 3$, la construction donne $H^2=5n^3$ et $K_X^2-2c_2(X)=n^3(n^2-10)$ [M1, p. 10, proposition 6.1]. À $n=7$, le membre de gauche vaut $13\,377$ et le plafond vaut $6\times1\,715=10\,290$. L’écart de $3\,087$ exclut le module. Le même exemple exclut un tel module sur l’anneau local avant complétion, car un module de profondeur trois y conserverait sa profondeur après complétion fidèlement plate [M1, p. 15, corollaire 7.1]. L’entier $n$ paramètre un revêtement géométrique. Le théorème ne donne aucun coût de calcul en fonction d’une taille d’entrée.

## Le pas de preuve réutilisable dans CYC-0030

**Dans M1.** Le degré du revêtement est $n^5$. Son groupe de Galois s’identifie d’abord à un sous-espace de $\mathbb F_n^5$. S’il était propre, une forme linéaire non nulle s’annulerait sur tous ses éléments. Les coefficients de cette forme fourniraient alors une relation entre les cinq radicandes, que leurs valuations excluent. Le groupe remplit donc l’espace [M1, p. 12, preuve du lemme 6.2].

**Dans le laboratoire.** Le détecteur conserve certaines translations d’un tore $\mathbb F_p^2$, avec $p$ premier impair. Les pas conservés engendrent un sous-espace $U$. Le cycle prouve que les classes d’auxiliaires qu’il propose sont exactement les classes $z+U$. La question est de savoir si ces classes réunissent tout le tore. Le calcul des directions se fait sur $\mathbb F_p$ tandis que la matrice d’incidence construite depuis les clauses est binaire. [Démonstration de CYC-0030, §8](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0030.md)

**Transfert et test.** Le critère employé pour le groupe de Galois donne un certificat de séparation dès que les pas sont connus. Il suffit d’exhiber $(a,b)\ne(0,0)$ tel que $au+bv=0\pmod p$ pour chaque pas conservé $(u,v)$. Toute translation permise préserve alors $ax+by$. Dans le témoin $p=11$, les huit pas $(j,0)$, $1\leq j\leq8$, préservent $y$. La présence de $(1,0)$ permet de parcourir toute ligne horizontale. On retrouve donc onze classes de onze points. Une fois $(0,1)$ rétabli, les deux pas de base imposent successivement $a=b=0$ et les 121 points sont réunis. Sur les listes de pas archivées, l’énumération des couples $(a,b)$ donne 11 formes annulantes, zéro compris, puis une seule après restauration. Sur le témoin $p=13$, on obtient respectivement 13 et 1. [Pas archivés et résultats du détecteur](../../../laboratoire/07_EXPERIMENTS/CYC-0030/directions.json)

**Verdict.** L’argument linéaire du lemme 6.2 donne un témoin explicite de l’échec déjà établi sur le tore de CYC-0030. Extraire les pas survivants du fichier de clauses et vérifier les retraits d’occurrences restent des étapes propres au laboratoire. Le contre-exemple de Cohen–Macaulay ne fournit pas de borne pour SAT. [Bilan de CYC-0030](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md)

## Contrôles et portée

Lecture du manuscrit paginé et contrôle sur les images des pages PDF 3, 12 et 15. La contre-lecture a porté sur le sens de l’implication du théorème 1.2, la condition de primalité et la distinction entre les deux corps finis employés dans le cycle. Les valeurs du cône et les formes annulantes ont été recalculées. Le détecteur DIMACS complet n’a pas été réexécuté. L’index Lean signale la déclaration `OAI.SmallCM.candidate_ring_properties` et indique `review.status: unchecked`. Cette entrée seule ne documente ni une compilation du théorème de non-existence entier, ni son audit. Aucun contrôle Lean local ni audit par un second lecteur n’a été effectué. [Index officiel de la révision](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 16–17](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Complete-Local-Domain-Without-a-Small-Cohen-Macaulay-Module-September-23-2026/paper.pdf#page=16) et les passages qui emploient ces travaux.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Cristian Anghel, *Smooth counterexamples to the Eisenbud–Schreyer–Weyman Ulrich existence problem* | 2026 | M1, réf. 3, p. 10 · La construction reprend l’arrangement du quadrangle complet et sa polarisation. Le manuscrit vérifie les propriétés du revêtement. | à verser |
| Arnaud Beauville, *Ulrich bundles: to be or not to be* | 2017 | M1, réf. 4, p. 3 · Le calcul par l’inégalité du discriminant et l’indice de Hodge sur une surface de rang un précède l’argument numérique que M1 adapte aux facteurs semi-stables. | à verser |
| Kai Behrend, *Donaldson–Thomas type invariants via microlocal geometry* | 2009 | M1, réf. 5, p. 13 · L’additivité de la caractéristique d’Euler et la formule de Chern–Gauss–Bonnet donnent le second nombre de Chern du revêtement. | à verser |
| Xuemiao Chen et Song Sun, *Algebraic tangent cones of reflexive sheaves* | 2020 | M1, réf. 9, p. 7 · La modification le long du diviseur reprend l’idée de contrôler les pentes. Le manuscrit démontre sa variante algébrique. | à verser |
| Robin Hartshorne, *Algebraic Geometry* | 1977 | M1, réf. 11, p. 14 · Le critère numérique d’amplitude sur une surface établit l’amplitude du diviseur de la construction. | à verser |
| Friedrich Hirzebruch, *Arrangements of lines and algebraic surfaces* | 1983 | M1, réf. 12, p. 13 · Le calcul par strates retrouve les formules de nombres de Chern pour l’arrangement de six droites. | à verser |
| Daniel Huybrechts et Manfred Lehn, *The Geometry of Moduli Spaces of Sheaves* | 1997 | M1, réf. 18, p. 7, 10 · La filtration par pentes puis l’inégalité du discriminant sur ses facteurs semi-stables donnent la contrainte numérique. | à verser |
| The Stacks Project Authors, *The Stacks Project* | 2026 | M1, réf. 19, p. 5–6, 11, 15 · La complétion des modules finis, la liberté sur le lieu régulier et la platitude de la complétion relient le module au fibré sur le cône. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-195/README.md`](../../../fiches/openai-math-195/README.md)
