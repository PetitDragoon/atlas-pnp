# CYC-0072 · Audit

Auditeur indépendant, 29 novembre 2026. Pièces lues : `formalisation`, `experience`. Code propre, en mémoire, sans import du dépôt.

## 1. Table R1 — recalculé

Les 21 lignes sont retrouvées à l'identique : **aucune divergence**, ni avec R1 ni avec la sortie de l'expérience. Recalculé en plus :

- glace : 48 échecs sur 216 pour la majorité comme pour la minorité (le « résultat sur papier » est confirmé) ;
- formules générales des clauses (largeurs 2 à 5), des parités isolées (arités 3 à 6) et des quotas signés (512 relations, arités 3 à 6) : aucun écart ;
- couple « exactement un » → « pas tous égaux » : 36 polymorphismes ternaires, seuil alterné accepté, parité ternaire rejetée.

## 2. Gabarits R2 — recalculé, sous reconstruction

L'expérience ne liste pas les relations ; je les ai reconstruites d'après les intitulés. Douze reconstructions retrouvent l'effectif publié. Verdict : **neuf NP-complets, quatre polynomiaux, exact** (CYC-0003 : 1,V ; F64 : M ; CYC-0045 : M,X ; A-169 : H,V,M).

Réserve : **F61** (8 relations) n'est pas reconstructible de façon unique. Deux lectures signées donnent un masque vide, mais parités paires + garde positive conservent la constante 0, et parité impaire ternaire + garde positive conservent la constante 1. Cette ligne dépend du relevé des signes.

## 3. Glace — recalculé

Énoncé testable tel quel (degrés pairs, quota demi-degré, au plus deux occurrences, boucles admises). Le critère de parité décide **exactement** la satisfaisabilité :

- exhaustif : 714 018 instances étiquetées (un et deux sites de degré 4 en appariements partiels, mélanges de degrés 2, 4, 6, trois sites de degré 4 en appariement parfait), 0 écart ;
- aléatoire : 200 000 instances de 3 à 6 sites, dont 167 983 recoupées par énumération directe, 0 écart.

Non testé : construction effective, temps linéaire, phrase sur le flot à liaisons opposées (lue). Nécessité et fermeture eulérienne revérifiées à la main.

## 4. Comptage — lu

Phrase correcte de mémoire (affine : polynomial ; sinon #P-complet). Délimitation **partielle** : seul le « type de réduction » est marqué à contrôler, alors que l'énoncé, le titre et l'année ne sont pas contrôlés non plus. À aligner sur la mention employée pour Schaefer.

## 5. Résidu R5 — lu

Les deux candidats sont formulés comme questions avec vérification bibliographique à faire ; aucune nouveauté revendiquée. Préciser « non tranchées par les documents consultés » pour écarter la lecture « ouvertes dans la littérature ».

## 6. Niveau et décision

- **Niveau 3** pour les faits finis : masques de R1, masques de R2 hors F61, critère de décision de la glace.
- **Niveau 2** pour le reste : verdicts adossés à Schaefer et à Creignou–Hermann non contrôlés, colonne R3 entièrement « source à contrôler », F61, temps linéaire.
- Niveau 4 exclu : aucun Lean compilé.

**Décision conseillée : poursuivre**, avec trois corrections mineures : publier la liste explicite des relations de chaque gabarit (F61 d'abord), contrôler les deux sources, figer le lemme Lean du masque de la glace (vrai : les six opérations échouent).

Aucune erreur trouvée dans les tables.
