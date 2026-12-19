---
aliases:
  - "Famille 264 · Jusqu’où peut-on prolonger l’espace-temps près d’un trou noir de Kerr ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-264/README.md"
---

# Famille 264 · Jusqu’où peut-on prolonger l’espace-temps près d’un trou noir de Kerr ?

Statut — Appui local à l’extraction d’un coefficient du cycle 17, par le lemme d’interpolation de M2.  
Relevé — 2026-11-28  
Mots-clés — censure cosmique forte, Kerr, régularité, transport parallèle, interpolation, coefficient cubique  
Concepts — verification, transfert, borne
Repasse — 2026-12-02, GPT (repasse complète, lot 40)

## Questions et réponses

**Comment déceler qu’un espace-temps perturbé ne peut se prolonger si ses dérivées ne sont contrôlées qu’en moyenne ?** Une mesure de transport le long d’une seule boucle ne suffit plus. Le premier manuscrit moyenne ces mesures sur des familles de boucles et trouve des positions où les estimations qu’imposerait le prolongement sont incompatibles avec la perturbation.

**En quel sens les extensions futures C² sont-elles exceptionnelles près d’un pont de Kerr en rotation ?** Pour des données lisses du vide proches d’un fond tournant sous-extrémal fixé, celles qui admettent une telle extension forment un ensemble maigre dans la topologie précisée.

**Comment retrouver un coefficient cubique dans la table booléenne du cycle 17 ?** On prend la parité h des quatre valeurs sur les deux pivots, les autres entrées étant fixées. La différence modulo deux entre h(0) et h(eᵢ) isole le coefficient des deux pivots et de la variable i.

## En mots simples

On suit un vecteur autour de petits circuits et on observe son changement au retour. Un prolongement assez régulier limiterait ce changement. Quand le contrôle des dérivées ne vaut qu’en moyenne, il ne dit rien sur un circuit choisi à l’avance. On déplace alors les circuits et on compare les mesures là où les deux estimations restent valables. Une petite perturbation peut y produire un signal incompatible avec le prolongement.

## Ce qui a débloqué

- **Familles** — contradiction, approximation
- **Sphère de départ** — physique mathématique
- **Sphère d’accueil** — analyse
- **Outil** — Combiner l’interpolation de M2 avec une moyenne sur les positions des boucles. — ancrage : « M1 reprend l’interpolation de M2 et moyenne les observations sur des familles de boucles. »
- **Hypothèse qui rend l’outil applicable** — Un prolongement de la régularité visée donne une connexion localement de carré intégrable. — ancrage : « Les dérivées faibles de la métrique, et donc les coefficients de connexion, sont alors localement de carré intégrable. »
- **Forme d’obstacle levé** — Trouver des positions où les deux estimations restent simultanément valables après exclusion des positions exceptionnelles. — ancrage : « Après retrait des ensembles exceptionnels, il subsiste des positions communes où deux estimations de courbure sont incompatibles avec le signal construit. »
- **Ce que l’outil ne donne pas** — Le résultat de M1 exige un contrôle des dérivées en plus de la continuité.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Trois degrés de régularité au-delà de l’horizon

Les données initiales d’Einstein dans le vide déterminent une région maximale où l’évolution reste prédictible. Pour le trou noir en rotation de Kerr, il existe un prolongement lisse au-delà de cette région. Que devient cette possibilité si l’on modifie légèrement la géométrie initiale ? Les trois manuscrits répondent pour des perturbations lisses d’un pont de Kerr complet à deux extrémités, sans hypothèse de symétrie. Ils considèrent toute sortie future du développement maximal globalement hyperbolique, dès qu’une courbe de genre temps rejoint le bord de son image. Le prolongement peut contenir de la matière. [M3, p. 3–4, définition 1.1 et théorème 1.2]

L’entrée est une métrique spatiale et une seconde forme fondamentale satisfaisant les contraintes du vide sur $\mathbb R\times S^2$. Ces champs ont une infinité de degrés de liberté. Le voisinage est défini par $p_{10}(d-d_*)<\varepsilon$, où $d_*$ est le pont de référence et $p_{10}$ contrôle les dérivées pondérées jusqu’à l’ordre dix. Les semi-normes de tout ordre fini définissent la topologie. Un ensemble maigre y est une réunion dénombrable d’ensembles dont l’adhérence a un intérieur vide. Cette notion de généricité ne donne aucune proportion de données. Le rayon peut dépendre du trou noir fixé. [M1, p. 2–3, équations (1.1)–(1.3) et théorème 1.2]

**M3 · Une mesure des forces de marée.** Pour toute masse $M>0$ et toute rotation fixée $0<a<M$, il existe un voisinage où les données admettant un prolongement futur $C^2$ forment un ensemble maigre. Un tel prolongement borne la courbure mesurée dans des repères transportés le long d’une famille de géodésiques. Pour contredire une borne $N$ donnée, il suffit de réaliser sur une donnée arbitrairement proche une mesure strictement supérieure à $N$, en un temps propre fini. La construction d’une petite perturbation oscillante et l’amplification de son signal dans l’intérieur fournissent cette observation. M3 établit la géométrie et les perturbations dont se servent les deux autres textes. [M3, p. 4, théorème 1.2, p. 9, lemme 2.2, p. 11, proposition 2.6 et p. 113, §9.10] [PDF M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quantitative-Near-Kerr-Evolution-and-Generic-C2-Future-Inextendibility-September-23-2026/paper.pdf)

**M2 · Le transport autour d’une boucle.** Pour chaque $M>0$ et $0<a<M$ fixés, une intersection dénombrable dense d’ouverts du voisinage est constituée de données sans prolongement futur $C^1$. À cette régularité, la connexion est continue, tandis que la courbure peut être non bornée. La preuve suit alors un vecteur autour de petites boucles et mesure son changement au retour. Le terme quadratique en la taille de la boucle révèle la courbure. Le lemme 8.5 extrait ce terme à partir de 18 tailles, zéro compris, en contrôlant le reste par la dérivée d’ordre 18. Parmi deux perturbations de signes opposés, au moins une viole la borne de transport pour tout paramètre d’expérience assez grand. M2 utilise des résultats intermédiaires de M3. [M2, p. 3–4, §1.2, p. 6, théorème 2.3 et p. 62–63, lemme 8.5 et proposition 8.6] [PDF M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Generic-C1-Future-Inextendibility-Near-Rotating-Subextremal-Kerr-Spacetimes-September-23-2026/paper.pdf)

**M1 · Une famille de boucles pour une connexion faible.** Pour chaque $M>0$ et $0<|a|<M$ fixés, les données admettant un prolongement futur à métrique continue, non dégénérée et de classe $W^{1,2}_{\mathrm{loc}}$ forment un ensemble maigre dans le voisinage choisi. Les dérivées faibles de la métrique, et donc les coefficients de connexion, sont alors localement de carré intégrable. Cette hypothèse contrôle une intégrale sur les positions et ne garantit pas de valeur de la connexion le long d’une courbe prescrite. M1 reprend l’interpolation de M2 et moyenne les observations sur des familles de boucles. Après retrait des ensembles exceptionnels, il subsiste des positions communes où deux estimations de courbure sont incompatibles avec le signal construit. La seule continuité de la métrique reste hors de la conclusion. [M1, p. 3, définition 1.1 et théorème 1.2, p. 53, proposition 7.3, p. 55, équation (7.22) et p. 56, théorème 7.4] [PDF M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Generic-Future-Inextendibility-with-Square-Integrable-Connection-Near-a-Fixed-Kerr-Spacetime-September-23-2026/paper.pdf)

## Extraire un bit du profil cubique au cycle 17

**Fait du laboratoire.** Pour une table booléenne $F(x_1,x_2,z)$, les agents fixent les autres entrées $z$ et prennent la parité $h(z)$ des quatre valeurs sur les deux pivots $x_1,x_2$. Le coefficient du monôme $x_1x_2z_i$ dans la forme normale algébrique vaut $h(0)\oplus h(e_i)$, où $e_i$ allume uniquement le bit $i$. Cette identité donne accès au profil d’une fonction. Le calcul de la probabilité de collision entre profils exige encore de connaître les effectifs dans la population de fonctions. [Preuve du cycle 17](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0017.md) · [Bilan du cycle 17](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

**Inférence de transfert.** Le lemme 8.5 de M2 fournit une autre vérification du calcul de $h$. Fixons $z$, notons $f_{uv}=F(u,v,z)$ et relevons ces quatre bits dans les entiers. Le polynôme qui interpole les valeurs aux quatre coins du carré, restreint à sa diagonale, est

$$q_z(t)=f_{00}(1-t)^2+(f_{01}+f_{10})t(1-t)+f_{11}t^2.$$

Avec le pas un, les poids $c_j$ du lemme vérifient $\sum_{j=0}^{17}c_j j^k=1$ pour $k=2$ et zéro pour les autres entiers de 0 à 17. Leur combinaison des valeurs $q_z(j)$ donne donc exactement le coefficient $f_{00}-f_{01}-f_{10}+f_{11}$, puisque le reste d’ordre 18 s’annule. Ce coefficient est entier. **C’est seulement alors qu’on réduit modulo deux**, ce qui donne $h(z)$. Sur les deux faces $z=0$ et $z=e_i$, la différence de ces deux entiers donne le bit cubique après réduction. Les valeurs hors du carré sont calculées par la formule de $q_z$ à partir des quatre bits disponibles. [M2, p. 62, lemme 8.5]

**Test.** Pour $F(x_1,x_2,z)=(x_1\lor x_2)z$ à trois entrées, les deux diagonales sont $0$ et $2t-t^2$. Le coefficient passe de $0$ à $-1$, donc le bit cubique vaut $1$. Avec les poids publiés, un calcul en fractions exactes a retrouvé les 18 identités de moments, puis la parité sur les 16 faces booléennes possibles et le bit cubique sur les 256 tables à trois entrées. L’étape du cycle se fait déjà avec les huit bits des deux faces. Cette traduction vérifie l’extraction sans économiser de lectures et sans estimer la fréquence d’aucun profil.

## Portée et contrôles

**Verdict.** Le lemme d’interpolation de M2 s’applique exactement à une étape close du cycle 17. Le modèle de Kerr et son résultat de généricité ne donnent ni loi de probabilité sur les circuits ni nouvelle borne pour P contre NP.

Lecture ciblée des trois textes paginés, avec contre-lecture des définitions de sortie, des signes du paramètre de rotation, des quantificateurs et du reste d’interpolation. Contrôle visuel à 200 ppp des trois théorèmes principaux sur les pages PDF M1 p. 3, M2 p. 6 et M3 p. 4, du lemme d’extraction sur M2 p. 62 et de l’intersection des familles d’observations sur M1 p. 56. Les estimations d’évolution des équations d’Einstein n’ont pas été reproduites. L’index officiel fourni ne répertorie aucune entrée Kerr pour cette famille. Aucune compilation Lean locale ni aucun audit indépendant n’a eu lieu pour cette lecture. Révision du corpus : 3344da59991ed94f9ba711217b29c1d760badfa6.

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages d’emploi des manuscrits [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Generic-Future-Inextendibility-with-Square-Integrable-Connection-Near-a-Fixed-Kerr-Spacetime-September-23-2026/paper.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Generic-C1-Future-Inextendibility-Near-Rotating-Subextremal-Kerr-Spacetimes-September-23-2026/paper.pdf), [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quantitative-Near-Kerr-Evolution-and-Generic-C2-Future-Inextendibility-September-23-2026/paper.pdf). Le tableau retient les étapes décisives. La [liste complète des 32 travaux](../../../laboratoire/02_LITERATURE/famille-264-prolongements-pres-de-kerr-travaux-anterieurs.md) précise les autres emprunts.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Yvonne Choquet-Bruhat et Robert Geroch, *Global aspects of the Cauchy problem in general relativity* | 1969 | Le développement maximal et l’unicité du problème de Cauchy permettent de comparer les expériences à temps fini. (M1 [3] · M1, p. 12) | à verser |
| Dietrich Häfner, Peter Hintz et András Vasy, *Linear stability of Kerr black holes in the full subextremal range* | 2025 | Les profils de jauge et les modes stationnaires donnent les données spectrales de départ du calcul extérieur. (M1 [14] · M3, p. 29) | à verser |
| Semyon Dyatlov, *Spectral gaps for normally hyperbolic trapping* | 2016 | L’estimation sortante près du piégeage normalement hyperbolique contrôle les hautes fréquences. (M1 [10] · M3, p. 26) | à verser |
| OpenAI, *Quantitative Near-Kerr Evolution and Generic C2 Future Inextendibility* | 2026 | La géométrie d’évolution et l’amplification des perturbations de M3 entrent dans les expériences des deux autres textes. (M1 [23] · M2, p. 58) | [[3 - Veille OpenAI Math/openai-math-264\|Fiche de famille]] |
| OpenAI, *Generic C1 Future Inextendibility Near Rotating Subextremal Kerr Spacetimes* | 2026 | M1 reprend le lemme d’interpolation de M2 pour isoler le coefficient quadratique du transport. (M1 [22] · M1, p. 55) | [[3 - Veille OpenAI Math/openai-math-264\|Fiche de famille]] |
| Philippe G. LeFloch et Cristinel Mardare, *Definition and stability of Lorentzian manifolds with distributional curvature* | 2007 | Une métrique continue non dégénérée à dérivées localement de carré intégrable a une connexion de même intégrabilité. (M1 [16] · M1, p. 3) | à verser |
| Jan Sbierski, *On holonomy singularities in general relativity and the C^{0,1}_{loc}-inextendibility of spacetimes* | 2022 | L’obstruction par holonomie à régularité lipschitzienne fournit le principe de comparaison sur des boucles. (M1 [30] · M1, p. 49) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-264/README.md`](../../../fiches/openai-math-264/README.md)
