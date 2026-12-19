---
aliases:
  - "Famille 198 · Des résolutions finies de longueur non bornée sur une même algèbre"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-198/README.md"
---

# Famille 198 · Des résolutions finies de longueur non bornée sur une même algèbre

Statut — Appui local au calcul de compatibilité de CYC-0040, par un mécanisme intermédiaire de la preuve.  
Relevé — 2026-11-28  
Mots-clés — dimension finitiste, résolution projective, involution centrale, projecteur de signe, états partagés  
Concepts — borne, uniforme, affine, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 34)

## Questions et réponses

**Sur une seule algèbre de dimension finie, les résolutions qui se terminent peuvent-elles demander un nombre d’étapes arbitrairement grand ?** Oui, même lorsque chaque module est de dimension finie. La preuve fixe l’algèbre avant de choisir le module. Elle construit des modules pour lesquels une itération donnée s’annule alors qu’une itération antérieure, d’indice arbitrairement grand, survit.

**Qu’est-ce qui reste fixe quand les longueurs minimales des résolutions augmentent ?** Une seule algèbre complexe de dimension finie convient à tous les indices $m\ge1$. Pour chacun, elle possède un module de dimension finie dont la dimension projective est finie et au moins $2m-2$. C’est leur supremum qui est infini.

**Pourquoi faut-il multiplier les projecteurs avant de sommer sur l’état partagé du chemin XOR ?** Le premier projecteur force $y=u$ et le second exige $y\oplus x_1=u$. Le produit admet un témoin commun exactement quand $x_1=0$. Sommer séparément garderait deux témoins qui peuvent imposer des valeurs opposées à $y$.

## En mots simples

On fixe une seule algèbre et l’on cherche combien d’étapes il faut pour reconstruire chacun de ses modules. Certains processus s’arrêtent, ce qui ne dit pas s’ils s’arrêtent tous avant une même échéance. On prépare des modules qui passent une suite de sélections puis échouent à celle qu’on a choisie. Le dernier passage réussi impose un minimum d’étapes. L’échec ultérieur garantit que la résolution se termine.

## Ce qui a débloqué

- **Familles** — construction, transformation
- **Sphère de départ** — algèbre
- **Transformation** — Traduire une suite de signes prescrits en itérations d’un complexe sur une algèbre fixée, puis en tests de longueur de résolution.
- **Sphère d’accueil** — algèbre
- **Outil** — Un produit de projecteurs de signe survit jusqu’au premier signe négatif prescrit. — ancrage : « Il survit pour $0\leq j<m$ et disparaît à $j=m$, y compris pour $m=1$. »
- **Hypothèse qui rend l’outil applicable** — Un quotient fini rend indépendantes les involutions dont on doit prescrire les signes. — ancrage : « Pour chaque $m$, un quotient fini rend $z_0,\ldots,z_{m-1}$ indépendantes. »
- **Forme d’obstacle levé** — Il fallait imposer un arrêt fini et repousser simultanément le dernier stade non nul. — ancrage : « Pour les modules construits, $F^{2m}N_m$ est nul et $F^{2m-2}N_m$ est non nul dans la catégorie dérivée. »
- **Ce que l’outil ne donne pas** — Les deux tests encadrent la longueur sans en fixer la valeur exacte.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

La dimension projective d’un module mesure la longueur minimale d’une résolution projective, une suite exacte qui reconstruit ce module à partir de modules projectifs. Si cette longueur est finie, peut-on la borner à partir de la seule algèbre pour tous ses modules de type fini ? Le seul manuscrit de la famille, *An algebra of infinite little finitistic dimension* (OpenAI, 23 septembre 2026), construit un contre-exemple. Il existe **une** algèbre complexe unitaire $A$ de dimension finie telle que, **pour tout** entier $m\geq1$, il existe un $A$-module à gauche $N_m$ de dimension finie vérifiant

$$2m-2\ \leq\ \operatorname{pd}_A N_m\ <\ \infty.$$

La borne inférieure croît alors que chaque résolution minimale termine. Le supremum des dimensions projectives finies des modules de type fini, appelé petite dimension finitiste, vaut donc l’infini. Le paramètre $m$ indexe des modules différents. Le théorème ne donne aucune relation de complexité entre la taille en bits d’une entrée et le temps nécessaire pour la traiter. Un corollaire construit une autre algèbre $\Lambda$ dont les petites et grandes dimensions finitistes sont infinies à gauche et nulles à droite. L’asymétrie concerne cette algèbre auxiliaire. [M1, p. 1, théorème 1.1 ; p. 2 et 23, corollaire 1.2 ; p. 22, tableau 1]. [Manuscrit M1, révision 3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-algebra-of-infinite-little-finitistic-dimension-September-23-2026/paper.pdf)

### Comment le manuscrit impose l’arrêt

1. Dans une algèbre de groupe complexe $R$ de présentation finie, un automorphisme décale des involutions centrales $z_q$ d’un indice. Chacune définit le projecteur $e_q=(1+z_q)/2$, qui conserve le sous-espace de signe $+1$ et annule celui de signe $-1$. Pour chaque $m$, un quotient fini rend $z_0,\ldots,z_{m-1}$ indépendantes. On peut donc construire un module non nul $Y_m$ où les $m-1$ premiers signes valent $+1$ et le dernier $-1$. Après $j$ sélections, l’espace sous-jacent est l’image de $e_0\cdots e_{j-1}$, avec l’action décalée de $j$ crans. Il survit pour $0\leq j<m$ et disparaît à $j=m$, y compris pour $m=1$. [M1, p. 4, proposition 2.1 ; p. 6–8, lemmes 2.3–2.4 et formule (2.10)].
2. Le manuscrit encode le module sur les trois sommets d’une algèbre $B$ de dimension globale au plus deux. Un même complexe de bimodules réalise une sélection sur chaque module encodé et en produit deux copies, dont une décalée de trois degrés. Deux itérations d’un produit tensoriel dérivé $F$ simulent ensuite cette opération à un décalage fixe près. Les choix précèdent celui du module. [M1, p. 9, lemme 3.1 ; p. 14, théorème 4.1 ; p. 18, proposition 5.1].
3. Sur l’extension à idéal de carré nul $A=D\ltimes X$, les itérations de $F=X\otimes_D^{\mathbf L}-$ apparaissent comme facteurs directs dans un complexe qui détecte la longueur de la résolution. Pour les modules construits, $F^{2m}N_m$ est nul et $F^{2m-2}N_m$ est non nul dans la catégorie dérivée. Le premier fait garantit la finitude, le second la borne inférieure. La valeur exacte de la dimension ne résulte pas de ces deux tests. [M1, p. 19, proposition 6.1 ; p. 21, corollaire 6.2 ; p. 22, preuve du théorème 1.1].

## Ce que les agents ont établi

Dans CYC-0040, un chemin de trois transitions impose $y_{i+1}=y_i\oplus x_i$. Les quatre ports sont $u,x_1,x_2,x_3$ et la clause publique impose $x_2\lor x_3$. Une variable privée $t$ est égale à $u$. On peut lui ajouter la liaison $t=y_1$, la liaison $t=y_2$, ou les deux. Parmi les 16 mots publics, chaque liaison prise isolément conserve les mêmes 12 mots, mais leur réunion en conserve seulement 6. Le cycle explique cette perte par le partage des états du chemin. [Énoncé gelé](../../../laboratoire/01_PROBLEM/cycle-0040/spec.md) · [Rapport de CYC-0040](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md)

## Traduction et vérification sur les clauses

Le mécanisme réutilisable de M1 est la multiplication de projecteurs de signe **avant** d’oublier un état partagé. Sur l’espace des fonctions complexes des affectations, la multiplication par $(-1)^b$, pour une parité $b$, est une involution diagonale. Son projecteur agit point par point par $E(b)=(1+(-1)^b)/2$. Il vaut 1 si la parité demandée est nulle et 0 sinon. Ces projecteurs commutent même si les deux contraintes dépendent du même bit.

Fixons un mot public satisfaisant la clause et écrivons $y=y_1$. Alors $t=u$ et $y_2=y\oplus x_1$. Chaque choix de $y$ détermine les autres états du chemin. Le nombre de prolongements sous les deux liaisons vaut donc

$$\sum_{y=0}^1 E(y\oplus u)\,E(y\oplus x_1\oplus u)=E(x_1).$$

En effet le premier facteur impose $y=u$, de sorte que le second teste exactement $x_1=0$. Pour le mot **0101**, la première liaison exige $y=0$ et la seconde exige $y=1$. Chacune a un témoin, mais aucun choix de $y$ ne donne un produit non nul. Sur le DIMACS canonique de 9 variables et 19 clauses, une énumération directe des $2^9$ affectations par variante a donné, dans l’ordre « aucune liaison, première, seconde, les deux », **12, 12, 12, 6** mots admis et **2, 1, 1, 0** prolongements de 0101. Le calcul des projecteurs coïncide avec l’énumération mot par mot, multiplicité comprise. [DIMACS canonique](../../../laboratoire/07_EXPERIMENTS/CYC-0040/chemin-deux-liaisons.cnf) · [Expérience du cycle](../../../laboratoire/07_EXPERIMENTS/CYC-0040/experience.md)

**Verdict.** Le produit de projecteurs de M1 redonne une preuve locale de la perte de compatibilité dans CYC-0040 une fois les équations du chemin et les liaisons identifiées. Il reste au détecteur du cycle à retrouver ces équations dans le DIMACS. Le contrôle n’établit ni gain de coût pour cette découverte ni borne sur SAT général.

**Portée des contrôles.** Lecture ciblée du texte paginé de M1 et contre-lecture sur les images des pages PDF 1, 8, 14, 21 et 22 pour vérifier les signes, les décalages, les deux indices d’itération et l’ordre des quantificateurs. L’index officiel recense les déclarations Lean `OAI.LittleFinitistic.Main.exists_counterexample` et `OAI.LittleFinitistic.extreme_left_right_asymmetry`. La fiche atteste leur référencement. Aucun journal de compilation tiers n’a été examiné ni aucune compilation reproduite ici. La vérification exhaustive porte sur le petit chemin et les passes de lecture proviennent du même lecteur. Un audit indépendant de la preuve homologique reste distinct de ces contrôles. [Index de formalisation à la révision lue](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 23–24](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-algebra-of-infinite-little-finitistic-dimension-September-23-2026/paper.pdf#page=23) et les passages qui emploient ces travaux.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Paul Balmer et Marco Schlichting, *Idempotent completion of triangulated categories* | 2001 | M1, réf. 1, p. 10–11 · Les triangles dans la complétion idempotente justifient le passage aux facteurs directs. Le manuscrit en vérifie le cas utilisé. | à verser |
| Charley Cummings, *Left–right symmetry of finite finitistic dimension* | 2024 | M1, réf. 3, p. 23 · Les propositions sur l’algèbre auxiliaire transfèrent l’échec de la génération par les injectifs et donnent l’asymétrie. | à verser |
| Bernhard Keller, *Bimodule complexes via strong homotopy actions* | 2000 | M1, réf. 7, p. 14 · Les corrections par homotopies inspirent le complexe de bimodules qui réalise les relations du carquois. | à verser |
| Hiroyuki Minamoto et Kota Yamaura, *Homological dimension formulas for trivial extension algebras* | 2020 | M1, réf. 8, p. 19, 21–22 · Les composantes du complexe d’une extension triviale détectent la dimension projective. La preuve vérifie aussi le critère directement. | à verser |
| Amnon Neeman, Andrew Ranicki et Aidan Schofield, *Representations of algebras as universal localizations* | 2004 | M1, réf. 9, p. 8 · Le carquois homogénéisé encode une présentation dans une algèbre dirigée à trois sommets. | à verser |
| Jeremy Rickard, *Unbounded derived categories and the finitistic dimension conjecture* | 2019 | M1, réf. 11, p. 2, 23 · La génération par les injectifs impliquerait la finitude de la grande dimension finitiste. La contraposée s’applique à l’algèbre construite. | à verser |
| Yuri Santos Rego, *On the finiteness length of some soluble linear groups* | 2022 | M1, réf. 12, p. 4 · Le transport des commutateurs inspire la construction des involutions centrales, vérifiée pour la présentation choisie. | à verser |
| The Stacks Project Authors, *The Stacks Project* | 2026 | M1, réf. 13, p. 12 · La description du quotient triangulé par fractions à droite sert au calcul des morphismes. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-198/README.md`](../../../fiches/openai-math-198/README.md)
