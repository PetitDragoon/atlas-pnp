---
aliases:
  - "Famille 346 · Quelle dimension les singularités d’une surface stationnaire peuvent-elles atteindre ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-346/README.md"
---

# Famille 346 · Quelle dimension les singularités d’une surface stationnaire peuvent-elles atteindre ?

Statut — Lecture ciblée de deux prépublications. Appui méthodologique local au cycle 30.

Relevé — 2026-11-28

Mots-clés — varifold stationnaire, singularité, mesure de Hausdorff, symétries de translation, tore fini

Concepts — borne, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 48)

## Questions et réponses

**Jusqu’à quelle dimension les points où des nappes ne forment pas une seule surface lisse peuvent-ils s’accumuler si l’aire est stationnaire ?** Dans l’espace euclidien, le premier manuscrit borne cette dimension par celle de la surface diminuée de un. Deux plans sécants atteignent cette borne. Le second manuscrit établit que le lieu singulier est de mesure nulle dans la dimension de la surface.

**Quelle borne de dimension des singularités est atteinte par deux plans sécants ?** Deux m-plans se coupant en un (m−1)-plan réalisent la borne m−1 pour la dimension de Hausdorff du lieu singulier d’un varifold intégral stationnaire.

**Pourquoi les translations suivant deux vecteurs indépendants suffisent-elles sur le tore du cycle 30 ?** Ces vecteurs engendrent tout le plan sur le corps fini. Les égalités de coordonnées transportées le long de leurs pas s’étendent donc à tous les sommets.

## En mots simples

Deux plans qui se coupent le long d’une droite donnent une surface dont l’aire est stationnaire. La droite de croisement ne contribue pas à l’aire, mais cela ne suffit pas à déterminer sa dimension. Pour obtenir une borne valable dans toutes les dimensions, on suppose que les points singuliers occupent trop de place. À très petite échelle, leur répartition impose alors des symétries dans plusieurs directions indépendantes. Cette contrainte entre dans la preuve de la borne, que le croisement de deux plans atteint.

## Ce qui a débloqué

- **Familles** — contradiction, compacité et limite
- **Sphère de départ** — géométrie et topologie (varifolds stationnaires)
- **Transformation** — Une concentration de points singuliers de trop grande dimension se traduit après passage à la limite par des centres de symétrie qui ne tiennent pas dans un plan plus petit.
- **Sphère d’accueil** — analyse (mesures limites et densités)
- **Outil** — Recouvrement du sous-espace supposé contenir les centres pour majorer la masse de la mesure limite. — ancrage : « Si ses centres appartenaient à un sous-espace de dimension au plus $m-1$, un recouvrement par $O(r^{-(m-1)})$ boules donnerait une masse totale au plus $C' r^{s-m+1}$, qui tend vers zéro. »
- **Hypothèse qui rend l’outil applicable** — Sous l’hypothèse de dimension excessive, la mesure limite est non nulle et satisfait une borne de croissance d’exposant supérieur à la dimension à exclure. — ancrage : « Sous l’hypothèse de contradiction $m-1<s<\dim_{\mathrm H}(\mathrm{Sing}\,V)$, la première réduction produit une mesure limite non nulle $\lambda$ à support borné telle que $\lambda(B_r(x))\leq Cr^s$. »
- **Forme d’obstacle levé** — Une mesure nulle dans la dimension de la surface ne suffisait pas à exclure les dimensions intermédiaires. — ancrage : « La seule nullité de la mesure en dimension $m$ laisserait ouverte la possibilité d’une dimension strictement comprise entre $m-1$ et $m$. »
- **Ce que l’outil ne donne pas** — Dans le rapprochement avec le tore, composer les translations donne la constance sur chaque classe. La séparation de classes distinctes demande encore un témoin.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Deux plans qui se croisent

Deux plans de l’espace qui se coupent suivant une droite donnent un exemple de surface stationnaire. Chaque plan a une aire dont la variation au premier ordre est nulle pour toute déformation à support compact. Cette propriété se conserve quand on additionne les deux plans. Sur la droite d’intersection, aucun voisinage de la surface ne ressemble à une seule nappe lisse. La droite a une aire nulle, mais elle a bien une dimension, égale à un. Les deux manuscrits généralisent les deux observations de cet exemple. [M1, p. 1 et 34](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Codimension-One-Bound-for-the-Singular-Set-of-a-Stationary-Integral-Varifold-October-5-2026/varifold-singular-dimension.pdf)

## Ce que démontrent les manuscrits

**M2, 23 septembre 2026.** Soient deux entiers $m,n\geq 1$, un ouvert de $\mathbb R^{m+n}$ et un varifold intégral stationnaire $V$ de dimension $m$ dans cet ouvert. Le varifold décrit un ensemble rectifiable pondéré par des multiplicités entières positives. Un point du support est régulier si, dans tout un voisinage de ce point, $V$ coïncide avec une seule sous-variété minimale, lisse et plongée, comptée un nombre entier constant de fois. L’ensemble des autres points vérifie $\mathcal H^m(\mathrm{Sing}\,V)=0$. Le corollaire établit la même nullité sur toute sphère ronde entière de rayon positif pour les variations tangentes à la sphère. Dans la preuve euclidienne, une estimation signée compare la masse projetée à l’inclinaison des plans tangents. L’induction porte sur la multiplicité de référence entière. [M2, p. 2, théorème 1.1 et corollaire 1.2, p. 3–4 et 17, théorème 3.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Almost-everywhere-regularity-of-stationary-integral-varifolds-September-23-2026/paper.pdf)

**M1, 5 octobre 2026.** Sous les mêmes hypothèses euclidiennes, $\dim_{\mathrm H}(\mathrm{Sing}\,V)\leq m-1$. Deux $m$-plans distincts se coupant suivant un $(m-1)$-plan atteignent l’égalité. La codimension ambiante $n$ est arbitraire. La stationnarité suffit, sans hypothèse de minimisation, de stabilité ou de borne supérieure sur la multiplicité. M1 reprend de M2 l’estimation signée et des estimations locales d’approximation et de fréquence. La seule nullité de la mesure en dimension $m$ laisserait ouverte la possibilité d’une dimension strictement comprise entre $m-1$ et $m$. Les paramètres $m,n$ sont des dimensions géométriques. Aucun des deux théorèmes ne prend en entrée une formule propositionnelle de longueur donnée. [M1, p. 1, théorème 1.1, p. 2–3, p. 8, théorème 3.2, et p. 33–34](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Codimension-One-Bound-for-the-Singular-Set-of-a-Stationary-Integral-Varifold-October-5-2026/varifold-singular-dimension.pdf)

## Pourquoi deux directions réunissent les variables du tore

**Passage de M1.** Sous l’hypothèse de contradiction $m-1<s<\dim_{\mathrm H}(\mathrm{Sing}\,V)$, la première réduction produit une mesure limite non nulle $\lambda$ à support borné telle que $\lambda(B_r(x))\leq Cr^s$. Si ses centres appartenaient à un sous-espace de dimension au plus $m-1$, un recouvrement par $O(r^{-(m-1)})$ boules donnerait une masse totale au plus $C' r^{s-m+1}$, qui tend vers zéro. Il y a donc au moins $m$ directions indépendantes. Pour chaque centre $z$, le cône tangent est invariant par les translations de toute la droite $\mathbb Rz$, propriété obtenue en composant des dilatations centrées en zéro et en $z$. Composer ensuite ces translations donne l’invariance le long du $m$-plan qu’engendrent les directions choisies. [M1, p. 4–6, preuve de la proposition 2.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Codimension-One-Bound-for-the-Singular-Set-of-a-Stationary-Integral-Varifold-October-5-2026/varifold-singular-dimension.pdf)

**Fait du laboratoire.** Dans la famille de 3-CNF du cycle 30, les variables auxiliaires sont indexées par $H=\mathbb F_p^2$, pour $p$ premier impair. Chaque couche conservée par le détecteur impose l’égalité des coordonnées du noyau de la matrice d’incidence entre $x$ et $x+v$, où $v$ est le pas de cette couche. Les égalités se composent. Si $U$ est le sous-espace engendré par les pas conservés, tout vecteur du noyau prend donc une valeur constante sur chaque classe $x+U$. La réciproque exige une preuve propre à la matrice du cycle. L’indicatrice d’une classe, prolongée par zéro à l’extérieur du tore, appartient au noyau et distingue cette classe des autres. Ainsi le tore entier est proposé exactement quand $U$ a rang deux. [Démonstration du cycle 30](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0030.md) · [Rapport et limites du détecteur](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md)

**Transfert et calcul.** L’étape commune consiste à exclure que les symétries observées tiennent dans un sous-espace trop petit, puis à composer les translations. Dans le plan fini, le recouvrement géométrique est remplacé par un compte exact. Une droite vectorielle contient $p-1$ pas non nuls. Dès que $p$ pas non nuls distincts subsistent, deux sont indépendants. En dessous de ce seuil, deux pas peuvent déjà suffire si leurs directions diffèrent. Sur le témoin $p=11$, j’ai parcouru les orbites des 121 points en ajoutant les huit pas $(1,0),\ldots,(8,0)$ modulo 11. Ils donnent onze orbites de onze points. En rétablissant $(0,1)$ et $(0,2)$, le même parcours trouve une orbite de 121 points. Les huit pas du premier essai représentent huit vecteurs, mais une seule direction indépendante. [Seuil uniforme et distinction entre les quantificateurs](../../../laboratoire/01_PROBLEM/cycle-0030/seuil-directions.md) · [Construction des pas du témoin](../../../laboratoire/07_EXPERIMENTS/CYC-0030/directions.py)

**Verdict.** M1 éclaire une étape déjà démontrée de CYC-0030, le passage des translations disponibles aux classes du tore. La preuve que les clauses fournissent ces translations, la séparation des classes par leurs indicatrices et le coût de la découverte reposent sur les pièces du cycle. Le rapprochement n’apporte aucune borne de complexité pour SAT général.

**Portée des contrôles.** Lecture ciblée des textes paginés et contrôle sur les images des deux énoncés principaux et de l’argument de recouvrement de M1, p. 5. La contre-lecture a porté sur la distinction entre mesure et dimension, sur l’exposant strictement positif $s-m+1$ et sur le seuil suffisant pour toute attribution des pas. Le calcul fini vérifie les orbites des pas publiés, sans rejouer l’extraction depuis la CNF. L’index Lean de la révision `3344da59991ed94f9ba711217b29c1d760badfa6` ne répertorie aucun des deux manuscrits. Cette lecture par un seul lecteur ne constitue ni une compilation locale ni un audit indépendant des preuves analytiques.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1 et M2 et les passages où chaque manuscrit emploie les travaux cités. Le tableau reprend les appuis décisifs parmi les 20 travaux du [relevé complet](../../../laboratoire/02_LITERATURE/singularites-des-varifolds-stationnaires-travaux-anterieurs.md). [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Codimension-One-Bound-for-the-Singular-Set-of-a-Stationary-Integral-Varifold-October-5-2026/varifold-singular-dimension.pdf) · [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Almost-everywhere-regularity-of-stationary-integral-varifolds-September-23-2026/paper.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| OpenAI, *Almost-everywhere regularity of stationary integral varifolds* | 2026 | Fournit l’excès signé et les estimations locales d’approximation et de fréquence. (M1, p. 8, 24 et 30, réf. 19) | [[3 - Veille OpenAI Math/openai-math-346\|Famille 346]] |
| Pertti Mattila, *Geometry of Sets and Measures in Euclidean Spaces: Fractals and Rectifiability* | 1995 | Extrait un compact de mesure positive portant l’estimation de croissance nécessaire. (M1, p. 5, réf. 16) | à verser |
| William K. Allard, *On the first variation of a varifold* | 1972 | M1 emploie la compacité intégrale et la semi-continuité de la densité. M2 utilise la régularité locale en multiplicité un. (M1, p. 4, réf. 1 · M2, p. 2, réf. 1) | à verser |
| A. P. Calderón et A. Zygmund, *On the existence of certain singular integrals* | 1952 | Contrôle le potentiel localisé par décomposition et annulation. (M2, p. 8, réf. 7) | à verser |
| Camillo De Lellis et Emanuele Spadaro, *Regularity of area minimizing currents III: blow-up* | 2016 | Fournit le calcul de fréquence localisée sur une variété centrale. (M2, p. 65, réf. 10) | à verser |
| OpenAI, *The Solomon–Yau least-volume theorem* | 2026 | Fournit le calcul de première variation du cône adapté au corollaire sur la sphère. (M2, p. 76, réf. 17) | [[3 - Veille OpenAI Math/openai-math-349\|Famille 349]] |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-346/README.md`](../../../fiches/openai-math-346/README.md)
