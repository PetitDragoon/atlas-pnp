---
aliases:
  - "Famille 231 · Tirer une forêt couvrante à partir d’étiquettes indépendantes"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-231/README.md"
---

# Famille 231 · Tirer une forêt couvrante à partir d’étiquettes indépendantes

Statut — Lecture ciblée d’une prépublication. Appui de preuve à deux étapes finies des cycles 16 et 44.  
Relevé — 2026-11-28  
Mots-clés — forêt couvrante uniforme libre, facteur de variables indépendantes, circulation, cycle fondamental, orientations de la glace  
Concepts — uniforme, transfert, decision, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 37)

## Questions et réponses

**Comment tirer une forêt couvrante sur un graphe infini avec des étiquettes indépendantes, sans privilégier de sommet ?** Chaque sommet reçoit un réel uniforme indépendant. Les étiquettes produisent des bruits sur les arêtes, puis les observations reconstruites révèlent les arêtes de la forêt à la limite en temps. Une même règle respecte les isomorphismes et donne la loi de la forêt uniforme à bord libre.

**Le tirage équivariant de la forêt couvrante uniforme libre suppose-t-il un sommet distingué ?** Une même règle borélienne sans racine transforme des étiquettes indépendantes en forêt sur tout graphe simple non pondéré, infini, connexe et localement fini.

**Pourquoi un arbre de liaisons cachées donne-t-il au plus un prolongement au cycle 16 ?** La différence de deux prolongements serait une circulation de bilan nul. La feuille force zéro sur son unique arête, et l’élimination des feuilles force la circulation entière à zéro.

## En mots simples

Sur une portion finie du graphe, on peut tirer au hasard un arbre qui joint tous les sommets. En agrandissant cette portion, on définit la loi de la forêt infinie. Pour réaliser ce tirage, on veut que les sommets jouent tous le même rôle. La sensibilité du tirage aux poids des arêtes est assez faible pour qu’on puisse reconstruire les observations à partir de bruits indépendants. À la longue, ces observations révèlent les arêtes retenues.

## Ce qui a débloqué

- **Familles** — construction, probabilités
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Une borne de sensibilité des probabilités d’inclusion permet de reconstruire les arêtes par observation bruitée.
- **Sphère d’accueil** — probabilités
- **Outil** — Inverser l’équation d’observation grâce à la borne de sensibilité transmise à la limite. — ancrage : « La borne passe ensuite à la limite. Elle permet d’inverser une équation d’observation à bruit brownien. »
- **Hypothèse qui rend l’outil applicable** — Dans les arbres finis, les inclusions d’arêtes distinctes sont négativement corrélées et le nombre d’arêtes est fixé. — ancrage : « Les indicatrices de deux arêtes distinctes ont une covariance négative ou nulle, et chaque arbre a exactement un sommet de plus que d’arêtes. »
- **Forme d’obstacle levé** — Il fallait produire une forêt de la loi prescrite par une règle qui ne désigne aucune racine. — ancrage : « Elle respecte les isomorphismes sans désigner de sommet racine, et l’ensemble des arêtes choisies a exactement la loi annoncée. »
- **Ce que l’outil ne donne pas** — La reconstruction lit une limite en temps et le théorème ne borne pas le voisinage à consulter.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Quelle forêt la règle produit-elle ?

Sur une portion finie et connexe d’un graphe, on tire uniformément un arbre qui relie tous ses sommets. On agrandit la portion sans identifier les sommets de son bord. Pour toute suite croissante de portions connexes finies qui finit par contenir chaque arête, les probabilités des observations portant sur un nombre fini d’arêtes convergent vers les mêmes valeurs. C’est la loi de la *forêt couvrante uniforme libre*. Le mot « libre » décrit le traitement du bord. [M1, p. 1, introduction et p. 5, proposition 2.2]

**M1, unique manuscrit.** OpenAI construit une même règle mesurable pour tout graphe infini, connexe, localement fini, simple, non orienté et non pondéré. On tire indépendamment sur chaque sommet un réel uniforme entre 0 et 1. La règle utilise le graphe étiqueté pour choisir les arêtes. Elle respecte les isomorphismes sans désigner de sommet racine, et l’ensemble des arêtes choisies a exactement la loi annoncée. La garantie porte sur toute la configuration. Le théorème autorise des degrés finis sans borne uniforme et ne fournit aucun rayon fini de lecture des étiquettes. L’entrée est un graphe infini dénombrable. [M1, p. 2, théorème 1.1 et corollaire 1.2] [Manuscrit du 25 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-free-uniform-spanning-forest-is-a-factor-of-IID-September-25-2026/The-free-uniform-spanning-forest-is-a-factor-of-IID-September-25-2026.pdf)

La preuve contrôle d’abord la sensibilité d’un arbre couvrant aléatoire sur un graphe fini connexe d’au moins deux sommets. Si le poids de l’arête $f$ est $e^{h_f}$, chaque arbre est tiré proportionnellement au produit de ses poids. Pour toute arête $e$ de probabilité d’inclusion $p_e$, la somme sur $f$ des valeurs absolues des dérivées de $p_e$ par rapport à $h_f$ vaut $2p_e(1-p_e)\leq 1/2$. Les indicatrices de deux arêtes distinctes ont une covariance négative ou nulle, et chaque arbre a exactement un sommet de plus que d’arêtes. Ces deux propriétés donnent l’identité. La borne passe ensuite à la limite. Elle permet d’inverser une équation d’observation à bruit brownien. Les étiquettes des sommets fournissent des bruits indépendants aux arêtes, puis les pentes des trajectoires reconstruites aux temps entiers révèlent quels bits valent un. Cette lecture fait intervenir une limite en temps. [M1, p. 4, lemme 2.1 et p. 5, équation (2.3) ; p. 12, proposition 4.2 ; p. 14, lemme 5.1]

M1 traite aussi les lois binaires *fortement Rayleigh* sur un groupe dénombrable. Cela exige que le polynôme générateur de chaque marginale finie soit non nul quand toutes ses variables ont une partie imaginaire strictement positive. Si la loi est invariante sous les translations à gauche du groupe sur lui-même, elle se construit à partir d’étiquettes indépendantes par une règle qui commute avec ces translations. Cette règle peut dépendre de la loi. Les lois déterminantales invariantes dont le noyau est une contraction positive autoadjointe constituent un cas particulier. [M1, p. 2, théorème 1.3 et p. 3, corollaire 1.4]

## CYC-0016 · Pourquoi les flèches cachées sont-elles toutes forcées ?

**Fait du laboratoire.** Dans cinq témoins de glace, seules les liaisons d’un arbre couvrant sont cachées. Une orientation complète connue assure l’existence d’un prolongement compatible avec les deux entrées et deux sorties imposées à chaque site. Une seule lecture en sens opposé peut alors éliminer le dernier prolongement. [Audit de CYC-0016, paragraphe « Unicité »](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0016-audit.md)

**Transfert de preuve.** M1 montre qu’une circulation de bilan nul à chaque sommet et portée par un arbre fini vaut zéro. À une feuille, le bilan impose un flux nul sur son unique arête. On la retire et on recommence [M1, p. 6, preuve de la proposition 2.2]. Pour passer à la glace, on soustrait deux prolongements hypothétiques, en prenant un sens de référence pour chaque liaison. Leur différence est nulle sur les liaisons observées, et les quotas identiques annulent son bilan à chaque sommet. Elle est donc une circulation portée par l’arbre caché. Les deux prolongements coïncident. L’arbre prouve l’unicité conditionnelle, le témoin fournit l’existence. Si les liaisons cachées contiennent un cycle, cet argument seul ne tranche plus.

**Contrôle sur le témoin du laboratoire.** En période deux, le générateur donne 16 sites, 32 liaisons, 17 lectures initiales et 15 liaisons cachées. J’ai énuméré les $2^{15}=32\,768$ orientations de ces dernières et compté celles qui donnent deux entrées à chaque site. Pour la liaison 0 dans la numérotation du programme, le bit 1 donne un prolongement, le bit 0 en donne zéro. La vérification porte sur ce masque d’observation et cette période. [Construction de la paire dans le programme de CYC-0016](../../../experiences/essai_glace.py) · [[2 - Constatations du laboratoire/2026-11-28-glace-fleche-forcee|Fiche du laboratoire]]

## CYC-0044 · Pourquoi suffit-il de vérifier les cycles fondamentaux ?

**Fait du laboratoire.** Après fixation des ports publics, certains blocs expriment une égalité ou une opposition entre deux états privés. Le compilateur fixe un état de référence par composante, propage les valeurs sur une forêt couvrante et teste une condition par arête restante. [Rapport de CYC-0044](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0044.md)

**Transfert de preuve.** Dans M1, chaque arête hors de l’arbre ferme un cycle avec le chemin de l’arbre entre ses extrémités. En retranchant la circulation correspondante avec le coefficient voulu, on élimine cette arête sans toucher les autres arêtes hors arbre. Après toutes les éliminations, l’effeuillage annule le reste [M1, p. 6, preuve de la proposition 2.2]. L’élimination reste valable modulo deux. Dans CYC-0044, on marque une égalité par 0 et une opposition par 1. Le long du chemin d’arbre, la somme des marques modulo deux donne la différence des états aux extrémités. L’arête de fermeture est satisfaite exactement si sa marque égale cette somme. Chaque fermeture est ainsi vérifiable séparément. L’argument suppose que chaque relation est déjà traduite en égalité ou opposition. Une disjonction binaire générale sort de ce calcul de parité.

**Verdict.** Une étape classique de la preuve de M1 justifie l’unicité du prolongement dans les témoins arborescents de CYC-0016 et la suffisance des tests de fermeture de CYC-0044. Ces deux usages sont finis et déterministes. Le théorème probabiliste principal ne chiffre pas le coût d’une décision sur une formule SAT.

**Contrôles de lecture.** Texte paginé de M1 consulté, énoncé et passages de preuve vérifiés sur les rendus PDF à 200 ppp des pages 2, 4, 5, 6 et 12. La contre-lecture a distingué existence et unicité en présence de quotas, puis contrôlé le passage des circulations réelles aux parités binaires. Le catalogue Lean de la révision citée ne contient aucune entrée au titre du manuscrit. L’énumération locale du témoin de glace est le seul calcul rejoué ici. Lecture par un seul lecteur, sans audit indépendant de M1 ni compilation Lean locale.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit ([M1, p. 18–19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-free-uniform-spanning-forest-is-a-factor-of-IID-September-25-2026/The-free-uniform-spanning-forest-is-a-factor-of-IID-September-25-2026.pdf#page=18)) et les passages qui emploient chaque travail. Les notices et les liens d’accès sont réunis dans le [registre du lot](../../../memoire/bibliographie-a-integrer/2026-12-02-repasse-complete-lot-37.csv).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Ronen Eldan, [*Thin shell implies spectral gap up to polylog via a stochastic localization scheme*](<https://arxiv.org/abs/1203.0893v5>) | 2013 | M1 [7], p. 4. Fait évoluer la loi conditionnelle par localisation stochastique. | à verser |
| Ahmed El Alaoui et Andrea Montanari, [*An information-theoretic view of stochastic localization*](<https://arxiv.org/abs/2109.00709v2>) | 2022 | M1 [6], p. 4. Représente la localisation par observation gaussienne et processus d’innovation. | à verser |
| Kasra Alishahi, Milad Barzegar et Mohammadsadegh Zamani, [*On tail triviality of negatively dependent stochastic processes*](<https://arxiv.org/abs/2203.03935v2>) | 2023 | M1 [1], p. 15. Borne la somme des covariances sur une ligne pour les lois binaires négativement dépendantes. | à verser |
| Itai Benjamini, Russell Lyons, Yuval Peres et Oded Schramm, [*Uniform spanning forests*](<https://doi.org/10.1214/aop/1008956321>) | 2001 | M1 [3], p. 5. Identifie la limite libre des arbres finis au moyen de l’espace des cycles et des courants de transfert. | à verser |
| Julius Borcea, Petter Brändén et Thomas M. Liggett, [*Negative dependence and the geometry of polynomials*](<https://doi.org/10.1090/S0894-0347-08-00618-8>) | 2009 | M1 [4], p. 18. Assure la stabilité des marginales déterminantales de noyau hermitien contractant. | à verser |
| Robert Burton et Robin Pemantle, [*Local characteristics, entropy and limit theorems for spanning trees and domino tilings via transfer-impedances*](<https://arxiv.org/abs/math/0404048>) | 1993 | M1 [5], p. 4. Relie les probabilités d’inclusion des arêtes aux déterminants de courants de transfert. | à verser |
| Ronen Eldan, [*Taming correlations through entropy-efficient measure decompositions with applications to mean-field approximation*](<https://doi.org/10.1007/s00440-019-00924-2>) | 2020 | M1 [8], p. 4. Donne la construction en dimension finie à covariance du bruit fixée. | à verser |
| M. Fujisaki, G. Kallianpur et H. Kunita, [*Stochastic differential equations for the non linear filtering problem*](<https://ir.library.osaka-u.ac.jp/repo/ouka/all/5728/>) | 1972 | M1 [9], p. 8. Identifie le bruit d’innovation à partir de la loi conditionnelle. | à verser |
| Subhroshekhar Ghosh, Thomas M. Liggett et Robin Pemantle, [*Multivariate CLT follows from strong Rayleigh property*](<https://arxiv.org/abs/1607.03036v1>) | 2017 | M1 [10], p. 15. Donne la positivité de la somme des covariances d’une ligne. | à verser |
| Russell Lyons, [*Determinantal probability measures*](<https://doi.org/10.1007/s10240-003-0016-0>) | 2003 | M1 [11], p. 18. Associe une loi déterminantale à toute contraction positive autoadjointe sur l’ensemble dénombrable. | à verser |
| Danny Nam, Allan Sly et Lingfu Zhang, [*Ising model on trees and factors of IID*](<https://arxiv.org/abs/2012.09484v2>) | 2022 | M1 [14], p. 4. Reconstruit une configuration à partir des bruits dans le cas des spins sur un arbre, procédé adapté ici à la forêt. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-231/README.md`](../../../fiches/openai-math-231/README.md)
