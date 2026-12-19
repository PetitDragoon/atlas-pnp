---
aliases:
  - "Famille 020 · Valeurs sans carré des polynômes de degré quatre"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-020/README.md"
---

# Famille 020 · Valeurs sans carré des polynômes de degré quatre

Statut — Prépublication d’OpenAI du 24 septembre 2026. Aucun appui établi pour une conclusion P/NP du laboratoire.  
Relevé — 2026-11-28  
Mots-clés — valeurs sans carré, crible, produit eulérien, congruences, intersections de clauses  
Concepts — comptage, asymptotique, uniforme, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 17)

## Questions et réponses

**À quelle fréquence les valeurs d’un polynôme de degré quatre échappent-elles au carré de tout nombre premier ?** Pour un polynôme entier irréductible de degré quatre dont aucun carré premier ne divise toutes les valeurs, le manuscrit donne une densité positive. On multiplie les proportions autorisées à chaque premier après avoir borné les valeurs éliminées par les grands premiers. Le manuscrit factorise les valeurs dans un corps de nombres et utilise des déterminants pour borner les points entiers qui peuvent encore être éliminés par de grands premiers.

**Quel facteur local donne la divisibilité de n⁴+1 par 17² dans le crible des valeurs sans carré ?** Quatre des 289 classes annulent le polynôme modulo 289. Le facteur de survie associé à 17 est donc 285/289.

**Peut-on multiplier les densités de survie de deux polynômes au même premier ?** Il faut d’abord prendre l’union de leurs classes interdites pour ce premier. Le théorème chinois des restes permet ensuite de combiner les contraintes à des premiers distincts.

## En mots simples

Pour chaque premier, on peut compter les restes qui empêchent son carré de diviser la valeur du polynôme. Pour une liste finie de premiers distincts, ces proportions se multiplient. Même après un tel calcul, un premier plus grand que tous ceux de la liste pourrait encore éliminer beaucoup de valeurs. Le manuscrit borne ces pertes et donne ainsi un sens au produit sur tous les premiers.

## Ce qui a débloqué

- **Familles** — décomposition, local-global
- **Sphère de départ** — théorie des nombres
- **Transformation** — Pour compter les pertes aux grands premiers, factoriser dans un corps de nombres et contraindre les points entiers par des équations auxiliaires (M1, p. 4 et §§ 3–4).
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Factoriser dans un corps de nombres, puis imposer des équations auxiliaires par des déterminants pour borner la contribution des grands premiers. — ancrage : « Le manuscrit factorise les valeurs dans un corps de nombres et utilise des déterminants pour borner les points entiers qui peuvent encore être éliminés par de grands premiers. »
- **Hypothèse qui rend l’outil applicable** — Pour que la densité soit positive, chaque premier doit laisser au moins une classe permise. — ancrage : « Pour tout premier $p$, il faut qu’au moins une classe modulo $p^k$ échappe à $p^k\mid f(n)$. »
- **Forme d’obstacle levé** — Le comptage pour un nombre fini de premiers laissait sans contrôle les pertes dues aux grands premiers. — ancrage : « Passer à tous les premiers exige en plus de borner les entiers éliminés par les grands premiers. »
- **Ce que l’outil ne donne pas** — La densité est établie pour un polynôme fixé.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet


## À quelle fréquence un polynôme évite-t-il tous les carrés premiers ?

Pour combien d’entiers positifs $n$ la valeur $n^4+1$ échappe-t-elle à la divisibilité par 4, 9, 25 et par tous les autres carrés de nombres premiers ? Le seul manuscrit de la famille donne une densité pour chaque polynôme admissible de degré quatre et étend le résultat aux puissances supérieures.

**Théorème du manuscrit.** Fixons un polynôme $f$ à coefficients entiers, irréductible sur $\mathbb Q$, de degré $4\le d\le8$, et posons $k=d-2$. Pour tout premier $p$, il faut qu’au moins une classe modulo $p^k$ échappe à $p^k\mid f(n)$. Écrivons $\rho_f(q)$ pour le nombre de classes modulo $q$ où $f$ s’annule. La proportion des $1\le n\le X$ dont la valeur $f(n)$ évite **toutes** les puissances $p^k$ tend, lorsque $X$ grandit, vers

$$
c_{f,k}=\prod_{p\ \mathrm{premier}}\left(1-\frac{\rho_f(p^k)}{p^k}\right)>0.
$$

Le nombre cherché vaut donc $c_{f,k}X+o_f(X)$. Les coefficients peuvent être arbitrairement grands, avec un diviseur commun ou un coefficient dominant négatif. Le terme d’erreur dépend du polynôme fixé. Les degrés 4 à 8 constituent l’apport du manuscrit. À partir du degré 9, le même énoncé découle d’un théorème antérieur de Browning. [M1, p. 2, théorème 1.1, p. 3 et p. 4, corollaire 1.2]. [Manuscrit original](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf)

**Pourquoi le produit apparaît.** Pour un nombre fini de premiers, le théorème chinois des restes combine librement les classes autorisées, car les modules sont premiers entre eux. Passer à tous les premiers exige en plus de borner les entiers éliminés par les grands premiers. Pour $f$ primitif, irréductible et à coefficient dominant positif dans les degrés 4 à 8, avec $k=d-2$, le manuscrit borne par $O_f(X^{1-\delta_f})$, pour un $\delta_f>0$, le nombre de $X<n\le2X$ touchés par un $p^k$ avec $p>X$. Pour obtenir la densité, on fait d’abord tendre $X$ vers l’infini à seuil de crible fixé, puis on fait croître ce seuil. [M1, p. 5, proposition 1.4, et p. 7–8, proposition 2.1].

**Contrôle sur $f(n)=n^4+1$.** Le manuscrit obtient une densité strictement supérieure à $3/4$. Seuls les premiers $p\equiv1\bmod 8$ interviennent dans le produit, chacun avec quatre classes interdites modulo $p^2$. Pour le premier d’entre eux, $17$, j’ai testé les 289 restes de 0 à 288. Les quatre racines sont 110, 134, 155 et 179, d’où le facteur local $285/289$. Ce calcul vérifie un facteur du produit. [M1, p. 46, corollaire 12.1].

## Ce que le crible apporte aux cercles de lampes

**Fait du laboratoire.** Dans CYC-0032, on compte les mots qui échappent à toutes les clauses interdites. Deux instances sur six lampes ont les mêmes comptes pour chaque clause et pour chaque paire de clauses. J’ai énuméré les 64 mots à partir des clauses publiées. Parmi les 20 mots autorisés par le cercle, les sommes des comptes simples et doubles valent 29 et 10 dans les deux cas. L’intersection des clauses 6, 7 et 8 contient un mot dans la première instance et aucun dans la seconde. Il reste respectivement $20-29+10-1=0$ et $20-29+10=1$ solution. [Démonstration de CYC-0032, § 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Inférence et verdict.** L’objet commun est le complément d’une union d’événements interdits. Pour une famille fixée de polynômes entiers non nuls, séparables sur les rationnels, dont les facteurs irréductibles ont degré au plus $k+2$ (avec $k≥2$ fixé), M1 autorise même des facteurs partagés. Il faut calculer l’union exacte des classes interdites au **même** premier et vérifier qu’elle laisse au moins une classe disponible pour chaque premier. Le produit porte ensuite sur des premiers distincts [M1, p. 4, corollaire 1.3]. Pour transférer le crible aux lampes, il faudrait coder leurs affectations par des classes de résidus, préserver les recouvrements dus aux variables partagées et distinguer zéro d’une solution sur l’instance fournie, avec un coût polynomial en sa taille. La densité obtenue lorsque $X$ croît pour un polynôme fixé ne fournit aucune de ces garanties. **Aucun appui établi pour décider ces instances ni pour conclure sur P contre NP.**

**Portée des contrôles.** Les 55 pages du PDF correspondent aux 55 repères successifs du texte extrait. La lecture ciblée a porté sur les énoncés, le passage du crible fini à la densité et l’exemple quartique. Les formules citées des pages 2, 4, 5 et 46 ont été relues sur le PDF rendu. L’index officiel signale une formalisation sous la déclaration Lean `OAI.QuarticPowerFree.allDegrees`. Je n’ai vérifié ni un journal de compilation externe ni cette preuve par compilation locale. Les énumérations ci-dessus et la contre-lecture des hypothèses ont été faites par le même lecteur. La démonstration géométrique complète et un audit indépendant restent hors de ces contrôles.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squarefree-values-of-quartics-and-power-free-values-of-polynomials-September-24-2026/manuscript.pdf) et les passages qui citent ces travaux. Le tableau inclut la preuve en degrés quatre à huit et le résultat antérieur employé pour le corollaire en degrés supérieurs.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Enrico Bombieri et Jonathan Pila, *The number of integral points on arcs and ovals* | 1989 | M1 [1], p. 19 — Le déterminant réel de valeurs de fonctions contraint les points d’une petite boîte à satisfaire une équation auxiliaire. | à verser |
| T. D. Browning, *Power-free values of polynomials* | 2011 | M1 [2], p. 3 — Le théorème sur les valeurs sans puissance couvre les degrés à partir de neuf dans la conséquence tous degrés. | à verser |
| David Eisenbud, Mark Green, Klaus Hulek et Sorin Popescu, *Small schemes and varieties of minimal degree* | 2006 | M1 [5], p. 32 — La borne inférieure du degré par la codimension identifie le sous-espace engendré par une surface de degré deux. | à verser |
| D. R. Heath-Brown, *The density of rational points on curves and surfaces* | 2002 | M1 [10], p. 10 — La divisibilité des déterminants d’évaluation par des puissances de premiers produit des équations auxiliaires. | à verser |
| D. R. Heath-Brown, *Sums and differences of three kth powers* | 2009 | M1 [12], p. 19 — La version approchée du déterminant réel traite les boîtes de directions dans un corps de nombres. | à verser |
| D. R. Heath-Brown, *Square-free values of n2 + 1* | 2012 | M1 [13], p. 16 — La factorisation de la valeur du polynôme dans un corps quadratique fournit le modèle de la mise en équilibre des facteurs. | à verser |
| James S. Milne, *Algebraic number theory* | 2020 | M1 [18], p. 17 — La décomposition des idéaux et le réseau logarithmique des unités fournissent des facteurs de tailles contrôlées. | à verser |
| Thomas Reuss, *Power-free values of polynomials* | 2015 | M1 [21], p. 24 — La factorisation, la répartition des directions en boîtes et le comptage par un vecteur court organisent l’estimation des grands premiers. | à verser |
| Per Salberger, *On the density of rational and integral points on algebraic varieties* | 2007 | M1 [23], p. 10 — Les estimations locales de divisibilité et de fonction de Hilbert permettent d’imposer plusieurs conditions premières. | à verser |
| Per Salberger, *Counting rational points on projective varieties* | 2023 | M1 [24], p. 10 — Le déterminant global combine les conditions de divisibilité en plusieurs premiers. | à verser |
| The Stacks Project Authors, *The Stacks Project* | 2026 | M1 [26], p. 20 — Les critères de suite régulière, de dimension et d’absence de composantes immergées contrôlent le schéma auxiliaire. | à verser |
| Stanley Yao Xiao, *Power-free values of binary forms and the global determinant method* | 2017 | M1 [27], p. 9 — La reprise du théorème de Browning donne le contrôle des grands diviseurs sans facteur carré utilisé au-delà du degré huit. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-020/README.md`](../../../fiches/openai-math-020/README.md)
