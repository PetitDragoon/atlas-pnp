---
aliases:
  - "Glace Ih de période quatre · retourner exactement un décagone et relier toute la fibre"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-glace-decagones-et-connexite-de-la-fibre.md"
---

# Glace Ih de période quatre · retourner exactement un décagone et relier toute la fibre

Statut — Résultat de CYC-0071 sur le réseau étiqueté de période quatre avec la liaison 0 orientée de A vers B.  
Relevé — 2026-11-29  
Mots-clés — glace Ih, connexité, décagone, cycle dirigé, corde, retournement, normalisation, LRAT  
Concepts — modele, borne, restriction, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 14)

## Questions et réponses

**Comment inverser les dix flèches d’un contour avec des mouvements plus courts et retrouver toutes les autres dans leur sens initial ?** On conduit l’état initial et l’état voulu vers la même référence, puis on parcourt le second trajet à rebours. Cela fonctionne pour tout extérieur compatible sur le réseau de période quatre avec la liaison observée fixée.

**Un décagone dirigé et caché peut-il toujours être retourné en restaurant toutes les autres flèches ?** Oui. On peut faire descendre chacune des deux orientations, avant et après le retournement visé, vers une même référence P par des cycles courts. En renversant le second trajet, on rejoint exactement l’état demandé. Cela couvre les 5 166 supports décagonaux, les deux sens et tout extérieur compatible. Le raisonnement vaut pour tout cycle simple caché dirigé sur ce même réseau. [Démonstration de la normalisation](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0071-normalisation.md)

**Quel est le plus petit plafond qui connecte toute la fibre ?** Il vaut huit en période quatre. CYC-0053 montre que deux orientations de cette fibre, P et Q, restent séparées sous tout plafond strictement inférieur à huit. La normalisation de CYC-0071 fournit la borne supérieure huit pour chaque paire. Ce seuil porte sur la longueur d’un mouvement. [Borne inférieure pour P et Q](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0053.md) · [Borne supérieure universelle](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0071-normalisation.md)

## En mots simples

On veut inverser les flèches d’un contour tout en remettant celles du dehors dans leur sens initial. Il peut être impossible de décomposer directement le contour en deux petites boucles. On conduit alors chacune des deux orientations vers une même référence par une suite de petits mouvements. En suivant la seconde suite à rebours, on atteint exactement l’orientation demandée.

## Ce qui a débloqué

- **Familles** — construction, flot et potentiel
- **Sphère de départ** — physique mathématique (orientations du réseau de glace)
- **Transformation** — Raccorder les deux extrémités du trajet par une orientation commune que des règles de descente permettent toujours d’atteindre.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Faire décroître le nombre de désaccords, puis le mot qui les code en cas d’égalité. — ancrage : « Compter les flèches qui diffèrent de P, puis utiliser le mot binaire de désaccord pour départager les égalités. »
- **Hypothèse qui rend l’outil applicable** — Hors de la référence, il reste toujours une règle qui permet de descendre. — ancrage : « La dérivation de la clause vide assure qu’à tout départ restant on peut encore descendre. »
- **Forme d’obstacle levé** — Il fallait retrouver l’état exact, y compris toutes les flèches extérieures, après les retournements. — ancrage : « En renversant le second trajet, on rejoint exactement l’état demandé. »
- **Ce que l’outil ne donne pas** — Le plafond sur la longueur d’un mouvement ne fixe pas la hauteur minimale d’un détour.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que distingue le témoin sans décomposition en deux cycles

Sur 375 supports, aucune paire de cycles courts n’a pour différence symétrique le décagone visé. Une préparation défaite à l’identique autour de deux coups centraux ne peut donc suffire. Sur l’état publié pour le support (1,12,13,8,9,4,7,193,192,3), un trajet de sept retournements atteint exactement la cible. L’examen de toutes les boules de rayon trois aux deux extrémités certifie ce minimum pour cet état. La normalisation garantit quant à elle l’existence du trajet pour tout extérieur. [État, trajet et certificat de distance](../../../laboratoire/07_EXPERIMENTS/CYC-0071/b_verifier.py)

Le résultat de connexité porte sur la période quatre et la lecture spécifiée. La hauteur optimale des détours reste en attente. La première étude de la fibre établissait déjà l’existence de mouvements et la connexité de familles explicites. [[2 - Constatations du laboratoire/2026-11-28-glace-connexite-globale-au-plafond-huit|Résultats de CYC-0056]] · [[2 - Constatations du laboratoire/2026-11-29-glace-couverture-des-720-profils|Poids huit et désaccord quatre]]

## Autres questions

**Pourquoi une corde suffit-elle ?** Les deux arcs ont cinq liaisons chacun. La corde ferme d’abord un hexagone dirigé, puis l’autre après avoir changé de sens. Pour le décagone sans corde de CYC-0056, une préparation extérieure rend dirigé le passage 144–149. Un hexagone, un octogone puis l’annulation de la préparation restaurent l’extérieur. Cette construction fonctionne dans chaque orientation compatible du support historique. [La v1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0071.md) traite 2 393 des 5 166 décagones. [L’addendum](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0071-normalisation.md) démontre que toute la fibre rejoint \(P\) et couvre ainsi les 5 166 décagones.

**Comment certifier tous les extérieurs en même temps ?** Compter les flèches qui diffèrent de P, puis utiliser le mot binaire de désaccord pour départager les égalités. Chacune des 53 987 règles décrit un à cinq cycles cachés dirigés et diminue strictement ce couple entre son premier et son dernier état. Une formule à 55 013 clauses cherche une orientation compatible autre que P sur laquelle aucune règle ne s’applique. La dérivation de la clause vide assure qu’à tout départ restant on peut encore descendre. [Catalogue et vérificateur](../../../laboratoire/07_EXPERIMENTS/CYC-0071/normalisation.py) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0071-audit.md)

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-28-glace-seuil-cycles-deux-orientations|Quelle longueur de cycle faut-il pour relier les deux orientations de la fiche 131 ?]] (étend à la fibre entière en période quatre le seuil exact pour la paire de références de)
- résout : [[2 - Constatations du laboratoire/2026-11-28-glace-connexite-globale-au-plafond-huit|Glace Ih de période quatre : quels états rejoignent la référence avec des cycles courts ?]] (établit la connexité de la fibre étiquetée étudiée dans)
- prolonge : [[2 - Constatations du laboratoire/2026-11-29-glace-couverture-des-720-profils|Glace Ih — les 720 profils de désaccord quatre rejoignent la référence]] (étend à tous les poids et désaccords la connexité vérifiée sur les 720 profils de)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-glace-decagones-et-connexite-de-la-fibre.md`](../../../fiches/2026-11-29-glace-decagones-et-connexite-de-la-fibre.md)
