---
aliases:
  - "Famille 029 · Racines primitives pour une ou plusieurs bases fixées"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-029/README.md"
---

# Famille 029 · Racines primitives pour une ou plusieurs bases fixées

Statut — Prépublications de théorie des nombres. Aucun appui établi pour une conclusion P/NP du laboratoire.  
Relevé — 2026-11-28  
Mots-clés — racine primitive, conjecture d’Artin, ordre multiplicatif, directions du tore  
Concepts — comptage, asymptotique, borne, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 18)

## Questions et réponses

**Pour quels nombres premiers les puissances d’une base fixée parcourent-elles toutes les classes non nulles, et peut-on l’exiger pour plusieurs bases à la fois ?** Pour une base entière admissible, M1 annonce un minorant du nombre de ces premiers dans chaque intervalle considéré. Pour une liste fixée de bases premières positives distinctes, M2 obtient un minorant du même ordre sous quatre hypothèses explicites.

**Pour quelles bases fixes M1 affirme-t-il l’existence d’une infinité de premiers admettant cette racine primitive ?** La base entière doit être différente de −1 et ne pas être un carré. Pour de grands x, au moins une constante dépendant de la base fois x/(log x)² premiers entre x et 2x lui donnent l’ordre p−1.

**Pourquoi une racine primitive modulo 11 ne garantit-elle pas que les clauses engendrent le tore ?** L’ordre multiplicatif concerne les unités du corps. Le détecteur du tore a besoin de deux directions additives indépendantes parmi les pas effectivement présents.

## En mots simples

En multipliant une base par elle-même, on voudrait visiter tous les restes non nuls avant de revenir au premier. On cherche beaucoup de nombres premiers pour lesquels cela arrive. Pour une base, on contrôle les facteurs qui pourraient raccourcir le parcours. Pour plusieurs bases, on part des mêmes candidats et on retranche ceux qui échouent pour au moins une base. Ce dernier comptage suppose quatre estimations et garde la liste des bases fixée.

## Ce qui a débloqué

- **Familles** — combinatoire, décomposition
- **Sphère de départ** — théorie des nombres
- **Sphère d’accueil** — théorie des nombres
- **Outil** — M1 contrôle les diviseurs de l’indice grâce à la factorisation du prédécesseur du premier. — ancrage : « Pour obtenir son minorant, M1 impose une factorisation de $p-1$ et borne le nombre de premiers pour lesquels un facteur premier divise encore l’indice $(p-1)/\operatorname{ord}_p(a)$. »
- **Hypothèse qui rend l’outil applicable** — M2 suppose quatre entrées analytiques et de crible pour une liste fixée de bases premières distinctes. — ancrage : « M2 suppose quatre résultats (hypothèses 3.1, 4.1, 5.1 et 5.2) de M1 et de ses sources, portant sur une région sans zéros pour les fonctions $L$ de Hecke, une estimation bilinéaire de type II avec marquage, un crible par blocs et la densité des entiers sans petit facteur premier. »
- **Forme d’obstacle levé** — Garder suffisamment de premiers après exclusion des échecs de chacune des bases. — ancrage : « Leur réunion reste négligeable parce que la liste est fixée avant le passage à la limite. »
- **Ce que l’outil ne donne pas** — Le minorant simultané dépend de la liste.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que comptent les deux manuscrits

Pour un nombre premier $p$ qui ne divise pas l’entier $a$, les puissances successives de $a$ modulo $p$ finissent par revenir à 1. Le premier exposant positif où cela arrive est l’ordre multiplicatif de $a$. Si cet ordre vaut $p-1$, toutes les classes non nulles ont été visitées. On dit alors que $a$ est une racine primitive modulo $p$.

**M1 fixe une base et fait varier le nombre premier.** Pour tout entier $a$ distinct de $-1$ et qui n’est le carré d’aucun entier, le manuscrit annonce qu’il existe $c_a>0$ et $x_a\geq 2$ tels que, pour tout réel $x\geq x_a$, au moins $c_ax/(\log x)^2$ nombres premiers $p$ strictement compris entre $x$ et $2x$ ne divisent pas $a$ et lui donnent l’ordre $p-1$. Cela implique l’infinité pour chaque base admissible, y compris 2. La densité positive prédite par la forme quantitative de la conjecture d’Artin correspond à une asymptotique à l’échelle $x/\log x$. Pour obtenir son minorant, M1 impose une factorisation de $p-1$ et borne le nombre de premiers pour lesquels un facteur premier divise encore l’indice $(p-1)/\operatorname{ord}_p(a)$. [M1, p. 2, théorème 1.1, et p. 5–7, propositions 2.1 et 2.2 et preuve du théorème](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Primitive-roots-for-every-admissible-integer-base-October-4-2026/primitive-roots-all-integer-bases.pdf)

**M2 impose plusieurs bases au même premier.** Fixons $k\geq 1$ nombres premiers positifs distincts $q_1,\ldots,q_k$. M2 suppose quatre résultats (hypothèses 3.1, 4.1, 5.1 et 5.2) de M1 et de ses sources, portant sur une région sans zéros pour les fonctions $L$ de Hecke, une estimation bilinéaire de type II avec marquage, un crible par blocs et la densité des entiers sans petit facteur premier. Sous ces hypothèses, il existe $c>0$ et $x_0>1$, dépendant de la liste, tels que, pour tout réel $x\geq x_0$, au moins $cx/(\log x)^2$ premiers $x<p<2x$ ne divisent aucune base et vérifient **toutes** les égalités $\operatorname{ord}_p(q_i)=p-1$. L’argument choisit une même classe de congruence, puis retranche les exceptions propres à chaque base. Leur réunion reste négligeable parce que la liste est fixée avant le passage à la limite. L’énoncé ne garantit donc ni le même seuil ni la même constante pour des listes qui grandissent avec $x$. [M2, p. 1, théorème 1.1, et p. 2–3, preuve](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Simultaneous-primitive-roots-a-conditional-lower-bound-for-prime-bases-October-4-2026/simultaneous-primitive-roots-conditional-lower-bound-prime-bases.pdf)

## Le test du tore de CYC-0030

**Fait du laboratoire.** Le cycle étudie les translations qui restent visibles dans une famille de formules à trois littéraux par clause. Sur le tore à $p^2$ sommets, le détecteur retrouve le domaine entier exactement lorsque les vecteurs de ces translations engendrent le plan additif à deux dimensions modulo $p$. Dans le fichier à $p=11$ et $n=3$, les huit pas visibles sont $(1,0),\ldots,(8,0)$. Les deux pas verticaux étaient attachés à des ancres forcées. [Rapport du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md) · [Construction des directions](../../../laboratoire/07_EXPERIMENTS/CYC-0030/directions.py)

**Calcul de contrôle.** Pour les bases premières 2 et 7 modulo 11, le calcul des puissances donne $2^5\equiv 7^5\equiv -1$, tandis que $2^2\equiv4$ et $7^2\equiv5$. Les diviseurs propres de 10 étant 1, 2 et 5, ces deux bases ont l’ordre 10. Sur ce même module, toutes les sommes des huit pas visibles ont une seconde coordonnée nulle. Le pas $(1,0)$ suffit à parcourir exactement 11 sommets sur 121. Le calcul retrouve les onze lignes séparées du rapport.

**Verdict de transfert.** Les deux travaux demandent si des éléments engendrent tout un groupe fini. Pour utiliser la borne de M2 dans CYC-0030, il faudrait relier l’ordre multiplicatif des bases à la présence de deux directions additives indépendantes parmi les clauses visibles. Le calcul modulo 11 montre que la première propriété peut être satisfaite sur un module où le détecteur échoue. En outre, $x$ mesure l’échelle des premiers comptés, tandis que le coût du détecteur dépend de la taille du fichier de clauses. Aucune borne de décision pour ces fichiers ni pour SAT ne découle de ce rapprochement.

**Portée des contrôles.** Les deux théorèmes 1.1 ont été relus sur les pages rendues des PDF, puis confrontés aux textes paginés pour les exclusions, les intervalles et la dépendance des constantes. Les deux ordres et la taille du sous-espace des pas ont été recalculés localement. Cette lecture ciblée laisse sans audit indépendant les démonstrations analytiques et leurs dépendances. L’index de formalisation fourni ne mentionne aucun des deux titres. Aucune preuve Lean de ces théorèmes n’a été reproduite ici.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages qui citent ces travaux. [M1, p. 91–92](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Primitive-roots-for-every-admissible-integer-base-October-4-2026/primitive-roots-all-integer-bases.pdf#page=91) · [M2, p. 20–21](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Simultaneous-primitive-roots-a-conditional-lower-bound-for-prime-bases-October-4-2026/simultaneous-primitive-roots-conditional-lower-bound-prime-bases.pdf#page=20). La [liste complète des 24 travaux](../../../laboratoire/02_LITERATURE/racines-primitives-bases-fixees-travaux-anterieurs.md) détaille leur emploi.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Hooley, *On Artin’s conjecture* | 1967 | M1 [13], p. 5. Traduit un diviseur premier de l’indice en décomposition complète dans une extension. | à verser |
| Goldmakher et Louvel, *A quadratic large sieve inequality over number fields* | 2013 | M1 [8], p. 38–39. Majore le moment réfléchi par le grand crible quadratique pour les familles de caractères de corps de nombres. | à verser |
| Kazhdan et Patterson, *Metaplectic forms* | 1984 | M1 [15], p. 85–90. Fournit la représentation métaplectique exceptionnelle et les calculs locaux des coefficients. | à verser |
| Kazhdan et Patterson, *Corrections to Metaplectic forms* | 1985 | M1 [16], p. 86. Corrige le facteur global dans la factorisation utilisée avec la représentation exceptionnelle. | à verser |
| OpenAI, *Weighted dilation graphs, smooth shifted primes and totient fibers* | 2026 | M1 [20], p. 66, 70, 79. Donne les versions du crible par blocs et de la densité des entiers sans petit facteur adaptées dans la preuve. | [[3 - Veille OpenAI Math/openai-math-011\|Famille 011]] |
| OpenAI, *The Poisson–Dirichlet law for prime predecessors* | 2026 | M1 [21], p. 64–69. Fournit l’estimation marquée sur les premiers et le critère à vérifier sur les coefficients. | [[3 - Veille OpenAI Math/openai-math-011\|Famille 011]] |
| OpenAI, *The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane Re(s) >7/8* | 2026 | M1 [23], p. 27, 41. Fournit le schéma de réflexion et de sonde additive repris avec les caractères sextiques. | [[3 - Veille OpenAI Math/openai-math-003\|Famille 003]] |
| OpenAI, *Primitive roots for every admissible integer base* | 2026 | M2 [P], p. 2–3, 5, 10–11. Fournit, avec ses propres sources, les quatre entrées explicites de la preuve conditionnelle à plusieurs bases. | [[3 - Veille OpenAI Math/openai-math-029\|Famille 029]] |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-029/README.md`](../../../fiches/openai-math-029/README.md)
