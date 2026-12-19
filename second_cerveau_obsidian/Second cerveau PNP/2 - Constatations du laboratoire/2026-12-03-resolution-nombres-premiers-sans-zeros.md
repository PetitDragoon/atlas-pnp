---
aliases:
  - "Résolution · Peut-on démontrer le théorème des nombres premiers sans passer par les zéros de la fonction zêta ?"
origine: "laboratoire"
releve: "2026-12-03"
source: "fiches/2026-12-03-resolution-nombres-premiers-sans-zeros.md"
---

# Résolution · Peut-on démontrer le théorème des nombres premiers sans passer par les zéros de la fonction zêta ?

Statut — Résultat publié (Selberg, *Annals of Mathematics* 1949 ; Erdős, *PNAS* 1949 ; prolongement prétentieux : Granville, Harper et Soundararajan, *Compositio* 2019 ; Koukoulopoulos, *Compositio* 2013). Article d'Erdős lu en entier sur le tirage à part ; § 2.4 d'Iwaniec et Kowalski lu dans l'extrait de la bibliothèque ; survol de Granville 2009 lu en entier ; article de Selberg 1949 non lu (accès payant) ; résumés seulement pour Granville, Harper et Soundararajan et pour Koukoulopoulos. Lecture par un agent Claude le 3 décembre 2026.  
Relevé — 2026-12-03  
Mots-clés — théorème des nombres premiers, preuve élémentaire, Selberg, Erdős, formule de Selberg, formule de symétrie, fonction de von Mangoldt, convolution de Dirichlet, inversion de Möbius, fonction de Liouville, théorème de Halász, fonctions multiplicatives prétentieuses, distance prétentieuse, Granville, Soundararajan, Koukoulopoulos, zéros de zêta, droite Re s = 1, problème de parité, combinatoire, contradiction, asymptotique exacte sans fonction analytique auxiliaire  
Concepts — transfert, asymptotique, comptage

## Questions et réponses

**Comment obtenir la densité exacte des nombres premiers quand on ne sait les compter qu'à un facteur constant près, sans passer par une fonction analytique et l'emplacement de ses zéros ?** On cherche une combinaison pondérée de nombres premiers et de produits de deux nombres premiers dont la somme se calcule exactement, par une simple identité entre fonctions arithmétiques. Cette identité couple le comportement des premiers autour de x et autour de x/p. Un argument par l'absurde sur les plus grande et plus petite densités limites montre alors qu'elles sont égales. Aucune variable complexe n'intervient.

**Que démontrent Selberg et Erdős avec la formule de Selberg, et que lui ajoute la théorie « prétentieuse » de Granville et Soundararajan ?** Selberg prouve élémentairement Σ_{p≤x}(log p)² + Σ_{pq≤x} log p log q = 2x log x + O(x) (énoncé d'Erdős, p. 374). Erdős en tire que tout intervalle (x, x(1+c)) contient au moins δ(c)x/log x premiers, puis Selberg et lui en déduisent π(x) ~ x/log x (p. 375). La théorie prétentieuse remplace la question des zéros par une question de distance entre fonctions multiplicatives : par le théorème de Halász, une moyenne grande force la fonction à « se faire passer » pour n^{it} (Granville 2009, p. 164).

**Que ne donne pas cette route ?** Des restes aussi bons que la méthode analytique : Bombieri et Wirsing obtiennent par cette voie une erreur en x/(log x)^A, alors que la région sans zéros donne x·exp(−c√log x) (Iwaniec et Kowalski, p. 39). Elle ne dit rien de l'hypothèse de Riemann, et Granville juge improbable qu'une approche purement multiplicative exclue les zéros de Siegel (p. 170).

## En mots simples

On veut savoir combien d'objets rares il y a jusqu'à une borne, avec le bon rapport, pas seulement le bon ordre de grandeur. La méthode connue passait par une fonction auxiliaire d'une variable complexe : il suffisait de savoir qu'elle ne s'annule pas sur une certaine droite. Cette dépendance gênait, parce que pour d'autres comptages on ne contrôle pas les annulations de la fonction auxiliaire. La solution trouve une quantité mixte, les objets rares plus les produits de deux d'entre eux, qu'une identité élémentaire permet de compter exactement. Il reste à séparer les deux contributions : un raisonnement par l'absurde montre que si les objets étaient plus denses à une échelle, l'identité les forcerait à être moins denses à une échelle voisine, ce qui contredit leur croissance.

## Ce qui a débloqué

- **Familles** — combinatoire, contradiction
- **Sphère de départ** — théorie des nombres (distribution des nombres premiers ; preuve de 1896 par l'analyse complexe et l'absence de zéros de ζ sur la droite Re s = 1)
- **Transformation** — remplacer l'information analytique sur les zéros par une identité de convolution entre fonctions arithmétiques (Λ * Λ + Λ·log = μ * log²), qui donne une asymptotique exacte pour une somme mixte de premiers et de produits de deux premiers, puis transférer cette asymptotique aux premiers seuls par un argument d'extremum sur les densités limites
- **Sphère d'accueil** — théorie des nombres (fonctions arithmétiques, inversion de Möbius), analyse (arguments réels de type taubérien sur lim inf et lim sup, sans variable complexe)
- **Outil** — formule de Selberg (Iwaniec et Kowalski, (2.32), p. 38) ; chez Erdős, la notion de « bons » premiers p pour lesquels ϑ(x/p) suit la densité extrême, et la relation a + A = 2 entre densités inférieure et supérieure (lemme 2, p. 379-380) — ancrage : « Erdős en tire que tout intervalle (x, x(1+c)) contient au moins δ(c)x/log x premiers »
- **Hypothèse qui rend l'outil applicable** — Selberg obtient (1) par des moyens élémentaires ; la preuve n'utilise que les bornes de Tchebychev (0 < a, A ≤ 1,5), la formule de Mertens Σ log p/p = log x + o(log x), la croissance de ϑ, et seulement un reste o(x log x) dans (1) (Erdős, p. 375)
- **Forme d'obstacle levé** — il fallait un rapport exact entre le nombre d'objets rares et sa prédiction, alors qu'on savait seulement l'encadrer à un facteur constant près, ou l'obtenir par les zéros d'une fonction analytique qu'on ne contrôle pas pour d'autres sommes
- **Ce que l'outil ne donne pas** — un bon terme d'erreur (Iwaniec et Kowalski, p. 39) ; l'hypothèse de Riemann ; l'exclusion des zéros de Siegel (Granville 2009, p. 170) ; seule, la formule de Selberg perd un facteur deux sur les bornes supérieures pour les premiers, perte que Tao rattache au problème de parité (Tao 2014, notes 1, § 5)
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet (résultat de théorie des nombres, ni borne inférieure ni séparation de classes)

## Comment la preuve marche

D'après Erdős 1949, dans l'ordre où il présente les étapes :

1. Formule (1) de Selberg (p. 374). Iwaniec et Kowalski la dérivent en ouvrant la convolution Λ₂ = μ * log² et en appliquant Mertens et Tchebychev (p. 38-39).
2. Fait III (p. 376) : de (1), ϑ(x₂) − ϑ(x₁) < 2(x₂ − x₁) + o(x₂). La somme mixte borne donc la croissance de ϑ par le double de la longueur ; c'est la perte d'un facteur deux.
3. Preuve de (2) par l'absurde (p. 376-379). Soit C la borne supérieure des c tels que ϑ[x(1+c)] − ϑ(x) = o(x) pour des x arbitrairement grands. Le lemme 1 montre que, pour ces x, presque tous les premiers p ≤ x(1+C), au sens de Σ log p/p, sont « bons » : ϑ[(x/p)(1+C)] − ϑ(x/p) vaut 2Cx/p + o(x/p). Une chaîne de bons premiers aux écarts contrôlés force alors ϑ à croître de plus de 1,6 fois la longueur, ce qui contredit ϑ(x) ≤ 1,5x.
4. Déduction du théorème par Selberg (p. 379-381). Le lemme 2 donne a + A = 2. On suppose a < A. Le lemme 3 montre que là où ϑ(x) ≈ Ax, presque tous les ϑ(x/p) valent environ a·x/p. Le lemme 4 montre qu'en x/(p₁p_j) la densité revient à A. Combiné à (2), qui garantit des premiers dans tout intervalle multiplicatif, ceci produit c·log x intervalles disjoints de « mauvais » premiers, ce qui contredit le lemme 1.
5. Preuve simplifiée commune (§ 5, p. 382-383), qui n'a plus besoin de (2) mais garde l'idée. `[Inférence]` Le mécanisme est une symétrie : l'identité couple x et x/p, si bien qu'un excès de densité à une échelle impose un défaut à l'échelle complémentaire.

Prolongement prétentieux, d'après Granville 2009 :

6. Le théorème équivaut à Σ_{n≤N} λ(n) = o(N) pour la fonction de Liouville (p. 161-162).
7. Halász (1975) : une moyenne de f grande force f à « se faire passer » pour n^{it} avec t petit, au sens où Σ_{p≤N}(1 − Re f(p)p^{−it})/p reste bornée (p. 164). La distance 𝔻(f, g; x) correspondante vérifie une inégalité triangulaire (p. 165).
8. Preuve prétentieuse de ζ(1 + it) ≠ 0 (p. 166) : un zéro forcerait p^{−it} à se faire passer pour −1. Alors p^{−2it} se ferait passer pour 1, ce qui donne un pôle en 1 + 2it, contradiction. Cette étape utilise encore ζ dans Re s > 1, sans contour ni région sans zéros.
9. Koukoulopoulos (2013) obtient par cette voie le théorème des nombres premiers en progressions arithmétiques, sous la forme la plus forte connue, par une preuve qu'il dit « largely elementary » (résumé arXiv). Granville, Harper et Soundararajan (2019) redémontrent Halász de façon plus souple, puis en tirent des preuves plus simples des théorèmes de Hoheisel et de Linnik (résumé arXiv).

## Travaux antérieurs employés

Liste établie d'après les notes et l'introduction d'Erdős 1949 et le § 2.4 d'Iwaniec et Kowalski ; pour la branche prétentieuse, d'après la bibliographie de Granville 2009. Le texte de Selberg 1949 n'a pas été lu.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Tchebychev, encadrement de ϑ(x) | 1852 | Faits I et IV : 0 < a et A ≤ 1,5 (Erdős, p. 375-376) | à verser · `[de mémoire]` pour la date |
| Mertens, Σ log p/p = log x + O(1) | 1874 | Fait II, utilisé à chaque comptage de « mauvais » premiers | à verser · `[de mémoire]` pour la date |
| Landau, *Handbuch* ; Ingham, *The Distribution of Prime Numbers* | 1909 ; 1932 | Notes 2 et 4 d'Erdős : équivalence entre π(x) ~ x/log x et ϑ(x) ~ x, faits élémentaires | non versé : manuels de référence |
| Selberg, preuve élémentaire du théorème de Dirichlet | 1949 | Erdős l'utilise pour les progressions arithmétiques (note 3, p. 375) | à verser |
| Halász, valeurs moyennes des fonctions multiplicatives | 1971, 1975 | Théorème central de la branche prétentieuse (Granville 2009, p. 164) | à verser |

## Ce qui avait échoué avant

- **Croyance en une hiérarchie des méthodes.** Hardy, notamment, tenait le théorème pour « profond » parce qu'il exigerait l'analyse complexe. La preuve de Wiener par un théorème taubérien avait ébranlé cette idée, mais elle utilisait encore ζ sur la droite Re s = 1 (notice encyclopédique « Prime number theorem » `[lu]`). Opinion, pas impossibilité démontrée.
- **Méthodes élémentaires antérieures.** Les encadrements de Tchebychev donnent le bon ordre de grandeur mais pas le rapport limite `[de mémoire]` ; Erdős les utilise comme faits I et IV. Tentative arrêtée.
- **Après 1949.** Iwaniec et Kowalski expriment des « sentiments mitigés » : les méthodes de contour dans la région sans zéros restent plus simples et donnent de meilleurs restes (p. 39). Ils notent que toutes les améliorations du reste passent encore par la non-annulation de ζ, en principe selon l'idée de Hadamard et de la Vallée Poussin (p. 40).

## Ce qui se transporte et ce qui ne se transporte pas

- `[Inférence]` Se transporte : un raisonnement qui ne demande que des identités de convolution et une moyenne de fonction multiplicative. Rien n'y dépend des zéros d'une fonction L particulière. C'est l'ingrédient que la branche prétentieuse généralise à toute fonction multiplicative de module au plus un, par le théorème de Halász (Granville 2009, p. 164) et ses variantes en progressions (p. 168-171).
- `[Inférence]` Le squelette transporté est : asymptotique exacte d'une quantité mixte, puis argument d'extremum qui sépare les contributions. La perte d'un facteur deux, liée à la parité (Tao 2014, notes 1, § 5), montre que la quantité mixte seule ne suffit pas : il faut l'ingrédient de monotonie ou de « pas de premiers dans un intervalle » (le fait (2) d'Erdős).
- Ne se transporte pas : l'ordre du reste. La voie élémentaire reste moins précise que la voie analytique (Iwaniec et Kowalski, p. 39). Selon Granville, la question des zéros de Siegel ne se tranchera sans doute pas par la seule théorie arithmétique des fonctions multiplicatives (p. 170).

## Sources

- P. Erdős, « On a new method in elementary number theory which leads to an elementary proof of the prime number theorem », *Proc. Nat. Acad. Sci. USA* 35 (1949), 374-384, [tirage à part sur la page de l'Institut Rényi](https://static.renyi.hu/~p_erdos/1949-02.pdf) `[lu]` (p. 374-384, en entier).
- A. Selberg, « An elementary proof of the prime-number theorem », *Annals of Mathematics* 50 (1949), 305-313, doi:10.2307/1969455 `[résumé seulement]` (par Erdős et Iwaniec et Kowalski ; texte payant non lu).
- H. Iwaniec et E. Kowalski, *Analytic Number Theory*, AMS, 2004, § 2.4, p. 38-40 `[lu]` (extrait de texte de la bibliothèque locale).
- A. Granville, « Pretentiousness in analytic number theory », *J. Théor. Nombres Bordeaux* 21 (2009), 159-173, [Centre Mersenne](https://doi.org/10.5802/jtnb.664) `[lu]` (en entier).
- A. Granville, A. J. Harper et K. Soundararajan, « A new proof of Halász's theorem, and its consequences », *Compositio Math.* 155 (2019), 126-163, [arXiv 1706.03749](https://arxiv.org/abs/1706.03749) `[résumé seulement]`.
- D. Koukoulopoulos, « Pretentious multiplicative functions and the prime number theorem for arithmetic progressions », *Compositio Math.* 149 (2013), 1129-1149, [arXiv 1203.0596](https://arxiv.org/abs/1203.0596) `[résumé seulement]`.
- T. Tao, « 254A, Notes 1: Elementary multiplicative number theory », 2014, § 5 (formule de symétrie de Selberg, (72), corollaire 61, parité) `[lu]` (lecture par un outil de résumé de page) ; « 254A, Notes 2 », introduction `[lu]` (idem).
- Notice encyclopédique « Prime number theorem », section sur les preuves élémentaires `[lu]` (Wikipédia, consultée le 3 décembre 2026).
- Tchebychev, Mertens, Landau, Ingham, Halász, Hadamard et de la Vallée Poussin `[de mémoire]` ou par les sources ci-dessus.

## Ce que le carnet savait déjà

- `python3 -B memoire.py mots "Selberg Erdős nombres premiers élémentaire"` : aucune fiche ne contient tous les mots ; les plus proches sont les familles 025, 022, 028, 024, 142, 021, 184, 160, 007 et la fiche de résolution de Riemann. La famille 028 cite Selberg 1950 comme outil, sans la preuve élémentaire.
- `memoire.py mots "prétentieux Granville Soundararajan Halász"` : familles 007, 023, 026, 006. La famille 007 (corrélations de Liouville) emploie la distance prétentieuse de Granville et Soundararajan 2007 comme hypothèse, sans exposer la méthode.
- `mots_sens.py` sur « Comment démontrer le théorème des nombres premiers sans analyse complexe ni zéros de la fonction zêta ? » : familles 026, 003, 028, 142, 012, la fiche de résolution de Riemann, familles 013, 024, 011, 007. Aucune ne traite la preuve élémentaire.
- `rg -n "Selberg|prétenti" fiches/` : la fiche de Riemann (Chowla–Selberg, autre travail), les familles 022, 025, 028, 178, 252, et une seule occurrence de « prétention » (famille 007).
- Le catalogue des preuves transportables (cas 1) donnait Selberg et Erdős `[de mémoire]` et Granville, Harper et Soundararajan `[résumé seulement]`. Cette fiche lit Erdős en entier. Elle corrige un point : la preuve prétentieuse de Granville 2009 utilise encore ζ dans le demi-plan Re s > 1 (p. 166). La version entièrement multiplicative passe par Halász.
- Bilan : le carnet ne contenait aucune fiche sur la preuve élémentaire ni sur la méthode prétentieuse.

## Liaisons

- s'appuie sur : [[3 - Veille OpenAI Math/openai-math-007|Famille 007 · Corrélations de Liouville et comptage des clauses par intersections]] (s'appuie sur la distance prétentieuse entre fonctions multiplicatives, pour la branche de Granville et Soundararajan, de)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-03-resolution-nombres-premiers-sans-zeros.md`](../../../fiches/2026-12-03-resolution-nombres-premiers-sans-zeros.md)
