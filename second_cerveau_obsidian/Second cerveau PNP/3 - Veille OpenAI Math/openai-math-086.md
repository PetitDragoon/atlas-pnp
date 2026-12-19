---
aliases:
  - "Famille 086 · Une borne pour la transformée de Hilbert trilinéaire"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-086/README.md"
---

# Famille 086 · Une borne pour la transformée de Hilbert trilinéaire

Statut — Appui local à CYC-0011 pour l’invariance de la parité d’un cube sous un masque quadratique.

Relevé — 2026-11-28

Mots-clés — transformée de Hilbert trilinéaire, différence d’ordre trois, cube de Gowers, masque quadratique

Concepts — borne, uniforme, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 23)

## Questions et réponses

**Comment additionner toutes les échelles d’une intégrale singulière quand les mêmes oscillations persistent à plusieurs échelles ?** Pour les trois pentes fixées à un, deux et trois, le manuscrit localise les phases quadratiques et contrôle les produits de projections. Il obtient une borne intégrale du résultat par le produit des trois normes de puissance trois, indépendamment du nombre d’échelles.

**Pourquoi la parité des huit sommets d’un cube résiste-t-elle à un masque quadratique ?** La parité est une différence d’ordre trois de la table. Appliquer trois différences à un polynôme de degré au plus deux l’annule, ce qui préserve la parité lors de l’ajout du masque.

**Que se passe-t-il si l’on fixe les trois directions du cube dans la comparaison de normes de la preuve analytique ?** Avec les indicatrices des singletons de ses huit sommets, la moyenne du produit vaut 1/8 alors que le produit des huit normes L² vaut 1/4096. La moyenne sur les déplacements est donc essentielle à cette comparaison.

## En mots simples

On multiplie trois valeurs lues sur une droite à des distances qui sont des multiples d’un même pas. En intégrant sur les deux sens, on espère que des contributions de signe contraire se compensent. Certaines oscillations s’accordent pourtant pour de nombreux pas et à plusieurs échelles. La preuve repère les endroits où cet accord persiste et estime à part ceux où les progressions sont rares. On peut ainsi additionner les échelles sans payer un coût à chaque niveau.

## Ce qui a débloqué

- **Familles** — décomposition, combinatoire
- **Sphère de départ** — analyse
- **Transformation** — Isoler la structure quadratique des phases, puis contrôler la fréquence des progressions restantes pour sommer les échelles.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Localisation des phases quadratiques, contrôle des produits de projections et estimation des progressions rares. — ancrage : « Le manuscrit localise ces phases, contrôle les produits de projections et borne la contribution des progressions aux échelles où elles sont rares. »
- **Hypothèse qui rend l’outil applicable** — Les trois décalages sont des multiples d’un même pas dans les rapports un, deux et trois. — ancrage : « Depuis un point $x$, on les lit aux positions $x-t,x-2t,x-3t$. »
- **Forme d’obstacle levé** — La sommation doit rester bornée même si le nombre d’échelles intermédiaires augmente sans limite. — ancrage : « Le nombre $N$ de profondeurs considérées dans l’estimation intermédiaire peut être arbitrairement grand. La borne finale en est indépendante. »
- **Ce que l’outil ne donne pas** — L’estimation intermédiaire sur le cube exige de moyenner les trois déplacements. Le test discret les fixe.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

M1, seul manuscrit de la famille, étudie trois fonctions sur la droite. Depuis un point $x$, on les lit aux positions $x-t,x-2t,x-3t$. On multiplie les trois valeurs et on les intègre avec le poids signé $1/t$. La valeur principale (v. p.) consiste à exclure $(-\varepsilon,\varepsilon)$ puis à faire tendre $\varepsilon$ vers zéro. La question est de contrôler l’intégrale de la valeur absolue du résultat malgré la singularité en zéro.

Pour les pentes **fixées** à $1,2,3$, il existe une constante finie $C$, valable pour tous les triplets de fonctions de Schwartz $f_j:\mathbb R\to\mathbb C$, telle que

$$
T(f_1,f_2,f_3)(x)=\mathrm{v.p.}\int_{\mathbb R}\prod_{j=1}^3 f_j(x-jt)\,\frac{dt}{t},
\qquad
\|T(f_1,f_2,f_3)\|_{L^1(\mathbb R)}
\le C\prod_{j=1}^3\|f_j\|_{L^3(\mathbb R)}.
$$

Le théorème en déduit un unique prolongement trilinéaire borné sur trois copies de $L^3(\mathbb R)$. La preuve doit sommer les contributions de toutes les échelles. Certaines phases quadratiques persistent parce que, pour tout polynôme réel $P$ de degré au plus deux, $-P(x)+3P(x+t)-3P(x+2t)+P(x+3t)=0$. Le manuscrit localise ces phases, contrôle les produits de projections et borne la contribution des progressions aux échelles où elles sont rares. Le nombre $N$ de profondeurs considérées dans l’estimation intermédiaire peut être arbitrairement grand. La borne finale en est indépendante. Les entrées du théorème sont des fonctions, sans longueur de codage ni budget de portes. [M1, p. 2, théorème 1.1, p. 3, p. 4, théorème 2.2, et p. 93, §10.4] [Manuscrit du 5 octobre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-L3-bound-for-the-trilinear-Hilbert-transform-October-5-2026/paper.pdf)

## Ce que le cube apporte à CYC-0011

**Dans M1.** Le §4.5 utilise la moyenne d’un produit aux huit points $x+\omega_1 h_1+\omega_2 h_2+\omega_3 h_3$, avec $\omega\in\{0,1\}^3$. Les sommets de poids impair portent une conjugaison complexe. Le point de départ et les trois déplacements sont intégrés indépendamment sur le cercle $\mathbb R/(16\mathbb Z)$, muni de sa mesure de probabilité. Le lemme 4.8 majore la valeur absolue de la forme à huit fonctions par le produit de leurs huit normes $L^2$. [M1, p. 22–23, lemme 4.8]

**Dans le laboratoire.** Le cycle ajoute un masque quadratique à une table booléenne et teste notamment des parités sur des cubes à trois directions de coordonnées fixées. À $n=49$, son test utilise, pour chaque direction candidate à être omise, 64 cubes. Si une variable est absente, les huit valeurs s’apparient suivant cette direction et leur XOR vaut zéro. Le cycle a besoin que le masque conserve ce zéro. [Preuve de CYC-0011, section du test de rang](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0011.md) · [Rapport et portée à 49 variables](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0011.md)

**Traduction.** Coder chaque bit $b$ par le signe $(-1)^b$ transforme le produit aux huit sommets en signe de leur XOR. Sur une face de dimension trois, chaque monôme d’un masque de degré au plus deux omet au moins une des trois coordonnées libres. Ses valeurs s’annulent donc deux à deux dans le XOR. Par linéarité, tout masque de ce degré a parité zéro sur la face et préserve celle de toute table. Sur les huit sommets de $\{0,1\}^3$, le calcul exhaustif donne zéro pour chacun des $2^{1+3+3}=128$ masques de degré au plus deux, et un pour chacun après ajout du monôme $x_1x_2x_3$, vrai au seul sommet $111$.

**Limite de la traduction.** Fixons sur ce même cube les trois déplacements aux vecteurs de base et choisissons comme fonction au sommet $\omega$ l’indicatrice du singleton $\{\omega\}$. Quand seul $x$ est uniforme, les huit facteurs valent simultanément 1 exactement pour $x=0$. Leur produit a donc pour moyenne $1/8$, tandis que le produit des huit normes $L^2$ vaut $(1/\sqrt 8)^8=1/4096$. C’est précisément l’hypothèse de moyenne sur les déplacements qui manque ici. **Verdict —** L’opération sur huit sommets explique une invariance déjà démontrée par CYC-0011. La fréquence des profils cubiques parmi les fonctions de petit circuit demeure ouverte.

## Contrôles et portée

Lecture ciblée du texte paginé, notamment de l’introduction, des énoncés des lemmes 3.4, 4.8, 7.2 et 9.1 et de la conclusion. Les pages PDF 2, 3, 22 et 23 ont été relues sur image à 200 ppp pour vérifier les pentes, les exposants, les conjugaisons et le sens des inégalités. L’énumération des masques et le calcul sur les singletons ont été exécutés localement. La contre-lecture est celle du rédacteur. La preuve analytique complète de 93 pages n’a pas fait l’objet d’un audit indépendant dans cette fiche. Aucun enregistrement correspondant au titre n’a été retrouvé dans l’index Lean fourni et aucune compilation Lean n’a été effectuée.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages de preuve qui y renvoient. [M1, p. 93](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-L3-bound-for-the-trilinear-Hilbert-transform-October-5-2026/paper.pdf#page=93).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| James Leng, Ashwin Sah et Mehtaab Sawhney, *[Quasipolynomial bounds on the inverse theorem for the Gowers Uˢ⁺¹[N]-norm](<https://arxiv.org/abs/2402.17994>)* | 2024 | [P. 22](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-L3-bound-for-the-trilinear-Hilbert-transform-October-5-2026/paper.pdf#page=22) : théorème inverse au degré deux qui extrait une composante quadratique avec contrôle quantitatif. | à verser |
| W. T. Gowers et Julia Wolf, *[Linear forms and quadratic uniformity for functions on ℤ_N](<https://arxiv.org/abs/1002.2210>)* | 2010 | [P. 26](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-L3-bound-for-the-trilinear-Hilbert-transform-October-5-2026/paper.pdf#page=26) : partage en trois parties, structurée, uniforme et petite en moyenne, adapté à un intervalle. | à verser |
| Vladimir A. Mikhailets et Aleksandr A. Murach, *[General forms of the Menshov–Rademacher, Orlicz, and Tandori theorems on orthogonal series](<https://arxiv.org/abs/1110.4253>)* | 2011 | [P. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-L3-bound-for-the-trilinear-Hilbert-transform-October-5-2026/paper.pdf#page=8) : décomposition binaire des sommes partielles pour contrôler les produits de projections emboîtées. | à verser |
| Martin Henk, *[Successive minima and lattice points](<https://arxiv.org/abs/math/0204158>)* | 2002 | [P. 17](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-L3-bound-for-the-trilinear-Hilbert-transform-October-5-2026/paper.pdf#page=17) : second théorème sur les minima successifs pour comparer les échelles d’un réseau et de son dual. | à verser |
| David V. Cruz-Uribe, José María Martell et Carlos Pérez, *Weights, extrapolation and the theory of Rubio de Francia* | 2011 | [P. 52](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-L3-bound-for-the-trilinear-Hilbert-transform-October-5-2026/paper.pdf#page=52) : extrapolation d’estimations à poids à d’autres exposants. | à verser |
| Giorgis Petridis, *New proofs of Plünnecke-type estimates for product sets in groups* | 2012 | [P. 85](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-L3-bound-for-the-trilinear-Hilbert-transform-October-5-2026/paper.pdf#page=85) : itération des estimations de croissance d’ensembles de sommes dans le comptage des progressions. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-086/README.md`](../../../fiches/openai-math-086/README.md)
