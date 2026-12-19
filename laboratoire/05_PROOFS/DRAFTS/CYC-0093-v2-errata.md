# CYC-0093 · Errata de la version 2

Auteur : direction, 8 décembre 2026, d’après l’[audit](../CRITICISM/CYC-0093-audit.md) (accepté avec réserves N1 à N4). Aucune réserve ne demande de nouvelle version. La [version 2](CYC-0093-v2.md) n’est pas modifiée ; ce fichier se lit à côté.

## Questions et réponses

**Un énoncé de la version 2 est-il faux ?** Non. Les réserves portent sur deux résumés qui omettent des seuils, et sur ce que valent les sources citées.

**Que faut-il lire autrement ?** Dans les « Questions et réponses » et dans la comparaison de la section 4.6, chaque plancher vaut à partir d’un seuil en n donné dans son théorème, et la majoration vaut sur les rationnels.

## Réserves de l’audit

| Réserve | Où | Ce qu’il faut lire |
|---|---|---|
| N2 | « Questions et réponses » ; section 4.6 « Comparaison » | Le plancher sans source (théorème 26) vaut pour n ≥ 2 et n ≥ 32·ln(2n)/(θ·ln ln(2n)). Le plancher du théorème 27 vaut pour n ≥ n_A(C_e, p, θ), non chiffré. La majoration du théorème 29 vaut pour n ≥ 2^{2^{16}} et sur les rationnels (elle emploie la matrice V₀ f(W₀) du cycle 89) |
| N1 | Théorèmes 16 et 27 | La parution en revue d’Arora 2008 n’est pas donnée par la notice arXiv ; elle vient de la ligne de bibliographie du carnet. La preuve du théorème 3.1 n’est qu’esquissée dans l’article, qui renvoie à la version longue de Lee 2005, en PDF, non ouverte |
| N3 | Théorèmes 16 et 27 | Aucune constante n’est chiffrée : C_e et p viennent de la source, qui ne les donne pas. Ces deux énoncés sont des ordres de grandeur |
| N4 | « Portée » | L’énoncé « aucun choix d’horaires ne donne E*_libre = O(n^{1−δ}) sur 𝓕(λ₀) » demande une suite infinie de formules dans 𝓕(λ₀), donc Brito 2022 (énoncé relu par le bibliothécaire, le contradicteur et l’auditeur ; preuve non lue) ou toute autre famille d’expanseurs bipartis 3-réguliers à trou spectral |

## Ce que personne n’a vérifié

- Les preuves d’Arora 2008 (Lee 2005), de Chang 2024 et de Brito 2022.
- L’asymptotique des théorèmes 27 à 29 au-delà des grilles calculées : elle repose sur des relectures concordantes du contradicteur et de l’auditeur.
- Le lemme de mélange sur le double revêtement de Petersen n’a pas été rejoué par l’auditeur (il l’a été par le rédacteur, contrôle C9).
