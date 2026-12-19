---
aliases:
  - "Famille 127 · Combien de bits peuvent faire basculer un seuil polynomial ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-127/README.md"
---

# Famille 127 · Combien de bits peuvent faire basculer un seuil polynomial ?

Statut — Prépublication lue. Borne applicable aux tranches binaires de CYC-0040 et condition nécessaire pour le test d’influence de CYC-0022.  
Relevé — 2026-11-28  
Mots-clés — sensibilité moyenne, influence totale, degré de seuil réel, cube booléen, parité, coefficient cubique, transformation, probabilités, échange des arêtes  
Concepts — borne, uniforme, modele, transfert, restriction
Repasse — 2026-11-29, Claude (agent de repasse 2) ; complément 2026-12-02, GPT (Fournit, Manque) ; mise à niveau 2026-12-03, GPT (R9, R10)

## Questions et réponses

**En moyenne sur les mots binaires, combien de coordonnées peuvent faire changer le signe d’un polynôme de petit degré quand on les retourne une à une ?** Au plus huit fois le degré fois la racine carrée du nombre de coordonnées, avec une constante qui ne dépend de rien, même quand le degré croît avec la longueur. La preuve multiplie par la parité complète, qui change les arêtes où le signe bascule en arêtes de signes égaux, puis compare deux indices de degré de même loi binomiale. Des seuils symétriques atteignent cet ordre de grandeur.

**Comment donner à une tranche 2-CNF un degré de seuil réel au plus deux ?** Additionner les indicatrices des clauses violées, chacune de degré au plus deux, puis prendre le signe de un demi moins cette somme. Le signe positif indique que toutes les clauses sont satisfaites.

**L’influence totale d’une tranche indique-t-elle à elle seule quels états de sa frontière sont essentiels ?** L’influence totale mesure une moyenne des basculements sur le cube. Pour conserver un état donné, le test du laboratoire cherche une arête dans sa propre direction où le verdict change.

## En mots simples

On tire un mot binaire au hasard et l’on retourne ses coordonnées une à une, en comptant combien de retournements changent le signe d’un polynôme de petit degré. Sans autre argument, ce nombre n’est borné que par la longueur du mot. L’astuce consiste à multiplier par une fonction qui change de signe à chaque retournement : les changements deviennent des non-changements, et l’on peut compter les deux dans un même cadre. Le compte se ramène alors à l’écart moyen entre deux quantités aléatoires qui ont la même loi, l’une ne dépassant l’autre que d’au plus le degré. Cet écart est de l’ordre de la racine carrée de la longueur, ce qui donne la borne. Des exemples symétriques l’atteignent à une constante près.

## Ce qui a débloqué

- **Familles** — transformation, probabilités
- **Sphère de départ** — combinatoire et graphes (arêtes du cube booléen, signes de polynômes réels)
- **Transformation** — multiplier par la parité complète $\chi$ : les arêtes sensibles pour $f$ deviennent exactement les arêtes de signes égaux pour $\chi f$, et dans la décomposition pondérée par degré, $\chi$ envoie chaque monôme sur le monôme complémentaire [M1, p. 8–9, équations (13) à (17)].
- **Sphère d’accueil** — probabilités (deux indices de degré à marginales binomiales)
- **Outil** — la contrainte $R+S\ge n-d$, puis le lemme 2, qui donne $\mathbb E[(U-V)^2]\le8d(\sqrt n/2)$ pour $U=S$, $V=n-R$ de mêmes marginales avec $V-U\le d$, et le lemme 3 pour le facteur 2 final [M1, p. 4, lemme 2, p. 6–7, lemme 3]. — ancrage : « Cela impose $R+S\ge n-d$ aux deux indices de degré issus de la preuve, dont les lois marginales sont binomiales de paramètres $n,1/2$. Pour $U=S$ et $V=n-R$, ces marginales sont identiques et $V-U\le d$. Le lemme 2 donne alors $\mathbb E[(U-V)^2]\le8d(\sqrt n/2)$, et le lemme 3 fournit le facteur 2 final dans le comptage des arêtes. »
- **Hypothèse qui rend l’outil applicable** — $p$ réel multilinéaire de degré au plus $d$ ; un léger décalage positif préserve tous les signes et rend $|p|$ strictement positif ; $X$ uniforme sur les $2^n$ sommets. — ancrage : « Après un léger décalage positif de $p$ qui préserve tous les signes, le poids $|p|$ est strictement positif. »
- **Forme d’obstacle levé** — il fallait compter les arêtes du cube où le signe change, alors qu’on savait seulement les borner par la dimension ; après l’échange, il suffit de borner l’écart moyen entre deux quantités de même loi. — ancrage : « L’astuce consiste à multiplier par une fonction qui change de signe à chaque retournement : les changements deviennent des non-changements, et l’on peut compter les deux dans un même cadre. Le compte se ramène alors à l’écart moyen entre deux quantités aléatoires qui ont la même loi, l’une ne dépassant l’autre que d’au plus le degré. »
- **Ce que l’outil ne donne pas** — la version portant sur le maximiseur exact, qui a des contre-exemples ; l’identification des coordonnées essentielles : la borne obtenue porte sur le nombre **moyen** de basculements et ne dit pas lesquelles le sont.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après la bibliographie de M1 et les passages de la borne de sensibilité, des exemples symétriques et des deux corollaires sur le bruit et l’apprentissage qui citent ces travaux. Les renvois indiquent aussi les précédents dont M1 redémontre l’argument. [Manuscrit et bibliographie](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Average-Sensitivity-of-Polynomial-Threshold-Functions-September-25-2026/main.pdf#page=12)

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| M1 [2] · Brynmor Chapman, *The Gotsman–Linial conjecture is false* | 2018 | P. 1. Le contre-exemple et la distinction entre maximisation exacte et borne asymptotique délimitent l’énoncé que le théorème 1 établit. | à verser |
| M1 [3] · Ilias Diakonikolas, Prasad Raghavendra, Rocco A. Servedio et Li-Yang Tan, *Average sensitivity and noise sensitivity of polynomial threshold functions* | 2014 | P. 10–11. La répartition aléatoire des variables en groupes transforme la borne d’influence en borne de sensibilité au bruit. La section 8 de la référence applique aussi la régression aux seuils polynomiaux. | à verser |
| M1 [4] · Craig Gotsman et Nathan Linial, *Spectral properties of threshold functions* | 1994 | P. 1–2. Le seuil symétrique proposé pour l’extremum fournit la famille de comparaison dont M1 recompte les arêtes près des couches centrales. | à verser |
| M1 [6] · Adam Tauman Kalai, Adam R. Klivans, Yishay Mansour et Rocco A. Servedio, *Agnostically learning halfspaces* | 2008 | P. 10–12. La régression polynomiale en norme un, le seuillage et le contrôle de généralisation donnent le corollaire d’apprentissage. | à verser |
| M1 [9] · H. W. Kim, C. Maldonado et J. Wellens, *On graphs and the Gotsman–Linial conjecture for d=2* | 2017 | P. 2. Les exemples quadratiques délimitent la version exacte. Le passage suivant le théorème 1.1 est aussi cité pour l’ordre atteint par les exemples symétriques. | à verser |
| M1 [10] · Adrian Röllin, *A note on the exchangeability condition in Stein's method* | 2008 | P. 4. L’annulation d’une différence de primitives pour deux lois marginales égales a un précédent dans ce travail. M1 établit séparément sa borne du second moment. | à verser |
| M1 [12] · Yuan Xu, *On discrete orthogonal polynomials of several variables* | 2004 | P. 4. La filtration par degrés et la récurrence à trois termes donnent le cadre du calcul pondéré. M1 redémontre la propriété de multiplication utilisée. | à verser |

## Le résultat sur le cube uniforme

Choisir un mot de $n$ signes au hasard, puis essayer de retourner chacune de ses coordonnées. Le nombre moyen de retournements qui changent la réponse de $f$ est son **influence totale** $I(f)$. Si l’on ne tire qu’une seule coordonnée, uniformément, la probabilité d’un changement vaut $I(f)/n$. Le manuscrit unique de la famille démontre que, pour tous entiers $n\ge1$ et $1\le d\le n$, tout polynôme réel multilinéaire $p$ de degré au plus $d$ donne une fonction $f=\operatorname{sgn}(p)$ vérifiant

$$
I(f)=\sum_{i=1}^n\Pr[f(X)\ne f(X^{\oplus i})]\le8d\sqrt n .
$$

Ici $X$ est uniforme sur les $2^n$ sommets, $X^{\oplus i}$ inverse le signe $i$, et un zéro de $p$ reçoit le signe $+1$. La constante 8 est uniforme, y compris quand $d$ croît avec $n$. Le plafond élémentaire $I(f)\le n$ reste disponible. Des seuils symétriques changeant de signe entre $d$ couches centrales atteignent l’ordre $d\sqrt n$ pour $1\le d\le\sqrt n$. Le manuscrit établit ainsi la forme asymptotique de la conjecture de Gotsman–Linial. Sa version portant sur le maximiseur exact a des contre-exemples. [M1, p. 1, théorème 1 et équation (1), p. 2, exemples symétriques] · [PDF de la révision étudiée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Average-Sensitivity-of-Polynomial-Threshold-Functions-September-25-2026/main.pdf)

**Pourquoi la parité intervient.** La parité complète $\chi(x)=\prod_i x_i$ change sur chaque arête. Les arêtes sensibles pour $f$ deviennent donc exactement les arêtes de signes égaux pour $\chi f$. Le manuscrit les compte dans les deux sens et divise par $2^n$. Après un léger décalage positif de $p$ qui préserve tous les signes, le poids $|p|$ est strictement positif. Dans la décomposition pondérée par degré, la multiplication par $\chi$ envoie chaque monôme sur le monôme complémentaire. Cela impose $R+S\ge n-d$ aux deux indices de degré issus de la preuve, dont les lois marginales sont binomiales de paramètres $n,1/2$. Pour $U=S$ et $V=n-R$, ces marginales sont identiques et $V-U\le d$. Le lemme 2 donne alors $\mathbb E[(U-V)^2]\le8d(\sqrt n/2)$, et le lemme 3 fournit le facteur 2 final dans le comptage des arêtes. [M1, p. 4, lemme 2, p. 6–7, lemme 3, p. 8–9, équations (13) à (17)]

Le corollaire 4 majore aussi la probabilité de changement par $8\sqrt2\,d\sqrt\eta$ lorsque chaque bit bascule indépendamment avec probabilité $0<\eta\le1/2$. Le corollaire 5 en tire un apprentissage à erreur au plus $\mathrm{OPT}+\alpha$, avec confiance $1-\delta$, sur des exemples indépendants à entrées uniformes et étiquettes arbitraires. Pour $0<\alpha,\delta<1$, le coût et l’effectif sont polynomiaux en $(n+1)^k,1/\alpha,\log(1/\delta)$, où $k=\min(n,\lceil A d^2\alpha^{-2}\log(4/\alpha)\rceil)$ et $A$ est absolue. [M1, p. 10–12, corollaires 4 et 5]

## CYC-0022 · La même influence, deux moyennes

**Fait du laboratoire.** Pour $n\ge4$, $m\ge1$, le cycle tire $F$ uniformément parmi les **fonctions distinctes** sur $n$ bits réalisables avec au plus $m$ portes binaires générales. Sur les $q=n-2$ autres bits, il forme $g_F(y)=\bigoplus_{a,b\in\{0,1\}}F(a,b,y)$. La fréquence du coefficient cubique $x_1x_2x_3$ valant un est exactement $\mu/q$, avec $\mu=\mathbb E_F I((-1)^{g_F})$. Le changement de codage $y_i\mapsto(-1)^{y_i}$ conserve les arêtes. L’influence porte sur $y$ uniforme pour chaque $F$ fixé. La seconde moyenne donne à chaque $g_F$ le poids du nombre de ses antécédents. Pour $n=52,m=104$, la cible est $95/4\le\mu\le105/4$. [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0022/spec.md) · [Démonstration, identité sur toute la boule](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0022.md)

**Inférence de transfert.** Si $D_F$ désigne le degré minimal d’un polynôme réel dont le signe représente $(-1)^{g_F}$, M1 donne $\mu\le8\sqrt q\,\mathbb E_F D_F$, constantes comprises car leur influence est nulle. Atteindre la borne inférieure locale $q/2-q/(8\sqrt{\lfloor q/2\rfloor})$ exige donc un degré moyen au moins égal à cette quantité divisée par $8\sqrt q$. Le cycle doit encore mesurer la population et obtenir les deux côtés de sa fenêtre. À $q=50$, même le majorant $8\sqrt{50}$ du degré un dépasse déjà le plafond universel 50.

**Contre-épreuve au budget exact.** Prendre $F(a,b,y)=a\land b\land(\bigoplus_{i=1}^{50} y_i)$. Les 49 XOR et les deux ET tiennent dans les 104 portes. Une seule des quatre restrictions contribue à $g_F$, qui est donc la parité complète et vérifie $I=50$. La fonction constante, également dans la boule, donne $I=0$. Le degré de seuil de cette parité est exactement 50. En effet, un représentant strict de degré inférieur serait orthogonal à $\chi$ sur le cube, alors que son produit avec $\chi$ est positif en chaque sommet. Le décalage de M1 autorise le passage au signe strict. Ces deux témoins explicitent l’écart entre le budget en portes et le degré de seuil. Le poids de chaque classe d’influence dans la boule reste à déterminer pour évaluer la moyenne.

## CYC-0040 · Une application aux tranches projetées

**Fait du laboratoire.** Après fixation de la garde et projection exacte des variables internes, chaque tranche traitée est une conjonction de clauses de largeur au plus deux. Le détecteur conserve un état de frontière dès qu’une seule arête dans sa direction change le verdict. [Projection et test d’influence, §§ 2–3](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0040.md)

**Inférence de transfert.** Sur $b\ge2$ bits encore libres, l’indicateur de violation d’une clause binaire est le produit des deux indicateurs de littéraux faux, chacun affine en codage signé. Ainsi $p=1/2-\sum_C\mathbf1_{C\,\mathrm{violée}}$ représente par son signe le verdict de toute la tranche et son degré est au plus deux. Sous la loi uniforme des coordonnées libres, $I\le\min(b,16\sqrt b)$. Pour $b>256$, le théorème améliore donc le plafond élémentaire sur le nombre **moyen** de basculements décisifs. Il laisse nécessaire le contrôle existentiel du laboratoire. Une tranche de six clauses unitaires exigeant six bits à un a six coordonnées essentielles, mais chaque coordonnée ne bascule le verdict que sur deux des 64 sommets, soit $I=3/16$.

**Verdict.** M1 borne directement la sensibilité moyenne d’une tranche binaire projetée et impose une condition nécessaire sur les degrés de seuil de CYC-0022. Le poids des fonctions de chaque influence, le critère de collision et la conclusion P/NP restent ouverts.

**Contrôles effectués.** Lecture du texte paginé de l’unique PDF (13 pages), avec lecture visuelle du théorème p. 1 et du couplage p. 9. La contre-lecture a vérifié le sens de l’inégalité unilatérale, la normalisation des arêtes et les deux lois uniformes. Une énumération des cubes à quatre et six bits libres a donné les influences 4 et 6 pour la dérivée du témoin $a\land b\land\bigoplus_i y_i$, et $3/16$ pour les six clauses unitaires. L’index officiel cite la déclaration Lean `OAI.LeanBlast.GotsmanLinial.gotsmanLinialStatement`. Ce contrôle porte sur l’index. La compilation par un tiers et la correspondance entre déclaration et théorème restent à vérifier. Aucune compilation locale n’a été effectuée. Les vérifications et la contre-lecture proviennent d’un lecteur unique, sans audit indépendant. [Index de formalisation de la révision](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Corrections

- 3 décembre 2026 : signalé par la repasse GPT (lot 56), vérifié sur le corps de la fiche et corrigé par la conduite du pilote Opus. « Ce que l’outil ne donne pas » semblait ranger la borne moyenne parmi les limites, alors qu’elle est le résultat ; la limite porte sur l’identification des coordonnées essentielles.

- 2 décembre 2026 : signalé par la repasse GPT (lot 54), vérifié sur le corps de la fiche et corrigé par la conduite du pilote Opus qui avait écrit cette section. « En mots simples » disait que les deux quantités « ne diffèrent que d’au plus le degré », comme si l’écart était borné dans les deux sens ; la preuve ne borne la différence que dans un sens.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-127/README.md`](../../../fiches/openai-math-127/README.md)
