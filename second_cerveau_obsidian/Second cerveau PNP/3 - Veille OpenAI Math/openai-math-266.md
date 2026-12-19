---
aliases:
  - "Famille 266 · Trois bases mutuellement non biaisées en dimension six"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-266/README.md"
---

# Famille 266 · Trois bases mutuellement non biaisées en dimension six

Statut — Appui méthodologique sur deux étapes déjà établies, CYC-0040 et CYC-0032  
Relevé — 2026-11-28  
Mots-clés — bases mutuellement non biaisées, matrice de Hadamard, témoin commun, matrice de Gram, intersection triple  
Concepts — verification, borne, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 41)

## Questions et réponses

**Comment exclure une quatrième mesure à six issues si chacune doit rester parfaitement imprévisible après chacune des autres ?** Une fois la première base fixée, le choix de la deuxième dépend encore de phases continues. Dans chaque région qui les recouvre, deux bases supplémentaires devraient satisfaire simultanément toutes les contraintes entre leurs vecteurs.

**Quel calcul distingue la borne trois de la borne cinq pour les bases de ℂ⁶ ?** L’exclusion de quatre bases utilise une vérification informatique sous hypothèses binary64 et de compilation. L’autre certificat, en arithmétique exacte, exclut sept bases et donne cinq après complétion.

**Pourquoi deux projections localement satisfaisables ne suffisent-elles pas dans CYC-0040 ?** La fusion exige un même témoin pour les variables partagées. Chaque projection peut isolément accepter une valeur incompatible avec celle de l’autre.

## En mots simples

On peut choisir trois mesures telles que, même en connaissant exactement le résultat de l’une, les six issues d’une autre soient également probables. Pour en ajouter une quatrième, il faudrait choisir des vecteurs compatibles avec les mêmes mesures déjà en place. Vérifier séparément chaque paire de candidats laisse passer des choix incompatibles. On couvre tous les réglages possibles par de petites régions et on élimine dans chacune la configuration entière. Les régions où le calcul hésite sont subdivisées puis vérifiées.

## Ce qui a débloqué

- **Familles** — géométrisation, combinatoire
- **Sphère de départ** — algèbre
- **Transformation** — Recouvrir les phases continues et traduire les deux bases supplémentaires en une configuration finie d’arêtes possibles.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Graphe des orthogonalités et des compatibilités possibles pour deux groupes de six vecteurs. — ancrage : « Dans chacune, deux bases supplémentaires exigeraient deux groupes disjoints de six sommets, chacun entièrement relié par les arêtes d’orthogonalité possible, avec les 36 arêtes de compatibilité requises entre groupes. »
- **Hypothèse qui rend l’outil applicable** — Le recouvrement doit être traité entièrement avec les règles d’arrondi et de compilation prescrites. — ancrage : « Le théorème $N(6)=3$ dépend de l’exécution complète rapportée et des conditions de calcul, notamment les opérations binary64 arrondies au plus proche, sans contraction ni réassociation. »
- **Forme d’obstacle levé** — Exclure les deux groupes simultanément, pour toutes les phases d’une région. — ancrage : « L’absence de cette configuration exclut les deux bases dans toute la boule. »
- **Ce que l’outil ne donne pas** — Le certificat rationnel du second manuscrit donne cinq comme borne supérieure.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Combien de mesures peuvent être mutuellement imprévisibles ?

Préparer un système dans un vecteur d’une base et le mesurer dans une autre donne six issues. Les deux bases sont dites *mutuellement non biaisées* si chaque issue a probabilité $1/6$, quel que soit le vecteur préparé. La famille étudie le nombre maximal $N(6)$ de bases orthonormales complexes ayant cette propriété pour chaque paire. La dimension est fixée à six. Les phases des vecteurs, elles, parcourent un continuum.

**M1 donne le maximum.** Trois bases existent par produit tensoriel de bases en dimensions deux et trois. Pour deux vecteurs issus de bases différentes, les probabilités se multiplient et donnent $(1/2)(1/3)=1/6$ [M1, p. 5, lemme 1.2]. Pour exclure toute quatrième base, on fixe la première comme base de coordonnées. La seconde a alors pour colonnes celles de $H/\sqrt6$, où toutes les entrées de $H$ sont de module un et $HH^*=6I$. Le théorème couvre **toutes** ces matrices. La preuve recouvre leurs phases par des boules. Dans chacune, deux bases supplémentaires exigeraient deux groupes disjoints de six sommets, chacun entièrement relié par les arêtes d’orthogonalité possible, avec les 36 arêtes de compatibilité requises entre groupes. L’absence de cette configuration exclut les deux bases dans toute la boule. Une recherche interrompue au plafond laisse la boule à traiter [M1, p. 47, lemme 6.8 et p. 48, proposition 6.9].

Le théorème $N(6)=3$ dépend de l’exécution complète rapportée et des conditions de calcul, notamment les opérations binary64 arrondies au plus proche, sans contraction ni réassociation. Sur les 22 379 régions du premier passage final, 163 atteignent le plafond de recherche. Leur raffinement donne 1 127 régions, toutes traitées au passage suivant [M1, p. 3, théorème 1.1 et p. 53, tableau 1]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026.pdf)

**M2 établit une identité sur chaque matrice et une autre borne.** Pour $a$ à six coordonnées entières de somme nulle, $g_H(a)$ est la moyenne sur les six colonnes du produit de leurs entrées élevées aux puissances indiquées par $a$. Pour toute matrice de Hadamard complexe d’ordre six extérieure à la classe cubique de Tao et toute permutation des coordonnées de $(1,1,1,-1,-1,-1)$, cette moyenne est nulle. La classe exceptionnelle autorise permutations et changements de phase des lignes et des colonnes [M2, p. 1, équations (1)–(2) et p. 2, théorème 1.1]. M2 traite ensuite à part le cas d’une transition cubique dans une famille de sept bases. Dans le cas restant, six formes quadratiques positives auraient une somme pondérée strictement négative. Le certificat rationnel exclut ainsi sept bases. Le théorème de complétion de Weiner permettrait d’étendre six bases à sept, d’où $N(6)\leq5$ [M2, p. 2, théorème 1.2, p. 11, proposition 5.2 et p. 19, proposition 6.3]. Cette preuve exacte laisse à M1 l’exclusion de quatre. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Fourier-certificates-for-complex-Hadamard-matrices-of-order-six-September-24-2026/Exact-Fourier-certificates-for-complex-Hadamard-matrices-of-order-six-September-24-2026.pdf)

## Deux opérations réutilisables dans le laboratoire

**M1 et le témoin partagé du cycle 40.** Dans le lemme 6.7, deux vecteurs candidats doivent convenir à la *même* seconde base. Les deux contributions du déplacement tangent de cette base s’ajoutent **avant** la prise de norme dans (6.23). Accorder un déplacement propre à chaque vecteur élargirait le test et perdrait leurs annulations possibles [M1, p. 46, lemme 6.7]. Au laboratoire, deux liaisons isolément compatibles avec le chemin XOR imposent ensemble une condition supplémentaire sur ses ports. [Rapport du cycle 40](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md)

**Traduction et contrôle.** Dans le chemin, choisir le déplacement commun se traduit par choisir une seule valeur initiale $y_1$ pour les deux liaisons. Sur le mot public $0101$, le fil commun vaut $u=0$ et la première transition impose $y_2=y_1\mathbin{\oplus}1$. La liaison $u=y_1$ autorise donc $y_1=0$, la liaison $u=y_2$ autorise $y_1=1$, et les deux ensembles ont une intersection vide. J’ai essayé les 32 affectations privées des neuf variables du fichier après fixation des quatre bits publics. Il reste un prolongement pour chaque liaison isolée et zéro pour leur réunion. Le lemme de M1 explique ainsi la perte due à deux choix indépendants. Le calcul booléen du cycle fournit lui-même sa décision exacte, tandis que l’inégalité géométrique de M1 est une condition nécessaire. [Fichier du chemin à deux liaisons](../../../laboratoire/07_EXPERIMENTS/CYC-0040/chemin-deux-liaisons.cnf)

**M2 et le trio du cycle 32.** M2 emploie une même colonne aléatoire dans deux fonctions. En moyennant leur produit scalaire sur cette colonne, on obtient un moment à trois facteurs [M2, p. 16, lemme 6.1]. Sur le cercle du laboratoire, les deux formules à six lampes ont les mêmes nombres de violations simples et doubles. Notons $X_i(w)$ l’indicatrice de la violation de la règle $i$ sur le mot $w$. Prenons les deux fonctions $X_6 X_7$ et $X_8$. Leur produit scalaire, calculé sur les *mêmes* mots du cercle, compte exactement le trio de violations $6,7,8$. Cette entrée supplémentaire d’une matrice de Gram traduit le passage de deux fonctions test au comptage d’une intersection triple. Les relations de Fourier propres aux matrices de Hadamard n’interviennent pas dans ce comptage. [Preuve du cycle 32, §§ 3–4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

J’ai énuméré les 64 mots de six bits. Les 20 mots admissibles donnent 29 violations simples et 10 intersections doubles, comptées avec multiplicité, dans chaque formule. Le trio unique contient $001101$ dans la formule U et est vide dans S. L’inclusion-exclusion donne respectivement $20-29+10-1=0$ et $20-29+10-0=1$ modèle. Le seul modèle de S est $001001$. Cette traduction explique précisément quelle mesure distingue les deux entrées. Son calcul requiert d’accéder aux trois règles. Les comptes par paires seuls restent identiques. [Rapport du cycle 32](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md)

**Verdict.** M1 éclaire l’obligation de conserver un témoin commun lors d’une fusion. M2 fournit une façon de construire le comptage triple décisif du cycle 32. Ces deux appuis portent sur des étapes vérifiées des cycles cités et n’apportent aucune borne nouvelle pour SAT.

**Portée de la lecture.** Révision publique `3344da59991ed94f9ba711217b29c1d760badfa6`. Lecture ciblée des textes paginés, contre-lecture des exceptions et des issues indécises, et inspection à 200 dpi des passages de M1 aux pages PDF 3, 46 et 53, de M2 aux pages PDF 2, 16 et 19. J’ai également recalculé la borne supérieure de M2 (40), $(-613302797399911+179721388988719)/6480=-2007321335237/30<0$. Les contrôles locaux portent sur cette soustraction et les deux témoins booléens. L’exécution complète de M1 et le vérificateur rationnel de M2 restent ceux documentés par les auteurs. L’index Lean fourni ne répertorie aucun des deux titres. Cette lecture par un seul intervenant ne constitue pas un audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages d’emploi des manuscrits [M1 (références p. 74)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026/The-maximum-number-of-mutually-unbiased-bases-in-dimension-six-September-24-2026.pdf#page=74), [M2 (références p. 34)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Fourier-certificates-for-complex-Hadamard-matrices-of-order-six-September-24-2026/Exact-Fourier-certificates-for-complex-Hadamard-matrices-of-order-six-September-24-2026.pdf#page=34).

La [liste complète des 24 travaux](../../../laboratoire/02_LITERATURE/bases-non-biaisees-en-dimension-six-travaux-anterieurs.md) précise les emprunts de chaque manuscrit. Les étapes principales figurent ci-dessous.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Andreas Klappenecker et Martin Rötteler, *Constructions of mutually unbiased bases* | 2004 | Produit tensoriel de bases en dimensions deux et trois pour la borne inférieure. M1, p. 3 (réf. 16). | à verser |
| Nicholas J. Higham, *Accuracy and Stability of Numerical Algorithms* | 2002 | Accumulation des facteurs d’arrondi et soustraction exacte dans les estimations d’erreur. M1, p. 55–57 (réf. 11). | à verser |
| IEEE, *IEEE standard for floating-point arithmetic* | 2019 | Spécification des opérations flottantes sur laquelle repose le certificat. M1, p. 55 (réf. 12). | à verser |
| Philippe Jaming, Máté Matolcsi et Péter Móra, *The problem of mutually unbiased bases in dimension 6* | 2010 | Discrétisation des phases et tests nécessaires de compatibilité. M1, p. 6, 40 (réf. 14). | à verser |
| Philippe Jaming, Máté Matolcsi, Péter Móra, Ferenc Szöllősi et Mihály Weiner, *A generalized Pauli problem and an infinite family of MUB-triplets in dimension 6* | 2009 | Recouvrement fermé des phases et élimination de configurations incompatibles. M1, p. 6, 40 (réf. 15). | à verser |
| Sander Gribling et Sven Polak, *Mutually unbiased bases: polynomial optimization and symmetry* | 2024 | Organisation des moments par les symétries du problème. M2, p. 16, 18 (réf. 6). | à verser |
| Máté Matolcsi, Imre Z. Ruzsa et Mihály Weiner, *Systems of mutually unbiased Hadamard matrices containing real and complex matrices* | 2013 | Condition d’annulation et identités de caractères exploitées dans la dichotomie. M2, p. 4, 9–10 (réf. 15). | à verser |
| Mihály Weiner, *A gap for the maximum number of mutually unbiased bases* | 2013 | Complétion de six bases en sept, qui abaisse la borne supérieure à cinq. M2, p. 2 (réf. 24). | à verser |

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-266/README.md`](../../../fiches/openai-math-266/README.md)
