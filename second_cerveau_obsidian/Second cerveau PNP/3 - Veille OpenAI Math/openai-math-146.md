---
aliases:
  - "Famille 146 · Entropie positive de la carte standard aux grandes amplitudes"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-146/README.md"
---

# Famille 146 · Entropie positive de la carte standard aux grandes amplitudes

Statut — Prépublication étudiée. Appui méthodologique local au recollement de CYC-0037.  
Relevé — 2026-11-28  
Mots-clés — carte standard, entropie métrique, exposant de Lyapunov, matrice de transfert, comptage des prolongements  
Concepts — borne, transfert, comptage, restriction
Repasse — 2026-12-02, GPT (repasse complète, lot 29)

## Questions et réponses

**Comment montrer que des trajectoires voisines se séparent à un rythme exponentiel sur une région d’aire positive, même si deux phases d’expansion peuvent se compenser ?** Le manuscrit borne la probabilité d’une perte presque totale de croissance au raccord de deux segments. En comparant des durées successivement doublées, il obtient un exposant positif sur un ensemble d’aire positive pour chaque amplitude assez grande.

**Que garantit le résultat annoncé sur la carte standard pour toute amplitude positive suffisamment grande ?** Pour la mesure d’aire, la carte présente une entropie métrique positive dans le régime indiqué. La distribution uniforme reste invariante, ce qui est compatible avec la séparation de trajectoires voisines.

**Quelles multiplicités conserver pour raccorder exactement deux blocs du cercle de lampes ?** Il faut conserver les nombres de prolongements pour les états d’extrémité. Pour chaque état commun compatible, les multiplicités se multiplient, puis on somme sur ces états.

## En mots simples

Deux portions de trajectoire peuvent chacune amplifier un petit écart. Au raccord, la seconde peut presque effacer le gain de la première. On estime à quelle fréquence une perte de cette ampleur peut se produire. En comparant des portions de plus en plus longues, on montre qu’une partie des points de départ garde une croissance exponentielle.

## Ce qui a débloqué

- **Familles** — probabilités, contradiction
- **Sphère de départ** — équations et dynamique
- **Transformation** — Suivre la croissance des perturbations sur des segments et estimer la fréquence des pertes lors de leur composition.
- **Sphère d’accueil** — probabilités
- **Outil** — Une borne de probabilité contrôle les annulations au raccord de deux segments de même longueur. — ancrage : « Le théorème 3.1 borne exponentiellement en leur longueur commune la probabilité d’une telle annulation presque totale à croissance presque maximale. »
- **Hypothèse qui rend l’outil applicable** — La conclusion vaut pour chaque amplitude positive assez grande de la carte qui conserve l’aire. — ancrage : « M1, seul manuscrit de la famille, répond par l’affirmative pour toute amplitude positive assez grande. »
- **Forme d’obstacle levé** — Il fallait contrôler la perte de croissance lorsqu’on compose deux portions déjà en forte expansion. — ancrage : « Deux portions peuvent chacune l’amplifier fortement, puis presque annuler leur croissance lorsqu’on les compose. »
- **Ce que l’outil ne donne pas** — Le résultat donne la positivité pour chaque amplitude dans le régime considéré.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

On représente le tore par un carré dont les côtés opposés sont identifiés. À chaque tour, une impulsion d’amplitude $k$ change la vitesse en fonction de la position, puis le point avance à cette nouvelle vitesse. Si l’on tire le point initial uniformément dans le carré, sa position à chaque temps reste uniforme. Peut-on néanmoins observer une séparation exponentielle des trajectoires voisines sur une région d’aire positive ?

M1, seul manuscrit de la famille, répond par l’affirmative pour toute amplitude positive assez grande. Avec $m$ l’aire normalisée du tore, il existe un réel $k_0>0$ tel que **pour tout réel $k\ge k_0$**, l’entropie de Kolmogorov–Sinai $h_m(f_k)$ de la carte standard est strictement positive. Pour chaque tel $k$, le plus grand exposant de Lyapunov, qui mesure la croissance exponentielle des perturbations infinitésimales, est positif sur un ensemble d’aire positive. Cet ensemble peut dépendre de $k$. La formule de Pesin identifie l’entropie à l’intégrale de cet exposant. La conclusion couvre une demi-droite entière de paramètres, donc aussi la mesure positive demandée par la conjecture de Sinai dans la formulation citée. L’ergodicité du tore entier, une aire égale à un et un minorant positif uniforme de l’entropie demeurent hors de l’énoncé. Le paramètre est réel et le temps est un nombre d’itérations. Le théorème ne fixe ni encodage fini de l’entrée ni coût de décision. [M1, p. 2, théorème 1.1 et équation (1.1) ; p. 3, équation (1.2)] [Manuscrit au dépôt figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positive-Metric-Entropy-for-the-Standard-Map-at-Large-Parameters-September-23-2026/paper.pdf).

La preuve suit les matrices $T_{a,b}$ qui transportent une perturbation infinitésimale du temps $a$ au temps $b$. Deux portions peuvent chacune l’amplifier fortement, puis presque annuler leur croissance lorsqu’on les compose. Le théorème 3.1 borne exponentiellement en leur longueur commune la probabilité d’une telle annulation presque totale à croissance presque maximale. L’autre ingrédient compare des observations aux deux bouts d’un segment à forte expansion. Les auteurs combinent les deux estimations à des durées successivement doublées. Si l’exposant était nul presque partout le long d’une suite de paramètres tendant vers l’infini, la même perte de croissance cumulée devrait à la fois égaler une quantité positive et lui être strictement inférieure. [M1, p. 6, théorème 3.1 ; p. 39, proposition 8.1 ; p. 43, théorème 8.4.]

## L’étape commune avec le cercle de lampes

**Fait du manuscrit.** Le théorème 5.1 majore un poids conjoint par un produit de deux contrôles aux extrémités. Écrivons $n=b-a$, $M=2\pi k+4$ et $F=\{\log_M\|T_{a,b}\|\ge c_b n\}$. Pour une observation non négative $W$ à un bout et une observation $H$ à l’autre, le membre de gauche est $\mathbb E[\mathbf1_F W\mathbf1_{H>h}]$. Son majorant vaut $C(\mathbb EW+M^{-\sigma n})\mathbb P(H>h/2)$. Les constantes $0<c_b<1$, $\kappa>0$ et $\sigma>0$ sont absolues. Le nombre de déficits de croissance observés, la borne des observations, leur constante de Lipschitz et le seuil $h>0$ sont fixés. Les indices se situent à distance au plus $\kappa n$ de leur extrémité respective, et $M,n$ doivent être assez grands pour ces choix. La preuve borne la distorsion d’un changement de variables entre deux familles de courbes transverses. C’est ce contrôle du poids de raccord qui autorise la majoration. [M1, p. 20, théorème 5.1, équation (5.2) ; p. 24–26, preuve.]

**Fait du laboratoire.** CYC-0037 compte des mots binaires circulaires sans trois bits égaux consécutifs, soumis à des clauses supplémentaires de supports disjoints. Pour son bloc de six lampes portant la clause positive aux positions 1, 3 et 5, le tableau $B_{ij}$ compte les mots du bloc qui relient la paire de bits d’entrée $i$ à la paire de sortie $j$. Les deux paires prennent les valeurs $00,01,10,11$. Répéter ce bloc $t$ fois et refermer le cercle donne exactement $\operatorname{tr}(B^t)$. [Démonstration de CYC-0037, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md).

**Inférence de transfert.** On peut reprendre la question intermédiaire du manuscrit sous une forme finie. Deux morceaux de mot ont respectivement $u_i$ et $v_j$ prolongements aux états de bord $i$ et $j$. On suppose que, ces bords fixés, les contraintes des morceaux sont séparées et que seul le bloc assure leur raccord. Le poids conjoint est alors $\sum_{i,j}u_i B_{ij}v_j$. Ici on peut mesurer directement le poids de chaque raccord. Sur le bloc positif ci-dessus, son minimum est 1, son maximum 7. En multipliant ces inégalités par les comptes non négatifs et en sommant, on obtient

$$
(\textstyle\sum_i u_i)(\textstyle\sum_j v_j)
\ \le\ u^{\mathsf T}Bv\ \le\
7(\textstyle\sum_i u_i)(\textstyle\sum_j v_j).
$$

Cela certifie qu’une possibilité de chaque côté suffit à garantir un raccord et donne deux bornes pour en contrôler le décompte. Pour le nombre exact sur le cercle refermé, il faut encore respecter l’égalité des bords à la couture. Le certificat fini vient des entrées du tableau du laboratoire. Le théorème 5.1 suggère la comparaison par un produit, mais porte sur une autre mesure et fournit seulement une majoration sous la condition $F$.

**Contre-épreuve calculée.** J’ai énuméré les 64 mots du bloc depuis chacun des quatre bords d’entrée, en vérifiant les six fenêtres de trois bits et la clause. Pour le bloc positif, les quatre entrées diagonales sont $3,6,7,3$, soit 19 mots après fermeture, comme dans le cycle. J’ai répété le calcul sur les $\binom63 2^3=160$ clauses locales signées possibles. Dans 142 cas, les seize couples de bords sont réalisables. Dans les 18 autres, au moins une entrée est nulle. Par exemple, avec $\neg x_1\lor\neg x_4\lor x_5$, une entrée $00$ force $x_1=1$, tandis qu’une sortie $00$ fixe $x_5=x_6=0$ et force $x_4=1$. La clause est alors fausse. Le minorant par le produit échoue pour ces deux bords, même si chaque côté les autorise séparément. [Compteur de blocs du laboratoire](../../../laboratoire/07_EXPERIMENTS/CYC-0037/cercle.py).

**Verdict.** La comparaison des deux extrémités éclaire et permet de contrôler une fusion précise de CYC-0037. Le calcul conserve les multiplicités propres aux bords. L’extension du comptage rapide à tout câblage disjoint et la question P contre NP restent ouvertes. [Bilan de CYC-0037](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md).

**Étendue du contrôle.** Relevé ciblé sur le texte paginé des 45 pages, puis relecture visuelle à 200 dpi des pages PDF 2, 20 et 43 pour les quantificateurs, les signes et le seuil $h/2$. L’énumération locale a été comparée à la matrice publiée et au constructeur du laboratoire. La contre-lecture porte sur les conditions de transfert. La démonstration analytique intégrale n’a pas fait l’objet d’un audit indépendant ici. L’index de formalisation fourni ne recense pas ce titre et aucune preuve Lean de M1 n’a été compilée localement.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui citent ces travaux. [M1, p. 44–45](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positive-Metric-Entropy-for-the-Standard-Map-at-Large-Parameters-September-23-2026/paper.pdf#page=44).

Les références de la p. 3 relient exposants, entropie et composantes ergodiques. Les §§3 et 5 établissent dans le manuscrit les deux estimations sur les segments.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| M. Bestvina, *Real trees in topology, geometry, and group theory* | 1997 | M1 [3], p. 32 et 36. La condition de produit à hyperbolicité nulle sert à propager les contraintes sur les tableaux de distances. Le passage du local au global est démontré dans M1. | à verser |
| A. Katok, en collaboration avec K. Burns, *Infinitesimal Lyapunov functions, invariant cone families and stochastic properties of smooth dynamical systems* | 1994 | M1 [11], p. 3. Après la positivité, les théorèmes de décomposition 3.3–3.4 donnent une composante ergodique d’aire positive et sa partition cyclique. | à verser |
| Ricardo Mañé, *A proof of Pesin’s formula* | 1981 | M1 [12], p. 3, équation (1.2). Version de la formule d’entropie pour une probabilité invariante absolument continue. | à verser |
| Ricardo Mañé, *Errata to A proof of Pesin’s formula* | 1983 | M1 [13], p. 3. Correctif cité avec la formule reliant la croissance infinitésimale et l’entropie pour l’aire. | à verser |
| V. I. Oseledets, *A multiplicative ergodic theorem. Lyapunov characteristic numbers for dynamical systems* | 1968 | M1 [16], p. 3. Donne l’existence presque partout des exposants du produit des matrices dérivées. | à verser |
| Ya. B. Pesin, *Characteristic Lyapunov exponents and smooth ergodic theory* | 1977 | M1 [17], p. 3. La formule d’entropie transforme la positivité de l’exposant sur une partie d’aire positive en entropie strictement positive. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-146/README.md`](../../../fiches/openai-math-146/README.md)
