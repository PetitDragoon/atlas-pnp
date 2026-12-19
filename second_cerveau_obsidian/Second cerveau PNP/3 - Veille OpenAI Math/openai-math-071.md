---
aliases:
  - "Famille 071 · Arrondir les trous d’un domaine et borner un reste de collisions"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-071/README.md"
---

# Famille 071 · Arrondir les trous d’un domaine et borner un reste de collisions

Statut — Appui méthodologique limité au contrôle des collisions de CYC-0017.  
Relevé — 2026-11-28  
Mots-clés — domaine circulaire, rigidité conforme, lois de chemins, collision de profils cubiques  
Concepts — borne, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 22)

## Questions et réponses

**Comment empêcher qu’un trou arrondi dans chaque approximation ait à la limite une partie qui déborde du disque suivi ?** Les auteurs marquent une famille dénombrable de composantes. Les tests de petite énergie réduisent les autres à des points, et les tests de période un empêchent le débordement sur les composantes marquées.

**Comment borner la collision des profils cubiques à partir d’un histogramme partiel ?** Si a est la somme des carrés des masses connues et r la masse répartie sur q mots inconnus, la collision est comprise entre a+r²/q et a+r². Les deux bornes se rejoignent pour q=1.

**Pourquoi les minorants d’effectifs à 52 entrées ne suffisent-ils pas à ce critère d’arrêt ?** Le calcul prend des probabilités exactes rapportées à la population entière. Des minorants d’effectifs absolus par profil laissent inconnue la masse résiduelle r.

## En mots simples

On approche un domaine troué par des domaines où les trous ont été arrondis. Quand on passe à la limite, le disque que l’on suivait pourrait ne remplir qu’une partie du trou. On marque certains trous et on montre que tous les autres se réduisent à des points. Sur chaque trou marqué, une mesure de la variation autour du trou exclut tout débordement.

## Ce qui a débloqué

- **Familles** — compacité et limite, invariants
- **Sphère de départ** — analyse
- **Transformation** — M2 contrôle les composantes du complément avant de passer à la limite des domaines finiment connexes. M1 reprend les tests ainsi conservés pour prouver la rigidité sous l’hypothèse d’effaçabilité.
- **Sphère d’accueil** — analyse
- **Outil** — Employer des fonctions de petite énergie et des tests de période un, selon que la composante est marquée ou non. — ancrage : « Des fonctions de petite énergie forcent les composantes non marquées à se réduire à des points. Sur chaque composante marquée, des tests de période un excluent tout dépassement du disque suivi, lequel peut lui-même se réduire à un point. »
- **Hypothèse qui rend l’outil applicable** — Le domaine à uniformiser est un ouvert connexe non vide de la sphère, sans restriction de dénombrabilité sur son complément. — ancrage : « Pour tout ouvert connexe non vide de la sphère de Riemann, il existe une bijection conforme vers un domaine dont chaque composante du complément est un point ou un disque rond fermé. »
- **Forme d’obstacle levé** — Empêcher que l’approximation perde une partie d’une composante du complément à la limite. — ancrage : « Un disque suivi au cours des approximations pourrait ne couvrir qu’une partie de la composante limite. »
- **Ce que l’outil ne donne pas** — Le critère de collision tiré du lemme 6.2 exige des masses rapportées à la population entière.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontrent les deux manuscrits

**M2 établit l’existence.** Pour tout ouvert connexe non vide de la sphère de Riemann, il existe une bijection conforme vers un domaine dont chaque composante du complément est un point ou un disque rond fermé. La transformation préserve localement les angles. Le domaine de départ peut avoir une infinité non dénombrable de composantes complémentaires. La difficulté apparaît au passage à la limite des approximations finies. Un disque suivi au cours des approximations pourrait ne couvrir qu’une partie de la composante limite. Les auteurs choisissent un ensemble dénombrable de composantes à marquer. Des fonctions de petite énergie forcent les composantes non marquées à se réduire à des points. Sur chaque composante marquée, des tests de période un excluent tout dépassement du disque suivi, lequel peut lui-même se réduire à un point. L’entrée du théorème est un ouvert quelconque, sans codage fini ni borne de temps. [M2, p. 3, théorème 1.1 et figure 1, p. 4–5, stratégie de preuve ; PDF](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/paper.pdf)

**M1 établit une rigidité sous hypothèse.** Soient deux domaines circulaires et une bijection conforme du premier sur le second. Si la frontière du premier est conformément effaçable, la bijection coïncide sur tout son domaine avec une transformation de Möbius. Dire qu’une frontière est effaçable signifie que tout homéomorphisme de la sphère préservant l’orientation et conforme hors de cette frontière est déjà de Möbius. Dans le théorème, la bijection initiale est donnée sur le domaine seul. Le nombre de composantes complémentaires est quelconque. M1 emprunte à M2 un résultat plus précis que l’existence d’un modèle circulaire. Le corollaire 7.6 de M2 conserve exactement sur des noyaux croissants une famille finie de fonctions tests, continues sur la sphère quotient, lisses et d’énergie finie sur le domaine, dont chaque paire a une image d’aire nulle sur le complément réduit à ses composantes. Ce contrôle alimente la proposition 3.2 de M1. [M1, p. 1, théorème 1.1 et p. 6, proposition 3.2 ; PDF](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Removable-Boundaries-and-Rigidity-of-Circle-Domains-September-23-2026/paper.pdf) · [M2, p. 60–61, corollaire 7.6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/paper.pdf#page=60)

## Une opération commune avec le cycle 17

**Fait du manuscrit.** Au cours de la preuve du lemme 6.2, deux chemins sont tirés indépendamment. Les auteurs écartent un ensemble fini de points déjà traités. Sur les autres points du support considéré, ils majorent la probabilité d’une rencontre résiduelle par la somme des produits « probabilité de visite du premier chemin × nombre moyen de visites du second ». Cauchy–Schwarz contrôle le reste grâce aux hypothèses de sommabilité quadratique. Cette étape concerne les contacts résiduels du second chemin. Le lemme entier exige aussi des conditions sur les portions de chemins qui suivent des lignes de niveau. [M2, p. 42, lemme 6.2, premier cas de la preuve](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/paper.pdf#page=42)

**Fait du laboratoire.** CYC-0017 tire indépendamment et avec remise deux fonctions, uniformément parmi les fonctions distinctes de $n$ entrées calculables avec au plus $m$ portes binaires. Chaque fonction livre un seul mot de $k=\lfloor(n-2)/2\rfloor$ coefficients cubiques. Si $p_y$ est la probabilité du mot $y$ et $K=2^k$, la probabilité de collision vaut exactement $\sum_y p_y^2$. Le cycle demande si $X=K\sum_y p_y^2-1\le 1/16$ à des longueurs arbitrairement grandes pour chaque couple de paramètres autorisé, au budget de portes prescrit. [Énoncé de CYC-0017](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md) · [Bilan et statut de C-169](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

**Inférence de transfert.** Le point visité devient le mot observé. Comme chaque tirage donne exactement un mot, les événements de collision sur des mots différents sont disjoints. On peut donc séparer exactement les mots déjà comptés et borner le reste. Supposons connues les probabilités exactes sur un ensemble $T$ de mots. Posons $a=\sum_{y\in T}p_y^2$, $r=1-\sum_{y\in T}p_y$ et $q=K-|T|>0$. Alors

$$
K(a+r^2/q)-1\ \le\ X\ \le\ K(a+r^2)-1.
$$

À gauche, Cauchy–Schwarz répartit la masse restante sur les $q$ mots. À droite, le carré de leur somme contient tous leurs carrés et des produits positifs ou nuls. Si la borne supérieure est au plus $1/16$, le comptage peut s’arrêter avec un succès à cette taille. Si la borne inférieure dépasse strictement $1/16$, il peut s’arrêter avec un échec à cette taille. Lorsque $q=0$, $X=Ka-1$ est déjà exact.

**Calcul sur une population entière.** À $n=m=4$, le cycle donne 8 360 fonctions de profil zéro sur 13 624. Il reste un seul mot, donc $q=1$ et les deux bornes coïncident. Le calcul rationnel donne $2((8360/13624)^2+(5264/13624)^2)-1=149769/2900209<1/16$. Ce contrôle retrouve la valeur du laboratoire avec un seul effectif de fibre et le total. Il ne mesure aucun gain de temps. À $n=52, m=104$, les minorants absolus du laboratoire par profil complet ne livrent pas les probabilités exactes nécessaires à ce test. Le lemme de fusion de M2 permet de choisir une loi convenable dans une famille stable par mélanges. La loi uniforme sur les fonctions distinctes est ici imposée. [Expérience à quatre entrées](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-experience.md) · [Bilan à 52 entrées](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md) · [M2, p. 37, lemme 5.4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/paper.pdf#page=37)

**Verdict.** La décomposition du lemme 6.2 de M2 fournit un critère d’arrêt sur un histogramme partiel de CYC-0017. L’obtenir à un coût avantageux aux tailles prescrites reste ouvert, comme C-169. La rigidité de M1 ne fournit pas d’effectif supplémentaire pour cette étape.

**Contrôles et portée.** Lecture ciblée des textes paginés des deux manuscrits, puis contre-lecture sur la portée de l’effaçabilité, la distinction entre visite et nombre de visites et le choix de la loi. Passages des PDF examinés en image à 200 dpi en M1 p. 1, 6 et 24, et M2 p. 3, 37, 42 et 60. Les renvois emploient la pagination PDF. Recalcul exact à partir des effectifs publiés par le laboratoire, sans refaire leur énumération. L’index Lean fourni ne répertorie aucun des deux titres. Aucune compilation locale. Un seul lecteur a effectué ces contrôles ciblés, sans audit indépendant des preuves intégrales.

## Travaux antérieurs employés

Liste établie d’après les notices bibliographiques de [M1, p. 24–25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Removable-Boundaries-and-Rigidity-of-Circle-Domains-September-23-2026/paper.pdf#page=24), [M2, p. 63–64](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/paper.pdf#page=63) et les passages qui les emploient. Les pages indiquées dans le tableau sont celles des PDF. Le [relevé complet des 21 travaux](../../../laboratoire/02_LITERATURE/domaines-circulaires-uniformisation-et-rigidite-travaux-anterieurs.md) précise les autres emprunts.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Paul Koebe, *Abhandlungen zur Theorie der konformen Abbildung. VI. Abbildung mehrfach zusammenhängender schlichter Bereiche auf Kreisbereiche. Uniformisierung hyperelliptischer Kurven. (Iterationsmethoden)* | 1920 | Fournit le cas finiment connexe de l’uniformisation en domaine circulaire. [M2, p. 17, réf. 12](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/paper.pdf#page=17) | à verser |
| R. L. Moore, *Concerning upper semi-continuous collections of continua* | 1925 | Identifie à une sphère le quotient par les composantes du complément. [M1, p. 3, réf. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Removable-Boundaries-and-Rigidity-of-Circle-Domains-September-23-2026/paper.pdf#page=3) Identifie le quotient monotone du complément à une sphère. [M2, p. 6, réf. 14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/paper.pdf#page=6) | à verser |
| Luigi Ambrosio, Simone Di Marino, Giuseppe Savaré, *On the duality between p-modulus and probability measures* | 2015 | Extrait une loi de chemins à barycentre de densité de carré intégrable. [M2, p. 33, réf. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/paper.pdf#page=33) | à verser |
| Oded Schramm, *Transboundary extremal length* | 1995 | Fournit le principe de pondération des composantes frontières dans les coûts de chemins. [M2, p. 21, réf. 19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Koebes-Circle-Domain-Conjecture-September-23-2026/paper.pdf#page=21) | à verser |
| OpenAI, *Koebe’s Circle-Domain Conjecture* | 2026 | Conserve exactement les tests prescrits lors de l’uniformisation finie. [M1, p. 6, réf. 14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Removable-Boundaries-and-Rigidity-of-Circle-Domains-September-23-2026/paper.pdf#page=6) | [[3 - Veille OpenAI Math/openai-math-071\|Famille 071]] |
| Jan Malý, David Swanson, William P. Ziemer, *The co-area formula for Sobolev mappings* | 2003 | Donne la formule de coaire dans la version pour représentants précis. [M1, p. 11, réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Removable-Boundaries-and-Rigidity-of-Circle-Domains-September-23-2026/paper.pdf#page=11) | à verser |

## Liaisons

- précise : [[1 - Fiches de fond/52-collisions-du-profil-cubique|Deux fonctions faciles ont-elles trop souvent le même profil cubique ?]] (borne par un histogramme partiel la fréquence de collision du profil de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-071/README.md`](../../../fiches/openai-math-071/README.md)
