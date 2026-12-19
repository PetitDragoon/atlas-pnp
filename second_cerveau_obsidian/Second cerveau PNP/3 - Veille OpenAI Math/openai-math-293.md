---
aliases:
  - "Famille 293 · Quelles parties d’un espace résistent aux translations ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-293/README.md"
---

# Famille 293 · Quelles parties d’un espace résistent aux translations ?

Statut — Lecture ciblée. Appui local à la description des orbites de CYC-0030.  
Relevé — 2026-11-28  
Mots-clés — rotation irrationnelle, projection invariante, commutant, entiers 2-adiques, orbite, tore fini  
Concepts — modele, transfert, restriction
Repasse — 2026-12-02, GPT (repasse pilote) ; complément 2026-12-02, GPT (Fournit, Manque)

## Questions et réponses

**Peut-on trouver un opérateur dont aucun sous-espace fermé intermédiaire ne soit préservé par tous les opérateurs qui commutent avec lui ?** Dans une première construction, un coefficient non nul ne peut être compensé par le reste de la somme. Dans la seconde, tout sous-espace candidat imposerait sur les fibres des seuils qui devraient décroître à chaque translation, ce que la mesure invariante exclut.

**Dans quel espace manque-t-il tout sous-espace hyperinvariant propre non nul ?** Le second manuscrit construit un opérateur borné non nul quasi nilpotent en norme sur chaque espace de Hilbert complexe séparable de dimension infinie, dont le commutant agit transitivement.

**De quels ensembles de sites le cycle 30 peut-il former un indicateur invariant ?** Les translations conservées engendrent un sous-groupe U du tore. Un indicateur invariant est constant sur chaque translaté de U et son support est donc une union de telles orbites.

## En mots simples

On cherche une partie de l’espace que tous les opérateurs compatibles laisseraient en place. Dans un exemple, une telle partie devrait avoir un bord repéré par un entier dans chaque fibre où elle est intermédiaire. À chaque déplacement, cet entier devrait diminuer. Pourtant le déplacement conserve la distribution des fibres. Ne restent comme choix communs que l’espace entier et l’espace nul.

## Ce qui a débloqué

- **Familles** — construction, contradiction
- **Sphère de départ** — analyse
- **Sphère d’accueil** — analyse
- **Outil** — Opposer un coefficient à sa queue dans M1, puis, dans la construction distincte de M2, déplacer vers l’arrière les queues d’un décalage pondéré (M1, § 1.3 ; M2, p. 13–14). — ancrage : « Un autre opérateur, qui commute avec le décalage global $S$, envoie presque partout chaque queue sur une partie dense de la queue commençant en $h-1$. »
- **Hypothèse qui rend l’outil applicable** — La translation de base de M2 conserve la probabilité et est ergodique (M2, p. 8 et 13–14). — ancrage : « La conservation de la probabilité et l’ergodicité excluent ces seuils et imposent la même queue triviale presque partout. »
- **Forme d’obstacle levé** — Éliminer les candidats intermédiaires même lorsque le décalage seul préserve des queues (M2, p. 13–14). — ancrage : « Un seuil entier devrait ainsi décroître à chaque pas. »
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Les deux constructions

Un sous-espace fermé est invariant pour un opérateur si celui-ci y envoie tous ses vecteurs. Il est **hyperinvariant** si tout opérateur qui commute avec le premier le préserve aussi. Les deux manuscrits construisent des opérateurs pour lesquels seuls l’espace nul et l’espace entier satisfont cette seconde condition.

**M1.** Fixons d’abord un angle irrationnel $\theta\in(0,1)$. Sur le cercle unité, il existe un poids continu $f$ à valeurs dans $[0,1]$, qui s’annule uniquement au point $1$ et vérifie $\int\log f\,dm=-\infty$ pour la probabilité de Haar $m$. Dans le facteur hyperfini $R_\theta$ de type $\mathrm{II}_1$ associé à la rotation, de générateurs unitaires $U,V$, posons $T_f=Uf(V)$. Toute projection $p\in R_\theta$ telle que $(1-p)T_fp=0$ vaut zéro ou l’identité. L’équation exprime que l’image de $p$ est invariante. Le lemme 1.3 fait le lien avec la conclusion générale de la famille en montrant que la projection de tout sous-espace hyperinvariant appartient au facteur. Pour exclure les projections intermédiaires, la preuve oppose un coefficient de convolution fini non nul à une queue trop petite pour le compenser, puis transporte l’obstruction d’un poids mesurable au poids continu en conservant la trace. [M1, p. 1, théorème 1.1, p. 2, lemme 1.3 et corollaire 1.4, p. 3, §1.3, p. 26, corollaire 6.2] [PDF figé de M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Invariant-projection-counterexamples-for-every-irrational-rotation-September-27-2026/paper.pdf)

**M2.** Une seconde construction prend pour base les entiers 2-adiques avec leur probabilité de Haar et la translation $x\mapsto x+1$. Au-dessus de chaque point $x$, un décalage pondéré agit sur les suites de carré sommable indexées par les entiers. Ses sous-espaces invariants sont exactement les queues de coordonnées d’indice $j\ge h$, ainsi que zéro et l’espace entier. Un autre opérateur, qui commute avec le décalage global $S$, envoie presque partout chaque queue sur une partie dense de la queue commençant en $h-1$. Un seuil entier devrait ainsi décroître à chaque pas. La conservation de la probabilité et l’ergodicité excluent ces seuils et imposent la même queue triviale presque partout. Sur tout espace de Hilbert complexe séparable de dimension infinie, il existe donc un tel $S$ non nul, dont le commutant est une algèbre propre, fortement fermée et transitive contenant l’identité. Pour tout entier $n\ge1$, $\|S^n\|\le\exp(-10\lfloor(n+1)^2/4\rfloor)$, d’où un rayon spectral nul. Des sous-espaces invariants ordinaires subsistent. L’exposant $n$ compte les itérations de $S$. Aucun des deux théorèmes ne définit de taille d’entrée informatique. [M2, p. 2, théorème 1.1 et corollaire 1.2, p. 13–14, lemme 5.1 et §6.1] [PDF figé de M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Backward-intertwiners-and-a-transitive-commutant-September-27-2026/paper.pdf)

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1 et M2 et les passages de démonstration qui précisent chaque emprunt, dans la révision du dépôt citée par la fiche. [M1, bibliographie](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Invariant-projection-counterexamples-for-every-irrational-rotation-September-27-2026/paper.pdf#page=46) · [M2, bibliographie](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Backward-intertwiners-and-a-transitive-commutant-September-27-2026/paper.pdf#page=16).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| M1 [1] · Claire Anantharaman et Sorin Popa, *An introduction to II₁ factors* | s. d. (consulté en 2026) | M1, § 3.2 et annexe A. La représentation du produit croisé fournit les champs d’opérateurs et leur trace. | à verser |
| M1 [4] · Ken Dykema, *Hyperinvariant subspaces for some B-circular operators* | 2005 | M1, lemme 1.3. La projection sur un sous-espace hyperinvariant appartient à l’algèbre contenant l’opérateur. | à verser |
| M1 [8] · Bent Fuglede et Richard V. Kadison, *Determinant theory in finite factors* | 1952 | M1, § 6. Le déterminant du poids se calcule par intégration de son logarithme et s’annule dans l’exemple construit. | à verser |
| M1 [10] · Michiya Mori, *Lattice isomorphisms between projection lattices of von Neumann algebras* | 2020 | M1, lemme 6.1. L’action d’un opérateur affilié inversible sur les projections est adaptée, avec contrôle du domaine et de la trace. | à verser |
| M1 [14] · Zhangsheng Zhu, Junsheng Fang et Rui Shi, *On a class of operators in the hyperfinite II₁ factor* | 2017 | M1, cor. 6.2. Le cas de déterminant nul de la formule du rayon spectral est redémontré pour le poids continu construit. | à verser |
| M2 [3] · Yngve Domar, *Translation invariant subspaces of weighted ℓᵖ and Lᵖ spaces* | 1981 | M2, § 2. L’enveloppe convexe et la séparation des supports sont adaptées aux translations à poids quadratique. | à verser |
| M2 [6] · Sandy Grabiner, *Unicellular shifts on Banach spaces* | 1982 | M2, § 1.2 et 2. Le treillis en chaîne des décalages unicellulaires guide la description des queues de coordonnées, démontrée pour ces fibres. | à verser |
| M2 [9] · OpenAI, *Invariant-projection counterexamples for every irrational rotation* | 2026 | M2, § 1.2 et 6. Les lemmes 3.1 et 1.2 de M1 donnent la décomposition en champs mesurables et le passage au commutant transitif. | [famille 293, M1](#les-deux-constructions) |

## L’étape réutilisable dans CYC-0030

**Fait du laboratoire.** Sur le tore $H=(\mathbb Z/p\mathbb Z)^2$, pour $p$ premier impair, chaque couche conservée par le détecteur donne une équation de parité sur le corps $\mathbb F_2$, écrite $a+b_z+b_{z+t}=0$ pour chaque site $z$. Ici $a$ désigne la coordonnée de l’ancre, $t$ le pas non nul et $b_z$ la coordonnée du site dans un vecteur du noyau d’incidence. En additionnant sur les $p$ sites d’une orbite, chaque $b_z$ figure deux fois, donc $pa=a=0$. Il reste $b_z=b_{z+t}$. [Preuve locale, §5 et §8](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0030.md)

**Inférence de transfert.** Dans M2, l’addition de 1 permute cycliquement les classes modulo $2^m$. Un ensemble invariant a donc la même masse dans chacune des classes [M2, p. 8, preuve du lemme 3.1]. Transposons ce seul pas au tore fini. L’ensemble des sites où $b_z=1$ est stable sous chaque translation conservée. Il est donc une réunion d’orbites, chacune de la forme $z+U$ où $U$ est engendré par les pas conservés. Deux directions indépendantes rendent la valeur constante sur tout le tore. Des pas parallèles permettent une valeur différente sur chaque droite. La réciproque utilise le fait suivant du laboratoire. L’indicatrice d’une orbite, prolongée par zéro hors du tore, satisfait aussi les autres lignes de la matrice. [Rapport de CYC-0030](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md)

**Contrôle fini.** J’ai parcouru les 121 couples modulo 11 par additions successives. Avec les huit pas $(1,0),\ldots,(8,0)$ du témoin du laboratoire, le parcours trouve onze orbites de onze sites. Après ajout de $(0,1)$ et $(0,2)$, il trouve une orbite de 121 sites. Le calcul porte sur les pas donnés. La découverte des couches dans les clauses et la vérification des retraits exigent les arguments du cycle.

**Verdict.** M2 éclaire l’étape déjà démontrée qui explique pourquoi les sites du tore se regroupent par orbites. M1 ne fournit pas de certificat de découverte supplémentaire. Le niveau du cycle et la question P contre NP restent inchangés.

**Portée de la lecture.** Les repères sont les pages PDF. J’ai relu les quantificateurs, la restriction au facteur et la distinction entre image dense et surjectivité sur les pages originales M1 p. 1 et M2 p. 2, puis les passages de M2 p. 8 et 13 sur images. La contre-lecture et le calcul d’orbites sont du même lecteur. L’index officiel cite pour M2 la déclaration `OAI.BackwardIntertwiners.direct_algebra_corollary`. J’ai contrôlé sa présence dans l’index, sans inspecter le code Lean ni reproduire une compilation. Cette fiche ne constitue pas un audit indépendant des preuves. [Index officiel figé](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-293/README.md`](../../../fiches/openai-math-293/README.md)
