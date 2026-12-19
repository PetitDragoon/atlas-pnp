---
aliases:
  - "Famille 049 · Quand une cinquième variable permet de redresser une coordonnée"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-049/README.md"
---

# Famille 049 · Quand une cinquième variable permet de redresser une coordonnée

Statut — Aucun appui établi aux conclusions du laboratoire sur P contre NP.  
Relevé — 2026-11-28  
Mots-clés — coordonnées polynomiales, stabilisation, fibre, conjecture d’Abhyankar–Sathaye  
Concepts — modele, transfert, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 20)

## Questions et réponses

**Si chaque fibre a des coordonnées, peut-on choisir des coordonnées polynomiales sur tout l’espace qui redressent ces fibres ?** Dans M1, toutes les fibres sont des espaces affines de dimension trois et le polynôme devient une coordonnée seulement après l’ajout d’une variable. Dans M2, la fibre zéro est un espace affine mais un point critique sur une autre fibre subsiste après tout ajout de variables.

**Pourquoi une fibre zéro isomorphe à l’espace affine de dimension trois ne suffit-elle pas à faire du polynôme une coordonnée ?** Dans M2, les quatre dérivées partielles s’annulent sur la fibre de valeur −1 au point (2,0,−1/2,1/2). Ce point critique interdit un changement polynomial inversible ayant F pour coordonnée.

**L’exemple de M1 se restreint-il directement à un circuit entre bits ?** Sur l’entrée binaire (0,1,0,0), le calcul donne Q=1 puis f=−2. La sortie sort du domaine booléen.

## En mots simples

On peut décrire tous les points d’une fibre au moyen de trois coordonnées. Cela laisse ouverte la possibilité d’un changement de variables réversible sur tout l’espace. Pour un premier polynôme, l’ajout d’une direction libre permet le changement impossible au départ. Pour un second, une autre fibre contient un point où toutes les dérivées s’annulent et cet obstacle persiste quelle que soit la dimension ajoutée.

## Ce qui a débloqué

- **Familles** — construction, contradiction
- **Sphère de départ** — géométrie et topologie
- **Transformation** — M1 construit le changement à cinq variables et teste les poids en quatre variables. M2 cherche sur une autre fibre le point critique invisible sur la fibre zéro.
- **Sphère d’accueil** — algèbre
- **Outil** — Dans M1, exclure par le poids la dérivation qu’imposeraient des coordonnées en quatre variables. — ancrage : « En quatre variables, l’existence d’un tel changement imposerait sur un anneau auxiliaire une dérivation dont ils excluent l’existence par un calcul de poids. »
- **Hypothèse qui rend l’outil applicable** — Dans M2, l’annulation de toutes les dérivées en un point rend impossible une matrice de changement de variables inversible. — ancrage : « Si $F$ était une coordonnée, la matrice jacobienne du changement de variables aurait une ligne nulle en $P$, en contradiction avec l’existence de son inverse. »
- **Forme d’obstacle levé** — Distinguer les coordonnées propres aux fibres du changement de variables sur l’espace ambiant. — ancrage : « On peut donner trois coordonnées à une fibre sans pour autant savoir redresser son inclusion dans l’espace à quatre dimensions. »
- **Ce que l’outil ne donne pas** — Le second exemple commence en dimension ambiante quatre.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de chacun des deux manuscrits et les passages où les auteurs emploient ces travaux. Les repères entre crochets renvoient à la numérotation des sources. [M1, p. 13–14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-stable-coordinate-that-is-not-a-coordinate-in-four-variables-October-5-2026/stable-coordinate-four-variables.pdf#page=13) et [M2, p. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-explicit-noncoordinate-polynomial-with-affine-three-space-zero-fibre-September-24-2026/paper.pdf#page=6)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Jérémy Blanc et Immanuel van Santen, *Embeddings of affine spaces into quadrics* | 2019 | M1 [2] · Description de la quadrique auxiliaire comme quotient par le tore diagonal (p. 9). | à verser |
| Michel Brion, *On linearization of line bundles* | 2015 | M1 [3] · Normalisation d’une linéarisation de fibré en droites (p. 11). | à verser |
| Amartya Kumar Dutta et Animesh Lahiri, *On residual and stable coordinates* | 2021 | M1 [4] · Décalage exponentiel dans l’automorphisme à cinq variables (p. 5). | à verser |
| Eric Edo et Stéphane Vénéreau, *Length 2 variables of A[x,y] and transfer* | 2001 | M1 [5] · Transfert d’une coordonnée lorsque la perturbation est divisible par le paramètre (p. 5). | à verser |
| Shulim Kaliman et Leonid Makar-Limanov, *AK-invariant of affine domains* | 2007 | M1 [7] · Dérivation dominante pour la filtration et propriétés des dérivations localement nilpotentes (p. 6 et 11). | à verser |
| Shulim Kaliman et Mikhail Zaidenberg, *Affine modifications and affine hypersurfaces with a very transitive automorphism group* | 1999 | M1 [8] · Modification affine donnant les morceaux homogènes de l’anneau auxiliaire (p. 7). | à verser |
| OpenAI, *An explicit failure of complex affine-space cancellation* | 2026 | M1 [11] · Construction graduée sur une quadrique et relèvement sur son fibré en droites, adaptés au nouveau polynôme (p. 3, 6 et 9). | [[3 - Veille OpenAI Math/openai-math-047\|Famille 047]] |
| Vladimir Shpilrain et Jie-Tai Yu, *Affine varieties with equivalent cylinders* | 2002 | M1 [12] · Cas positifs en petite dimension, utilisés pour situer la première dimension possible (p. 1–2). | à verser |
| S. Maubach, *Triangular monomial derivations on k[X1,X2,X3,X4] have kernel generated by at most four elements* | 2000 | M2 [9] · Invariants du noyau d’une dérivation triangulaire à l’origine du choix des polynômes auxiliaires (p. 2). | à verser |
| V. Shpilrain et J.-T. Yu, *Embeddings of hypersurfaces in affine spaces* | 2001 | M2 [12] · Un point critique ambiant exclut que le polynôme soit une coordonnée (p. 5). | à verser |

## Ce que démontrent les deux manuscrits

Une **coordonnée** est un polynôme que l’on peut prendre comme première variable d’un changement de variables polynomial dont l’inverse est lui aussi polynomial. Sa **fibre** de valeur $\lambda$ est l’ensemble défini par l’équation $f=\lambda$. On peut donner trois coordonnées à une fibre sans pour autant savoir redresser son inclusion dans l’espace à quatre dimensions. Les deux manuscrits montrent cette distinction sur deux polynômes différents.

**M1 · Toutes les fibres sont des espaces affines.** Dans $R=\mathbb C[x_1,x_2,x_3,x_4]$, posons

$$
Q=x_2^2-x_4^2+x_1x_3,\qquad
f=x_1-2Q\bigl(Q(x_2+x_4)+x_1x_4\bigr).
$$

Ce polynôme de degré cinq échappe à tout changement de coordonnées de $R$ qui l’enverrait sur $x_1$. Dès qu’on ajoute une seule indéterminée indépendante $w$, un automorphisme de $R[w]$ l’envoie sur $x_1$. Pour **chaque** $\lambda\in\mathbb C$, la fibre est isomorphe à l’espace affine complexe de dimension trois, et aucun automorphisme de l’espace ambiant de dimension quatre ne l’envoie sur un hyperplan de coordonnée. Les auteurs construisent le changement en cinq variables. En quatre variables, l’existence d’un tel changement imposerait sur un anneau auxiliaire une dérivation dont ils excluent l’existence par un calcul de poids. [M1, p. 1, théorème 1.1 et corollaire 1.2, p. 4–5, proposition 2.2, p. 13, fin de la preuve]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-stable-coordinate-that-is-not-a-coordinate-in-four-variables-October-5-2026/stable-coordinate-four-variables.pdf)

**M2 · Un point critique sur une autre fibre.** Pour un autre polynôme explicite $F\in\mathbb C[h,u,v,w]$, l’anneau quotient par $(F)$ est un anneau de polynômes en trois variables sur $\mathbb C$. L’annexe donne les applications polynomiales inverses qui paramètrent toute la fibre zéro. Or les quatre dérivées partielles de $F$ s’annulent au point $P=(2,0,-1/2,1/2)$, situé sur la fibre $F=-1$. Si $F$ était une coordonnée, la matrice jacobienne du changement de variables aurait une ligne nulle en $P$, en contradiction avec l’existence de son inverse. L’ajout de variables indépendantes conserve le point critique en prolongeant $P$ par des zéros. Pour chaque entier $n\geq 4$, le même $F$ fournit donc une fibre zéro isomorphe à l’espace affine de dimension $n-1$ tout en restant impossible à prendre pour coordonnée. M2 laisse de côté la dimension ambiante trois. [M2, p. 2, théorème 1.1 et corollaire 1.2, p. 5, preuve, annexe A, p. 5–6]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-explicit-noncoordinate-polynomial-with-affine-three-space-zero-fibre-September-24-2026/paper.pdf)

**Recalcul du témoin de M2.** Avec $x=u^3+hv$, $y=-u^2+hw$ et $hs=x^2+y^3$, la substitution de $P$ donne $x=-1$, $y=1$, $s=1$. Le polynôme auxiliaire $p=-2s^2x+3sy^2-3s^3y$ vaut $2$, d’où $F=h-p-1=-1$. Ainsi $X=x+s^3=0$ et $Y=y-s^2=0$. En différentiant l’identité $X^2+Y^3=s(1+F)$ en $P$, on obtient $0=dF(P)$. Le calcul situe exactement l’obstruction sur la fibre de valeur $-1$. [M2, p. 2, équations (1.1)–(1.2), et p. 5, équation (3.8)].

## Ce que le laboratoire peut en tirer

**Fait local.** Le cycle 19 cherche à supprimer des clauses tout en conservant les réglages possibles des variables visibles. Sur le témoin de 117 clauses, une affectation de deux auxiliaires satisfait les vingt clauses retirées. La preuve locale porte sur l’existence d’un prolongement pour chaque réglage de bord. [Rapport du cycle 19](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0019.md)

**Inférence de transfert.** L’objet comparable est une projection et ses fibres. Pour les clauses, chaque fibre contient les prolongements booléens d’un réglage visible et la question est de savoir si elle est vide. Dans M1, on demande s’il existe un changement de coordonnées réversible sur tous les points complexes. La restriction directe aux bits échoue déjà en $(0,1,0,0)$, où $Q=1$ et $f=-2$. Pour tirer un résultat de complexité de ces constructions, il faudrait un codage des formules de taille variable, une preuve qu’il conserve la réponse SAT et une borne sur son coût en fonction de la taille du fichier. Les paramètres « quatre ou cinq variables » de M1 et « $n\geq4$ » de M2 décrivent des dimensions ambiantes. Aucun des deux articles ne fournit ce codage.

**Verdict.** Les deux contre-exemples précisent ce qu’un ajout de variable peut changer en géométrie algébrique. Ils ne démontrent aucune conclusion supplémentaire sur les détecteurs du cycle 19 ou sur P contre NP.

## Portée de la vérification

Lecture des textes paginés des deux PDF, avec contrôle visuel à 200 dpi de M1 p. 1 et M2 p. 2 et 5. La contre-lecture a porté sur les points qui changent le sens du rapprochement : « chaque fibre » en M1, « fibre zéro » en M2, et les effets opposés de l’ajout d’une variable. Les substitutions ci-dessus ont été recalculées en arithmétique exacte. L’index Lean du dépôt recense les déclarations `OAI.StableCoordinate.principal_package` et `OAI.AbhyankarSathaye.exists_noncoordinate_polynomial`. La vérification de cette fiche s’arrête à leur inscription dans l’index, sans examen d’un journal de compilation ni reproduction locale des preuves. Les passes de lecture proviennent du même lecteur et aucun audit indépendant des démonstrations n’a été effectué. [Index Lean de la révision examinée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-049/README.md`](../../../fiches/openai-math-049/README.md)
