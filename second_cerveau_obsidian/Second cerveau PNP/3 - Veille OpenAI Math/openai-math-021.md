---
aliases:
  - "Famille 021 · Combien d’entiers consécutifs peuvent tous partager un facteur avec un même nombre ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-021/README.md"
---

# Famille 021 · Combien d’entiers consécutifs peuvent tous partager un facteur avec un même nombre ?

Statut — Prépublication de théorie des nombres, aucun appui établi pour les conclusions P/NP du laboratoire  
Relevé — 2026-11-28  
Mots-clés — fonction de Jacobsthal, entiers premiers entre eux, crible, classes de congruence, cercle de lampes  
Concepts — borne, uniforme, comptage, recherche, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 17)

## Questions et réponses

**Combien d’entiers consécutifs peuvent tous avoir un diviseur premier en commun avec un entier dont on connaît seulement le nombre de facteurs premiers distincts ?** Le manuscrit borne la longueur qui garantit un survivant dans tout intervalle en fonction du seul nombre de facteurs premiers distincts. Il compte d’abord les entiers épargnés par les petits premiers, puis montre que les grands facteurs ne peuvent pas tous les éliminer. Pour obtenir cette minoration, la preuve compare le crible à un processus de renouvellement et repère les excès de pertes qui obligent de nombreuses classes interdites à s’aligner sur un même rationnel.

**Comment la longueur de Jacobsthal dépend-elle du nombre de facteurs premiers distincts ?** Avec au plus k facteurs distincts, la longueur garantissant un entier premier avec n dans tout intervalle est majorée par Ck²/(log log(3k))², avec C absolue.

**Pourquoi le crible par congruences ne donne-t-il pas immédiatement un survivant sur six lampes ?** Ses classes interdites vivent modulo des premiers distincts. Les violations de clauses sur le cercle ont des intersections imposées par le câblage, dont les seuls effectifs simples et doubles ne déterminent pas la couverture.

## En mots simples

Chaque facteur premier de l’entier interdit les multiples de ce facteur dans la suite. Il faut garantir une place libre quel que soit le début de la suite et quelle que soit la taille des facteurs. On borne d’abord par en dessous le nombre de places que laissent les petits premiers. Il reste alors assez de places pour qu’au moins une échappe aussi aux grands facteurs.

## Ce qui a débloqué

- **Familles** — probabilités, combinatoire
- **Sphère de départ** — théorie des nombres
- **Transformation** — Remplacer la recherche d’un entier premier avec le nombre donné par la minoration des survivants des classes interdites dans un intervalle.
- **Sphère d’accueil** — probabilités
- **Outil** — Un processus de renouvellement sert de référence pour le nombre de survivants. L’étude des collisions contraint les classes qui causent de grands écarts. — ancrage : « Pour obtenir cette minoration, la preuve compare le crible à un processus de renouvellement et repère les excès de pertes qui obligent de nombreuses classes interdites à s’aligner sur un même rationnel. »
- **Hypothèse qui rend l’outil applicable** — Le théorème de crible permet n’importe quelle classe interdite pour chacun des petits premiers. — ancrage : « Pour tout réel $z$ assez grand et **tout choix** de ces classes, le théorème 1.2 minore par $cYV_0/B^2$ le nombre d’entiers qui restent dans $[1,Y]$. »
- **Forme d’obstacle levé** — Le comptage des survivants devait rester suffisant après le retrait des grands facteurs de l’entier. — ancrage : « La minoration laisse assez d’entiers pour qu’au moins un subsiste encore après retrait des multiples des facteurs de $n$ supérieurs à $z$. »
- **Ce que l’outil ne donne pas** — La constante absolue de la majoration reste non chiffrée.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet


## Le résultat du manuscrit

Avec $n=30$, les entiers de 2 à 6 partagent tous un facteur avec 30. Combien de temps peut durer une telle suite si l’on sait seulement que $n$ a au plus $k$ facteurs premiers distincts ? On appelle $j(n)$ la plus petite longueur garantissant que **tout** intervalle de cette longueur contient un entier premier avec $n$. La fonction $h(k)$ est le supremum des $j(n)$ sur tous les entiers $n\ge1$ ayant au plus $k$ facteurs premiers distincts. La plus longue suite entièrement couverte par ces facteurs a donc longueur $h(k)-1$ lorsqu’on maximise aussi sur $n$. [M1, p. 2, introduction]

**M1, unique manuscrit.** OpenAI établit qu’il existe une constante absolue $C>0$ telle que, pour tout entier $k\ge1$,

$$h(k)\le C\,\frac{k^2}{(\log\log(3k))^2}.$$

Les logarithmes sont naturels. La même constante vaut pour toute taille des facteurs premiers et pour tout début d’intervalle, y compris négatif. Le manuscrit ne chiffre pas $C$. Le paramètre $k$ compte les facteurs distincts, alors qu’une entrée binaire doit aussi porter la valeur de $n$ et le début d’intervalle. [M1, p. 2, théorème 1.1, p. 3 et 73]. [Manuscrit du 25 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-quadratic-bound-for-Jacobsthals-function-September-25-2026/paper.pdf)

Le crible barre une classe de restes $a_p$ pour chaque premier $p\le z$. Pour tout réel $z$ assez grand et **tout choix** de ces classes, le théorème 1.2 minore par $cYV_0/B^2$ le nombre d’entiers qui restent dans $[1,Y]$. Ici $c>0$ est absolue, $L=\log z$, $Y=\lfloor z^2/L^2\rfloor$, $w=L/(\log L)^2$, $B=L/\log w$ et $V_0=\prod_{p\le w}(1-1/p)$, produit sur les premiers. Le théorème chinois des restes traduit ces exclusions en un même décalage de l’intervalle. La minoration laisse assez d’entiers pour qu’au moins un subsiste encore après retrait des multiples des facteurs de $n$ supérieurs à $z$. [M1, p. 4, théorème 1.2 et équations (1.2)–(1.3), p. 72–74, § 11.2]

## L’épreuve du cercle de lampes

Dans CYC-0032, chaque clause supplémentaire exclut une partie des mots binaires admis par le cercle. Le cycle demande si leur union couvre tous ces mots. Sur six lampes, le laboratoire donne deux listes de huit clauses dont tous les effectifs simples et doubles coïncident. **Recalcul sur les 64 mots** — 20 respectent le cercle dans les deux cas. La somme des effectifs simples vaut 29, celle des intersections par paires vaut 10. La seule intersection triple susceptible de contribuer vaut 1 pour la première liste et 0 pour la seconde. Il reste donc $20-29+10-1=0$ mot pour la première et $20-29+10=1$ pour la seconde, le mot `001001`. [Démonstration de CYC-0032, § 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Inférence de transfert.** L’objet commun est le complément d’une union d’ensembles interdits. Pour appliquer le crible au cercle, il faudrait représenter les mots admis par des entiers d’un intervalle et leurs violations de clauses par les classes interdites, en conservant l’existence d’un survivant et un coût polynomial en la longueur des clauses. Dans M1, les modules premiers distincts imposent qu’une intersection de classes corresponde à une classe unique modulo leur produit. Sur le cercle, deux clauses qui exigent des valeurs opposées d’une même lampe ont des événements de violation incompatibles. Une identification directe des clauses à des premiers perd cette contrainte. **Verdict — Aucun appui établi pour décider la couverture du cercle ou pour conclure sur P contre NP.**

## Contrôles et portée

Les théorèmes 1.1 et 1.2 et leurs paramètres ont été relus sur les pages PDF 2 et 4 rendues à 200 dpi. La déduction finale a été suivie dans le texte paginé, p. 71–74. Une énumération modulo 30 retrouve les résidus premiers avec 30, soit $1,7,11,13,17,19,23,29$. Leur plus grand écart cyclique vaut 6, d’où $j(30)=6$. Cet essai vérifie la convention de longueur. Les deux comptes du cercle ont été recalculés séparément à partir des huit événements de chaque liste.

L’index officiel associe au manuscrit la déclaration Lean `OAI.Erdos970.Erdos970Final.erdos_970_quadratic`. La lecture de l’index établit le référencement de cette déclaration. Le contenu exact de la preuve et son historique de compilation restent hors de ce contrôle. Aucun build Lean local ni audit indépendant de la démonstration analytique n’a été réalisé pour cette fiche. [Index officiel figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-quadratic-bound-for-Jacobsthals-function-September-25-2026/paper.pdf) et les passages qui citent ces travaux. Trois notes sont données sans date de rédaction dans la bibliographie de M1.

La [liste complète des 20 travaux](../../../laboratoire/02_LITERATURE/openai-math-021-travaux-anterieurs.md) donne les renvois pour chaque manuscrit. Les travaux suivants interviennent dans les étapes principales.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| John Friedlander et Henryk Iwaniec, *Opera de Cribro* | 2010 | M1 [6], p. 6 — Le lemme fondamental fournit des bornes uniformes de crible pour les ensembles de premiers retenus. | à verser |
| P. X. Gallagher, *A larger sieve* | 1971 | M1 [7], p. 52 — Compter les paires de même reste borne le nombre de classes compatibles avec un intercept. | à verser |
| H. A. Helfgott et A. Venkatesh, *How small must ill-distributed sets be?* | 2009 | M1 [13], p. 52 — Le produit des différences limite les premiers pour lesquels deux points ont même reste. | à verser |
| Vojtěch Jarník, *Über die Gitterpunkte auf konvexen Kurven* | 1926 | M1 [18], p. 44 — L’argument des arcs convexes borne les points entiers d’une courbe, avec dépendance en son degré établie dans le manuscrit. | à verser |
| Richard Serfozo, *Basics of Applied Stochastic Processes* | 2009 | M1 [23], p. 7 — Le théorème de renouvellement non arithmétique fournit la limite après vérification des hypothèses de régénération. | à verser |
| Efthymios Sofos, *Gaps between prime divisors and analogues in Diophantine geometry* | 2023 | M1 [24], p. 80 — Le lemme 2.8 fournit la forme uniforme du lemme fondamental appliquée aux progressions. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-021/README.md`](../../../fiches/openai-math-021/README.md)
