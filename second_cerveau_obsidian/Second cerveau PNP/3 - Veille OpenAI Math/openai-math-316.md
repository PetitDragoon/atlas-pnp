---
aliases:
  - "Famille 316 · Quelles classes d’homologie proviennent de la sphère ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-316/README.md"
---

# Famille 316 · Quelles classes d’homologie proviennent de la sphère ?

Statut — Appui de méthode à la vérification du quotient affine de CYC-0009, déjà établi dans le laboratoire.  
Relevé — 2026-11-28  
Mots-clés — conjecture de Curtis, homomorphisme de Hurewicz, suspension, noyau, masque affine  
Concepts — affine, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 45)

## Questions et réponses

**Comment savoir en quels degrés une application depuis une sphère peut laisser une classe d’homologie non nulle après stabilisation modulo deux ?** On suit la classe jusqu’à la dernière suspension où elle est encore non nulle. À ce stade elle est un carré, que le cône de l’application suivante contraint. Les deux cas possibles ne laissent que les degrés indiqués dans la classification.

**Quelle borne supérieure sur les degrés de l’image stable de Hurewicz donne la classification modulo deux ?** L’image en degré positif est portée par les degrés possibles de Hopf et de Kervaire. Elle est donc nulle au-delà du degré 126.

**Que perdrait le syndrome à trois variables si on supprimait sa coordonnée 111 ?** La table du monôme cubique et la table nulle auraient le même syndrome tronqué. Le témoin montre donc que cette dernière coordonnée distingue réellement deux classes.

## En mots simples

Une application peut laisser une trace que l’on suit de degré en degré. Assez loin, il n’y a plus aucune classe dans la plage où cette trace devrait arriver. Il existe donc une dernière étape où elle est visible. Sa forme à cette étape, et l’obstruction à la prolonger, limitent les degrés possibles. La borne obtenue ne suffit pas à garantir une trace dans chacun de ces degrés.

## Le résultat du manuscrit

Une application depuis une sphère transporte sa classe fondamentale vers une classe d’homologie. Quelles classes peut-on obtenir ainsi après stabilisation, en calculant modulo deux ? Le manuscrit unique M1 annonce une classification en tout degré entier $d>0$. L’application étudiée est $h_d:\pi_d^S\to H_d(Q_0S^0;\mathbb F_2)$, où $Q_0S^0$ est la composante du point de base de l’espace de lacets infini de la sphère. Le degré $d$ indexe un groupe topologique. Le manuscrit ne fixe aucune taille d’entrée informatique. [M1, p. 1, introduction]

L’image de la somme directe des $h_d$ est engendrée sur le corps à deux éléments par les images de trois classes de Hopf, en degrés $1,3,7$, et des classes d’invariant de Kervaire un qui existent, en degrés $2^{j+1}-2$ pour $j\geq1$. Avec la borne $j\leq6$ de Hill, Hopkins et Ravenel, les six degrés possibles de Kervaire sont $2,6,14,30,62,126$. Ainsi $h_d=0$ au-delà de 126 et dans tout autre degré positif extérieur aux neuf degrés listés. Cette borne laisse ouverte, à elle seule, la valeur de l’image dans un degré de la liste. [M1, p. 2, théorème 1.1 et corollaire 1.3]. [Manuscrit M1, version du 25 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Stable-Hurewicz-Image-of-the-Sphere-at-Two-September-25-2026/paper.pdf)

La preuve suit les suspensions successives d’une image non nulle. Au stade $j>d$, le degré $d+j$ est strictement compris entre $j$ et $2j$, intervalle où l’homologie considérée est nulle. Il existe donc un dernier stade non nul $e$. Sa classe est un carré. Le cône de l’application suivante fournit une opération de cohomologie non nulle qui contraint ce carré. Le cas $e\geq1$ donne un invariant de Hopf un, le cas $e=0$ un invariant de Kervaire un. [M1, p. 3–4, plan de preuve et figure 1, p. 32–35, lemme 6.1 et propositions 6.2–6.3]

## Ce qui a débloqué

- **Familles** — invariants, réduction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Ramener la recherche d’images sphériques aux opérations sur le dernier carré non nul et au calcul de filtration.
- **Sphère d’accueil** — algèbre
- **Outil** — Exploiter le dernier stade non nul et l’opération portée par le cône suivant. — ancrage : « Il existe donc un dernier stade non nul $e$. Sa classe est un carré. Le cône de l’application suivante fournit une opération de cohomologie non nulle qui contraint ce carré. »
- **Hypothèse qui rend l’outil applicable** — Au-delà du degré de départ, la classe tombe dans une plage d’homologie nulle. — ancrage : « Au stade $j>d$, le degré $d+j$ est strictement compris entre $j$ et $2j$, intervalle où l’homologie considérée est nulle. »
- **Forme d’obstacle levé** — Il fallait contraindre une classe sphérique en distinguant les deux derniers stades possibles. — ancrage : « Le cas $e\geq1$ donne un invariant de Hopf un, le cas $e=0$ un invariant de Kervaire un. »
- **Ce que l’outil ne donne pas** — La borne sur les degrés possibles ne détermine pas, à elle seule, toutes les images.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie chaque travail. [M1, références p. 36](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Stable-Hurewicz-Image-of-the-Sphere-at-Two-September-25-2026/paper.pdf#page=36)

Le tableau retient les travaux décisifs. [Relevé complet des 28 travaux](../../../laboratoire/02_LITERATURE/openai-math-316-travaux-anterieurs.md)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| J. F. Adams, *On the non-existence of elements of Hopf invariant one* | 1960 | Fixe les degrés d’invariant de Hopf un et la base de la seconde filtration. (réf. 3, p. 33) | à verser |
| William Browder, *The Kervaire invariant of framed manifolds and its generalization* | 1969 | Identifie l’invariant géométrique au couplage secondaire détecté par un carré. (réf. 5, p. 35) | à verser |
| Frederick R. Cohen, Thomas J. Lada et J. Peter May, *The Homology of Iterated Loop Spaces* | 1976 | Calcule l’homologie des espaces de lacets libres après complétion en groupe. (réf. 9, p. 5) | à verser |
| V. Giambalvo et F. P. Peterson, *A-generators for ideals in the Dickson algebra* | 2001 | Donne la transformation des idéaux d’invariants reprise pour calculer les coinvariants. (réf. 13, p. 26) | à verser |
| Michael A. Hill, Michael J. Hopkins et Douglas C. Ravenel, *On the nonexistence of elements of Kervaire invariant one* | 2016 | Borne l’indice des classes possibles et impose le degré maximal 126. (réf. 14, p. 2) | à verser |
| Nicholas J. Kuhn, *Adams filtration and generalized Hurewicz maps for infinite loopspaces* | 2018 | Relève les classes de grande filtration dans une puissance de l’idéal d’augmentation. (réf. 21, p. 34) | à verser |

## Ce qui se transpose au laboratoire

**Fait de M1.** Pour la suspension d’homologie de $QS^n$ vers $QS^{n+1}$, avec $n\geq1$, et pour celle de $Q_0S^0$ vers $QS^1$, le noyau en dimension positive est exactement le sous-espace des décomposables, engendré par les produits de classes de degrés positifs. Le lemme vérifie deux points séparément. La suspension annule ces produits et les images des générateurs restants sont linéairement indépendantes dans la cible entière. Projeter aussi la cible sur ses indécomposables effacerait certains carrés non nuls et fausserait le second contrôle. [M1, p. 12–13, lemme 2.8 et précision suivant sa preuve]

**Fait de CYC-0009.** Pour une table $t$ de $N=2^n$ bits, le cycle interpole l’unique fonction affine $a_t$ qui coïncide avec $t$ aux $n+1$ adresses $0,e_1,\ldots,e_n$. Le syndrome $Q(t)$ consigne les bits de $t+a_t$ aux autres adresses. Deux tables ont le même syndrome exactement quand leur différence est affine. [Rapport de CYC-0009, section « Ce qui est démontré à toute longueur »](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009.md)

**Inférence de transfert.** Le double contrôle du lemme 2.8 fournit ici un certificat élémentaire de fidélité du syndrome. D’abord $Q(a)=0$ pour tout masque affine $a$. Ensuite, pour chaque adresse $u$ hors des pivots, la table indicatrice de $u$ vaut zéro à tous les pivots. Son image par $Q$ est donc le vecteur unité à l’adresse $u$. Ces images sont indépendantes et toute table se décompose en son interpolant et une somme de ces indicatrices. Le noyau de $Q$ est ainsi exactement l’espace des masques. Ce raisonnement réutilise le contrôle d’indépendance dans la cible entière, sans hypothèse topologique sur les tables.

**Épreuve finie et limite.** Pour $n=3$, j’ai calculé les syndromes des 256 tables. Les quatre coordonnées résiduelles donnent 16 syndromes de 16 tables chacun. Omettre la coordonnée $111$ confondrait la table nulle avec $x_1x_2x_3$, dont le syndrome est $(0,0,0,1)$ dans l’ordre lexicographique. Le calcul porte sur toutes les tables. Pour la distribution des petits circuits, chaque syndrome reçoit un poids qui dépend du nombre de fonctions de taille bornée dans sa fibre. Le certificat de noyau ne calcule pas ce poids ni l’avantage d’un circuit qui essaie de distinguer les distributions.

**Verdict.** La technique du lemme 2.8 justifie une étape déjà acquise de CYC-0009 et donne un contrôle concret en cas de coordonnée omise. L’obligation asymptotique sur les tests de taille $nN$ reste ouverte.

**Contrôles de lecture.** J’ai confronté le texte paginé aux images originales des pages 2 et 12, suivi la distinction des deux stades aux pages 32–35 et recalculé les six degrés de Kervaire. La contre-lecture a porté sur la condition d’existence, le sens de la borne de support et le choix de la cible dans le lemme 2.8. L’index de formalisation fourni ne comporte pas d’entrée au titre de M1. Ce relevé et le calcul fini viennent d’un seul lecteur, sans compilation Lean ni audit indépendant de la preuve topologique.

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-316/README.md`](../../../fiches/openai-math-316/README.md)
