---
aliases:
  - "Retrouver le compteur quand plusieurs fils servent au décor"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-plusieurs-fils-du-compteur.md"
---

# Retrouver le compteur quand plusieurs fils servent au décor

Statut — Expérience reproduite sur le montage à deux liaisons, avec contre-vérification indépendante  
Relevé — 2026-11-28  
Mots-clés — SAT, parité gardée, fils partagés, projection, lampes, localisation  
Concepts — coupure, compression, verification, modele
Repasse — 2026-12-02, GPT (repasse complète, lot 13)

## Questions et réponses

**Comment savoir si plusieurs contraintes extérieures peuvent être satisfaites par un même choix des variables cachées ?** On fixe les valeurs aux quatre ports du bloc et on relève les états intérieurs qui peuvent se produire ensemble. À chaque état correspond une liste de conditions extérieures. Il suffit que l’une des listes soit satisfaite en entier.

**Comment projeter un compteur lorsque deux fils intérieurs alimentent aussi le décor ?** Pour chaque réglage des quatre ports, on énumère les états des prises intérieures réalisables ensemble. Chaque état impose des littéraux extérieurs via ses liaisons. L’union des listes compatibles conserve un même témoin pour toutes les liaisons.

**Quelle promesse borne le nombre d’états de prises à examiner par réglage ?** Le bloc doit avoir au plus six variables intérieures connexes et quatre ports, avec des liaisons binaires et aucun autre usage des privés. Cela laisse au plus 64 états de prises, même si le nombre de liaisons extérieures croît.

## En mots simples

Deux choix peuvent être possibles séparément et incompatibles dès qu’on les impose ensemble. La difficulté vient des fils cachés dont dépendent les deux choix. Pour chaque état possible de ces fils, on écrit tout ce qu’il impose à l’extérieur. Une configuration est permise si elle remplit en entier au moins une des listes ainsi obtenues.

## Ce qui a débloqué

- **Familles** — décomposition, local-global
- **Sphère de départ** — logique et preuve
- **Transformation** — Remplacer le bloc caché par une union de listes de conditions sur son bord.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Énumérer conjointement les états des prises à valeurs des ports fixées. — ancrage : « Pour un réglage des quatre ports, le programme considère les états des prises intérieures **réalisables ensemble**. »
- **Hypothèse qui rend l’outil applicable** — Le bloc a quatre ports et au plus six fils intérieurs connexes. Ses liaisons sont binaires et le décor accède aux variables intérieures uniquement par ces liaisons. — ancrage : « Le bloc doit avoir au plus six variables intérieures connexes et quatre ports, avec des liaisons binaires et aucun autre usage des privés. »
- **Forme d’obstacle levé** — Les conditions extérieures admises simultanément ont un même témoin intérieur. — ancrage : « Dans un sens, le même témoin intérieur satisfait alors toutes les liaisons. »
- **Ce que l’outil ne donne pas** — Le résumé dit si un prolongement existe. Il en perd la multiplicité.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Le [[2 - Constatations du laboratoire/2026-11-28-un-fil-du-compteur-sert-au-decor|détecteur à une liaison]] échouait sur le compteur recâblé dès que deux de ses fils intérieurs servaient au décor. Ce complément expérimental à CYC-0014 reprend les 76 clauses exactes de cet échec.

## Solution sur le montage qui bloquait

À partir des seules clauses, le nouveau programme retrouve le bloc de 19 clauses. Les ports sont 1, 8, 21 et 28. Quand l'interrupteur 21 vaut 0, un nombre impair des trois autres vaut 1. Les liaisons ajoutées portent les numéros 42 et 55 en comptant à partir de 1. Elles contiennent respectivement (¬14 ou ¬24) et (2 ou ¬12).

Sur les quatre ports et les deux lampes extérieures 12 et 24, le compteur avec ses liaisons autorise 36 réglages. Si l'on oublie les deux liaisons, on en autorise 48. Sur ce montage particulier, examiner chaque lampe conditionnellement aux quatre ports suffit aussi à retrouver les 36. Le montage suivant montre où ce raccourci échoue.

Pour satisfaire les **76 clauses de la formule entière**, on peut allumer les variables **5, 7, 10, 14, 18, 20, 25, 28, 29, 31 et 33** et éteindre toutes les autres. Le banc vérifie directement chaque clause avec ce réglage.

## Deux lampes possibles séparément

Un compteur contient deux voyants intérieurs U et V dont un seul est allumé à la fois. Les deux états 01 et 10 sont possibles pour chacun des 12 réglages autorisés des quatre ports. Quand U est éteint, la lampe gauche doit s'allumer. Quand V est éteint, la lampe droite doit s'allumer. La formule entière laisse donc trois possibilités.

| Lampe gauche | Lampe droite | Réalisable |
|---|---|---|
| Éteinte | Éteinte | Non |
| Allumée | Éteinte | Oui |
| Éteinte | Allumée | Oui |
| Allumée | Allumée | Oui |

Chaque lampe prise isolément peut s'éteindre. Associer ces deux permissions ferait passer 12 réglages impossibles. L'énumération de la formule entière et le résumé calculé vérifient les mêmes 36 réglages. Sur ce témoin, le détecteur signale 20 découpages locaux, dont le bloc construit pour l'expérience.

## Recherche et calcul des réglages

Le programme essaie de petits intérieurs connexes et quatre ports. Tout voisin joint à l'intérieur par une clause qui ne peut pas servir de dérivation binaire doit être un port. Une fois les ports choisis, les clauses qui relient un fil intérieur à une borne extérieure se déduisent toutes ensemble. Les quatre ports et chaque borne extérieure doivent également figurer dans le décor. Le programme vérifie que les clauses restantes du bloc ont exactement le comportement de parité gardée. [Détecteur](../../../experiences/localiser_parite_multibranche.py)

Pour un réglage des quatre ports, le programme considère les états des prises intérieures **réalisables ensemble**. Chaque liaison dont le littéral intérieur est faux impose son littéral extérieur. Un état intérieur donne ainsi une liste de conditions à remplir simultanément. Une configuration extérieure est permise si elle satisfait au moins une de ces listes. Dans un sens, le même témoin intérieur satisfait alors toutes les liaisons. Dans l'autre, toute solution du montage fournit l'un des témoins examinés. Le calcul écarte les listes contradictoires et celles déjà couvertes par une liste plus courte. Les alternatives peuvent se recouvrir. [Calcul du résumé](../../../experiences/resumer_liaisons_parite.py)

La garantie locale suppose au plus six fils intérieurs connexes, quatre ports et des liaisons binaires. Toutes les clauses du bloc touchent l'intérieur. Aucune autre règle du décor n'emploie ses variables intérieures. Plusieurs dérivations peuvent réutiliser un fil ou une borne. Il y a au plus 64 états de prises par réglage des ports, quel que soit le nombre de lampes extérieures. Le temps nécessaire pour lire toutes les liaisons et trouver les blocs dans la formule s'ajoute au calcul des résumés. Le programme ne compte pas les modèles intérieurs. Le principe général d'éliminer une variable après avoir réuni les contraintes qui la concernent est classique. [Dechter, 1999](https://ics.uci.edu/~dechter/publications/r76A.pdf)

## Rejeux

| Épreuve | Résultat |
|---|---|
| Six recâblages anonymisés à deux liaisons | Cible retrouvée 6/6, contre 0/6 avec la recherche à une liaison. Quatre réponses uniques. Deux montages ont aussi un autre découpage vérifié. |
| Deux leurres avec un signe modifié | Aucune annonce dans les deux cas. |
| Ancien câblage, bloc à neuf clauses, contacts répétés et montages à zéro, une, trois ou quatre liaisons | Cible retrouvée dans chaque cas. |

Une recherche indépendante a reproduit les groupes et les projections sur le contre-exemple de la graine 0 et le montage aux voyants opposés, en partant des clauses. Les seize cas, le certificat de satisfaction et les autres réponses signalées sont conservés dans les [mesures du banc](../../../laboratoire/07_EXPERIMENTS/RESULTS/parite-multibranche.json).

Une dernière expérience raccorde deux prises à deux rangées de lampes. Avec les quatre ports fixés à 1010, les prises ont pour états 01 et 10. Il faut donc allumer **toute la rangée gauche ou toute la rangée droite**. Allumer les deux convient aussi. Avec 20 lampes par rangée, le résumé du bloc retrouvé donne deux listes de 20 conditions. Parmi les 2⁴⁰ réglages extérieurs, il en autorise 2²⁰ + 2²⁰ − 1 = 2 097 151. Le décor admet une extension commune à tous ces réglages. Le programme produit les deux listes sans parcourir les 2⁴⁰ possibilités. Le choix du compteur parmi les 44 blocs signalés sur cette formule utilise le corrigé après la recherche. [Expérience des deux rangées](../../../experiences/essai_deux_rangees_parite.py) · [Mesures](../../../laboratoire/07_EXPERIMENTS/RESULTS/parite-deux-rangees.json)

Depuis la racine du projet, ces commandes rejouent les contrôles, puis présentent le résultat que donne la commande DIMACS sur le témoin sans corrigé.

```sh
python3 -B experiences/essai_parite_multibranche.py
python3 -B experiences/essai_deux_rangees_parite.py
python3 -B experiences/essai_parite_multibranche.py --cnf-temoin | python3 -B experiences/localiser_parite_multibranche.py --cnf /dev/stdin
```

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-11-28-un-fil-du-compteur-sert-au-decor|Quand un fil intérieur du compteur sert aussi au décor]] (retrouve le compteur avec deux dérivations qui mettait en échec la recherche de)

## Liens Obsidian

- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-plusieurs-fils-du-compteur.md`](../../../fiches/2026-11-28-plusieurs-fils-du-compteur.md)
