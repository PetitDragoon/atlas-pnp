---
aliases:
  - "Famille 356 · Lire la courbure dans les triangles d’un espace"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-356/README.md"
---

# Famille 356 · Lire la courbure dans les triangles d’un espace

Statut — Appui limité à la vérification d’un comptage du cycle 17  
Relevé — 2026-11-28  
Mots-clés — courbure d’Alexandrov, hessienne faible, géodésiques, tirages indépendants, collision de profils  
Concepts — borne, comptage, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 49)

## Questions et réponses

**Comment contrôler la variation d’une fonction le long d’un côté de triangle choisi à l’avance si ce chemin peut être de mesure nulle ?** Dans M2, on concentre les mesures aux extrémités d’un segment intérieur. Le plus court chemin entre ces points intérieurs est unique, ce qui force la limite à suivre le côté prescrit. M1 peut alors comparer les triangles à partir de la borne sur la hessienne de la distance.

**Quel rôle joue la mesure de Hausdorff dans la caractérisation de la courbure d’Alexandrov ?** Le manuscrit utilise la mesure de Hausdorff de dimension n exacte et de support plein, conjointement avec la condition RCD et la borne sur la courbure sectionnelle faible.

**Si les deux fibres d’une empreinte ont pour tailles a et b, combien de tirages ordonnés donnent deux empreintes différentes ?** Il y a 2ab paires mixtes parmi (a+b)² tirages avec remise. Les collisions ont la probabilité complémentaire (a²+b²)/(a+b)².

## En mots simples

Une estimation faite en moyenne dans un espace risque de ne rien dire sur un chemin précis, car il peut être invisible pour la mesure. On prend deux points intérieurs du chemin et on répartit de la masse dans de petites boules autour d’eux. À mesure que les boules rétrécissent, il ne reste qu’un plus court chemin possible entre les deux points. L’inégalité intégrée passe ainsi au chemin choisi. Appliquée aux côtés des triangles, elle permet de retrouver une borne géométrique de courbure.

## Résultats des deux manuscrits

**M1.** Sur une surface lisse, on peut étudier la courbure en mesurant un triangle dont les côtés sont des plus courts chemins. Le manuscrit établit le lien correspondant pour des espaces qui peuvent présenter des singularités. Pour tout entier $n\ge 2$, tout réel $\kappa$ et tout espace métrique complet séparable $(M,d)$, être un espace d’Alexandrov de dimension $n$ et de courbure au moins $\kappa$ équivaut à satisfaire les conditions suivantes. La mesure de Hausdorff exacte $m=\mathcal H_d^n$ a pour support tout $M$, l’espace satisfait la condition de courbure-dimension riemannienne non réduite $\mathrm{RCD}((n-1)\kappa,n)$, et la courbure sectionnelle de Gigli vérifie

$$
R(X,Y,Y,X)(f)\ \ge\ \kappa\int_M f\bigl(|X|^2|Y|^2-\langle X,Y\rangle^2\bigr)\,dm .
$$

L’inégalité vaut pour **tous** les champs tests globaux $X,Y$ et toute fonction test globale $f\ge0$. Le facteur entre parenthèses est le carré de l’aire du parallélogramme formé par les deux champs. Dans un sens, la preuve extrait la courbure du développement des coûts de transport. Dans l’autre, elle majore la hessienne d’une fonction de la distance, applique M2 le long de chaque côté d’un triangle, puis passe de la comparaison locale à la comparaison globale. [M1, p. 2, théorème 1.1 et (1.4), p. 3, §1.2, p. 48–50, théorèmes 6.1 et 6.3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Giglis-distributional-curvature-characterization-of-Alexandrov-spaces-September-24-2026/main.pdf)

**M2.** Une géodésique choisie à l’avance peut être de mesure nulle. Comment y contrôler la dérivée seconde d’une fonction à partir d’inégalités intégrées sur tout l’espace ? Soient un espace $\mathrm{RCD}(K,N)$ de support plein, avec $K$ réel et $1<N<\infty$, une fonction $F$ bornée et globalement lipschitzienne, et une fonction $G$ bornée continue. Supposons que pour toute fonction test $g$ à support compact et toute fonction lipschitzienne $h\ge0$ à support compact, la hessienne faible de $F$ satisfasse $H_F(\nabla g,\nabla g)(h)\le\int_M hG|\nabla g|^2\,dm$. Alors, pour **chaque** géodésique minimisante $\sigma$ à vitesse constante sur $[0,1]$, de longueur $\ell$, on a $(F\circ\sigma)''\le\ell^2(G\circ\sigma)$ au sens des distributions sur $(0,1)$. Pour retrouver un sous-segment strict de $\sigma$, les auteurs concentrent les mesures de départ et d’arrivée dans des boules qui rétrécissent. L’unicité du plus court chemin entre les deux points intérieurs force la limite. Les deux articles quantifient sur des espaces et des fonctions sans fixer de codage fini ni de taille d’entrée algorithmique. [M2, p. 2, théorème 1.1 et (1.3)–(1.4), p. 9–10, §5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weak-Hessian-bounds-along-every-geodesic-in-RCD-spaces-September-24-2026/weak-hessian-geodesics.pdf)

## Ce qui a débloqué

- **Familles** — compacité et limite, local-global
- **Sphère de départ** — analyse
- **Transformation** — Pour le sens analytique vers géométrique de M1, M2 transporte la borne intégrée sur le côté prescrit, puis M1 passe des triangles locaux à la courbure globale.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — M2 approche les deux extrémités d’un sous-segment par des mesures concentrées sur de petites boules. — ancrage : « Pour retrouver un sous-segment strict de $\sigma$, les auteurs concentrent les mesures de départ et d’arrivée dans des boules qui rétrécissent. »
- **Hypothèse qui rend l’outil applicable** — L’unicité du segment minimisant entre les points intérieurs fixe le chemin sélectionné à la limite. — ancrage : « L’unicité du plus court chemin entre les deux points intérieurs force la limite. »
- **Forme d’obstacle levé** — Une estimation intégrée doit rester valable sur un côté choisi même si ce côté a une mesure nulle. — ancrage : « Une estimation faite en moyenne dans un espace risque de ne rien dire sur un chemin précis, car il peut être invisible pour la mesure. »
- **Ce que l’outil ne donne pas** — Dans le transfert au comptage, l’expression de la probabilité exige les effectifs des groupes d’objets qui ont la même empreinte.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Une étape de preuve utilisable pour le cycle 17

**Dans M1.** À la fin de la proposition 3.10, on tire deux fois, indépendamment et uniformément, une étiquette parmi $U,-U,V,-V$. Les contributions des paires du même type ($U$ ou $V$, signe ignoré) sont nulles. Celles des paires mixtes sont égales par symétrie du tenseur. Il y a huit paires mixtes sur seize paires ordonnées. La moyenne vaut donc la moitié du terme que les auteurs veulent isoler. [M1, p. 21, proposition 3.10, passage de (3.33) à (3.32)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Giglis-distributional-curvature-characterization-of-Alexandrov-spaces-September-24-2026/main.pdf#page=21)

**Dans le laboratoire.** Le cycle 17 tire avec remise deux fonctions uniformément parmi les fonctions distinctes calculables dans un budget de portes. Il mesure la probabilité qu’elles aient la même empreinte de coefficients cubiques. Pour quatre entrées, au plus quatre portes et un seul coefficient observé, les deux fibres comptent 8 360 et 5 264 fonctions. [Rapport du cycle 17](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md) · [Calcul et convention d’indexation des tables](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-experience.md)

**Transfert et recalcul.** Le calcul de M1 s’applique à l’indicatrice de désaccord des empreintes. Elle vaut zéro sur chaque paire du même type et un sur chaque paire mixte. Avec deux fibres d’effectifs $a,b$, le nombre de paires mixtes est $2ab$, les deux ordres comptant séparément. J’ai repris les tables de l’énumérateur local et lu la parité de leurs huit premiers bits, qui donne le coefficient de $x_1x_2x_3$. Je retrouve $a=8\,360$, $b=5\,264$, donc $88\,014\,080$ désaccords parmi $13\,624^2=185\,613\,376$ paires. Il reste $97\,599\,296$ collisions. L’excès normalisé du cycle, $2\Pr[\text{collision}]-1$, vaut alors $149\,769/2\,900\,209<1/16$. La probabilité $1/2$ de M1 tient aux masses égales de ses deux types. Ici la probabilité de désaccord dépend des effectifs mesurés. [Énumérateur utilisé](../../../laboratoire/07_EXPERIMENTS/poids_cubique_boule.py)

**Verdict.** La séparation des paires dans M1 permet de vérifier la calibration à un bit du cycle 17. Pour les empreintes à plusieurs bits et les budgets prescrits à des longueurs arbitrairement grandes, il manque toujours les masses des fibres dans la population entière. M2 requiert une borne hessienne dans un espace géodésique mesuré et ne fournit pas ces effectifs. [Objectif C-169 et domaine du contrôle à quatre entrées](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

## Portée des vérifications

Lecture ciblée des deux PDF et de leurs textes paginés, avec confrontation aux images de M1 p. 2 et 21 et de M2 p. 2. La contre-lecture a porté sur la mesure exacte de M1, le caractère global ou compact des tests, le sens des deux inégalités, le carré de la longueur et les masses des deux fibres. L’index Lean de la révision figée désigne pour M2 la déclaration `OAI.WeakHessian.every_geodesic` et indique un statut de revue global `unchecked`. Je n’ai identifié aucune déclaration pour M1 dans cet index. Le recalcul fini a été effectué par le lecteur de cette fiche. Les journaux de compilation de tiers, la compilation Lean locale et l’audit indépendant des démonstrations restent hors des contrôles effectués. [Index Lean, révision 3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1, p. 50–53](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Giglis-distributional-curvature-characterization-of-Alexandrov-spaces-September-24-2026/main.pdf#page=50), [M2, p. 10–11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weak-Hessian-bounds-along-every-geodesic-in-RCD-spaces-September-24-2026/weak-hessian-geodesics.pdf#page=10) et les passages où chaque travail intervient.

Le tableau retient 4 travaux décisifs. Le [relevé complet des 33 travaux](../../../laboratoire/02_LITERATURE/courbure-faible-et-triangles-travaux-anterieurs.md) donne les autres emplois.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Stephanie Alexander, Vitali Kapovitch et Anton Petrunin, [*Alexandrov Geometry: Foundations*](https://anton-petrunin.github.io/book/arXiv.pdf) | 2024 | M1, réf. 1, p. 48–50. La caractérisation locale par quatre points et la globalisation convertissent les comparaisons le long des côtés en une borne de courbure. | à verser |
| Nicola Gigli, [*Riemann curvature tensor on RCD spaces and possible applications*](https://arxiv.org/abs/1902.02282v1) | 2019 | M1, réf. 16, p. 5. Les symétries et la multilinéarité du tenseur de courbure donnent le sens de l’inégalité testée. | à verser |
| OpenAI, [*Weak Hessian bounds along every geodesic in RCD spaces*](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Weak-Hessian-bounds-along-every-geodesic-in-RCD-spaces-September-24-2026/weak-hessian-geodesics.pdf) | 2026 | M1, réf. 27, p. 48. Le théorème compagnon transporte la borne hessienne faible le long de chaque côté prescrit. | [[3 - Veille OpenAI Math/openai-math-356\|fiche de la famille 356]] |
| Bang-Xian Han, [*Characterizations of monotonicity of vector fields on metric measure spaces*](https://arxiv.org/abs/1710.07953v3) | 2018 | M2, réf. 7, p. 9. La comparaison entropique à grand paramètre isole l’inégalité le long du segment prescrit. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-356/README.md`](../../../fiches/openai-math-356/README.md)
