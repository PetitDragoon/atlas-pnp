---
aliases:
  - "Famille 059 · Deux hypersurfaces peuvent avoir la même topologie et des multiplicités différentes"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-059/README.md"
---

# Famille 059 · Deux hypersurfaces peuvent avoir la même topologie et des multiplicités différentes

Statut — Aucun appui établi à une conclusion P/NP  
Relevé — 2026-11-28  
Mots-clés — conjecture de multiplicité de Zariski, singularité isolée, forme de Seifert, cercle signé  
Concepts — transfert, decision, comptage
Repasse — 2026-12-02, GPT (repasse complète, lot 21)

## Questions et réponses

**Peut-on retrouver le plus petit degré d’une équation en connaissant seulement la forme de son lieu de zéros près d’un point ?** Les deux manuscrits construisent chacun deux équations dont les lieux de zéros sont localement identifiés dans l’espace ambiant. Le plus petit degré diffère dans chaque couple, deux et trois dans le premier, quatre et cinq dans le second.

**Deux germes d’hypersurfaces ayant même topologie ambiante peuvent-ils avoir des multiplicités deux et trois ?** M1 construit deux polynômes réduits à singularité isolée en un même nombre de variables divisible par huit. Un homéomorphisme local fixant l’origine identifie leurs zéros, malgré leurs ordres distincts.

**Quelle quantité joue le rôle de donnée perdue dans la collision du cercle à six lampes ?** Les 36 comptes étiquetés des violations individuelles et doubles coïncident entre les instances. La présence d’une affectation satisfaisante varie pourtant.

## En mots simples

Une équation peut commencer par des termes de degré plus ou moins élevé. On sait à quoi ressemble l’ensemble de ses zéros autour d’un point et l’on voudrait en déduire ce degré. Les constructions comparent la façon dont les cycles s’enlacent autour du point. Elles donnent des équations dont les zéros ont la même forme locale et dont les premiers degrés diffèrent.

## Ce qui a débloqué

- **Familles** — construction, invariants
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — algèbre (formes bilinéaires entières)
- **Outil** — Identifier les formes de Seifert sur les entiers et appliquer une classification topologique. — ancrage : « Elle identifie sur les entiers les formes de Seifert, qui mesurent l’enlacement de cycles, puis applique la classification des nœuds sphériques simples à l’intersection des hypersurfaces avec une petite sphère. »
- **Hypothèse qui rend l’outil applicable** — Dans la seconde construction, les formes calculées sont congruentes sur les entiers. — ancrage : « Leur congruence entière permet d’appliquer la classification des livres ouverts sur la sphère $S^7$, puis de prolonger l’équivalence jusqu’à l’origine. »
- **Forme d’obstacle levé** — Réaliser la même topologie ambiante avec deux ordres différents dans quatre variables. — ancrage : « Il existe deux germes holomorphes convergents réduits sur $\mathbb C^4$, à point critique isolé à l’origine, dont les lieux des zéros sont ambiantement homéomorphes et dont les ordres sont 4 et 5. »
- **Ce que l’outil ne donne pas** — Les exemples construits ne règlent pas le cas général en trois variables.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits ([M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ambiently-homeomorphic-isolated-hypersurfaces-of-multiplicities-two-and-three-September-24-2026/paper.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ambiently-homeomorphic-isolated-hypersurface-germs-in-C4-with-multiplicities-four-and-five-September-27-2026/paper.pdf)) et les passages qui emploient ces travaux. Les renvois dans le tableau ouvrent le passage du manuscrit à la révision citée. La [liste complète des 33 travaux](../../../laboratoire/02_LITERATURE/multiplicite-et-topologie-des-hypersurfaces-travaux-anterieurs.md) détaille leur rôle pour chaque manuscrit.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Sakamoto, *The Seifert matrices of Milnor fiberings defined by holomorphic functions* | 1974 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ambiently-homeomorphic-isolated-hypersurfaces-of-multiplicities-two-and-three-September-24-2026/build/sections/global.tex#L193) Calcule la matrice entière des sommes de singularités. [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ambiently-homeomorphic-isolated-hypersurface-germs-in-C4-with-multiplicities-four-and-five-September-27-2026/build/sections/08-fillings.tex#L50) Formule de produit pour le calcul de la forme sur les cycles joints. | à verser |
| Levine, *An algebraic classification of some knots of codimension two* | 1970 | [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ambiently-homeomorphic-isolated-hypersurfaces-of-multiplicities-two-and-three-September-24-2026/build/sections/conclusion.tex#L193) La congruence entière entraîne l’isotopie des nœuds simples sphériques. | à verser |
| Kato, *A classification of simple spinnable structures on a $1$-connected Alexander manifold* | 1974 | [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ambiently-homeomorphic-isolated-hypersurface-germs-in-C4-with-multiplicities-four-and-five-September-27-2026/build/sections/09-arithmetic.tex#L665) Identifie les livres ouverts sur la sphère sans exiger que la reliure soit une sphère d’homotopie. | à verser |

## Ce que prouvent les deux manuscrits

Au voisinage de l’origine, une équation complexe réduite, c’est-à-dire sans facteur irréductible répété, définit une hypersurface. Sa multiplicité est le plus petit degré total d’un monôme de coefficient non nul dans l’équation. Zariski demande si l’on peut retrouver cet entier à partir de la seule topologie du couple formé par l’espace ambiant et l’hypersurface, l’origine étant marquée. Chaque manuscrit construit un couple de germes pour lequel cette information se perd. [M1, p. 1, § 1] [M2, p. 1, § 1]

**M1. Les multiplicités 2 et 3.** Il existe un entier fini $N>3$ divisible par huit et deux polynômes réduits à coefficients réels en $N$ variables, homogènes pour des poids rationnels positifs. Chacun a un point critique isolé à l’origine. Leurs ordres ordinaires sont respectivement 2 et 3, et un homéomorphisme local de $\mathbb C^N$ fixant l’origine envoie le lieu des zéros du premier sur celui du second. La construction donne une dimension particulière. Elle identifie sur les entiers les formes de Seifert, qui mesurent l’enlacement de cycles, puis applique la classification des nœuds sphériques simples à l’intersection des hypersurfaces avec une petite sphère. Pour ces mêmes polynômes, il existe même un homéomorphisme local $\phi$ tel que $f_1=f_2\circ\phi$. [M1, p. 1–2, théorème 1.1] [M1, p. 22, (6.3)] [M1, p. 24, (6.5)] [M1, p. 25, corollaire 6.4] [Manuscrit du 24 septembre](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ambiently-homeomorphic-isolated-hypersurfaces-of-multiplicities-two-and-three-September-24-2026/paper.pdf)

**M2. Les multiplicités 4 et 5 en quatre variables.** Il existe deux germes holomorphes convergents réduits sur $\mathbb C^4$, à point critique isolé à l’origine, dont les lieux des zéros sont ambiantement homéomorphes et dont les ordres sont 4 et 5. Cette construction indépendante part de deux applications finies de degré quatre. Le calcul des formes de Seifert tient compte de la façon dont les cycles se recollent. Leur congruence entière permet d’appliquer la classification des livres ouverts sur la sphère $S^7$, puis de prolonger l’équivalence jusqu’à l’origine. Le théorème porte sur les lieux des zéros. Les deux constructions laissent ouverte dans ces textes la question générale en trois variables complexes. [M2, p. 1, théorème 1.1] [M2, p. 2–3, stratégie] [M2, p. 29, proposition 9.6] [M2, p. 30, § 9.6] [Manuscrit du 27 septembre](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ambiently-homeomorphic-isolated-hypersurface-germs-in-C4-with-multiplicities-four-and-five-September-27-2026/paper.pdf)

**Vérification des ordres de M2.** Une fois les exposants communs fixés et le réel $s>0$ choisi suffisamment petit pour les deux cartes, posons $c=s^{-4}$. Dans les coordonnées de la première carte, la partie initiale vaut $T(cyz)(cyz-T^2)$. Ses monômes distincts $c^2Ty^2z^2$ et $-cT^3yz$ ont tous deux degré 5. Dans la seconde carte, $cyzX^2$ a degré 4. Le coefficient $c$ est non nul. Cela retrouve l’identification $f_5=f_{0,s}$ et $f_4=f_{1,s}$. L’hypothèse d’isolement fait l’objet d’une preuve distincte. [M2, p. 7–8, proposition 3.2] [M2, p. 12–14, lemme 5.3]

## Le témoin du laboratoire et la limite du transfert

**Fait local.** Le cycle 32 compare deux formules sur un cercle ordonné de six lampes. J’ai énuméré les 64 mots binaires à partir des clauses des deux témoins. Vingt mots respectent le cercle. Les huit nombres de violations individuelles et les 28 tailles d’intersections par paires sont identiques dans les deux instances. Les sommes correspondantes valent 29 et 10. Seul le trio de règles 6, 7 et 8 peut échouer simultanément. Il échoue sur un mot dans la première instance et sur aucun dans la seconde. Par inclusion-exclusion, il reste respectivement $20-(29-10+1)=0$ et $20-(29-10)=1$ solution. Le mot survivant est 001001. [Rapport du cycle 32](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md) · [Clauses des témoins](../../../laboratoire/07_EXPERIMENTS/CYC-0032/essai.py)

**Inférence de transfert.** Les deux domaines posent une question précise de détermination. Si deux objets ont la même observation, la quantité cherchée a-t-elle la même valeur sur les deux ? Les manuscrits prennent pour observation le type topologique ambiant et pour quantité l’ordre de l’équation. Le cycle prend les 36 comptes étiquetés et demande si une affectation survit. Pour déduire le témoin du cycle d’un couple de germes, il faudrait construire deux formules dont l’égalité des comptes découle de l’équivalence topologique et dont les verdicts opposés découlent des ordres distincts. Aucune correspondance de ce type n’apparaît dans les pièces lues. Le nombre de variables complexes fixe le cadre des exemples. Une borne de complexité pour SAT demanderait en plus un encodage et un coût en fonction de la longueur des formules.

**Verdict.** Aucun appui établi à une conclusion P/NP. Le témoin du cycle 32 suffit à prouver la perte d’information des comptes par paires dans son propre modèle.

## Contrôles et portée

Lecture ciblée des textes paginés et contrôle visuel sur les PDF de M1 (p. 1, 2 et 22) et M2 (p. 1 et 8). La contre-lecture a porté sur la dimension existentielle de M1, la dimension fixée de M2, l’ordre des deux cartes et la distinction entre homéomorphisme des lieux des zéros et équivalence des fonctions. Les calculs locaux ci-dessus vérifient les degrés et les deux verdicts booléens. Les isométries entières et les classifications topologiques sont rapportées d’après les manuscrits. L’index de formalisation fourni ne contient aucune entrée correspondant à ces titres. Cette lecture à un lecteur ne comprend ni compilation Lean ni audit indépendant des preuves.

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-059/README.md`](../../../fiches/openai-math-059/README.md)
