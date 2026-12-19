---
aliases:
  - "Découvrir les 25 auxiliaires du tore sous deux systèmes binaires gardés"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/57-sondes-binaires-et-gardes-fraiches.md"
---

# Découvrir les 25 auxiliaires du tore sous deux systèmes binaires gardés

Statut — CYC-0028 clos au niveau 3, preuve mathématique auditée de la découverte et de la certification sur une famille croissante.  
Relevé — 2026-11-28  
Mots-clés — autarcie, variables fraîches, 2-SAT, résidu binaire, sonde, sous-clause minimale, tore, noyau d’incidence, renommage signé, 1597 clauses, 1605 clauses, algébrisation, logique  
Concepts — affine, coupure, compression, verification, modele, barriere
Repasse — 2026-11-29, Claude (agent de repasse 1) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**Comment retrouver, à partir des seules clauses, un groupe de variables auxiliaires quand on greffe à la formule deux systèmes de contraintes nouveaux, chacun satisfaisable mais incompatibles ensemble ?** Il faut d’abord apprendre que l’une des deux variables de garde est vraie : les nier toutes deux fait apparaître ensemble les deux systèmes, dont le conflit se lit sur les clauses à deux littéraux. Après saturation, chaque ancienne clause rencontre le groupe en zéro ou deux variables, et l’indicatrice du groupe appartient au noyau sur le corps à deux éléments. Des cycles impairs obligent ses coordonnées à être égales, ce qui la distingue de tous les autres noms.

**Sous quelles conditions deux gardes fraîches permettent-elles de récupérer une autarcie du tore ?** Les systèmes A et B de largeur deux sur l’alphabet frais doivent être chacun satisfaisables et incompatibles ensemble. Nier les gardes expose leur conflit 2-SAT et fait apprendre p ∨ q, ce qui neutralise le pont vers H.

**Quand la sonde binaire manque-t-elle la conséquence p ∨ q ?** Sur le témoin de 1 605 clauses, mettre p et q à zéro impose deux valeurs opposées à une sortie de parité, mais les clauses binaires résiduelles sont compatibles. Le conflit échappe à la sonde jusqu’au point fixe.

## En mots simples

On cherche à retrouver, à partir des seules clauses d’une formule, un petit groupe de variables qui sert de relais. Quand on greffe à la formule deux systèmes de contraintes nouveaux, chacun possible seul mais impossibles ensemble, ce groupe se cache derrière des clauses qui le relient aux nouveaux systèmes. Le détecteur le retrouve s’il apprend d’abord qu’une des deux gardes doit être vraie, ce qui demande de voir le conflit entre les deux systèmes. Ce conflit se voit quand il apparaît déjà parmi les contraintes à deux variables. Quand il n’apparaît qu’après d’autres déductions, le sondage ne le voit pas et le groupe se fond dans le reste.

## Ce qui a débloqué

- **Familles** — algébrisation, logique
- **Sphère de départ** — complexité et algorithmes (découverte d’autarcie dans une CNF)
- **Transformation** — apprendre d’abord p ∨ q par le conflit des gardes, puis lire H comme l’indicatrice d’un vecteur du noyau de la matrice d’incidence sur le corps à deux éléments.
- **Sphère d’accueil** — logique et preuve (apprentissage par graphe d’implications), algèbre (noyau sur le corps à deux éléments)
- **Outil** — contrôle exact du graphe d’implications de la 2-CNF résiduelle ; minimalité des sous-clauses ; deux couches de cycles impairs du tore qui obligent les 25 coordonnées à être égales. — ancrage : « Après propagation, soit le conflit est déjà trouvé, soit leurs clauses restantes forment une 2-CNF incompatible. Un contrôle exact du graphe d'implications apprend p ∨ q dès le premier tour. »
- **Hypothèse qui rend l’outil applicable** — A et B de largeur au plus deux, chacun satisfaisable, de conjonction incompatible ; la contradiction est déjà visible dans le résidu de largeur au plus deux. — ancrage : « Si A et B sont deux formules de largeur au plus deux, chacune satisfaisable, dont la conjonction est incompatible, le détecteur retrouve H **parmi les candidats** depuis les seules clauses. »
- **Forme d’obstacle levé** — il fallait apprendre la clause qui neutralise le pont vers le groupe caché, alors qu’on savait seulement sonder des conséquences dans le résidu binaire. — ancrage : « Nier les gardes expose leur conflit 2-SAT et fait apprendre p ∨ q, ce qui neutralise le pont vers H. »
- **Ce que l’outil ne donne pas** — sur le témoin de 1 605 clauses, deux parités ternaires partagent une sortie, la sonde manque p ∨ q jusqu’au point fixe et H n’est pas découvert ; avec des unités répétées, une autre classe peut aussi disposer d’un certificat valide.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Soit F le tore de 1 592 clauses, H ses 25 auxiliaires, p et q deux gardes fraîches et W un alphabet frais commun de taille arbitraire. À F ajouter p ∨ C pour chaque clause de A, q ∨ D pour chaque clause de B, puis p ∨ q ∨ h avec h dans H. Si A et B sont deux formules de largeur au plus deux, chacune satisfaisable, dont la conjonction est incompatible, le détecteur retrouve H **parmi les candidats** depuis les seules clauses. Son certificat couvre les 250 occurrences anciennes touchées et le pont. Avec des unités répétées, une autre classe peut également disposer d'un certificat valide. Le tore de référence reste fixe pendant que les systèmes frais grandissent. [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0028.md) · [Règle](../../../laboratoire/01_PROBLEM/cycle-0028/regle.md)

**Apprentissage.** Nier les deux littéraux du pont fait apparaître A et B ensemble. Après propagation, soit le conflit est déjà trouvé, soit leurs clauses restantes forment une 2-CNF incompatible. Un contrôle exact du graphe d'implications apprend p ∨ q dès le premier tour. Les deux systèmes disposent chacun d'un modèle. Les gardes peuvent donc prendre 01, 10 et 11 avec n'importe quel modèle du tore. Les sous-clauses concurrentes du pont contenant h ont chacune un contre-modèle.

**Découverte après saturation.** Chaque ancienne occurrence touchant H avait deux noms de H. Si une de ses paires mixtes est acquise, son littéral extérieur est déjà impliqué et acquis comme unité, donc la paire disparaît par minimalité. Dans la matrice finale, chaque ligne rencontre H en zéro ou deux noms. L'indicatrice de H appartient ainsi au noyau sur le corps à deux éléments. Deux couches de cycles impairs du tore y obligent les 25 coordonnées à être égales. L'indicatrice les distingue de tous les autres noms. Le vérificateur revient ensuite à chaque occurrence signée d'origine. Avec s ≤ 2n + 3m sondes éligibles sur n noms actifs et m clauses normalisées, il fait au plus s(s+1) sondes de coût linéaire après indexation. L'élimination et la certification restent polynomiales. [Faits finis du tore](../../../laboratoire/07_EXPERIMENTS/CYC-0025/alphabet.md) · [Deux lemmes Lean](../../../laboratoire/06_LEAN/CYC-0028/formalisation.md)

| Occurrences dans le DIMACS | H découvert | Retraits bruts sur H |
|---:|---|---:|
| 1 594, deux clauses impliquées | Oui | 252 |
| 1 596, deux gardes sans pont | Oui | 250 |
| 1 597, deux gardes avec pont | Oui | 251 |
| 1 605, deux parités ternaires partageant une sortie | Non | 251, H fourni après l'essai |

Dans les quatre cas et sous deux renommages signés, les seize affectations des ports donnent 12 mots admis au bloc et 4 sur l'entier, avant comme après retrait. Sur le témoin de 1 605 clauses, p=q=0 impose deux valeurs opposées à une sortie de parité, mais les binaires résiduelles sont compatibles. La sonde manque la conséquence p ∨ q jusqu'au point fixe. La ternaire du pont coupe alors H en un seul nom et fait sortir son indicatrice du noyau. L'hypothèse structurelle qui manque est une contradiction déjà visible dans le résidu de largeur au plus deux. [Relevés positifs](../../../laboratoire/07_EXPERIMENTS/CYC-0028/campagne.json) · [Adversaire et certificats fournis](../../../laboratoire/07_EXPERIMENTS/CYC-0028/adverse.json) · [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0028.md)

## Liaisons

- résout : [[1 - Fiches de fond/56-autarcie-du-tore-sous-clauses-impliquees|Retrouver les auxiliaires du tore malgré plusieurs clauses impliquées]] (retrouve le domaine du témoin à 1 597 clauses conservé dans)
- s'appuie sur : [[1 - Fiches de fond/28-supports-sat-par-resolution|Comprimer les états prolongeables de SAT par résolution binaire]] (utilise la décision exacte des résidus de largeur au plus deux étudiés dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/57-sondes-binaires-et-gardes-fraiches.md`](../../../fiches/57-sondes-binaires-et-gardes-fraiches.md)
