---
aliases:
  - "Une identité de comptage peut masquer une erreur sur le sens des données"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/20-recette-laboratoire.md"
---

# Une identité de comptage peut masquer une erreur sur le sens des données

Statut — Théorème classique reproduit et vérifié dans Lean 4.24.0, audit de réception du cycle 1  
Relevé — 2026-11-27  
Mots-clés — inclusion-exclusion, occurrences, doublons, Lean, audit, énoncé, contrôle négatif  
Concepts — verification, recherche, comptage, modele
Repasse — 2026-12-02, GPT (repasse complète, lot 5)

## Questions et réponses

**Comment savoir si un calcul compte chaque occurrence ou seulement les valeurs distinctes quand les deux comptes vérifient la même égalité ?** On prend une liste où une valeur apparaît deux fois et une autre une seule fois. On contrôle les quatre nombres attendus séparément. L’égalité entre leurs sommes peut encore être vraie après suppression des répétitions.

**Quelle identité compte les occurrences satisfaisant deux prédicats sur une liste ?** Le compte de A plus celui de B égale celui de leur union inclusive plus celui de leur intersection. Une position qui vérifie A et B contribue deux fois à chaque membre.

**Quel test détecte un dédoublonnage qui préserverait l’identité d’inclusion-exclusion ?** Sur [a,a,b], prendre les prédicats « vaut a » et « vaut b ». Les comptes exacts de A, B, de l’union et de l’intersection sont 2, 1, 3 et 0.

## En mots simples

Dans une liste, la même valeur peut occuper plusieurs places. Une place qui remplit deux conditions est comptée une fois au titre de chacune. Une égalité entre les totaux peut rester vraie si l’on efface les répétitions avant de compter. Pour repérer cette erreur, on garde un exemple où l’on connaît le nombre exact de places occupées par chaque valeur.

## Ce qui a débloqué

- **Familles** — combinatoire, logique
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Exprimer le comptage sur les positions de la liste et vérifier l’identité pour deux prédicats.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Compter la contribution de chaque position, y compris lorsqu’elle satisfait les deux prédicats. — ancrage : « Une position qui vérifie A et B contribue deux fois à chaque membre. »
- **Hypothèse qui rend l’outil applicable** — La liste est finie et les deux prédicats sont décidables. — ancrage : « Pour une liste finie L et deux prédicats décidables A et B, le nombre de positions vérifiant A plus celui des positions vérifiant B égale le compte de l’union inclusive plus celui de l’intersection. »
- **Forme d’obstacle levé** — Il fallait préserver les deux contributions d’une position qui remplit les deux conditions. — ancrage : « Un singleton sur lequel A et B sont vrais donne deux à gauche, un pour l’union et un pour l’intersection. »
- **Ce que l’outil ne donne pas** — Vérifier la seule égalité laisse passer la suppression préalable des doublons.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Pour une liste finie L et deux prédicats décidables A et B, le nombre de positions vérifiant A plus celui des positions vérifiant B égale le compte de l’union inclusive plus celui de l’intersection. Un singleton sur lequel A et B sont vrais donne deux à gauche, un pour l’union et un pour l’intersection. Il réfute l’addition naïve. Le laboratoire a reproduit ce résultat pour tout type d’éléments et toute longueur de liste. [Preuve acceptée](../../../laboratoire/05_PROOFS/VERIFIED/CYC-0001/preuve.lean) · [Audit indépendant](../../../laboratoire/05_PROOFS/VERIFIED/CYC-0001/audit.md)

Le contradicteur a trouvé un angle mort de l’expérience : dédoublonner les valeurs avant le calcul conserve l’identité, mais change le compte que l’on prétend étudier. Pour [a,a,b] et les prédicats « vaut a », « vaut b », les quatre valeurs attendues sont (2,1,3,0). Le dossier contient ce cas et contraint l’énoncé formel à utiliser le comptage natif des positions. Cette distinction réapparaît en SAT lorsqu’un changement de représentation préserve l’existence d’une solution mais modifie le nombre de témoins. [Relecture et témoin](../../../laboratoire/05_PROOFS/VERIFIED/CYC-0001/critique.md) · [Cas de contrôle rejouables](../../../laboratoire/07_EXPERIMENTS/DATA/positions.json)

## Liaisons

- s'appuie sur : [[1 - Fiches de fond/18-audit-formel|Ce que la vérification de la preuve de Riemann apprend à un projet sur SAT]] (met en pratique le contrôle de correspondance préconisé dans)
- éprouve : [[1 - Fiches de fond/17-clauses-mixtes|Compter les interactions entre clauses après élimination des parités]] (vérifie le principe de comptage à deux événements utilisé dans)

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/20-recette-laboratoire.md`](../../../fiches/20-recette-laboratoire.md)
