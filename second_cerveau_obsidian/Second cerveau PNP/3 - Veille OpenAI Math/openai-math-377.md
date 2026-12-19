---
aliases:
  - "Famille 377 · Contrôler les variations de pente d’une fonction infiniment harmonique"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-377/README.md"
---

# Famille 377 · Contrôler les variations de pente d’une fonction infiniment harmonique

Statut — Appui local au contrôle de l’écart de Jensen dans CYC-0050  
Relevé — 2026-11-28  
Mots-clés — Laplacien infini, gradient höldérien, enveloppe barycentrique, variance, restrictions de circuits  
Concepts — borne, uniforme, restriction, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 51)

## Questions et réponses

**Comment borner la variation de la pente entre deux points proches quand l’équation ne contrôle la courbure que dans la direction de la pente ?** Pour une solution bornée dans une boule, l’estimation vaut dans la boule de rayon moitié en dimension au moins trois. L’oscillation de la fonction fixe la taille de la borne et la dimension fixe un exposant positif.

**Quel contrôle du gradient obtient-on pour une fonction bornée infiniment harmonique sur la boule unité ?** En dimension d ≥ 3, le gradient est höldérien sur la demi-boule pour un exposant positif dépendant seulement de d. L’estimation dépend de l’oscillation de la fonction et l’exemple d’Aronsson impose un exposant au plus égal à 1/3.

**Quand la borne par la variance de l’écart de Jensen est-elle atteinte sur le test à six bits ?** Les deux restrictions ont des biais +1 et −1 avec le même poids. Leur moyenne vaut zéro, la variance vaut un et l’écart vaut 1/2, exactement la moitié de la racine de la variance.

## En mots simples

Une équation contrôle la courbure dans la direction de la pente et laisse les autres directions difficiles à lire. On approche la fonction par des plans dans des régions de plus en plus petites. Si les erreurs diminuaient trop lentement, un changement d’échelle ferait apparaître une forme limite différente d’un plan. Les approximations autour de tous les points forcent au contraire cette limite à être plane, ce qui borne la variation de la pente à l’intérieur.

## Ce qui a débloqué

- **Familles** — compacité et limite, contradiction
- **Sphère de départ** — équations et dynamique
- **Transformation** — Transformer une suite d’approximations affines trop mauvaises en une solution limite que sa rigidité oblige à être affine.
- **Sphère d’accueil** — analyse
- **Outil** — Appliquer la rigidité de l’équation limite aux approximations dans les boîtes inclinées. — ancrage : « Le théorème de Liouville rend cette limite affine en utilisant son équation et des approximations disponibles **en tout centre et à tout rayon** dans des boîtes inclinées. »
- **Hypothèse qui rend l’outil applicable** — Les approximations de la limite doivent être disponibles autour de tout centre et à tout rayon. — ancrage : « Le théorème de Liouville rend cette limite affine en utilisant son équation et des approximations disponibles **en tout centre et à tout rayon** dans des boîtes inclinées. »
- **Forme d’obstacle levé** — Exclure qu’une erreur d’approximation affine décroisse plus lentement que toute puissance. — ancrage : « Si les erreurs d’approximation affine échappaient à toute décroissance en puissance, un changement d’échelle produirait une solution limite non affine. »
- **Ce que l’outil ne donne pas** — La preuve donne l’existence d’un exposant positif et l’exemple en borne la valeur par un tiers.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

L’équation de Laplace infinie ne contrôle directement la courbure d’une fonction que dans la direction de son gradient. Jusqu’à quel point la pente peut-elle varier entre deux points proches ? M1, l’unique manuscrit de la famille, donne une borne valable à l’intérieur d’une boule. L’entrée mathématique est une fonction sur un ouvert de dimension $d$, sans encodage fini imposé.

Pour tout entier $d\ge3$, il existe un exposant $0<\alpha_d\le1/3$ et une constante finie $C_d$, communs à toutes les fonctions continues bornées $u$ sur la boule unité $B_1\subset\mathbb R^d$ qui résolvent $\langle D^2u\,\nabla u,\nabla u\rangle=0$ au sens de viscosité. Pour chacune, $u\in C^{1,\alpha_d}(B_{1/2})$ et

$$
\|\nabla u\|_{L^\infty(B_{1/2})}+
\sup_{\substack{x,y\in B_{1/2}\\x\ne y}}
\frac{|\nabla u(x)-\nabla u(y)|}{|x-y|^{\alpha_d}}
\ \le\ C_d\bigl(\sup_{B_1}u-\inf_{B_1}u\bigr).
$$

La preuve par compacité laisse ouverte la valeur de $\alpha_d$. L’exemple d’Aronsson $u(x)=|x_1|^{4/3}-|x_2|^{4/3}$ donne une variation du gradient égale à $\tfrac43|h|^{1/3}$ entre $0$ et $he_1$. Pour un exposant supérieur à $1/3$, le quotient diverge lorsque $h$ tend vers zéro. L’estimation porte sur l’intérieur. [M1, p. 2, théorème 1.1 et corollaire 1.2, et p. 3, exemple d’Aronsson](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Interior-C1alpha-Estimates-for-Infinity-Harmonic-Functions-October-4-2026/interior-c1-infinity-harmonic.pdf#page=2)

Si les erreurs d’approximation affine échappaient à toute décroissance en puissance, un changement d’échelle produirait une solution limite non affine. Le théorème de Liouville rend cette limite affine en utilisant son équation et des approximations disponibles **en tout centre et à tout rayon** dans des boîtes inclinées. Un ingrédient de la preuve se lit séparément. À temps fixé, pour une loi finie de moyenne $x$ et d’écart-type $r$, considérons le défaut $D=\mathbb E f(Y)-f(x)$. Si $D\le\kappa r$ pour toutes les configurations, alors, pour tout $s>0$, $D-r^2/(2s)\le\kappa^2s/2$, en complétant le carré. C’est cette étape algébrique qui sert au rapprochement. [M1, p. 9, théorème 3.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Interior-C1alpha-Estimates-for-Infinity-Harmonic-Functions-October-4-2026/interior-c1-infinity-harmonic.pdf#page=9) · [M1, p. 23–24, formules (5.1) à (5.3)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Interior-C1alpha-Estimates-for-Infinity-Harmonic-Functions-October-4-2026/interior-c1-infinity-harmonic.pdf#page=23)

## L’erreur de majoration dans le cycle 50

**Fait du laboratoire.** On fixe un triple $I$ d’entrées d’une fonction booléenne $F$. Son biais $q_I(F)$ est la moyenne du signe $(-1)^{\Delta_I F}$, où $\Delta_I F$ est la parité des huit sorties sur une face du triple. On garde un ensemble de coordonnées contenant $I$ et l’on fixe uniformément les coordonnées extérieures. Les restrictions $g$ ainsi obtenues vérifient $\mathbb E q_I(g)=q_I(F)$. Le cycle majore la partie négative de ce biais par la moyenne des parties négatives des restrictions. [Démonstration de CYC-0050, §1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0050.md)

**Transfert.** Prenons pour $Y$ le biais des restrictions et pour $f(y)$ sa partie négative $\max(0,-y)$. En posant $\mu=\mathbb EY$, l’erreur exacte de la majoration du cycle est

$$
D=\frac{\mathbb E|Y|-|\mu|}{2},
\qquad 0\le D\le \tfrac12\mathbb E|Y-\mu|\le\tfrac12\sqrt{\operatorname{Var}(Y)}.
$$

La première inégalité supérieure vient de l’inégalité triangulaire, la seconde de Cauchy–Schwarz. L’hypothèse de (5.2) est donc vérifiée avec $\kappa=1/2$. La formule (5.3) donne, pour tout $s>0$, $D-\operatorname{Var}(Y)/(2s)\le s/8$. On peut ainsi borner l’erreur de l’étape de Jensen pour un ensemble de restrictions dont on connaît la dispersion.

**Test calculé.** Pour $F=x_1x_2x_3x_6\oplus x_4\oplus x_5$ et $I=\{1,2,3\}$, la parité sur chaque face vaut $x_6$. L’énumération des 64 sorties donne les biais $+1$ et $-1$ pour les deux valeurs de $x_6$. Ainsi $\mu=0$, $\operatorname{Var}(Y)=1$ et $D=1/2$. La première borne est atteinte, la borne pénalisée aussi pour $s=2$, puisque $1/2-1/4=2/8$. Cette table vérifie l’étape algébrique à six variables. Le calcul demandé à $n=M=49$ dépend du poids des signes et des fonctions de coût exact dans l’ensemble retenu. [Bilan de CYC-0050](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0050.md)

**Verdict.** La pénalisation par la variance permet de contrôler la perte due à une moyenne de restrictions dans CYC-0050. Pour resserrer l’intervalle collectif, il manquerait une estimation de la compensation effectivement présente dans la couche de circuits considérée. Le théorème de régularité ne fournit aucune telle estimation.

**Contrôles effectués.** Lecture ciblée du manuscrit de 46 pages, comparaison des images des pages 2, 3, 9, 23 et 24 au texte paginé, puis relecture des quantificateurs et du sens des inégalités. L’index de formalisation fourni ne répertorie pas M1 et aucune preuve Lean n’a été compilée ici. L’énumération du test et la contre-lecture sont le travail d’un lecteur unique, sans audit indépendant de la démonstration.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les renvois des §§ 1.2, 2, 3 et 4 aux estimations de pente, à la stabilité des solutions et à l’exemple limitant l’exposant. [Manuscrit et références](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Interior-C1alpha-Estimates-for-Infinity-Harmonic-Functions-October-4-2026/interior-c1-infinity-harmonic.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| M. G. Crandall, L. C. Evans et R. F. Gariepy, *Optimal Lipschitz extensions and the infinity Laplacian* | 2001 | M1 [7] · La comparaison avec les cônes donne les estimations de pente et la régularité locale nécessaires aux agrandissements (§ 2). | à verser |
| M. G. Crandall et L. C. Evans, *A remark on infinity harmonic functions* | 2001 | M1 [6] · La prop. 2.3 reprend l’argument des pentes de cônes, p. 124–127, pour obtenir des limites affines à centre fixé. | à verser |
| M. G. Crandall, H. Ishii et P.-L. Lions, *User’s guide to viscosity solutions of second order partial differential equations* | 1992 | M1 [8] · Le th. 3.2 sur les jets des sommes sert à l’estimation à trois points. Le § 6 assure la stabilité de l’équation lors du passage à la limite. | à verser |
| L. C. Evans et O. Savin, *C¹,α regularity for infinity harmonic functions in two dimensions* | 2008 | M1 [9] · Les §§ 2.3–2.4 fournissent l’échelle anisotrope et l’équation limite. Le § 3 fournit l’antécédent des comparaisons par tranches et de la monotonie des pentes. | à verser |
| G. Aronsson, *On certain singular solutions of the partial differential equation uₓ²uₓₓ + 2uₓuᵧuₓᵧ + uᵧ²uᵧᵧ = 0* | 1984 | M1 [4] · L’exemple singulier rappelé au § 1.2 exclut tout exposant supérieur à un tiers. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-377/README.md`](../../../fiches/openai-math-377/README.md)
