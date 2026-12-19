# CYC-0072 · Expérience : symétries de Schaefer des contraintes et des gabarits du carnet

## Ce qui est éprouvé

Les tables R1 et R2 : pour chaque type de contrainte et chaque gabarit de l’inventaire, lesquelles des six opérations de Schaefer le préservent. Chaque relation est énumérée en entier et chaque test de préservation est exhaustif.

## Commande et pièces

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0072/tables.py
```

Scripts : `laboratoire/07_EXPERIMENTS/symetries/polymorphismes.py` (calculateur, avec auto-contrôle) et `laboratoire/07_EXPERIMENTS/CYC-0072/tables.py`. Sortie exécutée le 29 novembre 2026 : `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0072-tables.txt`.

## Auto-contrôle du calculateur

Sept cas connus retrouvés : 3-SAT (aucune symétrie), 2-SAT (majorité), parités d’arité 3 (minorité), clauses de Horn (ET), un parmi trois (aucune), pas tous égaux (aucune), égalité (les six). Un cas à promesse connu : de « un parmi trois » vers « pas tous égaux », le seuil alterné ternaire est un polymorphisme, la parité ternaire ne l’est pas ; ce gabarit a 36 polymorphismes ternaires.

## Sortie complète

```text
R1 · Types de contraintes : opérations de Schaefer qui les préservent
  clause signée de largeur 2 (toutes)      majorité
  clause signée de largeur 3 (toutes)      aucune
  clause signée de largeur 4 (toutes)      aucune
  clause positive de largeur 3             constante 1, OU
  implication x ⇒ y                        constante 0, constante 1, ET, OU, majorité
  égalité                                  constante 0, constante 1, ET, OU, majorité, minorité
  opposition                               majorité, minorité
  copie à trois fils                       constante 0, constante 1, ET, OU, majorité, minorité
  parité d'arité 2 (paire et impaire)      majorité, minorité
  parité d'arité 3                         minorité
  parité d'arité 4                         minorité
  porte ET z = x∧y                         constante 0, constante 1, ET
  porte OU z = x∨y                         constante 0, constante 1, OU
  exactement un parmi trois                aucune
  au plus un parmi trois                   constante 0, ET, majorité
  au moins deux parmi trois                constante 1, OU, majorité
  pas tous égaux, arité 3                  aucune
  glace : deux parmi quatre                aucune
  égalité gardée x₁ ∨ (x₂ = x₃)            constante 0, constante 1, OU
  parité gardée x₁ ∨ (x₂⊕x₃⊕x₄ = 0)        constante 0, constante 1
  observations x = 0, x = 1                ET, OU, majorité, minorité

R2 · Gabarits : verdict de Schaefer contre verdict du carnet
  F17 · parités et clauses signées ≤ 3
      Schaefer : NP-complet (aucune des six symétries)
      carnet   : compte exact en 2^t ou 4^w — sous : t clauses hors parités, ou arbre de largeur affine w
  CYC-0003 · clauses positives xᵢ∨xⱼ∨yᵢⱼ
      Schaefer : polynomial : 1-valide, dual-Horn
      carnet   : comptage polynomial — sous : toutes les paires, un privé par paire
  CYC-0004 · binaires et ternaires signées
      Schaefer : NP-complet (aucune des six symétries)
      carnet   : projections polynomiales — sous : arbre fourni, O(log N) variables touchent les ternaires
  CYC-0018 · portes ET, OU et sorties fixées
      Schaefer : NP-complet (aucune des six symétries)
      carnet   : aussi dur que 3-SAT — sous : chaque sortie équilibrée
  CYC-0024 · quotas signés, dont exactement un
      Schaefer : NP-complet (aucune des six symétries)
      carnet   : décision polynomiale — sous : ≤ 2 variables à retirer, largeur ≤ 2
  CYC-0029 · pas-tous-égaux et clauses
      Schaefer : NP-complet (aucune des six symétries)
      carnet   : 2^t·poly, NP-complet pour t libre — sous : cercle caché, t clauses
  CYC-0037 · pas-tous-égaux et ternaires signées
      Schaefer : NP-complet (aucune des six symétries)
      carnet   : modèle polynomial par couplage — sous : ordre fourni, supports disjoints
  CYC-0016 · glace, oppositions, flèches fixées
      Schaefer : NP-complet (aucune des six symétries)
      carnet   : prolongement par flot — sous : chaque flèche dans deux sites
  F61 · cycle de parités et égalité gardée
      Schaefer : NP-complet (aucune des six symétries)
      carnet   : critère exact du mot — sous : bloc à trois ports
  F64 · projections en 2-CNF
      Schaefer : polynomial : bijonctif
      carnet   : un seul 2-SAT — sous : mot public fixé
  CYC-0045 · égalités et opposition
      Schaefer : polynomial : bijonctif, affine
      carnet   : contradiction, minimum de clauses — sous : cercle à k liaisons
  A-169 · constantes et implications
      Schaefer : polynomial : Horn, dual-Horn, bijonctif
      carnet   : caractérisation exacte — sous : couvertures minimums d'un graphe biparti
  CYC-0069 · clauses signées et copies
      Schaefer : NP-complet (aucune des six symétries)
      carnet   : piste en pause — sous : au plus 5v clauses

Contrôle : nombre de relations par gabarit {'F17': 16, 'CYC-0003': 1, 'CYC-0004': 12, 'CYC-0018': 10, 'CYC-0024': 22, 'CYC-0029': 9, 'CYC-0037': 9, 'CYC-0016': 4, 'F61': 8, 'F64': 6, 'CYC-0045': 2, 'A-169': 3, 'CYC-0069': 10}
```

## Lecture

- Neuf gabarits sur treize n’ont aucune des six symétries : comme langages, ils sont NP-complets. Quand le carnet les résout, c’est par la structure de l’instance.
- Quatre gabarits sont polynomiaux par leur langage : clauses positives, 2-CNF, égalités et opposition, constantes et implications.
- Les variantes de signe changent le verdict : l’égalité gardée seule est préservée par le OU, ses variantes signées réunies ne le sont par aucune opération commune avec les parités.

## Limites

- Les gabarits sont une lecture de l’inventaire : un type mal relevé changerait une ligne. Chaque ligne se rejoue en modifiant `GABARITS`.
- Les quotas sont testés en arité 3 seulement, la glace en arité 4. Les familles d’arité quelconque relèvent de la démonstration.
- Le calcul ne dit rien de la structure ni des promesses : il ne teste que le langage.
- Erreur de date dans la pièce de littérature : l’inventaire y est daté du 30 novembre 2026, il a été dressé le 29.
