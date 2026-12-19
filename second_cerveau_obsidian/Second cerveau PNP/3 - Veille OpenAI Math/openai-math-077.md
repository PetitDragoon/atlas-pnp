---
aliases:
  - "Famille 077 · Extension de Fourier sur la sphère et les surfaces à courbure positive"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-077/README.md"
---

# Famille 077 · Extension de Fourier sur la sphère et les surfaces à courbure positive

Statut — Lecture ciblée des deux prépublications, appui partiel au calcul des collisions de CYC-0017  
Relevé — 2026-11-28  
Mots-clés — extension de Fourier, courbure positive, paquets d’ondes, collision d’empreintes cubiques, conditionnement  
Concepts — restriction, borne, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 23)

## Questions et réponses

**Comment borner l’amplitude d’une somme d’ondes quand leurs fréquences sont réparties sur une surface courbe ?** Sur la sphère, on suit les positions et les vitesses de paquets d’ondes. Sur une surface lisse compacte de courbure positive, le contrôle supplémentaire de la densité des tubes donne une borne de même exposant pour les données et pour l’onde, pour tout exposant fini strictement supérieur à trois.

**Comment borner l’effet de retirer les tailles minimales inférieures à treize portes à 52 entrées ?** Si la population des tailles treize à 104 a masse a et collision conditionnelle Q, la contribution des deux tirages conservés vaut a²Q. Les autres paires ajoutent au plus 1−a².

**Quelle mesure manque après ce conditionnement des tailles de circuits ?** Il reste à mesurer ou borner Q, la collision des empreintes dans la tranche conservée sous le tirage uniforme de fonctions distinctes.

## En mots simples

Plusieurs ondes peuvent se renforcer au même endroit. On les regroupe selon leur direction et la région où elles sont concentrées. Il faut savoir combien de ces groupes peuvent rester ensemble quand on change d’échelle. Sur une surface courbe, la répartition des directions permet de borner ce cumul. Sur la sphère, même une amplitude initiale constante montre pourquoi le seuil doit être strict.

## Ce qui a débloqué

- **Familles** — décomposition, géométrisation
- **Sphère de départ** — analyse
- **Transformation** — Passer des amplitudes sur une surface au recouvrement de tubes dans l’espace, avant de sommer les contributions.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Propagation des paquets sur chaque carte et contrôle maximal de la densité pondérée des tubes. — ancrage : « M2 reprend l’estimation de paquets de M1 sur chaque carte et utilise en plus un théorème maximal de Kakeya pour contrôler la densité des tubes avec des poids positifs. »
- **Hypothèse qui rend l’outil applicable** — Les cartes portent une surface lisse compacte dont la seconde forme fondamentale est définie. — ancrage : « Soit $\Sigma\subset\mathbb R^3$ compacte, lisse, éventuellement à bord lisse, avec seconde forme fondamentale définie en tout point. »
- **Forme d’obstacle levé** — Il fallait contrôler la concentration simultanée en position et en direction pour toutes les amplitudes bornées. — ancrage : « Pour traiter toutes les amplitudes bornées, M1 décompose l’onde en paquets et contrôle leur concentration conjointe en vitesse et en position. »
- **Ce que l’outil ne donne pas** — La borne sur les ondes laisse inconnue la collision conditionnelle dans la population de fonctions conservée.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontrent les manuscrits

Une onde plane est caractérisée par sa fréquence. Si ces fréquences sont réparties sur une surface de l’espace, avec des amplitudes complexes données, quelle peut être l’amplitude de leur somme dans l’espace entier ? L’opérateur d’extension $E_\Sigma$ réalise cette somme par intégration sur la surface $\Sigma$. Les théorèmes comparent une norme des amplitudes initiales à une norme de l’onde résultante. Leur donnée d’entrée est une fonction sur une surface continue.

**M1 — La sphère.** Pour tout réel $p>3$, il existe une constante finie $C_p$ telle que, pour toute fonction complexe mesurable bornée $g$ sur la sphère unité $S^2$, on ait $\|Eg\|_{L^p(\mathbb R^3)}\le C_p\|g\|_{L^\infty(S^2)}$, avec la mesure d’aire usuelle. Le seuil se voit déjà pour $g=1$. À distance $r>0$, l’onde vaut $2\sin(2\pi r)/r$. À $p=3$, l’intégrale radiale à l’infini est proportionnelle à $\int_1^\infty |\sin(2\pi r)|^3\,dr/r$, qui diverge. Pour traiter toutes les amplitudes bornées, M1 décompose l’onde en paquets et contrôle leur concentration conjointe en vitesse et en position. Son estimation s’applique aussi à des tableaux finis de coefficients complexes et autorise la suppression de coordonnées entières. [M1, p. 1, théorème 1.1 et p. 4–5, théorème 1.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026.pdf)

**M2 — Les surfaces à courbure positive.** Soit $\Sigma\subset\mathbb R^3$ compacte, lisse, éventuellement à bord lisse, avec seconde forme fondamentale définie en tout point. Pour chaque $3<p<\infty$, une constante finie $C_{\Sigma,p}$ convient à toutes les données complexes $f\in L^p(\Sigma)$ dans l’inégalité $\|E_\Sigma f\|_{L^p(\mathbb R^3)}\le C_{\Sigma,p}\|f\|_{L^p(\Sigma)}$. L’exposant est ici le même des deux côtés. M2 reprend l’estimation de paquets de M1 sur chaque carte et utilise en plus un théorème maximal de Kakeya pour contrôler la densité des tubes avec des poids positifs. Pour un morceau de paraboloïde, il en déduit le lissage local de l’évolution libre de Schrödinger en deux dimensions d’espace, sur l’intervalle $[0,1]$, pour $3<p<\infty$ et tout ordre de Sobolev $s>2-6/p$. [M2, p. 1, théorème 1.1 et p. 2, corollaire 1.2 et description de la preuve](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026.pdf)

## Faits du laboratoire

CYC-0017 tire deux fonctions indépendamment, avec remise, uniformément parmi les **fonctions distinctes** calculables avec au plus $m$ portes. Leur empreinte contient $k=\lfloor(n-2)/2\rfloor$ coefficients cubiques de leur forme normale algébrique. Si $P$ est la probabilité que les empreintes coïncident, le cycle vise $X=2^kP-1\le 1/16$ à des longueurs arbitrairement grandes pour chaque couple de paramètres du calendrier. À $n=52$, $m=104$ et $k=25$, CYC-0022 borne par $\delta<2^{-180}$ la fraction des fonctions calculables avec au plus douze portes. [Énoncé de CYC-0017](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md) · [Dénombrement normalisé de CYC-0022](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-volumes.txt)

## Transfert au calcul de collision

Dans la preuve du lemme 4.6, M1 restreint les deux tirages indépendants à une même partie de masse $a>0$. La probabilité d’une collision après restriction est majorée par sa probabilité initiale divisée par $a^2$. Le carré vient des deux tirages. L’estimation géométrique précédente, qui exploite la rareté de certaines directions de projection, utilise des hypothèses supplémentaires. [M1, p. 48, preuve du lemme 4.6, après (4.8)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026.pdf#page=48)

**Inférence.** Conservons les fonctions dont la taille minimale est comprise entre 13 et 104 portes. Écrivons $Q$ pour leur probabilité de collision sous deux tirages uniformes indépendants et $a=1-\delta$ pour leur masse dans la population entière. La probabilité d’une collision où les deux tirages sont conservés vaut exactement $a^2 Q$. Tous les autres couples ont ensemble une masse $1-a^2$, d’où

$$
a^2 Q\le P\le a^2 Q+1-a^2,\qquad
\big|X-(2^{25}Q-1)\big|\le 2^{25}(2\delta-\delta^2)<2^{-154}.
$$

**Verdict.** Le conditionnement de M1 permet de négliger les petites tailles avec une erreur chiffrée sur la statistique du cycle 17 à 52 entrées. La probabilité $Q$ sur les tailles restantes demeure inconnue. Transférer aussi le gain géométrique demanderait une majoration des collisions d’empreintes parmi ces fonctions, comparable à celle que M1 obtient pour les projections de points du plan. Les deux théorèmes d’extension ne fournissent pas cette majoration. [Bilan de CYC-0017](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

## Contrôles et portée

Les textes paginés couvrent respectivement 103 et 25 pages. La lecture ciblée a porté sur les introductions, les énoncés et les passages de preuve cités. Les pages PDF 1 et 48 de M1 et 1 et 2 de M2 ont aussi été contrôlées sur les originaux rendus à 200 dpi. La contre-lecture a vérifié le seuil strict $p>3$, les normes d’entrée et le terme des couples écartés dans la borne supérieure. Un calcul en fractions exactes a vérifié les deux bornes pour les 16 empreintes binaires possibles sur quatre éléments et leurs 15 sous-ensembles conservés non vides, soit 240 cas. Le facteur de normalisation donne $25+1-180=-154$. Cette vérification ciblée par un seul lecteur laisse les preuves analytiques complètes hors audit indépendant. L’index Lean fourni pour la révision 3344da59991ed94f9ba711217b29c1d760badfa6 ne répertorie aucun des deux titres. Aucune compilation locale n’a été effectuée.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages de preuve qui y renvoient. [M1, p. 100–103](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026.pdf#page=100) · [M2, p. 24–25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026.pdf#page=24). Le tableau retient les étapes décisives. [Liste complète des 26 travaux](../../../laboratoire/02_LITERATURE/extension-fourier-surfaces-courbes-travaux-anterieurs.md).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Jean Bourgain et Ciprian Demeter, *[The proof of the ℓ² decoupling conjecture](<https://arxiv.org/abs/1403.5335>)* | 2015 | [M1, p. 73](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026.pdf#page=73) : découplage quadratique de base pour le contrôle en quatrième puissance. | à verser |
| Kevin Ren et Hong Wang, *[Furstenberg sets estimate in the plane](<https://arxiv.org/abs/2308.08819>)* | 2023 | [M1, p. 40](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026.pdf#page=40) : la borne d’incidences entre points et tubes donne le gain de projection dans le plan. | à verser |
| Larry Guth, Alex Iosevich, Yumeng Ou et Hong Wang, *[On Falconer’s distance set problem in the plane](<https://arxiv.org/abs/1808.09346>)* | 2020 | [M1, p. 73](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026.pdf#page=73) : l’induction par groupement et changement d’échelle est adaptée aux paquets du manuscrit. | à verser |
| OpenAI, *[Elliptic capacity propagation and Fourier restriction to the sphere](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026/Elliptic-capacity-propagation-and-Fourier-restriction-to-the-sphere-September-24-2026.pdf>)* | 2026 | [M2, p. 5–8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026.pdf#page=5) : théorème de propagation sur les tableaux complexes, y compris après suppression de coordonnées. | [[3 - Veille OpenAI Math/openai-math-077\|Fiche 077]] |
| OpenAI, *[The Kakeya maximal conjecture in three dimensions](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026/paper.pdf>)* | 2026 | [M2, p. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026/Diagonal-Fourier-extension-for-positively-curved-surfaces-in-three-dimensions-September-24-2026.pdf#page=9) : borne maximale des tubes translatés donnant le contrôle des poids positifs. | [[3 - Veille OpenAI Math/openai-math-074\|Fiche 074]] |
| Sanghyuk Lee, Keith M. Rogers et Andreas Seeger, *[On space–time estimates for the Schrödinger operator](<https://people.math.wisc.edu/~aseeger/papers/lee_rogers_seeger_JMPA_rev_final.pdf>)* | 2013 | M2, §7 : transfert de l’extension d’un morceau de paraboloïde au lissage local. | à verser |

## Liaisons

- précise : [[1 - Fiches de fond/52-collisions-du-profil-cubique|Deux fonctions faciles ont-elles trop souvent le même profil cubique ?]] (borne l’effet des petites tailles sur la fréquence de collision étudiée dans)

## Liens Obsidian

- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-077/README.md`](../../../fiches/openai-math-077/README.md)
