---
aliases:
  - "Famille 018 · Quels sous-groupes peut-on reconnaître à partir de données locales ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-018/README.md"
---

# Famille 018 · Quels sous-groupes peut-on reconnaître à partir de données locales ?

Statut — Deux prépublications sur la conjecture de Margulis–Platonov, aucun appui établi pour P contre NP  
Relevé — 2026-11-28  
Mots-clés — corps globaux, sous-groupes normaux, places anisotropes, image réciproque, lampes équilibrées  
Concepts — decision, modele, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 17)

## Questions et réponses

**Quand les observations d’un élément d’un groupe en quelques places suffisent-elles à décider s’il appartient à un sous-groupe donné ?** Pour les groupes simplement connexes absolument presque simples considérés, on retient les places non archimédiennes de rang local nul. Pour chaque sous-groupe normal non central, l’appartenance se lit alors sur le tuple entier des images locales. Sur un corps de fonctions, le passage aux quotients finis subsiste, mais la preuve de récurrence requiert une estimation sur des groupes additifs finis.

**Quelles places servent au critère local de Margulis–Platonov sur un corps de nombres ?** Pour un groupe absolument presque simple et simplement connexe, M2 prend les places non archimédiennes anisotropes. L’image dans le produit local caractérise l’appartenance aux sous-groupes normaux non centraux considérés.

**En quoi tester une image locale diffère-t-il du problème de coïncidence des lampes ?** Le critère prend un élément du groupe et teste son appartenance. Les lampes imposent l’image 11 et demandent s’il existe une affectation satisfaisante qui s’y projette.

## En mots simples

On cherche à reconnaître les éléments d’un sous-groupe à partir de quelques observations locales. Une observation prise séparément ne décrit qu’une partie de l’élément. Les manuscrits choisissent les places à conserver à partir du groupe et du corps. Pour chaque sous-groupe normal contenant un élément hors du centre, une condition sur le tuple obtenu reconnaît exactement ses membres.

## Ce qui a débloqué

- **Familles** — local-global, réduction
- **Sphère de départ** — algèbre
- **Transformation** — Remplacer l’appartenance dans le groupe rationnel par une condition sur les images de l’élément dans un produit local.
- **Sphère d’accueil** — théorie des nombres
- **Outil** — La réduction aux quotients finis se transporte du corps de nombres au corps de fonctions. — ancrage : « M1 reprend de M2 la réduction aux quotients finis. »
- **Hypothèse qui rend l’outil applicable** — Le sous-groupe normal doit contenir au moins un élément hors du centre. — ancrage : « Les deux manuscrits répondent oui pour les sous-groupes normaux qui contiennent au moins un élément hors du centre. »
- **Forme d’obstacle levé** — Il fallait qu’une condition sur le tuple des images locales reconnaisse tout le sous-groupe. — ancrage : « Les manuscrits caractérisent l’appartenance d’un élément donné à $N$ par l’appartenance de son image à $W$. »
- **Ce que l’outil ne donne pas** — L’existence du sous-groupe ouvert qui porte le test local ne fixe aucun coût d’évaluation.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet


## Ce que démontrent les deux manuscrits

Un même élément d’un groupe arithmétique peut s’observer en plusieurs lieux, appelés *places* du corps. Si l’on connaît ses images en quelques places bien choisies, peut-on savoir exactement s’il appartient à un sous-groupe donné ? Les deux manuscrits répondent oui pour les sous-groupes normaux qui contiennent au moins un élément hors du centre. Un sous-groupe normal est stable par conjugaison. Le centre rassemble les éléments qui commutent avec tous les autres.

**M2 · Corps de nombres.** Pour toute extension finie $k$ de $\mathbb Q$ et tout groupe algébrique $G$ absolument presque simple et simplement connexe sur $k$, on fixe l’ensemble fini $A$ des places **non archimédiennes** où $G$ est de rang local nul, dites anisotropes. À chaque place $v$ correspond le corps complété $k_v$. On forme le produit $H_A=\prod_{v\in A} G(k_v)$ et l’application $\delta_A$ qui envoie un point rationnel $g\in G(k)$ sur le tuple de ses images. Pour **tout** sous-groupe normal abstrait $N$ de $G(k)$ qui n’est pas contenu dans le centre, **il existe** un sous-groupe normal ouvert $W$ de $H_A$ tel que $g\in N$ si et seulement si $\delta_A(g)\in W$, pour tout $g$. L’ensemble de places dépend du corps et du groupe, tandis que $W$ peut dépendre de $N$. M2 traite notamment les cas anisotropes restants des types extérieur $A$, trialitaire $D_4$ et $E_6$. [M2, p. 3, théorème 1.1 et § 1.1, p. 75, fin de la preuve]. [Manuscrit du 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Margulis-Platonov-conjecture-over-number-fields-September-23-2026/paper.pdf)

**M1 · Corps de fonctions.** Pour toute extension finie $k$ de $\mathbb F_q(t)$, avec $\mathbb F_q$ un corps fini, M1 établit la même égalité $N=\delta_A^{-1}(W)$ sous les mêmes hypothèses sur $G$ et $N$. Ici toutes les places sont non archimédiennes. Le résultat couvre toute caractéristique positive, y compris 2, et les groupes anisotropes sur $k$. M1 reprend de M2 la réduction aux quotients finis. Une étape change substantiellement. En caractéristique $p$, additionner $p$ fois un élément du corps donne zéro. L’argument de récurrence par dilatations entières de M2 est remplacé par un argument de Fourier sur des groupes additifs finis, avec un traitement propre à la caractéristique 2. [M1, p. 2–3, théorème 1.1, p. 4, § 1.2, p. 67, fin de la preuve]. [Manuscrit du 5 octobre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Margulis-Platonov-conjecture-over-global-function-fields-October-5-2026/margulis-platonov-global-function-fields.pdf)

Le cas $A=\varnothing$ donne une lecture immédiate de la formule. Le produit vide a un seul élément, donc son unique sous-groupe a pour image réciproque tout $G(k)$. Ainsi tout sous-groupe normal contenant un élément hors du centre est alors égal à $G(k)$. Lorsque $A$ est non vide, le critère porte sur le tuple entier à travers $W$. Les théorèmes donnent une caractérisation mathématique. Ils ne spécifient ni encodage fini des données $(k,G,N)$ ni coût en bits pour construire ou interroger $W$. [M1 et M2, p. 3, théorèmes 1.1].

## Ce que teste le laboratoire

CYC-0018 reçoit une formule en clauses de largeur au plus trois et deux lampes $U,V$. Chacune est allumée dans la moitié des modèles complets. Le cycle demande si le couple $11$ apparaît. Sa réduction transforme toute formule $F$ à $n$ variables en un tel montage. Pour chaque affectation, $U$ est libre et $V$ copie $U$ si $F$ est vraie, sinon $V$ prend la valeur opposée. Chaque choix des entrées et de $U$ se prolonge de façon unique aux fils internes. Un décideur uniforme polynomial en la longueur des clauses, correct sur tous les montages promis, existe si et seulement si P = NP. [Énoncé de CYC-0018](../../../laboratoire/01_PROBLEM/cycle-0018/spec.md) · [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Construction et résultat du laboratoire]]

**Test recalculé.** Prenons $F=a\land b\land c$, puis $F'=F\land\neg a$. En énumérant les huit affectations de $(a,b,c)$ et les deux valeurs de $U$, les effectifs des couples $(00,01,10,11)$ sont respectivement $(1,7,7,1)$ et $(0,8,8,0)$. Les deux lampes s’allument chacune 8 fois sur 16 dans les deux montages. Le nombre de doubles allumages passe de 1 à 0. L’observation séparée de chaque lampe perd donc précisément l’information que recherche le cycle.

**Inférence de transfert.** Les deux études s’intéressent à l’information conservée par une application vers un produit. Les manuscrits caractérisent l’appartenance d’un élément donné à $N$ par l’appartenance de son image à $W$. Le cycle pose une question d’existence dans l’autre sens, à savoir si le couple fixé $11$ a un antécédent parmi les affectations satisfaisantes. Pour en tirer un décideur, il faudrait construire à partir des clauses, en temps polynomial, des données arithmétiques satisfaisant les hypothèses et un test polynomial équivalent à cette existence. Aucune telle traduction ne figure dans les pièces examinées. **Verdict — Aucun appui établi pour décider la coïncidence de CYC-0018 ni pour conclure sur P contre NP.**

## Contrôles et limites de lecture

Les textes paginés couvrent les 81 pages du PDF M1 et les 78 de M2. La lecture ciblée a porté sur les énoncés, leurs hypothèses, les différences de méthode et les conclusions des preuves. Les formules centrales ont été relues sur les rendus à 200 dpi des pages PDF 3 des deux manuscrits. La contre-lecture a porté sur l’ordre des quantificateurs, le cas du produit vide et la différence entre appartenance et existence d’un antécédent. Le test à 16 états a été énuméré localement. Aucune entrée correspondant aux manuscrits n’a été trouvée dans l’index de formalisation de la révision étudiée. Les preuves arithmétiques complètes n’ont pas été reproduites. Cette fiche résulte de passes successives du même lecteur, sans compilation Lean ni audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Margulis-Platonov-conjecture-over-global-function-fields-October-5-2026/margulis-platonov-global-function-fields.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Margulis-Platonov-conjecture-over-number-fields-September-23-2026/paper.pdf) et les passages qui citent ces travaux. M1 porte sur les corps de fonctions et M2 sur les corps de nombres, selon les étiquettes de cette fiche.

La [liste complète des 57 travaux](../../../laboratoire/02_LITERATURE/openai-math-018-travaux-anterieurs.md) donne les renvois pour chaque manuscrit. Les travaux suivants interviennent dans les étapes principales.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Cyril Demarche et David Harari, *Local-global principles for homogeneous spaces of reductive groups over global function fields* | 2022 | M1 [7], p. 55 — Le principe local-global pour les espaces homogènes produit un point rationnel lorsque l’obstruction torique s’annule. | à verser |
| H. Furstenberg et Y. Katznelson, *An ergodic Szemerédi theorem for commuting transformations* | 1978 | M2 [12], p. 44 — La récurrence en densité produit une configuration homothétique à dilatation entière contrôlée. | à verser |
| OpenAI, *The Margulis–Platonov conjecture over number fields* | 2026 | M1 [23], p. 68 — Le passage aux quotients finis et l’obstruction par doubles classes sont repris du manuscrit sur les corps de nombres. | [[3 - Veille OpenAI Math/openai-math-018\|Fiche de famille 018]] |
| Gopal Prasad, *Strong approximation for semi-simple groups over function fields* | 1977 | M1 [25], p. 15 — L’approximation forte approche simultanément les conjugateurs locaux. | à verser |
| Gopal Prasad et Andrei S. Rapinchuk, *Computation of the metaplectic kernel* | 1996 | M2 [26], p. 21 — Le calcul du noyau métaplectique contrôle la classe cohomologique de l’extension. | à verser |
| Andrei S. Rapinchuk, Yoav Segev et Gary M. Seitz, *Finite quotients of the multiplicative group of a finite dimensional division algebra are solvable* | 2002 | M1 [33], p. 6 — La résolubilité des quotients finis des algèbres à division traite le type intérieur. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-018/README.md`](../../../fiches/openai-math-018/README.md)
