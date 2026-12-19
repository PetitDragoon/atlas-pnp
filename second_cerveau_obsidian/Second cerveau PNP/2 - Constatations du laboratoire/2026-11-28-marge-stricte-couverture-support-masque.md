---
aliases:
  - "Quel lecteur pourrait faire échouer la marge stricte de C-411 ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-marge-stricte-couverture-support-masque.md"
---

# Quel lecteur pourrait faire échouer la marge stricte de C-411 ?

Statut — Réduction exacte à une couverture du support et bornes inconditionnelles pour deux sous-classes. La densité minimale au budget ordinaire entier reste ouverte.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, C-411, C-412, marge stricte, support projeté, erreur unilatérale, profondeur affine, degré algébrique, fonctions pseudo-aléatoires, portes-oracles locales  
Concepts — borne, modele, transfert, barriere, meta
Repasse — 2026-12-02, GPT (repasse complète, lot 12)

## Questions et réponses

**Un circuit de taille limitée peut-il accepter toutes les tables imposées tout en acceptant une fraction assez petite des tables possibles ?** Pour les paramètres fixés et les longueurs assez grandes, manquer une seule table du support ferait déjà dépasser le seuil d’erreur. Parmi les circuits qui les acceptent toutes, seules restent à examiner les couvertures de profondeur affine et de degré suffisamment élevés. Leur densité minimale au budget ordinaire reste inconnue.

**Comment la profondeur affine et le degré bornent-ils la densité d’une couverture ?** Si le support contient tous les mots de poids au plus h, une couverture de profondeur affine d a une densité d’au moins 2^−max(0,d−h). Indépendamment, un côté non vide de degré algébrique e a une densité d’au moins 2^−e.

**La couverture construite avec une porte-oracle tranche-t-elle le cas des circuits ordinaires ?** La porte-oracle reconnaît le support projeté sur K bits avec une densité inférieure au seuil. Le coût d’une telle couverture en portes ordinaires reste inconnu.

## En mots simples

Un circuit doit accepter toutes les tables qu’une source peut produire et très peu des autres. Chacune des tables imposées pèse déjà assez lourd pour qu’un seul oubli fasse dépasser le seuil d’erreur. Or la source produit aussi tous les mots qui contiennent peu de bits égaux à un. Cette propriété force certains circuits à accepter trop de mots. Il reste à déterminer ce que peuvent faire les autres circuits avec le même nombre de portes.

## Ce qui a débloqué

- **Familles** — réduction, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Utiliser la masse perdue sur un seul point pour ramener le problème à la densité des couvertures. — ancrage : « Dans les deux orientations d’un DAG, omettre un point de S suffit donc pour avoir une somme d’erreurs supérieure à δ. »
- **Hypothèse qui rend l’outil applicable** — La masse minimale d’un point dépasse le seuil aux longueurs suffisamment grandes. — ancrage : « Chaque point du support a masse au moins 1/A et Aδ<1 à toute longueur assez grande. »
- **Forme d’obstacle levé** — Circonscrire les couvertures encore possibles par deux conditions nécessaires sur leur profondeur et leur degré. — ancrage : « Il reste donc les couvertures dont d≥K−log₂ V+h et e≥K−log₂ V. »
- **Ce que l’outil ne donne pas** — Le coût ordinaire de la couverture très peu dense réalisée avec une porte d’appartenance demeure inconnu.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

Fixer c=10, puis γ=β/2 pour 0<β≤1/4 avant de faire croître n. Écrire S=supp η, M=|E_m^(n)|, A=2^binom(n,2) M, V=|E_b^(k)|, K=2^⌈n/2⌉ et δ=V/2^K. Chaque point du support a masse au moins 1/A et Aδ<1 à toute longueur assez grande. Dans les deux orientations d’un DAG, omettre un point de S suffit donc pour avoir une somme d’erreurs supérieure à δ. La question restante est exactement de savoir si tout côté d’un DAG B₂ d’au plus n2ⁿ portes contenant S a une densité uniforme strictement supérieure à δ. La densité du support seul est 2^(−r+Θ(2^(γn))) à paramètres fixés, pour r=2ⁿ−n−1. [Démonstration de CYC-0063](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0063.md)

En partageant les indicatrices sur des blocs de variables du producteur, S contient tous les mots d’une boule de Hamming de rayon h=Θ_γ(m). Ces mots rencontrent toute cellule d’au plus h équations affines compatibles de rang indépendant. Une couverture par un lecteur de profondeur de décision affine d a alors une densité d’au moins 2^−max(0,d−h). Si le lecteur a q portes non affines dans son cône de sortie, alors d≤q+1. Le degré algébrique e donne séparément une densité d’au moins 2^−e pour un côté non vide. Il reste donc les couvertures dont d≥K−log₂ V+h et e≥K−log₂ V. Une seule porte d’appartenance au support projeté sur K bits donne une couverture de densité strictement inférieure à δ dans le modèle à oracles. Le coût d’un DAG ordinaire pour cette couverture est inconnu. [Confrontation des trois rapports](../../../laboratoire/01_PROBLEM/cycle-0063/confrontation.md)

Deux hypothèses donnent des issues opposées. Sous l’existence de fonctions pseudo-aléatoires sûres contre les circuits non uniformes de taille polynomiale en leur paramètre de sécurité, la marge vaut au moins 1/|E_m^(n)| à toute longueur assez grande. Pour chaque masque, une petite couverture qui n’omettait aucune fonction donnerait un distingueur lisant une table entière de longueur polynomiale dans ce paramètre. Dans l’autre sens, un test court ordinaire qui accepte tous les producteurs assez petits et au plus une table uniforme sur deux suffit par conjonction sur K faces disjointes. L’indépendance uniforme entre ces faces donne une densité au plus 2^−K. Cette voie adverse fonctionnerait si MCSP exact avait des circuits polynomiaux. Les deux implications sont conditionnelles. [Démonstration et hypothèses](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0063.md)

Le cycle est clos au niveau 3 pour les résultats de délimitation et les implications conditionnelles. [C-414, hypothèse ouverte](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-414) · [C-415 à C-420, résultats et portée](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-415) · [Audit](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0063-audit.md)

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-gap-mcsp-restriction-entre-longueurs|Une sous-table permet-elle de franchir le plafond de C-091 ?]] (précise la première inégalité ouverte après le transfert conditionnel de)
- prolonge : [[1 - Fiches de fond/30-certificats-affines-gap-mcsp|Une borne presque linéaire pour les portes non affines de Gap-MCSP]] (prolonge le certificat affine par un rayon de mots de faible poids dans le support masqué étudié à partir de)
- compare : [[1 - Fiches de fond/03-preuves-naturelles|Pourquoi une propriété fréquente des tables de vérité peut échouer]] (compare la condition cryptographique explicite à la barrière des propriétés naturelles de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-marge-stricte-couverture-support-masque.md`](../../../fiches/2026-11-28-marge-stricte-couverture-support-masque.md)
