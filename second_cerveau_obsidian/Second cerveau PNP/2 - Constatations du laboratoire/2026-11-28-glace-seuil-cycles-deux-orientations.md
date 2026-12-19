---
aliases:
  - "Quelle longueur de cycle faut-il pour relier les deux orientations de la fiche 131 ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-glace-seuil-cycles-deux-orientations.md"
---

# Quelle longueur de cycle faut-il pour relier les deux orientations de la fiche 131 ?

Statut — Seuil exact pour deux orientations du réseau idéal de glace Ih du laboratoire, à toute période paire n ≥ 2.  
Relevé — 2026-11-28  
Mots-clés — glace Ih, réorientation, cycle dirigé, désaccord, longueur de cycle, seuil de connexité, période  
Concepts — modele, borne, restriction, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 12)

## Questions et réponses

**Quelle longueur de boucle faut-il autoriser pour passer entre deux orientations fixées sans inverser la flèche observée ?** Pour les deux orientations étudiées, le plus petit plafond est le double de la période, à toute période paire dès deux. Aucun premier mouvement plus court n’est possible et les boucles où les orientations diffèrent donnent un chemin qui atteint ce plafond.

**En période quatre, des détours par des cycles de six liaisons permettent-ils de changer d’orientation ?** L’orientation qui dirige les types 0 et 1 de A vers B n’a aucun cycle dirigé de moins de huit liaisons. Avec huit, on peut atteindre l’orientation qui dirige les types 0 et 2 de A vers B, tout en préservant le sens observé de la liaison 0.

**Les seize cycles de désaccord engendrent-ils tous les états compatibles ?** Leurs inversions indépendantes donnent exactement 65 536 états. Une seule inversion verticale, légale et aussi longue que ces cycles, atteint déjà un état supplémentaire.

## En mots simples

On veut changer le sens de plusieurs flèches en gardant l’équilibre à chaque site. Les liaisons à changer forment des boucles séparées que l’on peut retourner une à une. Pour la paire choisie, chaque boucle a pour longueur le double de la période. Même en acceptant de faire un détour, on ne trouve aucune boucle plus courte au premier pas. La longueur qui suffirait pour toutes les paires reste inconnue.

## Ce qui a débloqué

- **Familles** — décomposition, invariants
- **Sphère de départ** — physique mathématique
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Découper le désaccord en cycles disjoints et les retourner indépendamment. — ancrage : « Il y a n² cycles de 2n liaisons, tous cachés, disjoints et retournables indépendamment. »
- **Hypothèse qui rend l’outil applicable** — Dans l’orientation de départ, chaque pas vertical avance d’une couche dans le même sens. — ancrage : « Seuls les pas verticaux changent la couche, toujours en ajoutant 1. »
- **Forme d’obstacle levé** — Écarter aussi les détours en minorant la longueur de tout premier mouvement. — ancrage : « Tout chemin doit commencer par l’un de ces cycles, et le chemin du désaccord atteint exactement la longueur requise. »
- **Ce que l’outil ne donne pas** — Le plafond est optimal pour la paire choisie. Sa suffisance pour toutes les paires demeure ouverte.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Les seize cycles et un état extérieur

Dans une couche k, le générateur utilise un déplacement d valant −1 pour k pair et +1 pour k impair. Dans le désaccord, un site A(x,y,k) mène à B(x+d,y,k), puis à A(x+d,y−d,k). Les sites A du cycle sont caractérisés par la couche et par la valeur de x+y modulo n. Il y a n² cycles de 2n liaisons, tous cachés, disjoints et retournables indépendamment. Retourner chacun une fois transforme exactement la première orientation en la seconde. En période 4, les seize cycles donnent 65 536 états distincts. [Chemin complet en seize mouvements](../../../laboratoire/07_EXPERIMENTS/CYC-0053/experience.md)

Toujours en période 4, retourner depuis la première orientation les liaisons **4, 71, 68, 135, 132, 199, 196, 7** dans cet ordre parcourt toute la colonne (1,0). Le résultat respecte la lecture 0 et les deux entrées et deux sorties par site. Il inverse la liaison 4, que chacun des seize cycles laissait inchangée. [Certificat numérique](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0053-cycles.json)

## Pourquoi tout détour demande au moins 2n liaisons dès le premier pas

Un cycle dirigé de la première orientation alterne m pas A → B et m pas B → A. Seuls les pas verticaux changent la couche, toujours en ajoutant 1. Un cycle qui en utilise doit en prendre au moins n pour revenir, donc m ≥ n. Un cycle sans pas vertical reste dans sa couche. Chacun de ses m pas B → A change alors y de −d et les pas A → B conservent y. La fermeture impose encore m ≥ n. Tout chemin doit commencer par l’un de ces cycles, et le chemin du désaccord atteint exactement la longueur requise. [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0053.md)

La distinction entre le premier mouvement et les suivants se vérifie en période 4. Depuis la première orientation, retourner successivement les cycles (36, 103, 100, 167, 164, 231, 228, 39) et (37, 50, 49, 14, 13, 26, 25, 38) rend possible le retournement de l’hexagone (41, 36, 38, 25, 24, 42). Il a donc fallu quitter la première orientation pour disposer de ce mouvement plus court. [Contre-examen](../../../laboratoire/07_EXPERIMENTS/CYC-0053/critique.md)

## Portée pour l’ensemble des états

Avec la même lecture, deux états compatibles quelconques diffèrent sur un sous-graphe équilibré fait de liaisons cachées. Il se décompose en cycles simples dirigés, qu’on peut inverser successivement. La connexité sans restriction supplémentaire est donc acquise. Pour le plafond optimal qui relierait **tous** les états, on a la borne inférieure 2n et la borne supérieure 2n³, nombre de sites. La suffisance de 2n pour cet ensemble reste ouverte. [Source du résultat de connexité et application au masque](../../../laboratoire/01_PROBLEM/cycle-0053/litterature.md) · [[3 - Veille OpenAI Math/openai-math-131|Fiche 131]]

## Liaisons

- résout : [[3 - Veille OpenAI Math/openai-math-131|Famille 131 · Tirer un graphe au hasard en conservant ses degrés]] (établit le seuil de longueur des cycles entre les deux orientations de)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-glace-seuil-cycles-deux-orientations.md`](../../../fiches/2026-11-28-glace-seuil-cycles-deux-orientations.md)
