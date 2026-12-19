---
aliases:
  - "Famille 019 · Des sections aux points rationnels, sur un corps p-adique puis sur un corps de nombres"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-019/README.md"
---

# Famille 019 · Des sections aux points rationnels, sur un corps p-adique puis sur un corps de nombres

Statut — Fiche de lecture ciblée. Aucun appui démonstratif établi pour P/NP.  
Relevé — 2026-11-28  
Mots-clés — courbes p-adiques, revêtements étales, sections, points rationnels, descente, glace  
Concepts — transfert, verification, decision, coupure
Repasse — 2026-12-02, GPT (repasse complète, lot 17)

## Questions et réponses

**Comment reconnaître les points rationnels d’une courbe à partir des relèvements de son groupe de symétrie arithmétique ?** Sur un corps local de caractéristique nulle à corps résiduel fini, le deuxième manuscrit identifie chaque classe de sections à un point rationnel unique pour les courbes considérées. Sur un corps de nombres, il faut en outre contrôler la compatibilité des données à toutes les places retenues.

**Quand une classe de sections du groupe fondamental étale détermine-t-elle un point rationnel unique ?** Sur une extension finie de ℚp, M2 traite les courbes lisses, propres, géométriquement connexes de genre au moins deux. Les sections sont prises à conjugaison près par le groupe fondamental géométrique.

**Quelle traduction manque pour décider l’extension d’une observation du réseau de glace par les sections ?** Il faudrait coder l’observation comme une donnée arithmétique locale dont la provenance d’une section globale équivaut au prolongement en orientation complète, avec un coût contrôlé.

## En mots simples

Un point de la courbe donne une manière cohérente de relever les symétries du corps de base. La difficulté consiste à partir d’un relèvement et à retrouver le point. Un revêtement qui a le bon nombre de feuillets au-dessus de chaque disque ne donne pas encore les racines nécessaires pour recoller ces feuillets. Il faut contrôler la racine d’un paramètre sur toute la région où les morceaux se rejoignent.

## Ce qui a débloqué

- **Familles** — construction, local-global
- **Sphère de départ** — théorie des nombres
- **Transformation** — Pour retrouver un point à partir d’une section, construire des revêtements qui se recollent sur les couronnes où la racine requise existe.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — M2 recolle les revêtements en utilisant des racines analytiques du paramètre sur les couronnes. — ancrage : « Sur **toute** l’image réciproque de chaque couronne, le paramètre doit admettre une racine analytique d’ordre multiple de tous les indices de ramification au-dessus du point concerné. »
- **Hypothèse qui rend l’outil applicable** — La bijection locale concerne les courbes lisses, propres, géométriquement connexes de genre au moins deux sur une extension finie du corps local indiqué. — ancrage : « Pour tout premier $p$, toute extension finie $k/\mathbb Q_p$ et toute courbe lisse, propre, géométriquement connexe de genre au moins deux, chaque classe de sections provient d’exactement un point de $X(k)$. »
- **Forme d’obstacle levé** — La divisibilité des degrés au-dessus des disques ne suffisait pas pour recoller sur la couronne entière. — ancrage : « La divisibilité des degrés dans M1 ne fournit pas cette racine. »
- **Ce que l’outil ne donne pas** — Sur un corps de nombres, la conclusion générale est conditionnée par un problème de descente.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet


## Ce que disent les deux prépublications

**M1 construit un même revêtement pour tous les disques prescrits.** Soient $p$ premier, $k$ une extension finie de $\mathbb Q_p$, $\bar k$ sa clôture algébrique et $\Omega$ le complété de celle-ci. Sur une courbe $X/\bar k$ lisse, propre, connexe, de genre au moins deux, on fixe $d\geq1$ points distincts avec leurs paramètres locaux rationnels. Dans des cartes disjointes de rayons $R_i$, on retire les disques ouverts $V_i$ de rayons $r_i\in|\Omega^\times|$, avec $0<r_i<R_i$. L’extérieur $U$ doit contenir un point $\Omega$-rationnel. Il existe alors un revêtement fini étale surjectif $Y\to X$, de source connexe, dont **une** composante au-dessus de $U$ reproduit tout $U$ à l’identique. Au-dessus de **chaque** disque fixé, **toute** composante a un degré divisible par $p$. Dans le graphe auxiliaire de la figure 1, trois arêtes parallèles relient deux sommets. Le nombre de cycles indépendants vaut $3-2+1=2$. Ce calcul illustre l’étape qui place un cycle au-dessus de chaque disque. [M1, p. 1, théorème 1.1 ; p. 3, proposition 2.2 ; p. 4, figure 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Etale-covers-with-a-prescribed-exterior-sheet-September-24-2026/main.pdf)

**M2 identifie les points par les sections.** À tout point rationnel d’une courbe $X/k$ correspond une manière de relever le groupe de Galois absolu $G_k$ dans le groupe fondamental étale de la courbe. Un tel relèvement est une *section* si c’est un homomorphisme continu et si la projection vers $G_k$ redonne l’identité. Pour tout premier $p$, toute extension finie $k/\mathbb Q_p$ et toute courbe lisse, propre, géométriquement connexe de genre au moins deux, chaque classe de sections provient d’exactement un point de $X(k)$. On prend les classes à conjugaison près par tout le groupe fondamental géométrique. M2 emploie un recollement dont l’hypothèse précise dépasse la conclusion de M1. Sur **toute** l’image réciproque de chaque couronne, le paramètre doit admettre une racine analytique d’ordre multiple de tous les indices de ramification au-dessus du point concerné. La divisibilité des degrés dans M1 ne fournit pas cette racine. [M2, p. 2, théorème 1.1 ; p. 6, proposition 3.2 ; p. 13, proposition 5.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-p-adic-section-conjecture-October-6-2026/main.pdf)

Sur un corps de nombres $K$, la localisation d’une section donne un point à chaque place finie et une composante connexe à chaque place réelle. Les places complexes sont omises. La proposition 8.1 caractérise exactement l’image de cette localisation. Pour **chaque** torseur sous un groupe fini sur $K$, il doit exister **une même forme tordue définie sur $K$** où le tuple se relève à toutes les places retenues. Le théorème 8.2 donne la bijection globale si l’ensemble des tuples qui passent tous ces tests coïncide avec l’image diagonale des points rationnels. Le corollaire 8.5 l’applique notamment à $X_0(N)$ et $X_1(N)$ sur $\mathbb Q$, pour tout entier $N>0$ tel que la courbe considérée soit de genre au moins deux. [M2, p. 19, proposition 8.1 ; p. 20, théorème 8.2 ; p. 21, corollaire 8.5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-p-adic-section-conjecture-October-6-2026/main.pdf)

## Ce que le laboratoire peut comparer

**Fait du laboratoire.** CYC-0026 construit, pour toute période paire $n\geq4$, huit flèches qui passent la propagation locale et les coupes testées, alors qu’aucune orientation équilibrée ne les prolonge. À la période quatre, j’ai rejoué le test. La région de huit sites a neuf liaisons internes et donc $4\times8-2\times9=14$ liaisons de bord. L’équilibre exige sept sorties. Les huit sorties prescrites laissent six liaisons libres, d’où un excédent minimal de deux sorties. Les douze tranches historiques acceptent et le flot refuse. [[2 - Constatations du laboratoire/2026-11-28-glace-huit-lectures-toutes-periodes|Fiche CYC-0026]]

**Inférence de transfert.** L’objet comparable est l’image d’une application de restriction. Côté glace, elle contient les observations prolongeables en une orientation complète. Côté arithmétique, elle contient les tuples issus d’une section globale. Pour tirer un critère de décision du théorème de M2, il faudrait traduire une observation en données arithmétiques et prouver l’équivalence des deux conditions de prolongement. Il faudrait aussi borner le coût de cette traduction et du test en fonction de la longueur de l’entrée. M1 et M2 ne définissent aucun encodage des instances de glace ou de SAT. Le nombre fini $d$ de disques dans M1 et la quantification sur tous les torseurs finis dans M2 ne donnent aucune borne de temps sur ces instances. **Verdict — La famille éclaire la condition de compatibilité à démontrer, sans apporter de preuve supplémentaire au cycle ni de conclusion sur P contre NP.**

## Portée de la vérification

Lecture ciblée des textes paginés et contre-lecture des quantificateurs, du groupe de conjugaison et de l’hypothèse de descente. Les numéros cités sont ceux des pages PDF. Contrôle visuel à 200 ppp de passages de M1, p. 1 et 4, et de M2, p. 2, 19, 20 et 21. Le recalcul sur la glace porte sur la seule période quatre. L’index Lean de la révision étudiée ne répertorie aucun des deux titres. Aucune compilation Lean ni vérification indépendante des preuves arithmétiques n’a été effectuée pour cette fiche. [Index des formalisations](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Etale-covers-with-a-prescribed-exterior-sheet-September-24-2026/main.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-p-adic-section-conjecture-October-6-2026/main.pdf) et les passages qui citent ces travaux. Les renvois précisent si le résultat sert à construire le revêtement, à identifier une section ou à établir une application sur un corps de nombres.

La [liste complète des 24 travaux](../../../laboratoire/02_LITERATURE/openai-math-019-travaux-anterieurs.md) donne les renvois pour chaque manuscrit. Les travaux suivants interviennent dans les étapes principales.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Omid Amini, Matthew Baker, Erwan Brugallé et Joseph Rabinoff, *Lifting harmonic morphisms I: metrized complexes and Berkovich skeleta* | 2015 | M2 [1], p. 9 — Le relèvement des revêtements modérés de complexes métrisés produit un revêtement de courbes. | à verser |
| Jochen Koenigsmann, *On the ‘section conjecture’ in anabelian geometry* | 2005 | M2 [13], p. 16 — Le critère birationnel place l’image de la section relevée dans un groupe de décomposition horizontal. | à verser |
| Shinichi Mochizuki et Shota Tsujimura, *Resolution of nonsingularities, point-theoreticity, and metric-admissibility for p-adic hyperbolic curves* | 2024 | M1 [6], p. 3 — La résolution des non-singularités et la construction de cycles préparent un seul revêtement pour tous les disques. | à verser |
| Florian Pop et Jakob Stix, *Arithmetic in the fundamental group of a p-adic curve: On the p-adic section conjecture for curves* | 2017 | M2 [22], p. 18 — La description valuative de la section identifie une section de type horizontal à celle d’un point. | à verser |
| Michael Stoll, *Finite descent obstructions and rational points on curves* | 2007 | M2 [26], p. 21 — La descente finie abélienne identifie les tuples rationnels pour les courbes modulaires de l’application. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-019/README.md`](../../../fiches/openai-math-019/README.md)
