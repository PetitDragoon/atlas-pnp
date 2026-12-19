# Lecture des manuscrits 382 à 384 : hypothèses exactes de la géométrie arithmétique des tenseurs

Statut — Rapport du bibliothécaire, étude de faisabilité de la route algébrique, 15 décembre 2026. Lecture ligne à ligne des sources TeX et Markdown publiques. Aucun jugement sur la pertinence pour P contre NP.
Sources — dépôt public `openai/math`, révision `0a7d702ba75db81ba09de7600adeefcd637588c1` pour les familles 382 à 384, révision `3344da59991ed94f9ba711217b29c1d760badfa6` pour la famille 379. Aucun PDF ouvert.

## Questions et réponses

**Que mesure la géométrie arithmétique des tenseurs, et qu'apporte-t-elle de neuf par rapport au prix exact de M1 ?** Elle mesure un tenseur complexe placé dans le plan par le supremum $\mathcal P$ de fonctionnelles spectrales compatibles. Le prix de M1 était monotone sous restriction exacte. La nouveauté est la stabilité sous deux erreurs simultanées : une erreur petite en norme et une erreur entière divisible par $2^q$, avec un approximant à dénominateur $2^b$.

**Le manuscrit parle-t-il de circuits booléens, de complexité ou de calculs justes sur une partie des entrées ?** Il ne contient aucune application à une borne inférieure de circuits ni aux fonctions booléennes. Des programmes à portes booléennes servent seulement d'outil interne dans la preuve d'existence des plans modulaires. Le seul énoncé de type « juste sur une partie » est la borne de corrélation, dont l'exemple d'optimalité garde $r$ des $q$ entrées diagonales.

**À quoi sert la géométrie tensorielle dans abc et dans l'hypothèse de Riemann étendue ?** Dans abc, elle évite une perte proportionnelle à $\log m$ quand on additionne les $m$ positions d'une sonde, en n'enregistrant la position qu'en un seul site. Dans ERH, elle remplace la non-annulation du déterminant de Stepanov–Bombieri par une hausse d'un analogue du log-rang, mesurée par la position des indices dans le plan.

## Ce que le carnet savait déjà

Conformément à la consigne reçue, je n'ai lu que les trois fiches d'orientation indiquées, sans lancer les commandes de recherche par les mots et par le sens.

- `fiches/openai-math-379/README.md` : résume M1 (prix euclidien sur tout corps) et M2 (séparation de Valiant). Elle signale déjà que M2 porte sur un polynôme où chaque entrée de table a sa propre indéterminée.
- `fiches/2026-12-13-methode-rang-de-coupure-et-deux-erreurs.md` : recopie le minorant de rang à deux erreurs (ATG l. 457–514). Elle ajoute un exemple local de perte de rang par arrondi et réduction.
- `fiches/2026-12-13-veille-openai-382-schanuel-periodes-et-tenseurs.md` : veille sur la famille 382, non relue en détail ici.

Les manuscrits font foi. Je n'ai trouvé aucun désaccord entre ces fiches et les passages relus.

## Conventions

- `[Texte]` : ce que dit le manuscrit, avec le fichier et les lignes. `[Inférence]` : ma lecture.
- Abréviations des fichiers lus (URL brutes `raw.githubusercontent.com/openai/math/<révision>/<chemin>`) :
  - **ATG** : `preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex` (8 156 lignes) ;
  - **ACT** : `preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex` (16 844 lignes) ;
  - **ABC** : `preprints/The-abc-conjecture-December-11-2026/build/main.tex` (7 129 lignes) ;
  - **ERH** : `preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex` (11 823 lignes) ;
  - **SCH** : `preprints/Schanuels-conjecture-December-11-2026/build/main.tex` (1 877 lignes) et son `README.md` ;
  - **L382** : `lean/docs/382.md` ;
  - **M1** : `preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/` (révision 3344da), fichiers `main.tex` et `intro.tex` ;
  - **M2** : `preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/` (révision 3344da), fichiers `main.tex`, `intro.tex`, `models.tex`, `cuts.tex` et `grid.tex`.
- Source TeX de la famille 379 : elle existe. `build/main.tex` renvoie 200 pour M1 et M2. `main.tex`, `paper.tex` et `src/main.tex` à la racine renvoient 404. Le `main.tex` de chacun n'est qu'un assemblage de `\input`. Les fichiers inclus ont été lus directement.
- [Texte] ATG l. 32 porte `\date{December 9, 2026}`, alors que le dossier est daté du 11 décembre.

## 1. L'objet mesuré et ses propriétés

### Ce que dit ATG

- [Texte] **Point spectral.** Il s'agit d'un homomorphisme de semi-anneaux à valeurs dans $\mathbb R_{\ge0}$, monotone sous restriction, qui préserve zéro et un (ATG l. 609–613, d'après Strassen). La restriction applique une application linéaire par point (ATG l. 593–600).
- [Texte] **Fonctionnelle spectrale.** À échelle $a>0$, c'est $H=a\log_2\varphi$. On pose $H(0)=-\infty$ (ATG l. 639–642).
- [Texte] **Corps et lieu du théorème plan.** Le théorème plan porte sur des **tenseurs complexes** placés en des ensembles finis $S$ du **plan euclidien** (ATG l. 235–236). L'objet central est $\mathcal P=\mathcal P_2$, « supremum ponctuel de $H$ sur *tous* ces systèmes complexes » (ATG l. 250–251).
- [Texte] **Propriétés de $\varphi_S$.** Elle est monotone sous restriction, multiplicative sous produit tensoriel et additive sur les sommes directes à blocs séparés en chaque point. Elle vaut 1 sur les tenseurs simples non nuls (ATG l. 240–244).
- [Texte] **Propriétés de $\mathcal P$.** $\mathcal P$ est sous-additif sous produit tensoriel, avec $\mathcal P(V^{\otimes k})=k\mathcal P(V)$ (ATG l. 5631–5633). Règle de somme : $\mathcal P(\sum V_j)\le\max_j\mathcal P(V_j)+\Delta\log m$ (ATG l. 5635–5639 ; aussi l. 683–687). Déplacer un indice de taille $d$ sur une longueur $l$ coûte au plus $l\log d$ (ATG l. 5645–5648 ; l. 666–668).
- [Texte] **Homogénéité.** Le théorème plan ne la suppose pas : « We assume neither homogeneity nor agreement on the approximation » (ATG l. 230–231). Une fonctionnelle homogène de degré un est appelée « geometric tensor functional » (ATG l. 226–227).
- [Texte] **Monotonie sous dégénérescence.** Une borne de valeur vraie pour une famille de Laurent $V(z)$ en tout $z\ne0$ passe à son coefficient le plus bas, donc à la limite en zéro (ATG l. 5661–5674, par interpolation à la Bini). La fermeture de Zariski est renvoyée à CHNVZ (ATG l. 5672–5674).
- [Texte] **Monotonie sous « restriction approchée ».** C'est la nouveauté de la partie II. L'ordre $X\preceq_{\rm M}Y$ exige, pour tous $\epsilon>0$ et $c$ entier, une restriction $P_n$ d'au plus $2^{\epsilon n}$ copies de $Y^n$ avec $X^n=P_n+G_n+L_n$. Ici $(G_n)_i\in2^{cn}\mathbb Z$ et $|(L_n)_i|\le2^{-cn}$, avec des cartes de hauteur dyadique $O(n)$ (ATG l. 938–949). Cet ordre est un préordre de semi-anneau, monotone pour tout rang d'aplatissement (ATG l. 959–964). Un point spectral **modulaire** est un point spectral sur $\mathbb Q$ monotone pour $\preceq_{\rm M}$ (ATG l. 1047–1048). Un théorème de Strassen adapté donne l'équivalence entre $\preceq_{\rm M}$ et l'inégalité en tout point modulaire (ATG l. 1057–1063). La comparaison en toute base paire implique la comparaison dyadique (ATG l. 1101–1108).
- [Texte] **Existence.** Pour tout $d\ge1$, il existe un $d$-plat spectral modulaire (ATG l. 1279–1281). On en déduit un système modulaire sur tout espace de Hilbert réel, homogène, convexe et invariant par isométrie, où chaque fil binaire vaut sa longueur (ATG l. 1297–1303).
- [Texte] **Formule du label partagé.** Elle donne $\delta(V)=W(V)$, largeur moyenne gaussienne normalisée, sur toute région convexe plongée (ATG l. 819–826). Dans le plan, $\Delta(I)$ est le demi-périmètre de l'enveloppe convexe (ATG l. 175–176).

### Ce que dit M1, pour comparer

- [Texte] M1, `intro.tex` l. 39–58, « Euclidean prices » : pour **tout corps** $k$ et **tout espace de Hilbert réel** $K$, il existe une assignation compatible $H(T;x)$. Un fil binaire coûte sa longueur. On a $H(\Delta_S(q))=W(S)\log_2 q$ et $H=W(S)\log_2F_S$ avec $F_S$ point spectral. $H$ ne dépend que des distances et vérifie $H(T;tx)=tH(T;x)$. Les règles sont celles de Strassen : restriction exacte, produits multipliés, sommes directes additionnées (M1 `intro.tex` l. 12–18).

### Ce qui est nouveau par rapport à M1

- [Texte] Le texte présente lui-même le pas nouveau : étendre la borne des réseaux **exacts** aux approximations simultanées produites par une trace de corps (ATG l. 120–123).
- [Inférence] Il y a quatre nouveautés.
  1. La monotonie porte sur l'ordre $\preceq_{\rm M}$, qui tolère une erreur 2-adique et une erreur archimédienne (ATG l. 938–949). M1 ne connaît que la restriction exacte.
  2. On obtient l'estimation quantitative du théorème plan et du théorème 2030, où $\mathcal P(Z)$ reste proche de $w(Y)$ malgré les deux erreurs.
  3. Une version ACT associe à chaque place $v$ d'un corps de nombres une fonctionnelle locale $P_v$ qui tient compte des normes, avec une inégalité de produit (ACT l. 386–414). Ce n'est plus seulement la géométrie d'un corps fixé.
  4. Le théorème plan travaille sur $\mathbb C$ dans le plan, avec un supremum non nécessairement homogène. M1 travaille sur tout corps et en dimension hilbertienne quelconque.

## 2. Énoncés exacts

### Théorème plan (ATG l. 234–268), « Planar spectral functionals and the two-error bound »

[Texte] Énoncé, recopié dans ses quantificateurs :

- **Existence.** Il existe des fonctionnelles spectrales ordinaires compatibles $H$ sur les tenseurs complexes placés en tout ensemble fini non vide $S\subset\mathbb R^2$, avec $H(D_I(d))=\Delta(I)\log d$ pour $\varnothing\ne I\subseteq S$ (l. 235–239). Si $\Delta(S)>0$, $H_S=\Delta(S)\log\varphi_S$, où $\varphi_S$ a les propriétés de la section 1 (l. 240–244). L'ajout ou la suppression de facteurs triviaux préserve $H$, et $\varphi_S(V\otimes\mathbf 1)=\varphi_I(V)^{\Delta(I)/\Delta(S)}$ (l. 244–249).
- **Définition.** $\mathcal P$ est le supremum ponctuel sur **tous** ces systèmes complexes du plan entier (l. 250–251).
- **Hypothèses.** $Y$ est un produit d'indices partagés sur des sous-ensembles non vides de $S$. Tout tel $H$ donne $H(Y)=w(Y)$ (l. 253–255). On se donne une décomposition $Y=Z+G+L$, avec $Z\in2^{-b}\mathbb Z$ et $G\in2^q\mathbb Z$ **entrée par entrée**, pour des entiers $b\ge0$ et $q\ge1$ (l. 256–258).
- **Conclusion.** Si $\alpha+\beta<1$,
  $$(1-\alpha-\beta)\bigl(\mathcal P(Y)-\mathcal P(Z)\bigr)\le(\alpha+\beta)\operatorname{diam}(S)\log D_Y+\Delta(S)\log3,$$
  où $D_Y$ compte **toutes** les entrées de $Y$, zéros compris, $\alpha=\log(1+3\|L\|_F/\|Y\|_F)$ et $\beta=b/(b+q)$ (l. 260–266).
- **Remarques du texte.** $L$ a automatiquement ses entrées dans $2^{-b}\mathbb Z$ (l. 266–267). La norme de $G$ est arbitraire. Un petit $L$ ne respecte pas forcément la congruence (l. 270–272).
- [Texte] Le théorème ne contient ni $\varepsilon$ ni $d$ libres : les paramètres sont $b$, $q$, $\|L\|_F/\|Y\|_F$, $D_Y$, $\operatorname{diam}(S)$ et $\Delta(S)$. La preuve passe par le théorème général 2030 avec $k=2$ et $F=\mathbb C$, sous l'existence d'un plan modulaire, établie dans la partie III (l. 2480–2484).
- [Texte] **Corollaire 279–288.** Pour $Y$ fixé, si $Y^{\otimes n}=Z_n+G_n+L_n$ avec $b_n/q_n\to0$ et $\|L_n\|_F/\|Y\|_F^n\to0$, alors $\liminf\mathcal P(Z_n)/n\ge w(Y)$. Si $Z_n$ est une somme de $2^{o(n)}$ restrictions de produits de fils, l'un d'eux a une longueur pondérée d'au moins $nw(Y)-o(n)$.
- [Texte] **Forme générale (ATG l. 2030–2064).** En dimension $k$ et en base paire $D$, on a
  $$\theta(w-\mathcal P_k(Z))\le\alpha K_L+\beta K_G+\Delta(S)\,\mathsf h(\theta,\alpha,\beta),$$
  avec $\theta=1-\alpha-\beta$ et $K_A=\max\{0,\mathcal P_k(A)-w\}$. Cas particulier : $\mathcal P_k(Z)\ge w$ pour tout tenseur **entier** congru à $Y$ modulo deux (l. 2059–2060). Avec $G=0$, la borne vaut pour $Z,L$ quelconques sur $F$ (l. 2062–2063).

### Minorant de rang (ATG l. 457–473), « Rank under a norm error and a divisible error »

- [Texte] **Hypothèses.** $Y$ est un produit d'indices partagés, $Y=Z+G+E$ avec $Z\in2^{-b}\mathbb Z$ et $G\in2^q\mathbb Z$ entrée par entrée, et $\|E\|_F\le\epsilon\|Y\|_F$. Ici $b\ge0$ et $q\ge1$ sont entiers et $0\le\epsilon<1$ (l. 459–465). On fixe une coupure, et $r$ est le rang de l'aplatissement de $Y$.
- [Texte] **Conclusion.** Le rang $R$ de l'aplatissement de $Z$ vérifie
  $$R\ge(1-\epsilon^2)\,r\,\frac{q-\log_2\bigl(1+\epsilon/\sqrt{1-\epsilon^2}\bigr)}{q+b}$$
  (l. 466–472).
- [Texte] **Preuve (l. 475–517).**
  - On choisit un bloc identité où l'erreur est petite, ce qui donne un rang $s\ge(1-\epsilon^2)r$.
  - On développe un mineur non nul d'ordre $s$ ligne par ligne entre $Z_0$ et $G_0$. Si $R\le s$, on obtient $|D|\ge2^{q(s-R)-bR}$ par divisibilité (l. 495–502).
  - Par les valeurs singulières, $|D|\le(1+\epsilon\sqrt{r/s})^s$ (l. 504–510).
  - On compare les deux bornes.
- [Texte] Le texte précise que **l'intégrale** de ces bornes sur les coupures ne donne pas la règle de somme utile à la trace (l. 561–569). Il donne un contre-exemple sur trois points alignés (l. 571–577). Le tenseur de Coppersmith–Winograd montre que des rangs de coupure égaux peuvent cacher un écart de $\mathcal P$ qui tend vers l'infini (l. 310–334).

## 3. Applications aux circuits, à la complexité, à la caractéristique 2 et aux calculs partiels

- **Bornes inférieures de circuits ou fonctions booléennes : non.** [Texte] La recherche de « boolean », « circuit » et « complexity » dans ATG ne donne que des usages internes à la preuve.
  - **Partie III (ATG l. 2615–2740).** Des « trivalent programs » à tables à entrées dans $\{0,1,-1\}$ servent à cela. Les portes booléennes, copies et tests y coûtent un nombre borné de portes (l. 2624–2625). Une machine RAM est vérifiée (l. 2727–2738). Le théorème d'accélération sous exclusion du cube (l. 2675–2704) borne la taille booléenne $V^{o(1)}$ de circuits auxiliaires. Tout cela sert à montrer par l'absurde l'existence des plats modulaires (l. 1283–1290, 2531–2540). Les superconcentrateurs de Valiant sont cités l. 5225–5227.
  - **Section B (ATG l. 6448–6580), « A polynomial certificate from a circuit ».** Le « circuit » y est un produit de matrices sur une mémoire **complexe** (l. 6461–6473). Le lemme B1 (l. 6558–6580) donne un certificat de borne $w-g$ quand des lectures n'accèdent qu'à certains registres. Il sert les théorèmes de transfert, pas une borne de complexité.
  - [Texte] Le multiplication matricielle n'est évoquée que comme exemple. L'exposant $9/4$ est attribué à une autre géométrie (l. 206–213).
- **Caractéristique 2 : pas comme corps de base, mais comme 2-adicité de l'erreur.** [Texte] L'erreur $G$ est divisible par $2^q$ dans $\mathbb Z$, et $\mathcal P$ est complexe. Le cas « modulo deux » est explicite : un tenseur entier congru à $Y$ modulo deux a $\mathcal P_k\ge w$ (l. 2059–2060). Le corps de la formule des codes abéliens est quelconque, $F$ (l. 7006–7022), y compris en caractéristique $p$ (l. 7050–7053, 7126–7127). Le cas trilinéaire en toute caractéristique est attribué à Lu (l. 770–772).
- **Calcul juste sur certaines entrées seulement : pas sous ce nom.** Deux énoncés s'en approchent.
  - [Texte] Le **théorème de corrélation** (l. 2381–2389) donne $\sup_HH(X)+\Delta(S)\log_2(\gamma^{-2})\ge w(Y)$ pour tout $X$ de cosinus de Frobenius $\gamma>0$ avec $Y$. Son optimalité est atteinte en gardant $1\le r\le q$ des $q$ entrées diagonales, avec $\gamma^2=r/q$ (l. 2391). Un corollaire donne une seule mesure de fonctionnelles valable pour tous les tests (l. 2420–2427).
  - [Texte] Un exemple montre qu'un rang un peut imiter l'identité si l'on admet des dénominateurs. La matrice $A_{ij}=L^{i-j}$ est exacte sur la diagonale, divisible sous la diagonale et petite au-dessus (l. 1506–1511).
  - [Inférence] Le théorème de corrélation est le seul énoncé du manuscrit qui contrôle un tenseur exact sur une fraction de l'indice partagé. La perte est $\Delta(S)\log_2(q/r)$.

## 4. Mécanismes des preuves d'abc et d'ERH

### abc (ABC)

- [Texte] **Deux arguments** (l. 139–157).
  - Une preuve **directe** borne le nombre d'intervalles dyadiques contenant des triplets exceptionnels (théorème des échelles).
  - La forme **effective** passe par l'inégalité de Vojta tronquée effective d'un autre manuscrit [EffectiveVojta]. Elle utilise le lemme de comptage `wit:count` pour la constante explicite (l. 143–148).
- [Texte] **Économie arithmétique** (l. 421–438). Pour un triplet, on cherche un entier non nul $N$ ayant trois expressions avec $T^{-1}\log|N|\le(H+\log a)/2$. Chaque expression doit montrer la divisibilité par $(x/\mathrm{rad}(x))^{T/2}$. La somme des log-normes donnerait $(R-H)/2+O(1)$, ce qui contredit la formule du produit (l. 437–438).
- [Texte] **Objets auxiliaires.**
  - Trois matrices entières par triplet, les « probes » $S_{i,\ell}$, avec $\frac1T\sum_v\min_\ell\log\|S_{i,\ell}\|_v\le-\eta H_i/4$ (l. 440–450).
  - Une matrice polynomiale $G$ sur $\mathbb F_p$ qui fait coïncider les trois produits $GS_{i,\ell}$ à haut ordre en $z_i$. La **non-annulation** est imposée par $GS_{i_*,1}\equiv I$ à la cible (l. 455–467).
  - Les jets de Witt, à poids $p^j$ et « énergie » $jp^j$ (l. 468–476, 488–510). Un comptage de dimension annule les coefficients voulus (l. 494–496).
  - Divisibilité : les factorisations $x=\prod_eG_{x,e}^e$ et l'écriture en base $\lceil\exp(H/k)\rceil$ (l. 512–531).
  - Transport en caractéristique nulle par polarisation, complexe de Koszul et décodeur robuste (l. 550–587).
- [Texte] **Rôle de la géométrie tensorielle** (l. 589–673).
  - La fonctionnelle vient du théorème de comparaison adélique (ACT, théorème A.1). Elle est additive sur les produits, non croissante sous application locale et homogène sous dilatation (l. 594–600).
  - **Quatre points.** On ajoute les triplets un à un en enregistrant le choix **en un seul site $M$**. Le texte souligne : « This last restriction is crucial. » (l. 614–616).
  - On forme $X_m$ en insérant $C$ à chacune des $m$ positions et en n'enregistrant la position qu'en $M$ (l. 625–628). On obtient $\mathcal P(X_m)\le m\mathcal P(U)+O(1)$ avec une erreur indépendante de $m$ (l. 643–647).
  - **Perte évitée.** « Estimating each position separately would allow an extra term proportional to $\log m$ » (l. 648–649). Ce terme suffirait à absorber tout le gain (l. 649–650).
  - Le minorant vient de la réduction en caractéristique $p$ et du décodeur. Il donne un gain d'un multiple positif de $\log m$ (l. 653–666). Ce gain vaut $e\log m$, avec $e=w-s_A>0$, différence entre le demi-périmètre d'un quadrilatère et la longueur $|AT|$ (l. 4170–4177).
  - La « formule du produit » tensorielle est la proposition de choix place par place (l. 3661–3675), déduite de l'inégalité de hauteur (l. 3605–3615) et du théorème A.1 (l. 3505–3524).

### ERH (l. 143–517)

- [Texte] **Modèle de Stepanov–Bombieri** (l. 148–207).
  - On cherche $f\ne0$ qui s'annule à l'ordre $r$ en $N$ points, avec des pôles de degré $\le D$, d'où $N\le D/r$ (l. 162–171).
  - Bombieri restreint au graphe du Frobenius. Il obtient $r(N+1)\le rQ+(2g+1)Q$ (l. 193–207).
- [Texte] **Analogue arithmétique** (l. 211–297). On utilise $r\sum_{p\le M}\log p\le\log|n|\le D$ et la formule du produit (l. 215–223). L'objet auxiliaire est le **déterminant de Vandermonde**, non nul comme produit de différences. Les colonnes $t$ et $t^p$ coïncident modulo $p$ (l. 262–267). Changer de base prime par prime donne $\lfloor j/p\rfloor$ facteurs de $p$ (l. 277–286). On en déduit Mertens (l. 293–304).
- [Texte] **Forme de la preuve** (l. 309–373). Un zéro hors de la droite critique donne un excès $\varepsilon$ sur des intervalles. Il faudrait la multiplicité $m$ avec $\log H=m\log q+A\log q$, d'où $\varepsilon\le A\log q/m$ (l. 338–372).
- [Texte] **Non-annulation remplacée** par une **hausse de rang** de 1 à 2 entre les résidus modulo $q^m$ et les entiers (l. 389–404). La multiplicité vient du Frobenius au premier auxiliaire $q$, avec $b^m\equiv b\pmod q$ (l. 431–437, 479–487).
- [Texte] **Rôle de la géométrie tensorielle** (l. 504–516). Les positions des indices dans le plan servent à « select terms » qui donnent la multiplicité $m$ en $p$ tout en contribuant presque autant en $q$ qu'un chiffre libre (l. 507–509). Avec $A$ chiffres supplémentaires, la hausse est d'au moins $c_0A$ par entier (l. 511–513). Les deux bornes, $e(T)\le o(1)$ et $e(T)\ge c_0A-o(A)$ pour une famille, sont l. 1045–1056.
- [Texte] **Outils importés.**
  - Le théorème A.1 d'ACT, sous la forme d'une comparaison adélique sur $\overline{\mathbb Q}$ (ERH l. 2361–2381 ; l. 1001–1007).
  - Une fonctionnelle géométrique $J$ sur le **corps résiduel** avec $J(\bar T)\le\mathcal P(T)\le H(T)$ (ERH l. 2488–2501), appliquée sur $\mathbb F_q$ (l. 1018–1022).
  - Dans ATG : la formule de coupure gaussienne pour les codes abéliens (ERH l. 3071), les puissances extérieures à scores (l. 3645), et l'argument de Bini de la section 16.1 (l. 6620).
- [Inférence] Pour ERH, le texte n'emploie pas l'expression « perte en $\log m$ ». La perte évitée est celle de la hausse de rang. Remplacer $b^m$ par un multiple de $q$ révélerait $v$ et annulerait cette hausse (l. 499–502). La géométrie choisit des termes qui gardent la multiplicité en $p$ sans révéler $v$ en $q$.

## 5. Mécanismes communs aux preuves d'abc, d'ERH et de Schanuel

| Mécanisme | abc | ERH | Schanuel | Nature |
|---|---|---|---|---|
| Objet auxiliaire non nul | $G$ normalisé par $GS_{i_*,1}\equiv I$ (ABC l. 459–465) | Vandermonde, puis hausse de rang (ERH l. 262–267, 389–404) | relations polynomiales exclues par le test de la droite fixe [Est] (SCH l. 184–188) | [Inférence] classique (Siegel, Thue, Stepanov) |
| Annulation à haut ordre | jets de Witt, comptage de dimension (ABC l. 468–510) | multiplicité par Frobenius en $q$ (ERH l. 431–487) | ordres d'annulation à l'identité, ordre moyen tronqué (SCH l. 204–213) | [Inférence] classique ; Stepanov–Bombieri nommés (ERH l. 148–151) |
| Contrôle local en plusieurs places | divisibilité aux premiers de $abc$ ; $\min_\ell$ par place (ABC l. 440–450) | divisibilité par $p\le M$ (ERH l. 262–286) | comparaison aux points conjugués (SCH l. 206–209) | classique en scalaire ; **tensoriel** par $P_v$ (ACT l. 386–414) |
| Borne globale | formule du produit (ABC l. 437–438) ; choix place par place (ABC l. 3661–3675) | formule du produit, version tensorielle (ERH l. 983–995) | estimations de périodes [Est] | **tensoriel** quand la quantité est un tenseur |
| Partage d'indice et géométrie plane | position enregistrée en $M$, gain $e\log m$ (ABC l. 611–673, 4161–4177) | sélection de termes par les positions (ERH l. 504–516) | non visible dans SCH, seulement par [Est] | **propre à la géométrie tensorielle** |
| Réduction en caractéristique résiduelle | $H_p$ approche $H$ (ABC l. 3727–3745) | $J$ sur $\mathbb F_q$ (ERH l. 2488–2501) | — | tensoriel |

- [Texte] **Schanuel utilise-t-il la géométrie tensorielle ? Oui, mais indirectement.** SCH l. 167–168 : « arithmetic tensor geometry… enters this proof through estimates for periods ». Le README le confirme : « applies the estimates for periods » (SCH README l. 7). Les outils cités sont ceux de *Monodromy and algebraic relations among periods* [Est] : corollaire 7.2, théorème 6.1, proposition 7.1 et théorèmes 5.2 et 5.5 (SCH l. 186–211). Je n'ai trouvé dans SCH aucun énoncé tensoriel direct.
- [Texte] ACT ne cite ATG qu'en introduction et dans des renvois. Les endroits sont la section 5.1 (ordre modulaire), le lemme 5.3, les théorèmes 8.1 et 16.4 et les propositions 3.1 et 3.3 (ACT l. 169, 490, 522–527, 563, 616, 683, 695, 708). Son schéma de preuve repose sur la trace de corps et sur une grille de copies (ACT l. 474–498).
- [Inférence] Le principe commun est celui de la méthode de transcendance classique : objet auxiliaire non nul, gains locaux, borne globale par la formule du produit. La géométrie tensorielle remplace la **formule du produit scalaire** par une inégalité de produit pour tenseurs (ACT l. 406–410). Le gain vient d'un indice partagé entre plusieurs sites du plan, pas d'un seul déterminant. Le lemme de recouvrement adélique (ATG l. 5859–5866) joue le rôle d'un lemme de Siegel ou de Minkowski. Baker n'est nommé dans aucun des textes relus.

## 6. Portée Lean (L382)

- [Texte] Lean démontre :
  - Schanuel complexe et $p$-adique (L382 l. 16) ;
  - les quatre exponentielles, l'indépendance des logarithmes, Leopoldt et Gross–Kuz'min (l. 18) ;
  - l'indépendance algébrique de $\pi,\zeta(3),\zeta(5),\dots$, la base de Hoffman et la dimension de Zagier (l. 20) ;
  - les exposants d'approximation des périodes de courbes et un théorème du sous-espace (l. 22).
- [Texte] **Aucun énoncé tensoriel n'est formalisé.** « The Comparator statements do not cover the papers' general tensor bounds » (L382 l. 24). La comparaison adélique, le théorème de monodromie et Mumford–Tate sont également exclus (l. 24).
- [Inférence] abc et ERH n'apparaissent pas dans L382. Leur portée Lean éventuelle relève d'autres notices, non lues ici.

## Famille 379 : où la taille du circuit entre dans M2

- [Texte] **Décomposition à la Valiant–Skyum–Berkowitz–Rackoff : oui.** Le texte parle d'une « gate decomposition of the kind used by Valiant, Skyum, Berkowitz and Rackoff » (M2 `grid.tex` l. 18–21). Le lemme des ensembles équilibrés (l. 24–37) écrit $A(f)=\sum_{d/3<|U|\le2d/3}T_U$, avec $\operatorname{rank}_{U\mid V\setminus U}(T_U)\le C(s+1)(d+1)^2$, donc au plus $2^d$ termes. La preuve (l. 40–87) propage des multiplicateurs $Q_v$ en ordre topologique inverse. Elle garde les portes de degré dans $]d/3,2d/3]$ et vaut aussi pour un carré en caractéristique 2 (l. 56–57).
- [Texte] **Borne de degré : oui, par homogénéisation.** On calcule toutes les composantes jusqu'au degré $d$, au coût $C(s+1)(d+1)^2$ portes (`grid.tex` l. 41–46 ; `models.tex` l. 41–48). La taille au bord se définit par composante de degré (`models.tex` l. 24–31).
- [Texte] **Projection multilinéaire par ensembles : oui.** $A(f)$ est le tableau des coefficients des monômes ayant exactement une variable par case (`cuts.tex` l. 4–7). $A_U(P)$ en est la restriction à $U$ (`grid.tex` l. 72–84). Chaque produit $A_U(P_v)\otimes A_{V\setminus U}(Q_v)$ est de rang un à travers la coupure (l. 82–83).
- [Texte] **Où sert l'hypothèse « chaque entrée de table a sa propre indéterminée ».**
  - `cuts.tex` l. 12–17 : pour $Z_{G,q}$, un coefficient vaut un exactement quand les labels concordent. $A(Z_{G,q})$ est donc **un produit de fils d'égalité**, de rang $q^{|\partial C|}$ à travers une coupure.
  - Le prix cible $H(A(Z_{G,q}))=2ew$ en découle (`cuts.tex` l. 80–83). Il est confronté au prix réduit des termes de rang faible (lemme `single`, l. 113–150).
  - Énoncés de l'hypothèse : `intro.tex` l. 16–17 (« a table of independent variables at each vertex ») et l. 107–110 (« the coefficient tensor consists of independent equality constraints ») ; `models.tex` l. 58–68 (projections par substitution de variables, zéros et uns).
- [Texte] **Chaîne quantitative.** La taille $s$ ne borne que le **rang** $R\le C(s+1)(d+1)^2$ de chaque terme et leur **nombre** $\le2^d$. Le lemme `single` donne $\log R\ge\frac12w\sqrt b$ (`cuts.tex` l. 113–123). La pénalité de somme est $\delta(S)\log L=O(d\sqrt{\log2d})$ (l. 144–148, avec l. 67–73). Le théorème de la grille donne $q^{\Omega(\sqrt r)}$ pour $r^2\le(\log q)^{1/3}$ (`grid.tex` l. 11–16, 90–109).
- [Inférence] Comparaison avec ATG. M2 n'utilise que la restriction exacte, la fermeture de Zariski et la règle de somme de M1 (`cuts.tex` l. 32–57). La stabilité à deux erreurs d'ATG serait le seul nouvel outil susceptible d'agir quand $A(f)$ n'est qu'approché, 2-adiquement ou en norme. ATG ne formule toutefois aucune version pour un polynôme spécialisé.

## Travaux cités

| Clé | Auteurs | Année | Titre | Identifiant | Lecture |
|---|---|---|---|---|---|
| OpenAI 2026 (ATG) | OpenAI | 2026 | Arithmetic tensor geometry | OAI:Arithmetic-tensor-geometry-December-11-2026, rév. 0a7d702 | lu (l. 30–1110, 1279–1330, 1438–1520, 1860–1880, 2000–2066, 2373–2560, 2615–2740, 5560–5760, 5826–5875, 5920–5990, 6073–6120, 6200–6260, 6398–6600, 6991–7066, 7120–7130, 7930–8156) ; README lu en entier |
| OpenAI 2026 (ACT) | OpenAI | 2026 | Adelic comparison for tensors and Hodge filtrations | OAI:Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026 | lu (l. 151–530 ; renvois l. 490–708 ; bibliographie l. 16789–16794) ; README lu |
| OpenAI 2026 (ABC) | OpenAI | 2026 | The abc conjecture | OAI:The-abc-conjecture-December-11-2026 | lu (l. 60–705, 3412–3540, 3592–3625, 3661–3682, 3727–3745, 4132–4204 ; bibliographie) |
| OpenAI 2026 (ERH) | OpenAI | 2026 | The extended Riemann hypothesis for Dedekind zeta functions | OAI:The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026 | lu (l. 90–540, 880–1080, 2359–2392, 2486–2514, 3065–3075, 3640–3652, 6615–6625) |
| OpenAI 2026 (SCH) | OpenAI | 2026 | Schanuel's conjecture | OAI:Schanuels-conjecture-December-11-2026 | lu (l. 150–215 ; recherche de mots-clés sur tout le fichier) ; README lu |
| OpenAI 2026 (L382) | OpenAI | 2026 | Lean scope, family 382 | lean/docs/382.md | lu en entier (l. 1–53) |
| OpenAI 2026 (M1) | OpenAI | 2026 | Euclidean geometry in the asymptotic spectrum of tensors | OAI:Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026, rév. 3344da | lu (`main.tex` l. 1–44 ; `intro.tex` l. 1–120) |
| OpenAI 2026 (M2) | OpenAI | 2026 | Paths, trees and grids separate Valiant's hierarchy | OAI:Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026, rév. 3344da | lu (`main.tex` l. 1–37 ; `intro.tex` l. 1–209 ; `models.tex` l. 1–69 ; `cuts.tex` l. 1–151 ; `grid.tex` l. 1–133) |
| OpenAI 2026 (Est) | OpenAI | 2026 | Monodromy and algebraic relations among periods | OAI:Monodromy-and-algebraic-relations-among-periods-December-11-2026 | non lu (cité par SCH et L382) |
| OpenAI 2026 (EffectiveVojta) | OpenAI | 2026 | Vojta's conjecture and strong Bombieri–Lang | OAI:Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026 | non lu (cité par ABC l. 145–147) |
| OpenAI 2026 (MatrixExponent) | OpenAI | 2026 | The matrix multiplication exponent is nine fourths | OAI:The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026 | non lu (cité ATG l. 211–213) |
| Strassen 1988 | V. Strassen | 1988 | The asymptotic spectrum of tensors | J. Reine Angew. Math. 384, 102–152 | notice seulement (bibliographie ATG l. 8124–8125) |
| Strassen 1987 | V. Strassen | 1987 | Relative bilinear complexity and matrix multiplication | doi:10.1515/crll.1987.375-376.406 | notice seulement |
| Wigderson et Zuiddam 2026 | A. Wigderson, J. Zuiddam | 2026 | Asymptotic spectra: theory, applications, and extensions | doi:10.1090/bull/1880 | notice seulement (cité ATG l. 1069) |
| Christandl, Hoeberechts, Nieuwboer, Vrana et Zuiddam 2025 | M. Christandl, K. Hoeberechts, H. Nieuwboer, P. Vrana, J. Zuiddam | 2025 | Asymptotic tensor rank is characterized by polynomials | arXiv:2411.15789v2 | notice seulement |
| Christandl, Vrana et Zuiddam 2019 | M. Christandl, P. Vrana, J. Zuiddam | 2019 | Asymptotic tensor rank of graph tensors: beyond matrix multiplication | Comput. Complexity 28, 57–111 | notice seulement |
| Coppersmith et Winograd 1990 | D. Coppersmith, S. Winograd | 1990 | Matrix multiplication via arithmetic progressions | doi:10.1016/S0747-7171(08)80013-2 | notice seulement |
| Bryant et Tupper 2014 | D. Bryant, P. F. Tupper | 2014 | Diversities and the geometry of hypergraphs | doi:10.46298/dmtcs.2080 | notice seulement |
| Zhou 2026 | H. Zhou | 2026 | Asymptotic spectral geometry and the complexity of tensors | arXiv:2611.38525v3 | notice seulement |
| Lu 2026 | H. Lü | 2026 | Polynomial separation of a shared tensor leg and matrix multiplication in arbitrary characteristic | arXiv:2610.18914v1 | notice seulement |
| Khoruzhii 2026 | K. Khoruzhii | 2026 | Crossing decomposition for subquadratic noncommutative circuits | Lemmata, 2 nov. 2026 | notice seulement |
| Bini 1980 | D. Bini | 1980 | Relations between exact and approximate bilinear algorithms. Applications | doi:10.1007/BF02575865 | notice seulement |
| Vrana et Christandl 2017 | P. Vrana, M. Christandl | 2017 | Entanglement distillation from Greenberger–Horne–Zeilinger shares | arXiv:1603.03964v2 | notice seulement |
| Valiant 1975 | L. G. Valiant | 1975 | On non-linear lower bounds in computational complexity | doi:10.1145/800116.803752 | notice seulement |
| Valiant, Skyum, Berkowitz et Rackoff 1983 | L. G. Valiant, S. Skyum, S. Berkowitz, C. Rackoff | 1983 | Fast parallel computation of polynomials using few processors | SIAM J. Comput. 12 | non lu (cité M2 `grid.tex` l. 20–21 ; notice bibliographique de M2 non ouverte) |
| Stepanov 1969 | S. A. Stepanov | 1969 | (méthode de Stepanov, cité ERH l. 148) | — | non lu (notice ERH non ouverte) |
| Bombieri 1974 | E. Bombieri | 1974 | Counting points on curves over finite fields (d'après S. A. Stepanov) | Sém. Bourbaki, exp. 430 | non lu (cité ERH l. 150) |
| Masser 1985 | D. W. Masser | 1985 | Conjecture in « Open problems » | Proc. Symp. Analytic Number Theory, Imperial College | notice seulement (ABC l. 6978–6982) |
| Oesterlé 1988 | J. Oesterlé | 1988 | Nouvelles approches du « théorème » de Fermat | Astérisque 161–162, 165–186 | notice seulement |
| Nesterenko 1996 | Yu. V. Nesterenko | 1996 | (indépendance algébrique, cité SCH l. 220) | — | non lu |
| Forney et Trott 2004 | G. D. Forney Jr., M. D. Trott | 2004 | The dynamics of group codes: Dual abelian group codes and systems | arXiv:cs/0408038v1 | notice seulement (cité ATG l. 7032) |
| Behrend 1946 | F. A. Behrend | 1946 | On sets of integers which contain no three terms in arithmetical progression | doi:10.1073/pnas.32.12.331 | notice seulement |
| Banaszczyk 1993 | W. Banaszczyk | 1993 | New bounds in some transference theorems in the geometry of numbers | doi:10.1007/BF01445125 | notice seulement |

Les années et titres de Stepanov, Bombieri, Nesterenko et Valiant–Skyum–Berkowitz–Rackoff sont donnés d'après les mentions des manuscrits et ma mémoire, sans relecture de leurs notices. Ils sont à vérifier avant d'entrer dans `memoire/bibliographie.csv`.
