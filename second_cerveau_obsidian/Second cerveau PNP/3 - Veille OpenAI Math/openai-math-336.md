---
aliases:
  - "Famille 336 · Courbure scalaire, largeur d’Urysohn et dimension macroscopique"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-336/README.md"
---

# Famille 336 · Courbure scalaire, largeur d’Urysohn et dimension macroscopique

Statut — Appui local au contrôle de la structure d’arbre dans CYC-0047.  
Relevé — 2026-11-28  
Mots-clés — courbure scalaire spectrale, largeur d’Urysohn, fibre, arête-pont, arbre de clauses  
Concepts — borne, uniforme, coupure, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 47)

## Questions et réponses

**Peut-on représenter un espace courbe en dimension plus petite sans que des points envoyés sur une même valeur se trouvent arbitrairement loin les uns des autres ?** En dimension au moins quatre, la famille construit une application continue qui abaisse la dimension de deux sous la borne de courbure indiquée. Elle borne le diamètre de chaque fibre entière dans la métrique initiale, même si cette fibre a plusieurs composantes.

**Quelle largeur d’Urysohn garantit une courbure scalaire au moins un en dimension n ≥ 4 ?** Pour une variété riemannienne complète connexe sans bord, il existe une application vers un complexe de dimension au plus n−2 dont chaque fibre entière a un diamètre borné en fonction de n.

**Comment vérifier que le graphe d’incidence privée est une forêt avant d’en enlever les feuilles ?** On supprime successivement chaque arête pour vérifier si ses extrémités restent reliées. Si elles sont toujours séparées par cette suppression, chaque arête est un pont et le graphe est une forêt.

## En mots simples

Pour simplifier un espace, on peut envoyer ses points sur un objet de dimension plus petite. Le risque est de confondre deux points très éloignés, même quand chaque morceau de la fibre paraît petit. La preuve utilise une condition intégrale sur la courbure pour découper l’espace. La représentation ainsi construite borne la distance entre deux points de même image, mesurée dans la géométrie de départ.

## Ce que démontrent les manuscrits

Une sphère ronde multipliée par une droite donne un espace de diamètre infini. Pourtant, si on le projette sur la droite, tous les points envoyés sur une même valeur restent dans une seule sphère. La largeur d’Urysohn généralise cette observation. On cherche une application continue vers un complexe de dimension prescrite qui borne le diamètre de **chaque fibre entière**, distances entre ses différentes composantes comprises. Les données sont une variété et sa métrique. La dimension géométrique $n$ ne représente aucune longueur de fichier. [M2, p. 1, introduction et théorème 1.1]

- **M3, le résultat géométrique de départ.** Pour chaque entier $n\ge4$, il existe une constante finie $C_n$ valable pour toute variété riemannienne lisse, connexe, complète et sans bord de dimension $n$ dont la courbure scalaire vaut au moins 1 en chaque point. Il existe alors une application continue vers un complexe simplicial de dimension au plus $n-2$ dont chaque fibre a un diamètre au plus $C_n$ dans la métrique initiale. Pour une variété **fermée** connexe de dimension $n\ge2$ à courbure scalaire strictement positive, le revêtement universel, muni de la métrique relevée, a une dimension macroscopique continue au plus $n-2$. [M3, p. 3, théorème 1.1 et p. 4, corollaire 1.3] [PDF M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positive-scalar-curvature-and-uniform-codimension-two-width-September-23-2026/paper.pdf)
- **M1, l’extension spectrale.** Pour les mêmes variétés de dimension $n\ge4$, la conclusion uniforme subsiste si, pour toute fonction réelle lisse $\phi$ à support compact, l’intégrale de $4|\nabla_g\phi|_g^2+\mathrm{Scal}_g\phi^2$ est au moins $\lambda$ fois celle de $\phi^2$, les deux intégrales utilisant le volume de $g$, avec $\lambda>0$. Le diamètre est alors au plus $C_n/\sqrt{\lambda}$. La constante dépend seulement de $n$. Cette hypothèse permet des régions de courbure scalaire négative. Les auteurs construisent une métrique étirée et les données pondérées exigées par le théorème de partition qu’ils empruntent à M3. Le diamètre final se mesure toujours dans $g$. [M1, p. 2, théorème 1.1 et p. 4–5, théorème 2.1] [PDF M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Spectral-scalar-curvature-and-uniform-Urysohn-width-October-5-2026/main.pdf)
- **M2, la dimension trois.** Sous la même hypothèse intégrale et les mêmes conditions de connexité, complétude, régularité et absence de bord, toute variété de dimension trois admet une application continue vers un graphe, avec un diamètre d’au plus $500/\sqrt{\lambda}$ pour chaque fibre. La preuve ne demande ni compacité ni orientabilité. Le graphe cible peut avoir des cycles. Un arbre différent intervient dans la preuve pour identifier une interface que doit franchir tout chemin vers une composante éloignée. [M2, p. 1, théorème 1.1 et p. 16–17, lemme 5.1 et proposition 5.2] [PDF M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Spectral-scalar-curvature-and-Urysohn-width-in-dimension-three-October-5-2026/spectral-urysohn-three-manifolds.pdf)

## Ce qui a débloqué

- **Familles** — spectral, décomposition
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Convertir une inégalité spectrale en données pondérées de partition tout en gardant la métrique initiale pour mesurer les fibres.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Construire une métrique étirée et les poids que demande la partition de M3. — ancrage : « Les auteurs construisent une métrique étirée et les données pondérées exigées par le théorème de partition qu’ils empruntent à M3. »
- **Hypothèse qui rend l’outil applicable** — La forme quadratique intégrant gradient et courbure a une borne inférieure strictement positive. — ancrage : « Pour les mêmes variétés de dimension $n\ge4$, la conclusion uniforme subsiste si, pour toute fonction réelle lisse $\phi$ à support compact, l’intégrale de $4|\nabla_g\phi|_g^2+\mathrm{Scal}_g\phi^2$ est au moins $\lambda$ fois celle de $\phi^2$, les deux intégrales utilisant le volume de $g$, avec $\lambda>0$. »
- **Forme d’obstacle levé** — Le contrôle porte sur l’ensemble de la fibre, même si deux points appartiennent à des composantes distinctes. — ancrage : « On cherche une application continue vers un complexe de dimension prescrite qui borne le diamètre de **chaque fibre entière**, distances entre ses différentes composantes comprises. »
- **Ce que l’outil ne donne pas** — Le critère des arêtes-ponts vérifie la structure de forêt dans le transfert au laboratoire.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Une étape réutilisable dans CYC-0047

**Fait du manuscrit.** Le lemme 5.1 de M2 considère une famille finie d’hypersurfaces compactes, connexes, disjointes et à deux côtés, proprement plongées et rencontrant le bord transversalement le cas échéant. Chacune sépare la variété connexe considérée. Les régions complémentaires forment les sommets d’un graphe et chaque hypersurface définit une arête. Un détour entre ses extrémités donnerait un chemin évitant l’hypersurface. Ainsi chaque arête est un pont, c’est-à-dire que sa suppression déconnecte ses extrémités. Un graphe fini connexe dont chaque arête est un pont est un arbre. [M2, p. 16, lemme 5.1]

**Fait du laboratoire.** Le projecteur de CYC-0047 doit reconnaître une forêt avant d’en éliminer les feuilles. Dans le graphe d’incidence privée, les sommets sont les occurrences de clauses. Chaque variable privée apparaît dans deux clauses distinctes avec des signes opposés et donne une arête entre elles. Sur un arbre de $v$ clauses, les $v-1$ variables privées peuvent satisfaire chacune une seule de leurs extrémités. Si une clause est déjà satisfaite par un port public, orienter les arêtes depuis elle permet de satisfaire les autres. [Mandat](../../../laboratoire/01_PROBLEM/cycle-0047/spec.md) · [Bilan du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0047.md)

**Inférence et contrôle sur les données.** La dernière étape du lemme donne un certificat de la condition de forêt. Dans chaque composante privée, on retire tour à tour chaque arête et on recherche un chemin entre ses extrémités. Sur le DIMACS original, avec les ports 1 à 10, j’ai vérifié les deux occurrences opposées de chacun des 558 noms privés. Le parcours trouve neuf composantes de 63 clauses. Chacune des 558 suppressions déconnecte ses deux extrémités. Par exemple, enlever l’arête du nom 11 sépare sa composante en groupes de 32 et 31 clauses. Le compte concorde avec $9(63-1)=558$. [DIMACS contrôlé](../../../laboratoire/07_EXPERIMENTS/CYC-0047/arbres-r9-h5.cnf) · [Convention des ports](../../../laboratoire/07_EXPERIMENTS/CYC-0047/experience.md)

**Verdict.** Le critère des ponts de M2 explique et contrôle une condition d’application du projecteur de CYC-0047. Le test par suppressions répétées n’apporte aucun gain de coût établi. La sémantique des signes opposés et la preuve de la projection restent celles du laboratoire. Les bornes de diamètre de la famille ne donnent ni un nombre de réglages de frontière ni un coût de décision de SAT.

## Portée de la vérification

Lecture ciblée des énoncés et de leur articulation dans les trois textes paginés, avec contre-lecture des hypothèses et des inégalités sur les images des pages PDF M1 p. 2, M2 p. 1 et 16, M3 p. 3. Le corollaire sur les revêtements a été vérifié dans le texte de M3 p. 4. Le parcours du graphe teste la propriété des ponts sur le fichier indiqué. Les preuves analytiques complètes et la décision sur tous les mots n’ont pas été reproduites. L’index de formalisation fourni ne comporte aucune entrée aux titres de ces manuscrits. Il s’agit d’une lecture à un seul intervenant, sans audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Spectral-scalar-curvature-and-uniform-Urysohn-width-October-5-2026/main.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Spectral-scalar-curvature-and-Urysohn-width-in-dimension-three-October-5-2026/spectral-urysohn-three-manifolds.pdf), [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positive-scalar-curvature-and-uniform-codimension-two-width-September-23-2026/paper.pdf) et les passages où leurs preuves emploient chaque travail. Le [tableau complet des 34 travaux](../../../laboratoire/02_LITERATURE/courbure-scalaire-et-largeur-travaux-anterieurs.md) donne les autres emplois.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, [*Positive scalar curvature and uniform codimension-two width*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positive-scalar-curvature-and-uniform-codimension-two-width-September-23-2026/paper.pdf>) | 2026 | [M1, réf. 14, p. 4–5, 26](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Spectral-scalar-curvature-and-uniform-Urysohn-width-October-5-2026/main.pdf#page=4) · M3 donne le théorème de partition pondérée et la construction localisée des déformations réutilisées par M1. | [Fiche de famille, M3](#ce-que-démontrent-les-manuscrits) |
| O. Chodosh et C. Li, [*Generalized soap bubbles and the topology of manifolds with positive scalar curvature*](<https://arxiv.org/abs/2008.11888v4>) | 2024 | [M2, réf. 1, p. 6, 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Spectral-scalar-curvature-and-Urysohn-width-in-dimension-three-October-5-2026/spectral-urysohn-three-manifolds.pdf#page=6) · Fournit la découpe pondérée et l’inégalité de stabilité utilisée pour borner le diamètre des surfaces. [M3, réf. 9, p. 65](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positive-scalar-curvature-and-uniform-codimension-two-width-September-23-2026/paper.pdf#page=65) · Donne les variations première et seconde du périmètre pondéré. | à verser |
| M. Gromov, [*Four lectures on scalar curvature*](<https://arxiv.org/abs/1908.10612v6>) | 2023 | [M2, réf. 5, p. 17](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Spectral-scalar-curvature-and-Urysohn-width-in-dimension-three-October-5-2026/spectral-urysohn-three-manifolds.pdf#page=17) · Donne le recollement de largeurs bornées que M2 adapte à des colliers en contrôlant les fibres entières. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-336/README.md`](../../../fiches/openai-math-336/README.md)
