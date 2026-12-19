---
aliases:
  - "Famille 151 · Une dynamique d’entropie nulle qui double une classe d’homologie"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-151/README.md"
---

# Famille 151 · Une dynamique d’entropie nulle qui double une classe d’homologie

Statut — Appui ciblé à la preuve d’arrêt de la propagation du cycle 20.  
Relevé — 2026-11-28  
Mots-clés — conjecture de Shub, entropie topologique, homologie, hauteur d’une chaîne, propagation des orientations  
Concepts — borne, asymptotique, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 29)

## Questions et réponses

**Le doublement d’une classe de surfaces à chaque étape oblige-t-il le nombre de trajectoires distinguables à croître exponentiellement ?** Le manuscrit construit une application non inversible à dérivée continue qui double une classe de deuxième homologie. Toute orbite approche l’un de deux ensembles invariants d’entropie nulle, et l’entropie de l’application est elle aussi nulle.

**Comment borner la longueur d’une chaîne de mots de longueur N sur H niveaux ordonnés ?** Dans une chaîne pour l’ordre coordonnée par coordonnée, deux mots distincts augmentent strictement la somme des étiquettes. Elle prend au plus 1+N(H−1) valeurs.

**Quelle quantité borne les étapes productives de propagation des orientations de la glace ?** Les déductions compatibles fixent de nouvelles liaisons et conservent les précédentes. Le nombre de liaisons encore indéterminées décroît donc strictement à chaque étape productive.

## En mots simples

Une dynamique peut doubler une classe de surfaces à chaque étape. On pourrait alors s’attendre à distinguer de plus en plus vite des trajectoires différentes. Dans l’exemple construit, chaque trajectoire finit par s’approcher de comportements simples. Le doublement subsiste pourtant quand on déforme continûment l’application pour calculer son effet sur les surfaces.

## Ce qui a débloqué

- **Familles** — construction, invariants
- **Sphère de départ** — équations et dynamique
- **Transformation** — Faire tendre les orbites vers deux ensembles d’entropie nulle et calculer séparément l’action projetée sur la sphère par déformation continue.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Une déformation qui efface les signaux conserve l’action projetée sur les classes de surfaces. — ancrage : « Cette déformation conserve l’action projetée en homologie, d’où la valeur propre. »
- **Hypothèse qui rend l’outil applicable** — Les signaux prévus pour les longs délais sont assez petits pour assurer la convergence uniforme de la série et de ses premières dérivées. — ancrage : « Les signaux préparés pour des délais arbitrairement longs sont assez petits pour que la série et ses premières dérivées convergent uniformément. »
- **Forme d’obstacle levé** — Il fallait réaliser le doublement tout en gardant une entropie nulle. — ancrage : « Son entropie est nulle, alors que son action sur la deuxième homologie réelle possède la valeur propre 2. »
- **Ce que l’outil ne donne pas** — L’approche des deux ensembles invariants est garantie orbite par orbite.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le contre-exemple du manuscrit

Quand on observe une dynamique pendant un nombre croissant de pas, l’entropie topologique mesure à quel rythme exponentiel augmente le nombre de trajectoires que l’on peut distinguer à une précision donnée, puis arbitrairement fine. La conjecture de Shub demande si la croissance de l’action sur l’homologie, qui enregistre l’effet de l’application sur les cycles géométriques, impose un minimum à cette entropie. [M1, p. 1, équation (1)]

M1, unique manuscrit de la famille, construit un entier $q\geq 1$ et une application non inversible $f$ de classe $C^1$ de la variété compacte sans bord $M=(\mathbb R/100\mathbb Z)\times(S^2)^{q+1}$ dans elle-même. Son entropie est nulle, alors que son action sur la deuxième homologie réelle possède la valeur propre 2. Pour le rayon spectral $\rho(f_*)$ sur l’ensemble des degrés, cela donne $h_{\rm top}(f)=0<\log 2\leq\log\rho(f_*)$. Le degré 2 est intermédiaire puisque $\dim M=2q+3\geq5$. Le théorème réfute la conjecture pour les applications générales de classe $C^1$. Le nombre de pas d’observation tend vers l’infini pour cette application fixée. [M1, p. 2, théorème 1.1] [Manuscrit du 25 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-C1-Counterexample-to-the-Entropy-Conjecture-September-25-2026/article.pdf)

Une horloge commande des registres qui ajoutent à la coordonnée principale $z$ des signaux alignés avec son carré. Les signaux préparés pour des délais arbitrairement longs sont assez petits pour que la série et ses premières dérivées convergent uniformément. Chaque orbite approche alors l’un de deux ensembles invariants. Dans le premier, l’horloge est fixe, $z=0$ et la dynamique radiale des registres a une entropie nulle. Dans le second, $z=\infty$, les registres sont nuls et l’horloge est périodique. L’attraction de chaque orbite suffit à conclure, même sans délai uniforme d’entrée dans un voisinage. Par ailleurs, quand on efface progressivement les signaux dans la coordonnée projetée sur la sphère, on retrouve $z\mapsto z^2$, de degré 2. Cette déformation conserve l’action projetée en homologie, d’où la valeur propre. [M1, p. 5, proposition 2.1, p. 7, proposition 3.1, p. 11, lemme 4.1, p. 13–14, proposition 4.3, p. 14–15, proposition 5.1]

## Le mécanisme qui passe au réseau de glace

**Dans le manuscrit.** Pour un registre dont le rayon évolue par une fonction croissante au sens large sur le disque atteint après le premier pas, les auteurs découpent les rayons en $H$ intervalles ordonnés. Ils notent les intervalles visités pendant $N$ pas. En faisant croître le **rayon initial**, on obtient des mots de longueur $N$ qui forment une chaîne pour l’ordre coordonnée par coordonnée. Entre deux mots distincts de cette chaîne, la somme des étiquettes augmente d’au moins un. Comme elle va de $N$ à $NH$ au plus, il y a au plus $1+N(H-1)$ mots. L’ordre utilisé compare des rayons initiaux différents. [M1, p. 13, preuve du lemme 4.2, équation (29)]

**Dans le laboratoire.** Le cycle 20 propage la règle des deux entrées et deux sorties par site. Dès que deux entrées sont connues, il oriente les liaisons libres de ce site vers l’extérieur. Deux sorties connues imposent la règle réciproque. La file traite les liaisons en attente, conserve les orientations déjà enregistrées et signale tout conflit. [Énoncé de CYC-0020](../../../laboratoire/01_PROBLEM/cycle-0020/spec.md) · [Propagation par file](../../../experiences/propagation_glace.py)

**Transfert.** Sur une exécution donnée, associons à chacune des $E$ liaisons le bit « déjà orientée ». La suite de ces vecteurs forme une chaîne, cette fois par ordre de traitement. Sa somme compte les liaisons fixées. La même preuve de hauteur, avec deux étiquettes par liaison, donne **au plus $E$ inscriptions distinctes** à partir du dictionnaire vide. Une liaison remise en file et déjà orientée est comparée à sa valeur, puis écartée ou signalée en conflit. Seule une première inscription peut déclencher de nouveaux ajouts, en parcourant un nombre fini de liaisons aux deux extrémités. Le nombre d’inscriptions et celui des éléments mis en file sont donc finis. Le critère d’arrêt est le conflit ou la file vide. Cette borne en $E$ porte sur les inscriptions distinctes, les doublons pouvant demander des retraits de file supplémentaires.

**Test et limite.** Sur les 16 sites et 32 liaisons de période 2, j’ai exécuté la fermeture avec les deux entrées `0=0, 1=0` du site 0. Elle enregistre aussi les deux sorties `2=1, 3=1` et s’arrête avec quatre liaisons connues. J’ai ensuite rejoué le témoin du cycle. Partant de `0=0, 4=1, 8=1, 12=0`, les deux ajouts possibles `16=0` et `16=1` donnent chacun un point fixe à cinq orientations. Le dénombrement exhaustif rend respectivement **16 et 0 prolongements**. Le nombre de liaisons connues suffit à suivre le progrès de la file. Décider l’existence d’une orientation globale exige une information supplémentaire, que le flot fournit dans ce témoin. [Témoin et dénombrement](../../../experiences/temoin_glace_periode_deux.py) · [[2 - Constatations du laboratoire/2026-11-28-glace-apres-propagation|Bilan du cycle 20]]

**Verdict.** L’argument de chaîne de la preuve du lemme 4.2 justifie une borne sur les progrès de la propagation du cycle 20. Le contre-exemple à la conjecture de Shub n’apporte ici ni décision supplémentaire ni résultat sur P contre NP.

**Contrôles.** Lecture du texte paginé des 15 pages, puis contrôle sur les images PDF des pages 2, 13 et 14 à 200 ppp, notamment du quantificateur sur $q$, des deux sens d’inégalité et de la variable qui ordonne les itinéraires. Les essais ci-dessus ont été exécutés avec les fonctions du laboratoire. L’index Lean fourni ne contient aucune entrée identifiée pour ce titre. Aucune compilation locale n’a été effectuée. La contre-lecture et les calculs relèvent du même lecteur, sans audit indépendant de cette fiche.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui citent ces travaux. [M1, p. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-C1-Counterexample-to-the-Entropy-Conjecture-September-25-2026/article.pdf#page=15).

Le calcul en homologie fait appel à la première référence. Pour l’entropie, M1 donne à la fois un argument direct et une seconde justification par le principe variationnel.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Allen Hatcher, *Algebraic Topology* | 2002 | M1 [2], p. 14–15. L’invariance par homotopie, la fonctorialité et le calcul du degré local font passer du carré sur la sphère à la valeur propre deux. | à verser |
| Michal Misiurewicz, *A short proof of the variational principle for a $\mathbb{Z}_+^N$ action on a compact space* | 1976 | M1 [6], p. 11. Le principe variationnel donne une seconde preuve de la localisation de l’entropie sur l’ensemble attirant. Le lemme 4.1 donne aussi une preuve directe. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-151/README.md`](../../../fiches/openai-math-151/README.md)
