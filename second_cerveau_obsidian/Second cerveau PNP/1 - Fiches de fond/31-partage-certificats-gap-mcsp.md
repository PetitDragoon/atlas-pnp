---
aliases:
  - "Pourquoi les codimensions des certificats ne s’additionnent-elles pas ?"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/31-partage-certificats-gap-mcsp.md"
---

# Pourquoi les codimensions des certificats ne s’additionnent-elles pas ?

Statut — Deux renforcements universels réfutés, témoins reproduits par l’auditeur de CYC-0005  
Relevé — 2026-11-27  
Mots-clés — partage des portes, codimension, ancrage, parité paire, contre-exemple, Gap-MCSP  
Concepts — borne, modele, verification, meta
Repasse — 2026-12-02, GPT (repasse complète, lot 5)

## Questions et réponses

**Comment savoir si les contraintes trouvées pour deux entrées obligent vraiment le circuit à faire du travail deux fois ?** Les mêmes portes peuvent participer aux contraintes obtenues en plusieurs points. Sur le témoin à cinq tables, les codimensions minimales s’additionnent à vingt-cinq alors que six portes non affines suffisent au circuit entier. Pour ajouter des coûts, il faudrait mesurer la part commune.

**Peut-on additionner les codimensions des certificats de plusieurs tables OUI ?** À n = 3, cinq ancres ont chacune une codimension minimale de cinq, alors qu’un DAG à six portes non affines les sert toutes. Le partage permet une somme de 25 pour q+1 = 7.

**Pourquoi faut-il parfois conserver l’équation de sortie dans la borne q+1 ?** À n = 2, a = 0 et b = 1, le séparateur de parité paire n’a aucune porte non affine. Sa région acceptée est pourtant un hyperplan, donc le certificat exige une équation.

## En mots simples

Un circuit peut réutiliser un même calcul pour répondre sur plusieurs entrées. Pour chaque entrée prise isolément, on peut mesurer combien de conditions sont nécessaires pour garantir sa réponse. En additionnant ces nombres, on risque de compter plusieurs fois le travail des mêmes portes. Il faut savoir quelle part du travail est réellement imposée en plus par chaque nouvelle entrée.

## Ce qui manquait

Les cinq points du témoin ont chacun une codimension minimale de cinq, avec six portes non affines communes au circuit entier. Ce cas réfute l’addition sans contrôle du partage. Un second témoin montre aussi que l’équation qui fixe la sortie peut être indispensable.

- Familles : algébrisation, combinatoire · sphère de départ : complexité et algorithmes · sphère visée : algèbre

## Résultat

**Cinq certificats pour six portes.** Pour n=3, a=0, b=1, un DAG à six portes non affines accepte exactement les 14 tables affines qui dépendent d’au plus deux variables. Toute table acceptée se réalise par au plus une porte intérieure, et les cinq tables OUI sont acceptées. Un espace affine contenu dans ces 14 points en a au plus huit. À chaque ancre OUI, il en existe un de huit points, en annulant un coefficient linéaire déjà nul et les quatre coefficients de degré supérieur. La codimension minimale vaut donc cinq à chacune des cinq ancres. Leur somme vaut 25 pour q+1=7. Une borne additive demanderait une justification du coût de servir plusieurs points avec des portes communes. [Programme et témoins](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0005-experience.md) · [Sortie reproductible](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0005-certificats.json)

**L’équation de sortie peut être nécessaire.** Pour n=2, a=0, b=1, la région NON est vide. Le circuit extérieur de parité paire accepte les quatre tables OUI et huit tables en tout. Il possède zéro porte non affine. Son ensemble accepté est un hyperplan de codimension un. Le renforcement « codimension au plus q » échoue donc sur une promesse autorisée. Une hypothèse supplémentaire sur la sortie ou une sous-famille de promesses demanderait un nouvel énoncé. [Preuve du lemme avec q+1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0005.md)

Le contradicteur a trouvé un témoin avec une région NON non vide. À n=2 et a=b=0, le séparateur doit accepter exactement les deux constantes et les deux projections. Ces quatre tables ne forment aucun plan affine. À toute ancre OUI le meilleur certificat est donc une droite, de codimension trois. Un circuit explicite réalise exactement ce séparateur avec deux portes ET et des portes affines. L’optimum en portes non affines vaut deux, et le rang minimal atteint q+1. [Formule du contradicteur](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0005.md) · [Rejeu des seize tables et contrôle de rang](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0005-contradiction.md)

## Liaisons

- réfute : [[1 - Fiches de fond/30-certificats-affines-gap-mcsp|Une borne presque linéaire pour les portes non affines de Gap-MCSP]] (réfute deux renforcements de la minoration démontrée dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Fiche d'origine, qui fait foi : [`fiches/31-partage-certificats-gap-mcsp.md`](../../../fiches/31-partage-certificats-gap-mcsp.md)
