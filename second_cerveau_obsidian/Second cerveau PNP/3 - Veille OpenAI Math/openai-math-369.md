---
aliases:
  - "Famille 369 · Les points chauds au bord d’un domaine plan"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-369/README.md"
---

# Famille 369 · Les points chauds au bord d’un domaine plan

Statut — Appui local au certificat quadratique de CYC-0032 par une identité classique utilisée dans la preuve.  
Relevé — 2026-11-28  
Mots-clés — points chauds, problème de Neumann, noyau de Green, Schoenberg, matrice de Gram, recouvrement des clauses  
Concepts — transfert, verification, borne, decision
Repasse — 2026-12-03, GPT (repasse complète, lot 51)

## Questions et réponses

**Comment exclure une pente nulle à l’intérieur d’une plaque isolée au bord, même si son contour présente des creux ?** On considère le premier mode non constant sur une plaque plane bornée, sans trou, à bord lisse. Un point de pente nulle à l’intérieur imposerait des annulations incompatibles avec les propriétés de ce mode.

**Où sont les extrema du premier mode non constant de Neumann dans le domaine plan étudié ?** Pour un domaine borné simplement connexe à bord lisse, tous les maxima et minima globaux de chaque fonction propre réelle associée à la première valeur propre positive sont au bord.

**Comment retrouver le recouvrement de deux événements de cinq mots dont la différence symétrique en contient deux ?** La polarisation donne (5+5−2)/2 = 4 mots communs. Cette opération reconstruit les entrées de la matrice des intersections par paires.

## En mots simples

Sur une plaque isolée au bord, certains profils de chaleur s’effacent plus lentement que les autres. Pour le plus lent des profils non constants, on cherche où la pente peut s’annuler. Une pente nulle pourrait aussi se rencontrer en un point qui ne serait ni le plus chaud ni le plus froid. Pour une plaque plane sans trou à bord lisse, la preuve exclut même cette possibilité à l’intérieur.

## Ce qui a débloqué

- **Familles** — spectral, contradiction
- **Sphère de départ** — équations et dynamique
- **Transformation** — Passer de la pente en un point intérieur à des énergies construites avec les valeurs du gradient au bord.
- **Sphère d’accueil** — analyse
- **Outil** — Réaliser le noyau du bord par des distances au carré dans un espace de Hilbert. — ancrage : « Le lemme 6.1 réalise alors $D_p(s,t)$ comme le carré de la distance entre deux vecteurs d’un espace de Hilbert réel. »
- **Hypothèse qui rend l’outil applicable** — La forme associée au noyau est négative ou nulle pour les coefficients de somme nulle. — ancrage : « Cela signifie que sa forme quadratique est négative ou nulle sur tout choix fini de coefficients de somme nulle. »
- **Forme d’obstacle levé** — Écarter aussi les points où la pente s’annulerait sans donner de maximum ni de minimum. — ancrage : « Il exclut même les points-selles intérieurs où la pente s’annulerait sans donner d’extrémum. »
- **Ce que l’outil ne donne pas** — Dans le transfert aux événements, toutes les distances par paires peuvent être identiques pour deux décisions différentes.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Où se trouvent les points les plus chauds et les plus froids ?

**Fait du manuscrit.** Imaginons une plaque plane isolée sur son bord. Le premier mode non constant de la chaleur est un profil qui s’efface le plus lentement. M1, unique manuscrit de la famille, montre que tous les maxima et minima globaux d’un tel profil se trouvent au bord. Il exclut même les points-selles intérieurs où la pente s’annulerait sans donner d’extrémum.

Plus précisément, soit $\Omega$ un ouvert non vide, borné, simplement connexe de $\mathbb R^2$, de bord $C^\infty$. Pour **toute** fonction propre réelle non nulle $u$ du laplacien de Neumann associée à sa **première valeur propre strictement positive**, et pour **tout** $x\in\Omega$, on a $\nabla u(x)\ne0$. En particulier, $\min_{\partial\Omega}u<u(x)<\max_{\partial\Omega}u$. La valeur propre peut être multiple et le domaine peut être non convexe ou dépourvu de symétrie. Les données sont continues, sans taille d’encodage ni coût algorithmique spécifiés. [M1, p. 1, théorème 1.1 et (1.2)]. [Manuscrit du 24 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strict-hot-spots-and-absence-of-interior-critical-points-on-smooth-simply-connected-planar-domains-September-24-2026/main.pdf)

**Un outil dans la preuve.** Après passage au disque unité, M1 associe à chaque point intérieur $p$ une fonction $D_p$ de deux points du bord. Le théorème 5.1 s’applique plus généralement à tout potentiel $a$ positif ou nul, essentiellement borné sur le disque, pour lequel l’intégrale de $a|\psi|^2$ est majorée par $d$ fois celle de $|\nabla\psi|^2$, avec un même $0<d<1$ pour toute fonction test $\psi\in H^1_0$ du disque. Le noyau obtenu est conditionnellement négatif. Cela signifie que sa forme quadratique est négative ou nulle sur tout choix fini de coefficients de somme nulle. Le lemme 6.1 réalise alors $D_p(s,t)$ comme le carré de la distance entre deux vecteurs d’un espace de Hilbert réel. Pour construire leurs produits scalaires, il fixe un point de référence et utilise l’identité de polarisation ci-dessous. Dans M1, les coordonnées de ces vecteurs multiplient la trace du gradient au bord. Un point critique intérieur annulerait la somme de leurs énergies, toutes positives ou nulles. L’auteur en tire une contradiction avec la borne de multiplicité ou avec l’unicité au bord, selon le cas. [M1, p. 12, théorème 5.1] [M1, p. 17–19, lemme 6.1, (6.2) et conclusion].

## Que retrouve-t-on sur les lampes du cycle 32 ?

**Fait du laboratoire.** Sur un cercle de $n\ge5$ lampes d’ordre fourni, $W$ est l’ensemble des mots sans trois voisines consécutives de même valeur, y compris à travers la fermeture du cercle. Pour chacune des $t$ clauses supplémentaires sur trois lampes distinctes, $E_i\subseteq W$ regroupe les mots qui l’enfreignent. Le cycle compte $N=|W|$, les tailles $b_i=|E_i|$ et les intersections $G_{ij}=|E_i\cap E_j|$. Son certificat de couverture approche le vecteur constant $\mathbf1$ par une combinaison des indicatrices des événements. Pour tout choix de coefficients rationnels, le carré de l’erreur majore le nombre de solutions, car chaque mot qui échappe à tous les événements contribue exactement un. Une erreur quadratique totale strictement inférieure à un certifie donc l’absence de solution. [Démonstration de CYC-0032, § 1–2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md)

**Inférence de transfert.** Pour deux ensembles $A,B\subseteq W$, comptons les mots qui appartiennent à un seul des deux. Leur nombre $D(A,B)=|A\mathbin{\triangle}B|$ est le carré de la distance euclidienne entre leurs indicatrices, puisque chaque coordonnée différente contribue un. Prenons l’ensemble vide pour point de référence. La formule de Gram du lemme 6.1 donne exactement

$$
\frac{D(A,\varnothing)+D(B,\varnothing)-D(A,B)}{2}
= |A\cap B|.
$$

En prenant $A,B$ parmi les événements et $W$, on retrouve ainsi toute la matrice $G$, le vecteur $b$ et $N$. Le meilleur résidu du cycle est le carré de la distance de $\mathbf1$ à l’espace engendré par les indicatrices. Cette lecture montre que $G$ est positive semi-définie, même quand deux clauses ont le même événement. Le coût dépend encore de l’obtention des comptes. Le cycle les calcule par parcours du cercle. L’identité de Schoenberg employée dans M1 explique ici une étape du certificat déjà établi.

**Contre-épreuve.** J’ai énuméré les 64 mots de six bits pour chacune des deux instances du § 4 et retrouvé les 20 mots du cercle pur. Dans les deux cas, $b_1=b_5=5$ et $D(E_1,E_5)=2$ donnent $G_{15}=(5+5-2)/2=4$. La matrice des distances entre les huit événements, l’ensemble vide et $W$ est identique dans U et S. La résolution exacte de $Ga=b$ redonne le même résidu minimal $N-a^{\mathsf T}b=34/21$ dans les deux cas. Pourtant les événements 6, 7 et 8 ont un mot commun dans U et aucun dans S. L’énumération donne zéro solution dans U et une dans S, `001001`. Les distances par paires laissent donc ouverte précisément l’intersection triple dont dépend la décision. [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Témoins du cycle et comptage du trio]]

**Verdict.** La construction de Gram de M1 restitue le certificat de CYC-0032 à partir des différences entre événements. Le témoin montre la limite exacte de cet appui aux paires. La question générale de P contre NP reste ouverte.

**Contrôles et portée.** Lecture ciblée du texte paginé, notamment des p. 1–6, 12 et 17–19, et vérification visuelle des p. 1, 12 et 18. J’ai contrôlé les deux inégalités strictes des points chauds, la condition sur $d$, le facteur $1/2$ de la polarisation et les résultats finis ci-dessus. L’index de formalisation fourni ne contient aucune entrée pour ce manuscrit. Le contrôle est celui d’un lecteur unique, sans compilation Lean, reproduction intégrale de la preuve analytique ni audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les emprunts des §§ 2 à 6. Les notices précisent aussi les arguments que M1 redémontre. [Manuscrit et références](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strict-hot-spots-and-absence-of-interior-critical-points-on-smooth-simply-connected-planar-domains-September-24-2026/main.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Jonathan Rohleder, *A new approach to the hot spots conjecture* | 2021 | M1 [Roh21] · Le principe variationnel sur les champs tangents caractérise le premier mode et son cas d’égalité (prop. 3.1). | à verser |
| Jonathan Rohleder, *A variational approach to the hot spots conjecture* | 2024 | M1 [Roh24] · Reprise du même principe dans l’exposé variationnel cité à la prop. 3.1. | à verser |
| Leonid Friedlander, *Some inequalities between Dirichlet and Neumann eigenvalues* | 1991 | M1 [Fri91] · Comparaison des valeurs propres de Dirichlet et de Neumann au premier mode (§ 2). | à verser |
| N. Filonov, *On an inequality between Dirichlet and Neumann eigenvalues for the Laplace operator* | 2005 | M1 [Fil05] · La preuve reprend l’onde plane pour l’inégalité stricte, puis le prolongement par zéro pour l’unicité près du bord. | à verser |
| R. E. Showalter, *Hilbert Space Methods for Partial Differential Equations* | 1994 | M1 [Sho94] · Les théorèmes de régularité du chapitre III donnent deux dérivées dans le carré intégrable aux solutions auxiliaires. | à verser |
| Christian Pommerenke, *Boundary Behaviour of Conformal Maps* | 1992 | M1 [Pom92] · Régularité jusqu’au bord de la représentation conforme par le disque (lem. 2.2, construction redonnée). | à verser |
| N. S. Nadirashvili, *Multiple eigenvalues of the Laplace operator* | 1988 | M1 [Nad88] · Le théorème 3 borne la multiplicité réelle du premier mode positif (prop. 2.5, preuve incluse). | à verser |
| Rodrigo Bañuelos et Krzysztof Burdzy, *On the “hot spots” conjecture of J. Rauch* | 1999 | M1 [BB99] · La prop. 2.5 est aussi citée pour la borne de multiplicité au § 2. | à verser |
| Scott McCullough, *Carathéodory interpolation kernels* | 1992 | M1 [McC92] · Origine du critère matriciel sur les inverses terme à terme qui guide la construction du noyau. | à verser |
| Scott McCullough, *The local de Branges–Rovnyak construction and complete Nevanlinna–Pick kernels* | 1994 | M1 [McC94] · Forme inertielle du critère des noyaux de Pick reprise comme modèle algébrique au § 4. | à verser |
| Peter Quiggin, *For which reproducing kernel Hilbert spaces is Pick’s theorem true?* | 1993 | M1 [Qui93] · Caractérisation des noyaux de Pick dont provient la condition sur la matrice des inverses. | à verser |
| Peter Philip Quiggin, *Generalisations of Pick’s Theorem to Reproducing Kernel Hilbert Spaces* | 1994 | M1 [Qui94] · Le § 2.2 traite les noyaux de Green en dimension un et fournit le modèle de la condition réciproque. | à verser |
| Jim Agler et John E. McCarthy, *Complete Nevanlinna–Pick kernels* | 2000 | M1 [AM00] · Le cor. 1.12 explicite le critère pour les noyaux définis positifs à entrées non nulles. Le manuscrit établit son propre cas singulier. | à verser |
| Feng Qi, Xiao-Jing Zhang et Wen-Hui Li, *Lévy–Khintchine representations of the weighted geometric mean and the logarithmic mean* | 2014 | M1 [QZL14] · La représentation de la moyenne logarithmique donne l’intégrale scalaire redémontrée au § 4. | à verser |
| I. J. Schoenberg, *Metric spaces and positive definite functions* | 1938 | M1 [Sch38] · Le lem. 6.1 réalise le noyau conditionnellement négatif par des distances au carré dans un espace de Hilbert. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-369/README.md`](../../../fiches/openai-math-369/README.md)
