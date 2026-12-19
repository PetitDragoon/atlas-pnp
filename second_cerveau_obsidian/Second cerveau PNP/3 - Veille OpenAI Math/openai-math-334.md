---
aliases:
  - "Famille 334 · Une surface indiscernable du plan à l’origine, impossible à réaliser dans l’espace"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-334/README.md"
---

# Famille 334 · Une surface indiscernable du plan à l’origine, impossible à réaliser dans l’espace

Statut — Appui méthodologique au témoin du cycle 32, déjà établi par les agents  
Relevé — 2026-11-28  
Mots-clés — immersion isométrique, jet de Taylor, équation de Darboux, observations par paires, lampes  
Concepts — restriction, decision, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 47)

## Questions et réponses

**Connaître toutes les dérivées des longueurs et des angles en un point suffit-il à décider si la surface se réalise dans l’espace autour de ce point ?** Le plan et la métrique construite donnent les mêmes données à tous les ordres à l’origine. Le plan se réalise dans l’espace à trois dimensions, alors qu’aucun voisinage de l’origine de la seconde surface n’y admet d’immersion isométrique lisse.

**Deux métriques ayant le même jet à tout ordre en un point peuvent-elles différer sur leur immersibilité locale ?** Le manuscrit construit une métrique lisse qui coïncide à tout ordre avec la métrique plane à l’origine et qui n’admet d’immersion isométrique lisse dans ℝ³ sur aucun voisinage de ce point.

**Pourquoi accroître le temps de calcul sur les comptes par paires ne résout-il pas le témoin du cercle ?** Les deux instances ont exactement les mêmes comptes de violations simples et doubles alors que seule l’une admet un mot survivant. Ces données identiques ne peuvent déterminer deux verdicts différents.

## En mots simples

Deux surfaces donnent au point choisi les mêmes mesures de longueur et d’angle, jusque dans toutes leurs dérivées. L’une est le plan. Sur l’autre, de petites régions où une hauteur possible devrait satisfaire des conditions incompatibles s’accumulent vers le point choisi. Chaque voisinage rencontre cette obstruction. Les observations faites au point seul ne permettent donc pas de décider si l’on peut y dessiner la surface en conservant ses longueurs.

## Ce que montre le manuscrit

Une métrique prescrit les longueurs et les angles sur une surface. Peut-on respecter ces mesures en dessinant dans l’espace un tout petit morceau de la surface autour de l’origine ? Le manuscrit unique M1 construit une métrique riemannienne définie positive, indéfiniment dérivable sur le carré ouvert $(-1,1)^2$, pour laquelle **tout** voisinage ouvert de l’origine échoue. Il n’existe sur ce voisinage aucune immersion isométrique de classe $C^\infty$ dans $\mathbb R^3$. La courbure de l’exemple prend les deux signes. L’énoncé porte sur la régularité lisse et sur un objet continu, sans paramètre de taille d’entrée en bits [M1, p. 1, théorème A et p. 2, début]. [Manuscrit original figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Smooth-Metric-with-No-Local-Isometric-Immersion-into-Three-Space-September-24-2026/paper.pdf)

La preuve oblige toute immersion supposée à produire une *hauteur*, sa projection sur une direction fixe, satisfaisant l’équation de Darboux [M1, p. 4, lemme 2.1]. Sur un carré modèle, une perturbation oscillante contrarie la régularité requise des deux côtés d’une bande étroite. Un argument de catégorie de Baire exclut, pour un ensemble résiduel de métriques du modèle, les hauteurs qui satisfont l’équation et les conditions d’admissibilité **sur le carré entier** [M1, p. 3, (2.5), p. 4, proposition 2.2, et p. 14, tableau 1]. L’assemblage est essentiel. Des carrés de plusieurs orientations approchent le bord de chaque disque de courbure négative, et ces disques approchent l’origine. Sur le bord d’un de ces disques, le lemme 5.2 fournit une direction qui rendrait la hauteur admissible sur l’un des carrés [M1, p. 15–17, §5.1 et lemme 5.2].

Dans les coordonnées construites, le **jet de Taylor** de la métrique à l’origine, c’est-à-dire la liste de ses coefficients et de toutes leurs dérivées en ce point, est exactement celui du plan. Pour chaque paire d’indices $i,j\in\{1,2\}$ et chaque multi-indice $\alpha$ d’entiers naturels, y compris l’ordre zéro, $\partial^\alpha(g_{ij}-\delta_{ij})(0)=0$, où $\delta_{ij}$ désigne la métrique euclidienne. Le plan admet l’immersion $(x,y)\mapsto(x,y,0)$. Deux métriques donnant les mêmes observations à **tous** les ordres ont donc des verdicts opposés [M1, p. 18, corollaire 5.3].

## Ce qui a débloqué

- **Familles** — construction, contradiction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Traduire une immersion supposée en une équation satisfaite par sa hauteur, puis construire des régions qui en empêchent la résolution.
- **Sphère d’accueil** — équations et dynamique
- **Outil** — Projeter une immersion supposée pour obtenir une hauteur soumise à une équation différentielle. — ancrage : « La preuve oblige toute immersion supposée à produire une *hauteur*, sa projection sur une direction fixe, satisfaisant l’équation de Darboux [M1, p. 4, lemme 2.1]. »
- **Hypothèse qui rend l’outil applicable** — Des carrés orientés s’accumulent près de disques qui approchent eux-mêmes l’origine. — ancrage : « Des carrés de plusieurs orientations approchent le bord de chaque disque de courbure négative, et ces disques approchent l’origine. »
- **Forme d’obstacle levé** — Toutes les dérivées au point peuvent coïncider malgré des réponses différentes sur ses voisinages. — ancrage : « Deux métriques donnant les mêmes observations à **tous** les ordres ont donc des verdicts opposés [M1, p. 18, corollaire 5.3]. »
- **Ce que l’outil ne donne pas** — Le témoin discret repris dans la fiche établit une insuffisance pour les seules observations simples et doubles.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que les agents ont établi

Dans le cycle 32, les observations sont les nombres de réglages éliminés par chacune de huit règles d’un cercle ordonné et par chacune de leurs 28 paires. J’ai repris les deux listes de clauses du banc et énuméré les 64 mots de six bits. Vingt respectent la contrainte du cercle. Les deux instances donnent les mêmes 36 comptes étiquetés. La somme des huit comptes simples vaut 29 et celle des 28 comptes doubles vaut 10. Seul le trio des règles 6, 7 et 8 peut contribuer ensuite. Son intersection compte un mot dans la première instance et zéro dans la seconde. Les nombres de solutions sont donc $20-29+10-1=0$ et $20-29+10-0=1$. Le mot qui survit dans la seconde est **001001**. [Banc et clauses témoins](../../../laboratoire/07_EXPERIMENTS/CYC-0032/essai.py) · [Rapport du cycle 32](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md)

## Ce qui se transfère

**Verdict.** Le corollaire 5.3 donne le même argument d’insuffisance d’une observation que le témoin du cycle 32. Si deux entrées ont le même résumé et des réponses opposées, tout décideur qui ne reçoit que ce résumé se trompe sur l’une des deux. En géométrie, le résumé est le jet en un point et la question porte sur une immersion en un voisinage. Sur le cercle, le résumé est le tableau des comptes jusqu’aux paires et la question est l’existence d’un mot survivant. Le transfert explique pourquoi davantage de temps de calcul sur ce tableau ne peut lever l’ambiguïté. Le choix du trio qui la lève repose sur le graphe des recouvrements du cycle 32. La construction géométrique ne fournit ni ce trio ni une borne de temps pour les algorithmes ayant accès aux clauses. [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Explication et graphe du cycle]]

**Contrôles.** Lecture du texte paginé et examen visuel des pages PDF 1 et 18. La contre-lecture a distingué l’absence de hauteur admissible sur un carré de l’absence d’immersion sur tout voisinage de l’origine, puis vérifié l’égalité des jets à tous les ordres. L’énumération locale reproduit uniquement la paire témoin. Aucune entrée correspondante trouvée dans l’index de formalisation fourni, aucune compilation Lean exécutée. Ces contrôles de lecteur unique n’incluent pas d’audit indépendant des estimations différentielles.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Smooth-Metric-with-No-Local-Isometric-Immersion-into-Three-Space-September-24-2026/paper.pdf) et les passages où le manuscrit emploie chaque travail.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Marcus A. Khuri, *Counterexamples to the local solvability of Monge–Ampère equations in the plane* | 2007 | [M1, réf. 5, p. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Smooth-Metric-with-No-Local-Isometric-Immersion-into-Three-Space-September-24-2026/paper.pdf#page=2) · Précédent du test intégral à haute fréquence utilisé pour contrarier la régularité des hauteurs. | à verser |
| Marcus A. Khuri, *On the local solvability of Darboux’s equation* | 2009 | [M1, réf. 6, p. 2, 4, 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Smooth-Metric-with-No-Local-Isometric-Immersion-into-Three-Space-September-24-2026/paper.pdf#page=2) · Fournit les coordonnées de flot dépendant de la solution et la construction d’une métrique à petite courbure prescrite. | à verser |
| Nikolai Nadirashvili et Yu Yuan, [*Counterexamples for local isometric embedding*](<https://arxiv.org/abs/math/0208127>) | 2002 | [M1, réf. 11, p. 17](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Smooth-Metric-with-No-Local-Isometric-Immersion-into-Three-Space-September-24-2026/paper.pdf#page=17) · Fournit l’observation sur le bord d’un disque de courbure négative reprise au lemme 5.2. L’argument local du bord est redémontré. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-334/README.md`](../../../fiches/openai-math-334/README.md)
