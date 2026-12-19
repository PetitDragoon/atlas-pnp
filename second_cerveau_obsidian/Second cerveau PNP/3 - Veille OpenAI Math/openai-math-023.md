---
aliases:
  - "Famille 023 · Le biais des sommes de Gauss cubiques"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-023/README.md"
---

# Famille 023 · Le biais des sommes de Gauss cubiques

Statut — Résultat arithmétique inconditionnel dans le manuscrit. Aucun appui établi pour le biais cubique du cycle 22.  
Relevé — 2026-11-28  
Mots-clés — Patterson, premiers d’Eisenstein, sommes de Gauss, premier moment, coefficient booléen cubique  
Concepts — comptage, asymptotique, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 18)

## Questions et réponses

**Comment mesurer ce qui subsiste quand on additionne des nombres de module un dont les directions se compensent presque ?** Pour les sommes cubiques du manuscrit, les fréquences qui sont des cubes donnent le terme principal. Rapportée au nombre de premiers considérés, cette contribution est positive et décroît comme la puissance moins un sixième de la borne sur leurs normes.

**D’où vient le terme principal du biais des sommes de Gauss cubiques ?** La sommation de Poisson isole les fréquences qui sont des cubes. Après normalisation par le nombre de premiers d’Eisenstein considérés, le biais moyen décroît comme une constante positive fois X puissance −1/6.

**Pourquoi un caractère cubique ne fournit-il pas directement le signe du coefficient booléen ?** Les phases forment un groupe d’ordre trois. Un morphisme multiplicatif vers les deux signes envoie donc toute phase sur +1.

## En mots simples

On associe à chaque nombre premier étudié une flèche de longueur un. En les additionnant, des flèches tournées dans des directions différentes se compensent. Pour mesurer le petit excédent qui subsiste, on réécrit la somme de façon à distinguer les fréquences qui sont des cubes. Leur contribution donne la taille de cet excédent à mesure que la borne augmente.

## Ce qui a débloqué

- **Familles** — spectral, transformation
- **Sphère de départ** — théorie des nombres
- **Sphère d’accueil** — analyse
- **Outil** — La sommation de Poisson distingue les fréquences cubiques. — ancrage : « La démonstration isole la contribution des fréquences qui sont des cubes dans la sommation de Poisson. »
- **Hypothèse qui rend l’outil applicable** — Compter séparément les deux premiers conjugués au-dessus d’un premier rationnel décomposé, conformément à la normalisation du terme principal. — ancrage : « Les deux premiers conjugués au-dessus d’un premier rationnel décomposé comptent chacun une fois. »
- **Forme d’obstacle levé** — Isoler une contribution positive alors que les directions se compensent en grande partie. — ancrage : « M1, seul manuscrit de la famille, détermine le terme positif qui subsiste. »
- **Ce que l’outil ne donne pas** — L’estimation avec un facteur angulaire vaut à mode fixé.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

À chaque nombre premier d’Eisenstein primaire, on associe un nombre complexe de module un. Quand on les additionne, leurs directions se compensent en grande partie. M1, seul manuscrit de la famille, détermine le terme positif qui subsiste. Dans l’anneau $\mathbb Z[e^{2\pi i/3}]$, soit $P(X)$ l’ensemble des premiers $q\equiv1\pmod 3$ de norme $N(q)=|q|^2\le X$. Les deux premiers conjugués au-dessus d’un premier rationnel décomposé comptent chacun une fois. Pour la somme de Gauss normalisée $G(q)$ de l’équation (1.1), formée avec le caractère des résidus cubiques modulo $q$, le résultat lorsque $X\to\infty$ est

$$
\sum_{q\in P(X)}G(q)
=\frac65 c_*\frac{X^{5/6}}{\log X}
+o\!\left(\frac{X^{5/6}}{\log X}\right),
\qquad c_*=\frac{(2\pi)^{2/3}}{3\Gamma(2/3)}.
$$

Le paramètre $X$ borne les normes. Comme $|P(X)|\sim X/\log X$, le biais moyen est équivalent à $(6/5)c_*X^{-1/6}$. La démonstration isole la contribution des fréquences qui sont des cubes dans la sommation de Poisson. Pour chaque entier **fixé** $\ell\ne0$, insérer le facteur $(q/|q|)^\ell$ ramène la somme à $o_\ell(X^{5/6}/\log X)$. La dépendance en $\ell$ exclut de déduire cette estimation pour un mode qui croît avec $X$. [M1, p. PDF 1, théorème 1.1, p. 3, §1.3, p. 41, équation (7.12) et suite, p. 42, théorème A.1.] [Manuscrit original](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/paper.pdf)

**Contrôle du facteur deux.** Dans la convention rationnelle, $S_p=\sum_{x\bmod p}\exp(2\pi i x^3/p)$. Pour $p=7$, les cubes des sept résidus sont $0,1,1,6,1,6,6$. Ainsi $S_7=1+6\cos(2\pi/7)$ et $S_7/(2\sqrt7)\simeq0{,}89595322$. Le couple conjugué entier contribue $S_7/\sqrt7$, le double. Cela explique pourquoi, pour la somme des $S_p/(2\sqrt p)$ sur les $p\equiv1\pmod3$, M1 obtient le coefficient $(3/5)c_*$. [M1, p. PDF 2–3, équations (1.4)–(1.5) et remarque 1.2.]

## Confrontation au cycle 22

**Fait du laboratoire.** Le cycle choisit uniformément une fonction booléenne distincte $F$ parmi celles que calculent au plus $M$ portes binaires sur $n$ entrées. Le signe $(-1)^{t(F)}$ dépend du coefficient $t(F)$ de $x_1x_2x_3$ sur $\mathbb F_2$. Pour tous $c\ge1$ et $0<\beta\le1/4$ fixés, C-208 demande que la valeur absolue du signe moyen soit au plus $1/(4\sqrt k)$ à des longueurs $n$ arbitrairement grandes, avec $M=\lfloor2^{\beta n}/(cn)\rfloor-n-1\ge n$ et $k=\lfloor(n-2)/2\rfloor$. Au repère $n=52$, $M=104$, le seuil est $1/20$. La contribution des fonctions de taille au plus 12 y est inférieure à $2^{-180}$ en valeur absolue après normalisation par le nombre total de fonctions. Le reste porte la question ouverte. [Énoncé](../../../laboratoire/01_PROBLEM/cycle-0022/spec.md) · [Bilan du cycle 22](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0022.md)

**Inférence de transfert.** Les deux problèmes demandent une moyenne de phases. Un transfert devrait représenter la loi uniforme sur les fonctions distinctes au budget prescrit et retrouver leur signe avec une erreur compatible avec le seuil. Le caractère cubique de M1 prend sur les unités trois valeurs $1,\omega,\omega^2$. Toute application multiplicative de ces valeurs vers $\{1,-1\}$ est triviale, puisque l’image de $\omega$ doit avoir son cube égal à 1. Cette vérification écarte une identification directe des caractères. La somme de Gauss combine en outre ce caractère avec une phase additive. M1 ne fournit ni une représentation de la population de circuits ni un contrôle de son erreur. **Verdict — aucun appui établi pour C-208 ou pour une conclusion sur P et NP.**

**Portée des contrôles.** Lecture ciblée du texte paginé aux p. 1–4, 41–42 et 51, avec contrôle visuel des deux théorèmes aux p. 1 et 42 sur le PDF de 52 pages. Les conventions de comptage, l’ordre des quantificateurs et l’exemple modulo 7 ont été revérifiés par le même lecteur. Il s’agit d’une contre-lecture de l’énoncé et du transfert. La démonstration analytique complète n’a pas fait l’objet d’un audit indépendant ni d’une reproduction locale.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui citent ces travaux. [M1, p. 51–52](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-unconditional-first-moment-for-cubic-Gauss-sums-September-25-2026/paper.pdf#page=51).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Chen, Park et Swaminathan, *Linnik’s theorem for Sato–Tate laws on elliptic curves with complex multiplication* | 2015 | M1 [1], p. 43. Précise la dépendance de la région sans zéros en le conducteur et le paramètre à l’infini. | à verser |
| Dunn et Radziwiłł, *Bias in cubic Gauss sums: Patterson’s conjecture* | 2024 | M1 [2], p. 8–9, 19, 44. Fournit la formule de sommation inconditionnelle au niveau et les coefficients transformés utilisés pour isoler les cubes. | à verser |
| Gao et Zhao, *The large sieve with power moduli in imaginary quadratic number fields* | 2022 | M1 [3], p. 6. Fixe l’échelle de l’inégalité du grand crible planaire. | à verser |
| Harcos, *The Bombieri–Halász–Montgomery inequality* | 2024 (fichier PDF) | M1 [4], p. 18. Donne l’inégalité de l’espace de Hilbert appliquée à la matrice de Gram. | à verser |
| Heath-Brown, *Kummer’s conjecture for cubic Gauss sums* | 2000 | M1 [5], p. 6, 9–10. Fournit le grand crible cubique et la moyenne quadratique métaplectique en hauteur. | à verser |
| Huxley, *The large sieve inequality for algebraic number fields* | 1968 | M1 [7], p. 6. Fournit l’inégalité de grand crible sur un corps de nombres pour les caractères primitifs. | à verser |
| Iwaniec et Kowalski, *Analytic Number Theory* | 2004 | M1 [8], p. 5, 43. Donne l’estimation des nombres premiers reprise dans la preuve d’uniformité de l’appendice. | à verser |
| Kaneko et Thorner, *Highly uniform prime number theorems* | 2025 | M1 [9], p. 43. Donne la forme uniforme de cette estimation appliquée aux caractères tordus. | à verser |
| Montgomery et Vaughan, *Hilbert’s inequality* | 1974 | M1 [11], p. 6. Borne la moyenne quadratique des polynômes de Dirichlet sur un intervalle de hauteurs. | à verser |
| Rajan, *Distribution of values of Hecke characters of infinite order* | 1998 | M1 [14], p. 43. Fournit la complétion unitaire, l’équation fonctionnelle et la région sans zéros pour les caractères d’ordre infini. | à verser |
| Thorner et Zaman, *A unified and improved Chebotarev density theorem* | 2019 | M1 [15], p. 5–6. Donne l’holomorphie des facteurs non principaux et le contrôle uniforme pour les extensions cubiques cycliques. | à verser |
| Watkins, *Computing with Hecke Grössencharacters* | 2011 | M1 [17], p. 5. Fixe les facteurs gamma dans la complétion des fonctions de caractères d’ordre fini. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-023/README.md`](../../../fiches/openai-math-023/README.md)
