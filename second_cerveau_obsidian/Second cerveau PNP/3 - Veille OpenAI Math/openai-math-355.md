---
aliases:
  - "Famille 355 · Une seule forme limite à la première singularité d’une surface"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-355/README.md"
---

# Famille 355 · Une seule forme limite à la première singularité d’une surface

Statut — Lecture ciblée. Appui élémentaire au contrôle des retraits intermédiaires de CYC-0033.  
Relevé — 2026-11-28  
Mots-clés — courbure moyenne, flot tangent, centre fixe, mesure de Brakke, monotonie, projection des modèles  
Concepts — verification, transfert, decision
Repasse — 2026-12-03, GPT (repasse complète, lot 49)

## Questions et réponses

**Quand une surface devient singulière pour la première fois, la forme et l’orientation observées peuvent-elles dépendre de la suite des grossissements ?** En gardant le centre et le repère fixes, toutes les suites donnent la même limite lisse aux temps négatifs pour une surface initiale lisse, fermée, connexe et plongée dans l’espace à trois dimensions. Pour obtenir l’unicité, le manuscrit utilise une inégalité de gradient pour borner le déplacement restant du flot renormalisé près d’un modèle tangent. Pour les flots faibles, une comparaison entre instants étend l’égalité des mesures à chaque temps négatif.

**Deux suites de grossissements au même point d’une première singularité peuvent-elles donner des axes différents ?** Pour une surface initiale lisse fermée connexe plongée dans ℝ³, le manuscrit donne un unique modèle tangent, placement compris, à centre et repère fixés.

**Pourquoi la projection des modèles reste-t-elle constante pendant les retraits de clauses du cycle 33 ?** À ports fixés, chaque retrait ne peut qu’ajouter des mots projetés. Si les projections initiale et finale coïncident, toute projection intermédiaire est prise entre ces mêmes ensembles.

## En mots simples

On observe de plus en plus près le point où une surface en mouvement devient singulière. Même si la silhouette se répète, son axe pourrait changer avec le grossissement. La preuve contrôle le mouvement qui reste possible une fois que la surface grossie est proche d’une forme limite. Ce contrôle impose à tous les grossissements de retrouver la même forme à la même place. Dans la description par des mesures, un instant exceptionnel est encadré par deux instants où la limite est déjà connue.

## Quelle forme voit-on en grossissant la singularité ?

**Fait du manuscrit.** Une surface évolue selon sa courbure moyenne jusqu’au premier instant $T$ où elle cesse d’être lisse. Si l’on grossit la région autour d’un même point singulier $x_0$, deux suites de grossissements pourraient en principe donner deux formes limites, ou la même forme suivant deux axes différents. M1 affirme l’unicité de la forme **et de son placement**. Pour toute surface initiale lisse, compacte, connexe, plongée sans bord dans $\mathbb R^3$, et pour chaque point singulier $(x_0,T)$ de son flot lisse maximal, il existe une surface lisse proprement plongée $S$ qui se contracte par homothéties. Pour $s<0$, la surface grossie est $M_s^\lambda=\lambda(M_{T+\lambda^{-2}s}-x_0)$, dès que l’instant initialement observé $T+\lambda^{-2}s$ appartient à $[0,T)$. Lorsque $\lambda$ tend vers l’infini, toute la famille converge localement en espace, de façon lisse et avec multiplicité un, vers $\sqrt{-s}\,S$, uniformément pour $s$ dans chaque intervalle compact de temps strictement négatifs. Le centre et le repère ambiant restent fixes. La convexité moyenne et la prescription préalable d’un modèle sont superflues. Le théorème porte sur une donnée géométrique continue, sans taille d’entrée en bits. [M1, p. 2, équation (1.1) et théorème 1.1, unique manuscrit de la famille](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tangent-flow-uniqueness-2026-09-24/paper.pdf#page=2)

**Le passage de « presque tout temps » à « tout temps ».** Le manuscrit traite aussi les flots tangents faibles de Brakke selon sa convention. Le lemme 2.1 compare leur mesure $\mu_s$ à la mesure d’aire $\nu_s$ du modèle lisse. Ses hypothèses comprennent une courbure de carré localement intégrable dans l’espace-temps, avec contrôle local de masse, et l’inégalité de Brakke pour **toute** paire d’instants, y compris exceptionnels, avec des tests pouvant être non nuls aux extrémités. Si les mesures coïncident presque partout en temps, alors, pour tout test spatial lisse positif ou nul à support compact $\phi$, la différence $h(s)=\mu_s(\phi)-\nu_s(\phi)$ est décroissante au sens large. Autour de chaque temps intérieur $s$, on peut choisir deux instants $a<s<b$ d’égalité. Ainsi $0=h(a)\ge h(s)\ge h(b)=0$. Ces tests déterminent la mesure, d’où l’égalité à **chaque** temps négatif. C’est cette dernière étape d’ordre qui a un équivalent discret. [M1, p. 5–6, lemme 2.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tangent-flow-uniqueness-2026-09-24/paper.pdf#page=5)

## Ce qui a débloqué

- **Familles** — flot et potentiel, compacité et limite
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Après recentrage et changement d’échelle, la preuve borne ce que la surface peut encore parcourir près du modèle. La convergence a lieu dans le repère initial. [M1, §1.2, p. 3, et proposition 9.5, p. 97–98](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tangent-flow-uniqueness-2026-09-24/paper.pdf#page=97)
- **Sphère d’accueil** — analyse
- **Outil** — Une inégalité de gradient contrôle le déplacement restant du flot renormalisé au voisinage d’une limite tangente. — ancrage : « Pour obtenir l’unicité, le manuscrit utilise une inégalité de gradient pour borner le déplacement restant du flot renormalisé près d’un modèle tangent. »
- **Hypothèse qui rend l’outil applicable** — La surface initiale est lisse, fermée, connexe et plongée dans l’espace à trois dimensions, et les grossissements gardent le même centre et le même repère. — ancrage : « En gardant le centre et le repère fixes, toutes les suites donnent la même limite lisse aux temps négatifs pour une surface initiale lisse, fermée, connexe et plongée dans l’espace à trois dimensions. »
- **Forme d’obstacle levé** — Il faut empêcher que deux suites de grossissements sélectionnent des placements différents d’un même modèle. — ancrage : « Si l’on grossit la région autour d’un même point singulier $x_0$, deux suites de grossissements pourraient en principe donner deux formes limites, ou la même forme suivant deux axes différents. »
- **Ce que l’outil ne donne pas** — Le contrôle discret des étapes intermédiaires suppose connues les deux projections extrêmes.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Que peut-on garantir au milieu d’un retrait de clauses ?

**Fait du laboratoire.** CYC-0033 fixe un mot sur les ports d’un circuit de parité et demande s’il se prolonge en un modèle. Sur l’instance canonique à 12 ports, 289 couples de variables privées permettent de retirer $3\times289=867$ des 915 clauses. Avant et après ce retrait, les 4 096 mots reçoivent les mêmes réponses, dont 2 048 positives. [Rapport CYC-0033](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0033.md)

**Inférence de transfert.** Fixons les mêmes ports et supprimons une partie quelconque de ces 867 occurrences, dans un ordre quelconque. Pour un mot $w$, l’indicateur de l’existence d’un prolongement ne peut que croître lorsqu’on retire des clauses. Sa valeur intermédiaire est donc comprise entre ses deux valeurs connues, qui sont égales. On certifie ainsi la réponse pour chaque retrait partiel sans relancer le solveur à chaque étape. La monotonie vient ici de l’inclusion des ensembles de modèles. L’égalité aux deux extrémités vient du cycle. Le raisonnement d’encadrement isolé dans le lemme 2.1 suffit à les combiner.

**Calcul sur le générateur du cycle.** J’ai pris trois ports et trois couples privés, soit 12 variables et 21 clauses. Après chacun des neuf retraits successifs des clauses privées en partant de la fin du fichier, j’ai énuméré les $2^{12}$ réglages, en gardant les 12 variables comme univers de comptage. Aux dix étapes, initiale comprise, les mots admis sont exactement `000`, `011`, `101` et `110`. Le nombre de modèles complets passe pourtant de 40 à 48 dès le premier retrait et atteint 512 au dernier. L’invariant certifié porte donc sur les réponses aux ports. La découverte du bloc privé et le coût mesuré du solveur relèvent des arguments propres au laboratoire. [Générateur de CYC-0033](../../../laboratoire/07_EXPERIMENTS/CYC-0033/cycle_xor.py)

**Verdict.** L’encadrement par monotonie du lemme 2.1 justifie un contrôle intermédiaire précis de CYC-0033 dès que les deux projections extrêmes sont connues. Cet appui se limite aux suppressions de clauses à ports fixes. Il ne fournit aucune borne pour la décision de SAT en général.

**Contrôles et portée.** Lecture ciblée du texte paginé, notamment p. 1–6, 86–87 et 97–99. Vérification visuelle de la définition du grossissement et du théorème p. 2, puis des hypothèses et du sens des inégalités p. 5–6 sur des rendus à 200 ppp pour ces deux dernières pages. La contre-lecture a vérifié le centre fixe, l’exclusion du temps zéro et la différence entre prolongements et mots admis. Le petit calcul a été exécuté pour cette fiche. Les chiffres de l’instance à 12 ports proviennent du rapport. Cette lecture à une personne ne reproduit ni la preuve d’analyse géométrique dans son intégralité ni un audit indépendant. Le titre et le chemin du manuscrit n’apparaissent pas dans l’index Lean fourni avec la révision citée. Aucune compilation Lean effectuée.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 99–100](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Tangent-flow-uniqueness-2026-09-24/paper.pdf#page=99) et les passages où chaque travail intervient.

Le tableau retient 3 travaux décisifs. Le [relevé complet des 20 travaux](../../../laboratoire/02_LITERATURE/unicite-flots-tangents-travaux-anterieurs.md) donne les autres emplois.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Matthias Aschenbrenner et Ahmed Srhir, *Analytic Nullstellensätze and the model theory of valued fields* | 2024 | M1, réf. 3, p. 86. Le critère par arcs formels donne un certificat fini pour les variables qui décrivent l’ouverture des bouts. | à verser |
| Richard H. Bamler et Bruce Kleiner, [*On the multiplicity one conjecture for mean curvature flows of surfaces*](https://arxiv.org/abs/2312.02106v3) | 2024 | M1, réf. 4, p. 3,6–7. La multiplicité un et la structure des bouts fournissent le modèle tangent lisse auquel appliquer la preuve d’unicité. | à verser |
| Stanislas Łojasiewicz, *Sur la géométrie semi- et sous-analytique* | 1993 | M1, réf. 20, p. 4,89. L’inégalité analytique de gradient contrôle l’action à partir d’une troncature finie. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-355/README.md`](../../../fiches/openai-math-355/README.md)
