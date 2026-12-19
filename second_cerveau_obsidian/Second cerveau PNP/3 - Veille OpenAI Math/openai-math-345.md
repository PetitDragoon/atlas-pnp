---
aliases:
  - "Famille 345 · Une infinité de géodésiques fermées sur les sphères"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-345/README.md"
---

# Famille 345 · Une infinité de géodésiques fermées sur les sphères

Statut — Appui local à CYC-0030 pour expliquer l’annulation d’une ancre sur un cycle impair.  
Relevé — 2026-11-28  
Mots-clés — géodésique première, revêtement fini, premier retour, permutation, tore discret  
Concepts — transfert, verification, borne
Repasse — 2026-12-03, GPT (repasse complète, lot 48)

## Questions et réponses

**Sur une sphère de forme quelconque, comment exclure que tous les trajets fermés les plus droits ne fassent que reparcourir un nombre fini de tracés ?** Le manuscrit compte les images géométriques, en identifiant les parcours répétés et les changements de point de départ. Sur toute sphère standard munie d’une métrique lisse, dès la dimension deux, il annonce une infinité d’images. En dimension au moins trois, supposer leur nombre fini conduit à une contradiction entre seuils d’énergie.

**Changer de point de départ suffit-il à distinguer les géodésiques fermées comptées ?** Le comptage exige des images distinctes. Pour toute métrique lisse sur la sphère standard de dimension au moins deux, le manuscrit en annonce une infinité.

**Après cinq échanges du bit sur un cycle de longueur cinq, retrouve-t-on l’état initial ?** Le sommet est de retour et le bit a changé. Le premier retour du couple sommet-bit a lieu au dixième pas.

## En mots simples

Revenir au point de départ ne suffit pas à produire un nouveau trajet. On peut avoir parcouru plusieurs fois le même tracé ou l’avoir suivi dans l’autre sens. La preuve étudie les boucles admises à mesure que le seuil d’énergie augmente. Si les tracés premiers étaient en nombre fini, un compte atteindrait un maximum qui se maintiendrait quand on double le seuil. La première apparition d’une classe particulière contredit ce maintien.

## Ce qui a débloqué

- **Familles** — contradiction, invariants
- **Sphère de départ** — équations et dynamique (flot géodésique)
- **Transformation** — La finitude des images premières imposerait des contraintes incompatibles sur l’apparition des classes d’homologie sous un seuil d’énergie.
- **Sphère d’accueil** — géométrie et topologie (homologie de l’espace des boucles)
- **Outil** — Propagation du maximum des classes de réflexion par doublement du seuil. — ancrage : « À partir d’un intervalle où ce nombre est maximal, le doublement du seuil propage le maximum. »
- **Hypothèse qui rend l’outil applicable** — L’hypothèse de finitude borne le nombre de classes de réflexion supplémentaires. — ancrage : « Supposer ensuite qu’il existe seulement un nombre fini d’images premières borne le nombre total de classes de réflexion supplémentaires à chaque seuil régulier. »
- **Forme d’obstacle levé** — Il fallait contredire la répétition du même maximum à des seuils de plus en plus élevés. — ancrage : « Le premier seuil où apparaît un certain générateur contredit alors la condition d’égalité du théorème de doublement. »
- **Ce que l’outil ne donne pas** — Dans l’application discrète du premier retour, l’argument commence une fois la couche et ses transitions connues.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Une géodésique suit localement le chemin le plus droit permis par la métrique. Elle est fermée si elle revient à son point de départ avec la même vitesse. Elle est *première* si on la parcourt une seule fois avant de recommencer. Pour tout entier $n\geq 2$ et toute métrique riemannienne lisse sur la sphère lisse standard $S^n$, M1 annonce une infinité de géodésiques fermées premières dont les images sont deux à deux distinctes. Changer de point de départ, faire demi-tour ou effectuer plusieurs tours conserve la même image. Des trajectoires différentes peuvent aussi avoir la même longueur, comme les grands cercles d’une sphère ronde. Le cas de dimension deux est classique. La preuve vise en particulier les métriques dégénérées en dimension supérieure. La donnée est une métrique lisse arbitraire, sans codage fini ni taille d’entrée algorithmique spécifiés. [M1, p. 2, théorème 1.1 et p. 3, discussion]. [Manuscrit unique, OpenAI, 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Infinitely-many-closed-geodesic-images-on-every-Riemannian-sphere-September-24-2026/paper.pdf)

Pour $n\geq 3$, le manuscrit étudie les boucles dont la racine carrée de l’énergie est inférieure à un seuil $a$. Un lemme important contrôle le seuil auquel une classe d’homologie disparaît. Pour chaque métrique, il existe $D>0$ tel que, pour tout degré entier $j\geq0$ et tout $a>0$, une classe nulle dans l’espace entier des boucles est déjà nulle sous le seuil $a+D$. Le même $D$ convient en homologie absolue et relative aux boucles constantes, à coefficients dans $\mathbb F_2$, même aux niveaux critiques. Supposer ensuite qu’il existe seulement un nombre fini d’images premières borne le nombre total de classes de réflexion supplémentaires à chaque seuil régulier. À partir d’un intervalle où ce nombre est maximal, le doublement du seuil propage le maximum. Le premier seuil où apparaît un certain générateur contredit alors la condition d’égalité du théorème de doublement. [M1, p. 4, §1.1, p. 28, théorème 6.1, p. 41, théorème 9.1, p. 46, théorème 10.2 et p. 48, fin de preuve].

Le corollaire 1.2 étend l’infinité aux variétés fermées qui admettent un revêtement lisse fini par une sphère standard de dimension au moins deux. **L’étape transférable est le calcul du premier retour.** Si le revêtement a $r$ feuillets, suivre une géodésique de période première $L$ pendant un tour permute les $r$ points situés au-dessus du départ. Depuis un point donné, si la permutation revient pour la première fois après $m$ tours, la géodésique relevée a pour période première $mL$, avec $1\leq m\leq r$. Chaque image en bas a au plus $r$ images premières au-dessus d’elle. Le corollaire 1.3 conclut aussi pour toute métrique riemannienne lisse sur toute variété lisse fermée non vide de dimension trois, orientable ou non. Sur une composante connexe, le manuscrit invoque Rademacher–Taimanov si le groupe fondamental est infini et l’elliptisation de Perelman suivie du corollaire 1.2 s’il est fini. [M1, p. 3, corollaires 1.2–1.3 et p. 48–49, §11].

## Ce que le cycle 30 avait établi

Sur le tore de $p^2$ auxiliaires, pour $p$ premier impair, une couche retenue par le détecteur fournit des équations sur les bits d’un vecteur du noyau d’incidence. Suivre son pas de translation non nul parcourt un cycle de longueur $p$. Si $b$ est la coordonnée de l’ancre, le bit suivant vaut le bit courant plus $b$ modulo deux. Le cycle conclut que $b=0$. Les bits sont alors égaux le long de cette direction. L’identification du tore entier demande en plus que les directions retenues engendrent le plan et que l’indicatrice du domaine sépare ses coordonnées de celles des autres noms. [Démonstration du cycle, §§5 et 8](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0030.md)

## Transfert et calcul

Au-dessus de chaque sommet du cycle discret, plaçons les deux valeurs possibles du bit. Chaque arête agit sur ces deux valeurs par l’identité si $b=0$, par l’échange si $b=1$. Le calcul de retour du §11 de M1 s’applique à cette permutation finie. Après $p$ arêtes, revenir au même sommet induit sur sa fibre l’application $t\mapsto t\mathbin\oplus ((p\bmod 2)b)$. Une affectation du cycle doit retrouver son bit après **un** tour. Pour $p$ impair, l’échange n’a aucun point fixe. Il imposerait un deuxième tour pour revenir au même bit. Seule l’identité convient, d’où $b=0$.

Pour $p=5$, j’ai énuméré les itérations depuis le sommet 0 et le bit 0. Avec $b=0$, le premier retour au couple initial a lieu à l’arête 5. Avec $b=1$, la cinquième arête arrive au couple $(0,1)$ et le premier retour au couple $(0,0)$ a lieu à l’arête 10. Cela expose aussi le rôle de l’hypothèse impaire. Sur un cycle de longueur paire, un nombre pair d’échanges rétablit chaque bit et cet argument laisse $b$ libre.

**Verdict.** Le premier retour sur une fibre à deux éléments redonne la preuve d’un lemme déjà acquis de CYC-0030. Son emploi suppose une couche déjà repérée avec une équation de transition à chaque arête. La découverte des couches dans les clauses, la vérification des retraits et la complexité de SAT restent hors de la portée de ce transfert. [Bilan de CYC-0030](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md)

## Contrôles et portée

Lecture ciblée du texte paginé de M1 et contrôle sur les images des pages PDF 2, 3, 28 et 48. La contre-lecture a porté sur les images distinctes, l’ordre des quantificateurs de la borne de remplissage et la différence entre premier retour du sommet et premier retour du couple. Les deux calculs à cinq arêtes et dix arêtes ont été exécutés localement. L’index de formalisation fourni ne contient pas d’entrée identifiée pour M1. Pour le lemme discret, l’attestation du laboratoire rapporte la compilation de `ToreCroissant.ancre_nulle` sous Lean 4.24.0. Cette lecture par un seul intervenant n’a reproduit ni cette compilation ni un audit indépendant de la preuve géométrique. [Attestation Lean du laboratoire](../../../laboratoire/06_LEAN/CYC-0030/formalisation.md)

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie chaque travail. [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Infinitely-many-closed-geodesic-images-on-every-Riemannian-sphere-September-24-2026/paper.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Victor Bangert, *On the existence of closed geodesics on two-spheres* | 1993 | Établit le cas de la sphère de dimension deux avec le résultat de Franks ou de Hingston. (M1, p. 2, réf. 3) | à verser |
| Jonathan Block, Fedor Manin et Shmuel Weinberger, *Persistent homology of function spaces* | 2025 | Fournit le précédent de remplissage à coût additif en degré fixé, adapté ici aux boucles de la preuve. (M1, p. 15, réf. 5) | à verser |
| Moira Chas et Dennis Sullivan, *String topology* | 1999 | Définit le produit en homologie des boucles utilisé pour les classes de la sphère. (M1, p. 20, réf. 8) | à verser |
| Kai Cieliebak, Nancy Hingston et Alexandru Oancea, *Loop coproduct in Morse and Floer homology* | 2023 | Décrit les termes de boucles constantes du coproduit pris en compte lors de la coupure. (M1, p. 23, réf. 9) | à verser |
| Ralph L. Cohen et John D. S. Jones, *A homotopy theoretic realization of string topology* | 2002 | Fournit la réalisation du produit et de son unité par un spectre de Thom. (M1, p. 4, réf. 11) | à verser |
| John Franks, *Geodesics on S2 and periodic points of annulus homeomorphisms* | 1992 | Complète l’argument d’infinité en dimension deux. (M1, p. 2, réf. 14) | à verser |
| Mark Goresky et Nancy Hingston, *Loop products and closed geodesics* | 2009 | Donne le produit en cohomologie relative et son comportement pour la filtration par longueur. (M1, p. 20, réf. 15) | à verser |
| Detlef Gromoll et Wolfgang Meyer, *Periodic geodesics on compact Riemannian manifolds* | 1969 | Fournit la réduction locale aux racines dans le calcul des rangs des itérations. (M1, p. 12, réf. 16) | à verser |
| Allen Hatcher, *Vector bundles & K-theory* | 2017 | Donne l’isomorphisme de Thom à coefficients modulo deux. (M1, p. 31, réf. 17) | à verser |
| Nancy Hingston, *On the growth of the number of closed geodesics on the two-sphere* | 1993 | Donne l’autre voie citée pour conclure à l’infinité en dimension deux. (M1, p. 2, réf. 18) | à verser |
| Nancy Hingston et Hans-Bert Rademacher, *Resonance for loop homology of spheres* | 2013 | Donne la résonance entre degrés et niveaux critiques sur la sphère. (M1, p. 21, réf. 19) | à verser |
| Nancy Hingston et Nathalie Wahl, *Product and coproduct in string topology* | 2023 | Décrit la coupure étendue et les restrictions sur sa compatibilité avec le produit. (M1, p. 26 et 28, réf. 20) | à verser |
| John W. Morgan et Gang Tian, *Ricci Flow and the Poincaré Conjecture* | 2007 | Donne l’elliptisation pour passer au revêtement sphérique dans le cas du groupe fondamental fini. (M1, p. 3, réf. 24) | à verser |
| Hans-Bert Rademacher et Iskander A. Taimanov, *Closed geodesics on connected sums and 3-manifolds* | 2022 | Traite le cas du groupe fondamental infini en dimension trois, y compris sans orientabilité. (M1, p. 3, réf. 27) | à verser |
| Micheline Vigué-Poirrier et Dennis Sullivan, *The homology theory of the closed geodesic problem* | 1976 | Fournit le passage classique par revêtement fini que précise le comptage des images premières. (M1, p. 3, réf. 28) | à verser |

## Liaisons

- s'appuie sur : [[2 - Constatations du laboratoire/2026-12-03-resolution-poincare-par-le-flot-de-ricci-avec-chirurgie|Résolution · Comment reconnaître la sphère de dimension trois en laissant sa géométrie évoluer, quand l’évolution se brise en chemin ?]] (s'appuie sur l'elliptisation de Morgan et Tian, pour le passage au revêtement sphérique, issue de)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-345/README.md`](../../../fiches/openai-math-345/README.md)
