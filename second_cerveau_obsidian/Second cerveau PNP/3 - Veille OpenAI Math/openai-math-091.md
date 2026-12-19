---
aliases:
  - "Famille 091 · Brunn–Minkowski logarithmique, inégalités $L_p$ et conjecture (B)"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-091/README.md"
---

# Famille 091 · Brunn–Minkowski logarithmique, inégalités $L_p$ et conjecture (B)

Statut — Appui ciblé au certificat de coupure de CYC-0026 par la fonction de support.  
Relevé — 2026-11-28  
Mots-clés — corps de Wulff, fonction de support, log-concavité, orientations équilibrées, certificat de coupure  
Concepts — coupure, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 24)

## Questions et réponses

**Comment minorer le volume d’un solide quand on interpole ses limites dans chaque direction et que ces nouvelles limites ne sont pas forcément atteintes ?** Pour deux convexes symétriques par rapport à l’origine et d’intérieur non vide, on commence par imposer un nombre fini de bandes. Une inégalité de variance donne la borne de volume pour leur intersection. En passant à toutes les directions, on obtient un volume au moins égal à la moyenne géométrique pondérée des deux volumes initiaux.

**Comment la fonction de support des orientations libres vérifie-t-elle une coupe de glace ?** Chaque arête libre fournit un segment engendré par son vecteur d’incidence. Dans la direction indicatrice d’une coupe, la somme des supports de ces segments borne le déséquilibre que ces arêtes peuvent compenser.

**Que reste-t-il à faire après une violation de cette inégalité de support ?** La violation certifie déjà l’impossibilité de prolonger. Trouver la coupe initialement relève du flot du laboratoire, et la valeur du support ne dénombre pas les orientations.

## En mots simples

On connaît la portée de deux solides dans toutes les directions. On choisit une limite intermédiaire dans chaque direction, puis on garde les points qui respectent toutes ces limites. Certaines limites peuvent être redondantes, si bien que la portée réelle du nouveau solide peut être plus petite. On commence avec un nombre fini de bandes, dont on peut minorer le volume commun. On ajoute ensuite des bandes jusqu’à retrouver le solide entier.

## Ce qui a débloqué

- **Familles** — approximation, compacité et limite
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Passer par la log-concavité d’une intégrale pour un nombre fini de bandes, puis prendre leur intersection décroissante.
- **Sphère d’accueil** — analyse
- **Outil** — Contrôler la variance de sommes de puissances de formes linéaires pour obtenir la log-concavité de l’intégrale des bandes. — ancrage : « La proposition 2.1 borne la variance de sommes pondérées de puissances paires de formes linéaires sous une densité lisse appropriée. Elle entraîne la log-concavité d’une intégrale, puis l’inégalité de volume pour une intersection finie de bandes. »
- **Hypothèse qui rend l’outil applicable** — Les deux convexes ont un intérieur non vide et la même symétrie par rapport à l’origine. — ancrage : « Pour deux convexes symétriques par rapport à l’origine et d’intérieur non vide, on commence par imposer un nombre fini de bandes. »
- **Forme d’obstacle levé** — Il fallait passer de la borne pour un nombre fini de directions à celle du corps défini par toutes les directions. — ancrage : « Une suite croissante de familles finies de directions, chacune contenant les directions des axes et dont la réunion est dense sur la sphère, retrouve le corps par intersection. »
- **Ce que l’outil ne donne pas** — L’énoncé géométrique de M1 ne fixe pas de représentation finie des convexes ni de temps de calcul.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

**M1**, unique manuscrit de la famille, étudie le volume d’un corps convexe reconstruit à partir de ses bornes dans toutes les directions. Pour un compact convexe $K$, sa fonction de support $h_K(u)=\max_{x\in K}\langle x,u\rangle$ mesure jusqu’où il s’étend dans la direction $u$. Pour une fonction continue strictement positive $f$ sur la sphère unité, le corps de Wulff $W[f]$ réunit les points satisfaisant $\langle x,u\rangle\le f(u)$ pour toute direction unitaire $u$. [M1, p. 1, §1]

Pour tout entier $n\ge1$, tous compacts convexes $K,L\subset\mathbb R^n$ d’intérieur non vide symétriques par rapport à l’origine et tout $\lambda\in[0,1]$, le manuscrit établit

$$
\bigl|W[h_K^{1-\lambda}h_L^\lambda]\bigr|\ \ge\ |K|^{1-\lambda}|L|^\lambda.
$$

Les barres désignent le volume de Lebesgue en dimension $n$. On interpole géométriquement les bornes directionnelles, puis on prend l’intersection des demi-espaces. Le produit des fonctions de support peut lui-même manquer des propriétés d’une fonction de support. Le paramètre $n$ est la dimension ambiante. L’énoncé porte sur des convexes arbitraires, sans codage fini ni borne de temps. [M1, p. 2, théorème 1.1]

Sous les mêmes hypothèses et pour tout $0<p<1$, remplacer la moyenne géométrique des bornes par la moyenne de puissance $g=((1-\lambda)h_K^p+\lambda h_L^p)^{1/p}$ donne $|W[g]|^{p/n}\ge(1-\lambda)|K|^{p/n}+\lambda|L|^{p/n}$. Le transfert de Saroglou et une réduction au sous-espace portant la mesure étendent l’inégalité logarithmique à toute mesure de Radon paire et log-concave $\mu$. En prenant deux dilatations du même corps, on obtient la log-concavité de $t\mapsto\mu(e^tK)$ sur $\mathbb R$ pour une dilatation **scalaire**. [M1, p. 2, corollaire 1.2 et p. 16, §8.1] [M1, p. 17, corollaire 8.1 et p. 18, preuve]

La preuve combine deux opérations. La proposition 2.1 borne la variance de sommes pondérées de puissances paires de formes linéaires sous une densité lisse appropriée. Elle entraîne la log-concavité d’une intégrale, puis l’inégalité de volume pour une intersection finie de bandes. Le passage suivant est géométrique. Ajouter des directions aux tests de support resserre l’approximation extérieure. Une suite croissante de familles finies de directions, chacune contenant les directions des axes et dont la réunion est dense sur la sphère, retrouve le corps par intersection. [M1, p. 4–5, proposition 2.1 et preuve du théorème 1.1] [M1, p. 6, figure 1 et fin de preuve] [Manuscrit original, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-logarithmic-Brunn-Minkowski-conjecture-September-23-2026/paper.pdf)

## Le certificat du laboratoire

**Fait local.** Pour toute période paire $n\ge4$, CYC-0026 donne une région $R$ de huit sites dans un réseau de glace où chaque site doit recevoir et émettre deux flèches. Neuf liaisons sont internes à $R$. Son bord contient donc $4\times8-2\times9=14$ liaisons. Huit flèches observées en sortent et six restent libres. Les tests des sites et des tranches examinées acceptent ces observations. Le bilan sur $R$ les rejette. [Démonstration du cycle 26 et liste des huit flèches](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0026.md)

**Inférence de transfert.** Codons une flèche libre $e$ par un signe devant son vecteur d’incidence $a_e$, qui vaut $+1$ à une extrémité choisie, $-1$ à l’autre et zéro ailleurs. Soit $b$ l’opposé du bilan des flèches fixées, site par site. Pour qu’une orientation équilibrée prolonge les observations, ses flèches libres doivent produire $b$. En autorisant chaque signe à parcourir l’intervalle $[-1,1]$, on obtient un convexe symétrique $Z$. Sa fonction de support se calcule exactement, y compris si $Z$ est contenu dans un sous-espace propre. Pour tout vecteur de poids $u$ sur les sites,

$$
h_Z(u)=\max_{|s_e|\le1}\sum_{e\ \mathrm{libre}}s_e\langle u,a_e\rangle
=\sum_{e\ \mathrm{libre}}|\langle u,a_e\rangle|.
$$

Chaque signe peut être choisi séparément pour atteindre ce maximum. Avec $u=\mathbf1_R$, l’indicatrice de la région, seules comptent les liaisons libres qui traversent le bord. Le support vaut donc **6**, alors que $|\langle u,b\rangle|=8$. Comme $Z=-Z$, le bilan exigé est hors de $Z$ et, à plus forte raison, inaccessible aux flèches discrètes. Les tests locaux conservaient seulement certaines directions. Ajouter celle de $R$ fournit le demi-espace qui sépare le bilan exigé du convexe. Un parcours des liaisons vérifie le certificat dès que la région est fournie.

**Verdict.** La représentation par demi-espaces utilisée dans M1 explique et reproduit le certificat d’impossibilité de CYC-0026. Cet appui porte sur la vérification d’une coupure déjà trouvée. La recherche de cette coupure par flot appartient au laboratoire. Le transfert n’utilise aucune estimation de volume et ne donne ni dénombrement des orientations ni amélioration de complexité pour SAT. [Critère de flot et témoin de coupure du laboratoire](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0016-audit.md)

## Contrôles et portée

Sur les graphes reconstruits par la fonction locale `motif`, j’ai recalculé le bilan fixé et la somme des contributions absolues des liaisons libres pour $n=4,6,8,12,16$. À chaque taille, les $2^6=64$ réglages des six flèches libres de bord donnent pour flux sortant net les valeurs $\{2,4,6,8,10,12,14\}$. Zéro manque déjà parmi ces réglages de bord, avant d’imposer les autres contraintes. Le passage à toute période paire $n\ge4$ repose sur la démonstration d’incidence du cycle. [Générateur du motif](../../../experiences/glace_motif_transportable.py)

Lecture ciblée du PDF de 20 pages et du texte paginé, avec examen des énoncés, des étapes de preuve citées et des conditions du transfert de mesure. Les pages PDF 1, 2, 5, 6 et 17 ont aussi été relues en image à 200 dpi pour contrôler les définitions, les exposants, le sens des inclusions et les quantificateurs. L’index officiel associe la déclaration Lean `OAI.LogBrunnMinkowski.main` au fichier `OAI/Geometry/LogVolume/BrunnMinkowski.lean`. Il porte la mention globale `review.status: unchecked`. Cette lecture de l’index atteste le référencement de la formalisation. Je n’ai ni contrôlé un journal de compilation tiers ni compilé la déclaration localement. La contre-lecture des formules et du transfert a été faite par le rédacteur seul. La preuve analytique complète reste hors de cette vérification ciblée.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 18–20](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-logarithmic-Brunn-Minkowski-conjecture-September-23-2026/paper.pdf#page=18) et les passages de preuve ou d’application où les travaux interviennent. Les numéros entre crochets renvoient à la bibliographie du manuscrit indiqué.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Robert J. Berman et Bo Berndtsson, *Real Monge–Ampère equations and Kähler–Ricci solitons on toric log Fano varieties* | 2013 | M1 [2] · §3, p. 7. Le théorème 1.1 construit un potentiel convexe lisse dont le gradient transporte la loi vers la densité tronquée sur une boule. | à verser |
| Bo’az Klartag, *Logarithmically-concave moment measures I* | 2013 | M1 [19] · §3, p. 7, et §4, p. 9. La borne uniforme sur la hessienne du potentiel permet le passage à la limite. Le générateur est repris en coordonnées de moments. | à verser |
| Yu Wang, *On the C2,α-regularity of the complex Monge–Ampère equation* | 2012 | M1 [33] · §3, p. 8. L’estimation intérieure du corollaire 2.3 borne les dérivées secondes en norme höldérienne. | à verser |
| Xavier Fernández-Real et Xavier Ros-Oton, *Regularity theory for elliptic PDE* | 2023 | M1 [16] · §3, p. 8. Les estimations intérieures de Schauder donnent le contrôle des dérivées successives sur les compacts. | à verser |
| Max Fathi, *Stein kernels and moment maps* | 2019 | M1 [15] · §4, p. 9. Le noyau issu du transport donne l’identité d’intégration par parties contre la coordonnée. | à verser |
| Alexander Kolesnikov, Galyna Livshyts et Liran Rotem, *On p-Brunn–Minkowski and Brascamp–Lieb inequalities* | 2026 | M1 [20] · §4, p. 10. La formule de Bochner se spécialise aux coordonnées de moments et est redémontrée dans cette notation. | à verser |
| Alexander V. Kolesnikov, *Hessian metrics, CD(K,N)-spaces, and optimal transportation of log-concave measures* | 2014 | M1 [21] · §1, p. 4. Le calcul de diffusion pour la métrique hessienne est le cadre de la formule spécialisée au §4. | à verser |
| Semyon Dyatlov, *Lecture notes for 18.155: distributions, elliptic regularity, and applications to PDEs* | 2026 | M1 [14] · §5, p. 11. La régularité elliptique intérieure du théorème 14.2 donne la régularité de la solution locale. | à verser |
| Dominique Bakry et Michel Émery, *Diffusions hypercontractives* | 1985 | M1 [1] · P. 12. Le calcul de Bochner pondéré sert de modèle. Le manuscrit établit l’identité vectorielle dont il a besoin. | à verser |
| Károly J. Böröczky, Erwin Lutwak, Deane Yang et Gaoyong Zhang, *The log-Brunn–Minkowski inequality* | 2012 | M1 [6] · Corollaire 1.2 et §8.1. La monotonie des moyennes de support permet de passer du paramètre logarithmique aux puissances positives. | à verser |
| Christos Saroglou, *More on logarithmic sums of convex bodies* | 2016 | M1 [29] · §8.2. Le théorème 3.1 transporte la borne de volume aux densités paires log-concaves. Le corollaire 3.2 donne le cas des dilatations. | à verser |
| Christer Borell, *Convex measures on locally convex spaces* | 1974 | M1 [4] · §8.2, p. 17. La caractérisation des mesures log-concaves donne une densité dans le sous-espace affine qui porte la mesure. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-091/README.md`](../../../fiches/openai-math-091/README.md)
