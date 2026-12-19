---
aliases:
  - "Famille 107 · Multiplier deux matrices et calculer un certificat de comptage"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-107/README.md"
---

# Famille 107 · Multiplier deux matrices et calculer un certificat de comptage

Statut — Trois prépublications examinées. Appui arithmétique ciblé aux cycles 32 et 37.  
Relevé — 2026-11-28  
Mots-clés — multiplication matricielle, exposant, rang tensoriel, matrice de Gram, Gallot–Kounias, matrice de transfert, CYC-0032, CYC-0037  
Concepts — asymptotique, borne, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 25)

## Questions et réponses

**Combien d’opérations faut-il pour multiplier deux grandes matrices carrées si un calcul intermédiaire peut servir à plusieurs cases du produit ?** Pour des coefficients complexes, le premier manuscrit donne un exposant au plus égal à neuf quarts. La borne d’opérations admet une perte arbitrairement petite dans l’exposant, fixée avant de choisir l’algorithme. Les deux autres manuscrits traitent aussi les dimensions rectangulaires ou les corps de caractéristique quelconque.

**Quelle borne de multiplication rapide s’applique au certificat du cycle 32 ?** Une fois le Gram inversible G et le vecteur b fournis, on résout Ga=b en O(t puissance c) opérations de corps pour un c inférieur à 2,258. Le coût binaire et la construction des entrées doivent être comptés séparément.

**Combien de multiplications entières Strassen économise-t-il sur le compteur périodique testé ?** Un produit de matrices quatre par quatre passe de 64 à 49 multiplications en deux niveaux. Sur le témoin à 4 096 blocs, le gain total est de 180 multiplications.

## En mots simples

Si on remplit les cases du produit une à une, on répète une partie du travail. Pour partager les calculs, il faut pouvoir séparer à la fin les contributions destinées à des cases différentes. Dans une étape de la preuve, deux des trois groupes de variables indiquent déjà à quel bloc appartient un terme. On attribue une étiquette provisoire et on ne conserve que les termes dont elle coïncide avec le bloc indiqué. Cette séparation permet d’analyser le coût quand la taille des matrices augmente.

## Ce qui a débloqué

- **Familles** — algébrisation, décomposition
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — algèbre
- **Outil** — Attribuer une étiquette provisoire par projection de Fourier puis ne conserver que le poids nul. — ancrage : « À partir de $5M$ copies pour $M$ blocs, une projection de Fourier autorise des étiquettes provisoires $g$. Parmi les termes restants, le poids total est $(g-h)^2$. Garder le poids zéro sépare donc exactement les blocs corrects, chacun avec un produit scalaire auxiliaire de dimension $M$. »
- **Hypothèse qui rend l’outil applicable** — Les deuxième et troisième groupes de variables désignent déjà le même bloc et aucun terme ne relie des blocs différents. — ancrage : « Considérons des blocs qui partagent leur premier groupe de variables, mais dont les deuxième et troisième groupes identifient déjà le même bloc $h$, sans termes entre blocs dépareillés. »
- **Forme d’obstacle levé** — Séparer les blocs même lorsqu’ils utilisent en commun le premier groupe de variables. — ancrage : « Garder le poids zéro sépare donc exactement les blocs corrects, chacun avec un produit scalaire auxiliaire de dimension $M$. »
- **Ce que l’outil ne donne pas** — La borne arithmétique une fois les comptes fournis ne règle ni le coût en bits ni le cas singulier de l’application locale.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages d’emploi de M1 à M3 de la famille 107. Le minorant de 379-M6 intervient ensuite dans la comparaison de portée. [Liste complète des 28 travaux](../../../laboratoire/02_LITERATURE/openai-math-107-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| V. Strassen, *The asymptotic spectrum of tensors* | 1988 | M1, p. 2–3 et 10. Les caractères du semi-anneau tensoriel expriment l’exposant au moyen d’invariants multiplicatifs. [M1, réf. 16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/paper.pdf#page=13) | à verser |
| E. Kowalski, *An Introduction to the Representation Theory of Groups* | 2014 | M1, p. 7. La suite exacte de degré un pour les puissances symétriques sert à construire la dégénérescence compatible avec les applications de multiplication. [M1, réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/paper.pdf#page=13) | à verser |
| A. Tychonoff, *Ein Fixpunktsatz* | 1935 | M1, p. 10. Le théorème du point fixe fournit un point fixe d’une application continue sur un convexe compact d’états. [M1, réf. 17](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/paper.pdf#page=13) | à verser |
| Volker Strassen, *Gaussian elimination is not optimal* | 1969 | M2, p. 4. L’élimination rapide transporte le gain de l’exposant matriciel aux systèmes linéaires. L’identité à sept produits sert aussi au contrôle fini de la fiche. [M2, réf. 28](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026.pdf#page=83) | à verser |
| Arnold Schönhage, *Partial and total matrix multiplication* | 1981 | M2, p. 9–10, et M3, p. 4. L’inégalité de somme asymptotique transforme des produits matriciels indépendants en borne sur l’exposant. [M2, réf. 24](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026.pdf#page=83) | à verser |
| Don Coppersmith et Shmuel Winograd, *Matrix multiplication via arithmetic progressions* | 1990 | M2, p. 9 et 28–32, et M3, p. 5. Le tenseur de départ et l’extraction par étiquettes sans progressions permettent de séparer les produits. [M2, réf. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026.pdf#page=82) | à verser |
| Josh Alman, Ran Duan, Virginia Vassilevska Williams, Yinzhan Xu, Zixuan Xu et Renfei Zhou, *More asymmetry yields faster matrix multiplication* | 2026 | M2, p. 72–74, utilise les tables antérieures pour sa comparaison. M3, p. 7 et 14, étend les tests de compatibilité et le regroupement des populations à plusieurs profondeurs. [M3, réf. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026.pdf#page=34) | à verser |
| Virginia Vassilevska Williams, Yinzhan Xu, Zixuan Xu et Renfei Zhou, *New bounds for matrix multiplication: from alpha to omega* | 2023 | M2, p. 72–74, utilise la table des exposants. M3, p. 7 et 14, reprend la récupération après suppressions sur les trois groupes de variables. [M3, réf. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026.pdf#page=35) | à verser |

## Résultat

**Verdict.** La famille fournit un majorant pour calculer le certificat du cycle 32 lorsque sa matrice est inversible. Sur le cycle 37, une identité classique rappelée dans les manuscrits économise 180 multiplications entières pour le témoin à 4 096 blocs. Les deux résultats concernent des opérations précises des agents. Le nombre de solutions peut encore dépendre d’une information absente de la matrice.

## Ce que démontrent les trois manuscrits

La multiplication ordinaire de deux matrices carrées de côté $n$ calcule $n^2$ cases en faisant $n$ multiplications pour chacune. Un algorithme peut partager certains calculs entre plusieurs cases. L’exposant $\omega_F$ mesure le coût asymptotique en opérations dans le corps $F$ quand le côté augmente. Le nombre de bits des coefficients et le temps passé à lire une formule SAT sont d’autres mesures.

| Manuscrit | Énoncé et rôle dans la famille |
|---|---|
| M1, 2 octobre 2026 | Pour tout $\varepsilon>0$, il existe un algorithme pour multiplier deux matrices complexes de côté $n$ en $O_\varepsilon(n^{9/4+\varepsilon})$ opérations arithmétiques. Ainsi $\omega_{\mathbb C}\leq 9/4$. La constante et l’algorithme peuvent dépendre de $\varepsilon$. Le manuscrit améliore le majorant carré de M2 sur les complexes. [M1, p. 1, théorème 1.1][m1] |
| M2, 24 septembre 2026 | Pour les dimensions $n\times\lceil n^k\rceil$ et $\lceil n^k\rceil\times n$, on note $w(k)$ l’exposant et $\alpha$ le supremum des $k\in[0,1]$ tels que $w(k)=2$. Sur $\mathbb C$, $\omega<2{,}258$, $\alpha>0{,}465$ et $w(0{,}709)<2{,}092$. Les trois bornes valent sur tout corps de caractéristique zéro. Les deux majorants stricts valent aussi hors d’un même ensemble fini de caractéristiques premières, que la preuve ne détermine pas. Le transfert de la borne sur $\alpha$ est démontré en caractéristique zéro. Ces énoncés rectangulaires apportent une information supplémentaire par rapport à M1. [M2, p. 3, théorème 1.1, et p. 76–77, corollaires 14.1–14.2][m2] |
| M3, 24 septembre 2026 | Pour **tout corps fixé** $F$, y compris en caractéristique deux, $\omega_F<2{,}371054886006746$. Les algorithmes arithmétiques sont exacts et leurs constantes peuvent dépendre de $F$. La méthode répartit les tests de compatibilité sur trois groupes de variables. Quand plusieurs niveaux utilisent le même ordre de priorité sur ces groupes, leurs capacités peuvent s’additionner avant de prendre le minimum. Une perte à un niveau peut alors être compensée à un autre. [M3, p. 2, théorème 1.1, et p. 9, théorème 3.1][m3] |

**Un lemme de M1.** Considérons des blocs qui partagent leur premier groupe de variables, mais dont les deuxième et troisième groupes identifient déjà le même bloc $h$, sans termes entre blocs dépareillés. À partir de $5M$ copies pour $M$ blocs, une projection de Fourier autorise des étiquettes provisoires $g$. Parmi les termes restants, le poids total est $(g-h)^2$. Garder le poids zéro sépare donc exactement les blocs corrects, chacun avec un produit scalaire auxiliaire de dimension $M$. Cette méthode suppose que deux groupes portent déjà l’étiquette. Dans le cycle 32, deux familles de clauses ont exactement les mêmes données par paires. Le lemme ne reconstitue pas leur intersection triple à partir de ces données. [M1, p. 4–5, proposition 3.1][m1] · [Témoin local du cycle 32, § 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

## Une étape du cycle 32 dont on peut borner le coût

**Fait du laboratoire.** Sur le cercle signé, $N$ est le nombre de mots autorisés par les fenêtres du cercle. Pour $t$ règles supplémentaires, $b_i$ compte les mots qui enfreignent la règle $i$ et $G_{ij}$ ceux qui enfreignent à la fois $i$ et $j$. Une fois ces entiers calculés, les agents résolvent $Ga=b$ sur les rationnels. Le résidu optimal $R=N-b^{\mathsf T}a$ majore le nombre de solutions. S’il est strictement inférieur à un, il certifie qu’il n’y en a aucune. Le cycle démontre la compatibilité du système même lorsque $G$ est singulière. [Démonstration, § 1–2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Transfert.** Lorsque $G$ est inversible, la résolution exacte d’un système dense est précisément l’application de la multiplication rapide que M2 donne p. 4, avec des tests exacts de nullité pour les pivots. Sur $\mathbb C$, on obtient $O(t^c)$ opérations pour un certain $c<2{,}258$, une fois $G$ et $b$ fournis. Les entrées entières plongent dans $\mathbb C$ et la solution unique est rationnelle. Le certificat peut toujours être contrôlé par $Ga=b$. Cette estimation mesure le calcul après la collecte de $1+t+\binom t2$ comptes. Le coût binaire des intermédiaires et le traitement des matrices singulières demandent les justifications propres au laboratoire. [M2, p. 4, application à l’élimination][m2] · [Coût en bits dans le cycle 32](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Contrôle sur deux formules.** À partir des huit masques de chacune des instances à six lampes du § 4, j’ai reconstruit $G$ par intersections de bits et résolu les deux systèmes en fractions exactes. Dans les deux cas, $\det G=2268$. En ajoutant la colonne $b$, la ligne $b^{\mathsf T}$ et la case d’angle $N=20$, le déterminant vaut $3672$. Son quotient par $\det G$ retrouve indépendamment le résidu $R=3672/2268=34/21$. L’union des masques laisse respectivement **zéro et un** mot. Un calcul plus rapide du même résidu conserve cette ambiguïté. Dans ce témoin, l’intersection des règles 6, 7 et 8 suffit à la lever. [Masques, configurations et intersection triple](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

## Un calcul fini sur le compteur du cycle 37

**Fait du laboratoire.** Sur le cercle de $6t$ lampes dont les blocs de six portent chacun la même clause positive, deux bits de bord donnent quatre états. Les cases de la matrice entière $B$ comptent les parcours de chaque état vers chaque autre dans un bloc. Le nombre de mots est $\operatorname{tr}(B^t)$. La dimension reste quatre quand le nombre de blocs augmente. [Démonstration, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md) · [Compteur du laboratoire](../../../laboratoire/07_EXPERIMENTS/CYC-0037/cercle.py)

**Transfert et test.** J’ai comparé le produit dense du compteur à l’identité de Strassen rappelée par M1, appliquée deux fois par découpage en quatre blocs. Chaque produit $4\times4$ demande alors $7^2=49$ multiplications entières au lieu de $4^3=64$. Le contrôle remplace en mémoire cette seule opération et garde l’exponentiation binaire du laboratoire. [M1, p. 1, introduction][m1] · [Expérience et mesures du cycle 37](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

| Blocs $t$ | Résultat identique dans les deux calculs | Produits matriciels | Multiplications scalaires, dense / Strassen |
|---:|---:|---:|---:|
| 1 | 19 mots | 0 | 0 / 0 |
| 8 | 5 123 696 419 mots | 3 | 192 / 147 |
| 4 096 | même entier de 16 515 bits | 12 | 768 / 588 |

Le gain mesuré porte sur les multiplications des entrées. Strassen utilise aussi des additions et des soustractions. Le temps total n’a pas été chronométré. Ce gain fini vient de l’identité classique à sept produits. Le nouvel exposant $9/4$ concerne des côtés croissants et ne fournit pas un seuil de rentabilité pour ces matrices à quatre états.

## Ce que la famille 379 ajoute

Le manuscrit du 24 novembre *The matrix multiplication exponent is nine fourths* cite précisément M1 en référence [41] pour le **majorant complexe**. Pour le majorant $9/4$ sur tous les corps, il renvoie à Amanov, van den Berg et Zuiddam après l’extension de Lü. Sa contribution propre est le **minorant** qui donne $\omega_F=9/4$ pour tout corps dans le modèle des circuits arithmétiques formels. Pour chaque $n\geq2$, son corollaire 1.2 exige au moins $\lceil n^{9/4}/2\rceil$ portes de multiplication ou de division non scalaires pour le produit de deux matrices d’entrées indépendantes. Élever une matrice particulière $B$ à une puissance est une tâche plus spécialisée. Cette borne de portes ne fixe donc aucun minimum pour le test du cycle 37. [379-M6, p. 1–2 et p. 110, référence 41][m379] · [[3 - Veille OpenAI Math/openai-math-379|Fiche de la famille 379]]

**Portée des vérifications.** Les trois PDF de la famille comptent 13, 83 et 35 pages. J’ai comparé leurs tailles et leurs empreintes au catalogue figé, ainsi que celles de 379-M6. J’ai confronté les énoncés et leurs conditions aux textes paginés et aux passages agrandis à 200 ppp de M1 p. 1 et 5, M2 p. 3, M3 p. 2 et 379-M6 p. 1. La contre-lecture a vérifié en particulier l’ordre des quantificateurs de M1, les exceptions de caractéristique de M2 et le sens des bornes de 379-M6. L’index Lean répertorie les déclarations sur les exposants carré, dual et rectangulaire ainsi qu’une déclaration distincte sur la borne tous corps, et porte le statut de revue *unchecked*. Cette lecture de l’index n’atteste pas une compilation locale. Les calculs finis ci-dessus ont été exécutés pour cette fiche. Les preuves tensorielles complètes et leurs certificats numériques restent hors de cette contre-lecture à lecteur unique. [Catalogue local](../../../laboratoire/02_LITERATURE/openai-math/catalogue.json) · [Index Lean de la révision figée][lean]

[m1]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Matrix-Multiplication-Nine-Fourths-October-2-2026/paper.pdf
[m2]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026/Complex-Matrix-Multiplication-Below-2.258-and-Rectangular-Bounds-September-24-2026.pdf
[m3]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026/Staggered-extraction-for-exact-matrix-multiplication-over-every-field-September-24-2026.pdf
[m379]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf
[lean]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml

## Liaisons

- résout : [[3 - Veille OpenAI Math/openai-math-379|Famille 379 — Géométrie des tenseurs, circuits arithmétiques et tournesols]] (établit le majorant complexe cité par le sixième manuscrit de)
- précise : [[3 - Veille OpenAI Math/openai-math-109|Famille 109 · Multiplier deux entiers en moins de \(n\log n\) pas]] (mesure le nombre de multiplications scalaires sur le compteur périodique de)

## Liens Obsidian

- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-107/README.md`](../../../fiches/openai-math-107/README.md)
