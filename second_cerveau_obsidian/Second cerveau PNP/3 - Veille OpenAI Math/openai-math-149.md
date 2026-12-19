---
aliases:
  - "Famille 149 · Des concentrations bornées au bilan d’une coupe"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-149/README.md"
---

# Famille 149 · Des concentrations bornées au bilan d’une coupe

Statut — Appui local au certificat de coupe de CYC-0026.  
Relevé — 2026-11-28  
Mots-clés — action de masse, réversibilité faible, permanence, flux orienté, glace Ih  
Concepts — uniforme, borne, coupure, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 29)

## Questions et réponses

**Comment empêcher chaque concentration de s’approcher de zéro ou de croître sans borne, avec les mêmes bornes finales pour tous les départs compatibles ?** Un premier piège compact dans la région positive contient le point initial. À taux fixés, le second résultat fait entrer chaque trajectoire d’une même classe dans un compact commun, après un temps qui peut dépendre de son départ.

**Comment décomposer un bilan de flux sur des niveaux de potentiel en contributions de coupes ?** Pour chaque arc, écrire la différence de potentiel entre ses extrémités comme somme des écarts de niveaux franchis, avec leur signe. En regroupant par seuil, on retrouve le flux net traversant chaque coupe.

**Que certifie le bilan d’une région déjà proposée dans le réseau de glace ?** La conservation des quotas impose un flux net nul. Si les liaisons encore libres ne peuvent compenser les orientations imposées, la région certifie l’impossibilité et son bord suffit à la vérifier.

## En mots simples

Une région fermée peut retenir une trajectoire et garder chaque concentration à distance de zéro. Si l’on choisit cette région d’après le point de départ, ses bornes peuvent changer avec lui. Pour obtenir des bornes communes, on suit une quantité qui augmente hors de son plateau. En passant par plusieurs échelles, chaque trajectoire finit par entrer dans la même région de sa classe.

## Ce qui a débloqué

- **Familles** — flot et potentiel, construction
- **Sphère de départ** — équations et dynamique
- **Transformation** — Enfermer les trajectoires dans des polytopes de l’orthant positif et contrôler leur entrée dans le plateau commun à une classe.
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — La fonction construite à chaque échelle croît à une vitesse strictement positive hors de son plateau dans la boîte considérée. — ancrage : « M1 reprend la construction affine de M2 et montre qu’à chaque échelle la fonction utilisée dans la preuve croît à une vitesse minorée strictement hors de son plateau, dans la classe et la boîte considérées. »
- **Hypothèse qui rend l’outil applicable** — La réversibilité faible fournit, pour chaque réaction, un chemin orienté de retour. — ancrage : « La réversibilité faible signifie que chaque réaction admet un chemin orienté de retour. »
- **Forme d’obstacle levé** — Il fallait remplacer le piège qui dépend du départ par un plateau atteint à terme dans toute la classe. — ancrage : « Le passage par plusieurs échelles mène au plateau commun. »
- **Ce que l’outil ne donne pas** — La dépendance du temps d’entrée en l’état initial demeure.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict.** Une identité de la preuve de M2 retrouve, sur la région fournie par les agents, les deux sorties excédentaires qui interdisent toute orientation équilibrée. Les théorèmes de permanence portent sur des trajectoires continues et ne donnent aucune borne de complexité pour SAT.

## Ce que démontrent les manuscrits

Les données sont un nombre fini \(d\geq1\) d’espèces, un ensemble fini de complexes (vecteurs de \(d\) entiers naturels), des réactions orientées entre eux et des taux constants strictement positifs. La réversibilité faible signifie que chaque réaction admet un chemin orienté de retour. Si \(S\) est l’espace engendré par les différences « complexe d’arrivée moins complexe de départ », les concentrations issues d’un point positif \(c\) évoluent dans sa classe \(P=(c+S)\cap\mathbb R^d_{>0}\). Cette classe peut être non bornée. [M1, p. 1, §1.1]

**M2, 25 septembre 2026.** Pour chaque état initial strictement positif \(x^0\), il existe un nombre \(\varepsilon\in(0,1)\) tel que l’unique solution existe pour tout \(t\geq0\) et satisfait \(\varepsilon\leq x_i(t)\leq\varepsilon^{-1}\) pour chaque espèce et dès le départ. La borne peut dépendre de \(x^0\). La preuve construit un polytope compact, convexe et invariant qui contient ce point et reste dans l’orthant strictement positif. [M2, p. 1, théorème 1.1 et p. 13, proposition 3.3] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Boundedness-and-persistence-of-weakly-reversible-mass-action-systems-September-25-2026/paper.pdf)

**M1, 5 octobre 2026.** Pour chaque classe positive \(P\), il existe un même compact convexe non vide et invariant \(K_P\subset P\). Pour tout \(x^0\in P\), la solution unique, positive et globale appartient à \(K_P\) à tout instant \(t\geq T(x^0)\), pour un temps d’entrée fini. Dès lors, une même paire de bornes \(\varepsilon_P,\varepsilon_P^{-1}\) vaut pour toutes les trajectoires de cette classe à taux fixés. M1 reprend la construction affine de M2 et montre qu’à chaque échelle la fonction utilisée dans la preuve croît à une vitesse minorée strictement hors de son plateau, dans la classe et la boîte considérées. Le passage par plusieurs échelles mène au plateau commun. L’énoncé laisse le temps d’entrée dépendre du point de départ. [M1, p. 2, théorème 1.1, p. 10–11, proposition 3.2 et lemme 3.3, p. 12–13, §4] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Permanence-in-Weakly-Reversible-Mass-Action-Systems-October-5-2026/permanence.pdf)

## L’identité réutilisable et son test

**Dans M2.** Attribuons un niveau \(a(v)\) à chaque sommet d’un graphe orienté fini et un flux \(f_e\) à chaque arc \(e\). Un arc de source \(s\) et de cible \(t\) contribue \(f_e(a(t)-a(s))\). Sa différence de niveau est la somme signée des écarts entre niveaux successifs qu’il traverse. Si \(\alpha_1<\cdots<\alpha_q\) sont les niveaux distincts et \(Q_j\) le flux montant moins le flux descendant à travers le seuil \(\alpha_j\), on obtient

\[
\sum_{e:s\to t} f_e\bigl(a(t)-a(s)\bigr)
=\sum_{j=1}^{q-1}(\alpha_{j+1}-\alpha_j)Q_j .
\]

Dans le manuscrit, \(f_e=\kappa_e w_s\). Le chemin de retour assure une traversée montante dès qu’il y en a une descendante. Pour obtenir le signe du bilan, M2 demande en outre \(w_z\leq\delta w_u\) pour **toute** paire de niveaux \(a(u)<a(z)\) et, en présence d’arcs, \(\delta\sum_e\kappa_e<\min_e\kappa_e\). Une seule traversée montante domine alors la somme descendante. L’égalité ci-dessus résulte déjà du regroupement fini des contributions, avant toute comparaison des poids. [M2, p. 11–12, lemme 3.1, équations (3.10)–(3.11)]

**Dans le laboratoire.** Le cycle 26 construit, à toute période paire \(n\geq4\), une région \(R\) de huit sites à quatre voisins, reliés par neuf liaisons internes. Son bord contient donc \(4\times8-2\times9=14\) liaisons. Huit flèches déjà lues sortent de la région. Chaque site doit recevoir et émettre deux flèches. [Démonstration de CYC-0026](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0026.md)

**Transfert et vérification.** Prenons \(a=0\) dans \(R\), \(a=1\) à l’extérieur et un flux unité par flèche. La somme de gauche est nulle pour toute orientation équilibrée, puisque chaque sommet y contribue son niveau multiplié par « entrées moins sorties ». La somme de droite a un seul terme, « sorties de \(R\) moins entrées dans \(R\) ». Avec \(k\) des six flèches libres dirigées vers l’extérieur, ce terme vaut \(8+k-(6-k)=2+2k\). Sur le graphe régénéré en période 4, l’énumération des \(2^6=64\) choix du bord donne les valeurs de 2 à 14 par pas de deux, avec les multiplicités \(1,6,15,20,15,6,1\). Le solveur de flot confirme le refus et produit une orientation complète après chacun des huit retraits possibles d’une lecture. [[2 - Constatations du laboratoire/2026-11-28-glace-huit-lectures-toutes-periodes|Témoin, données et programme de CYC-0026]]

**Portée.** L’identité vérifie le certificat une fois \(R\) donné. Le zéro exigé vient des quotas de la glace. Appliquer aussi l’inégalité de domination de M2 avec des poids et taux tous égaux à un demanderait simultanément \(\delta\geq1\) et \(\delta|E|<1\), ce qui est impossible ici. Le calcul ne découvre donc pas la région, ne fixe pas le nombre minimal de lectures aux grandes périodes et n’améliore pas le coût du solveur.

**Contrôles de lecture.** Les repères utilisent les pages PDF des textes paginés de M1 (13 pages) et M2 (16 pages). Les deux théorèmes 1.1 et les hypothèses, signes et seuils de l’identité ont été relus sur les rendus à 200 ppp de M1 p. 2 et M2 p. 1, 11 et 12. La contre-lecture a porté sur la dépendance en \(x^0\) et sur le passage de l’égalité au signe du flux. Le calcul local porte sur la période 4. L’extension à toute période paire \(n\geq4\) provient de la démonstration du laboratoire. Aucun des deux titres n’a été retrouvé dans l’index Lean fourni. Ces contrôles relèvent d’une lecture par un seul agent, sans compilation Lean ni audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages qui citent ces travaux. [M1, p. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Permanence-in-Weakly-Reversible-Mass-Action-Systems-October-5-2026/permanence.pdf#page=13) · [M2, p. 15–16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Boundedness-and-persistence-of-weakly-reversible-mass-action-systems-September-25-2026/paper.pdf#page=15).

M1 reprend le piège de M2. M2 prouve lui-même son estimation de coupe et l’invariance du polytope. Les renvois précisent les précédents de ces arguments et les résultats invoqués pour la conséquence sous équilibre complexe.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Dimitri P. Bertsekas, *Convex Optimization Theory* | 2009 | M2 [4], p. 12, lemme 3.2. La dérivée directionnelle d’un maximum sur les branches actives sert de modèle. M2 démontre le cas du minimum affine fini. | à verser |
| Mitio Nagumo, *Über die Lage der Integralkurven gewöhnlicher Differentialgleichungen* | 1942 | M2 [17], p. 13. Le critère de tangence vers l’intérieur donne le cadre de l’invariance. M2 démontre celle du polytope par un argument de première sortie. | à verser |
| OpenAI, *Boundedness and persistence of weakly reversible mass-action systems* | 2026 | M1 [9], p. 3–4 et 8. Reprend et redémontre le lemme d’approximation affine et la construction du piège de M2 avant de prouver l’entrée en temps fini. | [[3 - Veille OpenAI Math/openai-math-149\|Famille 149]] |
| Martin Feinberg, *Lectures on chemical reaction networks* | 1979 | M2 [11], p. 15, remarque 3.5. La dissipation, l’unicité de l’équilibre et le cas de déficience nulle servent à la conséquence sous équilibre complexe. | à verser |
| F. Horn et R. Jackson, *General mass action kinetics* | 1972 | M2 [16], p. 2 et 15. La fonction d’entropie d’un réseau à équilibre complexe donne la convergence dans la remarque 3.5, une fois la trajectoire emprisonnée. | à verser |
| David F. Anderson, *A proof of the global attractor conjecture in the single linkage class case* | 2011 | M2 [2], p. 12. Le lemme 4.7 est l’antécédent de la domination des monômes le long d’un chemin de retour. M2 démontre sa propre estimation finie. | à verser |
| Gheorghe Craciun, Fedor Nazarov et Casian Pantea, *Persistence and permanence of mass-action and power-law dynamical systems* | 2013 | M2 [9], p. 3 et 12. Les estimations dirigées vers l’intérieur de polygones invariants précèdent le contrôle du flux sur les faces du polytope. | à verser |
| Gheorghe Craciun, *Polynomial dynamical systems, reaction networks, and toric differential inclusions* | 2019 | M2 [7], p. 12. La preuve du théorème 4.1 de la prépublication regroupe déjà les réactions par coupes ordonnées. Le lemme 3.1 établit directement le signe requis. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-149/README.md`](../../../fiches/openai-math-149/README.md)
