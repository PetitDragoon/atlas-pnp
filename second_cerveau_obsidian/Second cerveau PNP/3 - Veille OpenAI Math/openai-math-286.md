---
aliases:
  - "Famille 286 · Retrouver un groupe dans son algèbre de von Neumann"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-286/README.md"
---

# Famille 286 · Retrouver un groupe dans son algèbre de von Neumann

Statut — Lecture ciblée. Appui méthodologique au regroupement des profils de CYC-0015.

Relevé — 2026-11-28

Mots-clés — groupes de réseaux, facteurs tordus, correspondances bifinies, rigidité, orbites

Concepts — transfert, comptage, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 42)

## Questions et réponses

**Si l’on ne connaît que l’algèbre amplifiée d’un groupe, comment en retrouver la multiplication et le facteur de phase ?** Pour la classe de réseaux considérée, une correspondance finie des deux côtés se décompose à partir de modèles entre sous-groupes d’indices finis. Dans le cas d’un isomorphisme stable, l’intégralité des deux dimensions force l’égalité des échelles et permet de retrouver le groupe et son cocycle scalaire à une cochaîne près.

**Que retrouve un isomorphisme stable entre les facteurs tordus des réseaux étudiés ?** Dans la classe à propriété (T) précisée par les auteurs, il récupère le groupe et le cocycle à une cochaîne normalisée près, avec égalité des facteurs d’amplification.

**Pourquoi 11,10,00,00 donne-t-il douze profils ordonnés dans CYC-0015 ?** Deux des vingt-quatre permutations fixent le profil car les deux occurrences de 00 sont identiques. Les douze profils de l’orbite ont le même nombre d’antécédents par la bijection sur les fonctions.

## En mots simples

Deux groupes pourraient sembler identiques une fois leurs règles de multiplication traduites en opérateurs et leurs algèbres amplifiées. On décrit d’abord les liens possibles entre ces algèbres au moyen de morceaux issus de sous-groupes. À chaque morceau sont attachées deux dimensions entières. Pour le lien provenant d’un isomorphisme entre les algèbres amplifiées, ces dimensions sont inverses l’une de l’autre. Elles valent donc toutes deux un, ce qui impose la même échelle des deux côtés.

## Ce qui a débloqué

- **Familles** — décomposition, invariants
- **Sphère de départ** — analyse
- **Transformation** — Classer les correspondances à l’aide de sous-groupes, puis imposer l’intégralité des dimensions aux facteurs directs.
- **Sphère d’accueil** — algèbre
- **Outil** — Retrouver l’isomorphisme des sous-groupes dans le stabilisateur d’une pièce de dimension finie. — ancrage : « Dans la dernière étape de la preuve, une partition de l’espace en sous-espaces de dimension finie permet de lire l’isomorphisme de sous-groupes dans le stabilisateur commun d’une pièce de la partition. »
- **Hypothèse qui rend l’outil applicable** — Une dimension de module finie de chaque côté permet d’appliquer la classification dans la classe de réseaux précisée. — ancrage : « Une correspondance bifinie est un espace de Hilbert portant les actions commutantes des deux algèbres, de dimension de module finie de chaque côté. »
- **Forme d’obstacle levé** — Il fallait montrer que les deux dimensions entières réciproques valent chacune un. — ancrage : « Pour celle associée à un isomorphisme stable, la dimension à gauche vaut $t/s$ et celle à droite $s/t$. Deux entiers positifs de produit un valent chacun un. »
- **Ce que l’outil ne donne pas** — Le résultat de rigidité ne chiffre pas la recherche de l’isomorphisme.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontrent les deux manuscrits

Un groupe donne une algèbre dont les générateurs reproduisent sa multiplication, éventuellement à un facteur de phase près. Si l’on voit seulement l’algèbre, que peut-on retrouver du groupe d’origine ? Les deux textes fixent une classe de départ précise. Elle contient les groupes infinis dénombrables ICC (chaque élément autre que l’identité a une classe de conjugaison infinie) qui ont un sous-groupe d’indice fini isomorphe à un sous-groupe d’indice fini d’un réseau du type suivant. Le réseau est discret et de covolume fini dans un produit fini non vide de facteurs non compacts, de propriété de Kazhdan (T). Chaque facteur est la partie engendrée par les radicaux unipotents des paraboliques propres d’un groupe algébrique connexe, adjoint, absolument simple sur le corps local considéré, réel, complexe ou extension finie de $\mathbb Q_p$. Un exemple est $\mathrm{SL}_3(\mathbb Z)$. [M1, p. 3, définition 1.1] [M2, p. 2, définition 1.1]

**M1 établit l’exhaustivité des modèles arithmétiques.** Soient $\Gamma$ dans cette classe, $\Lambda$ un groupe infini dénombrable ICC quelconque, et $\mu,\omega$ des cocycles scalaires normalisés sur les deux groupes. Une correspondance bifinie est un espace de Hilbert portant les actions commutantes des deux algèbres, de dimension de module finie de chaque côté. Toute telle correspondance est, à isomorphisme unitaire près, un facteur direct fermé d’une somme directe finie de modèles élémentaires. Réciproquement, ces constructions donnent des correspondances bifinies. Un modèle part d’un isomorphisme $\delta:A\to B$ entre sous-groupes d’indices finis respectivement dans $\Gamma$ et $\Lambda$, et d’une représentation unitaire projective de $A$ dont le multiplicateur est le rapport $\mu/(\delta^*\omega)$ sur $A$. Si la représentation a dimension $n>0$, les dimensions du modèle sont $n[\Lambda:B]$ à gauche et $n[\Gamma:A]$ à droite. Dans la dernière étape de la preuve, une partition de l’espace en sous-espaces de dimension finie permet de lire l’isomorphisme de sous-groupes dans le stabilisateur commun d’une pièce de la partition. [M1, p. 4, théorème 1.2 et p. 161, proposition 13.6] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Arithmeticity-of-twisted-finite-correspondences-for-lattices-over-local-fields-September-23-2026/paper.pdf)

**M2 retrouve le groupe entier lors d’un isomorphisme stable.** Prenons $\Lambda$ dans la classe, $\Pi$ infini dénombrable ICC, des cocycles scalaires normalisés $\omega,\nu$ et deux échelles réelles $t,s>0$. Les algèbres amplifiées $L_\omega(\Lambda)^t$ et $L_\nu(\Pi)^s$ sont isomorphes exactement lorsque $t=s$ et qu’il existe un isomorphisme $\delta:\Lambda\to\Pi$ et une fonction $b:\Lambda\to\mathbb T$, avec $b(e)=1$, tels que, pour tous $g,h$, on ait $\omega(g,h)=b(g)b(h)b(gh)^{-1}\nu(\delta(g),\delta(h))$. À échelle un, ces données décrivent l’isomorphisme donné à conjugaison unitaire près. M2 utilise M1, puis détermine quels sous-espaces des fibres donnent les facteurs directs. Leurs deux dimensions de module sont des entiers strictement positifs pour une correspondance non nulle. Pour celle associée à un isomorphisme stable, la dimension à gauche vaut $t/s$ et celle à droite $s/t$. Deux entiers positifs de produit un valent chacun un. Les objets de départ sont des groupes et des algèbres potentiellement décrits par une infinité de données. Le texte ne fixe aucune taille d’encodage fini ni coût de recherche de l’isomorphisme. [M2, p. 3, théorème 1.2, p. 5, théorème 1.4 et p. 21, §4.4] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-arithmetic-category-and-stable-recovery-of-lattice-factors-September-23-2026/paper.pdf)

## Ce qui passe au cycle 15

**Dans la preuve de M2.** La matrice d’un opérateur compatible avec l’action du groupe est découpée en blocs. Déplacer simultanément les deux indices transporte un bloc par des transformations unitaires. Sa norme reste donc constante sur l’orbite. Pour un premier indice fixé, la somme des carrés de ces normes est finie. Un bloc dont le second indice parcourt une orbite infinie sous le stabilisateur du premier a alors une norme nulle. C’est ce dernier argument, avec le lemme sur les stabilisateurs de germes, qui impose la forme diagonale dans M2. [M2, p. 12, théorème 3.5, équations (3.11)–(3.12)]

**Dans le laboratoire.** Pour $n\ge4$ entrées et un budget de $m\ge0$ portes, permuter les $k=\lfloor(n-2)/2\rfloor$ entrées observées préserve le coût et agit par bijections sur les fonctions distinctes du cycle. Le profil est une suite de paires de bits $(Y_i,Z_i)$. Deux profils qui se déduisent l’un de l’autre par permutation ont le même nombre de fonctions antécédentes. On peut donc calculer leur contribution à la distance entre deux lois en regroupant les termes de même type. [Démonstration de CYC-0015, §1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0015.md) · [Audit de C-146](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0015-audit.md)

**Transfert et test.** La première étape de M2 donne une autre lecture de ce regroupement. Le transport unitaire d’un bloc devient ici la bijection entre les fonctions qui réalisent deux profils permutés. Une norme est conservée dans M2, un cardinal dans C-146. Par exemple, pour les quatre couples $11,10,00,00$, j’ai énuméré les 24 permutations. Deux fixent la suite, et il y a $24/2=12$ suites distinctes. La formule du cycle retrouve $\binom42\binom21\binom20=12$. Si un tel profil a $h$ antécédents, toute l’orbite en a $12h$. Toutes les orbites du cycle sont finies. On ne peut donc pas y appliquer l’annulation par sommabilité de M2 pour calculer $h$ ou comparer les masses de deux orbites différentes.

**Verdict.** La famille éclaire l’étape déjà démontrée de C-146 qui permet de compter une seule fois par type de profil. La fréquence de ces types parmi les fonctions de petit circuit, enjeu de C-145, reste à déterminer.

**Contrôles.** Lecture ciblée des définitions et des énoncés sur les textes paginés, de la fin de l’argument de M1 (§13.3) et de la preuve de M2 (§3.3 et §4.4). Vérification sur les images originales de M1 p. 4 et M2 p. 3 et 12. La contre-lecture a porté sur le sens du quotient de cocycles, l’ordre des deux indices de sous-groupes et la distinction entre modèle élémentaire et facteur direct. Le calcul des 12 profils a été rejoué séparément de la formule. Il vérifie ce cas fini. La lecture par un seul lecteur laisse les preuves intégrales sans audit indépendant. Aucun résultat Lean n’a été reproduit.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages qui emploient chaque travail. [M1, p. 163–165](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Arithmeticity-of-twisted-finite-correspondences-for-lattices-over-local-fields-September-23-2026/paper.pdf>) et [M2, p. 24–25](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-arithmetic-category-and-stable-recovery-of-lattice-factors-September-23-2026/paper.pdf>).

Le tableau retient 10 travaux décisifs. Le [relevé complet des 56 travaux](../../../laboratoire/02_LITERATURE/openai-math-286-rigidite-des-reseaux-travaux-anterieurs.md) indique chaque passage d’emploi.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Bachir Bekka, Pierre de la Harpe et Alain Valette, *Kazhdan’s property (T)* (ISBN 9780511542749) | 2008 | M1, réf. [5], p. 14,77,83. Convertir une presque-invariance en proximité d’un vecteur invariant. M2, réf. [2], p. 8,22. Vérifier la propriété de rigidité des groupes ambiants des exemples. | à verser |
| Roger E. Howe et Calvin C. Moore, [*Asymptotic properties of unitary representations*](<https://www.sciencedirect.com/science/article/pii/0022123679900788>) | 1979 | M1, réf. [36], p. 15. Fournir la décroissance des coefficients de représentations des facteurs non compacts. | à verser |
| Vaughan F. R. Jones, [*Index for subfactors*](<https://link.springer.com/article/10.1007/BF01389127>) | 1983 | M1, réf. [40], p. 10,83. Relier l’indice aux dimensions de modules et construire la projection du sous-facteur. M2, réf. [16], p. 17. Identifier l’indice d’une inclusion à la dimension du module associé. | à verser |
| Alexander S. Kechris, *Classical descriptive set theory* | 1995 | M1, réf. [42], p. 41,158. Inverser de façon borélienne un codage injectif. | à verser |
| George W. Mackey, *Unitary representations of group extensions. I* | 1958 | M1, réf. [45], p. 7. Former les modèles par induction projective. M2, réf. [18], p. 9. Composer les inductions et décrire les produits par doubles classes. | à verser |
| Mihai Pimsner et Sorin Popa, [*Entropy and index for subfactors*](<https://doi.org/10.24033/asens.1504>) | 1986 | M1, réf. [55], p. 10. Relier l’indice fini à l’inégalité de l’espérance conditionnelle. M2, réf. [23], p. 18. Borner les troncatures spectrales par l’espérance conditionnelle d’indice fini. | à verser |
| Jacques Tits, [*Algebraic and abstract simple groups*](<https://www.jstor.org/stable/1970394>) | 1964 | M1, réf. [64], p. 14,46,156. Décomposer les groupes engendrés par les racines et utiliser la factorisation unipotente. | à verser |
| Stefaan Vaes, [*Explicit computations of all finite index bimodules for a family of II1 factors*](<https://doi.org/10.24033/asens.2081>) | 2008 | M1, réf. [65], p. 7. Écrire l’induction entre sous-groupes d’indice fini dans le calcul des bimodules. M2, réf. [26], p. 8. Adapter les formules d’induction projective et de doubles classes aux cocycles. | à verser |
| Milan Donvil et Stefaan Vaes, *W∗-superrigidity for cocycle twisted group von Neumann algebras* | 2025 | M2, réf. [12], p. 16,20. Induire les représentations projectives en conservant le multiplicateur. | à verser |
| OpenAI, [*Arithmeticity of twisted finite correspondences for lattices over local fields*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Arithmeticity-of-twisted-finite-correspondences-for-lattices-over-local-fields-September-23-2026/paper.pdf>) | 2026 | M2, réf. [20], p. 8. Appliquer l’exhaustivité arithmétique du manuscrit compagnon aux correspondances bifinies. | [[3 - Veille OpenAI Math/openai-math-286\|cette fiche de famille]] |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-286/README.md`](../../../fiches/openai-math-286/README.md)
