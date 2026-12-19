---
aliases:
  - "Glace Ih — les 720 profils de désaccord quatre rejoignent la référence"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-glace-couverture-des-720-profils.md"
---

# Glace Ih — les 720 profils de désaccord quatre rejoignent la référence

Statut — Couverture exhaustive des orientations initiales de poids huit et de désaccord quatre en période quatre, CYC-0070.  
Relevé — 2026-11-29  
Mots-clés — glace Ih, désaccord, connexité, secteurs de poids, jonctions, cycles dirigés, orientation étiquetée, poids huit  
Concepts — modele, restriction, verification, borne
Repasse — 2026-12-02, GPT (repasse complète, lot 14)

## Questions et réponses

**Comment garantir un chemin depuis chaque orientation quand les mouvements de préparation laissent certaines classes à l’écart ?** Chaque orientation d’une classe peut rejoindre un représentant choisi. Pour chacune des 2 934 classes qui résistent à la préparation, le calcul certifie une sortie du représentant en un à trois mouvements. Cette longueur ne compte que la sortie.

**Combien d’orientations complètes rejoignent l’orientation de référence ?** Les 879 114 997 664 000 orientations du domaine, qui respectent toutes la flèche 0 de A vers B. Un départ présente exactement deux jonctions inégales et y échange les mêmes deux colonnes. Les six paires de jonctions et les 120 paires de colonnes donnent 720 profils, tous habités. [Preuve](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0070.md)

**Comment sont traités les départs qui résistent ?** Sur l’ensemble des 720 profils, les composantes de préparation laissent 2 934 classes de départ sans contact avec les poids extrêmes. Un représentant de chacune a une sortie certifiée en un à trois cycles cachés. Dans 971 cas la sortie aligne les quatre masques. Dans les 1 963 autres cas elle atteint une classe déjà rattachée par la préparation. Chaque membre de la classe peut préparer son représentant. Les longueurs annoncées concernent les sorties de ces représentants. [Mouvements ordonnés](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0070-detours.jsonl) · [Rejeu sur les 256 flèches](../../../laboratoire/07_EXPERIMENTS/CYC-0070/verifier_detours.py)

## En mots simples

Des mouvements préparatoires relient des orientations entre elles sans toujours les conduire à la référence. Dans chaque classe qui résiste, on choisit une orientation que toutes les autres peuvent atteindre. Quelques mouvements la conduisent alors à un état où les quatre couches ont le même motif ou à une classe dont le chemin est déjà connu. La longueur de cette sortie ne compte ni le trajet préparatoire ni la fin du chemin.

## Ce qui a débloqué

- **Familles** — décomposition, construction
- **Sphère de départ** — physique mathématique (orientations du réseau de glace)
- **Transformation** — Ramener les départs résistants à un représentant par classe, puis certifier la sortie sur l’orientation étiquetée.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Certifier explicitement une courte sortie pour un représentant de chacune des classes résiduelles. — ancrage : « Un représentant de chacune a une sortie certifiée en un à trois cycles cachés. »
- **Hypothèse qui rend l’outil applicable** — Le représentant dont on vérifie la sortie est accessible à tout membre de sa classe. — ancrage : « Chaque membre de la classe peut préparer son représentant. »
- **Forme d’obstacle levé** — Il fallait sortir des classes qui ne pouvaient atteindre un poids extrême par la seule préparation. — ancrage : « Sur l’ensemble des 720 profils, les composantes de préparation laissent 2 934 classes de départ sans contact avec les poids extrêmes. »
- **Ce que l’outil ne donne pas** — La couverture du domaine n’établit pas quelle hauteur de détour est nécessaire dans le pire cas.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Portée de la couverture

Les calculs de composantes et le dénombrement par matrices de rangées concordent dans les 2 700 secteurs étiquetés. La preuve principale applique la lecture d’origine à chaque profil. La hauteur optimale pour l’ensemble de ces profils et la connexité de toute la fibre de période quatre restent ouvertes. [Bilan et reproduction](../../../laboratoire/07_EXPERIMENTS/CYC-0070/experience.md) · [[2 - Constatations du laboratoire/2026-11-28-glace-raccord-du-profil-0401|Profil particulier dont le pic optimal vaut six]]

## Autres questions

**Que peut-on régler quand la colonne 0 est commune ?** Son tour droit rencontre la flèche observée. On peut préparer les couches horizontalement et utiliser les treize tours droits des autres colonnes communes quand ils deviennent dirigés. La valeur verticale de la colonne 0 reste fixe pendant cette préparation. Sa valeur 0 permet de viser le poids 1, sa valeur 1 permet de viser le poids 15. Sur les 630 profils de ce cas, 2 492 classes de départ requièrent un autre mouvement pour atteindre une ancre. [Inventaire étiqueté](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0070-profils.jsonl)

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-28-glace-raccord-du-profil-0401|Glace Ih — toutes les orientations du profil 0000 0401 0000 0401 au poids huit rejoignent P]] (étend aux 720 profils de désaccord quatre le raccord démontré pour un profil dans)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-28-glace-connexite-globale-au-plafond-huit|Glace Ih de période quatre : quels états rejoignent la référence avec des cycles courts ?]] (utilise les secteurs de poids extrême et les masques égaux reliés dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-glace-couverture-des-720-profils.md`](../../../fiches/2026-11-29-glace-couverture-des-720-profils.md)
