---
aliases:
  - "Famille 190 · Effacer tous les motifs d’une matrice binaire ordonnée"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-190/README.md"
---

# Famille 190 · Effacer tous les motifs d’une matrice binaire ordonnée

Statut — Appui local testé pour la fusion de deux contraintes binaires sur un état partagé  
Relevé — 2026-11-28  
Mots-clés — matrices ordonnées, sous-matrice induite, distance de Hamming, échantillonnage, résolution binaire, état partagé  
Concepts — borne, comptage, bord_vide, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 33)

## Questions et réponses

**Observer très peu de copies d’un dessin de zéros et de uns garantit-il que quelques changements de cases les feront toutes disparaître ?** Dans les matrices construites, un petit ensemble de cases rencontre toutes les copies présentes au départ. Les modifier peut faire apparaître de nouvelles copies. La densité des copies peut tomber sous toute puissance fixée de la proportion minimale de cases à changer pour supprimer le motif.

**Pourquoi la rareté des copies d’un motif binaire ordonné peut-elle masquer une matrice difficile à corriger ?** Toute copie initiale du motif fixé de taille $66\times66$ utilise une des $m$ cases diagonales désignées. Les basculer détruit ces copies et en crée de nouvelles. Faire disparaître toutes les copies demande au moins $m^2$ modifications.

**Pourquoi les deux chaînes d’implications doivent-elles partager la même feuille $z$ ?** Avec des racines fixées à 1 et à 0, la première chaîne force $z=1$ et la seconde force $z=0$. La fusion donne la clause vide. Dupliquer $z$ autorise artificiellement deux valeurs différentes et crée une affectation.

## En mots simples

On cherche un dessin en lisant certaines lignes et certaines colonnes dans leur ordre. Toutes les copies présentes au départ passent par un petit ensemble de cases. Changer ces cases peut faire apparaître le même dessin ailleurs. Si trop peu de cases ont changé, deux suites de contraintes intactes aboutissent à une même case et lui imposent des valeurs opposées. Il faut donc bien davantage de changements pour effacer le dessin que pour toucher toutes les copies de départ.

## Ce qui a débloqué

- **Familles** — construction, contradiction
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Ancrer les copies initiales sur une diagonale, puis tester toute réparation en suivant deux chaînes d’implications jusqu’à la même case.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Deux chaînes imposent des bits opposés à la même feuille si le motif est absent. — ancrage : « Éviter le motif propagerait un 1 depuis une racine et un 0 depuis l’autre jusqu’à **la même case** de la feuille. »
- **Hypothèse qui rend l’outil applicable** — En dessous du budget de modifications prescrit, il reste un chemin avec les entrées auxiliaires requises. — ancrage : « Ensuite, pour toute modification de moins de $m^2$ cases, un choix de chemin, d’ancres et de positions auxiliaires préserve les entrées nécessaires au départ de la preuve. »
- **Forme d’obstacle levé** — Il fallait distinguer toucher les copies initiales et supprimer le motif après les modifications. — ancrage : « Basculer ces $m$ cases détruit toutes les copies initiales et en crée de nouvelles. »
- **Ce que l’outil ne donne pas** — Le transfert aux contraintes binaires suppose déjà connu un chemin intact avec les rôles de ses cases.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Travaux antérieurs employés

Liste établie d’après les six références de M1 (p. 11–12) et leurs emplois dans l’introduction. Les §§2–5 établissent directement les deux bornes du contre-exemple. Le tableau indique le précédent qui explique la distinction entre toucher les copies initiales et réparer la matrice. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Polynomial-removal-fails-for-ordered-binary-matrices-September-25-2026/paper.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Noga Alon et Omri Ben-Eliezer, [Efficient removal lemmas for matrices](https://arxiv.org/abs/1609.04235v3) | 2020 | [ABE20], introduction de M1. Le théorème 1.2 explique pourquoi on peut toucher toutes les copies présentes avec peu de cases. M1 prouve directement le coût de la réparation pour sa construction. | à verser |

## Résultat du manuscrit

Combien de cases faut-il changer pour faire disparaître un dessin de zéros et de uns ? Une copie du dessin se lit en choisissant des lignes et des colonnes, éventuellement espacées, en conservant leur ordre sur chaque axe. Tous les bits doivent correspondre. Dans l’unique manuscrit de cette famille, OpenAI construit un dessin fixe $H$ de 66 lignes et 66 colonnes qui peut être très rare dans une matrice alors que toute réparation demande de nombreux changements. Une réparation autorise les deux sens de basculement.

Pour tout entier $h\geq1$, posons $m=2^h$, $d=386h+2$, $n=dm$ et $\varepsilon=d^{-2}$. La matrice construite $A_h$ contient $n^2$ bits. Toute matrice sans copie de $H$ diffère de $A_h$ sur au moins $m^2=\varepsilon n^2$ cases. Pourtant le nombre $N_H(A_h)$ de copies satisfait $N_H(A_h)/n^{132}\leq\varepsilon 2^{-h}$. Pour tous réels $c,C>0$, le rapport à $\varepsilon^C$ est majoré par $d^{2C-2}2^{-h}$, qui tend vers zéro. Ce motif réfute donc la borne inférieure polynomiale conjecturée pour la densité des copies. [M1, p. 1, théorème 1.1 et p. 11, démonstration] · [Manuscrit du 25 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Polynomial-removal-fails-for-ordered-binary-matrices-September-25-2026/paper.pdf)

Deux arguments expliquent l’écart. D’abord, un préfixe de taille $64\times64$ fixe les rôles des deux dernières lignes et colonnes. L’ordre impose alors à chaque copie d’utiliser l’une des $m$ cases diagonales placées aux feuilles d’un arbre. Basculer ces $m$ cases détruit toutes les copies initiales et en crée de nouvelles. Ensuite, pour toute modification de moins de $m^2$ cases, un choix de chemin, d’ancres et de positions auxiliaires préserve les entrées nécessaires au départ de la preuve. Éviter le motif propagerait un 1 depuis une racine et un 0 depuis l’autre jusqu’à **la même case** de la feuille. Cette contradiction donne la borne sur toute réparation. [M1, pp. 5–7, proposition 3.1 et pp. 9–10, proposition 4.6 et remarque 4.7]

Un test qui tire uniformément $q$ lignes et, indépendamment, $q$ colonnes, puis rejette seulement sur observation d’une copie, rencontre chacune des cases diagonales avec probabilité $(q/n)^2$. Sa probabilité de rejet est donc au plus $m(q/n)^2=\varepsilon 2^{-h}q^2$, et vaut zéro pour $q<66$. À probabilité de rejet fixée $\rho>0$, avec $\rho\leq1$, il faut donc échantillonner $q\geq\sqrt{\rho}\,d\,2^{h/2}$ positions **par axe** le long de cette suite. [M1, p. 11, corollaire 5.1]

## Une fusion que le laboratoire peut rejouer

**Fait du laboratoire.** CYC-0004 projette une conjonction de clauses binaires sur ses variables partagées. Il réunit les deux relations obtenues puis élimine une variable devenue intérieure par résolution. CYC-0040 conserve de même tout état partagé qui influence le verdict conditionnel. [[1 - Fiches de fond/28-supports-sat-par-resolution|Projection et clause vide dans CYC-0004]] · [Remplacement conditionnel dans CYC-0040](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md)

**Traduction et test.** Sur un chemin dont les ancres et les entrées auxiliaires nécessaires sont préservées, le dernier carré interdit a pour lignes $10,11$. L’éviter dans un carré de lignes $1a,1b$ impose $b\Rightarrow a$. Dans un carré de lignes $ab,11$, il impose $a\Rightarrow b$. Sur les quatre couples de bits énumérés, le premier carré exclut seulement $(0,1)$, le second seulement $(1,0)$. Chaque étage de l’arbre fournit deux implications consécutives par branche. À profondeur 1, si $u=1$ et $v=0$ sont les racines et $z$ la feuille, le chemin impose $u\Rightarrow a\Rightarrow z\Rightarrow b\Rightarrow v$. Parmi les 32 affectations des cinq bits, aucune ne satisfait les contraintes avec les valeurs de racine prescrites. Donner à chaque branche sa propre copie de $z$ laisse exactement une affectation sur 64. [M1, p. 4, §2.2 et p. 7, équations (3.2)–(3.3)]

**Verdict.** La preuve fournit à CYC-0004 un exemple de fusion où garder l’identité de l’état partagé est indispensable. Pour $h=1,2,4,8,16$, le programme du cycle, appliqué aux deux chaînes traduites, a produit les unités $(z)$ et $(\neg z)$, puis la clause vide. Cela illustre aussi l’obligation de CYC-0040. L’entrée de ce calcul est un chemin déjà choisi avec ses rôles identifiés. Découvrir ce chemin dans une matrice modifiée, établir la distance de réparation et extraire un bloc d’une formule SAT arbitraire demandent des arguments supplémentaires. [Projecteur utilisé](../../../laboratoire/07_EXPERIMENTS/CYC-0004/deux_cnf/supports.py)

**Contrôles et portée.** Lecture du manuscrit de 12 pages et du texte paginé, contre-lecture des deux bornes et de leurs quantificateurs, vérification visuelle des implications p. 4 et des exposants p. 11. Les essais numériques portent sur les chemins. L’index officiel référence la déclaration Lean `OAI.Problem348.no_polynomial_removal_bound`. La vérification locale s’est limitée à cette entrée, sans compilation de la preuve. Un seul lecteur a réalisé les passes. [Index de formalisation figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Représenter le vrai ou le faux après élimination de la dernière variable|Représenter le vrai ou le faux après élimination de la dernière variable]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-190/README.md`](../../../fiches/openai-math-190/README.md)
