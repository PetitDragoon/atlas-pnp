---
aliases:
  - "Famille 272 · Un état intriqué dont on ne peut tirer de clé secrète"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-272/README.md"
---

# Famille 272 · Un état intriqué dont on ne peut tirer de clé secrète

Statut — Appui local à CYC-0028 pour certifier l’incompatibilité de deux parités après fixation des gardes.

Relevé — 2026-11-28

Mots-clés — intrication, distillation de clé, transposition partielle, carré de Mermin–Peres, parités gardées

Concepts — modele, uniforme, affine, verification, transfert
Repasse — 2026-12-02, GPT (repasse pilote) ; complément 2026-12-02, GPT (Fournit, Manque)

## Questions et réponses

**Deux personnes qui partagent un état intriqué peuvent-elles toujours en tirer un bit commun qui reste secret ?** Le manuscrit construit en dimension locale dix un état intriqué pour lequel toute tentative garde une erreur positive, quel que soit le nombre de copies. La ressemblance des états de l’adversaire en cas d’accord est contrainte par la probabilité de désaccord.

**Quels échanges le protocole de distillation autorise-t-il pour l’état de dimension locale dix ?** Les parties peuvent traiter toutes les copies et communiquer publiquement dans les deux sens. L’adversaire dispose de la purification et de toute la transcription. Malgré l’intrication, le taux de clé distillable est nul.

**Comment quatre équations de CYC-0028 donnent-elles une contradiction après fixation des gardes ?** En les additionnant modulo deux, chaque variable apparaît deux fois et disparaît, tandis que les membres droits totalisent un. On obtient 0 = 1.

## En mots simples

Deux personnes disposent d’autant de copies de leur état partagé qu’elles le souhaitent. Elles cherchent à obtenir un même bit dont un observateur de leurs échanges ne saurait rien. Si elles sont presque toujours d’accord, les informations de l’observateur dans les deux cas d’accord restent trop différentes. L’erreur ne peut donc pas devenir aussi petite qu’on le voudrait. Une preuve séparée montre que l’état partagé est bien intriqué.

## Ce qui a débloqué

- **Familles** — construction, contradiction
- **Sphère de départ** — information
- **Sphère d’accueil** — algèbre
- **Outil** — Écarter les vecteurs produits de l’image, puis comparer fidélité et désaccord dans les sorties classiques (M1, p. 7, 22 et 24). — ancrage : « Pour l’impossibilité de la clé, le manuscrit borne la ressemblance des états d’Ève dans les deux cas d’accord, 00 et 11, en fonction de la probabilité de désaccord. »
- **Hypothèse qui rend l’outil applicable** — L’état construit est la seule ressource privée commune et l’adversaire conserve une purification et les échanges (M1, p. 12–13). — ancrage : « L’entrée est la seule ressource privée partagée. »
- **Forme d’obstacle levé** — Exclure une clé même d’un bit pour toute quantité de copies tout en certifiant l’intrication (M1, p. 2 et 22). — ancrage : « Ces bornes deviennent incompatibles sous le seuil d’erreur de $1/5$. »
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat du manuscrit

Alice et Bob voudraient produire le même bit, uniformément aléatoire et indépendant de tout ce que sait Ève. L’unique manuscrit de la famille construit un état quantique intriqué explicite sur $\mathbb C^{10}\otimes\mathbb C^{10}$ pour lequel même un seul bit reste hors d’atteinte avec une erreur arbitrairement petite. Pour tout nombre de copies $n\geq1$, tout protocole admis produisant presque sûrement ses deux bits et toute loi idéale du registre d’Ève, la norme de trace de la différence entre sortie et cible vaut au moins $1/5$. Avec la convention usuelle de la demi-norme, la distance vaut donc au moins $1/10$. Chaque laboratoire peut traiter ensemble ses $n$ copies. Les échanges publics authentifiés sont à double sens, sans plafond uniforme de tours. L’entrée est la seule ressource privée partagée. Ève détient une purification initiale et toute la transcription publique, décisions d’arrêt comprises. Pour les processus dénombrables, la définition impose en outre la compatibilité des historiques et des sorties avec une référence intacte. Garder seulement le premier bit d’une clé plus longue ne peut augmenter l’erreur. Le taux asymptotique de clé distillable est donc nul. [M1, p. 2, théorème 1.1 et équation (1.1) ; p. 12–13, définition 4.1 ; p. 22, fin de la preuve du théorème 5.3]. [Manuscrit M1, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Entanglement-with-zero-distillable-secret-key-in-local-dimension-ten-September-27-2026/paper.pdf)

L’intrication et l’impossibilité de la clé ont deux preuves distinctes. Pour la première, l’état est la matrice de Choi normalisée d’une composition de deux applications complètement positives qui le restent après transposition en sortie (PPT). Un vecteur produit non nul dans son image donnerait deux polynômes quadratiques non nuls dont les zéros recouvrent vingt directions. Chacun peut s’annuler sur neuf directions au plus. Comme $9+9<20$, un tel vecteur est impossible, alors que l’image d’un état séparable en contient toujours un. Pour l’impossibilité de la clé, le manuscrit borne la ressemblance des états d’Ève dans les deux cas d’accord, 00 et 11, en fonction de la probabilité de désaccord. Ces bornes deviennent incompatibles sous le seuil d’erreur de $1/5$. Les deux applications en dimension dix peuvent différer et la construction n’impose pas la conservation de la trace. Un exemple distinct en dimension 21 donne un canal PPT préservant la trace dont le carré peut encore transmettre de l’intrication. [M1, p. 2, théorèmes 1.2–1.3 ; p. 7, lemme 2.3 ; p. 22, (5.9) ; p. 24, proposition 6.1 ; p. 28, proposition 7.2].

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit reprend ces travaux, dans la révision du dépôt citée par la fiche. [M1, bibliographie](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Entanglement-with-zero-distillable-secret-key-in-local-dimension-ten-September-27-2026/paper.pdf#page=49).

La [liste complète des 28 travaux](../../../laboratoire/02_LITERATURE/openai-math-272-travaux-anterieurs.md) précise le rôle de chacun. Les travaux ci-dessous portent les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| M1 [16] · M. Christandl, A. Müller-Hermes et M. M. Wolf, *When do composed maps become entanglement breaking?* | 2019 | § 2 et 8. L’identité transposée-adjointe représente la composition par un produit local. Une commutation de blocs réalise les deux applications dans un canal. | à verser |
| M1 [34] · P. Horodecki, *Separability criterion and inseparable mixed states with positive partial transposition* | 1997 | § 2, lemme 2.3. L’image d’un état séparable non nul doit contenir un vecteur produit. | à verser |
| M1 [36] · O. Kallenberg, *Foundations of Modern Probability* | 2002 | § 4. Les noyaux d’échantillonnage, les lois conditionnelles régulières et l’extension dénombrable rendent la factorisation valable sur les historiques infinis. | à verser |
| M1 [50] · R. T. Powers et E. Størmer, *Free states of the canonical anticommutation relations* | 1970 | § 5, lemme 5.2. L’inégalité de Powers–Størmer relie la fidélité des branches non normalisées à leur distance en norme de trace. | à verser |
| M1 [49] · A. O. Pittenger, *Unextendible product bases and the construction of inseparable states* | 2003 | § 6. La version non orthogonale du critère d’exclusion justifie l’emploi d’évaluations indépendantes. | à verser |
| M1 [43] · J. S. Milne, *Fields and Galois Theory* | 2022 | § 7. Les factorisations modulaires donnent les types de cycles et le critère de permutation force le groupe symétrique. | à verser |
| M1 [42] · N. D. Mermin, *Simple unified form for the major no-hidden-variables theorems* | 1990 | § 10, lemme 10.3. Les parités des lignes et colonnes du carré excluent des recouvrements tous strictement positifs. | à verser |

## Le lemme qui rejoint le laboratoire

**Dans M1.** Le carré de Mermin–Peres intervient dans la seconde construction, combinatoire, du théorème 10.5. Supposons qu’on choisisse un projecteur dans chacune de six mesures, trois lignes et trois colonnes. Si tous les recouvrements deux à deux ont une trace strictement positive, les signes affectés à une case par sa ligne et sa colonne doivent coïncider. En multipliant les trois contraintes de ligne, le produit des neuf signes vaut $+1$. Les contraintes de colonne imposent $-1$ au produit des mêmes neuf signes. Cette contradiction exclut le choix supposé. [M1, p. 41, lemme 10.3, (10.9)–(10.11) ; p. 43, théorème 10.5].

**Dans CYC-0028.** Sur le témoin de 1 605 clauses, la sonde fixe les deux gardes à zéro. Les clauses binaires imposent $x=y$ et $u\ne v$. Deux groupes de quatre clauses ternaires expriment respectivement $t=x\oplus y$ et $t=u\oplus v$. La sonde qui examine seulement le résidu binaire manque la conséquence $p\lor q$. [Rapport du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0028.md) · [Témoin DIMACS](../../../laboratoire/07_EXPERIMENTS/CYC-0028/tore-1605.cnf)

**Transfert vérifié sur ce témoin.** Écrire chaque signe sous la forme $(-1)^b$ transforme le produit des contraintes de M1 en addition modulo deux. Dans le fichier du cycle, les quatre équations à additionner ont pour membres gauches $x+y$, $u+v$, $x+y+t$ et $u+v+t$, et pour membres droits $0,1,0,0$. Chaque variable apparaît deux fois. La somme donne $0=1$. Les quatre lignes constituent ainsi un certificat d’incompatibilité sous $p=q=0$. Contrôle sur le fichier brut, avec les gardes 72 et 73 à zéro et le port 11 à un comme l’exige le pont : sur les 32 réglages des noms 74 à 78, huit satisfont le résidu binaire des gardes et aucun ne satisfait aussi les deux parités ternaires. Le certificat peut être vérifié une fois les équations identifiées. La découverte de parités sous un autre encodage et la certification des 251 retraits restent des opérations distinctes. [Construction des clauses](../../../laboratoire/03_EXPLORATION/TEAM_C/CYC-0028.md)

## Contre-lecture et portée

Le texte paginé et les images du PDF à 200 ppp des pages 2, 41 et 49 ont servi à vérifier les quantificateurs, le facteur deux de la distance et les signes des six contextes. En reconstruisant les 24 projecteurs à l’échelle entière $4h$ puis en énumérant les $4^6=4\,096$ choix, on retrouve, pour 1, 3, 5, 7 et 9 paires de recouvrement nul, respectivement 144, 1 344, 2 016, 576 et 16 choix, conformément à l’annexe B. Ce calcul contrôle le petit dispositif de parité. Le certificat arithmétique de la dimension dix et les matrices globales de la seconde construction n’ont pas été reproduits. L’index Lean fourni ne comporte pas d’entrée pour M1. La contre-lecture a été faite par le même lecteur, sans audit indépendant. [M1, p. 44–45, annexe A ; p. 49, annexe B].

**Verdict.** Le lemme 10.3 fournit un certificat booléen directement réutilisable pour le témoin qui échappe à la sonde de CYC-0028. Sa portée s’arrête à cette contradiction locale, déjà établie par le cycle.

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-272/README.md`](../../../fiches/openai-math-272/README.md)
