---
aliases:
  - "Famille 362 · Un plasma reste régulier et un bilan de flux explique une coupe de glace"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-362/README.md"
---

# Famille 362 · Un plasma reste régulier et un bilan de flux explique une coupe de glace

Statut — Appui de méthode sur le certificat de CYC-0026, déjà établi dans le laboratoire.  
Relevé — 2026-11-28  
Mots-clés — Vlasov–Maxwell relativiste, plasma sans collisions, quantité de mouvement, conservation locale, glace Ih, certificat de coupure  
Concepts — modele, borne, coupure, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 50)

## Questions et réponses

**Comment empêcher la quantité de mouvement des particules d’un plasma initialement lisse de dépasser toute borne en temps fini ?** La preuve borne par en dessous le temps nécessaire au maximum d’énergie pour passer d’un niveau au double. La somme de ces délais diverge, ce qui empêche une succession infinie de doublements en temps fini.

**La régularité globale annoncée pour le plasma relativiste exige-t-elle que les données soient petites ?** Le manuscrit traite le système à une espèce sans charge de fond pour toute amplitude, avec densité initiale lisse à support compact et champs satisfaisant les hypothèses de régularité, d’intégrabilité et de contrainte précisées dans la fiche.

**Combien de liaisons sortent de la région témoin à huit sites et neuf liaisons intérieures ?** Les huit sites de degré quatre comptent 32 incidences, dont 18 intérieures. Le bord a donc quatorze liaisons. Huit sorties prescrites excèdent la moitié autorisée.

## En mots simples

Les particules créent un champ qui agit à son tour sur leur mouvement. On suit celle qui porte le plus d’énergie à chaque instant. Chaque nouveau doublement de ce maximum exige un certain délai. Additionnés, les délais de tous les doublements dépassent toute durée finie, ce qui permet de poursuivre l’évolution.

## Ce qui a débloqué

- **Familles** — contradiction, décomposition
- **Sphère de départ** — physique mathématique
- **Transformation** — Remplacer la recherche d’un instant d’explosion par le calcul des délais entre premiers franchissements de niveaux d’énergie.
- **Sphère d’accueil** — équations et dynamique
- **Outil** — Minorer le délai entre deux premiers doublements successifs de l’énergie maximale. — ancrage : « Entre deux premiers franchissements consécutifs, le temps écoulé est au moins $c/\log(2+1024\cdot2^n)$ pour une constante $c>0$ et tout $n$ assez grand. »
- **Hypothèse qui rend l’outil applicable** — Dès qu’il y a des particules, leur support permet de suivre un maximum d’énergie. — ancrage : « Si le support des particules est non vide, on suit le maximum de leur énergie relativiste $\sqrt{1+|v|^2}$. »
- **Forme d’obstacle levé** — Empêcher l’explosion de la quantité de mouvement assez longtemps pour prolonger la solution à tout horizon fini. — ancrage : « Le support en quantité de mouvement reste donc borné à chaque horizon fini, ce qui permet de prolonger la solution. »
- **Ce que l’outil ne donne pas** — Le compact qui contient le support est choisi pour un intervalle de temps fixé.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

M1 étudie un plasma à une seule espèce, sans charge de fond. Les particules créent un champ électromagnétique qui modifie en retour leur mouvement. Peut-il apparaître une singularité en temps fini, même si l’état initial est lisse ? Le théorème 1.1 donne une réponse négative pour toute donnée admissible, quelle que soit son amplitude ou sa symétrie. L’entrée consiste en trois fonctions sur des espaces continus, sans longueur d’encodage fixée. [M1, p. 2, équations (1.1) et (1.2) ; p. 3, théorème 1.1]. [Manuscrit unique, OpenAI, 23 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-classical-solutions-of-the-three-dimensional-relativistic-Vlasov-Maxwell-system-September-23-2026/paper.pdf)

La densité initiale $f_0\geq0$ est lisse et à support compact dans les trois coordonnées de position et les trois coordonnées de quantité de mouvement $v$. Les champs initiaux $E_0,B_0$ sont lisses, de carré intégrable, et toutes leurs dérivées spatiales sont bornées. Les contraintes sont $\nabla\cdot E_0=\int f_0(\cdot,v)\,dv$ et $\nabla\cdot B_0=0$. Pour chaque tel triplet, il existe une unique solution classique globale. Pour tout $T$ fini positif, les trois fonctions sont lisses sur $[0,T]$ et le support de la densité y reste dans un même compact de l’espace des phases, qui peut dépendre de $T$. Les deux contraintes de divergence persistent à tout instant. [M1, p. 2–3, définition (1.2) et théorème 1.1]

La preuve contrôle la variation **signée** de la quantité de mouvement d’une particule. Si le support des particules est non vide, on suit le maximum de leur énergie relativiste $\sqrt{1+|v|^2}$. En cas d’explosion en temps fini, ce maximum franchirait tous les niveaux $2^n$. Entre deux premiers franchissements consécutifs, le temps écoulé est au moins $c/\log(2+1024\cdot2^n)$ pour une constante $c>0$ et tout $n$ assez grand. Ces délais ont une somme divergente. Le support en quantité de mouvement reste donc borné à chaque horizon fini, ce qui permet de prolonger la solution. Le cas sans particules relève des équations de Maxwell dans le vide. [M1, p. 4–6, stratégie et propositions 2.1–2.2]

## Ce que la conservation permet de reprendre en CYC-0026

**Dans le manuscrit.** La densité d’énergie $\mathcal U$ et le flux $\mathcal S$ des particules et des champs vérifient $\partial_s\mathcal U+\nabla_x\cdot\mathcal S=0$. Les auteurs intègrent cette loi sur une boule qui se contracte à vitesse un. La variation d’énergie dans cette boule est entièrement déterminée par le flux sur son bord mobile. Le terme dû au mouvement du bord figure bien dans l’intégrande $\mathcal U-n\cdot\mathcal S$, où $-n$ est la normale spatiale sortante. [M1, p. 8, preuve du lemme 3.1]

**Dans le laboratoire.** En glace Ih, tout site d’une orientation valide a deux entrées et deux sorties. CYC-0026 construit, à toute période paire $n\geq4$, une région de huit sites et neuf liaisons intérieures. Huit flèches déjà lues en sortent. La propagation locale et les contrôles de tranches étudiés acceptent ces lectures. [Démonstration de CYC-0026](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0026.md)

**Inférence de transfert.** L’opération commune consiste à sommer une conservation locale sur une région pour isoler son bord. Sur le graphe fixe, chaque arête intérieure apporte une sortie à une extrémité et une entrée à l’autre. Ces termes s’annulent. La somme des soldes nuls aux huit sites impose donc zéro sortie nette sur le bord. Celui-ci compte $4\times8-2\times9=14$ liaisons. Même si les six liaisons encore libres entrent toutes, le solde sortant vaut au moins $8-6=2$. C’est un certificat d’impossibilité que l’on peut vérifier dès que la région est fournie. Le lemme du plasma explique cette opération de bilan. La construction de la région, l’intégralité des flèches et la capacité de sept sorties viennent du graphe. La recherche automatique de la coupe et le coût de SAT demeurent hors de cette déduction. [[2 - Constatations du laboratoire/2026-11-28-glace-huit-lectures-toutes-periodes|Témoin du laboratoire]]

## Vérifications et verdict

J’ai relu dans le texte paginé la définition des données, la déduction par doublements et la preuve du bilan de flux, puis contrôlé sur les images des pages PDF 2, 3, 6 et 8 les signes, le sens de la borne de temps et la dépendance du compact en $T$. En période 4, j’ai rejoué le programme du laboratoire sur ses 128 sites, puis énuméré les $2^6=64$ orientations du bord libre. Leurs soldes vont de 2 à 14, aucun ne vaut zéro. Ce calcul vérifie le témoin à cette taille. La preuve de transport à toute période paire relève de CYC-0026. La minimalité à la période 4 a fait l’objet d’un autre cycle. [Programme rejoué](../../../experiences/glace_motif_transportable.py) · [[2 - Constatations du laboratoire/2026-11-28-glace-minimum-huit-periode-quatre|Résultat de CYC-0046]]

L’index officiel associe au manuscrit la déclaration Lean **OAI.RVM.global_classical_solution**, dans **OAI/Analysis/VlasovMaxwell/Main.lean**. J’ai vérifié cette entrée du catalogue. Je n’ai inspecté ni le code de la preuve ni un journal de compilation, et je n’ai pas reproduit de compilation locale. La contre-lecture ci-dessus porte sur les passages cités et le témoin, par un seul lecteur, sans audit indépendant de la preuve analytique complète.

**Verdict.** Le bilan local du lemme 3.1 éclaire exactement le certificat de coupe déjà obtenu par les agents. La régularité globale du plasma n’apporte aucune borne supplémentaire au problème de décision du laboratoire.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui emploient ces travaux. [M1, bibliographie p. 47](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-classical-solutions-of-the-three-dimensional-relativistic-Vlasov-Maxwell-system-September-23-2026/paper.pdf#page=47).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Robert T. Glassey et Walter A. Strauss, *Singularity formation in a collisionless plasma could occur only at high velocities* | 1986 | [M1, réf. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-classical-solutions-of-the-three-dimensional-relativistic-Vlasov-Maxwell-system-September-23-2026/paper.pdf#page=48) · P. 4 et 7. Le critère de prolongement ramène la régularité au support en quantité de mouvement. La représentation sur le cône élimine les dérivées de la densité. | à verser |
| Dustin Lazarovici, *A particle approximation for the relativistic Vlasov–Maxwell dynamics* | 2016 | [M1, réf. 14](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-classical-solutions-of-the-three-dimensional-relativistic-Vlasov-Maxwell-system-September-23-2026/paper.pdf#page=48) · P. 8. Le changement de variables vers les étiquettes des particules sources intervient dans le calcul des potentiels retardés. | à verser |
| Jonathan Luk et Robert M. Strain, *A new continuation criterion for the relativistic Vlasov–Maxwell system* | 2014 | [M1, réf. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-classical-solutions-of-the-three-dimensional-relativistic-Vlasov-Maxwell-system-September-23-2026/paper.pdf#page=48) · P. 4, 7, 15 et 47. La décomposition des champs sur le cône et la formulation précise du critère de prolongement permettent de conclure pour les données du manuscrit. | à verser |
| Louis Nirenberg, *On elliptic partial differential equations* | 1959 | [M1, réf. 17](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-classical-solutions-of-the-three-dimensional-relativistic-Vlasov-Maxwell-system-September-23-2026/paper.pdf#page=48) · P. 43. L’inégalité d’interpolation des dérivées entières borne les commutateurs lors du redémarrage de la solution. | à verser |
| Christophe Pallard, *On the boundedness of the momentum support of solutions to the relativistic Vlasov–Maxwell system* | 2005 | [M1, réf. 18](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-classical-solutions-of-the-three-dimensional-relativistic-Vlasov-Maxwell-system-September-23-2026/paper.pdf#page=49) · P. 15. Le changement de variables le long d’une caractéristique sert à intégrer les contributions du cône. | à verser |
| Christophe Pallard, *A refined existence criterion for the relativistic Vlasov–Maxwell system* | 2015 | [M1, réf. 19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-classical-solutions-of-the-three-dimensional-relativistic-Vlasov-Maxwell-system-September-23-2026/paper.pdf#page=49) · P. 12. La tangence du noyau au cône permet l’estimation de la composante tangentielle de la force. | à verser |
| K. Pfaffelmoser, *Global classical solutions of the Vlasov–Poisson system in three dimensions for general initial data* | 1992 | [M1, réf. 20](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-classical-solutions-of-the-three-dimensional-relativistic-Vlasov-Maxwell-system-September-23-2026/paper.pdf#page=49) · P. 13. Le temps de résidence à vitesse relative donnée inspire le découpage des interactions. Les estimations retardées sont établies dans le manuscrit. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-362/README.md`](../../../fiches/openai-math-362/README.md)
