# CYC-0090 · Confrontation des trois explorations

Direction, 7 décembre 2026. Les trois rapports ont été ouverts ensemble après le gel des trois dépôts. Pièces : [A](CYC-0090-A.md), [B](CYC-0090-B.md), C (`labo.py lire CYC-0090 exploration-c`), [littérature](../02_LITERATURE/CYC-0090-litterature.md), [seconde recherche](../02_LITERATURE/CYC-0090-recherche-c.md), [carte](../01_PROBLEM/cycle-0090/carte.md).

## Questions et réponses

**Les trois explorations s'accordent-elles ?** Oui. Toutes trois concluent R(3, 2) = R_ℝ(3, 2) = 4, R(2, 2) = 3 et 4 ≤ R(2, 3) ≤ 5, par trois mécanismes différents et trois programmes d'énumération écrits séparément.

**Quel est leur point faible commun ?** Chaque minoration repose sur une recherche exhaustive par programme. Aucune n'est entièrement démontrée à la main.

## Ce que chaque exploration établit

| Résultat | A | B | C |
|---|---|---|---|
| R(2, 2) = 3 | certifié par calcul | certifié par calcul, sans symétrie | **démontré à la main** (analyse des supports), confirmé par calcul |
| R(3, 2) ≥ 4 | contraction vers C₂ ⊗ (3, 4) sur trois bits, 1 080 termes, sans symétrie | contraction vers (1 − δ) ⊗ (2 − δ) sur quatre variables, 36 720 termes, avec puis sans symétrie | classification des écritures à trois termes de C₂ ⊗ C₂, puis argument des rôles ; second passage par recollement machine |
| Portée | R(3, 2) | R(C_k ⊗ C_k′) = 4 pour k ≥ 3, k′ ≥ 2 | même portée, par restriction |
| R(2, 3) ≥ 4 | contraction φ^{⊗3}, φ = (1, 2) | contraction (1, 2) ⊗ (1, 2) ⊗ C₂ | à la main à partir de la classification |
| R(2, 3) ≤ 5 | identité réelle à cinq termes | même identité, forme générale à 2^{m−1} + 1 termes | même identité, forme générale |
| R(3, 3) | **5 ≤ R(3, 3) ≤ 8**, certifié par calcul (réel et complexe) | ≥ 4 seulement | ≥ 4 seulement |
| Apport propre | famille C₂ ⊗ (1, α) : rang 4 sauf pour 54 valeurs de α, calculées exactement | lecture par le birapport : l'identité à trois termes exige deux blocs « lus » de la même façon | il existe exactement deux écritures à trois termes de C₂ ⊗ C₂ ; hypothèse de doublement |

## Prémisses communes

1. **L'ensemble des termes.** Les trois programmes énumèrent les termes élémentaires et trouvent 6, 60, 1 080 et 36 720 termes pour n = 1 à 4. A et B comparent en plus leur liste à l'énumération littérale de la définition de l'énoncé. Les trois modules `stab.py` ont été écrits sans se lire.
2. **Passer à un problème plus petit ne fait pas croître le rang.** C emploie la restriction à un sous-espace affine ; A et B emploient la contraction contre un terme élémentaire, qui contient la restriction. Les trois lemmes sont démontrés à la main, et B contrôle le sien sur 900 720 cas.
3. **Un test exhaustif de « rang au plus trois »** par classes de termes modulo l'espace engendré par la cible et un premier terme. A et B calculent modulo un grand nombre premier puis revérifient exactement ; C calcule en entiers de Gauss, avec une confirmation des candidats en nombres flottants.

## Mécanismes distincts

Trois familles de raisonnement.

- **Contraction puis contrôle fini (A).** C'est la méthode de Lovitz 2022 retenue par le bibliothécaire, précédée d'une contraction qui ramène l'espace à trois bits. A note qu'il faut contracter les deux blocs différemment : la contraction symétrique garde une écriture à trois termes.
- **Contraction puis invariant de birapport (B).** Même réduction, sur quatre variables, avec une explication du résultat : dans le plan engendré par 1 et v, les trois termes sont trois points d'une droite projective, et l'identité de paire existe exactement quand les paramètres des deux blocs se correspondent par une homographie qui permute ces trois points. La partie « termes produits » est démontrée ; le calcul couvre le reste.
- **Rigidité par restriction (C).** Classer les écritures optimales de la copie de base, puis recoller : chaque copie impose le rôle de chaque terme, et la largeur trois force un terme de phase cubique, interdit. C'est le seul argument dont la conclusion se lit à la main une fois la classification admise.

## Doublons et désaccords

- **Doublons.** L'identité réelle à cinq termes pour trois clauses binaires est trouvée trois fois ; sa forme générale deux fois (B et C). Le renforcement « une seule clause de largeur trois suffit » est trouvé par B et C.
- **Aucun désaccord sur les valeurs.**
- **Un écart de portée.** A obtient R(3, 3) ≥ 5 ; B et C n'obtiennent que 4. C conjecture R(3, 3) = 8. Rien ne contredit rien.
- **Points faibles déclarés.** A et B : les deux versions de leur certificat partagent leur propre énumération. C : la confirmation des candidats en nombres flottants pourrait, en théorie, perdre une troisième classe ; il manque une preuve à la main de la classification.

## Idée de C

**L'idée.** La rigidité par restriction : si les écritures optimales d'une petite copie sont rares et classées, chaque terme d'une écriture du grand objet est contraint copie par copie, et le recollement décide.

**Seconde recherche** (intervenant distinct, [dépôt](../02_LITERATURE/CYC-0090-recherche-c.md)). Verdict — retrouvée par la bibliographie. Le principe est publié pour le rang tensoriel (Chen 2018, sur le fond de la méthode de substitution), pas pour le rang de stabilisateur. Les deux écritures à trois termes sont chez Laakkonen 2022b, en existence seulement. Ne sont retrouvés ni dans le carnet ni dans la littérature lue : le fait qu'il n'y en a que deux, le théorème R(C_j ⊗ C_k) = 4, l'identité générale et l'hypothèse de doublement.

**Test proposé par la seconde recherche.** Refaire la classification de C₂ ⊗ C₂ en arithmétique exacte, sans les symétries de C, par un autre intervenant. Contrôler le théorème par une méthode qui ne doit rien à la classification. Confronter le doublement au premier cas intriqué, R(C₂ ⊗ C₂ ⊗ C₃).

**Appréciation de la direction.** Le second test est déjà fait par construction : A et B prouvent R(3, 2) ≥ 4 sans la classification. Le premier revient à l'expérience de la phase 6.

## Piste retenue pour la démonstration

**Énoncé à démontrer.**
1. R(2, 2) = 3.
2. R(C_j ⊗ C_k) = R_ℝ(C_j ⊗ C_k) = 4 dès que j, k ≥ 2 et max(j, k) ≥ 3 ; en particulier R(3, 2) = 4.
3. 4 ≤ R(2, 3) ≤ R_ℝ(2, 3) ≤ 5.
4. 5 ≤ R(3, 3) ≤ 8.

**Chaîne retenue.** Preuve principale par la voie de C : supports à la main pour R(2, 2) ≥ 3, classification des écritures à trois termes de C₂ ⊗ C₂, argument des rôles. Seconde preuve indépendante par la contraction de A et B. Le point 4 par le certificat de A.

**Motif du choix.** La voie de C donne la conclusion la plus forte avec l'étape de calcul la plus petite et la mieux délimitée (une classification sur quatre bits). La contraction donne une preuve qui ne partage avec elle que l'énumération des termes. Les deux ensemble répondent au point faible commun.

**Expérience.** Un intervenant qui n'a écrit aucun des trois programmes réécrit, en arithmétique exacte et sans symétrie : l'énumération des termes à partir de la définition ; la classification de C₂ ⊗ C₂ ; l'absence d'écriture à trois termes de C₂ ⊗ (3, 4) et de (1 − δ) ⊗ (2 − δ). Un désaccord avec l'un des trois rapports arrête la démonstration.

## Décision de recherche

**Piste retenue (théorème du rang quatre, voies de C, A et B).**
1. *Si elle réussit, quelle décision change ?* La porte ouverte par la fiche de cadrage se ferme en largeur trois au niveau des paires, avec un motif démontré : grouper deux clauses ternaires ne fait rien gagner sur l'inclusion-exclusion. La route « Recombiner les blocs » reste arrêtée, et la piste de comptage par termes stabilisateurs ne reçoit plus de cycle tant qu'un mécanisme n'est pas nommé pour des groupes de trois clauses ou plus.
2. *Quel résultat ferait prendre une autre direction ?* Une écriture de C₃ ⊗ C₃ en trois termes, vérifiée sur les 64 valeurs, renverserait tout. Un désaccord de l'expérience indépendante avec la classification de C₂ ⊗ C₂ renverrait la preuve principale à l'étude.

**Borne R(3, 3) ≥ 5 (voie de A).**
1. *Si elle réussit ?* Elle borne ce qu'un regroupement par trois peut rapporter : au mieux 5 termes pour trois clauses, soit une base 5^(1/3) ≈ 1,71. La question « un gain existe-t-il à trois clauses ? » devient R(3, 3) ∈ {5, 6, 7} contre 8.
2. *Quel résultat ferait changer de direction ?* Une écriture de trois clauses ternaires en sept termes ou moins rouvrirait la piste de comptage en largeur trois.

**Idée inattendue de C : l'hypothèse de doublement**, R(ψ ⊗ C_k) = 2 R(ψ) pour k ≥ 3.
1. *Si elle réussit ?* Elle donnerait R(3, m) = 2^m pour tout m : aucune constante sous 2, et la transformation « tenseur de clause » serait close pour les clauses ternaires, quel que soit le regroupement.
2. *Quel résultat ferait changer de direction ?* Une écriture de C₂ ⊗ C₂ ⊗ C₃ en cinq termes la réfuterait. La première question qui permet de la juger est donc : R(C₂ ⊗ C₂ ⊗ C₃) vaut-il 6 ? Elle n'entre pas dans ce cycle ; elle est notée au bilan comme question de réorientation.

Ces réponses ne classent aucune piste par sa proximité supposée avec P contre NP. Elles servent de critère au bilan.

## Familles de raisonnement

Trois : contraction et contrôle fini ; contraction et invariant de birapport ; rigidité par restriction.
