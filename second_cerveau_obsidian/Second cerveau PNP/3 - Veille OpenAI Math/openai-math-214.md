---
aliases:
  - "Famille 214 · Quand plusieurs amas infinis coexistent"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-214/README.md"
---

# Famille 214 · Quand plusieurs amas infinis coexistent

Statut — Prépublication de percolation. Appui local au coût de lecture du cycle 44.  
Relevé — 2026-11-28  
Mots-clés — conjecture de Benjamini–Schramm, percolation par arêtes, arbre de décision, parité, lampes équilibrées  
Concepts — modele, borne, decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 36)

## Questions et réponses

**Quand des arêtes s’ouvrent une à une au hasard, comment montrer que plusieurs composantes infinies restent distinctes sur tout un intervalle ?** On associe à chaque paire de sommets sa probabilité de connexion. Sur les graphes de la fiche, le noyau ainsi obtenu reste borné comme opérateur au seuil d’apparition des amas infinis, et son seuil de bornitude est strictement supérieur. Dans le couplage par étiquettes communes, cet écart donne un intervalle où une infinité d’amas infinis coexistent presque sûrement.

**À quels paramètres l’existence simultanée d’une infinité d’amas infinis est-elle garantie ?** Pour chaque graphe infini connexe non orienté, localement fini, quasi-transitif et non moyennable, il existe un intervalle fermé entre $p_c$ et 1. Sous le couplage par étiquettes communes, un même événement de probabilité un garantit la coexistence pour tout paramètre de cet intervalle.

**Pourquoi la parité compilée du cycle 44 exige-t-elle la lecture des $2r$ bits ?** Si un bit reste inconnu, ses deux valeurs laissent toutes les réponses déjà lues identiques et inversent le verdict. L’argument vaut pour chaque mot lorsque les accès livrent un bit à la fois, après préparation du cercle.

## En mots simples

Quand on ouvre davantage de passages, deux groupes de sommets jusque-là séparés peuvent se rejoindre. Même après l’apparition d’un groupe infini, il faut savoir si tous les autres finissent aussitôt par le rejoindre. La preuve mesure les chances que deux sommets soient reliés et compare le seuil ainsi obtenu au seuil d’apparition des groupes infinis. Entre les deux, on peut continuer à ouvrir des passages tout en gardant une infinité de groupes infinis distincts.

## Ce qui a débloqué

- **Familles** — spectral, probabilités
- **Sphère de départ** — probabilités
- **Transformation** — Passer de l’ouverture des arêtes à l’opérateur des probabilités de connexion sur les sommets.
- **Sphère d’accueil** — analyse
- **Outil** — La bornitude du noyau de connexion sépare deux seuils. — ancrage : « Sur les graphes de la fiche, le noyau ainsi obtenu reste borné comme opérateur au seuil d’apparition des amas infinis, et son seuil de bornitude est strictement supérieur. »
- **Hypothèse qui rend l’outil applicable** — Le graphe infini est connexe, localement fini, non orienté, quasi-transitif et non moyennable. — ancrage : « Pour chaque graphe infini connexe non orienté, localement fini, quasi-transitif et non moyennable, il existe un intervalle fermé entre $p_c$ et 1. »
- **Forme d’obstacle levé** — Il fallait assurer la coexistence sur tout un intervalle pour un même tirage des ouvertures. — ancrage : « Sous le couplage par étiquettes communes, un même événement de probabilité un garantit la coexistence pour tout paramètre de cet intervalle. »
- **Ce que l’outil ne donne pas** — Le théorème autorise des bornes d’intervalle qui varient avec le graphe.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat de la famille

On ouvre chaque arête d'un réseau avec probabilité $p$, indépendamment des autres. Un amas est une composante reliée par les arêtes ouvertes. Lorsque $p$ augmente, des amas infinis peuvent apparaître à des paramètres pour lesquels plusieurs restent distincts. Le manuscrit unique M1 démontre qu'il existe un intervalle de coexistence sur tout graphe infini, connexe, non orienté, localement fini, qui remplit deux conditions. Les symétries du graphe répartissent ses sommets en un nombre fini d'orbites. De plus, il existe une constante $h>0$ telle que tout ensemble fini non vide $A$ ait au moins $h|A|$ voisins distincts hors de $A$. C'est la non-moyennabilité. [M1, p. 3, théorème 1.1]

Le seuil $p_c$ marque l'apparition avec probabilité positive d'au moins un amas infini. Le seuil $p_u$ est l'infimum des paramètres donnant presque sûrement un unique amas infini. Entre eux intervient le noyau $T_p(x,y)$, probabilité que les sommets $x,y$ soient reliés. On note $p_{2\to2}$ le supremum des paramètres pour lesquels ce noyau définit un opérateur borné sur $\ell^2$ des sommets, avec la mesure de comptage. M1 établit

$$
\sup_{0\le p<p_c}\|T_p\|_{2\to2}=\|T_{p_c}\|_{2\to2}<\infty,
\qquad p_c<p_{2\to2}\le p_u.
$$

Pour chaque graphe de cette classe, il existe $p_c<p_1<p_2<1$ tels que, si chaque arête reçoit une étiquette uniforme indépendante et s'ouvre dès que $p$ atteint cette étiquette, un même événement de probabilité un assure l'existence d'une infinité d'amas infinis pour **tout** $p\in[p_1,p_2]$. Les bornes de l'intervalle peuvent dépendre du graphe. Le paramètre est une probabilité sur un graphe infini fixé. [M1, p. 3–5, théorème 1.1 et stratégie de preuve, p. 47, proposition 9.3] [Manuscrit M1, OpenAI, 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-of-percolation-on-nonamenable-quasi-transitive-graphs-September-24-2026/paper.pdf)

## Cycle 44 · Combien de bits du mot faut-il lire ?

**Fait du laboratoire.** Le cercle contient $k=rd$ chemins et chaque paire de ports intervient $d$ fois, avec $d$ impair. Une fois la condition de fermeture compilée, un mot se prolonge exactement quand ses $2r$ bits ont une parité paire. Le cycle donne un coût total $\Theta(k+Qr)$ pour la compilation et le traitement de $Q$ mots. [Rapport CYC-0044](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0044.md)

**Outil de M1.** Pour une entrée $X$ de loi produit finie, un arbre de décision détermine $g(X)\in[0,1]$ en interrogeant chaque coordonnée au plus une fois. Il peut employer un aléa indépendant. Si $\delta_i$ est la probabilité de lire la coordonnée $i$ et $X^{(i)}$ le résultat de son rééchantillonnage indépendant, alors, pour toute fonction réelle $f$,

$$
|\operatorname{Cov}(f(X),g(X))|
\le \sum_i \delta_i\,\mathbb E|f(X)-f(X^{(i)})|.
$$

M1 redémontre cette inégalité d'O'Donnell, Saks, Schramm et Servedio pour relier le coût d'exploration d'un amas à l'effet d'une arête sur sa taille. Le lemme lui-même vaut sur un produit fini sans hypothèse géométrique. [M1, p. 31, lemme 5.4, équation (5.9), et p. 32, application]

**Transfert.** Prenons comme $f=g$ l'indicateur de parité paire du mot. Fixons tous les bits sauf le bit $i$, qui reste équitable. Sur cette tranche, la variance de $g$ vaut $1/4$. Rééchantillonner le bit libre change le verdict avec probabilité $1/2$. Les autres contributions sont nulles. Le lemme donne $1/4\le\delta_i/2$. En moyennant sur les bits fixés puis en sommant sur les $2r$ positions, on obtient au moins $r$ lectures en espérance pour un nouveau mot uniforme. L'ordre linéaire du test compilé est donc nécessaire dans le modèle où une lecture livre un bit. Un argument direct affine la constante à $2r$ pour tout mot. Si l'algorithme s'arrête avec un bit inconnu, les deux valeurs de ce bit donnent la même suite d'observations et des verdicts opposés. Cette borne porte sur la requête après préparation du cercle. Elle ne mesure ni le temps de compilation ni le coût d'une instruction lisant plusieurs bits d'un coup.

## Cycle 18 · Pourquoi les deux marges ne suffisent pas

M1 rappelle aussi l'inégalité de Harris. Deux indicatrices croissantes des mêmes bits indépendants ont une covariance positive ou nulle. Si les deux lampes équilibrées du cycle admettaient une telle représentation pour la loi uniforme sur les modèles, leur probabilité de coïncidence serait donc au moins $1/4$. Or la bijection du cycle donne à la case $11$ une probabilité $s/(2N)$, où $s$ compte les solutions de la formule source et $N=2^n$ ses affectations. Pour $s=0$, les lampes sont opposées et la covariance vaut $-1/4$. C'est un contrôle précis de l'hypothèse manquante. L'équilibre marginal ne fournit pas la croissance commune exigée par Harris. [M1, p. 10, lemme 2.3] [Bijection et table des quatre sorties de CYC-0018](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Verdict.** Le lemme d'arbre de décision étaye l'ordre du coût par mot de CYC-0044 dans le modèle de lecture bit à bit. Le théorème sur les amas infinis et l'inégalité de Harris ne décident pas la coïncidence de CYC-0018.

**Vérifications.** Lecture ciblée du texte paginé, avec contrôle visuel à 200 ppp des pages PDF 3, 10 et 31. Contre-lecture du couplage simultané, du sens des deux inégalités de seuil et de l'indépendance du bit rééchantillonné. L'énumération des $4\,096$ mots de douze bits retrouve $2\,048$ parités paires. Le calcul exact sur un bit redonne $1/4$ et $1/2$. Ce contrôle porte sur la parité annoncée, sans rejeu du solveur du laboratoire. L'index de formalisation fourni ne répertorie pas M1 sous son titre. La présente lecture à auteur unique ne constitue ni une reproduction Lean ni un audit indépendant de la preuve de 53 pages.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 51–53](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-of-percolation-on-nonamenable-quasi-transitive-graphs-September-24-2026/paper.pdf#page=51), à la révision `3344da59`, et les passages qui emploient ces travaux. Les pages indiquées dans le tableau sont celles des emplois.

[Liste complète des 22 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/openai-math-214-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Hugo Duminil-Copin et Vincent Tassion, *A new proof of the sharpness of the phase transition for Bernoulli percolation and the Ising model* | 2016 | M1, p. 13, réf. [13]. Le critère sur les ensembles finis est adapté aux différents types de sommets. | à verser |
| Olle Häggström, Yuval Peres et Roberto H. Schonmann, *Percolation on transitive graphs as a coalescent process: relentless merging followed by simultaneous uniqueness* | 1999 | M1, p. 47, réf. [16]. Le théorème de phase donne la simultanéité dans le couplage des ouvertures. | à verser |
| Tom Hutchcroft, *Percolation on hyperbolic graphs* | 2019 | M1, p. 15, réf. [19]. La comparaison des opérateurs de connexion est reprise pour contrôler leur norme. | à verser |
| Ryan O’Donnell, Michael Saks, Oded Schramm et Rocco A. Servedio, [*Every decision tree has an influential variable*](<https://arxiv.org/abs/cs/0508071v1>) | 2005 | M1, p. 31, réf. [34]. L’inégalité de covariance relie les arêtes interrogées à leur influence. | à verser |
| J. van den Berg et H. Kesten, *Inequalities with applications to percolation and reliability* | 1985 | M1, p. 10, réf. [39]. L’inégalité de disjonction borne la probabilité de connexions ayant des témoins disjoints. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-214/README.md`](../../../fiches/openai-math-214/README.md)
