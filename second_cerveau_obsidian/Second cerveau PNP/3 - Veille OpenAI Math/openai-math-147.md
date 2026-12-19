---
aliases:
  - "Famille 147 · Quand les trajectoires rasantes imposent une table elliptique"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-147/README.md"
---

# Famille 147 · Quand les trajectoires rasantes imposent une table elliptique

Statut — Prépublications mathématiques. Appui local au lemme d’équilibre de CYC-0036.  
Relevé — 2026-11-28  
Mots-clés — billard convexe, caustiques, conjecture de Birkhoff, récurrence, graphe d’implications  
Concepts — promesse, modele, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 29)

## Questions et réponses

**Peut-on retrouver la forme d’une table convexe si les trajectoires rasantes remplissent toute une bande le long de son bord ?** Le premier manuscrit part des courbes invariantes dans l’espace des rebonds et construit une bande de caustiques dans la table. Le second montre que cette bande impose une ellipse, cercle compris, sous les hypothèses de régularité et de courbure de la fiche.

**Qu’exige la rigidité du billard convexe à partir de caustiques proches du bord ?** Sous les hypothèses de régularité et de convexité du manuscrit, les caustiques doivent feuilleter continûment tout un voisinage du bord. Une suite de courbes laissant des lacunes ne vérifie pas cette hypothèse.

**Pourquoi un argument de retour peut-il certifier une implication réciproque sur l’anneau fini ?** Lorsque les successeurs forment une permutation, on revient exactement au point de départ après un nombre fini de pas. Le chaînage des implications sur le cycle force alors l’égalité attendue.

## En mots simples

On observe la position et la direction d’une bille après chaque rebond. Les trajectoires qui frôlent le bord s’ordonnent en familles continues. Il faut en déduire quelles courbes la bille frôle dans la table elle-même. Si ces courbes remplissent toute une bande sans laisser de vide, la forme du bord est imposée.

## Ce qui a débloqué

- **Familles** — transformation, géométrisation
- **Sphère de départ** — équations et dynamique
- **Transformation** — Passer de courbes invariantes dans l’espace des rebonds à des courbes tangentes aux trajets dans la table physique.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — La construction donne des caustiques analytiques à partir des trajectoires rasantes. — ancrage : « M1 en déduit que le bord est analytique et construit des caustiques strictement convexes qui varient analytiquement avec la position et le paramètre de feuille. »
- **Hypothèse qui rend l’outil applicable** — L’anneau invariant est entièrement feuilleté par des courbes fermées simples conservées par le rebond. — ancrage : « L’anneau doit être feuilleté continûment par des courbes fermées simples qui en font le tour, chacune conservée par l’application de rebond. »
- **Forme d’obstacle levé** — Il fallait produire une bande de courbes dans la table à partir de données portant sur les rebonds. — ancrage : « C’est ce passage de l’espace des rebonds à la table physique qui permet d’appliquer M2. »
- **Ce que l’outil ne donne pas** — La conclusion suppose que le feuilletage remplit un voisinage entier du bord.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que les deux manuscrits établissent

Une caustique est une courbe intérieure telle qu’une trajectoire qui la frôle tangentiellement lui reste tangente après le rebond suivant. Sur une table circulaire, les cercles concentriques en donnent des exemples. La question est de savoir quelles formes de table permettent de remplir toute une bande le long du bord par de telles courbes, aussi mince que soit la bande.

**M1 part des trajectoires.** La table est un domaine plan borné strictement convexe, à bord simple, régulier, de classe $C^\infty$ et de courbure strictement positive. L’état d’un rebond indique sa position le long du bord et son angle de départ $\delta$. Supposons qu’un anneau ouvert invariant contienne, en toute position, tous les angles $0<\delta<\eta$ pour un même $\eta>0$. L’anneau doit être feuilleté continûment par des courbes fermées simples qui en font le tour, chacune conservée par l’application de rebond. M1 en déduit que le bord est analytique et construit des caustiques strictement convexes qui varient analytiquement avec la position et le paramètre de feuille. Elles remplissent un voisinage du bord dans la table fermée. C’est ce passage de l’espace des rebonds à la table physique qui permet d’appliquer M2. [M1, p. 1, théorème 1.1 et p. 3, théorème 1.3.] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Continuous-Phase-Foliations-Create-Analytic-Caustic-Collars-September-24-2026/paper.pdf)

**M2 part des courbes dans la table.** Sous les mêmes conditions sur le domaine, supposons qu’un homéomorphisme de $S^1\times[0,1)$ sur un voisinage relatif du bord ait le bord pour feuille zéro et, pour chaque $0<b<1$, une caustique fermée, lisse et strictement convexe pour feuille $b$. Alors la table est l’intérieur d’une ellipse, cercle compris. La continuité entre les feuilles suffit. Une famille de caustiques qui s’accumulent au bord en laissant des intervalles vides sort de cette hypothèse. La donnée est un domaine et un feuilletage continus. Les théorèmes ne fixent aucune taille d’encodage fini. [M2, p. 4, définition 1.1 et théorème 1.2, conclusion p. 144–145.] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Rigidity-of-Smooth-Billiards-with-a-Continuous-Caustic-Collar-September-24-2026/paper.pdf)

## Pourquoi une implication possède un chemin de retour

**Dans les manuscrits.** Pour tout rationnel positif suffisamment petit $\ell/q$ écrit sous forme irréductible, il existe une seule feuille de cette rotation et tous ses points reviennent après $q$ rebonds. Pour exclure deux feuilles de même rotation rationnelle, M2 utilise la récurrence en aire finie. Dans l’anneau invariant qu’elles délimiteraient, presque tout point reviendrait arbitrairement près de son départ sous l’application de $q$ rebonds. Or sur ces feuilles un point non fixe pour cette application se déplace toujours dans le même sens vers un point fixe. La récurrence exclut ce mouvement presque partout, puis la continuité et l’ordre strict des feuilles donnent la contradiction. [M2, p. 8–9, lemme 2.2 et équation (2.3). M1, p. 7–8, proposition 2.2.]

**Dans le laboratoire.** CYC-0036 fixe la garde d’un anneau de clauses et construit le graphe des implications restantes. Il vérifie en chaque sommet l’égalité du nombre d’arcs entrants et sortants, en comptant les occurrences. Son lemme d’équilibre montre par un bilan sur une coupe que chaque implication possède un chemin de retour. Les littéraux ainsi reliés doivent prendre la même valeur. [Démonstration de CYC-0036, § 2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0036.md)

**Transfert.** L’argument de récurrence donne une seconde preuve de cette étape. À chaque sommet, apparions un à un les arcs entrants aux arcs sortants. L’arc apparié est le successeur de l’arc entrant. Chaque arc a désormais exactement un successeur et un prédécesseur. Cette permutation préserve la mesure qui compte les arcs. Sur un ensemble fini, chaque arc revient exactement à lui-même. Après l’arc $u\to v$, le reste de son cycle donne donc un chemin de $v$ à $u$. L’équilibre des degrés est la condition concrète qui autorise l’appariement.

**Contrôle sur le fichier de douze ports.** J’ai apparié les arcs dans l’ordre de lecture, parcouru la permutation et vérifié la fermeture de chaque cycle sur son arc initial. Garde fausse, les longueurs donnent $6\times2+2\times865=1\,742$ arcs. Garde vraie, elles donnent $582\times2=1\,164$ arcs. La résolution directe des huit triplets sur le bloc accepte respectivement 000, 011 puis 100, 101, 110, 111. Les longueurs observées dépendent de l’appariement choisi. [Fichier de 919 clauses](../../../laboratoire/07_EXPERIMENTS/CYC-0036/cycle-12-deux-egalites.cnf) · [Localisation et résolution des huit triplets](../../../laboratoire/07_EXPERIMENTS/CYC-0036/interface.py)

**Verdict.** La récurrence justifie le chemin de retour utilisé par CYC-0036 une fois les degrés vérifiés. Le cycle possédait déjà sa preuve et son algorithme. Aucun gain de temps ni résultat supplémentaire sur SAT général n’a été établi.

**Portée de la lecture.** Lecture ciblée des énoncés, de l’argument de récurrence et des conclusions dans les textes paginés. Contrôle visuel à 200 dpi des passages cités des pages PDF 1 et 3 de M1, 4, 8 et 9 de M2. La passe adverse a distingué récurrence presque partout, périodicité de la feuille rationnelle entière et retour exact dans la permutation finie. Les estimations analytiques de la preuve de rigidité n’ont pas été reproduites. L’index Lean fourni ne comporte aucune entrée aux titres de ces deux manuscrits. Contrôles réalisés par le lecteur de cette fiche, sans compilation Lean ni audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages qui citent ces travaux. [M1, p. 27](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Continuous-Phase-Foliations-Create-Analytic-Caustic-Collars-September-24-2026/paper.pdf#page=27) · [M2, p. 145–146](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Rigidity-of-Smooth-Billiards-with-a-Continuous-Caustic-Collar-September-24-2026/paper.pdf#page=145).

M1 utilise M2 pour passer du feuilletage des rebonds à l’ellipse. Les rôles indiqués distinguent les résultats appliqués dans ce passage et les antécédents des constructions reprises.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Misha Bialy et Andrey E. Mironov, *Angular billiard and algebraic Birkhoff conjecture* | 2017 | M1 [4], p. 4 et M2, p. 7. La fonction génératrice écrite à l’aide du support de la table donne les signes de torsion et la conservation de l’aire. | à verser |
| V. F. Lazutkin, *The existence of caustics for a billiard problem in a convex domain* | 1973 | M1 [11], p. 9 et M2, p. 7. La coordonnée normalisée près du bord sert de point de départ à l’étude de l’action. La famille à lacunes de ce travail ne suffit pas à la rigidité annoncée. | à verser |
| OpenAI, *Rigidity of Smooth Billiards with a Continuous Caustic Collar* | 2026 | M1 [14], p. 1–3, 9–11 et 26. Le compagnon donne les estimations de maillage et de Fourier ainsi que la division analytique à la p. 20. Son théorème de rigidité s’applique une fois la bande physique construite. | [[3 - Veille OpenAI Math/openai-math-147\|Famille 147]] |
| Lars Hörmander, *An Introduction to Complex Analysis in Several Variables* | 1990 | M2 [Hör90], p. 50. La division analytique identifie le quotient formel à un germe holomorphe. | à verser |
| Otto Forster, *Lectures on Riemann Surfaces* | 1981 | M2 [For81], p. 51. La formule de Riemann–Hurwitz borne la ramification d’une application rationnelle de degré fixé. | à verser |
| C. McMullen, *Advanced complex analysis* | 2017 | M2 [McM17], p. 74. La factorisation d’Hadamard donne le produit sur les zéros de la fonction entière paire. | à verser |
| Rick Durrett, *Probability: Theory and Examples* | 2019 | M2 [Dur19], p. 100. Le théorème ergodique ponctuel appliqué dans les deux sens sélectionne une trajectoire dont les accroissements ont les moyennes voulues. | à verser |
| John B. Garnett, *Bounded Analytic Functions* | 2007 | M2 [Gar07], p. 122–123 et 130. Limites non tangentielles, unicité au bord et contrôle de la dérivée holomorphe dans des bandes. | à verser |
| Daniel Revuz et Marc Yor, *Continuous Martingales and Brownian Motion* | 1999 | M2 [RY99], p. 124 et §10. Changement de temps conforme, arrêt et inégalités maximales pour les trajectoires browniennes. | à verser |
| David Pollard, *A User’s Guide to Measure Theoretic Probability* | 2002 | M2 [Pol02], p. 135. La représentation de Skorokhod convertit la convergence en loi des profils en convergence presque sûre sur un espace commun. | à verser |
| Shahla Marvizi et Richard B. Melrose, *Spectral invariants of convex planar regions* | 1982 | M1 [12], p. 9 et M2, p. 5 et 7. L’interpolation asymptotique de l’action près du bord précède le traitement des actions rasantes. M2 établit ses estimations pour une table arbitraire. | à verser |
| Rafael Ramírez-Ros, *Break-up of resonant invariant curves in billiards and dual billiards associated to perturbed circular tables* | 2006 | M1 [16], p. 2 et 9. Les obstructions de Fourier pour des caustiques de rotation rationnelle précèdent le test sur les équations du bord. | à verser |
| Artur Avila, Jacopo De Simoi et Vadim Kaloshin, *An integrable deformation of an ellipse of small eccentricity is an ellipse* | 2016 | M1 [2], p. 2 et 9 et M2, p. 5 et 7. Les contraintes de Fourier associées aux actions rationnelles ont un antécédent perturbatif près des ellipses. | à verser |
| Vadim Kaloshin et Alfonso Sorrentino, *On the local Birkhoff conjecture for convex billiards* | 2018 | M2 [9], p. 5 et 29. L’usage des singularités du prolongement complexe est un antécédent de méthode. M2 prouve lui-même son alternative sur la première singularité. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-147/README.md`](../../../fiches/openai-math-147/README.md)
