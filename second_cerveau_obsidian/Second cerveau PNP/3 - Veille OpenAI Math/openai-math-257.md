---
aliases:
  - "Famille 257 · Un groupe hyperbolique sans action géométrique CAT(0)"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-257/README.md"
---

# Famille 257 · Un groupe hyperbolique sans action géométrique CAT(0)

Statut — Prépublication étudiée. Appui local à CYC-0006 pour les graphes de variables planaires.  
Relevé — 2026-11-28  
Mots-clés — groupe hyperbolique, courbure, remplissage linéaire, séparateur planaire, largeur de frontière  
Concepts — modele, coupure, borne, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 40)

## Questions et réponses

**Si toute boucle se remplit avec un nombre de triangles proportionnel à sa longueur, le groupe agit-il toujours géométriquement sur un espace propre et complet de courbure non positive ?** Le manuscrit construit un complexe fini de dimension deux où cette borne de remplissage vaut. Son groupe ne possède aucune action géométrique sur un tel espace, quelle qu’en soit la dimension.

**Une inégalité linéaire de remplissage des disques force-t-elle l’existence d’un modèle localement CAT(0) fini ?** Le manuscrit construit un complexe fini asphérique de dimension deux vérifiant ce remplissage, alors que son groupe hyperbolique ne possède aucune action géométrique sur un espace CAT(0) propre complet.

**Sous quelle hypothèse le séparateur employé dans la preuve aide-t-il CYC-0006 ?** Lorsque le graphe de variables est planaire, le séparateur fournit un choix de coupure pour organiser les fusions. La promesse de planarité conditionne cet usage.

## En mots simples

Une boucle courte peut toujours être comblée à peu de frais dans le complexe construit. On pourrait chercher un espace à courbure non positive dont les symétries réalisent le groupe. La construction impose aux déplacements des contraintes que toute réalisation devrait respecter. En passant à la limite, elles obligeraient deux vecteurs à pointer en sens opposés tout en formant un angle qui ne dépasse pas un angle droit.

## Ce qui a débloqué

- **Familles** — probabilités, compacité et limite
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Choisir au hasard les relations imposées par un graphe d’incidences. — ancrage : « La preuve choisit des présentations aléatoires à partir d’un graphe d’incidences. »
- **Hypothèse qui rend l’outil applicable** — Fixer les paramètres dans le régime où le remplissage linéaire et l’asphéricité sont simultanément probables. — ancrage : « Pour des paramètres positifs suffisamment petits fixés avec $\beta>7\alpha$, la probabilité d’asphéricité et de remplissage linéaire tend vers un quand la taille de l’alphabet croît. »
- **Forme d’obstacle levé** — Écarter en même temps les réalisations en toute dimension par deux contraintes incompatibles à la limite. — ancrage : « Si une infinité de groupes ainsi choisis admettaient une action, leurs configurations normalisées produiraient à la limite deux vecteurs unitaires dont le produit scalaire devrait être à la fois positif ou nul et égal à $-1$. »
- **Ce que l’outil ne donne pas** — La construction ne chiffre pas la taille du complexe.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat du manuscrit

Peut-on réaliser tout groupe hyperbolique comme groupe de symétries d’un espace où les triangles géodésiques sont au plus aussi épais que leurs triangles de comparaison euclidiens ? Pour une action géométrique, on exige que les symétries soient des isométries et que l’action soit propre et de quotient compact. OpenAI construit un contre-exemple, sans restriction de dimension sur l’espace où le groupe tenterait d’agir. [M1, p. 2–3, théorème 1.1 et commentaire]

Il existe un complexe simplicial fini, connexe et asphérique $K$ de dimension deux et une constante finie $C$ tels que toute boucle d’arêtes de longueur $\ell$ dans le revêtement universel borde un disque combinatoire d’au plus $C\ell$ triangles. Son groupe fondamental est hyperbolique et n’admet aucune action géométrique sur aucun espace CAT(0) propre et complet. Même en remplaçant $K$ par un complexe simplicial fini du même type d’homotopie, on ne peut lui donner une métrique géodésique localement CAT(0), ni localement CAT(−1), induisant sa topologie. La taille de $K$ n’est pas effective. La constante de remplissage peut dépendre de la présentation choisie. [M1, p. 2, théorème 1.1, et p. 41, remarque 7.4] [Manuscrit unique, version du 25 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-hyperbolic-group-with-no-geometric-CAT0-action-September-25-2026/paper.pdf)

La preuve choisit des présentations aléatoires à partir d’un graphe d’incidences. Pour des paramètres positifs suffisamment petits fixés avec $\beta>7\alpha$, la probabilité d’asphéricité et de remplissage linéaire tend vers un quand la taille de l’alphabet croît. Pour exclure les actions, les auteurs fixent à chaque étape une liste finie de tests, puis les paramètres et enfin la taille de l’alphabet. Si une infinité de groupes ainsi choisis admettaient une action, leurs configurations normalisées produiraient à la limite deux vecteurs unitaires dont le produit scalaire devrait être à la fois positif ou nul et égal à $-1$. Cela exclut les actions pour tout indice suffisamment grand de la suite sélectionnée. [M1, p. 9, théorème 3.1, p. 25, proposition 4.5, p. 37–39, proposition 6.5, p. 39–40, lemme 7.1 et proposition 7.2]

## Le séparateur et les fusions du laboratoire

**Dans M1.** Pour tout degré maximal fini $D$ et tout $\eta>0$, on peut partitionner un multigraphe planaire à $A$ sommets de degré au plus $D$ en parties de taille bornée par une constante dépendant de $D,\eta$, en coupant au plus $\eta A$ arêtes. La preuve utilise le séparateur de Lipton et Tarjan. Sur $q$ sommets, retirer au plus $2\sqrt{2q}$ sommets sépare deux ensembles sans arête entre eux, chacun d’effectif au plus $2q/3$. Dans le diagramme du manuscrit, les sommets représentent les faces et les arêtes leurs contacts. Chaque contact coupé apparaît sur les deux nouveaux bords. [M1, p. 16–17, lemme 3.8 et preuve du théorème 3.1]

**Dans CYC-0006.** Le graphe primal relie deux variables présentes dans la même clause. Un ordre d’élimination de petite largeur borne les frontières des fusions. Le cycle vérifie l’ordre en reliant les voisins restants de chaque variable avant de la supprimer. Son constructeur par séparateurs garantit un calcul polynomial dans le régime de largeur logarithmique. [Rapport du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0006.md) · [Algorithme et certificat](../../../laboratoire/07_EXPERIMENTS/CYC-0006/separateurs.md)

**Transfert.** Si le graphe primal est planaire, la séparation en sommets utilisée dans la preuve donne une règle pour choisir les variables à fixer. Aucune clause ne touche les deux côtés hors du séparateur, car deux de ses variables y formeraient une arête. À valeurs du séparateur fixées, les deux calculs sont donc indépendants. En répétant la coupure, une branche conserve au plus $2\sqrt{2n}\sum_{j\ge0}(\sqrt{2/3})^j=O(\sqrt n)$ variables de séparateurs pour $n$ variables initiales. Cette borne sur la largeur d’un plan autorise des tables de taille $2^{O(\sqrt n)}$. Elle ne garantit ni la largeur logarithmique recherchée pour un coût polynomial ni que le sélecteur existant choisira ce plan. Le témoin à parités de CYC-0006 contient, dès cinq variables publiques, la clique à dix arêtes sur ces cinq sommets, au-delà du plafond planaire de neuf.

**Test calculé.** Sur le chemin triangulé à 20 sommets du test local, le constructeur donne une largeur vérifiée de 2. Pour tester la traduction aux clauses, j’ai pris les 18 clauses positives sur trois positions successives et fixé les positions 10 et 11 (numérotation à partir de 1). Il reste neuf variables de chaque côté. Pour les quatre valeurs $00,01,10,11$ des deux positions, les produits des nombres de prolongements sont respectivement $149^2$, $230\times274$, $274\times230$ et $274^2$. Leur somme, 223 317, coïncide avec le dénombrement direct des mots sans trois zéros consécutifs parmi les $2^{20}$ mots. Cette expérience contrôle une fusion précise.

**Verdict.** La preuve du lemme 3.8 fournit à CYC-0006 une façon de choisir les coupures sous promesse de planarité. Le théorème sur les groupes ne décide aucune instance SAT du laboratoire et le cycle conserve son niveau.

**Contrôles.** Lecture ciblée du texte paginé de M1 (43 pages), relecture sur les images du PDF à 200 ppp du théorème p. 2 et du calcul de coupe p. 17, contre-lecture de l’ordre des choix et de la portée du certificat. L’index officiel fourni, `formalization.yaml`, répertorie la déclaration Lean `OAI.HyperbolicObstruction.main` dans `OAI/Geometry/HyperbolicGroups/Main.lean`. Aucune compilation locale ni vérification d’une compilation tierce n’a été effectuée. Le contrôle du transfert et le test de comptage sont ceux d’un seul lecteur.

## Travaux antérieurs employés

Liste établie d’après la bibliographie et les passages d’emploi du manuscrit [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-hyperbolic-group-with-no-geometric-CAT0-action-September-25-2026/paper.pdf). Les numéros entre crochets renvoient aux références de chaque manuscrit.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Sylwia Antoniuk, Ehud Friedgut et Tomasz Łuczak, *A sharp threshold for collapse of the random triangular group* | 2017 | Le décompte des occurrences répétées fournit un modèle pour compter les contraintes d’un diagramme aléatoire. (M1 [1]) | à verser |
| Werner Ballmann, *Lectures on Spaces of Nonpositive Curvature* | 1995 | Le cas d’égalité pour un triangle de comparaison donne la rigidité plate employée au lemme 6.1. (M1 [2]) | à verser |
| Martin R. Bridson et André Haefliger, *Metric Spaces of Non-Positive Curvature* | 1999 | Les comparaisons de triangles et l’équivalence entre remplissage linéaire et hyperbolicité servent à construire puis à identifier le contre-exemple. (M1 [5] · M1, p. 41) | à verser |
| Nicola Gigli et Francesco Nobili, *A differential perspective on gradient flows on CAT(κ)-spaces and applications* | 2021 | La concavité du produit scalaire dans un cône tangent intervient dans l’estimation des configurations. (M1 [7]) | à verser |
| Mikhail Gromov, *Hyperbolic groups* | 1987 | L’équivalence fondamentale entre remplissage linéaire et hyperbolicité identifie le groupe obtenu. (M1 [8]) | à verser |
| Mikhail Gromov, *Random walk in random groups* | 2003 | La première variation de l’énergie caractérise un point de base minimisant dans le cône tangent. (M1 [9]) | à verser |
| Allen Hatcher, *Algebraic Topology* | 2002 | Le théorème 2C.5 donne un modèle simplicial fini de même dimension que le complexe cellulaire. (M1 [10]) | à verser |
| Hiroyasu Izeki et Shin Nayatani, *Combinatorial harmonic maps and discrete-group actions on Hadamard spaces* | 2005 | Les applications harmoniques discrètes fournissent le cadre de la minimisation d’énergie pour l’action. (M1 [12]) | à verser |
| Bruce Kleiner et Bernhard Leeb, *Rigidity of quasi-isometries for symmetric spaces and Euclidean buildings* | 1997 | La description des cônes tangents justifie le passage à ces espaces dans les comparaisons. (M1 [13]) | à verser |
| Richard J. Lipton et Robert Endre Tarjan, *A separator theorem for planar graphs* | 1979 | Le séparateur planaire découpe le graphe dual en petits morceaux en contrôlant le nombre de contacts coupés. (M1 [14] · M1, p. 16–17) | à verser |
| Yann Ollivier, *Sharp phase transition theorems for hyperbolicity of random groups* | 2004 | La méthode de comptage des contraintes dans les diagrammes tient compte des occurrences répétées. (M1 [15]) | à verser |
| Karl-Theodor Sturm, *Probability measures on metric spaces of nonpositive curvature* | 2003 | L’estimation de la moyenne inductive contrôle les configurations de variance unité. (M1 [19] · M1, p. 28) | à verser |

## Liaisons

- précise : [[1 - Fiches de fond/32-choisir-arbre-et-supports|Choisir l’arbre des clauses et éprouver le choix du format de SAT]] (précise comment choisir une coupure sur un graphe de variables planaire pour)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-257/README.md`](../../../fiches/openai-math-257/README.md)
