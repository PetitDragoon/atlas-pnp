---
aliases:
  - "Famille 367 · À quelle dimension le bord peut-il devenir singulier ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-367/README.md"
---

# Famille 367 · À quelle dimension le bord peut-il devenir singulier ?

Statut — Lecture ciblée. Le bilan de flux éclaire un certificat déjà établi de CYC-0026.  
Relevé — 2026-11-28  
Mots-clés — Bernoulli à une phase, frontière libre, dimension critique, stabilité, flux, glace  
Concepts — borne, modele, coupure, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 50)

## Questions et réponses

**Combien de dimensions faut-il pour que le bord d’une région d’énergie minimale puisse présenter une singularité intérieure ?** Jusqu’en dimension six, une forme homogène globale non nulle est nécessairement plate. Un exemple singulier existe en dimension sept, et le passage des formes homogènes aux minimiseurs locaux donne le même seuil pour les singularités intérieures.

**À quelle dimension peut apparaître une singularité pour la frontière libre du problème de Bernoulli à une phase ?** Les minimiseurs homogènes globaux non nuls sont des demi-plans jusqu’en dimension six. Le manuscrit donne un minimiseur singulier en dimension sept, où le lieu singulier d’un minimiseur local est localement fini.

**Quel calcul sur les flèches joue le rôle d’un passage de la divergence au flux de bord ?** On somme « sorties moins entrées » sur tous les sites d’une région. Chaque liaison intérieure disparaît, et les orientations du bord doivent donner un total nul.

## En mots simples

Une fonction est positive dans une région dont la frontière peut bouger. On cherche la forme qui minimise ensemble le coût des variations de la fonction et le volume de cette région. En grossissant près du bord, on examine des formes qui restent les mêmes à toutes les échelles. Jusqu’en dimension six, la stabilité exclut toute forme de ce type qui ne soit pas plate. En dimension sept, un exemple atteint le minimum avec un point singulier.

## Ce qui a débloqué

- **Familles** — variations, contradiction
- **Sphère de départ** — équations et dynamique
- **Transformation** — Comparer sur une section sphérique du cône le flux autorisé par la stabilité à la contribution imposée par une forme non plate.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Opposer la borne de stabilité au terme positif que produirait un cône non plat. — ancrage : « La stabilité borne ce flux, tandis que l’intérieur impose une contribution strictement positive si le cône hypothétique est non plat. »
- **Hypothèse qui rend l’outil applicable** — Les erreurs créées en découpant près des points exceptionnels doivent disparaître à la limite. — ancrage : « La contradiction exige que les erreurs de coupure tendent vers zéro. »
- **Forme d’obstacle levé** — Éliminer les deux dimensions encore possibles avant l’exemple singulier connu. — ancrage : « L’apport du manuscrit consiste à exclure cinq et six comme premières dimensions possibles. »
- **Ce que l’outil ne donne pas** — Sur le réseau discret, le bilan de flux suppose que la région à tester est déjà donnée.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le seuil annoncé dans le manuscrit

Où finit la région dans laquelle une fonction est positive ? Dans le problème de Bernoulli à une phase, cette frontière se déplace avec la fonction. L’énergie additionne le volume où la fonction est positive et le coût de ses variations. Sur une boule $B$, elle vaut $J(v;B)=\int_B(|\nabla v|^2+\mathbf 1_{\{v>0\}})\,dx$. Pour être un minimiseur global, une fonction $u\geq0$ de classe $H^1_{\rm loc}(\mathbb R^d)$ doit satisfaire $J(u;B)\leq J(v;B)$ dans **toute** boule, pour **tout** concurrent non négatif de classe $H^1(B)$ ayant la même trace au bord. La dimension $d$ compte les coordonnées de l’espace. L’énoncé ne fixe aucune taille d’entrée en bits. [M1, p. 1, (1.1)]

Le théorème 1.1 classe les minimiseurs globaux non nuls qui vérifient $u(rx)=ru(x)$ pour tout $r>0$, presque partout en $x$. Pour $1\leq d\leq6$, chacun a la forme $u(x)=\max(x\cdot e,0)$ pour un vecteur unitaire $e$. En dimension sept, **il existe** un minimiseur homogène non plat. L’apport du manuscrit consiste à exclure cinq et six comme premières dimensions possibles. L’exemple en dimension sept est dû à De Silva et Jerison. [M1, p. 1, théorème 1.1 ; p. 2 ; p. 34–35, théorème 7.3]

Pour tout ouvert de $\mathbb R^n$, $n\geq2$, et tout minimiseur local non négatif, la frontière libre intérieure est lisse hors de l’ensemble singulier. Cet ensemble est vide jusqu’à la dimension six incluse et localement fini en dimension sept. Sa dimension de Hausdorff est au plus $n-7$ pour $n\geq7$. Pour **chaque** telle dimension, un minimiseur global atteint la borne. Le manuscrit étend l’exemple de dimension sept en le rendant indépendant des $n-7$ coordonnées supplémentaires. [M1, p. 1, corollaire 1.2 ; p. 35, §8] [Manuscrit unique de la famille, version du 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026.pdf)

## Une étape commune avec le réseau de glace

**Dans le manuscrit.** Sur une composante de la phase positive découpée par la sphère, la preuve intègre la divergence d’un champ construit à partir des dérivées du minimiseur. L’intégrale devient un flux de bord. La stabilité borne ce flux, tandis que l’intérieur impose une contribution strictement positive si le cône hypothétique est non plat. Des fonctions de coupure écartent provisoirement les points où le tenseur hessien s’annule et ne peut être normalisé et, dans le cas suspendu, les deux pointes. La contradiction exige que les erreurs de coupure tendent vers zéro. [M1, p. 3 ; p. 32–33, lemme 7.2 ; p. 34–35, théorème 7.3]

**Dans le laboratoire.** En CYC-0026, chaque sommet d’un réseau fini doit avoir deux flèches entrantes et deux sortantes. Sur une région $R$ du témoin, la somme des flux sortants nets des sommets vaut donc zéro. Chaque arête interne intervient une fois dans chaque sens et disparaît de la somme. Les huit sommets de degré quatre et leurs neuf arêtes internes donnent $4\times8-2\times9=14$ arêtes de bord. Huit sorties sont déjà prescrites. Même en orientant les six autres vers l’intérieur, le flux sortant net est au moins $8-6=2$. Ce calcul certifie l’impossibilité du prolongement, pour toute période paire à partir de quatre dans la construction. [Preuve de CYC-0026](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0026.md)

**Inférence de transfert.** L’opération commune consiste à sommer sur une région pour rendre une incompatibilité visible à son bord. Sur le graphe, la fonction test peut être l’indicatrice exacte de $R$ et les annulations sont finies. Le manuscrit aide ainsi à expliquer le certificat une fois $R$ fourni. La région du témoin est déjà construite dans le cycle. Pour en découvrir une à partir de lectures arbitraires, il faudrait encore une règle qui choisisse les sommets. La classification des cônes et son seuil de sept ne donnent aucune telle règle.

## Contrôles et verdict

Lecture en texte des énoncés, de la stratégie, de la comparaison intégrée et de la preuve de netteté. Contrôle sur les images du PDF des quantificateurs page 1, du flux sortant page 33 et des onze coefficients de bord page 30. La somme des valeurs absolues des onze numérateurs est $1\,656\,725\,282$. Avec le dénominateur $250\,000^2$, la marge vaut exactement $1/4-1\,656\,725\,282/250\,000^2=6\,984\,137\,359/31\,250\,000\,000>0$, comme annoncé [M1, p. 30, (6.26)]. Ce recalcul part des coefficients imprimés. Leur dérivation tensorielle complète reste hors de cette vérification. Le bilan de quatorze arêtes a été recalculé séparément. Contre-lecture par le même lecteur, sans audit indépendant.

**Verdict.** Le lemme de flux éclaire la vérification d’une coupure déjà connue de CYC-0026. Aucun gain sur sa découverte, sur le coût de SAT ou sur P contre NP n’est établi.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui emploient ces travaux. [M1, bibliographie p. 49](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026.pdf#page=49).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| H. W. Alt et L. A. Caffarelli, *Existence and regularity for a minimum problem with free boundary* | 1981 | [M1, réf. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026.pdf#page=49) · P. 2 et 4–5. La théorie variationnelle donne les propriétés locales de base des minimiseurs, reprises dans la proposition 2.1. | à verser |
| D. De Silva, *Free boundary regularity for a problem with right hand side* | 2011 | [M1, réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026.pdf#page=49) · P. 2 et 5. L’amélioration de la platitude, employée dans la présentation de Velichkov, donne un voisinage régulier à partir d’une limite plane. | à verser |
| D. De Silva, F. Ferrari et S. Salsa, *Two-phase problems with distributed sources: regularity of the free boundary* | 2014 | [M1, réf. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026.pdf#page=49) · P. 5. La définition des solutions de viscosité à deux phases sert à vérifier les hypothèses du théorème de régularité au bord. | à verser |
| D. De Silva, F. Ferrari et S. Salsa, *Regularity of higher order in two-phase free boundary problems* | 2019 | [M1, réf. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026.pdf#page=49) · P. 5. Le résultat de régularité d’ordre supérieur autorise les dérivations au bord dans la phase positive. | à verser |
| D. De Silva et D. Jerison, *A singular energy minimizing free boundary* | 2009 | [M1, réf. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026.pdf#page=49) · P. 7 et 35. Le minimiseur singulier en dimension sept donne l’exemple optimal, puis ses prolongements constants dans les dimensions supérieures. | à verser |
| J. K. Hunter, *Notes on Partial Differential Equations* | 2014 | [M1, réf. 12](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026.pdf#page=49) · P. 5. Les estimations harmoniques au bord donnent la régularité de la fonction du côté positif. | à verser |
| D. Jerison et O. Savin, *Some remarks on stability of cones for the one-phase free boundary problem* | 2015 | [M1, réf. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026.pdf#page=49) · P. 2, 7 et 15. La platitude jusqu’en dimension quatre et le seuil radial dans l’inégalité de stabilité servent au traitement des dimensions cinq et six. | à verser |
| P. A. Parrilo, *Semidefinite programming relaxations for semialgebraic problems* | 2003 | [M1, réf. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026.pdf#page=49) · P. 22. Les matrices de Gram fournissent le format de certificat de positivité des polynômes, vérifié ici en arithmétique rationnelle. | à verser |
| B. Velichkov, *Regularity of the One-phase Free Boundaries* | 2023 | [M1, réf. 17](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026.pdf#page=50) · P. 4–5 et 35. Les résultats de compacité, de platitude et de réduction de dimension transforment la classification des cônes en régularité locale. | à verser |
| G. S. Weiss, *Partial regularity for a minimum problem with free boundary* | 1999 | [M1, réf. 18](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026/The-critical-dimension-for-one-phase-Bernoulli-minimizers-September-24-2026.pdf#page=50) · P. 35. La réduction de dimension donne la borne sur la taille du lieu singulier et sa finitude locale en dimension critique. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-367/README.md`](../../../fiches/openai-math-367/README.md)
