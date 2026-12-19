# CYC-0099 · Carte
## Ce que le carnet savait déjà

Deux interrogations avant ouverture, dix résultats mixtes parcourus chacune (bge-m3 local après reprise hors bac à sable, manifeste du 16 décembre antérieur à une fiche QBF). Textes retenus lus intégralement.

- « traces négatives permissions » et « Quelles lectures négatives une trace de décision peut-elle justifier avec un même témoin ? » donnent en tête [Traces](../../fiches/2026-12-15-traces-decision-et-conflits-de-lecture.md). Sa coupe compare deux preuves et facture les répétitions positives. Le premier passage lexical et la recherche complémentaire par expression régulière signalent aussi [Coût exact](../../fiches/2026-12-16-cout-exact-compilation-permissions.md), §5 pour la dualité de 2-SAT et §3 pour le partage.
- « simulation monotone XOR » sans concordance complète, puis « Le partage des fils permet-il une simulation monotone de SAT ou XOR ? » donnent au rang mixte 5 [Fils](../../fiches/2026-12-15-reutilisation-des-fils-et-decision-sat.md), §§1–2 pour l’encodage et la facturation du changement de base. Aucune des trois fiches exploratoires sans cycle ne conclut pour les deux marquages proposés.

## Obligations et tentatives de réfutation

1. Caractériser les premiers par les minimaux (direct). Retirer une permission nécessaire. Vérifier la distinction entre x et z.
2. Séparer les signes dans le DAG (critique, dépend de 1). Un terme formel contradictoire rendu vrai par effacement aveugle invaliderait la solidité. Essayer de le fabriquer en combinant des chemins de contextes différents à un ET après partage.
3. Couvrir les minimaux (dépend de 2). Tester le mot plein, les occurrences réitérées et les choix différents au même OU. Décompter les portes et les raccordements, distinguer existence et recherche.
4. Mettre à l’épreuve les deux affaiblissements (indépendant). Tester une occurrence sans conflit dans un circuit qui en contient ailleurs. Comparer décision générale et taille monotone, y compris si deux encodages ont le même verdict mais des minimaux différents.
5. Conclure au niveau exact (1–4). Chercher une famille de petits circuits qui échappe à la prémisse, distinguer la portée existentielle d’une simulation applicable à tous.
