---
aliases:
  - "Famille 148 · La dimension d’une mesure et la masse que l’on peut apparier"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-148/README.md"
---

# Famille 148 · La dimension d’une mesure et la masse que l’on peut apparier

Statut — Appui ciblé à CYC-0022 pour son certificat d’appariement par classe.  
Relevé — 2026-11-28  
Mots-clés — mesures autosimilaires, entropie de Shannon, recouvrements exacts, paires équiprobables, biais cubique  
Concepts — asymptotique, affine, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 29)

## Questions et réponses

**Comment déterminer la dimension d’une distribution sur la droite quand plusieurs suites de contractions conduisent exactement à la même application ?** On regroupe les suites donnant la même pente signée et la même translation avant de calculer leur entropie. La dimension est le rapport entre le taux d’entropie ainsi obtenu et le taux moyen de contraction logarithmique, plafonné à un.

**Pourquoi regrouper les compositions affines qui coïncident avant de calculer leur entropie ?** Des suites de contractions différentes peuvent avoir la même pente signée et la même translation. C’est la somme de leurs probabilités qui constitue la masse de l’application résultante.

**Quel surplus subsiste après un appariement optimal par les 128 masques impairs d’une classe cubique ?** Avec a₀ et a₁ fonctions des deux signes, on forme min(a₀,a₁) paires et le surplus est la différence absolue des deux effectifs. Des surplus de signes contraires peuvent encore se compenser entre classes.

## En mots simples

Deux suites de choix peuvent aboutir exactement au même déplacement et au même changement d’échelle. Compter ces suites séparément ferait apparaître des différences que le résultat ne conserve pas. On additionne donc leurs poids avant de mesurer l’information restante. On compare ensuite cette information à la vitesse à laquelle les longueurs diminuent.

## Ce qui a débloqué

- **Familles** — probabilités, décomposition
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Mesurer l’entropie des applications distinctes après regroupement des mots et comparer les gains d’information disponibles à plusieurs échelles.
- **Sphère d’accueil** — information
- **Outil** — Le conditionnement sur les effectifs de symboles fixe la pente des blocs. — ancrage : « Sous l’hypothèse d’une dimension trop petite, conditionner sur les effectifs de symboles dans chaque bloc fixe sa pente et conserve assez d’entropie dans les translations. »
- **Hypothèse qui rend l’outil applicable** — Les choix sont indépendants, leurs poids sont strictement positifs et chaque application contracte strictement la droite avec une pente non nulle. — ancrage : « Pour toute famille indexée finie non vide de $m$ applications $x\mapsto r_i x+t_i$, avec $t_i\in\mathbb R$ et $0<|r_i|<1$, et pour tous poids $p_i>0$ de somme un, soit $G_n$ la composition de $n$ choix indépendants de loi $p$. »
- **Forme d’obstacle levé** — Il fallait mesurer l’information encore visible après fusion des suites qui donnent la même application. — ancrage : « Il faut alors additionner leurs probabilités avant de calculer l’information conservée. »
- **Ce que l’outil ne donne pas** — Le taux d’entropie est défini par une limite sans vitesse de convergence annoncée.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

M1, seul manuscrit de la famille, demande quelle dimension occupe une distribution obtenue en répétant des contractions aléatoires de la droite. Deux suites de choix peuvent produire exactement la même application affine. Il faut alors additionner leurs probabilités avant de calculer l’information conservée. L’égalité porte à la fois sur la pente **signée** et sur la translation. [M1, p. 1–2, définition de la marche et équation (1.1)]

Pour toute famille indexée finie non vide de $m$ applications $x\mapsto r_i x+t_i$, avec $t_i\in\mathbb R$ et $0<|r_i|<1$, et pour tous poids $p_i>0$ de somme un, soit $G_n$ la composition de $n$ choix indépendants de loi $p$. L’entropie de Shannon $H$ est mesurée en bits. Le taux $h=\inf_{n\ge1}H(G_n)/n$ est aussi la limite de ces quotients. Si $\chi=-\sum_i p_i\log_2|r_i|$, la mesure autosimilaire $\mu$ vérifie

$$
\dim_H\mu=\min\{1,h/\chi\}.
$$

Les rapports peuvent différer ou être négatifs, et des générateurs peuvent se répéter. En l’absence de recouvrement exact, chaque mot de longueur $n$ identifie une application distincte et $h=H(p)$. Le paramètre $n$ mesure une longueur de composition. L’énoncé autorise des coefficients réels arbitraires et ne fixe ni codage fini des coefficients ni délai de convergence. [M1, p. 2, théorème 1.1 et équation (1.1) · p. 19, corollaire 6.2 · p. 20, dernier paragraphe] [Manuscrit du 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-entropy-rate-dimension-formula-for-self-similar-measures-on-the-line-September-24-2026/main.pdf).

**L’opération réutilisable.** Sur une loi finie de la droite, le manuscrit choisit des paires de points dont la distance appartient à $[2^{-\ell},2^{1-\ell})$. Une paire de poids $w$ prélève $w/2$ à chaque extrémité. La capacité $c_\ell$ est le poids total maximal prélevé en respectant la masse disponible en chaque point. Sur deux points de masses $p$ et $1-p$, elle vaut donc $2\min(p,1-p)$ dans la bande qui les relie. Le lemme 3.2 relie l’information perdue sur une grille à la taille d’un ensemble de sommes et aux capacités cumulées sur les bandes fines. Sous l’hypothèse d’une dimension trop petite, conditionner sur les effectifs de symboles dans chaque bloc fixe sa pente et conserve assez d’entropie dans les translations. Les paires produiraient alors des gains dont la somme, sur des fenêtres disjointes, dépasserait l’entropie disponible. [M1, p. 9, définition 3.1 et lemme 3.2 · p. 13, lemme 4.1 · p. 14, proposition 4.2 · p. 18–19, lemme 5.2 et équation (5.11)]

## Ce que le laboratoire a établi

CYC-0022 tire uniformément une **fonction distincte** parmi celles calculables sur $n$ entrées avec au plus $M$ portes binaires. Il observe son coefficient cubique $t$ de $x_1x_2x_3$. Dans chaque classe de signature $R(x,z)=F(x,z)\oplus F(x,0)$, où $x$ regroupe les trois premières entrées, les 128 masques de poids impair permettent de relier toute fonction de bit 0 à toute fonction de bit 1. Si leurs effectifs sont $a_0(R)$ et $a_1(R)$, il reste au minimum $|a_0(R)-a_1(R)|$ fonctions seules dans cette classe. [Bilan de CYC-0022](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0022.md) · [Résultat C-220](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-220).

## Transfert et contrôle sur le certificat

Numérotons les classes par des entiers distincts $j(R)$. Codons la classe et le bit par le point $4j(R)+t$, de masse $a_t(R)/A$, où $A$ est le nombre total de fonctions. Dans la bande $[1,2)$, les seuls points reliés sont les deux bits d’une même classe. La définition 3.1 donne donc exactement

$$
c_0=\frac{2}{A}\sum_R\min(a_0(R),a_1(R))
=1-\frac{1}{A}\sum_R|a_0(R)-a_1(R)|.
$$

Le poids optimal se réalise par un appariement entier grâce aux 128 masques disponibles. Cette identité retrouve C-220. Elle donne une borne sur le déséquilibre global, puisque des restes de signes opposés dans des classes distinctes peuvent encore se compenser.

À $n=M=4$, le certificat archivé réalise déjà 5 264 paires avec 64 masques. J’ai recompté les paires, vérifié l’absence de sommet réutilisé dans chaque classe et contrôlé que chaque différence est un masque autorisé de parité impaire. Les deux effectifs globaux sont 8 360 et 5 264. Chaque paire utilise un membre du petit effectif, donc le certificat atteint l’optimum. Il couvre $10\,528/13\,624=1316/1703$ de la boule. Il reste 3 096 fonctions de même signe. Pour l’unique bit observé à cette taille, le critère de collision normalisé de CYC-0017 vaut ainsi $(1-c_0)^2=149769/2900209<1/16$, conformément au contrôle archivé. [Certificat des paires](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-couplages.json) · [Contrôle des deux effectifs](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017-audit.md).

**Verdict.** La capacité de M1 explique exactement la couverture du certificat fini de CYC-0022. Pour $n=52$ et $M=104$, une couverture de 95 % suffirait au critère de biais du cycle. Le lemme 3.2 porte sur une **somme** de capacités et ne garantit pas cette masse dans la bande précise qui inverse le bit à classe fixée. Le calcul à quatre entrées est hors calendrier. L’obligation à des longueurs arbitrairement grandes et la question P/NP restent ouvertes. [Cible de biais de CYC-0022](../../../laboratoire/01_PROBLEM/cycle-0022/spec.md).

**Portée de la vérification.** J’ai lu le texte paginé de M1, comparé les pages PDF 2, 9, 13 et 18 à leurs rendus à 200 dpi et repris les quantificateurs, le sens des bornes et les fractions du test. L’index officiel répertorie la déclaration Lean `OAI.EntropyRateDimension.entropy_rate_dimension` dans `OAI/MeasureTheory/SelfSimilar/Main.lean`. Le contrôle local a porté sur l’index et le certificat fini. La compilation Lean et un audit indépendant de la preuve restent hors de ce relevé. [Index officiel figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml).

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui citent ces travaux. [M1, p. 21–22](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-entropy-rate-dimension-formula-for-self-similar-measures-on-the-line-September-24-2026/main.pdf#page=21).

M1 identifie l’exacte dimensionnalité comme le seul théorème de dimension importé dans sa preuve. Les autres emprunts portent sur la mesure invariante, les blocs, l’entropie et les recouvrements.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Emmanuel Breuillard et Péter P. Varjú, *On the dimension of Bernoulli convolutions* | 2019 | M1 [4], p. 6. Le lemme 13 est l’antécédent de la non-saturation, que M1 étend aux contractions inégales des deux signes. | à verser |
| De-Jun Feng et Huyi Hu, *Dimension theory of iterated function systems* | 2009 | M1 [7], p. 2–3. Le théorème 2.8 fournit l’exacte dimensionnalité sans hypothèse de séparation, seul théorème externe de dimension requis pour la preuve. | à verser |
| Daniel Galicer, Santiago Saglietti, Pablo Shmerkin et Alexia Yavicoli, *$L^q$ dimensions and projections of random measures* | 2016 | M1 [8], p. 4 et 12. Conditionner sur les effectifs de lettres de chaque bloc fixe la pente et laisse aléatoire la translation. | à verser |
| Michael Hochman, *On self-similar sets with overlaps and inverse theorems for entropy* | 2014 | M1 [10], p. 19. L’observation de la note de bas de page 3 est reprise au lemme 6.1 pour ramener une coïncidence de mots de longueurs différentes à des mots de même longueur. | à verser |
| John E. Hutchinson, *Fractals and self-similarity* | 1981 | M1 [11], p. 3. Le théorème 4.4(1) donne la mesure invariante dont le manuscrit calcule la dimension. | à verser |
| Antti Käenmäki et Tuomas Orponen, *Absolute continuity in families of parametrised non-homogeneous self-similar measures* | 2023 | M1 [12], p. 4 et 12. La décomposition conditionnelle par blocs accepte explicitement les applications indexées répétées. | à verser |
| Santiago Saglietti, Pablo Shmerkin et Boris Solomyak, *Absolute continuity of non-homogeneous self-similar measures* | 2018 | M1 [17], p. 4 et 12. Le lemme 6.2 développe la désintégration par types de blocs employée pour fixer leurs contractions. | à verser |
| Péter P. Varjú, *Absolute continuity of Bernoulli convolutions for algebraic parameters* | 2019 | M1 [20], p. 3 et 8. Le calcul d’entropie et les paires équiprobables donnent le modèle de la minoration du gain à deux points et de la capacité par échelle. | à verser |
| Zhiren Wang, *Quantitative density under higher rank abelian algebraic toral actions* | 2011 | M1 [23], p. 3. La moyenne sur les translations d’une grille sert à mesurer l’information entre échelles. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-148/README.md`](../../../fiches/openai-math-148/README.md)
