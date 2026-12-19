# CYC-0083 · Notes de direction (transmises à aucun explorateur)

Décision de l'auteur du carnet, 3 décembre 2026 : « oui ouvre le cycle sur l'absence cyclique », après le test cyclique (`laboratoire/07_EXPERIMENTS/C2-cyclique/`).

## Méthodes pressenties, gardées hors de `spec`

- **Germe d'argument uniforme** (vérifié par la direction, CONFRONTATION.md du test) : les colonnes 00111, 01011, 01100 posées sur une partition (X, Y, Z) des coordonnées donnent les lignes 0, ¬1_X, ¬1_Y, ¬1_Z, ¬1_Z ; par le pliage, f ne vaut pas 1 à la fois sur 1_X, 1_Y, 1_Z. Si 3 | n et X, Y, Z sont les classes modulo 3, la cyclicité donne f(1_X) = 0.
- **Familles des noyaux** : Y réfute avec les « triangles » (matrices dont trois lignes sont dans une même orbite) ; X avec une fouille de clauses courtes et les images par i ↦ a·i mod n. Noyaux de 7 à 39 clauses d'au plus trois littéraux, presque de la propagation unitaire.
- Pistes d'antériorité possibles : théorie des termes cycliques (Barto–Kozik) pour les CSP ; caractérisations des PCSP par minions et familles de polymorphismes (symétriques, alternants, cycliques).

## Pièces à transmettre à A et B (par `litterature` et `carte`, pas à C)

- Programmes et certificats : `laboratoire/07_EXPERIMENTS/C2-cyclique/x/`, `y/`, `resultats.md`.
- Fiche : `fiches/2026-12-03-aucune-symetrie-cyclique-du-cas-16-de-9-a-23.md`.
- Démonstration du cycle 82, proposition 6 : `laboratoire/05_PROOFS/DRAFTS/CYC-0082.md`.

## Plafond et priorité

Priorité : la piste ferme ou confirme le contre-exemple naturel à la méthode de Banakh et Michno à toute arité, et l'argument uniforme est un lemme réutilisable. Plafond du cycle : 1,5 million de tokens (le test cyclique a coûté 476 000 tokens pour deux programmes). L'auteur a levé la contrainte de coût le 2 décembre ; le plafond sert à mesurer, pas à brider.
