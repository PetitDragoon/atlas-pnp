---
aliases:
  - "Famille 372 · Retrouver l’élasticité d’un solide par les forces à sa surface"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-372/README.md"
---

# Famille 372 · Retrouver l’élasticité d’un solide par les forces à sa surface

Statut — Prépublication mathématique. Appui de méthode au recollement de CYC-0040.  
Relevé — 2026-11-28  
Mots-clés — problème inverse de Calderón, élasticité isotrope, coefficients de Lamé, traction, recollement, états partagés  
Concepts — transfert, coupure, verification, modele
Repasse — 2026-12-03, GPT (repasse complète, lot 51)

## Questions et réponses

**Deux solides peuvent-ils répondre de la même façon à tous les déplacements de leur surface et avoir des élasticités différentes à l’intérieur ?** Dans le cadre lisse isotrope en dimension trois, l’égalité des réponses complètes impose l’égalité des deux coefficients, sous les conditions de positivité indiquées. La preuve compare des déplacements physiques dont les tractions coïncident au bord.

**Que détermine la réponse statique déplacement–traction d’un milieu élastique isotrope lisse en dimension trois ?** Sur le domaine borné lisse et sous les deux conditions de positivité précisées, l’opérateur complet détermine les deux coefficients de Lamé en chaque point du domaine.

**Pourquoi le mot public 0101 est-il rejeté lorsque les deux liaisons sont présentes ?** Chacune admet un témoin quand elle est seule. La première exige le couple partagé (0,1) et la deuxième le couple (1,0), ce qui empêche tout témoin simultané.

## En mots simples

On déplace la surface de deux solides et on mesure la force nécessaire pour lui donner chaque forme imposée. L’enjeu est de savoir si une différence enfouie pourrait rester invisible dans toutes ces mesures. Quand les réponses coïncident, on peut garder le même déplacement à l’extérieur en changeant de solide à l’intérieur. En choisissant plusieurs de ces déplacements, on détermine les deux propriétés élastiques dans tout le solide.

## Ce qui a débloqué

- **Familles** — local-global, transformation
- **Sphère de départ** — équations et dynamique
- **Transformation** — Comparer des solutions physiques ayant le même extérieur, puis faire varier la direction des amplitudes pour identifier les coefficients.
- **Sphère d’accueil** — analyse
- **Outil** — Construire trois familles de solutions dont les amplitudes limites forment une base locale. — ancrage : « Trois familles de solutions physiques réalisent, à la limite, une base locale d’amplitudes pour chaque direction complexe isotrope fixée. »
- **Hypothèse qui rend l’outil applicable** — Le transfert entre milieux repose sur l’accord des tractions pour les déplacements imposés au bord. — ancrage : « Les deux tractions concordent par l’hypothèse sur l’opérateur. »
- **Forme d’obstacle levé** — Déterminer les deux propriétés intérieures à partir de la seule réponse complète de la surface. — ancrage : « Sur le domaine borné lisse et sous les deux conditions de positivité précisées, l’opérateur complet détermine les deux coefficients de Lamé en chaque point du domaine. »
- **Ce que l’outil ne donne pas** — Le théorème utilise un opérateur complet et ne fixe pas de budget de mesures à précision finie.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que détermine une mesure au bord

On impose un déplacement à la surface d’un solide au repos et on relève la force par unité de surface, appelée *traction*, qu’il faut y exercer. Si deux solides répondent de façon identique à **tout** déplacement imposé, leurs propriétés élastiques coïncident-elles en chaque point intérieur ? L’unique manuscrit de la famille répond oui pour l’élasticité isotrope lisse en dimension trois. [M1, p. 1, équations (1.1) à (1.3), et p. 2, théorème 1.1]. [Prépublication d’OpenAI, version du corpus](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-Uniqueness-for-the-Smooth-Isotropic-Elasticity-Inverse-Problem-September-24-2026/article.pdf)

Le domaine $\Omega\subset\mathbb R^3$ est borné, connexe, à bord lisse, dans des coordonnées euclidiennes fixées. Pour chacun des deux milieux $j=1,2$, les coefficients de Lamé $\lambda_j,\mu_j$ sont réels et lisses jusqu’au bord, avec $\mu_j>0$ et $3\lambda_j+2\mu_j>0$ partout sur $\overline\Omega$. La donnée est l’opérateur statique complet qui envoie chaque déplacement dans $H^{1/2}(\partial\Omega;\mathbb R^3)$ sur sa traction dans $H^{-1/2}(\partial\Omega;\mathbb R^3)$. L’égalité de ces opérateurs entraîne $\lambda_1=\lambda_2$ et $\mu_1=\mu_2$ dans tout $\Omega$. L’égalité des coefficients près du bord ne figure pas parmi les hypothèses. L’entrée est un opérateur sur des espaces de dimension infinie. Le théorème ne chiffre ni le nombre de mesures de précision finie ni leur coût. [M1, p. 2, théorème 1.1 et paragraphe suivant].

## L’étape réutilisable de la preuve

L’égalité des réponses donne d’abord l’égalité de toutes les dérivées des coefficients au bord, ce qui permet de prolonger les deux milieux de façon identique à l’extérieur. Pour **toute** solution physique lisse du premier milieu sur une boule englobante, la proposition 2.2 construit une solution du second qui coïncide avec elle hors de $\overline\Omega$. On garde le champ extérieur, puis on résout à l’intérieur avec son déplacement au bord. Les deux tractions concordent par l’hypothèse sur l’opérateur. Les termes de surface s’annulent donc dans l’équation d’équilibre du champ recollé. Ce raisonnement conserve aussi la divergence réelle du déplacement à l’extérieur. La déduction à partir des seules données physiques exige cette compatibilité lorsqu’on ajoute des inconnues auxiliaires. [M1, p. 2, discussion des systèmes auxiliaires, et p. 4–5, lemme 2.1 et proposition 2.2].

L’unicité des coefficients demande d’autres étapes. Trois familles de solutions physiques réalisent, à la limite, une base locale d’amplitudes pour chaque direction complexe isotrope fixée. La comparaison obtenue en variant la direction est holomorphe, puis les équations de transport la forcent à être l’identité. L’égalité du rapport $(\lambda+\mu)/(\lambda+2\mu)$ et la propagation de la valeur extérieure de $\log\mu_1-\log\mu_2$ achèvent la preuve. [M1, p. 10, proposition 4.2, p. 16, proposition 5.3, p. 20, proposition 6.3, et p. 21–23, lemme 6.4 et § 6.3].

## Ce que le laboratoire peut reprendre

**Fait du laboratoire.** CYC-0040 remplace un bloc de clauses en gardant ses ports et les états qui apparaissent aussi dans son contexte. Une fois ces valeurs fixées, toute affectation intérieure qui satisfait le bloc se recolle à une affectation extérieure compatible. Seules les variables propres au bloc peuvent être éliminées d’emblée. [Rapport de CYC-0040](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md) · [Preuve de la projection conditionnelle](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0040.md)

**Recalcul sur le témoin.** J’ai énuméré les $2^9=512$ affectations du fichier de 19 clauses et de ses variantes où l’on retire l’une ou les deux liaisons. Sur les 16 mots publics, il en reste 12 sans liaison, 12 avec chacune prise seule et 6 avec les deux. Pour le mot $0101$, dans l’ordre $(u,x_1,x_2,x_3)$, la première transition impose $y_2=y_1\oplus1$ et le bloc impose $t=u=0$. La liaison $t=y_1$ exige donc $(y_1,y_2)=(0,1)$, tandis que $t=y_2$ exige $(1,0)$. Il n’existe aucun témoin commun. Ce calcul explique pourquoi deux verdicts publics positifs, même obtenus exactement, peuvent cacher une incompatibilité. [Fichier original de 19 clauses](../../../laboratoire/07_EXPERIMENTS/CYC-0040/chemin-deux-liaisons.cnf)

**Verdict de transfert.** La proposition 2.2 éclaire la preuve de remplacement du cycle 40 en précisant ce qu’il faut exhiber pour chaque témoin extérieur conservé. Il faut pouvoir choisir un témoin intérieur compatible sur toute la frontière de recollement. Dans le solide, le déplacement et la traction assurent cette compatibilité. Dans les clauses, elle porte sur les valeurs de tous les noms communs. Des blocs de clauses différents peuvent avoir exactement les mêmes réglages prolongeables sur leur bord. Retrouver les deux coefficients du solide exige donc une rigidité supplémentaire, propre aux équations d’élasticité. Le rapprochement n’apporte au cycle ni procédure de découverte du bloc ni borne de temps pour SAT.

**Portée des contrôles.** Lecture ciblée du texte paginé et vérification visuelle des pages PDF 1, 2 et 4. La contre-lecture a porté sur les deux inégalités strictes jusque sur le bord, sur le sens du transfert des solutions et sur la différence entre égalité des opérateurs et accord sur quelques essais. Le calcul booléen ci-dessus a été refait directement sur les clauses. L’index de formalisation fourni ne comporte pas d’entrée au titre de M1. Cette lecture et cette contre-lecture viennent du même agent. Un audit indépendant de la preuve analytique reste à faire.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les renvois des §§ 2 à 5 sur les données au bord, la régularité, la construction des solutions physiques et la variation de leur direction. [Manuscrit et références](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Global-Uniqueness-for-the-Smooth-Isotropic-Elasticity-Inverse-Problem-September-24-2026/article.pdf)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Xiaoming Tan et Genqian Liu, *Determining Lamé coefficients by the elastic Dirichlet-to-Neumann map on a Riemannian manifold* | 2023 | M1 [18] · Le th. 1.2 identifie toutes les dérivées des modules au bord et permet leur prolongement commun (lem. 2.1). | à verser |
| Gen Nakamura et Gunther Uhlmann, *Inverse problems at the boundary for an elastic medium* | 1995 | M1 [14] · Antécédent de la détermination des séries au bord, rappelé en introduction. Le lem. 2.1 emploie la formulation de Tan et Liu. | à verser |
| Yi-Hsuan Lin et Gen Nakamura, *Boundary determination of the Lamé moduli for the isotropic elasticity system* | 2017 | M1 [12] · Le lem. 2.1 renvoie aussi à la reconstruction locale au bord courbe du § 4. | à verser |
| Norbert Weck, *Außenraumaufgaben in der Theorie stationärer Schwingungen inhomogener elastischer Körper* | 1969 | M1 [19] · Introduire la divergence parmi les inconnues donne une partie principale laplacienne (§ 3). | à verser |
| Oleg Yu. Imanuvilov et Masahiro Yamamoto, *Carleman estimate for a stationary isotropic Lamé system and the applications* | 2004 | M1 [10] · Le § 1 expose cette réduction déplacement–divergence, réécrite au § 3 pour des paires physiques. | à verser |
| Mikko Salo et Leo Tzou, *Carleman estimates and inverse problems for Dirac operators* | 2009 | M1 [16] · L’estimation du lem. 2.1 à l’indice moins un contrôle le système conjugué dans l’inégalité (3.7). | à verser |
| Semyon Dyatlov, *Lecture notes for 18.155: distributions, elliptic regularity, and applications to PDEs* | 2026 | M1 [4] · Le th. 15.1 et la rem. 15.2 donnent la régularité elliptique intérieure utilisée pour les solutions distributionnelles. | à verser |
| Franc Forstnerič, *Oka manifolds* | 2009 | M1 [8] · Le th. 1.1 donne une section holomorphe du fibré des bases, d’où une matrice de transport inversible au § 4. | à verser |
| Hans Grauert, *Analytische Faserungen über holomorph-vollständigen Räumen* | 1958 | M1 [9] · Origine du principe de section holomorphe pour les fibres homogènes employé dans la construction d’une base. | à verser |
| Gregory Eskin et James Ralston, *On the inverse boundary value problem for linear isotropic elasticity* | 2002 | M1 [6] · Les développements en optique géométrique matricielle pour l’élasticité précèdent la réalisation des amplitudes par des déplacements physiques. | à verser |
| Gregory Eskin et James Ralston, *Inverse boundary value problems for systems of partial differential equations* | 2003 | M1 [7] · Les §§ 1–3 donnent les bases de transport et les développements d’ordre supérieur repris au § 4. La comparaison doit conserver la divergence physique. | à verser |
| Mihajlo Cekić, *Calderón problem for systems via complex parallel transport* | 2025 | M1 [2] · Le th. 3.4 et le lem. 4.1 de la prépublication donnent le modèle de comparaison à l’extérieur puis de variation holomorphe de la direction. | à verser |
| Gregory Eskin, *Global uniqueness in the inverse scattering problem for the Schrödinger operator with external Yang–Mills potentials* | 2001 | M1 [5] · La comparaison en paramètre complexe dont s’inspire le § 5 remonte à l’analyse des potentiels matriciels. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-372/README.md`](../../../fiches/openai-math-372/README.md)
