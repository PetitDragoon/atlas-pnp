# Preuve de Riemann (Alpöge et Claude) : les travaux antérieurs qu'elle emploie

## Questions et réponses

**La preuve de Riemann de novembre 2026 n'emploie-t-elle que des idées nouvelles ?** Non. L'annonce de l'auteur cite ou utilise une trentaine de travaux antérieurs, de Gauss et Parseval à Gan, Gross et Prasad (2012). Le neuf tient en quatre pièces : une preuve des corps finis « par le seul signe », l'idée d'enchaîner les relèvements thêta pour fabriquer de la multiplicité, un déterminant « nativement automorphe », et des lemmes de recollement pour franchir la barrière des 2/3.

**Lesquels de ces travaux faut-il verser au second cerveau ?** Ceux qui sont des méthodes et dont la forme d'obstacle rejoint un blocage du carnet : annulation, multiplicité, positivité, taille contre divisibilité. La colonne « À verser » le dit pour chacun. L'ordre de rédaction suit le coût et le nombre de blocages touchés, jamais une proximité supposée avec P contre NP.

## Sources et convention

- Annonce d'Alpöge, 20 novembre 2026, 4 pages, chronologie en 20 points : `alpo.ge/remark.pdf` (texte extrait le 1er décembre). Fiche : `fiches/2026-12-01-resolution-riemann-par-releves-theta-iteres.md`.
- Colonne « Carnet » : nombre de fiches qui citent le travail au 2 décembre 2026, par recherche de mots dans `fiches/`. Le chiffre 1 désigne presque toujours la seule fiche Riemann.
- Les dates et attributions marquées `[de mémoire]` viennent de la mémoire de la direction : elles sont à vérifier avant d'écrire une fiche.

## Le relevé

| Travail | Auteur, date | Rôle dans la preuve (point de l'annonce) | Carnet | À verser |
|---|---|---|---|---|
| Méthode de Stepanov | Stepanov 1969 `[de mémoire]` | squelette de toute la preuve (p. 1 ; point 1) | 4 | **fiche de méthode** : multiplicité contre degré ; elle sert aussi la grille du schéma transportable |
| Version de Bombieri (Riemann–Roch) | Bombieri, Bourbaki 1973 | modèle de la fonction auxiliaire (via van Frankenhuijsen) | 4 | dans la même fiche que Stepanov |
| Riemann pour les courbes | Weil 1948 `[de mémoire]` | cas facile, reprouvé « par le seul signe » (p. 2) | 6 | mention suffisante |
| Conjectures de Weil | Deligne 1974 | idem ; la nouvelle preuve évite la cohomologie | 6 | mention suffisante |
| Formule explicite | Guinand 1948, Weil 1952 `[de mémoire]` | « avait le signe » ; somme de von Mangoldt pondérée (point 5) | 1 | **fiche de méthode** : positivité et annulation, lien avec le blocage « somme signée » |
| Annulation en racine carrée, Parseval itéré | Katz (sommes exponentielles) ; Parseval 1799 | Parseval itéré k fois remplace l'annulation des sommes de Gauss (point 5, note 3) | 2 | **fiche de méthode** : mécanisme d'annulation transportable |
| Hypersurface de Gabber | Gabber, dans un argument de Katz | inspire la quadrique « chemin » (note 3) | 0 | à identifier d'abord dans la source |
| Théorème de Bertini | Bertini 1882 `[de mémoire]` | signe défini par la cohomologie du milieu (note 3) | 0 | mention suffisante |
| Sommes de Gauss et loi de réciprocité | Gauss ; Eisenstein `[de mémoire]` | moyenne sur la famille χ ↦ χ(disc) (note 3) | 1 | mention suffisante |
| Thêta sur des revêtements de GL | Kubota 1969 ; Kazhdan et Patterson 1984 `[de mémoire]` | automorphie de la fonction de Möbius (point 3) | 0 | **fiche de résolution ou de méthode** : la pièce « automorphie » |
| Multiplication complexe, courbe ℂ/ℤ[ω], fibré de Poincaré | Deuring, Shimura–Taniyama `[de mémoire]` | interprétation de la quadrique (point 3) | 0 | mention suffisante |
| Correspondance thêta | Weil 1964 ; Howe 1979 `[de mémoire]` | outil central : chaîne U(X₀) → ⋯ → U(Xₘ) (point 8) | 3 | **fiche de méthode** : l'outil qui fabrique la multiplicité |
| Tours de Rallis, formule du produit scalaire | Rallis 1984 `[de mémoire]` | normes des relèvements, seesaw (points 9 et 12) | 1 | dans la fiche « correspondance thêta » |
| Seesaw | Kudla 1984 `[de mémoire]` | période du relèvement itéré = période de Bessel (point 12) | 1 | dans la fiche « correspondance thêta » |
| Conjectures de Gan, Gross et Prasad, périodes de Bessel | Gan, Gross, Prasad 2012 `[de mémoire]` | déterminants contenant les périodes (point 7) | 1 | **fiche de méthode** : périodes et entrelacement |
| Paramètres d'Arthur (π ⊞ μ) | Arthur 2013 ; Mok 2015 `[de mémoire]` | notation du relèvement (point 8) | 0 | mention suffisante |
| Formule de Chowla–Selberg | Chowla, Selberg 1967 | divisibilité prouvée (point 9) | 2 | dans une fiche « taille contre divisibilité » |
| Formule de masse de Siegel | Siegel 1935 `[de mémoire]` | divisibilité (point 9) | 1 | idem |
| « Weyl » | Weyl (loi ou équirépartition, à préciser) | divisibilité (point 9) | — | à identifier d'abord |
| Inégalité de pente de Bost | Bost 1996, géométrie d'Arakelov `[de mémoire]` | comparer taille et divisibilité (point 13) | 1 | **fiche de méthode** : l'analogue arithmétique de « zéros contre degré » |
| Théorie d'Iwasawa | Iwasawa 1959 `[de mémoire]` | tour d'extensions, analogue des 𝔽_{qⁿ} (points 11 et 19) | 1 | mention, sauf si un blocage demande un passage aux extensions |
| Formule des traces relative | Jacquet, années 1980 `[de mémoire]` | autre demi-plan, séries de Poincaré (point 16) | 1 | mention suffisante |
| Méthode des sommes de puissances | Turán `[de mémoire]` | piste évoquée, non retenue (point 5) | 0 | non |
| Intégrales de Mehta | Mehta, Dyson `[de mémoire]` | piste évoquée (point 5) | 0 | non |
| Conjecture de Vandiver, K-théorie de ℤ, Lichtenbaum | Vandiver ; Lichtenbaum 1973 `[de mémoire]` | affaiblissement prouvé pour les classes non tuées (point 17, note 6) | 1 | mention ; conséquence annoncée sur les groupes K de ℤ |
| Construction de Behrend | Behrend 1946 | choix de la tour (point 19), jugé sans doute inutile | 3 | déjà au carnet |
| Induction de Bałaban | Bałaban, groupe de renormalisation `[de mémoire]` | intuition de l'auteur (note 5) | 0 | non |
| Λ-anneaux, corps à un élément | Borger 2009 `[de mémoire]` | voie envisagée et laissée (note 5) | 0 | mention dans « ce qui avait échoué avant » |
| Argument de Siegel, groupe triangulaire (2, 3, 6) | prépublications d'OpenAI 2026 (famille 003, `[Inférence]` de l'agent) | « Stepanov sans multiplicité » (p. 2) | 1 | déjà au carnet (famille 003) |
| Critère de Riemann–Roch, fonctions de von Mangoldt et de Möbius, caractères de Dirichlet et de Hecke | classiques | objets du problème | 34 (Hecke) | non |

## Ce qui est neuf, d'après l'annonce

1. Une preuve des corps finis de nature Fourier, « par le seul signe », via qN = Mᵏ + R et Parseval itéré (p. 2, note 3).
2. Enchaîner les relèvements thêta pour fabriquer de la multiplicité, avec une chaîne de longueur √X proposée par Claude (p. 1 ; point 8).
3. Un déterminant « nativement automorphe » qui donne une multiplicité 2 sur O(2, n) (p. 3).
4. Les lemmes de coût et de recollement : arrêt à 2/3 a priori, « pgcd » à travers les caractères de Hecke, affaiblissement de Vandiver (points 14, 15 et 17).

## À verser, par ordre de rédaction proposé

Ordre par nombre de blocages du carnet touchés, puis par coût :
1. Stepanov–Bombieri : multiplicité contre degré (blocages « partie multilinéaire », « somme signée »).
2. Formule explicite de Guinand–Weil et positivité (« somme signée »).
3. Parseval itéré et annulation en racine carrée (« somme signée », « longueur 49 »).
4. Correspondance thêta, avec Rallis et le seesaw (« partie multilinéaire »).
5. Inégalité de pente de Bost : taille contre divisibilité (« partie multilinéaire »).
6. Périodes de Gan–Gross–Prasad.
7. Thêta sur les revêtements de GL.

Chaque fiche suit le gabarit `memoire/modele-fiche-resolution.md` (méthode), avec le champ « Rapport aux barrières ».

## Corrections du 2 décembre 2026

Une vérification bibliographique, faite par un agent Sonnet, est consignée dans [acces-aux-travaux](acces-aux-travaux.md). Elle donne, pour chaque travail, la référence exacte et l'accès légal (environ vingt textes gratuits et une douzaine de payants). Elle corrige le tableau ci-dessus sur les points suivants ; ces corrections priment sur le tableau.

- Stepanov 1969 ne traite que les courbes hyperelliptiques sur un corps premier ; l'extension vient de Schmidt (1976) et de Bombieri. Lire « Stepanov–Bombieri » pour le squelette.
- Bombieri : exposé 430 de 1972-1973, imprimé en 1974. Weil 1948 est un livre (Hermann) ; les conjectures datent de 1949 (*Bull. AMS* 55).
- Formule explicite : ajouter Weil 1972 (fonctions L d'Artin–Hecke, accès libre sur Math-Net.ru).
- Parseval : lu en 1799, imprimé en 1806. Chowla–Selberg : annoncé en 1949, démontré en 1967.
- Lichtenbaum : *Annals* 1972 ; 1973 est la contribution aux Lecture Notes 342.
- Le fibré de Poincaré n'est ni de Deuring ni de Shimura–Taniyama : c'est un objet de la théorie des variétés abéliennes, employé à côté de la multiplication complexe.
- Rallis 1984 donne les tours ; la formule du produit scalaire est postérieure (Rallis 1987, puis Kudla–Rallis).
- Bost : exposé de 1995, publié dans Astérisque 237 (1996) ; l'article de fond est dans *Duke Math. J.* 82 (1996).
- Gabber, « Weyl » et Bertini restent des hypothèses d'identification.
