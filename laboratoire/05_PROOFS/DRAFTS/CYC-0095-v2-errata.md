# CYC-0095 · Errata de la version 2

Auteur : direction, 10 décembre 2026, d’après l’[audit](../CRITICISM/CYC-0095-audit.md) (accepté avec réserves N1 à N4). Aucune réserve ne touche une preuve ni ne demande de nouvelle version. La [version 2](CYC-0095-v2.md) n’est pas modifiée ; ce fichier se lit à côté.

## Questions et réponses

**Un énoncé de la version 2 est-il faux ?** Non. Une phrase de la proposition 16 emploie un « coût déclaré » qui n’est pas le coût du modèle, et un renvoi désigne le mauvais programme.

**Que faut-il lire autrement ?** La conclusion de la proposition 16 se lit sur les paramètres, pas sur le coût. Les contrôles numérotés C1 à C18 sont ceux de `experience_v2.py`.

## Réserves de l’audit

| Réserve | Où | Ce qu’il faut lire |
|---|---|---|
| N1 | Proposition 16 (profil qui arrête l’argument par familles aléatoires) | Le profil est décrit par ses paramètres : taille des groupes s, nombre de lignes (n/s)·d, ordre q. Avec N = 3·n^{1/3} points et q ≈ n^{2/3}, le terme de Taylor du modèle, C(n, min(q, ⌊n/2⌋)), vaut environ 2^{(1/3)·n^{2/3}·log₂ n}, au-dessus de n^{2/3}·√log n. La conclusion « la chaîne du théorème 13 ne peut pas dépasser n^{2/3}·√log n » reste juste, parce que cette chaîne ne minore que le plus grand des trois paramètres. Elle vaut aussi pour le coût du modèle avec N ≈ n^{1/3}·log n points : q ≈ n^{2/3}/log n, et le terme de Taylor est alors d’ordre n^{2/3} |
| N2 | Section 0, « Marques » | Lire `experience_v2.py` à la place de `experience.py` : c’est la version qui fait foi, et elle seule contient C16 à C18 |
| N3 | Théorème 13, lecture asymptotique | Le théorème est démontré pour chaque formule de 𝓕(λ₀). La lecture « 2^{Ω(n^{2/3})} sur une famille infinie » demande que 𝓕(λ₀) contienne des formules pour une infinité de n, donc λ₀ > 2√2 et Brito 2022 (énoncé relu au cycle 93, preuve non lue). Pour λ₀ < 2√2, la famille est finie (Nilli 1991, cité, non relu) |
| N4 | Hors de la pièce | Le cadrage du 9 décembre écrivait que la chute de rang « ne dépasse pas » √n : c’est réfuté par le théorème 13. La fiche du cadrage reçoit une correction, et l’affirmation est inscrite à la mémoire des échecs |

## Ce que l’audit ajoute

L’auditeur a refait la fin de la preuve par une optimisation directe sur la probabilité π, sans les trois cas. Il trouve que la chaîne exclut tout coût sous environ 0,080·θ·n^{2/3}, alors que la version 2 annonce θ·n^{2/3}/29,1, soit 0,034·θ·n^{2/3}. Cette meilleure constante est calculée en flottants ; elle n’est pas démontrée ici.

## Ce que personne n’a vérifié

- Les preuves des théorèmes 8.1 et 8.3 de Dias 2026, de Brito 2022, de Nilli 1991 et de Hoeffding 1963.
- Une réimplémentation indépendante des douze petites instances de l’explorateur B ; ses témoins de somme (instances I6, I8, I11, I12) ne sont rejoués par personne.
- Les sorties de l’explorateur A sur 46 instances (nombre de lignes du schéma par horaires entre 0,8·c et 2·c).
