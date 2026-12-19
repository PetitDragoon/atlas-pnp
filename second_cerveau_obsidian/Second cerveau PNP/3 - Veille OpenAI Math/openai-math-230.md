---
aliases:
  - "Famille 230 · Comment mesurer une courbe de Schramm–Loewner"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-230/README.md"
---

# Famille 230 · Comment mesurer une courbe de Schramm–Loewner

Statut — Appui méthodologique local à CYC-0032, vérifié sur ses témoins  
Relevé — 2026-11-28  
Mots-clés — jauge de Hausdorff, SLE, première visite, second moment, borne de Hunter  
Concepts — borne, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 37)

## Questions et réponses

**Quel coût donner aux petits morceaux qui recouvrent une courbe aléatoire pour que chaque segment ait une mesure à la fois positive et finie ?** La puissance du diamètre donnée par la dimension de la courbe conduit à une mesure nulle. Un premier manuscrit construit le coût à partir des moments de la masse dans des disques. Le second donne une formule où la puissance du diamètre est corrigée par un facteur en double logarithme.

**Quelle jauge attribue une mesure non nulle et finie à chaque segment macroscopique de SLE ?** Pour 0 < κ < 8 et d = 1+κ/8, le facteur rᵈ se multiplie, aux petits rayons, par (log log(1/r))^((2−d)/2). La conclusion vaut presque sûrement pour les segments compacts non triviaux en temps positif.

**La borne par moments distingue-t-elle les deux témoins de CYC-0032 ?** Les comptes de rang un et deux coïncident dans les deux cas. Les bornes par arbre ou par moments contrôlent certains recouvrements et la séparation demande le compte triple.

## En mots simples

On recouvre la courbe par de petits ensembles et on additionne leur coût. On cherche ensuite le recouvrement le moins cher en diminuant la taille autorisée. Avec la seule puissance donnée par la dimension, le prix final tombe à zéro. Les moments de la masse des disques permettent de régler le prix des petits diamètres. Une correction très lente de ce prix suffit pour que chaque segment de temps positif ait une mesure positive et finie.

## Ce qui a débloqué

- **Familles** — construction, probabilités
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Les moments de la masse des disques servent à choisir le coût des recouvrements.
- **Sphère d’accueil** — probabilités
- **Outil** — Choisir les seuils et répétitions de lots de diamètres à partir des moments de masse. — ancrage : « Des moments de la masse dans un disque fixent leurs seuils et leurs répétitions, puis un infimum sur tous les lots définit la jauge. »
- **Hypothèse qui rend l’outil applicable** — La courbe est chordale dans le demi-plan avec paramètre strictement entre zéro et huit. — ancrage : « Fixons $0<\kappa<8$. La courbe $\gamma$ est une SLE chordale de $0$ à l’infini dans le demi-plan supérieur, paramétrée par la capacité $2t$. »
- **Forme d’obstacle levé** — Il fallait corriger un coût de recouvrement donnant une mesure nulle à la dimension critique. — ancrage : « Sur la courbe aléatoire étudiée ici, de dimension $d=1+\kappa/8$, la jauge $r^d$ donne une mesure nulle. »
- **Ce que l’outil ne donne pas** — Les deux constructions donnent des coûts exacts au sens de la mesure de la courbe, sans comparaison établie entre eux.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que mesurent les deux manuscrits

Pour mesurer une courbe, on la recouvre d’ensembles de petit diamètre. Une jauge $h$ attribue le coût $h(r)$ à un ensemble de diamètre $r$. On cherche le coût total le plus faible, puis on fait tendre le diamètre maximal autorisé vers zéro. Sur la courbe aléatoire étudiée ici, de dimension $d=1+\kappa/8$, la jauge $r^d$ donne une mesure nulle. Quelle correction donne à chaque morceau de courbe une mesure strictement positive et finie ?

**M1 construit une jauge à partir de moments.** Fixons $0<\kappa<8$. La courbe $\gamma$ est une SLE chordale de $0$ à l’infini dans le demi-plan supérieur, paramétrée par la capacité $2t$. Il existe une jauge déterministe $h_\kappa$ telle que, sur un même événement de probabilité un, $0<\mathcal H^{h_\kappa}(\gamma([s,t]))<\infty$ pour tous les réels $0<s<t<\infty$. L’événement peut dépendre de $\kappa$. La trace entière a aussi une mesure d’espérance finie dans chaque boîte $[-m,m]\times[0,m]$ pour $m$ entier positif. La construction répartit les diamètres en lots finis. Des moments de la masse dans un disque fixent leurs seuils et leurs répétitions, puis un infimum sur tous les lots définit la jauge. Les données du problème sont une loi de courbe et un paramètre réel. Le manuscrit ne spécifie aucune taille d’entrée binaire. [M1, p. 2, théorème 1.1 et (1.1) ; p. 3, § 1.3 ; p. 25, (6.4).](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-exact-Hausdorff-gauge-for-SLE-September-25-2026/An-exact-Hausdorff-gauge-for-SLE-September-25-2026.pdf)

**M2 donne une formule régulière.** Sous les mêmes hypothèses, la même conclusion vaut pour $h(r)=r^d(\log\log(1/r))^{(2-d)/2}$ à tout diamètre suffisamment petit, avec un prolongement continu croissant au sens large. Pour chaque $0<R<\infty$ déterministe, la mesure de la trace entière dans le disque fermé de centre zéro et de rayon $R$ a une espérance finie. M2 établit ses propres bornes sur les visites denses et sur les excès de masse. La relation entre les deux jauges reste ouverte. À titre de contrôle, $\kappa=4$ donne $d=3/2$ et un exposant $1/4$. Pour la jauge proposée par Schramm, $g(r)=r^d\log\log(1/r)$, le rapport $h/g$ tend vers zéro. Toute partie de mesure $\mathcal H^g$ finie a donc une mesure $\mathcal H^h$ nulle. Le morceau de courbe, de mesure $\mathcal H^h$ positive, ne peut être une union dénombrable de telles parties. [M2, p. 2, théorème 1.1 et corollaire 1.2 ; p. 3–4, § 1.2.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-explicit-exact-Hausdorff-gauge-for-SLE-September-26-2026/An-explicit-exact-Hausdorff-gauge-for-SLE-September-26-2026.pdf)

## Ce que le laboratoire compte

Dans CYC-0032, l’entrée donne l’ordre des $n\ge5$ lampes d’un cercle et la liste des clauses supplémentaires. Parmi les $N$ mots autorisés par le cercle, $E_i$ désigne ceux qui violent la clause $i$. Le nombre de modèles est $N-|\bigcup_i E_i|$. Le cycle utilise les effectifs individuels et les intersections deux à deux pour encadrer ce nombre. Sur deux instances à six lampes ayant les mêmes comptes simples et doubles, une seule intersection triple suffit à distinguer zéro modèle d’un modèle. [Démonstration du cycle, § 1–5](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0032.md).

## Transfert des opérations de preuve

**Attribuer un élément à sa première visite.** M1 note $v(x)$ le premier passage de la courbe en $x$. Sa mesure de masse accumulée au temps $t$ est la restriction de la masse terminale aux points où $v(x)\le t$ [M1, p. 17, corollaire 4.2]. Sur le cercle, ordonnons les clauses et attribuons chaque mot couvert à la première clause qu’il viole. Dans un arbre enraciné dont les parents précèdent leurs enfants, les mots nouvellement attribués à un enfant $i$ appartiennent à $E_i\setminus E_{\mathrm{parent}(i)}$. En sommant ces majorants et en comptant la racine en entier, on retrouve la borne de Hunter du cycle. Sur ses quatre clauses à six lampes, chaque événement a cinq mots et les intersections de l’arbre en ont $4,3,4$. Il reste au moins $20-4\cdot5+4+3+4=11$ modèles. L’énumération des 64 mots donne successivement $5,1,2,1$ mots nouvellement couverts, donc exactement onze modèles parmi les vingt mots du cercle.

**Borner un support par deux moments.** M2 conserve une masse positive après retrait de certains carrés. Une borne inférieure sur sa moyenne et une borne supérieure sur son second moment donnent, par Paley–Zygmund, une probabilité positive de dépasser un seuil positif [M2, p. 29, (5.3)]. Sur le cercle, prenons pour $X$ le nombre de clauses violées par chaque mot. La forme au seuil zéro donne $|\{X>0\}|\ge(\sum X)^2/\sum X^2$ dès que $\sum X^2>0$, les sommes portant sur les mots autorisés. Sur chacune des deux instances séparatrices, j’ai recompté $\sum X=29$ et $\sum X^2=49$. On obtient au moins $\lceil841/49\rceil=18$ mots couverts sur vingt, donc au plus deux modèles. L’énumération donne respectivement zéro et un. Cette version élémentaire du second moment explique pourquoi une borne sur le support peut laisser les deux verdicts possibles. Le cycle exploite aussi les intersections pondérées pour resserrer cette borne. [Témoins et certificats du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md).

**Verdict.** Deux opérations de preuve de la famille éclairent le certificat par arbre et une borne par moments de CYC-0032. Le calcul sur les témoins retrouve des résultats déjà acquis. Les jauges SLE ne fournissent ni le compte triple qui sépare les instances ni une borne de complexité pour SAT.

**Contrôles.** La pagination des textes fournis correspond aux 37 et 49 pages annoncées par les PDF. J’ai relu les énoncés et leurs hypothèses sur les rendus à 205 ppp de M1, pages 2 et 17, et de M2, pages 2 et 29, puis contrôlé les deux calculs par énumération. La contre-lecture porte sur les quantificateurs, l’exposant du logarithme et le sens des bornes finies. Elle provient du même lecteur et ne constitue pas un audit indépendant des preuves SLE. L’index Lean fourni ne comporte pas d’entrée aux titres de cette famille. Aucune compilation locale n’a été effectuée.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits ([M1, p. 36–37](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-exact-Hausdorff-gauge-for-SLE-September-25-2026/An-exact-Hausdorff-gauge-for-SLE-September-25-2026.pdf#page=36), [M2, p. 48–49](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-explicit-exact-Hausdorff-gauge-for-SLE-September-26-2026/An-explicit-exact-Hausdorff-gauge-for-SLE-September-26-2026.pdf#page=48)) et les passages qui emploient chaque travail. Les 18 travaux figurent dans la [liste complète](../../../laboratoire/02_LITERATURE/jauges-exactes-sle-travaux-anterieurs.md). Le tableau ci-dessous reprend les appuis décisifs. Les notices et les liens d’accès sont réunis dans le [registre du lot](../../../memoire/bibliographie-a-integrer/2026-12-02-repasse-complete-lot-37.csv).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Gregory F. Lawler et Wang Zhou, [*SLE curves and natural parametrization*](<https://arxiv.org/abs/1006.4936v2>) | 2013 | M1 [9], p. 21. Donne le compensateur discret utilisé dans la formule intégrale pour la masse.<br>M2 [8], p. 11. Donne l’estimation d’angle utilisée après changement de loi. | à verser |
| Mohammad A. Rezaei et Dapeng Zhan, [*Higher moments of the natural parameterization for SLE curves*](<https://arxiv.org/abs/1412.3700v2>) | 2017 | M1 [13], p. 13. Majore la probabilité de visiter plusieurs disques avec des rayons d’approche distincts. | à verser |
| Dapeng Zhan, [*Decomposition of Schramm–Loewner evolution along its curve*](<https://users.math.msu.edu/users/zhan/decomposition-SLE.pdf>) | 2019 | M1 [17], p. 28. Décompose la loi pondérée par la longueur en lois radiales à deux côtés pour traiter le passé conditionnel. | à verser |
| Mohammad A. Rezaei, [*Hausdorff measure of SLE curves*](<https://arxiv.org/abs/1212.5847v2>) | 2018 | M1 [12], p. 30. Couvre les régions de grande masse puis le résidu à une échelle plus fine.<br>M2 [14], p. 32. Guide le contrôle des passages dans des spirales et des tubes après un arrêt. | à verser |
| Gregory F. Lawler et Brent M. Werness, [*Multi-point Green’s functions for SLE and an estimate of Beffara*](<https://arxiv.org/abs/1011.3551v4>) | 2013 | M2 [7], p. 11. Contrôle le moment inverse de l’angle de la diffusion centrée. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-230/README.md`](../../../fiches/openai-math-230/README.md)
