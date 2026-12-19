# CYC-0089 · Errata de la version 2 de la démonstration

Auteur : direction, 7 décembre 2026, d’après l’[audit](../CRITICISM/CYC-0089-audit.md) (avis : accepté avec réserves, niveau 3). La [version 2](CYC-0089-v2.md) n’est pas modifiée ; cette note consigne les six réserves résiduelles de l’auditeur et l’énoncé à retenir pour chacune. Aucune ne touche un théorème qui porte les réponses du cycle.

## Questions et réponses

**La version 2 contient-elle une affirmation fausse ?** Une seule, accessoire : la proposition 10 (iii), étendue à tort aux corps finis. Elle vaut sur les rationnels. Aucune autre preuve ne l’emploie.

**Que faut-il lire à la place des phrases signalées ?** Les énoncés de la section « Portée exacte » de l’audit font foi. Les corrections ci-dessous les reprennent.

## Corrections

| | Endroit | Réserve de l’audit | Énoncé à retenir |
|---|---|---|---|
| N1 | Proposition 10 (iii) | Fausse sur 𝔽_p pour p ≤ Q. Témoin : 𝔽₃, f = X + 1, R = 2, Q = 6, deux entiers pairs d’accord (0 et 6) au lieu d’un au plus | La proposition 10 (iii) vaut sur ℚ, ou sur 𝔽_p avec p > Q |
| N2 | « Hypothèses réellement employées » | Garde « caractéristique 0 ou > Q », contraire à la section 9 | La famille V₀ f(W₀) et les majorations par fenêtre valent en caractéristique 0, ou p impair avec p ≥ R |
| N3 | Théorème 9 (iv) | L’ordre donné pour (3, 2, 2) est valide, mais ce n’est pas l’inverse de celui de la version 1 | Deux ordres valides existent : celui de la version 2 et l’inverse exact de la version 1, que vérifie `cert322` dans Lean |
| N4 | Obligation L17 et troisième réponse des « Questions et réponses » | « Réfuté pour R > Q(1 − 2/r) » dépasse la preuve | Seuls des points isolés sont réfutés (proposition 18). Pour r impair, la zone ouverte s’étend au moins jusqu’à R − 1 < Q(r − 1)²/r², soit 4Q/9 pour r = 3 |
| N5 | « On ne gagne qu’une constante » | Ambigu | Le gain possible d’une meilleure matrice porte sur la constante de l’exposant de ln(D/c), pas sur un facteur constant de c |
| N6 | `06_LEAN/CYC-0089/formalisation.md` | Décrit la version 1 : il cite le corollaire 15 adossé au manuscrit | Le théorème 15 de la version 2 (majoration démontrée dans le modèle) est hors de Lean, comme toute la chaîne du plancher sauf (P2) et (P6) |

## Ce que l’audit n’a pas couvert

La version 2 n’a pas de section d’antériorité ; l’antériorité du cycle est dans le dépôt [`litterature`](../../02_LITERATURE/CYC-0089-litterature.md), que l’auditeur n’a pas audité. Les exposés d’O’Donnell 2026 et de Kintali 2026, la fin de Majdoddin 2026 et l’original de Bar-Yossef 2011 n’existent qu’en PDF et n’étaient pas lus à la clôture.

**Mise à jour du 7 décembre 2026 au soir.** Ces quatre documents ont été téléchargés avec l’accord de l’auteur du carnet et lus par recherche de termes et lecture des passages trouvés ([dossier P](../../02_LITERATURE/route-3sat-2026-12-07/P-lecture-des-quatre-pdf.md)). Aucun ne contient la borne inférieure ni le plancher. Une attribution s’ajoute : la formule spectrale de la proposition 10 (i) est déjà dans O’Donnell 2026 (formules 5.4 et 5.8). Le théorème 8 de Bar-Yossef 2011 est une somme directe pour le coût en information ; le bloc triangulaire par blocs en est un analogue linéaire, pas une reprise. La borne acyclique de cet article (théorème 3) est énoncée pour des entrées binaires ; la version sur un corps quelconque reste celle que la démonstration prouve. Ces précisions viennent de la lecture complète des quatre documents, consignée dans leurs fiches.
