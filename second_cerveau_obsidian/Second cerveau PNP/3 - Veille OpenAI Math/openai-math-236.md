---
aliases:
  - "Famille 236 · Engendrer les spins d’Ising sur un arbre sans choisir de racine"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-236/README.md"
---

# Famille 236 · Engendrer les spins d’Ising sur un arbre sans choisir de racine

Statut — Prépublication étudiée. Appui local à la fusion des comptes de CYC-0002 et à l’interprétation d’une flèche forcée de CYC-0016.

Relevé — 2026-11-28

Mots-clés — modèle d’Ising libre, arbre régulier, facteur de variables indépendantes, indépendance conditionnelle, comptage par frontière

Concepts — modele, borne, coupure, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 38)

## Questions et réponses

**Quand peut-on tirer des signes corrélés sur un arbre infini sans choisir de sommet de départ ?** On part d’étiquettes indépendantes aux sommets et on demande que le tirage respecte toutes les symétries de l’arbre. Une telle règle existe jusqu’au seuil inclus. À l’égalité, il faut encore prouver que deux reconstructions à partir des mêmes bruits coïncident.

**Le cas d’égalité au seuil du facteur de variables indépendantes pour Ising est-il inclus ?** Oui. Sur l’arbre régulier infini de degré d ≥ 3, la loi libre sans champ est un tel facteur dès que tanh β ≤ 1/√(d−1).

**Pourquoi le cycle 2 fixe-t-il le bord avant de multiplier deux comptes ?** Une valeur de bord commune maintenue dans les deux pièces permet de multiplier leurs nombres de prolongements, puis de sommer sur le bord. Une multiplication de comptes déjà marginalisés ne garantit pas leur compatibilité.

## En mots simples

On sait tirer un signe au sommet de départ puis le transmettre de proche en proche. La loi obtenue ne dépend pas du choix du sommet, mais la recette demande toujours de le choisir. On cherche donc une recette qui traite tous les sommets de la même façon. En partant des mêmes bruits, deux reconstructions possibles donnent presque sûrement les mêmes observations. Cela permet de retrouver les signes sans désigner de premier sommet.

## Ce qui a débloqué

- **Familles** — probabilités, construction
- **Sphère de départ** — physique mathématique
- **Transformation** — Reconstruire les observations à partir de bruits indépendants en comparant deux copies conditionnelles.
- **Sphère d’accueil** — probabilités
- **Outil** — Tester si deux copies conditionnées par les mêmes innovations coïncident — ancrage : « Deux copies tirées indépendamment sous cette même condition coïncident presque sûrement. »
- **Hypothèse qui rend l’outil applicable** — La loi libre sans champ sur l’arbre régulier, jusqu’au seuil d’égalité — ancrage : « Sur l’arbre régulier infini de degré d ≥ 3, la loi libre sans champ est un tel facteur dès que tanh β ≤ 1/√(d−1). »
- **Forme d’obstacle levé** — Établir l’unicité de la reconstruction même quand la décroissance est compensée par la ramification — ancrage : « L’atténuation dans les branches latérales et une estimation intégrable de l’écart entre les copies permettent alors d’établir leur égalité. »
- **Ce que l’outil ne donne pas** — La règle de tirage lit une collection infinie d’étiquettes.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages de preuve qui y renvoient, dans la révision du dépôt citée ci-dessous.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Ágnes Backhausz, Balázs Szegedy et Bálint Virág, *Ramanujan graphings and correlation decay in local algorithms* | 2015 | Borne quantitative de corrélation des facteurs pour exclure le régime au-dessus du seuil. (M1, réf. 1) | à verser |
| Ágnes Backhausz, Balázs Gerencsér, Viktor Harangi et Máté Vizer, *Correlation bounds for distant parts of factor of IID processes* | 2018 | Géométrie de l’opérateur des chemins sans retour, adaptée au transfert des corrélations. (M1, réf. 2) | à verser |
| Ahmed El Alaoui et Andrea Montanari, *An information-theoretic view of stochastic localization* | 2022 | Formulation de la localisation comme observation d’un signal dans le bruit. (M1, réf. 4) | à verser |
| Ronen Eldan, *Thin shell implies spectral gap up to polylog via a stochastic localization scheme* | 2013 | Schéma de localisation stochastique à l’origine du processus a posteriori. (M1, réf. 5) | à verser |
| William Evans, Claire Kenyon, Yuval Peres et Leonard J. Schulman, *Broadcasting on trees and the Ising model* | 2000 | Estimateur linéaire pondéré pour reconstruire un signe à partir de plusieurs profondeurs. (M1, réf. 6) | à verser |
| Masatoshi Fujisaki, Gopinath Kallianpur et Hiroshi Kunita, *Stochastic differential equations for the non linear filtering problem* | 1972 | Construction des innovations du filtrage non linéaire. (M1, réf. 7) | à verser |
| Wassily Hoeffding, *Probability inequalities for sums of bounded random variables* | 1963 | Concentration des moyennes de variables bornées après conditionnement. (M1, réf. 8) | à verser |
| Dmitry Ioffe, *Extremality of the disordered state for the Ising model on general trees* | 1995 | Estimation récursive de second moment pour fusionner des signaux binaires avec leur perte quadratique. (M1, réf. 10) | à verser |
| Thomas G. Kurtz, *Weak and strong solutions of general stochastic models* | 2014 | Compatibilité de deux solutions conditionnées par le même bruit. (M1, réf. 11) | à verser |
| Russell Lyons, *Factors of IID on trees* | 2017 | Obstruction au-delà du seuil et construction par composantes finies dans le régime d’unicité. (M1, réf. 12) | à verser |
| Elchanan Mossel et Yuval Peres, *Information flow on trees* | 2003 | Estimation de reconstruction au second moment sur un arbre. (M1, réf. 13) | à verser |
| Danny Nam, Allan Sly et Lingfu Zhang, *Ising model on trees and factors of IID* | 2022 | Équations d’observation brownienne pour construire les spins à partir des innovations. (M1, réf. 14) | à verser |
| W. F. Osgood, *Beweis der Existenz einer Lösung der Differentialgleichung dy/dx = f(x,y) ohne Hinzunahme der Cauchy–Lipschitz’schen Bedingung* | 1898 | Comparaison intégrale qui force à zéro l’écart entre les deux copies. (M1, réf. 16) | à verser |

## Ce que démontre le manuscrit

Sur un arbre infini où chaque sommet a $d$ voisins, on peut tirer un premier signe à pile ou face, puis transmettre le signe du parent à chaque enfant avec probabilité $(1+\theta)/2$, indépendamment le long des arêtes. La loi obtenue est la même quelle que soit la racine. Peut-on aussi supprimer la racine de la **règle de tirage** ? On dispose pour cela d’une étiquette uniforme indépendante en chaque sommet. Si l’on renomme les sommets en préservant les arêtes, les spins produits doivent suivre exactement le même renommage.

Pour tout entier $d\geq3$ et toute température inverse réelle $\beta\geq0$, avec $\theta=\tanh\beta$, la loi d’Ising ferromagnétique libre, sans champ extérieur, admet une telle règle mesurable **si et seulement si** $(d-1)\theta^2\leq1$. Le manuscrit M1, unique texte de la famille, construit la règle jusque sur la frontière d’égalité et retrouve l’obstruction déjà connue au-delà. Chaque couple de paramètres admissible possède une version borélienne qui commute avec toute symétrie de l’arbre sur toute entrée. L’entrée est la collection infinie des étiquettes. Le théorème ne donne ni rayon fini de lecture ni borne de temps uniforme. [M1, p. 1, théorème 1.1 et p. 2, réciproque.] [Prépublication d’OpenAI du 26 septembre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-sharp-factor-of-IID-threshold-for-the-free-Ising-model-on-regular-trees-September-26-2026/article.pdf)

**Idée de la preuve.** Les auteurs observent chaque spin à travers un bruit brownien. Ils retranchent de chaque observation sa dérive prévisible et obtiennent des bruits indépendants, appelés innovations. La difficulté est de retrouver l’observation à partir de ces seules innovations. Deux copies tirées indépendamment sous cette même condition coïncident presque sûrement. Au seuil, la croissance du nombre de sommets à distance donnée compense exactement la décroissance géométrique utilisée sous le seuil. L’atténuation dans les branches latérales et une estimation intégrable de l’écart entre les copies permettent alors d’établir leur égalité. La variance conditionnelle de chaque coordonnée est donc nulle. Les observations sont déterminées et leurs pentes à temps entier tendent vers les spins. [M1, p. 2–4, §§ 1.1–1.2, p. 27, proposition 5.3, p. 45–48, propositions 8.4 et 8.6.]

## Deux opérations que l’on peut transférer

**CYC-0002 · Fusionner des tables sur une frontière.** Dans la preuve du lemme 2.1, on fixe le signe du parent. Les branches d’un sous-arbre fini deviennent indépendantes sous cette condition. On peut multiplier leurs vraisemblances, puis sommer sur le signe du parent si on l’élimine. **Contrôle exact.** Au seuil pour $d=5$, on a $\theta=1/2$. Avec deux enfants, la probabilité qu’ils soient tous deux positifs vaut $\tfrac12(\tfrac34)^2+\tfrac12(\tfrac14)^2=5/16$. Multiplier directement leurs marges donnerait $1/4$. La différence mesure ici ce qu’on perd en oubliant le parent avant la fusion. [M1, p. 1, loi sur un sous-arbre fini, et p. 6, preuve du lemme 2.1.]

Dans le cycle, les poids sont des nombres de prolongements et l’interface est une affectation des formes linéaires du bord. Le produit compte les couples de prolongements compatibles pour une même interface. La somme rassemble ces produits dans la case du parent. Sur le témoin du rapport, les clauses $(h\lor u)$ et $(h\lor v)$ autorisent un couple pour $h=0$ et quatre pour $h=1$. En énumérant les huit triplets, on retrouve trois prolongements avec $u=v$ et deux avec $u\ne v$. La clause finale conserve la première case et le bit invisible double le compte, d’où six solutions. Le lemme d’Ising explique le principe de cette fusion sur un séparateur binaire. Les compatibilités affines générales et le coût $O(4^w\,\mathrm{poly}(N))$, où $w$ est la largeur de l’arbre fourni et $N$ la longueur de l’entrée, relèvent de la démonstration du laboratoire. [Bilan de CYC-0002 et témoin de fusion](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0002.md)

**CYC-0016 · Distinguer une flèche forcée d’un état unique.** Le raisonnement par copies fournit un critère fini. Fixons un préfixe compatible et choisissons uniformément deux prolongements, indépendamment l’un de l’autre. Si $n_0,n_1$ sont les nombres de prolongements donnant chacun des deux sens à une liaison, la probabilité de désaccord sur cette liaison vaut $2n_0n_1/(n_0+n_1)^2$. Elle s’annule exactement quand le sens est forcé. Sur le préfixe de 262 lectures du cycle, l’audit établit $n_1=0$ et $n_0\geq2$ pour la liaison 6429. L’annulation porte donc sur une coordonnée alors que plusieurs états complets restent possibles. C’est une reformulation de l’unicité conditionnelle utilisée dans M1. Le graphe de glace fournit son propre certificat par flot et par coupe. [M1, p. 3 et 47–48, proposition 8.6.] [Témoin et certificat de CYC-0016](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0016-audit.md)

**Verdict.** La famille éclaire deux étapes déjà closes, la multiplication après fixation du bord et le test d’unicité d’une coordonnée. Le seuil de génération sur l’arbre infini ne donne pas de critère de satisfaisabilité pour une 3-CNF arbitraire.

## Contrôles et portée

Lecture ciblée du texte paginé, notamment des pages 1–9, 27–28 et 45–48, et vérification sur l’image des pages PDF 1, 2 et 6 à 200 ppp. La contre-lecture a porté sur l’égalité au seuil, les quantificateurs d’équivariance et le moment auquel on peut oublier le séparateur. Le calcul des deux branches a été refait en fractions exactes et la table du témoin du cycle par énumération. Le catalogue officiel figé mentionne la déclaration Lean `OAI.Problem367.free_ising_factor_iff_threshold` dans `OAI/Probability/FreeIsing/Main.lean`. Seule cette inscription a été contrôlée. Aucune compilation locale ni attestation individuelle de compilation externe n’a été vérifiée. Les contrôles de cette fiche sont ceux d’un seul lecteur et ne constituent pas un audit indépendant de la preuve stochastique.

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-236/README.md`](../../../fiches/openai-math-236/README.md)
