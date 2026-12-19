---
aliases:
  - "Famille 245 · Quand tous les ordres de réduction terminent"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-245/README.md"
---

# Famille 245 · Quand tous les ordres de réduction terminent

Statut — Prépublication mathématique. Appui local à deux critères de cohérence des signes.  
Relevé — 2026-11-28  
Mots-clés — systèmes de types purs, bêta-réduction, normalisation forte, graphe signé, fermeture XOR  
Concepts — modele, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 39)

## Questions et réponses

**Si chaque expression autorisée peut atteindre un état où plus rien ne se simplifie, tous les ordres de calcul finissent-ils par s’arrêter ?** Oui pour les systèmes de types purs étudiés, lorsque cette possibilité existe pour chaque expression dans chaque contexte valide. La conclusion couvre aussi les calculs qui simplifient les annotations de type.

**La terminaison de toutes les β-réductions exige-t-elle que les règles du système de types soient fonctionnelles ?** Les auteurs établissent la normalisation forte de tout système de types pur faiblement normalisant sans cette hypothèse, en autorisant aussi la réduction dans les annotations.

**Quand un anneau de copies signées se referme-t-il avec un état cohérent ?** La composition des égalités et oppositions le long du chemin doit restituer le bit initial. Un nombre impair de retournements empêche tout prolongement autour de l’anneau.

## En mots simples

Une expression peut offrir plusieurs endroits où poursuivre un calcul. Trouver un chemin qui s’arrête laisse ouverte la possibilité qu’un autre continue toujours. La preuve se sert d’une hypothèse qui vaut pour toutes les expressions autorisées. Si certaines dépendances permettaient un calcul sans fin, le système autoriserait aussi une expression pour laquelle aucun chemin ne s’arrête.

## Ce que démontre le manuscrit

Une bêta-réduction remplace l’application d’une fonction à un argument par le corps de cette fonction où l’argument a été substitué à la variable. Plusieurs remplacements peuvent être possibles à la fois. M1, seul manuscrit de la famille, établit le résultat suivant pour tout système de types pur. Supposons que **chaque expression légale, dans chaque contexte valide**, possède au moins une suite de réductions qui aboutit à une expression irréductible. Alors, pour chacune de ces expressions, **toute suite de réductions est finie**. Trouver une forme normale pour une expression isolée ne suffit donc pas à appliquer le théorème. [M1, p. 2, définitions 1.1–1.2 et p. 3, définition 1.3 et théorème 1]. [Manuscrit du 25 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weak-and-strong-normalization-in-pure-type-systems-September-25-2026/paper.pdf)

L’énoncé couvre les deux côtés d’un jugement de typage, les expressions à variables libres et les réductions dans les annotations de type. Les contextes sont finis, de taille quelconque. La spécification peut être infinie, et les relations d’axiomes et de formation des produits peuvent admettre plusieurs résultats. Une éventuelle exception mobiliserait seulement les symboles et règles d’une dérivation finie. La preuve se ramène ainsi à une spécification finie, puis classe les types par les sortes auxquelles ils appartiennent. Dans les composantes les plus difficiles du graphe de ces profils, une construction diagonale produirait une preuve dont aucune réduction ne pourrait donner une forme normale. L’hypothèse globale exclut cette configuration. Le théorème porte sur la réduction bêta seule et ne chiffre pas la longueur des calculs en fonction de la taille des expressions. [M1, p. 3–5, 10, lemme 12, et p. 68–72, propositions 57 et 59 et fin de la preuve.]

## Ce qui a débloqué

- **Familles** — contradiction, décomposition
- **Sphère de départ** — logique et preuve
- **Transformation** — Ramener un éventuel contre-exemple à une spécification finie et examiner les dépendances entre profils de types.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Dans les composantes critiques, construire par diagonale une preuve privée de forme normale. — ancrage : « Dans les composantes les plus difficiles du graphe de ces profils, une construction diagonale produirait une preuve dont aucune réduction ne pourrait donner une forme normale. »
- **Hypothèse qui rend l’outil applicable** — La normalisation faible est exigée pour chaque expression légale dans tout contexte valide. — ancrage : « Supposons que **chaque expression légale, dans chaque contexte valide**, possède au moins une suite de réductions qui aboutit à une expression irréductible. »
- **Forme d’obstacle levé** — Exclure les suites infinies même quand on sait d’abord seulement qu’un ordre de calcul termine. — ancrage : « Alors, pour chacune de ces expressions, **toute suite de réductions est finie**. »
- **Ce que l’outil ne donne pas** — Le théorème ne quantifie pas le nombre de pas en fonction de la taille initiale.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## L’argument qui passe des types aux bits

**Dans M1.** Chaque dépendance porte un signe. Le domaine d’un type de fonction inverse le sens d’inclusion entre ensembles de termes candidats, tandis que le résultat le conserve. Dans une composante fortement connexe où toute marche fermée traverse un nombre pair d’arêtes négatives, on fixe un sommet de départ. Tous les chemins vers un même sommet ont la même parité, car on peut les prolonger par un même chemin de retour. Le manuscrit se sert de ce signe pour inverser l’ordre à certaines coordonnées et obtenir un opérateur monotone auquel s’applique le théorème du point fixe de Tarski. Un circuit de longueur impaire peut satisfaire l’hypothèse des signes. [M1, p. 13, définition du graphe après le lemme 15, et p. 20, preuve de la proposition 22.]

**Dans le laboratoire.** CYC-0012 remplace des fils privés certifiés égaux ou opposés. Le détecteur emploie l’élimination de Gauss, qui peut déduire ces liens de plusieurs équations. CYC-0033 fixe un mot de ports \(w_1,\ldots,w_n\), avec \(n\ge 3\). Sur son anneau, les états doivent satisfaire \(y_{i+1}=y_i\oplus w_i\), avec retour à \(y_1\). [Substitution des copies, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0012.md) · [Fermeture de l’anneau, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0033.md)

**Transfert.** Une égalité devient une arête positive, une opposition une arête négative. Pour des liens de copie déjà certifiés, on peut parcourir chaque lien dans les deux sens. La parité du chemin depuis une racine donne le bit à ajouter à sa valeur pour reconstruire celle de chaque copie. Deux chemins de parités différentes certifient une contradiction. Sur l’anneau orienté de CYC-0033, les arêtes négatives correspondent exactement aux ports valant 1. Après un tour, l’état vaut \(y_1\oplus w_1\oplus\cdots\oplus w_n\). Le mot 101 donne, en partant de 0, le parcours \(0,1,1,0\). Pour 100, le parcours donne \(0,1,1,1\), et changer le bit initial inverse tous les états sans rétablir la fermeture.

**Verdict —** L’argument de chemins de la proposition 22 justifie la composition de copies signées déjà reconnues et le critère de fermeture de l’anneau XOR. La découverte des copies cachées, la traduction des clauses en transitions et le coût du solveur relèvent des preuves locales. Aucune conclusion sur P contre NP ne découle de ce transfert.

## Contrôles effectués

Lecture ciblée du texte paginé, puis vérification sur les images PDF des pages 3 et 20 des quantificateurs et du sens des signes. Une énumération de toutes les affectations d’états, pour les 504 mots de longueurs 3 à 8, a donné exactement deux prolongements sur l’anneau pour chaque mot pair et zéro pour chaque mot impair. Cette expérience porte sur les états de l’anneau, avant ajout des auxiliaires du fichier complet.

Le théorème Lean de **CYC-0033**, qui exprime la fermeture pour toute liste de booléens, a été recompilé localement. La commande de contrôle intégrée à sa source le déclare sans axiomes. Pour **M1**, l’index officiel fourni à la révision citée ne contient aucune entrée au titre du manuscrit. La présente contre-lecture par un seul lecteur ne constitue ni une compilation de M1 ni un audit indépendant de ses 72 pages. [Source Lean recompilée](../../../laboratoire/06_LEAN/CYC-0033/CycleXor.lean)

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et ses renvois dans le texte, à la révision citée dans la fiche. Les numéros entre crochets sont ceux des manuscrits. [M1, p. 72](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weak-and-strong-normalization-in-pure-type-systems-September-25-2026/paper.pdf#page=72)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Herman Geuvers, *Inconsistency of classical logic in type theory* | 2007 | M1 [3] · La présentation du paradoxe au § 2 sert à construire la diagonale dans le codage relationnel (p. 64). | à verser |
| Jean-Yves Girard, *Proofs and Types* | 1989 | M1 [5] · Les candidats de réductibilité servent de modèle aux ensembles de termes normalisants et à leurs tests de produits (p. 15). | à verser |
| Antonius J. C. Hurkens, *A simplification of Girard’s paradox* | 1995 | M1 [6] · La preuve adapte le paradoxe de bon ordre dans les composantes critiques (p. 64). | à verser |
| Erik Poll, *A Programming Logic Based on Type Theory* | 1994 | M1 [9] · Le chapitre 2 sert de référence pour les propriétés de typage redémontrées avec annotations et règles non fonctionnelles (p. 5). | à verser |
| Cody Roux, Floris van Doorn, *The structural theory of pure type systems* | 2014 | M1 [11] · Antécédent de la syntaxe étiquetée et de son effacement. M1 prouve le relèvement des réductions pour son propre effacement (p. 41). | à verser |
| Alfred Tarski, *A lattice-theoretical fixpoint theorem and its applications* | 1955 | M1 [13] · Le point fixe d’un opérateur monotone fournit les candidats dans une composante de signes compatibles (proposition 22, p. 20). | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-245/README.md`](../../../fiches/openai-math-245/README.md)
