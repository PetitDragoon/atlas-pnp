---
aliases:
  - "Famille 320 · Deux variétés de même type d’homotopie et un certificat d’orientation"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-320/README.md"
---

# Famille 320 · Deux variétés de même type d’homotopie et un certificat d’orientation

Statut — Appui local au certificat de coupure de CYC-0026.  
Relevé — 2026-11-28  
Mots-clés — conjecture de Borel, dimension quatre, revêtement cyclique, affectation d’arêtes, orientation de la glace  
Concepts — modele, coupure, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 46)

## Questions et réponses

**Comment distinguer deux espaces fermés de dimension quatre si toutes les informations conservées par déformation les identifient ?** On compare les remplissages possibles de leurs revêtements. La différence entre le degré deux et les degrés impairs empêche de réaliser par un homéomorphisme la symétrie nécessaire pour identifier les deux recollements.

**Deux variétés fermées asphériques de dimension quatre de même type d’homotopie sont-elles nécessairement homéomorphes ?** Le manuscrit construit deux variétés connexes de ce type, de même groupe fondamental hyperbolique, qui ne sont pas homéomorphes.

**Pourquoi les arrivées disponibles sont-elles insuffisantes dans la région de huit sites ?** Il faut seize arrivées. Les neuf arêtes internes en fournissent neuf et les six arêtes de bord encore libres au plus six, soit quinze au total.

## En mots simples

On assemble des copies d’une même pièce de deux façons qui donnent des espaces équivalents à déformation près. Pour savoir si ces espaces sont aussi reliés par une correspondance continue et réversible, on examine comment le bord de la pièce peut être rempli. Un remplissage existe lorsqu’on prend deux feuillets. Avec un nombre impair de feuillets à partir de trois, il faudrait alterner deux choix tout autour d’une boucle impaire. Cette impossibilité permet de distinguer les deux assemblages.

## Ce qui a débloqué

- **Familles** — construction, réduction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Traduire un remplissage marqué d’un revêtement impair en une orientation de graphe soumise à des interdictions locales.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — L’alternance forcée des couleurs déficitaires exclut l’orientation nécessaire. — ancrage : « Il faut donc alterner les couleurs déficitaires, ce qui échoue à la fermeture d’un cycle impair. »
- **Hypothèse qui rend l’outil applicable** — Le graphe est un cycle impair avec cinq arêtes de chaque couleur entre voisins, et chaque sommet interdit de recevoir ensemble deux arêtes de chaque couleur. — ancrage : « Dans le cycle impair à $d\geq3$ sommets utilisé par les auteurs, chaque paire voisine porte cinq arêtes rouges et cinq bleues, soit $10d$ arêtes en tout. Chaque sommet s’interdit tous les quadruplets contenant deux arêtes de chaque couleur. »
- **Forme d’obstacle levé** — Distinguer topologiquement deux recollements que leur type d’homotopie ne départage pas. — ancrage : « Le manuscrit unique de la famille, daté du 4 octobre 2026, construit deux variétés topologiques fermées, connexes et asphériques de dimension quatre qui ont le même type d’homotopie et entre lesquelles il n’existe aucun homéomorphisme. »
- **Ce que l’outil ne donne pas** — Dans le transfert aux arêtes orientées, le décompte suppose que la région à tester est déjà donnée.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que construit le manuscrit

Une variété fermée est compacte et sans bord. Elle est asphérique si son revêtement universel est contractile. Deux espaces ont le même type d’homotopie si l’on peut passer de l’un à l’autre puis revenir par des applications dont les compositions se déforment continûment en l’identité. Un homéomorphisme exige une bijection continue d’inverse continu. Le manuscrit unique de la famille, daté du 4 octobre 2026, construit deux variétés topologiques fermées, connexes et asphériques de dimension quatre qui ont le même type d’homotopie et entre lesquelles il n’existe aucun homéomorphisme. Leur groupe fondamental commun est hyperbolique au sens de Gromov. Pour l’une de ces variétés, les auteurs construisent également une autoéquivalence d’homotopie dont la classe ne contient aucun homéomorphisme. Ce deuxième résultat a sa propre démonstration. Les deux énoncés sont existentiels et ne fixent aucune taille d’entrée algorithmique. [M1, p. 1, théorèmes 1.1 et 1.2] · [Manuscrit original](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonhomeomorphic-closed-aspherical-four-manifolds-with-the-same-homotopy-type-October-4-2026/paper.pdf)

Le moteur de la construction est une différence entre revêtements. Le bord marqué de la chambre admet un remplissage au degré deux. Pour tout degré impair $d\geq3$, un tel remplissage imposerait une orientation impossible sur un graphe. Après réflexion des chambres, cette obstruction interdit de réaliser une symétrie du revêtement double par un homéomorphisme. Deux recollements donnent ensuite des modèles du même type d’homotopie. Un homéomorphisme entre eux forcerait la conjugaison de deux sous-groupes de symétries que la preuve distingue. [M1, p. 2–4, théorème 2.1, p. 21, proposition 5.7, p. 32, preuve du théorème 1.1, p. 40 et 49, propositions 8.10 et 10.1]

## L’étape combinatoire

Sur un multigraphe fini sans boucle, attribuer une arête à une extrémité revient à y faire pointer une flèche. Pour chaque sommet $v$, une famille de lois précise quels ensembles non vides d’arêtes incidentes il lui est interdit de recevoir en entier. Le théorème 9.1 fournit une affectation respectant toutes ces lois sous des hypothèses algébriques précises. Sur un corps de caractéristique zéro, il faut des fonctions algébriques en séries par arête et des paramétrisations formelles par sommet. Les applications tangentes centrales sont injectives et leur application de différence est un isomorphisme. Le potentiel signé s’annule sur chaque paramétrisation, et chaque produit prescrit par une loi appartient à l’idéal des dérivées internes restreintes du potentiel. La preuve extrait l’affectation d’un terme non nul d’une contraction de tenseurs. [M1, p. 42, théorème 9.1, conditions (i)–(iii), p. 48–49, fin de la preuve]

Dans le cycle impair à $d\geq3$ sommets utilisé par les auteurs, chaque paire voisine porte cinq arêtes rouges et cinq bleues, soit $10d$ arêtes en tout. Chaque sommet s’interdit tous les quadruplets contenant deux arêtes de chaque couleur. Il doit donc recevoir au plus une arête dans au moins une couleur. Si deux voisins choisissaient la même couleur déficitaire, ils ne pourraient recevoir à eux deux que deux des cinq arêtes de cette couleur qui les relient. Il faut donc alterner les couleurs déficitaires, ce qui échoue à la fermeture d’un cycle impair. Par contraposition, les données formelles nécessaires au remplissage ne peuvent exister. [M1, p. 43, corollaire 9.2 et figure 3, p. 49, proposition 10.1]

## Ce que cette étape apporte à CYC-0026

**Fait du laboratoire.** Sur le réseau de glace périodique de degré quatre, chaque site doit recevoir exactement deux flèches. Pour toute période paire $n\geq4$, CYC-0026 exhibe huit flèches prescrites qui sortent d’une même région à huit sites. Les contrôles locaux et les tranches étudiées les acceptent, mais la région interdit tout prolongement. [Preuve de CYC-0026](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0026.md)

**Traduction.** Choisissons pour chaque arête son site d’arrivée. Au sommet $v$, interdire chacun des quatre triplets de liaisons incidentes impose au plus deux arrivées. Sur tout graphe fini de degré quatre, le nombre d’arêtes vaut deux fois le nombre de sommets. Chaque arête donnant une arrivée, tous les sommets doivent alors en recevoir exactement deux. Une flèche prescrite de $u$ vers $v$ s’exprime en ajoutant à $u$ la loi singleton qui lui interdit de recevoir cette arête. Les affectations permises par ces lois sont donc exactement les prolongements que cherche le laboratoire.

**Contrôle calculé.** Sur les 128 sites et 256 liaisons de période quatre, j’ai repris le motif du cycle et recompté ses neuf arêtes internes. Le bord compte $4\times8-2\times9=14$ liaisons. Huit sorties sont déjà fixées. Les neuf arêtes internes fournissent chacune une arrivée dans la région, et les six liaisons de bord encore libres en fournissent au plus six. D’où $9+6=15<16=2\times8$. J’ai vérifié les seize sous-ensembles possibles d’arrivées en un site pour le codage par triplets, et le solveur de flot du projet refuse bien les huit prescriptions. [Motif et calcul de flot](../../../experiences/glace_motif_transportable.py) · [Mesures du cycle](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0026-glace.json)

**Verdict.** L’affectation par extrémités et le comptage des places disponibles redonnent le certificat négatif de CYC-0026. Les couleurs et l’alternance impaire sont propres au témoin du manuscrit. La région témoin est fournie par le laboratoire. La traduction ne construit ni cette région, ni les paramétrisations formelles du théorème 9.1 et n’apporte aucune borne de coût nouvelle pour SAT.

**Portée des contrôles.** Lecture ciblée du manuscrit de 60 pages, avec confrontation du texte paginé aux images des pages 1, 42 et 43. J’ai revérifié le sens de l’implication du théorème 9.1, les cinq arêtes par couleur et la restriction aux degrés impairs dès trois. La vérification numérique porte sur la période quatre. L’extension à toutes les périodes paires dès quatre provient de la preuve du laboratoire. Le travail d’un lecteur unique ne constitue pas un audit indépendant de la construction topologique ni de ses deux manuscrits compagnons. Aucun résultat Lean sous ce titre n’apparaît dans l’index fourni et aucune preuve Lean n’a été compilée ici.

## Travaux antérieurs employés

Liste établie d’après la bibliographie et les passages de démonstration de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonhomeomorphic-closed-aspherical-four-manifolds-with-the-same-homotopy-type-October-4-2026/paper.pdf). Les repères entre crochets reprennent les entrées de la bibliographie. Les 18 travaux figurent dans [le relevé complet](../../../laboratoire/02_LITERATURE/varietes-aspheriques-quatre-dimensions-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, *A marked tensor obstruction to four-dimensional disk embedding* | 2026 | [MT] · Les §§8–10 adaptent les blocs marqués et leur obstruction tensorielle. Le théorème 5.1 du compagnon rend algébriques les potentiels d’arête. | [[3 - Veille OpenAI Math/openai-math-305\|Famille 305, M2]] |
| OpenAI, *A PD4 group without an aspherical manifold model* | 2026 | [PD] · Les §§3–5 du compagnon font passer d’un modèle de variété à un remplissage marqué. Son lemme 3.3 fournit le modèle cubique du groupe. | [[3 - Veille OpenAI Math/openai-math-305\|Famille 305, M3]] |
| M. Artin, *Algebraic approximation of structures over complete local rings* | 1969 | [1] · Au §9, le théorème 1.10 remplace les coefficients formels par des séries algébriques satisfaisant encore exactement le système. | à verser |
| M. Bestvina et M. Feighn, *Stable actions of groups on real trees* | 1995 | [3] · Le corollaire 1.3 et l’absence de scindement donnent la finitude du groupe d’automorphismes extérieurs. | à verser |
| M. W. Davis, *Groups generated by reflections and aspherical manifolds not covered by Euclidean space* | 1983 | [8] · Le §3 reprend la construction par réflexion des chambres pour obtenir des espaces asphériques. | à verser |
| P. Przytycki et J. Świątkowski, *Flag-no-square triangulations and Gromov boundaries in dimension 3* | 2009 | [24] · La proposition 2.13 et le corollaire 2.14 fournissent une subdivision sans carré induit du bord triangulé. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-320/README.md`](../../../fiches/openai-math-320/README.md)
