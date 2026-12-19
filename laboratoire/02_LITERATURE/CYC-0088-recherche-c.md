# CYC-0088 · Seconde recherche avec les mots de C

Direction de la route « Importer une séparation algébrique », 7 décembre 2026, après l'ouverture des trois rapports (phase 5).

## L'idée de C, dans ses mots

1. **Thèse.** Dans la branche d'étirement, le circuit supposé n'est consommé qu'une fois, à l'entrée, sous forme de structure (S). Il y devient un point de l'image du « parse map » universel Y. La première étape qui casse est l'identification « composante de degré n de [C] = f_n » (l. 289–296 avec l. 329). Le témoin est C'' = C + (Z_(1,0)² − Z_(1,0))·Z_(2,0)⋯Z_(n,0).
2. **Affinement.** F ne lit que les cases du motif (l. 743). La branche réfute donc l'énoncé plus fort où seule la projection sur le motif de la composante de degré n coïncide avec c.
3. **Seconde idée, que C juge la plus utile.** La réparation naturelle par les valeurs (Y^V(X)_x = C_X(e_x)) casse en deux endroits. À l'évaluateur de Kronecker (l. 517–525), il faudrait la valeur de l'extension multilinéaire hors du cube. Au traitement par lots (l. 854–868), une requête coûterait son degré. Sur F₂, le contournement par Möbius coûte une évaluation complète, d'ordre M, par requête : on retombe sur la « diagonalisation contre une borne linéaire au mieux » que le texte écarte lui-même (l. 161–162).
4. **Barrière.** C invoque la relativisation (oracle PSPACE-complet, Baker–Gill–Solovay 1975), et non l'algébrisation.

## Requêtes tapées et ce qu'elles ont rendu

Par les mots (`python3 -B memoire.py mots …`) :

- `"diagonalisation borne linéaire requête degré"` : aucune fiche ne contient tous les mots. Les plus proches sont 60 (décision du bord), « deux preuves de VP ≠ VNP par la méthode », 12, la résolution VP ≠ VNP, « prouver une absence », la famille 110 et la résolution MA_EXP hors de P/poly. Aucune ne traite l'économie « degré par requête ».
- `"projection motif composante set-multilinéaire"` : les blocages du 6 décembre et de la partie multilinéaire, « deux preuves », la résolution VP ≠ VNP, la parité hors de AC⁰[p]. Aucune ne dit que la preuve ne lit que le motif.
- `"Möbius valeurs cube coefficients"` : seule la famille 007 répond, et elle est hors sujet.

Par le sens (`mots_sens.py --index ~/.cache/second-cerveau/pnp … -k 8`) :

- « Réparer une preuve de borne inférieure algébrique en lisant seulement les valeurs du circuit sur le cube : l'évaluation de Kronecker et le coût par requête égal au degré ». Rangs : la veille sur la barrière de localité, le blocage du 6 décembre (§ Conditions de réexamen), le blocage multilinéaire (§ Ce qui débloquerait : « une version des preuves de VP ≠ VNP qui ne lise que les valeurs »), la fiche 15, puis les veilles OpenAI 139 et 119.
- « Une preuve de borne inférieure qui ne lit que la partie set-multilinéaire de la composante homogène prouve-t-elle trop ? ». Rangs : le blocage multilinéaire (§ Témoin), la barrière de localité, les arbres algébriques, le blocage du 6 décembre, la magnification, Williams. Aucune fiche ne pose la question.
- « Diagonalisation contre des circuits : pourquoi elle ne donne qu'une borne linéaire sans économie par requête ». Rangs : « deux preuves » (§ La méthode commune), MA_EXP hors de P/poly, magnification, Williams. Aucune ne reprend les l. 161–167.

Sur le web (requêtes génériques, sans donnée du projet) :

- « set-multilinear component extraction arithmetic circuit hardness permanent coefficient extraction » : travaux sur les modèles set-multilinéaires et leur reconstruction (Håstad ; Bhargava, Saraf et Volkovich ; Raja et Bharadwaj 2021, arXiv:2109.10094). Aucun ne traite la projection set-multilinéaire d'un circuit général comme classe, ni la question « la preuve prouve-t-elle trop ».
- « diagonalization arithmetic circuits functional computation boolean cube Kronecker substitution multilinear extension lower bound barrier » : Chen, Hu et Ren 2025 (arXiv:2511.14038, nouvelles barrières d'algébrisation) et la barrière de Raz pour les circuits multilinéaires. Rien sur la diagonalisation face à des circuits fonctionnels.

## Ce que la bibliographie avait déjà

Le dossier du bibliothécaire (`CYC-0088-sources.md`) contient déjà les points 1 et 3 :

- le circuit n'entre qu'à un endroit, et le témoin C′ est le même que le C'' de C ;
- la voie « changer de format » Y_val(X) = (T_X(e_x))_x et le coût « une requête coûte son degré » (l. 166–167, 854–868, 1292).

Il ne contient pas trois idées de C :

- l'affinement au motif (point 2). Le bibliothécaire écrivait au contraire que les formes D_a lisent toutes les coordonnées. A et B ont trouvé l'affinement de leur côté, chacun à partir de la l. 743 ;
- la conclusion « on retombe sur la borne linéaire des l. 161–162 » ;
- le contournement par Möbius sur F₂.

Le point 4 est classique ; le carnet a l'algébrisation, qui est plus forte.

Verdict — retrouvée par la bibliographie

Test — L'idée de C vaut si le rédacteur établit, ligne à ligne : (i) qu'aucune étape des §§ 4–9 ne lit le circuit autrement que par le point de l'image de Y ; (ii) que l'évaluateur des l. 517–530 et la boucle par lots des l. 854–868 sont bien les deux endroits où la réparation par les valeurs échoue, avec le coût chiffré face au budget X₀ = r·n^(1−ξ). Elle serait réfutée par un évaluateur en temps poly(M) de Σ_x a^(e(x)) C_X(e_x) qui ne demande que des valeurs booléennes, ou par un traitement par lots de r évaluations booléennes en Õ(rn).
