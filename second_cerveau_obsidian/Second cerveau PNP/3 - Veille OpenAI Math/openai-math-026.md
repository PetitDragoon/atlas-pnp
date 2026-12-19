---
aliases:
  - "Famille 026 · La fréquence des grands écarts entre nombres premiers"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-026/README.md"
---

# Famille 026 · La fréquence des grands écarts entre nombres premiers

Statut — Prépublication arithmétique, aucun appui établi aux conclusions P/NP.  
Relevé — 2026-11-28  
Mots-clés — nombres premiers, écarts consécutifs, densité inférieure, multiplicité, circuits booléens  
Concepts — comptage, asymptotique, uniforme, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 18)

## Questions et réponses

**Comment prouver qu’une proportion positive des écarts entre premiers est grande quand plusieurs intervalles vides peuvent désigner le même écart ?** On retient les départs pour lesquels l’intervalle de gauche contient un nombre premier et le suivant est vide. En choisissant le dernier premier du premier intervalle, on borne le nombre de départs qui comptent le même écart.

**À quelle fréquence un écart entre premiers dépasse-t-il un multiple fixé de l’espacement moyen ?** Pour tout multiplicateur C positif fixé, une proportion minorée par une constante positive dépendant de C présente un tel écart, à partir d’un seuil lui aussi dépendant de C.

**Pourquoi borner le nombre de départs par premier ne contrôle-t-il pas la distribution des profils de circuits ?** La borne arithmétique vient de la position du premier dans un intervalle. Pour les circuits, une fonction peut avoir plusieurs descriptions et reçoit néanmoins un seul poids dans la loi uniforme des fonctions distinctes.

## En mots simples

Un seul grand espace entre deux nombres premiers peut contenir beaucoup de petits intervalles vides. Les compter tous risquerait de faire passer un seul grand écart pour une multitude. On cherche donc un intervalle où se trouve un premier juste avant un intervalle vide. Le dernier premier rencontré indique quel écart compter, et sa position limite le nombre de fois où il a pu être choisi.

## Ce qui a débloqué

- **Familles** — probabilités, combinatoire
- **Sphère de départ** — théorie des nombres
- **Sphère d’accueil** — théorie des nombres
- **Outil** — Estimer le nombre de départs avec un premier à gauche et aucun à droite par deux seconds moments. — ancrage : « Deux estimations de second moment assurent que, pour au moins $\delta X$ départs entiers $m\in(X,2X]$, le premier intervalle contient un premier et le second est vide, avec $\delta>0$ fixé avant de faire croître $X$. »
- **Hypothèse qui rend l’outil applicable** — Les intervalles adjacents ont une longueur commune réglée par un multiplicateur fixé. — ancrage : « M1 considère deux intervalles adjacents de longueur $h=\lfloor\lambda\log X\rfloor$, avec $\lambda>\max\{1,C\}$ fixé. »
- **Forme d’obstacle levé** — Limiter le nombre de départs désignant le même écart par la longueur du premier intervalle. — ancrage : « Tous les départs qui désignent ce même $p$ appartiennent à $[p-h,p-1]$. »
- **Ce que l’outil ne donne pas** — Le seuil et la proportion peuvent varier avec le multiplicateur.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

M1, unique manuscrit de la famille, étudie la fréquence des grands écarts. Près d’un nombre premier $p$, l’espacement moyen est de l’ordre de $\log p$, le logarithme naturel. Fixons un multiplicateur, aussi grand qu’on le souhaite. Selon le théorème, une fraction positive des premiers sont suivis d’un écart qui dépasse ce multiple de l’espacement moyen. Chaque premier de départ compte une fois. [M1, p. 1, théorème 1.1] [PDF de la prépublication, OpenAI, 25 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positive-lower-density-of-large-prime-gaps-September-25-2026/main.pdf)

Plus précisément, si $p_n$ est le $n$-ième premier, pour tout réel **fixé** $C>0$, il existe $c(C)>0$ et un seuil $N_0(C)$ tels que, pour **tout** entier $N\ge N_0(C)$,

$$
\#\{1\le n\le N : p_{n+1}-p_n>C\log p_n\}\ \ge\ c(C)N.
$$

$N$ compte les écarts examinés depuis le début de la suite. Le manuscrit autorise les deux constantes à dépendre de $C$. En prenant $C=2$ et en utilisant $p_n/n\sim\log p_n$, les auteurs obtiennent une densité inférieure positive des indices où $p_n/n$ augmente. En effet, $p_{n+1}/(n+1)>p_n/n$ équivaut à $p_{n+1}-p_n>p_n/n$. [M1, p. 1, théorème 1.1 et p. 2, corollaire 1.2]

**Comment compter les écarts distincts ?** Un seul très grand écart contient de nombreux intervalles vides. M1 considère deux intervalles adjacents de longueur $h=\lfloor\lambda\log X\rfloor$, avec $\lambda>\max\{1,C\}$ fixé. Deux estimations de second moment assurent que, pour au moins $\delta X$ départs entiers $m\in(X,2X]$, le premier intervalle contient un premier et le second est vide, avec $\delta>0$ fixé avant de faire croître $X$. Le dernier premier $p$ du premier intervalle ouvre alors un écart strictement supérieur à $h$. Tous les départs qui désignent ce même $p$ appartiennent à $[p-h,p-1]$. Diviser par $h$ donne au moins $\delta X/h$ écarts distincts. Le choix $X=\lfloor p_N/3\rfloor$ permet ensuite de les compter parmi les $N$ premiers indices. [M1, p. 3, proposition 2.1 et lemme 2.2, p. 4–5, preuve du théorème 1.1]

## Confrontation avec le laboratoire

**Faits locaux.** CYC-0017 tire ses fonctions booléennes uniformément parmi les fonctions distinctes calculables sous un budget de portes. À 52 entrées et 104 portes, chaque profil complet de 50 coefficients cubiques compte plus de $2^{293}$ fonctions. Le nombre absolu de réalisations laisse ouverte la probabilité de collision de deux profils observés sur 25 coefficients. CYC-0022 isole une question plus simple sur la même population. Pour ces paramètres, la cible est une fréquence du coefficient $x_1x_2x_3$ comprise entre $1/2-1/(8\sqrt{25})=19/40$ et $21/40$. [Bilan de CYC-0017](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md) · [Énoncé de CYC-0022](../../../laboratoire/01_PROBLEM/cycle-0022/spec.md)

**Test de la multiplicité.** Une énumération pour $X=10$, $h=2$ donne exactement quatre départs admissibles dans $(10,20]$. Les départs 11 et 12 désignent le premier 13, suivi de 17. Les départs 17 et 18 désignent 19, suivi de 23. On compte donc $4/2=2$ écarts distincts, ce qui atteint la borne du lemme 2.2 sur cet exemple fini.

**Verdict de transfert.** Aucun appui établi aux conclusions des agents P/NP. L’objet commun est le nombre de témoins qui désignent un même objet. Dans M1, un premier reçoit au plus $h$ départs grâce à sa position dans un intervalle. Pour utiliser ce raisonnement sur les circuits, il faudrait relier le nombre de descriptions de chaque fonction à son poids dans la population uniforme, puis contrôler la répartition entre les deux valeurs du coefficient. La borne $h$ porte exclusivement sur les positions entières. Même une densité positive pour une valeur du coefficient laisserait ouverte la proximité de $1/2$ requise par CYC-0022.

## Portée des contrôles

Le texte paginé a servi à suivre la construction des poids et l’ordre des limites, en particulier le choix d’une famille de dimension finie avant la limite en $X$ [M1, p. 9, preuve de la proposition 2.1]. Les pages PDF 1 à 4 ont été relues sur des rendus à 200 ppp pour contrôler les inégalités, les quantificateurs et la borne de multiplicité. Le calcul sur quatre départs vérifie le passage combinatoire dans un cas fini. Les estimations analytiques des sections 3 à 5 n’ont pas fait l’objet d’une reproduction indépendante. L’index de formalisation fourni ne répertorie pas ce titre. Aucune compilation Lean locale ni aucun audit par un deuxième lecteur pour cette fiche.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui citent ces travaux. [M1, p. 18–19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positive-lower-density-of-large-prime-gaps-September-25-2026/main.pdf#page=18).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Bombieri, *On the large sieve* | 1965 | M1 [2], p. 3, 10. Origine du théorème de distribution en progressions employé pour la corrélation marquée. | à verser |
| Bombieri, Friedlander et Iwaniec, *Primes in arithmetic progressions to large moduli* | 1986 | M1 [3], p. 10. Donne la version du théorème aux extrémités d’intervalles, utilisée avant de traiter les poids supplémentaires. | à verser |
| Gallagher, *On the distribution of primes in short intervals* | 1976 | M1 [8], p. 15. Fournit la moyenne de la série singulière dont M1 redémontre une version pour deux blocs. | à verser |
| Goldston et Yıldırım, *Higher correlations of divisor sums related to primes I: Triple correlations* | 2003 | M1 [9], p. 10. Précédent pour le calcul des corrélations entre sommes de diviseurs. | à verser |
| Goldston et Yıldırım, *Small gaps between primes I* | 2005 | M1 [10], p. 3, 10. Fournit le schéma de mise au carré d’une combinaison de poids associés à des tuples de tailles différentes. | à verser |
| Granville, Koukoulopoulos et Maynard, *Sieve weights and their smoothings* | 2021 | M1 [11], p. 10. Motive le choix de troncatures lisses. L’estimation des moments mixtes est démontrée dans M1. | à verser |
| Maynard, *Small gaps between primes* | 2015 | M1 [13], p. 3, 6, 10. Fournit les modèles de poids lisses multidimensionnels et de profils produits. | à verser |
| Tao, *Answer to: Positive proportion of logarithmic gaps between consecutive primes* | 2019 | M1 [16], p. 2. Identifie le contrôle supplémentaire nécessaire pour passer des intervalles vides aux écarts distincts. | à verser |
| Vinogradov, *On the density hypothesis for Dirichlet L-series* | 1965 | M1 [17], p. 3, 10. Autre source du théorème de distribution des premiers en progressions. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-026/README.md`](../../../fiches/openai-math-026/README.md)
