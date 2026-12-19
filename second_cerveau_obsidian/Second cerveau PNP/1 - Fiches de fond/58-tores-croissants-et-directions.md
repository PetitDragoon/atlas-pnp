---
aliases:
  - "Retrouver un tore de p² variables sous deux systèmes gardés croissants"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/58-tores-croissants-et-directions.md"
---

# Retrouver un tore de p² variables sous deux systèmes gardés croissants

Statut — CYC-0030 clos au niveau 3, résultat local audité pour la famille de CYC-0019 avec le pont et les gardes de CYC-0028.  
Relevé — 2026-11-28  
Mots-clés — autarcie, tore croissant, directions du tore, ancres forcées, pas parallèles, 2-SAT, sous-clause minimale, noyau d’incidence, variables fraîches, fraction retirée  
Concepts — affine, coupure, compression, verification, modele, barriere
Repasse — 2026-12-02, GPT (repasse complète, lot 7)

## Questions et réponses

**Quand les liens entre voisins permettent-ils de retrouver toute une grille périodique plutôt que des lignes séparées ?** On garde les déplacements des couches dont la condition extérieure peut être fausse. Les groupes retrouvés sont les translatés de l’espace engendré par ces déplacements. Deux directions indépendantes donnent toute la grille, tandis que des pas parallèles ne donnent que des droites.

**Quelles directions permettent de retrouver un tore entier depuis ses clauses de couche ?** Les classes rencontrant le domaine sont les translatés de l’espace engendré par les pas des couches dont l’ancre peut être fausse. Deux directions indépendantes engendrent le plan entier.

**Quel témoin fait échouer l’attribution de pas parallèles sur un tore 11 × 11 ?** Pour n = 3, les huit pas des ancres non forcées peuvent être horizontaux et les deux autres verticaux. La règle propose onze droites qui échouent au contrôle signé, tandis que le domaine entier certifie 1 211 occurrences.

## En mots simples

Dans une grille périodique, certaines clauses relient des sites voisins dans des directions différentes. Si un terme extérieur est toujours vrai, une recherche qui raccourcit la clause peut perdre la direction correspondante. Avec deux directions indépendantes parmi celles qui restent, on atteint tous les sites. Si tous les déplacements restants sont parallèles, on ne retrouve que des lignes séparées. Conserver la clause entière lorsqu’un de ses termes est forcé permet de garder toutes les directions dans cette construction.

## Ce qui a débloqué

- **Familles** — algébrisation, invariants
- **Sphère de départ** — logique et preuve
- **Transformation** — Décrire les groupes de coordonnées retrouvés par les déplacements encore présents dans la grille.
- **Sphère d’accueil** — algèbre
- **Outil** — Prendre l’espace engendré par les pas des couches dont l’ancre peut être fausse et en lire les translatés. — ancrage : « Les classes rencontrant le domaine sont les translatés de l’espace engendré par les pas des couches dont l’ancre peut être fausse. »
- **Hypothèse qui rend l’outil applicable** — Dans l’attribution du générateur, les deux premières couches non forcées apportent deux pas indépendants. — ancrage : « Le générateur attribue deux pas indépendants aux deux premières données, toutes deux non forcées, d'où U de dimension deux. »
- **Forme d’obstacle levé** — Il fallait savoir quand les déplacements relient le plan entier. — ancrage : « Deux directions indépendantes engendrent le plan entier. »
- **Ce que l’outil ne donne pas** — Même lorsque le groupe est retrouvé, la part des occurrences retirées peut décroître avec la taille du fichier.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Le générateur de CYC-0019 construit une grille de p² noms et une couche de clauses par ancien nom de la chaîne à n entrées. Une clause de couche a la forme L ∨ ¬h_z ∨ h_{z+s}, pour un pas s et un littéral d'ancrage L. Ajouter deux systèmes binaires sur un même alphabet frais, chacun satisfaisable mais incompatibles ensemble, gardés par u et v, puis le pont u ∨ v ∨ h. La règle de CYC-0028 retrouve le domaine H parmi ses candidats depuis les seules clauses du fichier entier, pour tous les paramètres du générateur. Cela vaut en brut et en masquant les binaires des portes et de la clique comme dans CYC-0021. [Construction d'origine](../../../laboratoire/07_EXPERIMENTS/CYC-0019/par_litteral.md) · [Preuve uniforme](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0030.md)

**Ce qui remplace les 71 noms.** La clique autorise au plus une entrée fausse. Les portes imposent alors exactement les sorties OU d'indice pair, ainsi que la garde de la chaîne quand n est impair. Les sondes apprennent ces unités par propagation une fois les binaires d'origine disponibles. Dans le masque, chaque binaire est réapprise dès le premier tour. Les deux valeurs constantes sur H prolongent chaque contexte extérieur admissible et une même affectation extérieure laisse H entièrement libre. Ces propriétés donnent le comportement de toutes les clauses de couche sans énumérer les paires extérieures. [Inventaire indépendant des ancres](../../../laboratoire/07_EXPERIMENTS/CYC-0030/ancres.json)

**Critère pour la règle inchangée.** Ses sous-clauses minimales gardent les couches dont l'ancre peut être fausse. Appelons U l'espace des directions engendrées par leurs pas dans le plan modulo p. Les classes de coordonnées qui rencontrent H sont exactement les ensembles z+U. Une orbite de longueur impaire impose l'égalité des coordonnées le long de son pas. L'indicatrice de chaque ensemble z+U le sépare des autres. Le générateur attribue deux pas indépendants aux deux premières données, toutes deux non forcées, d'où U de dimension deux. Une droite a seulement p−1 pas non nuls. Pour que toutes les attributions permises réussissent, il faut et il suffit que 4n−2−⌈n/2⌉ ≥ p. [Preuve du seuil](../../../laboratoire/01_PROBLEM/cycle-0030/seuil-directions.md)

**Témoin dans la liberté d'attribution du texte.** Avec n=3 et p=11, attribuer les huit pas (j,0), de j=1 à 8, aux ancres non forcées, et (0,1), (0,2) aux deux ancres forcées. La règle propose onze droites de onze noms. Chaque droite échoue au contrôle signé sur les arcs verticaux. Le domaine entier fourni après coup vérifie encore 1 211 occurrences. Une variante conserve la clause entière dans la matrice dès qu'un de ses littéraux est acquis comme unité. Les autres clauses utilisent toujours les sous-clauses minimales. Elle conserve toutes les directions et réduit toujours le pont à u ∨ v. Elle retrouve ainsi H pour toute attribution des pas autorisée par le texte. [DIMACS adverse à télécharger](../../../laboratoire/07_EXPERIMENTS/CYC-0030/tore-11x11-pas-paralleles.cnf) · [Comparaison des règles sur les mêmes fichiers](../../../laboratoire/07_EXPERIMENTS/CYC-0030/directions.json) · [Code de la variante](../../../laboratoire/07_EXPERIMENTS/CYC-0030/directions.py)

**Part du fichier entier.** Poser q=p², d=4n−2, K=d+q+1 et g=|A|+|B| en occurrences. Le certificat signé de H porte sur dq+1 occurrences, vérifiées sur les clauses brutes et dans leur ordre. Le dénominateur vaut dq+9n−8+K(K−1)/2+g+1 en brut et dq+21n−17+K²+g+1 en masqué. Avec (n,p)=(5,11) et douze clauses dans chaque système gardé, les fractions mesurées sont 2 179/11 970 et 2 179/21 891. La proportion peut tendre vers zéro même quand les deux systèmes gardés et le domaine grandissent. Les suprema sont respectivement 1/3 et 1/5. [Expériences](../../../laboratoire/07_EXPERIMENTS/CYC-0030/experience.md) · [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md)

**Clôture du 28 novembre 2026.** Le contrôle de référence par comptage a été rejoué sur les vingt présentations archivées et sur le tore à pas parallèles avec l'ajout impliqué x₄ ∨ h₁₁. Les mesures ultérieures portent sur la décision d'un mot du bord. [[1 - Fiches de fond/59-cloture-tores-comptage-signe|Résultats de clôture]]

## Liaisons

- remplace : [[1 - Fiches de fond/57-sondes-binaires-et-gardes-fraiches|Découvrir les 25 auxiliaires du tore sous deux systèmes binaires gardés]] (remplace les vérifications à 71 noms utilisées dans)
- prolonge : [[1 - Fiches de fond/53-autarcies-privees-et-parite|Retrouver les variables qui masquent une parité]] (généralise les tores à domaine fourni étudiés dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/58-tores-croissants-et-directions.md`](../../../fiches/58-tores-croissants-et-directions.md)
