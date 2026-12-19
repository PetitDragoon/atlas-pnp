---
aliases:
  - "Famille 012 · Les plus grands facteurs premiers de deux entiers consécutifs"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-012/README.md"
---

# Famille 012 · Les plus grands facteurs premiers de deux entiers consécutifs

Statut — Prépublication de théorie des nombres · aucun appui établi pour une conclusion P/NP  
Relevé — 2026-11-28  
Mots-clés — facteurs premiers, loi de Dickman, indépendance, densité naturelle, lampes équilibrées  
Concepts — asymptotique, comptage, decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 17)

## Questions et réponses

**À quelle fréquence deux entiers consécutifs ont-ils tous leurs facteurs premiers au-dessous de deux seuils fixés par des puissances du premier entier ?** On compte séparément les facteurs premiers dans des tranches de taille. Pour deux exposants fixés entre zéro et un, la proportion qui satisfait les deux conditions tend vers le produit des proportions individuelles.

**Que dit la loi jointe de Dickman pour les plus grands facteurs premiers de n et n+1 ?** Pour deux seuils d’exposants fixés strictement entre zéro et un et le décalage un, la proportion limite des entiers satisfaisant les deux seuils est le produit des proportions individuelles.

**Pourquoi cette indépendance asymptotique ne décide-t-elle pas si deux lampes peuvent s’allumer ensemble ?** La décision porte sur chaque formule, y compris celles qui ont un seul double allumage. Une limite sur les entiers à seuils fixes ne distingue pas zéro d’un témoin sur une entrée donnée.

## En mots simples

Connaître la fréquence des entiers qui évitent les grands facteurs premiers ne dit pas ce qui arrive à leur voisin immédiat. On classe les facteurs selon leur taille et on compte ceux de chaque tranche chez les deux voisins. Le manuscrit montre comment séparer ces comptes quand on prend la moyenne sur un intervalle de plus en plus long. On retrouve alors la fréquence des deux conditions réunies en multipliant leurs fréquences séparées.

## Ce qui a débloqué

- **Familles** — décomposition, spectral
- **Sphère de départ** — théorie des nombres
- **Transformation** — Remplacer les deux conditions sur les plus grands facteurs par des comptes de facteurs dans des tranches, puis reconstituer la loi jointe.
- **Sphère d’accueil** — analyse
- **Outil** — Décorréler les comptes par tranches, puis inverser la transformée finie pour retrouver les événements de divisibilité. — ancrage : « L’étape qui justifie le produit consiste à répartir les grands nombres premiers en tranches de taille et à démontrer la décorrélation des fonctions qui enregistrent les nombres de facteurs dans ces tranches [M1, p. 9, proposition 2.2]. L’inversion de Fourier finie restitue les événements de divisibilité. »
- **Hypothèse qui rend l’outil applicable** — Le décalage vaut un et les deux exposants sont fixés strictement entre zéro et un. — ancrage : « Pour deux seuils d’exposants fixés strictement entre zéro et un et le décalage un, la proportion limite des entiers satisfaisant les deux seuils est le produit des proportions individuelles. »
- **Forme d’obstacle levé** — Pour multiplier les fréquences il fallait contrôler ensemble les facteurs des deux entiers, tranche par tranche. — ancrage : « L’étape qui justifie le produit consiste à répartir les grands nombres premiers en tranches de taille et à démontrer la décorrélation des fonctions qui enregistrent les nombres de facteurs dans ces tranches [M1, p. 9, proposition 2.2]. »
- **Ce que l’outil ne donne pas** — La vitesse à laquelle la proportion finie rejoint sa limite reste inconnue ici.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet


## Résultat

Si tous les facteurs premiers de $n$ sont petits, qu’apprend-on sur ceux de $n+1$ ? Selon le manuscrit, quand on compte les entiers jusqu’à une borne de plus en plus grande, la proportion de ceux qui remplissent les deux conditions tend vers le produit des proportions individuelles. Le cycle des deux lampes pose lui aussi une question de coïncidence. Sa réponse dépend cependant de la formule donnée en entrée.

## Ce que démontre le manuscrit

**M1 · *The joint Dickman law for consecutive integers*.** L’unique manuscrit de la famille porte sur le décalage fixé à un. On note $P^+(m)$ le plus grand diviseur premier de $m\ge2$. Pour tous réels $a,b$ fixés dans $]0,1[$, le manuscrit établit la limite

$$
\lim_{X\to\infty}\frac{1}{X}\#\{2\le n\le X\mid P^+(n)\le n^a,\ P^+(n+1)\le n^b\}=\rho(1/a)\rho(1/b).
$$

Les deux puissances ont pour base $n$. Tous les entiers comptent avec le même poids, et $X$ parcourt tous les réels tendant vers l’infini. La fonction de Dickman $\rho$ vaut 1 sur $[0,1]$ et vérifie $u\rho'(u)=-\rho(u-1)$ pour $u>1$. **Exemple calculé.** Pour $a=b=1/2$, intégrer l’équation entre 1 et 2 donne $\rho(2)=1-\log 2$. La densité individuelle vaut donc environ 30,69 %, et la densité conjointe environ 9,42 %. Le théorème ne chiffre pas la vitesse de convergence et ne donne pas d’uniformité lorsque les paramètres varient avec $X$. [M1, p. 2, théorème 1.1 et p. 3, § 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/paper.pdf)

L’étape qui justifie le produit consiste à répartir les grands nombres premiers en tranches de taille et à démontrer la décorrélation des fonctions qui enregistrent les nombres de facteurs dans ces tranches [M1, p. 9, proposition 2.2]. L’inversion de Fourier finie restitue les événements de divisibilité. Un encadrement permet ensuite de remplacer les seuils $X^a,X^b$ par $n^a,n^b$. Le corollaire en déduit que $P^+(n)<P^+(n+1)$ a densité $1/2$. En effet, les deux tailles logarithmiques ont la même loi limite continue, leur loi conjointe est symétrique et l’égalité a masse limite nulle. [M1, p. 2, corollaire 1.2, et p. 78–81, § 11.1–11.4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/paper.pdf)

## Ce que compte le laboratoire

Dans CYC-0018, une formule à $k$ variables et $s$ solutions engendre un montage à $2^{k+1}$ modèles complets. Chaque lampe est allumée dans la moitié des modèles. La probabilité de les voir allumées ensemble est exactement $s/2^{k+1}$. J’ai repris les deux formules du banc à trois variables et énuméré les seize couples formés d’une affectation et de la valeur de la première lampe. Dans l’ordre 00, 01, 10, 11, on obtient $(1,7,7,1)$ puis $(0,8,8,0)$. Multiplier les marges donnerait quatre doubles allumages sur seize dans les deux cas. La procédure recherchée doit distinguer zéro d’un seul double allumage en temps polynomial en la longueur des clauses, pour toute entrée promise. [Preuve et coût de la réduction CYC-0018](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md) · [Deux formules du banc](../../../laboratoire/07_EXPERIMENTS/CYC-0018/experience.md)

**Verdict de transfert — Aucun appui établi pour décider la coïncidence des lampes ou pour conclure sur P/NP.** Les deux travaux étudient la fréquence d’une intersection. Un transfert devrait associer à chaque formule des événements arithmétiques dont l’observation préserve la différence entre zéro et une solution, avec un coût polynomial en la taille de la formule. M1 compte sur un unique espace d’entiers selon deux seuils fixés. Sa loi limite ne fournit ni cet encodage ni la précision finie requise. L’inclusion-exclusion du cycle 0001 a une application directe au passage des deux seuils inférieurs aux deux seuils supérieurs dans l’équation (11.8) de M1. Cette identité intervient **après** la preuve de décorrélation. [Identité du laboratoire](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0001.md) · [M1, p. 80, équations (11.7) et (11.8)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/paper.pdf)

**Contrôles et portée.** Lecture ciblée de l’introduction, de la proposition 2.2 et de la section 11 dans le texte paginé du PDF de 84 pages. Les rendus des pages 2 et 80 à 200 ppp ont servi à revoir les exposants, les inégalités et le passage entre seuils. Les deux calculs de cette fiche vérifient la spécialisation à $1/2$ et les témoins finis du cycle 0018. Les estimations intermédiaires des sections 3 à 10 n’ont pas fait l’objet d’un audit indépendant. Le catalogue Lean de la révision ne répertorie pas M1. Aucune compilation locale de son théorème n’a été effectuée.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/paper.pdf) et les passages qui citent ces travaux. Les antécédents de la décorrélation sont distingués des estimations importées et de la loi marginale que M1 redémontre.

La [liste complète des 21 travaux](../../../laboratoire/02_LITERATURE/openai-math-012-travaux-anterieurs.md) donne les renvois pour chaque manuscrit. Les travaux suivants interviennent dans les étapes principales.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Kevin Ford, *Sieve methods lecture notes, spring 2023* | 2023 | M1 [9], p. 20 — Le crible supérieur en dimension bornée majore le nombre de configurations qui évitent des classes prescrites. | à verser |
| Kaisa Matomäki, Maksym Radziwiłł et Terence Tao, *An averaged form of Chowla’s conjecture* | 2015 | M1 [17], p. 10 — La moyenne courte d’une fonction multiplicative complexe est bornée en fonction de sa distance aux caractères modèles. | à verser |
| Kaisa Matomäki et Maksym Radziwiłł, *Multiplicative functions in short intervals* | 2016 | M1 [16], p. 10 — Le contrôle des intervalles exceptionnels donne une approximation en moyenne quadratique sur les intervalles courts. | à verser |
| Colin McDiarmid, *On the method of bounded differences* | 1989 | M1 [18], p. 71 — L’inégalité aux différences bornées concentre la fonction prolongée des sites indépendants. | à verser |
| H. L. Montgomery et R. C. Vaughan, *Exponential sums with multiplicative coefficients* | 1977 | M1 [20], p. 59 — La majoration des sommes exponentielles à coefficients multiplicatifs contrôle les fréquences éloignées des arcs principaux. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-012/README.md`](../../../fiches/openai-math-012/README.md)
