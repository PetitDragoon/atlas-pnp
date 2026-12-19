---
aliases:
  - "Famille 177 · Des tests de parité locaux pour reconnaître un cobord"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-177/README.md"
---

# Famille 177 · Des tests de parité locaux pour reconnaître un cobord

Statut — Fiche de lecture. Appui explicatif au certificat de prolongement de CYC-0033.

Relevé — 2026-11-28

Mots-clés — expansion de cobord, cohomologie, parité, anneau

Concepts — affine, borne, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 32)

## Questions et réponses

**Quand la proportion de tests de parité qui échouent mesure-t-elle combien de bits il faut changer pour rendre toutes les différences compatibles ?** Le manuscrit construit, en chaque dimension fixée au moins égale à trois, des complexes arbitrairement grands où chaque sommet touche un nombre borné de faces maximales. La proportion pondérée d’échecs y minore la distance à un étiquetage issu du degré précédent, à un facteur fixe près.

**Que contrôle la proportion de tests de parité échoués dans les complexes construits ?** En toute dimension fixée $d\ge3$, elle minore par un facteur positif uniforme la distance pondérée au cobord le plus proche, pour chaque degré inférieur à $d$. Les poids proviennent du tirage d’une face de dimension $d$, puis d’une de ses sous-faces.

**Pourquoi faut-il vérifier la fermeture de l’anneau de bits du cycle 33 ?** Un anneau sans triangle accepte tous les mots aux tests triangulaires. Propager $y_{i+1}=y_i\oplus w_i$ autour de l’anneau revient au sommet initial exactement quand la somme des $w_i$ est paire. Un seul bit à un suffit à faire échouer ce prolongement.

## En mots simples

Sur chaque arête, un bit indique si ses deux extrémités doivent être différentes. Faire le tour d’un triangle permet de tester la compatibilité des trois indications. Selon la forme du réseau, tous ces tests peuvent réussir alors que les indications se contredisent sur un tour plus long. La construction écarte ces contradictions invisibles. Elle garantit aussi que des indications qui exigent beaucoup de corrections font échouer beaucoup de tests.

## Ce qui a débloqué

- **Familles** — local-global, algébrisation
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Établir sur une tour de complexes que les cocycles proviennent du degré précédent, puis comparer les poids des faces.
- **Sphère d’accueil** — algèbre (groupes de congruence et cohomologie)
- **Outil** — Annuler la cohomologie dans tous les degrés intermédiaires de la construction. — ancrage : « La proposition 4.5 annule la cohomologie aux degrés $1$ à $d-1$. »
- **Hypothèse qui rend l’outil applicable** — Construire les complexes à partir de quotients de congruence, pour la taille et la caractéristique prescrites. — ancrage : « Les auteurs fixent $N=2d+1$ et un premier impair suffisamment grand, puis construisent $X_m$ en gardant les faces de dimension au plus $d$ de complexes de congruence modulo $t^m$, pour $m\ge2$. »
- **Forme d’obstacle levé** — Passer d’une distance aux étiquetages qui réussissent les tests à une distance à ceux qui proviennent du degré précédent. — ancrage : « La borne connue sur la distance aux cocycles devient alors une borne sur la distance aux cobords, après comparaison des poids des deux squelettes. »
- **Ce que l’outil ne donne pas** — Sur un anneau sans triangle, les tests triangulaires ne voient pas un défaut global de parité.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que construit le manuscrit

Prenons un complexe fait de sommets, d’arêtes, de triangles et de faces de dimensions supérieures. Un bit sur chaque arête code-t-il la différence entre deux bits placés à ses extrémités ? Si oui, la somme des trois bits autour de tout triangle est paire. La réciproque dépend de la géométrie. La prépublication M1 construit des complexes arbitrairement grands où ce test suffit. Elle montre même qu’un étiquetage éloigné de tout système de différences fait échouer une proportion mesurable de tests. Le résultat vaut aussi pour les faces de dimensions supérieures. [M1, p. 1, théorème 1.1 et équations (1.1)–(1.2)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bounded-degree-coboundary-expanders-in-every-dimension-September-24-2026/paper.pdf#page=1)

Pour tout entier $d\ge 3$, il existe deux constantes $D<\infty$ et $\varepsilon>0$ et une suite de complexes finis connexes purs $X_m$ de dimension $d$, dont le nombre de sommets tend vers l’infini. Chaque sommet appartient à au plus $D$ faces de dimension $d$. Pour chaque $0\le i<d$, un étiquetage $f$ fournit un bit par face de dimension $i$, soit $|X_m(i)|$ bits. Son cobord $\delta_i f$ additionne modulo deux les bits des $i$-faces de chaque $(i+1)$-face. Pour tout $f$,

$$
\|\delta_i f\|_{X_m,i+1}\ \ge\ \varepsilon\,\operatorname{dist}_{X_m,i}(f,B^i(X_m)).
$$

Ici $B^i$ est l’image du cobord précédent, avec les fonctions constantes pour $B^0$. Pour mesurer une proportion au degré $i$, on tire uniformément une $d$-face, puis une de ses $i$-faces. La distance est le poids minimal des bits à changer pour entrer dans $B^i$. Les deux constantes peuvent dépendre de $d$ et valent simultanément pour tous les $m,i,f$. Le manuscrit couvre les dimensions au moins trois et s’appuie sur des résultats antérieurs pour les dimensions un et deux. [M1, p. 1–2, théorème 1.1 et discussion](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bounded-degree-coboundary-expanders-in-every-dimension-September-24-2026/paper.pdf#page=2)

**L’étape décisive de la preuve** consiste à passer des étiquetages qui réussissent tous les tests, les cocycles $Z^i=\ker\delta_i$, à ceux qui proviennent effectivement d’un étiquetage du degré précédent, les cobords $B^i$. Les auteurs fixent $N=2d+1$ et un premier impair suffisamment grand, puis construisent $X_m$ en gardant les faces de dimension au plus $d$ de complexes de congruence modulo $t^m$, pour $m\ge2$. La proposition 4.5 annule la cohomologie aux degrés $1$ à $d-1$. Ainsi $Z^i=B^i$ dans ces degrés, et la connexité donne l’égalité au degré zéro avec la convention ci-dessus. La borne connue sur la distance aux cocycles devient alors une borne sur la distance aux cobords, après comparaison des poids des deux squelettes. [M1, p. 3–4, construction (2.2)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bounded-degree-coboundary-expanders-in-every-dimension-September-24-2026/paper.pdf#page=3) · [M1, p. 10, proposition 4.5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bounded-degree-coboundary-expanders-in-every-dimension-September-24-2026/paper.pdf#page=10) · [M1, p. 11–13, équations (5.1) et (5.5)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bounded-degree-coboundary-expanders-in-every-dimension-September-24-2026/paper.pdf#page=11)

## Le certificat sur l’anneau de CYC-0033

**Fait du laboratoire.** Sur le cœur de l’instance, les $n\ge3$ bits publics $w_i$ étiquettent les arêtes d’un anneau et les états privés $y_i$ ses sommets. Chaque transition exige $w_i=y_i\oplus y_{i+1}$, indices cycliques. Le laboratoire construit un prolongement en choisissant $y_1=0$ puis en propageant. Le dernier état rejoint le premier exactement quand $\bigoplus_i w_i=0$. Dans la famille du cycle, les autres auxiliaires peuvent alors tous être fixés à zéro. [Énoncé de CYC-0033](../../../laboratoire/01_PROBLEM/cycle-0033/spec.md) · [Démonstration, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0033.md)

**Inférence de transfert.** Le prolongement demandé est exactement une écriture $w=\delta_0 y$. Sur l’anneau considéré comme graphe, il n’y a aucun triangle. Le test $\delta_1 w=0$ accepte donc même un mot dont un seul bit vaut un. Ce mot est pourtant à distance $1/n$ des cobords pour les poids uniformes des arêtes. On retrouve ici l’obstruction que M1 doit lever. Le bit global de parité représente précisément ce qui échappe au contrôle par les triangles de ce graphe.

On peut aussi lire le certificat du laboratoire par triangles. Ajouter un sommet central et étiqueter son rayon vers le sommet $i$ par $y_i$. Le triangle appuyé sur l’arête $i$ réussit le test lorsque $w_i\oplus y_i\oplus y_{i+1}=0$. La somme des tests élimine chaque rayon deux fois et rend la parité du mot. Réciproquement, choisir le premier rayon puis propager annule tous les tests sauf, éventuellement, le dernier. Pour $n=4$, l’énumération des 16 mots et des 16 jeux de rayons donne deux certificats à chacun des huit mots pairs. Chacun des huit mots impairs laisse au minimum un triangle en échec. Pour $0011$, les deux certificats sont $0001$ et $1110$.

**Verdict.** M1 éclaire pourquoi CYC-0033 doit vérifier la fermeture de l’anneau et donne une lecture exacte de son témoin par parités triangulaires. La constante d’expansion porte sur les complexes construits dans M1. Dans le certificat en éventail, le sommet central touche $n$ triangles et un mot impair peut ne faire échouer qu’un seul des $n$ tests. Ce rapprochement ne procure donc aucun gain établi sur le coût de décision du cycle.

## Contrôles et portée

Le PDF compte 14 pages. La lecture ciblée du texte paginé a porté sur l’énoncé, la construction, l’annulation de la cohomologie et le changement de poids. J’ai relu sur les images des pages 1, 10 et 12 le sens de l’inégalité, les degrés couverts et les quantificateurs. Le calcul à quatre ports a été exécuté sur les 256 couples de mots et d’états. Il contrôle la traduction du cœur XOR uniquement. Aucune entrée pour M1 n’a été trouvée dans l’index Lean fourni à la révision citée. La lecture et la contre-lecture sont celles d’un seul lecteur, sans compilation locale ni audit indépendant de la prépublication.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages où le manuscrit emploie les travaux. [M1, p. 13 et suiv.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Bounded-degree-coboundary-expanders-in-every-dimension-September-24-2026/paper.pdf#page=13)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| I. Oppenheim et I. Valentiner-Branth, *New cosystolic high-dimensional expanders from KMS groups* | 2025 | M1 [23], p. 6 et 11. Le corollaire 6.10 contrôle l’homologie des complexes d’opposition. Le théorème 1.2 donne la borne sur la distance aux cocycles. | à verser |
| P. Abramenko et H. Van Maldeghem, *1-twinnings of buildings* | 2001 | M1 [3], p. 5. La construction par réseaux et les axiomes de codistance décrivent les chambres et leurs résidus. | à verser |
| P. Abramenko, *Group actions on twin buildings* | 1996 | M1 [1], p. 5. Le lemme 5 est cité en appui à la réalisation de l’immeuble jumelé. | à verser |
| P. Abramenko et K. S. Brown, *Buildings: Theory and Applications* | 2008 | M1 [2], p. 5. Ouvrage de référence pour l’immeuble affine jumelé utilisé dans le calcul d’homologie. | à verser |
| M. R. Bridson et A. Haefliger, *Metric Spaces of Non-Positive Curvature* | 1999 | M1 [4], p. 7. La contractilité de l’immeuble affine permet de conclure à l’annulation de l’homologie dans la filtration. | à verser |
| M. Morrow, *Pro unitality and pro excision in algebraic K-theory and cyclic homology* | 2018 | M1 [21], p. 9. Les puissances de l’idéal forment un système Tor-unitaire, hypothèse du résultat de stabilité. | à verser |
| R. Iwasa, *Homology pro stability for Tor-unital pro rings* | 2020 | M1 [10], p. 9–10. La pro-stabilité en homologie est le point de départ du passage aux groupes de congruence à chaque niveau. | à verser |
| L. N. Vaserstein, *On the stabilization of the general linear group over a ring* | 1969 | M1 [25], p. 9. La convention de rang stable relatif précise l’hypothèse algébrique à contrôler pour appliquer la stabilité. | à verser |
| M. Chapman et A. Lubotzky, *Stability of homomorphisms, coverings and cocycles II: Examples, applications and open problems* | 2025 | M1 [5], p. 2. Le théorème 1.9 fournit le cas de dimension deux dans le bilan toutes dimensions. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-177/README.md`](../../../fiches/openai-math-177/README.md)
