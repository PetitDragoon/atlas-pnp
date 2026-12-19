---
aliases:
  - "Famille 363 · Deux évolutions d’un même gaz respectent les lois de conservation"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-363/README.md"
---

# Famille 363 · Deux évolutions d’un même gaz respectent les lois de conservation

Statut — Lecture ciblée de deux prépublications. Appui de méthode pour le certificat de coupure de CYC-0026.  
Relevé — 2026-11-28  
Mots-clés — équation de Boltzmann, sphères dures, non-unicité, bilan local, flux, glace  
Concepts — modele, coupure, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 50)

## Questions et réponses

**Deux gaz qui partent exactement du même état peuvent-ils évoluer différemment tout en respectant les mêmes bilans locaux ?** Les auteurs construisent une donnée initiale commune à deux solutions globales qui respectent les cinq bilans. Les collisions amplifient une population dont la taille initiale tend vers zéro, et la différence subsiste sur un ensemble de mesure positive.

**Les lois de conservation garantissent-elles l’unicité des solutions admissibles du gaz de Boltzmann étudié ?** Les manuscrits donnent une même donnée initiale admettant deux solutions globales. Le premier les distingue sur un ensemble de mesure positive en temps, position et vitesse.

**Pourquoi la somme des bilans de masse du réseau ne conserve-t-elle que les flèches du bord ?** Une flèche interne apporte une entrée et une sortie dans la même région. Son poids net est nul, si bien qu’une orientation valide exige autant d’entrées que de sorties sur le bord.

## En mots simples

On prépare deux suites de jets de gaz qui tendent vers le même état initial. Dans l’une des suites, on ajoute une population de particules chaudes de plus en plus petite. Les collisions amplifient son effet au point que les deux évolutions restent distinctes à la limite. Le contrôle des particules rapides permet pourtant de conserver les bilans locaux dans les deux évolutions.

## Ce qui a débloqué

- **Familles** — construction, compacité et limite
- **Sphère de départ** — physique mathématique
- **Transformation** — Faire tendre vers le même état initial deux préparations du gaz et suivre l’effet d’une petite population chaude jusque dans leurs limites.
- **Sphère d’accueil** — équations et dynamique
- **Outil** — Au passage à la limite, contrôler le moment d’ordre trois pour transmettre le bilan d’énergie. — ancrage : « Au passage à la limite, le contrôle du moment d’ordre trois permet de conserver le flux d’énergie, produit de la vitesse par l’énergie cinétique. »
- **Hypothèse qui rend l’outil applicable** — La construction part de deux approximations où la différence de population chaude disparaît initialement. — ancrage : « Une série d’approximations commence sans particules « chaudes », une autre avec une population additionnelle qui tend vers zéro. »
- **Forme d’obstacle levé** — Distinguer deux évolutions issues de la même donnée sur un ensemble de mesure positive. — ancrage : « Sous les mêmes conditions de finitude, il existe une donnée initiale pour laquelle deux solutions globales diffèrent sur un ensemble de mesure strictement positive en temps, position et vitesse. »
- **Ce que l’outil ne donne pas** — Pour le réseau discret, sommer les bilans vérifie la région fournie par le laboratoire. Sa découverte constitue une autre étape.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontrent les manuscrits

Si l’on connaît la densité initiale d’un gaz, son évolution est-elle déterminée par l’équation des collisions et les lois de conservation ? Les auteurs construisent une densité initiale qui admet deux évolutions. La position est périodique en trois dimensions, et la vitesse varie dans tout l’espace à trois dimensions. La donnée initiale est une fonction sur cet espace continu. Les petites échelles spatiales de la construction sont en nombre infini. Les théorèmes ne comportent donc aucun paramètre de taille d’entrée binaire.

**M2, le premier résultat.** Il existe une densité initiale positive ou nulle, à support borné en vitesse, de masse, d’énergie cinétique et d’entropie absolue finies, qui admet au moins deux solutions globales admissibles. Toutes deux conservent localement la masse et globalement la quantité de mouvement. Elles satisfont à tout instant une inégalité d’énergie et une inégalité d’entropie avec dissipation. Sur un même intervalle initial, toutes deux sont fortement continues en temps dans la norme intégrale et leurs gains et pertes de collision sont séparément intégrables. Dans la construction, on approche la même donnée par des jets de gaz étroits. Une série d’approximations commence sans particules « chaudes », une autre avec une population additionnelle qui tend vers zéro. Les collisions amplifient cette population. Les auteurs doivent encore prouver que son effet subsiste dans la limite pour obtenir deux solutions distinctes. [M2, p. 3, théorème 1.1, p. 4–5, §§ 1.2–1.3, et p. 8, définition 2.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-for-the-periodic-hard-sphere-Boltzmann-equation-September-23-2026/paper.pdf)

**M1, le renforcement.** Sous les mêmes conditions de finitude, il existe une donnée initiale pour laquelle deux solutions globales diffèrent sur un ensemble de mesure strictement positive en temps, position et vitesse. Toutes deux sont fortement continues pour tout temps et vérifient les cinq bilans locaux exacts, y compris leur valeur initiale. On compte un bilan pour la masse, trois pour les composantes de la quantité de mouvement et un pour l’énergie cinétique. Pour chaque horizon fini et chaque exposant réel $k\geq0$, le gain et la perte de collision restent intégrables avec le poids $(1+|v|^2)^{k/2}$, où $v$ désigne la vitesse. Pour prolonger le contrôle, les auteurs entourent les jets d’un gaz proche de l’équilibre et fixent pour chaque échelle le moment où son jet rejoint le reste du gaz. Au passage à la limite, le contrôle du moment d’ordre trois permet de conserver le flux d’énergie, produit de la vitesse par l’énergie cinétique. [M1, p. 4–5, définition 1.1 et théorème 1.2, p. 5–6, § 1.2, et p. 44, § 8.5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-with-local-conservation-for-the-hard-sphere-Boltzmann-equation-October-5-2026/paper.pdf)

## Ce que le bilan de masse apporte au certificat de glace

**Fait du manuscrit.** Dans M1, choisir le poids de masse égal à un dans l’identité (1.4) élimine la contribution des collisions. Pour un poids spatial lisse, indépendant du temps, la variation de la masse ainsi pondérée dépend du flux de transport là où ce poids varie. Une région peut donc être sondée par un poids qui vaut un à l’intérieur et décroît vers zéro dans une bande près du bord. L’identité admet une variation de masse dans la région au cours du temps. [M1, p. 5, équation (1.4), et p. 44, justification du passage à la limite](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-with-local-conservation-for-the-hard-sphere-Boltzmann-equation-October-5-2026/paper.pdf)

**Fait du laboratoire.** Dans la glace de CYC-0026, chaque site impose exactement deux entrées et deux sorties. En additionnant cette égalité sur une région, chaque liaison intérieure intervient une fois dans chaque sens du bilan et disparaît. Il reste un nombre égal de flèches entrantes et sortantes sur le bord. Pour toute période paire d’au moins quatre, le cycle construit une région de huit sites avec neuf liaisons intérieures. Son bord compte donc $4\times8-2\times9=14$ liaisons. Huit flèches déjà imposées en sortent. [Démonstration de CYC-0026](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0026.md)

**Transfert et test.** L’opération commune consiste à pondérer un bilan local pour éliminer les contributions intérieures. Sur le graphe, on remplace le poids lisse par l’indicatrice exacte de la région. Il faut en outre la règle des deux entrées et deux sorties, qui rend nul le bilan à chaque site, et une orientation de valeur un par liaison. Avec le générateur du cycle en période quatre, j’ai repris les quatorze liaisons du bord et énuméré les $2^6=64$ orientations des six liaisons libres. Le flux net sortant minimal vaut $8-6=2$. Aucune orientation du bord n’atteint zéro. Ce calcul vérifie le rejet dès que la région est fournie. Sa découverte et la persistance de sa géométrie à toute période paire relèvent de la preuve du laboratoire. [Générateur du motif](../../../experiences/glace_motif_transportable.py)

**Verdict.** Le bilan faible de M1 éclaire une étape déjà démontrée de CYC-0026, la vérification d’une coupure par annulation des flux intérieurs. La non-unicité des solutions de Boltzmann n’apporte ni ce motif discret ni une conclusion sur la complexité de SAT.

## Contrôles de lecture

Les pages des deux théorèmes ont été relues sur les images des originaux et confrontées aux textes paginés. La contre-lecture a porté sur le support en vitesse de la donnée initiale, la durée de la continuité forte, la différence entre égalités locales et inégalités globales et le signe du flux sur le témoin discret. Le calcul des 64 orientations porte sur la période quatre. L’index de formalisation fourni ne contient pas d’entrée repérée sous les intitulés de cette famille. Lecture par un seul intervenant, sans audit indépendant des démonstrations ni compilation Lean. Les références renvoient à la révision `3344da59991ed94f9ba711217b29c1d760badfa6`.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages où chacun emploie ces travaux. [M1, bibliographie p. 77](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-with-local-conservation-for-the-hard-sphere-Boltzmann-equation-October-5-2026/paper.pdf#page=77) · [M2, bibliographie p. 64](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-for-the-periodic-hard-sphere-Boltzmann-equation-September-23-2026/paper.pdf#page=64).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Wolfgang Doblin, *Éléments d’une théorie générale des chaînes simples constantes de Markoff* | 1940 | [M1, réf. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-with-local-conservation-for-the-hard-sphere-Boltzmann-equation-October-5-2026/paper.pdf#page=78) · M1, p. 68, et M2, p. 55. Une masse commune à toutes les lois de transition force le mélange des vitesses après plusieurs collisions. | à verser |
| Renjun Duan, Feimin Huang, Yong Wang et Tong Yang, *Global well-posedness of the Boltzmann equation with large amplitude initial data* | 2017 | [M1, réf. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-with-local-conservation-for-the-hard-sphere-Boltzmann-equation-October-5-2026/paper.pdf#page=78) · M1, p. 31. Le contrôle du gain le long des trajectoires reprend le principe des estimations par petite entropie et l’adapte aux jets froids. | à verser |
| Irene M. Gamba, Vladislav Panferov et Cédric Villani, *Upper Maxwellian bounds for the spatially homogeneous Boltzmann equation* | 2009 | [M1, réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-with-local-conservation-for-the-hard-sphere-Boltzmann-equation-October-5-2026/paper.pdf#page=78) · M1, p. 8, et M2, p. 9. La représentation du gain par intégration sur des plans de vitesses est recalculée dans la normalisation des deux articles. | à verser |
| François Golse, Pierre-Louis Lions, Benoît Perthame et Rémi Sentis, *Regularity of the moments of the solution of a transport equation* | 1988 | [M1, réf. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-with-local-conservation-for-the-hard-sphere-Boltzmann-equation-October-5-2026/paper.pdf#page=78) · M1, p. 41, et M2, p. 31. La compacité des moyennes en vitesse permet de passer à la limite dans l’équation de transport. | à verser |
| OpenAI, *Nonuniqueness for the periodic hard-sphere Boltzmann equation* | 2026 | [M1, réf. 16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-with-local-conservation-for-the-hard-sphere-Boltzmann-equation-October-5-2026/paper.pdf#page=78) · M1, p. 5, 39–44 et 75. Les suites avec ou sans population chaude, leur compacité et la séparation des limites reprennent la construction de M2. | [Fiche de famille](#ce-que-démontrent-les-manuscrits) |
| Ronald J. DiPerna et Pierre-Louis Lions, *On the Cauchy problem for Boltzmann equations: Global existence and weak stability* | 1989 | [M2, réf. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-for-the-periodic-hard-sphere-Boltzmann-equation-September-23-2026/paper.pdf#page=64) · M2, p. 34. L’existence globale des solutions renormalisées permet de prolonger les solutions construites sur l’intervalle initial. | à verser |
| Ronald J. DiPerna et Pierre-Louis Lions, *Global solutions of Boltzmann’s equation and the entropy inequality* | 1991 | [M2, réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-for-the-periodic-hard-sphere-Boltzmann-equation-September-23-2026/paper.pdf#page=64) · M2, p. 34. Le prolongement renormalisé conserve l’inégalité d’entropie avec dissipation. | à verser |
| C. David Levermore et Nader Masmoudi, *From the Boltzmann equation to an incompressible Navier–Stokes–Fourier system* | 2010 | [M2, réf. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Nonuniqueness-for-the-periodic-hard-sphere-Boltzmann-equation-September-23-2026/paper.pdf#page=64) · M2, p. 34. La formulation périodique du théorème d’existence fixe les bilans et les conditions du raccord au temps final. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-363/README.md`](../../../fiches/openai-math-363/README.md)
