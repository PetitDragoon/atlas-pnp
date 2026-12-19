---
aliases:
  - "Famille 090 · Pourquoi les points du réseau triangulaire minimisent l’énergie"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-090/README.md"
---

# Famille 090 · Pourquoi les points du réseau triangulaire minimisent l’énergie

Statut — Quatre prépublications d’OpenAI. Appui de méthode testé sur deux instances du cycle 32.  
Relevé — 2026-11-28  
Mots-clés — réseau triangulaire, énergie de Riesz, énergie de Coulomb, empilement de disques, certificat quadratique  
Concepts — borne, asymptotique, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 24)

## Questions et réponses

**Comment vérifier qu’à densité égale aucun arrangement irrégulier de points du plan ne dépense moins d’énergie que le réseau triangulaire ?** Pour les ensembles localement finis de densité centrée un, aucun espacement minimal entre les points n’est exigé. Pour chaque interaction gaussienne, une fonction auxiliaire donne une borne atteinte par le réseau. À densité un, le mélange à poids positifs donne encore une borne inférieure atteinte par le réseau pour toute interaction complètement monotone. Pour l’énergie électrostatique renormalisée, une autre preuve recolle des potentiels locaux et écrit le reste comme un carré.

**Comment enrichir le certificat quadratique de couverture des vingt mots du cercle ?** Aux huit indicatrices de clauses violées, on ajoute les produits des indicatrices 1 et 5, puis 6 et 7. Ces tests supplémentaires s’annulent encore sur chaque modèle.

**Pourquoi un résidu de 22/37 certifie-t-il zéro modèle sur le témoin U ?** Tout modèle contribue exactement un au carré du résidu, et les autres termes sont positifs ou nuls. La borne est strictement inférieure à un et utilise l’intersection triple qui distingue les jumeaux.

## En mots simples

On compare des points qui se repoussent dans le plan, à raison d’un point par unité de surface en moyenne. Dans un arrangement irrégulier, certaines paires peuvent être aussi proches que l’on veut. On remplace leur interaction par une fonction plus facile à sommer et qui donne une borne inférieure. Cette borne est exacte aux distances qui interviennent dans le réseau triangulaire. Pour les charges électriques, une autre preuve compare les champs cellule par cellule et conserve le carré de leur écart.

## Ce qui a débloqué

- **Familles** — spectral, variations
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Comparer les énergies par des fonctions auxiliaires. M1 et M2 certifient les noyaux gaussiens, M3 traite l’empilement par des conditions de signe et M4 compare les champs par une identité d’énergie.
- **Sphère d’accueil** — analyse, physique mathématique
- **Outil** — Pour chaque paramètre, construire une minorante de la gaussienne qui touche le réseau et dont la transformée positive s’annule aux nœuds non nuls du dual. — ancrage : « Pour chaque $\alpha>0$, une fonction radiale de Schwartz minore la gaussienne $e^{-\pi\alpha|x|^2}$, l’égale aux points non nuls de $A$ et a une transformée de Fourier positive ou nulle qui s’annule aux points non nuls du réseau dual. »
- **Hypothèse qui rend l’outil applicable** — Pour la comparaison des énergies gaussiennes, il suffit que l’ensemble soit localement fini et de densité centrée un. — ancrage : « Pour les ensembles localement finis de densité centrée un, aucun espacement minimal entre les points n’est exigé. »
- **Forme d’obstacle levé** — Il fallait comparer l’arrangement régulier à des configurations qui peuvent contenir des paires arbitrairement proches. — ancrage : « M1 et M2 le comparent même à des configurations irrégulières où certaines paires sont arbitrairement proches. »
- **Ce que l’outil ne donne pas** — M4 détermine le coefficient de l’énergie logarithmique sur la sphère. La formule ne construit pas les configurations correspondantes.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Présentation générale

Comment répartir des points qui se repoussent dans le plan, à raison d’un point par unité de surface en moyenne ? Le réseau triangulaire place six voisins à la même distance de chaque point. M1 et M2 le comparent même à des configurations irrégulières où certaines paires sont arbitrairement proches. M3 traite une autre question sur les mêmes centres, celle de l’aire couverte par des disques qui ne se chevauchent pas. M4 compare l’énergie électrostatique après soustraction de l’énergie propre de chaque charge. Le minimum ainsi obtenu fixe aussi un coefficient de l’énergie de points répartis sur une sphère.

**Verdict.** Une étape de M4 aide à construire un certificat pour le cercle de lampes de CYC-0032. Sur son témoin sans solution, l’ajout de deux indicatrices d’intersection donne une borne de $22/37$ sur le nombre entier de solutions, donc zéro. Le calcul utilise l’information triple que le laboratoire avait déjà identifiée. Sa portée se limite à cette étape du cycle.

## Résultats des manuscrits

**M1 · Un certificat pour chaque gaussienne.** Soit $A$ le réseau triangulaire dont une maille a pour aire un. Pour tout ensemble localement fini $C$ tel que $N_R/(\pi R^2)\to1$, où $N_R$ compte les points dans le disque centré de rayon $R$, et pour toute fonction lisse $g\ge0$ complètement monotone sur $(0,\infty)$, le manuscrit obtient

$$
E_g(C)\ \ge\ \sum_{a\in A\setminus\{0\}}g(|a|^2)=E_g(A).
$$

La complète monotonie exige $(-1)^j g^{(j)}(t)\ge0$ pour tout entier $j\ge0$ et tout $t>0$. L’énergie est la limite inférieure de la somme de $g(|x-y|^2)$ sur les paires **ordonnées** distinctes du disque, divisée par $N_R$. L’inégalité inclut $+\infty$. Pour chaque $\alpha>0$, une fonction radiale de Schwartz minore la gaussienne $e^{-\pi\alpha|x|^2}$, l’égale aux points non nuls de $A$ et a une transformée de Fourier positive ou nulle qui s’annule aux points non nuls du réseau dual. Pour $\alpha\ge1$, deux blocs de $20\times20$ et une correction infinie absolument sommable assurent les contacts. Le mélange positif porte ensuite sur les **inégalités d’énergie**. [M1, p. 1, théorème 1.1, p. 2, théorème 1.2 et p. 4, construction](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.pdf)

**M2 · Des gaussiennes aux interactions à longue portée.** Le théorème 1.1 établit le même minimum avec une autre interpolation, à 168 coordonnées par bloc fini. Le lemme 8.2 exprime une différence d’énergies périodiques par une intégrale de différences d’énergies de noyaux de chaleur, avec un poids positif. Au paramètre $s=0$, l’interaction est $-\log r$. Pour $0<s<2$, c’est $r^{-s}$. Pour tout entier $n\ge1$, les $n^2$ classes de $A/(nA)$ minimisent l’énergie périodique renormalisée parmi les configurations de $n^2$ points distincts sur ce tore. Dans le plan, $A$ minimise $W_s$ sur les configurations de densité un. Avec le fond neutralisant uniforme du manuscrit, le minimum thermodynamique par particule vaut $W_s(A)/\kappa_s$, où $\kappa_0=2\pi$ et $\kappa_s=4\pi$ pour $0<s<2$. La renormalisation est essentielle pour cette comparaison à longue portée. [M2, p. 2, théorème 1.1, p. 13, § 3, p. 39 et p. 41, corollaire 8.1 et lemme 8.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026/paper.pdf)

**M3 · La densité d’empilement certifiée par Fourier.** Il existe une fonction radiale réelle de Schwartz $f$ sur le plan telle que $\widehat f(0)=1$, $f(0)=2/\sqrt{3}$, $\widehat f(\xi)\ge0$ partout et $f(x)\le0$ pour $|x|\ge1$. Pour des disques de rayon $1/2$, la borne de Cohn–Elkies sur la densité supérieure de l’aire couverte vaut donc $(\pi/4)(2/\sqrt{3})=\pi/(2\sqrt{3})$, soit environ $0{,}906900$. Cette majoration vaut pour tout empilement et le réseau triangulaire l’atteint. La classification des cas d’égalité établie ici porte sur les empilements **périodiques**, qui sont triangulaires à isométrie près. [M3, p. 3, théorème 1.1 et p. 24, corollaire 5.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-sharp-Fourier-certificate-for-planar-circle-packing-September-23-2026/paper.pdf)

**M4 · Une preuve directe pour Coulomb et sa conséquence sur la sphère.** Pour tout champ admissible $E$ sans rotationnel, de divergence $2\pi(\sum_{p\in\Lambda}\delta_p-1)$, les charges étant simples, localement finies et de densité supérieure centrée bornée, le manuscrit établit $W(E)\ge W(E_\triangle)$ pour toute famille de coupures spatiales de (1.1). L’énergie locale retire d’abord la singularité de chaque charge, puis prend une limite supérieure par unité d’aire. La preuve directe construit un potentiel auxiliaire dans les cellules de Voronoï. Avec la formule de Bétermin et Sandier, le minimum plan détermine celui de la somme de $-\log\|y_i-y_j\|$ sur les paires ordonnées de $n$ points de la sphère unité. Quand $n\to\infty$,

$$
E_{\log}(n)=(1/2-\log 2)n^2-\tfrac n2\log n+C_{\rm BHS}n+o(n),\qquad
C_{\rm BHS}=2\log 2+\tfrac12\log(2/3)+3\log\!\bigl(\sqrt{\pi}/\Gamma(1/3)\bigr).
$$

Cette formule asymptotique détermine une valeur. La construction de configurations à $n$ points demande un autre résultat. [M4, p. 3, théorème 1.1 et p. 4, corollaire 1.3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026/paper.pdf)

## Transfert au certificat des lampes

**Fait du manuscrit.** Dans M4, pour un tore d’aire $N$ à $N$ sites distincts et des secteurs de Voronoï compatibles, le potentiel auxiliaire $H$ recolle aux frontières et possède la singularité prescrite. L’énergie exacte du potentiel $h$ est la somme des contributions calculables $J(S)$ des secteurs **plus** $\tfrac12\int|\nabla(h-H)|^2$. Le carré mesure exactement l’écart à la borne. [M4, p. 18, proposition 4.3, équation (4.11)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026/paper.pdf#page=18)

**Fait du laboratoire.** Le cercle ordonné de CYC-0032 exclut les mots qui contiennent trois lampes consécutives égales. Pour chaque mot restant, $X_i=1$ indique qu’il viole la règle supplémentaire $i$. Sur un modèle, tous les $X_i$ valent zéro. Par conséquent $\sum_\omega(1-\sum_i a_iX_i(\omega))^2$ majore le nombre de modèles pour tous les coefficients $a_i$. Deux formules $U$ et $S$, à six lampes et huit règles, ont les mêmes comptes simples et doubles. Leur meilleur majorant de cette forme vaut $34/21$ dans les deux cas. Le cycle avait compté exactement zéro modèle pour $U$ et un pour $S$ en interrogeant l’intersection triple $6,7,8$. [Démonstration de CYC-0032, § 2 et 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Inférence et essai.** L’opération commune est de choisir une fonction auxiliaire, puis de conserver son erreur quadratique avec son signe. Sur les mots, chaque modèle apporte exactement un au carré. L’écart entre la somme des carrés et le nombre de modèles est donc exactement la somme des carrés sur les mots qui violent une règle. On peut enrichir la fonction auxiliaire avec deux termes qui s’annulent encore sur tout modèle. J’ai pris $Z=(X_1,\ldots,X_8,X_1X_5,X_6X_7)$ et minimisé $Q(a)=\sum_\omega(1-a\cdot Z(\omega))^2$ par élimination rationnelle sur les 20 mots du cercle.

| Témoin | Minimum avec les huit indicatrices | Minimum avec les dix indicatrices | Nombre de modèles énumérés |
|---|---:|---:|---:|
| $U$ | $34/21$ | $22/37$ | 0 |
| $S$ | $34/21$ | $1$ | 1 |

Pour vérifier le certificat de $U$, prendre $37a=(37,34,27,37,37,37,15,37,-37,-52)$. La somme des carrés de $37-37a\cdot Z$ vaut 814, d’où $Q(a)=814/37^2=22/37<1$. Pour $S$, le seuil strict explique pourquoi le résidu un laisse subsister le modèle. Calculer la matrice des dix indicatrices utilise notamment $\sum X_8(X_6X_7)$, égal à un pour $U$ et zéro pour $S$. L’enrichissement donne ainsi une autre écriture vérifiable du certificat pour $U$. Il conserve le besoin d’une information triple et n’améliore aucun coût mesuré du cycle. [Rapport de CYC-0032](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md)

## Contrôles et portée

La révision consultée est 3344da59991ed94f9ba711217b29c1d760badfa6. Les quatre PDF comptent respectivement 31, 70, 49 et 49 pages. La lecture ciblée a porté sur les énoncés, leurs conditions et les passages de preuve indiqués. Après relevé des quantificateurs, j’ai confronté les textes paginés aux extraits rendus à 200 dpi de M1 p. 1–2, M2 p. 2 et 41, M3 p. 3 et M4 p. 3–4 et 18. La contre-lecture a contrôlé le sens des inégalités, les paires ordonnées, les limites d’énergie, le domaine de $s$ et la restriction de l’unicité dans M3. J’ai recalculé en rationnels les résidus des deux témoins et contrôlé les comptes par énumération. Aucun des quatre titres ne figure dans l’index Lean fourni. Les vérificateurs d’intervalles des manuscrits n’ont pas été rejoués. Ces contrôles sont ceux d’un seul lecteur. Les preuves attendent un audit indépendant pour cette fiche. La capacité de ce choix d’indicatrices à conclure sur d’autres formules reste à étudier.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1, p. 30–31](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026/paper.pdf#page=30), [M2, p. 68–70](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026/paper.pdf#page=68), [M3, p. 48–49](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-sharp-Fourier-certificate-for-planar-circle-packing-September-23-2026/paper.pdf#page=48), [M4, p. 48–49](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Triangular-minimality-for-planar-Coulomb-renormalized-energy-September-23-2026/paper.pdf#page=48) et les passages de preuve ou d’application où les travaux interviennent. Les numéros entre crochets renvoient à la bibliographie du manuscrit indiqué.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| D. V. Widder, *Necessary and sufficient conditions for the representation of a function as a Laplace integral* | 1931 | M1 [23] · M1, lemme de représentation, p. 7, et M2, §7. Donne la représentation intégrale que les deux textes redémontrent dans les conventions requises. | à verser |
| Henry Cohn et Noam Elkies, *New upper bounds on sphere packings I* | 2003 | M3 [2] · M3, théorème 1.1 et §5. Les signes de la fonction et de sa transformée majorent la densité de tout empilement. Le §8 de l’article sert au cas d’égalité périodique. | à verser |
| Henry Cohn et Matthew de Courcy-Ireland, *The Gaussian core model in high dimensions* | 2018 | M1 [5] · M1, p. 5, et M2, §6. La comparaison d’énergie n’exige que la densité centrée. M1 en redémontre le cas à décroissance rapide. | à verser |
| OpenAI, *A sharp Fourier certificate for planar circle packing* | 2026 | M1 [17] · M1, §§3–6, et M2, §2–5. M3 fournit le procédé d’interpolation, d’inversion du système et de certification des signes adapté aux gaussiennes. | [Famille 090](#questions-et-réponses) |
| OpenAI, *Universal optimality of the triangular lattice* | 2026 | M1 [18] · M1, p. 10 et 21–22. Reprend de M2 le traitement des colonnes de queue, l’élimination et les tests de signes avec d’autres nœuds. | [Famille 090](#questions-et-réponses) |
| Mircea Petrache et Sylvia Serfaty, *Crystallization for Coulomb and Riesz interactions as a consequence of the Cohn–Kumar conjecture* | 2020 | M2 [27] · M2, §8. L’écriture du noyau par la chaleur transporte les comparaisons gaussiennes aux différences d’énergies périodiques. | à verser |
| Etienne Sandier et Sylvia Serfaty, *From the Ginzburg–Landau model to vortex lattice problems* | 2012 | M4 [17] · M4, §2. L’approximation par champs périodiques et les estimations de bord permettent de passer des tores au plan. | à verser |
| Laurent Bétermin et Etienne Sandier, *Renormalized energy and asymptotic expansion of optimal logarithmic energy on the sphere* | 2018 | M4 [1] · M4, §8. La formule de changement d’échelle et le théorème 1.5 identifient le coefficient sphérique à partir du minimum plan. | à verser |

[Liste complète des 31 travaux et de leurs emplois](../../../laboratoire/02_LITERATURE/reseau-triangulaire-energie-et-empilement-travaux-anterieurs.md).

## Liaisons

- éprouve : [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Le trio qui distingue deux cercles de six lampes]] (certifie par une somme de carrés la vacuité du premier cercle de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-090/README.md`](../../../fiches/openai-math-090/README.md)
