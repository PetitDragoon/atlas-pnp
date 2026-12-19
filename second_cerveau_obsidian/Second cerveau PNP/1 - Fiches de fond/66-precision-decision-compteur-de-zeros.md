---
aliases:
  - "Combien de bits du compteur faut-il pour décider si une fibre est vide ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/66-precision-decision-compteur-de-zeros.md"
---

# Combien de bits du compteur faut-il pour décider si une fibre est vide ?

Statut — CYC-0057 clos au niveau 3 le 28 novembre 2026. [Audit indépendant](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0057-audit.md) · [C-398 à C-400](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-398)  
Relevé — 2026-11-28  
Mots-clés — algorithme sous-exponentiel, compteur de zéros communs, précision dyadique, minimum exact précédent, faux survivants, congruence, fibre vide, collisions de résidus, interpolation rationnelle  
Concepts — precision_dyadique, comptage, decision, asymptotique, verification, compression
Repasse — 2026-12-02, GPT (repasse complète, lot 7)

## Questions et réponses

**Combien de chiffres binaires d’un compte faut-il garder pour distinguer l’absence de solution d’un nombre positif de solutions ?** Sur une branche où une équation exclut au moins une affectation, autant de bits que de variables libres suffisent à restituer le compte. Au fil des contrôles, le dernier compte connu exactement peut permettre de réduire encore cette précision. Les seuls bits de poids faible peuvent en revanche être identiques sur deux formules dont une seule a des solutions.

**Comment le dernier minimum exact permet-il de comparer les comptes des contrôles candidats ?** Un nouveau contrôle ne peut qu’abaisser le compte précédent. La baisse ne dépasse ni ce compte ni la borne connue sur les faux survivants. Un module strictement supérieur à la plus petite de ces deux bornes détermine donc la baisse exacte.

**Que montrent les deux fichiers connexes à quinze variables ?** L’un n’a aucune solution et l’autre en a 1 024. Pourtant, à un bit de précision, les requêtes sur les violations donnent toujours le même reste nul, même si le contrôle suivant dépend des réponses précédentes.

## En mots simples

Un compte positif peut se terminer par les mêmes chiffres binaires que zéro. Si on connaît exactement un compte précédent, ajouter une condition ne peut que le faire baisser. Une borne sur la baisse permet de la retrouver avec seulement les derniers chiffres et de reconstituer le nouveau compte. Sans ce renseignement, deux fichiers peuvent donner des réponses identiques à chaque contrôle trop peu précis. L’un peut pourtant avoir des solutions alors que l’autre n’en a aucune.

## Ce qui a débloqué

- **Familles** — combinatoire, algébrisation
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Borner la différence avec un compte précédent exact pour savoir à quelle précision le reste détermine le nouveau compte.
- **Sphère d’accueil** — algèbre
- **Outil** — Retrouver chaque compte par son écart au minimum précédent, avec un module plus grand que la baisse possible. — ancrage : « Même en classant les candidats sans arrêt positif, le dernier minimum connu U et un module supérieur à min(U,B_j) déterminent exactement chaque compte par sa différence à U. »
- **Hypothèse qui rend l’outil applicable** — Le minimum qui sert de point de départ doit être connu exactement. — ancrage : « Le gain de précision valide utilise un minimum exact déjà disponible. »
- **Forme d’obstacle levé** — Il fallait disposer du compte exact d’une branche non triviale avec autant de bits que de variables libres. — ancrage : « Les b bits du compte suffisent. »
- **Ce que l’outil ne donne pas** — Des restes de précision uniformément sous-linéaire peuvent tous coïncider malgré des verdicts opposés.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

Pour décider toute 3-CNF, la référence choisie calcule un compte par interpolation rationnelle puis teste s’il est positif. Le compteur sert aussi à choisir des contrôles par minimisation. Dans une branche non triviale à b variables libres, la forme multilinéaire d’au moins une équation est non nulle ; elle exclut au moins un point. Les b bits du compte suffisent. Si toutes les équations sont identiquement nulles, le compte 2^b se connaît sans relèvement. [[1 - Fiches de fond/11-sat-sous-exponentiel|Fiche 11 et versions du manuscrit]] · [Preuve du cycle](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0057.md)

Après j tours exacts, U survivants restent et au plus B_j=⌊2^n(3/4)^j⌋ sont de fausses solutions. U=0 donne NON. U>B_j donne OUI. Sinon tout compte candidat est au plus U et son reste modulo la première puissance de deux strictement supérieure à U le restitue exactement. Même en classant les candidats sans arrêt positif, le dernier minimum connu U et un module supérieur à min(U,B_j) déterminent exactement chaque compte par sa différence à U. La sélection requiert au plus ⌊n/log₂(4/3)⌋+1 tours contre les 3n spécifiés ; ce resserrement utilise la contraction déjà présente dans la publication. L’analyse de toute la décision reste polynomiale en la taille de l’entrée et en n, multipliée par 2^{O(n(log log n)²/√log n)}. [Algorithme, bornes et portée](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0057-reponse.md)

Une interface limitée aux résidus à précision uniformément sous-linéaire peut manquer même le verdict. Dans une paire de fichiers connexes à trois littéraux distincts par clause, n=6t+9, chaque vecteur de violations est constant sur des classes de 2^t affectations. Toute requête de précision au plus t retourne zéro sur les deux fichiers, quel que soit le choix des contrôles antérieurs. Les comptes finaux valent cependant 0 et 2^{4t+6}. À t=1, sur deux DIMACS de 199 octets, on trouve 0 et 1 024 solutions sur 15 variables. Le gain de précision valide utilise un minimum exact déjà disponible. Le témoin exclut la suffisance des seuls petits résidus, même adaptatifs. [Bilan et fichiers](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0057.md) · [Recherche par le sens](../../../laboratoire/07_EXPERIMENTS/CYC-0057/recherche-par-sens.md)

## Liaisons

- précise : [[1 - Fiches de fond/11-sat-sous-exponentiel|Compter les solutions de SAT en temps sous-exponentiel]] (précise la précision consommée par les requêtes de comptage de)
- s'appuie sur : [[1 - Fiches de fond/17-clauses-mixtes|Compter les interactions entre clauses après élimination des parités]] (applique le comptage de paramètres libres dans les fibres conditionnelles de)
- s'appuie sur : [[1 - Fiches de fond/16-coupures-affines|Un système facile peut avoir un rang exponentiel sur toutes les coupures équilibrées]] (utilise la structure de fibre d’une projection linéaire illustrée dans)

## Liens Obsidian

- Concept : [[Concepts/Décider la vacuité à partir de résidus et d'une borne sur les survivants|Décider la vacuité à partir de résidus et d’une borne sur les survivants]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Fiche d'origine, qui fait foi : [`fiches/66-precision-decision-compteur-de-zeros.md`](../../../fiches/66-precision-decision-compteur-de-zeros.md)
