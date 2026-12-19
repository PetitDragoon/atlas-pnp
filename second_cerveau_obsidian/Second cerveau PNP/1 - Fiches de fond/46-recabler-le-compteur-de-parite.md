---
aliases:
  - "Le compteur recâblé échappe au repérage"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/46-recabler-le-compteur-de-parite.md"
---

# Le compteur recâblé échappe au repérage

Statut — Contre-exemple fini reproduit avec relecture indépendante, en suivi de CYC-0013  
Relevé — 2026-11-28  
Mots-clés — SAT, câblage, parité gardée, faux négatif, portes logiques, recherche à l’aveugle  
Concepts — verification, modele, coupure
Repasse — 2026-12-02, GPT (repasse complète, lot 6)

## Questions et réponses

**Pourquoi un compteur devient-il introuvable quand deux fils échangent leurs rôles alors que les données autorisées restent les mêmes ?** Le repérage cherche la garde sur la sortie du dernier étage. Après l’échange, cette garde se trouve sur une entrée et le sélecteur ne propose plus le bloc. Si on lui fournit les clauses et les ports, le vérificateur retrouve la règle dans les vingt-quatre cas.

**Quel recâblage masque un compteur XOR à un sélecteur qui identifie la sortie des portes ?** Dans le second étage seulement, échanger C et q remplace q = p ⊕ C par C = p ⊕ q. La garde porte toujours sur q et la relation projetée reste identique.

**Quel contrôle sépare un échec de localisation d’une erreur de vérification après recâblage ?** À l’aveugle, le sélecteur ne propose aucun des 24 blocs recâblés. En lui fournissant le bloc et ses ports, le vérificateur retrouve la règle exacte dans les 24 cas.

## En mots simples

On échange deux fils à l’intérieur du dernier étage d’un compteur. Les choix autorisés sur les fils visibles restent les mêmes. Le programme cherche pourtant le fil de commande à un endroit précis et ne propose plus aucun bloc. Quand on lui indique le bloc à vérifier, il retrouve la règle dans tous les cas testés. La difficulté se situe donc dans la recherche des clauses.

## Ce qui manquait

Le sélecteur exigeait que la garde porte sur la sortie du dernier étage. L’échange de deux fils y préserve la parité, mais place la garde sur une entrée. Sur les vingt-quatre paires, le sélecteur ne propose aucun bloc recâblé et la vérification guidée réussit chaque fois.

- Familles : transformation · sphère de départ : complexité et algorithmes · sphère visée : complexité et algorithmes

## Résultat

Le [[1 - Fiches de fond/45-reperer-le-bloc-cache|détecteur de la fiche 45]] retrouve deux étages de parité et cherche la garde sur la sortie du second. Nous avons testé le même exécutable Python de recherche sur les graines 0 à 23 de cette fiche. L’empreinte SHA-256 du fichier source du sélecteur est `7a265b5fdcc967c9150dd4c7f8f353f416275dcbfe32cc255f24e9f78f055a1a`. La priorité de cet essai était d’isoler l’effet du câblage sur un témoin déjà repéré. Une relecture indépendante a été demandée et réalisée.

## Modification du circuit

Les ports visibles sont les données A, B, C et la garde G. Le premier étage calcule toujours p = A ⊕ B. Dans le second, les neuf clauses qui réalisaient q = p ⊕ C réalisent à présent C = p ⊕ q. Pour y parvenir, on échange C et q dans cet étage uniquement. Sept clauses changent, deux restent identiques. La garde G ∨ ¬q demeure en place. Les deux équations expriment la même relation entre p, C et q. Quand G = 0, q doit valoir zéro et C doit donc être égal à A ⊕ B. Quand G = 1, toute donnée est possible et q est déterminé par p et C.

Chaque paire de formules conserve les 19 positions du bloc, les 55 clauses extérieures, les noms anonymisés, les changements de signe et l’ordre des littéraux. Le sélecteur reçoit les 74 clauses, sans le découpage ni les ports. Le contrôle guidé emploie ensuite le découpage et les quatre ports du corrigé. [Banc reproductible](../../../experiences/essai_compteur_recable.py) · [Témoin recâblé, graine 0](../../../laboratoire/07_EXPERIMENTS/RESULTS/compteur-recable-graine-0.cnf) · [Témoin d’origine apparié](../../../laboratoire/07_EXPERIMENTS/RESULTS/bloc-cache-graine-0.cnf)

## Mesures

| Épreuve sur 24 décors appariés | Câblage d’origine | Câblage modifié |
|---|---:|---:|
| Bloc et rôle signé retrouvés à l’aveugle | 24 | 0 |
| Blocs proposés avant vérification | 24 | 0 |
| Règle exacte retrouvée quand le bloc et ses ports sont fournis | 24 | 24 |
| Réglages visibles vérifiés par énumération | 384 | 384 |

Pour chaque bloc, le banc énumère les 1 024 affectations sur dix variables et compare le résultat aux seize réglages visibles. Le relecteur a reconstruit le deuxième étage séparément et reproduit les verdicts. Avant anonymisation, les seuls réglages rejetés dans l’ordre A, B, C, G sont 0010, 0100, 1000 et 1110. Chacun des douze autres possède une extension privée unique dans les deux câblages. [Compteurs enregistrés](../../../laboratoire/07_EXPERIMENTS/RESULTS/compteur-recable-mesures.json)

Le sélecteur cherche une garde attachée à la sortie du dernier étage et compte les entrées extérieures du circuit parmi les ports de données. Dans le nouveau montage, la garde porte sur q, devenu une entrée, et la sortie C est visible. L’échec survient avant la vérification de parité. Il concerne ce sélecteur et ce recâblage. Un repérage qui essaierait plusieurs orientations d’une même relation XOR pourrait être réévalué avec cette paire.

Depuis la racine du projet, `python3 -B experiences/essai_compteur_recable.py` reproduit les compteurs. L’option `--dimacs 0` restitue la formule aveugle archivée.

## Liaisons

- éprouve : [[1 - Fiches de fond/45-reperer-le-bloc-cache|Retrouver les 19 clauses après avoir changé leur décor]] (éprouve sur un câblage équivalent le sélecteur figé dans)

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Fiche d'origine, qui fait foi : [`fiches/46-recabler-le-compteur-de-parite.md`](../../../fiches/46-recabler-le-compteur-de-parite.md)
