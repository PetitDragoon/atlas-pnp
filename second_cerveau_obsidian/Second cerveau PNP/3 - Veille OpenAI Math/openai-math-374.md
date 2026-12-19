---
aliases:
  - "Famille 374 · Jusqu’où change la carte de transport quand sa cible bouge ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-374/README.md"
---

# Famille 374 · Jusqu’où change la carte de transport quand sa cible bouge ?

Statut — Appui local à C-220 du cycle 22 par un argument d’échange. Le biais cubique de C-208 reste ouvert.  
Relevé — 2026-11-28  
Mots-clés — transport optimal quadratique, carte de Brenier, stabilité höldérienne, couplage discret, appariement par signature  
Concepts — borne, uniforme, comptage, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 51)

## Questions et réponses

**Quand la répartition à l’arrivée change peu, de combien peuvent bouger les destinations attribuées aux points d’un même solide ?** Pour une masse de départ uniforme sur un convexe et des cibles dans un compact fixé, la variation quadratique moyenne des destinations, mesurée après prise de la racine, est bornée par une constante fois la racine cubique de la distance entre les cibles. Trois points d’arrivée suffisent pour montrer qu’on ne peut pas augmenter l’exposant.

**Comment la variation de la cible contrôle-t-elle la carte de Brenier issue d’une mesure uniforme sur un convexe ?** Pour le convexe source et le compact cible fixés, la distance L² des cartes est majorée par une constante fois la distance de Wasserstein W₂ des cibles à la puissance 1/3.

**Combien de paires disjointes de signes contraires peut-on construire dans une classe de signature ?** Si les deux signes comptent a₀ et a₁ fonctions, le graphe biparti complet permet de former min(a₀,a₁) paires. Chaque membre du groupe minoritaire y apparaît exactement une fois.

## En mots simples

Chaque point d’un solide uniforme livre sa part de matière à une destination en minimisant le coût total du transport. Un petit déplacement de la cible peut changer la destination de tout un ensemble de points de départ. La preuve contrôle d’abord deux fonctions dont les pentes donnent ces destinations, puis elle compare les pentes le long de droites. Même avec seulement trois points de livraison, la variation des destinations peut atteindre l’ordre de la racine cubique du déplacement de la cible.

## Ce qui a débloqué

- **Familles** — optimisation, approximation
- **Sphère de départ** — optimisation
- **Transformation** — Passer de la distance entre cibles à celle des potentiels convexes, puis à celle de leurs gradients.
- **Sphère d’accueil** — analyse
- **Outil** — Déplacer les sites le long d’un couplage optimal à masses de cellules fixées. — ancrage : « Pour des cibles finies, le manuscrit déplace les atomes le long d’un couplage optimal en maintenant fixes les masses de leurs cellules. »
- **Hypothèse qui rend l’outil applicable** — Le domaine de départ est compact, convexe, d’intérieur non vide et les deux cibles sont portées par le même compact fixé. — ancrage : « Pour tout entier $d\ge 2$, tout compact convexe $K\subset\mathbb R^d$ d’intérieur non vide et tout compact non vide $Y\subset\mathbb R^d$, il existe une constante finie $C(K,Y)$ valable pour **toutes** les probabilités boréliennes $\mu,\nu$ portées par $Y$. »
- **Forme d’obstacle levé** — Contrôler le changement des destinations sans imposer de séparation ou de masse minimale aux points d’arrivée. — ancrage : « Même si l’une est décrite par une liste de $N$ atomes, la constante ne dépend ni de $N$, ni de leur séparation, ni de leur masse minimale. »
- **Ce que l’outil ne donne pas** — La borne ne fournit pas les effectifs de signes nécessaires au calcul du biais dans le transfert.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

Imaginons une masse de matière répartie uniformément sur un solide. Pour la livrer selon une répartition cible donnée, la carte de Brenier attribue à chaque point une destination et minimise la moyenne des distances au carré. Si l’on modifie la cible, de combien changent ces destinations ? M1, l’unique manuscrit de la famille, donne une borne uniforme et construit un exemple qui en fixe l’exposant. [M1, p. 1–2, introduction et théorème 1.1] [Manuscrit du 25 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-One-Third-Stability-of-Brenier-Maps-September-25-2026/article.pdf)

Pour tout entier $d\ge 2$, tout compact convexe $K\subset\mathbb R^d$ d’intérieur non vide et tout compact non vide $Y\subset\mathbb R^d$, il existe une constante finie $C(K,Y)$ valable pour **toutes** les probabilités boréliennes $\mu,\nu$ portées par $Y$. Si $\rho$ est le volume uniforme normalisé sur $K$ et $T_\mu,T_\nu$ les deux cartes optimales, alors

$$
\|T_\mu-T_\nu\|_{L^2(\rho)}\le C(K,Y)\,W_2(\mu,\nu)^{1/3}.
$$

À gauche, on compare les deux destinations d’un même point de départ. À droite, $W_2$ est la racine du moindre coût quadratique moyen parmi tous les couplages des deux cibles. Même si l’une est décrite par une liste de $N$ atomes, la constante ne dépend ni de $N$, ni de leur séparation, ni de leur masse minimale. L’énoncé admet aussi des cibles sans description finie et ne fixe aucun temps de calcul. [M1, p. 1–2, théorème 1.1]

**Pourquoi un tiers ?** Pour des cibles finies, le manuscrit déplace les atomes le long d’un couplage optimal en maintenant fixes les masses de leurs cellules. Une estimation des moments de ces cellules permet de choisir des potentiels convexes dont la distance $L^2$ est au plus proportionnelle à $w=W_2(\mu,\nu)$. Sur chaque tranche parallèle à un axe, les dérivées de ces potentiels sont monotones. La borne obtenue sur la distance **au carré** entre leurs gradients est de la forme $A w^2/h^2+B h$, où $A,B$ dépendent de la géométrie fixée. Pour $w>0$, prendre $h=w^{2/3}$ donne l’ordre $w^{2/3}$ avant la racine carrée. Une approximation par cibles finies étend la borne à toutes les cibles. [M1, p. 9, lemme 4.1 ; p. 12, proposition 5.1 ; p. 14–16, lemme 6.1 et corollaire 6.2 ; p. 17, preuve du théorème 1.1]

**Pourquoi aucun exposant supérieur ?** Dans le cube fixe $K=Y=[-1,1]^d$, les deux cibles ont chacune exactement trois atomes. Une bande centrale de masse $a$, avec $0<a<1/2$, change d’inclinaison. Les deux atomes extérieurs gardent leurs masses et leurs positions, celui du centre se déplace de $b=a/2$. Le couplage qui effectue ce seul déplacement atteint le coût minimal $W_2^2=ab^2$. En revanche, une fraction $b/2$ du cube change de bande. Les cartes diffèrent donc de $b/2+ab^2$ en norme $L^2$ **au carré**. À $a=1/4$, on obtient respectivement $1/256$ et $17/256$. Lorsque $a$ tend vers zéro, le rapport $\|T_\mu-T_\nu\|_{L^2(\rho)}/W_2(\mu,\nu)^\alpha$ diverge pour tout $\alpha>1/3$, dans chaque dimension fixée $d\ge 2$. [M1, p. 4, proposition 2.2 ; p. 5, figure 1 et équations (2.3), (2.5) ; p. 6, fin de la preuve]

## Ce que retrouve l’argument d’échange dans le cycle 22

**Fait du laboratoire.** Le cycle 22 regroupe les fonctions booléennes par signature $R$. Dans une classe, soient $a_0,a_1$ les nombres de fonctions dont le coefficient cubique testé vaut respectivement zéro et un. Avec les 128 masques impairs sur les trois variables distinguées, toute fonction de signe zéro peut être associée à toute fonction de signe un de la même classe. C-220 donne le nombre minimal de fonctions qui resteront seules si chaque paire doit inverser le bit. [Bilan du cycle 22, « Deux sommes sur les classes »](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0022.md) · [Contrôle de C-220](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0022-audit.md)

**Inférence de transfert.** À la page 12, la preuve de (5.3) échange les destinations de deux masses égales dès que cela réduit le coût. Appliquons cet échange aux deux listes de bits d’une classe non vide. La première contient les signes des $s=a_0+a_1$ fonctions. La seconde contient leurs signes **complémentés**. Associer deux bits identiques dans ces listes revient donc à associer deux fonctions de signes opposés. Avec le coût quadratique sur $\{0,1\}$, envoyer une unité de $0$ vers $1$ et une autre de $1$ vers $0$ coûte deux. L’échange des destinations ramène ce coût à zéro. À l’optimum, seul l’excédent dans un sens traverse, soit exactement $|a_0-a_1|$ unités. En divisant par $s$, on obtient le carré de la distance $W_2$ entre la loi du bit et celle de son complément. [M1, p. 12, preuve de la proposition 5.1, équation (5.3)]

Pour revenir aux **paires disjointes** de fonctions, il suffit d’apparier chaque membre du signe minoritaire à un membre distinct de l’autre signe. C’est possible grâce au graphe biparti complet du cycle. On réalise ainsi $\min(a_0,a_1)$ paires et il reste $|a_0-a_1|$ fonctions seules. En sommant par signature, on retrouve exactement $L=\sum_R|a_0(R)-a_1(R)|$. Si seuls certains masques sont permis, l’échange sur les bits peut exiger une arête absente entre fonctions. Et même avec les 128 masques, $L$ requiert les effectifs de chaque signe. La question ouverte de C-208 porte sur la somme **signée** de ces déséquilibres dans la boule entière aux longueurs du calendrier. [Bilan et critère de C-208](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0022.md)

**Contrôles.** Dans les certificats à quatre entrées et quatre portes, j’ai recompté les 5 264 paires dans les 232 classes pour le jeu de 64 masques, vérifié leur disjonction par classe et l’appartenance de chaque différence à la liste des masques impairs. Sur les 13 624 fonctions du bilan, il en reste $13\,624-2\times5\,264=3\,096$. J’ai aussi vérifié la formule du coût minimal sur les 152 choix de marges binaires de taille 1 à 16. La lecture a porté sur le texte paginé du manuscrit, avec confrontation au PDF pour l’énoncé, l’exemple et l’échange aux pages 2, 4, 5 et 12. L’index de formalisation fourni ne contient pas d’entrée au titre de M1. Cette contre-lecture a été faite par le rédacteur, sans compilation Lean ni audit indépendant de la famille. [Certificats d’appariement du cycle 22](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-couplages.json)

**Verdict.** L’échange de deux destinations redonne la formule exacte de C-220 lorsque les signes peuvent être appariés librement dans chaque classe. Le théorème de stabilité au tiers ne fournit ni les effectifs nécessaires à C-208 ni une borne sur le biais cubique de la boule entière.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les renvois du théorème 1.1, de la proposition 3.1, du lemme 4.1 et du § 6. La preuve du lemme 4.1 distingue sa construction directe et une autre justification de la même borne. [Manuscrit et références](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-One-Third-Stability-of-Brenier-Maps-September-25-2026/article.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Yann Brenier, *Polar factorization and monotone rearrangement of vector-valued functions* | 1991 | M1 [2] · Identification de la carte optimale au gradient d’un potentiel convexe. Le manuscrit redonne l’existence et l’unicité dans son cadre. | à verser |
| Jun Kitagawa, Quentin Mérigot et Boris Thibert, *Convergence of a Newton algorithm for semi-discrete optimal transport* | 2019 | M1 [11] · Le th. 1.3 et le § 5.3 donnent la différentielle des masses par les faces des cellules, point de départ de la prop. 3.1. | à verser |
| Herbert Knothe, *Contributions to the theory of convex bodies* | 1957 | M1 [12] · Le réarrangement triangulaire construit le couplage des lois uniformes qui contrôle la densité de leur milieu au lem. 4.1. | à verser |
| Guillaume Carlier, Alfred Galichon et Filippo Santambrogio, *From Knothe’s transport to Brenier’s map and a continuation method for optimal transport* | 2010 | M1 [4] · Le lem. 4.1 reprend la construction par quantiles conditionnels successifs du transport triangulaire. | à verser |
| Robert J. McCann, *A convexity principle for interacting gases* | 1997 | M1 [15] · Le th. 2.3 donne une autre justification de la borne de densité au milieu employée au lem. 4.1. | à verser |
| Alex Delalande et Quentin Mérigot, *Quantitative stability of optimal transport maps under variations of the target measure* | 2023 | M1 [7] · La prop. 4.1 fournit l’interpolation entre potentiels et gradients que le § 6 établit par tranches. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-374/README.md`](../../../fiches/openai-math-374/README.md)
