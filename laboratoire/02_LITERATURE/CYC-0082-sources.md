<!-- Rapport du bibliothécaire (rôle Research) de CYC-0082, phase 2, rendu le 2 décembre 2026. Session Claude (Opus 5.5) avec lecture des PDF par extraction de texte (PDFKit) et rendu d'une page en image. Non relu par la direction ni par l'audit. -->

# CYC-0082 · Sources : le lemme de préservation de l'influence de Banakh et Michno et le cas nº 16

## Questions et réponses

**Le cas nº 16 est-il déjà classé ?** Non, d'après les sources lues au 2 décembre 2026. Austrin, Håstad et Martinsson le laissent ouvert (tableau 19, ligne 16). Aucune prépublication trouvée ne le classe. La dichotomie unate de Brakensiek, Guruswami, Kozik et Ren ne s'applique pas, car le cas a des symétries non unates.

**Le lemme 3.6 de Banakh et Michno s'applique-t-il aux symétries du cas nº 16 ?** Oui pour sa forme : il vaut pour toute fonction booléenne d'arité paire assez grande, sans monotonie. Mais il demande une influence totale au plus γ fois l'arité, avec un γ que la source ne donne pas explicitement. On ignore si les symétries du cas nº 16 vérifient cette condition.

**Que manque-t-il pour obtenir la dureté sous « Rich 2-to-1 » ?** Trois propriétés de toutes les symétries, à toute arité : une influence maximale au moins δ, une influence totale sous-linéaire en l'arité, un nombre borné de coordonnées influentes. Aucune source ne les établit pour le cas nº 16. C'est la première étape qui reste à prouver.

## Statut des sources et méthode

- Banakh et Michno, arXiv 2604.22742 v2 (29 octobre 2026, 71 pages) : **[lu]** pour les pages 1 à 23, 25, 29, 30, 33 à 37, 42 à 44 et 68 à 71. Les énoncés ci-dessous sont recopiés de l'extraction de texte ; les formules ont été remises en forme quand l'extraction les avait brouillées.
- Austrin, Håstad et Martinsson, arXiv 2511.21450 v1 (copie de la page de Håstad) : **[lu]** pour les §2.4, §5.1, §8.1, annexes A.1, A.4, B.2. Le tableau 19 a été lu sur le rendu en image de la page 58.
- Brakensiek, Guruswami, Kozik et Ren, hexagon 2611.01095 v1 (26 novembre 2026) : **[lu]** pour la page de présentation, l'introduction (p. 1 et 2), le §2.3 (théorème 2.6) et le §2.7.
- Brakensiek, Guruswami et Sandeep (TheoretiCS 2023), Banakh et Kozik (LICS 2024), Michno (arXiv 2509.26248) : **[résumé seulement]**, par ce qu'en disent Banakh et Michno.
- Les PDF sont dans le dossier de travail de la session, hors du dépôt.

## Ce que le carnet savait déjà

Requêtes lancées depuis la racine du projet, le 2 décembre 2026.

| Requête | Ce qu'elle a rendu |
|---|---|
| `memoire.py mots "polymorphisme influence mineur"` | Aucune fiche avec les trois mots. Les plus proches : la fiche de blocage du cas nº 16, l'état de l'art des promesses, puis des familles de la veille sans rapport (239, 226, 321, 127, 186). |
| `memoire.py sens "Comment l'influence des coordonnées d'un polymorphisme se conserve-t-elle sous un mineur 2-à-1 aléatoire ?"` | Aucune correspondance. |
| `memoire.py sens "dureté d'un problème à promesse par les influences"` | La fiche du couple (R, NAE₄) du cycle 78, la magnification, la fiche pequalnp, puis une liste de familles de la veille rangées sous « Délimiter les cas OUI, NON », dont les familles 102 et 105. |
| `memoire.py sens "jeux 2-à-1"` et `memoire.py mots "2-à-1"` | Aucune correspondance par le sens ; par les mots, des familles sans rapport (076, 273, 080…). |
| `mots_sens.py` : même question que la deuxième ligne | L'état de l'art des promesses (section sur le cas nº 16), puis les familles 357, 127, 239, 125. |
| `mots_sens.py` : « La conjecture des jeux 2-à-1 à complétude parfaite est-elle démontrée ? » | Famille 105 en tête (mots et sens), puis familles 102, 176, 113, 258. |
| `mots_sens.py` : « Quels critères de dureté pour un problème à promesse booléen quand les polymorphismes votent ? » | L'état de l'art des promesses (§3), la fiche du cycle 78, la fiche de blocage, les quatre pistes de transformation. |

Fiches lues en entier : la fiche de blocage `fiches/2026-11-29-blocage-point-d-appui-qui-grandit.md`, l'état de l'art `fiches/2026-11-29-problemes-a-promesse-booleens-etat-de-l-art.md`, la fiche du cycle 78 `fiches/2026-11-29-un-couple-a-promesse-classe-difficile.md`, la famille 105 `fiches/openai-math-105/README.md`, la note `laboratoire/02_LITERATURE/schema-transportable/jets/08-point-d-appui.md`. Énoncés lus : cycles 72 à 75, 77 et 79 (titres seulement : seuls 72, 78 et 79 portent sur les symétries des contraintes).

Ce que le carnet savait :

- La plus petite affectation fixante des symétries du cas nº 16 vaut 3, 3, 4, 4, 5 aux arités 5 à 9 (fiche de blocage, calcul par deux solveurs, non audité).
- Le cas ordonné est classé sous « Rich 2-to-1 » ; une dichotomie unate sans conjecture est annoncée le 26 novembre 2026 (état de l'art, sources non relues).
- Le cycle 78 a classé (R, NAE₄) NP-dur par un choix borné (BBKO, corollaire 5.12), méthode qui demande la compatibilité avec **tous** les mineurs.
- La famille 105 rapporte une prépublication d'OpenAI (23 septembre 2026) qui démontre la dureté des jeux 2-à-1 à complétude parfaite. Elle ne parle pas de la version « Rich ».
- La note 08 rapporte le lemme 3.6, la recette en trois étapes et un calcul : 1 046 symétries d'arité 5, dont 195 non unates. Elle n'est pas auditée.

Ce que le carnet ignorait : l'énoncé exact du lemme 3.6, la définition d'une loi raisonnable, la place du cas nº 16 dans le tableau 19 d'AHM (non unate, sans ADA de grande taille, 81 cas dépendants), et le fait qu'AHM signalent pour ce prédicat des symétries bloc-symétriques (7, 8).

## 1. Énoncés exacts de Banakh et Michno

Notations de la source : \([n]=\{1,\dots,n\}\) ; \(x\oplus i\) est \(x\) avec la coordonnée \(i\) inversée ; \(|x|\) est le poids de Hamming.

### 1.1 Influences (§2.2, p. 9 et 10)

**Définition (Influence), p. 9.** Pour \(f:\{0,1\}^n\to\mathbb R\), \(i\in[n]\) et une loi \(\Omega\) sur \(\{0,1\}^n\) :
\[
\mathrm{Inf}^{\Omega}_i[f]=\mathbb E_{x\sim\Omega}\big[(f(x)-f(x\oplus i))^2\big].
\]
Pour \(f\) booléenne, c'est la probabilité que changer \(x_i\) change la valeur. L'influence totale est \(I^{\Omega}[f]=\sum_{i=1}^n \mathrm{Inf}^{\Omega}_i[f]\).

**Loi biaisée.** \(\mu_p\) est la loi de Bernoulli avec \(\mu_p(1)=p\), et \(\mu_p^n\) la loi produit. On note \(\mathrm{Inf}^{(p)}_i[f]=\mathrm{Inf}^{\mu_p}_i[f]\). Sans indice, \(\mathrm{Inf}_i[f]\) désigne la loi uniforme \(\mu_{1/2}\).

**Définition (Shapley distribution), p. 10.** Pour tout \(n\ge1\), \(\Phi_n(x)=\dfrac{1}{(n+1)\binom{n}{|x|}}\). La valeur de Shapley de \(i\) est \(\mathrm{Inf}^{\Phi}_i[f]\).

**Proposition 2.3 (d'après Owen), p. 10.** Pour \(f:\{0,1\}^n\to\{0,1\}\) et \(i\in[n]\) : \(\mathrm{Inf}^{\Phi}_i[f]=\int_0^1 \mathrm{Inf}^{(p)}_i[f]\,dp\).

### 1.2 Mineurs 2-à-1 aléatoires et condition de dureté (§3.1 et §3.2, p. 14 à 16)

**Définition (Minor), p. 8.** Le mineur de \(f:A^n\to B\) par \(\pi:[n]\to[m]\) est \(f^{\pi}:(x_1,\dots,x_m)\mapsto f(x_{\pi(1)},\dots,x_{\pi(n)})\).

**Définition (2-to-1 map), p. 14.** Une application \(\pi:[2n]\to[n]\) est 2-à-1 si \(|\pi^{-1}(i)|=2\) pour tout \(i\in[n]\). Un **mineur 2-à-1 aléatoire** est \(f^{\pi}\) avec \(\pi\) tirée uniformément parmi les applications 2-à-1 \([2n]\to[n]\) (formulation du théorème 3.5 et du lemme 3.6).

**Définition (Random 2-to-1 hardness condition), p. 16.** Un minion \(\mathcal M\) vérifie la condition 2-à-1 aléatoire s'il existe \(C,\tau>0\) et une application \(\mathrm{Sel}\) qui associe à chaque \(f\in\mathcal M\) un ensemble de ses coordonnées tels que :
1. \(|\mathrm{Sel}(f)|\le C\) ;
2. si \(f\) a une arité paire \(2n\), alors \(\Pr_{\pi}\big[\pi(\mathrm{Sel}(f))\cap\mathrm{Sel}(f^{\pi})\ne\varnothing\big]\ge\tau\), où \(\pi:[2n]\to[n]\) est une application 2-à-1 tirée uniformément.

**Théorème 3.4 (d'après BGS23), p. 16.** Soit \((\mathbb A,\mathbb B)\) un gabarit de PCSP. Si \(\mathrm{Pol}(\mathbb A,\mathbb B)\) vérifie la condition 2-à-1 aléatoire, alors \(\mathrm{PCSP}(\mathbb A,\mathbb B)\) est NP-dur, sous la conjecture Rich 2-to-1. (Preuve en annexe E : réduction de Gap-Rich-2-to-1 vers le problème des conditions de mineurs à promesse, proposition E.1, puis BBKO §3.3.)

**Théorème 3.5 (BGS23, lemme 4.4), p. 16.** Soit \(\delta>0\). Il existe \(N=N(\delta)>0\) et \(\tau=\tau(\delta)>0\) tels que : si \(f:\{0,1\}^{2n}\to\{0,1\}\) est croissante avec \(2n\ge N\), alors
\[
\forall i\in[2n]:\ \mathrm{Inf}^{\Phi}_i[f]\ge\delta\implies \Pr_{\pi}\big[\mathrm{Inf}^{\Phi}_{\pi(i)}[f^{\pi}]\ge\tau\big]\ge\tau .
\]

### 1.3 Lois raisonnables (§3.3, p. 16 et 17)

Une famille de lois est \(\Omega=\{\Omega_n:n\ge1\}\), \(\Omega_n\) loi sur \(\{0,1\}^n\). Pour \(\pi:[n]\to[m]\) et \(y\in\{0,1\}^m\), le tiré en arrière \(\pi^{-1}(y)\) est le \(x\in\{0,1\}^n\) avec \(x_i=y_{\pi(i)}\).

**Définition (Pull-back distribution), p. 17.** \(\mathrm{PB}^{\Omega}_{2n}(x)=\mathbb E_{\pi}\big[\Pr_{y\sim\Omega_n}[\pi^{-1}(y)=x]\big]\), où \(\pi:[2n]\to[n]\) est 2-à-1 uniforme ; arbitraire en dimension impaire.

**Définition (Reasonable distributions), p. 17.** \(\Omega\) est raisonnable si :
1. **(Symétrie)** pour tout \(n\ge1\) et \(x,y\in\{0,1\}^n\), \(|x|=|y|\Rightarrow\Omega_n(x)=\Omega_n(y)\). On note alors \(\Omega_n(k)\) la masse d'un mot de poids \(k\).
2. **(Compatibilité avec le tiré en arrière)** il existe \(C>0\) tel que pour tout \(n\ge1\) et \(x\in\{0,1\}^{2n}\) : \(|x|\) pair \(\Rightarrow \mathrm{PB}^{\Omega}(x)\ge C\cdot\Omega(x)\).
3. Pour tout \(\varepsilon>0\), il existe \([\alpha,\beta]\subseteq[0,1]\), \(\lambda\in(0,1)\) et \(N\ge1\) tels que pour tout \(n\ge N\) :
   - \(\Omega_n\{x:|x|\in[\alpha n,\beta n]\}\ge1-\varepsilon\) ;
   - **(platitude)** \(\forall k\in\{0,\dots,n\}:\ \Omega_n\{x:|x|=k\}<\varepsilon\) ;
   - **(régularité)** \(\forall k\in[\alpha n,\beta n]:\ \Omega_n(k\pm1)/\Omega_n(k)\in(\lambda,1/\lambda)\) ;
   - **(cohérence)** \(\forall k\in[\alpha n,\beta n]:\ \Omega_{n\pm1}(k)/\Omega_n(k)\in(\lambda,1/\lambda)\).

**Proposition 3.7, p. 18.** \(\mu_p=\{\mu_p^n\}\) est raisonnable pour tout \(p\in(0,1)\), et \(\Phi=\{\Phi_n\}\) est raisonnable.

### 1.4 Le lemme 3.6 (p. 18 ; preuve en annexe A)

**Lemma 3.6 (Influence Preservation Lemma).** Soit \(\Omega\) une famille de lois raisonnable et \(\delta>0\). Il existe des constantes \(N,\gamma,\tau>0\) ne dépendant que de \((\Omega,\delta)\) telles que : soit \(f:\{0,1\}^{2n}\to\{0,1\}\) une fonction d'arité \(2n\ge N\). Si \(\sum_i \mathrm{Inf}^{\Omega}_i[f]\le\gamma\cdot(2n)\), alors
\[
\forall i\in[2n]:\ \mathrm{Inf}^{\Omega}_i[f]\ge\delta\implies \Pr_{\pi}\big[\mathrm{Inf}^{\Omega}_{\pi(i)}[f^{\pi}]\ge\tau\big]\ge\tau,
\]
où \(\pi:[2n]\to[n]\) est une application 2-à-1 tirée uniformément.

**Corollaire 3.8 (Cube Influence Preservation), p. 20.** Soit \(\lambda\in(0,1/2)\) et \(\delta>0\). Il existe \(N=N(\lambda,\delta)\), \(\gamma=\gamma(\lambda,\delta)>0\), \(\tau=\tau(\lambda,\delta)>0\) tels que : si \(p\in(\lambda,1-\lambda)\) et \(f:\{0,1\}^{2n}\to\{0,1\}\) avec \(2n\ge N\) et \(I^{(p)}[f]\le\gamma\cdot(2n)\), alors la même conclusion vaut avec \(\mathrm{Inf}^{(p)}\). Le corollaire analogue pour \(\Phi\) est annoncé p. 20 sans numéro (« Shapley Influence Preservation »).

**La recette (p. 18), paraphrasée.** (1) Choisir une loi raisonnable, typiquement \(\mu_p\) ou \(\Phi\). (2) Montrer que toute symétrie a une influence totale petite, par exemple sous-linéaire. (3) Montrer que le nombre de coordonnées influentes est borné par une constante. On sélectionne alors les coordonnées influentes et le théorème 3.4 conclut. Les auteurs précisent que (3) seul ne suffit pas pour la condition de choix multiple, à cause des mineurs adverses du §3.1.

**Où le lemme ne s'étend pas (sources).** Pour des mineurs quelconques, l'influence peut disparaître : exemple 3.1 (seuils linéaires à poids positifs, groupes de grande taille, p. 13) et exemple 3.2 avec l'affirmation 3.3 (seuil polynomial de degré 2, mineurs 2-à-1 **non aléatoires**, p. 14 et 15). BGS23, théorème 5.1, montre que la probabilité de la conclusion ne peut pas être portée à 1, même pour des fonctions croissantes (p. 16). La définition des lois raisonnables exclut les lois sur une tranche du cube et les lois produit non symétriques ; les auteurs le disent p. 18. *Correction du 3 décembre 2026 (relecture de la p. 18 pour le blocage C2, [relevé](C2-lemme-3-6-sous-loi-biaisee.md)) : la source exclut les lois produit qui pondèrent les coordonnées selon leur rôle ; la loi produit μ_p, de biais commun à toutes les coordonnées, est raisonnable pour tout p ∈ (0,1) (proposition 3.7, p. 18).*

### 1.5 Le théorème 1.1 et ses instances

**Théorème 1.1, p. 6.** Supposons que \((\mathbb A,\mathbb B)\) soit un gabarit de PCSP unate ou à seuils polynomiaux. Si
\[
\exists p,\delta>0:\ \forall f\in\mathrm{Pol}(\mathbb A,\mathbb B):\ \max_i \mathrm{Inf}^{(p)}_i[f]\ge\delta,
\]
alors \(\mathrm{PCSP}(\mathbb A,\mathbb B)\) est NP-dur, sous la conjecture Rich 2-to-1. Les deux résultats valent aussi avec la loi de Shapley (théorèmes 4.6 et 5.21).

Définitions associées. *Unate* (p. 5) : chaque coordonnée est croissante ou décroissante. *PCSP à seuils polynomiaux* (p. 21) : \(\mathrm{Pol}(\mathbb A,\mathbb B)\subseteq\mathrm{PTF}_k\) pour un \(k\ge1\), où \(\mathrm{PTF}_k\) est l'ensemble des \(f=\mathbf 1[Q(x)>0]\) avec \(Q\) multilinéaire réel de degré au plus \(k\). Le théorème 1.1 combine le théorème 4.1 (seuils polynomiaux) et le théorème 5.14 (unate).

Ingrédients de la preuve, cas unate : lemme 5.15, \(\mathrm{Inf}^{(p)}_i[f]=\hat f(\{i\})/\sqrt{p(1-p)}\) ; corollaire 5.16, \(I^{(p)}[f]\le\sqrt{n/(p(1-p))}\) ; proposition 5.17, nombre borné de coordonnées d'influence au moins δ ; pour Φ, proposition 5.18 (\(I^{\Phi}[f]=o(n)\)) et lemme 5.19 (\(\sum_i \mathrm{Inf}^{\Phi}_i[f]^2\le\pi^2/4\)). Tous utilisent l'hypothèse unate (p. 33 à 35).

**Proposition 4.5, p. 22 (schéma de la preuve générale).** Pour un minion \(\mathcal M\subseteq\mathrm{PTF}_k\) avec influence maximale au moins δ, on pose \(\mathrm{Sel}(f)=\{i:\mathrm{Inf}^{(p)}_i[f]\ge\tau\}\) si \(\mathrm{ar}(f)\ge N\), et \(\mathrm{Sel}(f)=[\mathrm{ar}(f)]\) sinon, avec \(\tau\le\delta\). La preuve n'utilise que trois faits : l'influence totale est au plus \(\gamma\cdot\mathrm{ar}(f)\) au-delà de \(N\) (proposition 4.3), le nombre de coordonnées d'influence au moins τ est borné (proposition 4.4), et le corollaire 3.8.

### 1.6 La conjecture Rich 2-to-1 (annexe E.1, p. 69)

**Définition (Label Cover).** Une instance \(\Psi=(L\cup R,E,\Sigma_L,\Sigma_R,\Pi)\) : un graphe biparti, des alphabets \([\Sigma_L],[\Sigma_R]\), une contrainte fonctionnelle \(\pi_e:[\Sigma_L]\to[\Sigma_R]\) par arête. La contrainte de \(e=(u,v)\) est satisfaite si \(\pi_e(\sigma(u))=\sigma(v)\). La valeur est la plus grande fraction de contraintes satisfaites.

**Définition (Gap Label Cover).** Pour \(n\ge1\) et \(0\le\varepsilon\le\delta\le1\), Gap-Label-Cover\(_n[\delta,\varepsilon]\) : étant donné \(\Psi\) avec \(\Sigma_L,\Sigma_R\le n\), répondre OUI si un étiquetage satisfait au moins une fraction δ, NON si tout étiquetage satisfait au plus une fraction ε.

**Définition (Richness).** \(\Psi\) est Rich 2-to-1 si toutes les contraintes sont des applications 2-à-1, et si choisir uniformément une contrainte adjacente à un sommet fixé de \(L\) donne la loi uniforme sur toutes les applications 2-à-1 \([2n]\to[n]\). La variante restreinte se note Gap-Rich-2-to-1\(_n[\delta,\varepsilon]\).

**Conjecture 1 (Rich 2-to-1 Conjecture [BKM21]).** Pour tout \(0<\varepsilon<1\), le problème Gap-Rich-2-to-1\(_n[1,\varepsilon]\) est NP-dur pour \(n\) assez grand.

Note 30 de la source : dans la formulation d'origine de Braverman, Khot et Minzer, la richesse est plus faible (seule la loi des partitions en paires est uniforme) ; la formulation de BM vient de BGS23.

**Statut d'après les sources.** BM, p. 15 et 16 : en complétude parfaite, Rich 2-to-1 renforce la conjecture 2-to-1 ; en complétude imparfaite, BKM21 l'ont montrée équivalente à la conjecture des jeux uniques. BM, p. 4 et 14 : OpenAI revendique une preuve de la conjecture 2-to-1 à complétude parfaite [Ope26a], Fei, Minzer et Wang le cas 4-à-1 [FMW26]. Aucune source lue ne revendique une preuve de la version Rich. La famille 105 du carnet décrit la prépublication d'OpenAI sans parler de richesse.

## 2. Traduction dans le modèle du cycle

### 2.1 Conventions

- **Influence.** La définition de BM, pour \(f\) à valeurs dans \(\{0,1\}\), est exactement celle de l'énoncé : probabilité que changer \(x_i\) change \(f\). Il n'y a pas de facteur 4, car les fonctions sont à valeurs \(\{0,1\}\) et non \(\pm1\) (BM, note 5, p. 4).
- **Influence de Shapley.** La loi \(\Phi_n\) de BM donne, par la proposition 2.3, la moyenne des influences biaisées sur \(p\in[0,1]\). C'est la formule d'Owen de l'énoncé. La source l'emploie à égalité avec \(\mu_p\).
- **Normalisation de l'hypothèse.** \(\sum_i\mathrm{Inf}^{\Omega}_i[f]\le\gamma\cdot(2n)\), où \(2n\) est l'**arité** de \(f\). Autrement dit, l'influence moyenne par coordonnée est au plus γ. Chaque influence vaut au plus 1, donc la borne triviale est l'arité ; l'hypothèse demande une fraction γ de cette borne. La constante γ dépend de \((\Omega,\delta)\) et n'est pas explicite dans la source. `[Inférence]` On ne peut donc pas comparer une mesure à une arité fixée (par exemple 2,875 à l'arité 5) à « γ·2n ». La forme vérifiable est asymptotique : une influence totale \(o(\text{arité})\), uniformément sur les symétries, suffit, comme dans les propositions 4.3 et 5.18 de la source. Une influence totale bornée par une constante suffit aussi.
- **Mineur 2-à-1 aléatoire.** \(\pi\) uniforme parmi les applications \([2n]\to[n]\) dont chaque fibre a deux éléments ; il n'existe qu'en arité paire.

### 2.2 Hypothèses du lemme 3.6, une par une

| Hypothèse de la source | Traduction pour une symétrie \(f\) du cas nº 16 | État |
|---|---|---|
| \(f:\{0,1\}^{2n}\to\{0,1\}\) quelconque | toute symétrie, pliée et idempotente ou non ; aucune monotonie demandée | **remplie** |
| arité paire \(2n\) | les symétries d'arité paire seulement ; la condition 2 de dureté ne porte que sur elles | **remplie par restriction** |
| \(2n\ge N(\Omega,\delta)\) | une arité au-delà d'un seuil non explicite ; les arités 5 à 9 du cycle ne garantissent rien | **non contrôlable par le calcul** |
| \(\Omega\) raisonnable | \(\mu_p\) avec \(p\in(0,1)\), ou \(\Phi\) (proposition 3.7) ; la loi uniforme est \(\mu_{1/2}\) | **remplie** pour ces lois |
| \(I^{\Omega}[f]\le\gamma\cdot\mathrm{ar}(f)\) | influence moyenne par coordonnée au plus γ, γ inconnu | **ouvert** |
| conclusion pour chaque \(i\) avec \(\mathrm{Inf}^{\Omega}_i[f]\ge\delta\) | si aucune coordonnée n'a d'influence δ, le lemme ne dit rien | sans hypothèse supplémentaire |

`[Inférence]` Pour une symétrie pliée, \(\mathrm{Inf}^{(p)}_i[f]=\mathrm{Inf}^{(1-p)}_i[f]\) : la négation de toutes les entrées envoie \(\mu_p\) sur \(\mu_{1-p}\) et conserve les points où \(i\) est pivot. Il suffit donc d'étudier \(p\le1/2\).

`[Inférence]` Une coordonnée fictive a une influence nulle sous toute loi. Elle ne gêne pas le lemme et n'entre jamais dans la sélection au-delà de l'arité \(N\). Les applications 2-à-1 sont surjectives : elles n'ajoutent pas de coordonnée fictive.

### 2.3 Hypothèses de la condition 2-à-1 aléatoire et du théorème 3.4

| Hypothèse | Traduction | État |
|---|---|---|
| gabarit \((\mathbb A,\mathbb B)\) quelconque | \(\mathrm{fiPCSP}(A,\mathrm{OU}_5)\) ; AHM, §2 : ses symétries sont exactement les polymorphismes pliés et idempotents de \(\mathrm{PCSP}(A,\mathrm{OU}_5)\) | **remplie** |
| \(\mathrm{Sel}\) définie sur tout le minion, \(|\mathrm{Sel}(f)|\le C\) | un choix d'au plus \(C\) coordonnées par symétrie, à toute arité | **ouvert** |
| \(\Pr_\pi[\pi(\mathrm{Sel}(f))\cap\mathrm{Sel}(f^\pi)\ne\varnothing]\ge\tau\) en arité paire | compatibilité avec un mineur 2-à-1 aléatoire seulement, pas avec tous les mineurs | **ouvert** |
| conjecture Rich 2-to-1 | hypothèse de complexité extérieure, non démontrée d'après les sources | **conditionnel** |

`[Inférence, d'après la preuve de la proposition 4.5, p. 22 et 23]` La preuve de la proposition 4.5 n'utilise pas la forme polynomiale des fonctions, seulement trois faits. On peut la recopier pour tout minion booléen et toute loi raisonnable \(\Omega\) en remplaçant le corollaire 3.8 par le lemme 3.6. Elle donne : si
- **(H1)** il existe \(\delta>0\) tel que toute symétrie a une coordonnée d'influence \(\Omega\) au moins δ ;
- **(H2)** l'influence totale de toute symétrie d'arité au moins \(N\) est au plus \(\gamma\cdot\)arité, avec les \(N,\gamma\) du lemme 3.6 pour \((\Omega,\delta)\) ; une borne \(o(\text{arité})\) uniforme suffit ;
- **(H3)** pour le seuil \(\tau'=\min(\tau,\delta)\) fourni par le lemme, le nombre de coordonnées d'influence au moins \(\tau'\) est borné uniformément ; comme τ n'est pas explicite, il faut en pratique cette borne pour tout seuil ;

alors le minion vérifie la condition 2-à-1 aléatoire, et le théorème 3.4 donne la NP-dureté sous Rich 2-to-1.

`[Inférence]` Si l'influence totale est bornée par une constante \(K\), (H2) et (H3) tiennent ensemble : au plus \(K/\tau'\) coordonnées ont une influence au moins \(\tau'\). Une borne seulement sous-linéaire ne donne pas (H3).

### 2.4 Le théorème 1.1 tel quel

Il demande un gabarit unate ou à seuils polynomiaux de degré borné.

- **Unate : non.** AHM, tableau 19, ligne 16 : la colonne « Unate » est vide pour \(A=\{00111,01011,01100,01101,10001,10010\}\). La légende dit qu'une coche signifie que toutes les symétries sont unates. AHM testent ce point par leur lemme A.1 (un minion est unate si et seulement s'il ne contient aucune fonction d'arité 5 avec \(f(00011)=0\), \(f(10011)=1\), \(f(00101)=1\), \(f(10101)=0\)). Contrôle du bibliothécaire, programme du dossier de travail, non audité : la fonction pliée et idempotente d'arité 5 qui vaut 1 exactement sur {00101, 00111, 01010, 01101, 01111, 10001, 10011, 10100, 10110, 10111, 11001, 11011, 11100, 11101, 11110, 11111} est une symétrie (aucune des 7 776 matrices ne donne la ligne nulle), et elle a ce motif. Sa première coordonnée est croissante en 0011 et décroissante en 0101. Le même programme compte 1 046 symétries pliées et idempotentes d'arité 5, dont 195 non unates, comme la note 08. Ce contrôle ne remplace pas le recompte R2.
- **Seuils polynomiaux de degré borné : inconnu.** Aucune source ne dit si toutes les symétries du cas nº 16 sont des \(\mathrm{PTF}_k\) pour un \(k\) fixe. `[Inférence]` Toute fonction d'arité \(n\) est un seuil polynomial de degré \(n\) ; la question porte sur un degré uniforme. Une symétrie non unate peut être un seuil de degré 2.

Le théorème 1.1 ne s'applique donc pas tel quel. Seuls le lemme 3.6 et le théorème 3.4, plus généraux, restent disponibles.

### 2.5 Exemples limites de l'énoncé, côté source

- **Majorité.** BM, exemple 5.3, p. 25 : l'influence totale de la majorité sous la loi uniforme n'est pas bornée quand l'arité croît. `[de mémoire, O'Donnell 2014]` Elle croît comme la racine de l'arité, donc reste sous-linéaire. `[Inférence, calcul élémentaire]` Influences uniformes : 1/2 par coordonnée pour Maj₃, \(\binom42/2^4=0{,}375\) pour Maj₅ ; valeurs de Shapley 1/3 et 1/5, car la majorité est croissante et symétrique : BM, p. 5, bornent par 1 la somme des valeurs de Shapley d'une fonction croissante, et cette somme vaut exactement 1 quand la fonction passe de 0 à 1 sur le chemin de 0…0 à 1…1. Une famille de majorités à toute arité mettrait (H1) en défaut sous \(\Phi\) et sous \(\mu_{1/2}\). D'après la note 08, non auditée, la majorité cesse d'être une symétrie à l'arité 9.
- **Parité.** BM, p. 4 : toutes ses influences valent 1. Elle met (H2) en défaut. Pour le cas nº 16, on ignore si une symétrie s'en approche.

## 3. Antériorité : le cas nº 16 est-il déjà classé ?

**Identification.** Le cas nº 16 du carnet est le **prédicat 16 du tableau 19** d'AHM (25 prédicats minimaux inconnus, arité 5, problème \(\mathrm{fiPCSP}(A,\mathrm{OR})\)) : même ensemble \(A\), même nombre de cas dépendants. Ligne lue sur l'image de la page 58 : Unate vide ; ADA ✗ ; UnCADA vide ; UnDADA vide ; Dép. 9/81. La légende : « ✗ » dans la colonne ADA signifie que le minion est sans t-ADA pour un certain t ; 81 prédicats inconnus deviendraient NP-durs si celui-ci l'était, dont 9 ne sont impliqués par aucun autre prédicat du tableau.

**Attention à une confusion possible.** AHM, §8.1, parlent du « 16th predicate in Table 20 » : c'est un autre prédicat, les 10 mots cycliques de poids 2 ou 3 (= C₅). Ce n'est pas le cas nº 16 du carnet.

| Source | Ce qu'elle classe | S'applique au cas nº 16 ? | Statut |
|---|---|---|---|
| AHM, arXiv 2511.21450 (SODA 2026), tableaux 19 et 20, §8.1 | arité ≤ 4 en entier ; arité 5 sauf 189 prédicats | **Non** : le cas est listé parmi les inconnus. §8.1 : BLP+AIP ne suffit pas pour ces prédicats (vérifié en annexe A.1) ; le prédicat 16 du tableau 19 admet des symétries bloc-symétriques (7, 8) ; les auteurs n'ont trouvé, pour aucun prédicat inconnu, de famille de symétries à affectations fixantes minimales arbitrairement grandes. Aucune mention d'influence, de Fourier ni de Rich 2-to-1 dans le texte. | [lu] |
| Brakensiek, Guruswami, Kozik, Ren, hexagon 2611.01095 v1, théorème 2.6 | dichotomie sans conjecture quand **toutes** les symétries sont unates : BLP+AIP si des symétries bloc-symétriques \((t,t+1)\) existent pour tout \(t\), NP-dur sinon | **Non** : le cas nº 16 a des symétries non unates (§2.4). Le texte ne traite pas les gabarits non unates ni les problèmes pliés de type Promise-SAT. Son corollaire 2.12 classe \(\mathrm{PCSP}(C_r,\mathrm{NAE}_r[q])\) **ordinaire**, sans négations ; il cite AHM §8.1 à propos de C₅, autre prédicat. Provenance déclarée : preuves surtout trouvées avec ChatGPT-6 Astra, certaines encore non vérifiées. | [lu] |
| Brakensiek, Guruswami, Sandeep, TheoretiCS 2023, théorème 1.1 | gabarits ordonnés (toutes les symétries croissantes), dureté sous Rich 2-to-1 | **Non** : il existe des symétries non croissantes (même non unates). | [résumé seulement], via BM p. 3, 5 et 16 |
| Banakh et Kozik, LICS 2024, théorème 1.2 | gabarits dont toutes les symétries sont des seuils linéaires | **Non** : un seuil linéaire est unate (BM, p. 29) ; le cas nº 16 a des symétries non unates. | [résumé seulement], via BM p. 5 et 7 |
| Michno, arXiv 2509.26248 (2025) | seuils polynomiaux à coefficients positifs ou nuls | **Non établi, probablement non** : BM, p. 14, parlent de seuils polynomiaux à poids positifs. `[Inférence]` Un tel seuil est croissant, ce qui exclut les symétries non unates du cas nº 16. Texte non lu. | [résumé seulement] |
| Banakh et Michno, arXiv 2604.22742 v2, théorèmes 1.1, 4.1, 4.6, 5.14, 5.21 | unate ou seuils polynomiaux de degré borné, sous Rich 2-to-1, si l'influence maximale ne tend pas vers 0 | **Non tel quel** (§2.4) ; le lemme 3.6 et le théorème 3.4 restent applicables sous (H1)–(H3). | [lu] |
| Recherche web (2 décembre 2026) : « Boolean promise CSP polymorphisms 2026 », suites d'AHM, « Promise-SAT », « fiPCSP » | rien sur le prédicat 16 ; trouvés : arXiv 2602.10368 (satisfiabilité robuste), 2602.00778 (méta-problème des promesses), 2511.23445 (polymorphismes quantiques) | **Non** d'après les titres et résumés | [résumé seulement] |

**Conclusion de l'antériorité.** Aucun résultat publié ou prépublié lu ne classe le cas nº 16, ni une sous-famille de ses symétries qui suffirait à le classer. L'API d'arXiv a refusé les requêtes (code 403) : la recherche des prépublications de 2026 repose sur un moteur de recherche et peut être incomplète.

## 4. Déduction depuis le théorème le plus général trouvé

**Source.** Banakh et Michno, arXiv 2604.22742 v2 : lemme 3.6, proposition 3.7, théorème 3.4, et la preuve de la proposition 4.5. Les références de BGKR indiquent l'article accepté à SODA 2027 [résumé seulement].

**Hypothèses et traduction.** Voir §2.2 et §2.3 : avec \(\Omega\in\{\mu_p,\Phi\}\), il faut (H1), (H2), (H3) pour le minion des symétries pliées et idempotentes de \((A,\mathrm{OU}_5)\).

**Déduction disponible** `[Inférence]`. Si (H1), (H2) et (H3) tiennent pour une même loi raisonnable, la recette de la proposition 4.5 donne la condition 2-à-1 aléatoire, puis le théorème 3.4 donne : \(\mathrm{fiPCSP}(A,\mathrm{OU}_5)\) est NP-dur sous la conjecture Rich 2-to-1. Par AHM (colonne « Dép. »), 81 prédicats inconnus d'arité 5 le seraient aussi, sous la même conjecture.

**Première étape qui reste à prouver.** (H1) : une borne inférieure uniforme δ > 0 sur l'influence maximale de toutes les symétries, sous \(\mu_p\) ou \(\Phi\). Aucune source ne l'établit pour un minion non unate. Pour le cas unate, (H2) et (H3) découlent du lemme 5.15, qui utilise l'unateness ; il n'y a pas d'analogue pour des fonctions non unates dans les sources lues. Viennent ensuite (H2) et (H3).

**Question restée sans réponse.** Les symétries du cas nº 16 ont-elles, à toute arité, une influence totale bornée ou sous-linéaire sous une loi raisonnable, et une coordonnée d'influence au moins δ ? Les mesures R3 peuvent seulement donner des indices. Le seuil \(N\) et la constante γ du lemme ne sont pas explicites, donc aucune arité finie ne vérifie l'hypothèse.

`[Inférence]` Un résultat négatif sur (H1) n'exclut que cette méthode. AHM indiquent que le cas pourrait être NP-dur par affectations fixantes (§8.1), et BLP+AIP ne le résout pas (annexe A.1).

## 5. Barrières

Le résultat visé est une NP-dureté conditionnelle d'un problème à promesse : une réduction depuis Gap-Rich-2-to-1, pas une borne inférieure inconditionnelle. Valeurs tirées des sources seulement.

| Barrière | Valeur | Source et certitude |
|---|---|---|
| Relativisation | **non analysé** | BM, AHM, BGKR : aucune occurrence de « relativ », « oracle », « natural proof », « algebriz » dans les textes extraits (recherche dans le texte intégral). Certitude élevée que ces sources n'en parlent pas. |
| Preuves naturelles | **non analysé** | même constat. |
| Algébrisation | **non analysé** | même constat. |

Le carnet (`fiches/2026-11-29-formes-de-p-contre-np.md`, ligne « Symétries des contraintes ») note seulement que la dureté suppose P ≠ NP. Aucune source lue ne relie ce type de dureté conditionnelle aux trois barrières.

## 6. Contrôle de la note 08, non auditée

| Affirmation de la note | Vérification sur la source |
|---|---|
| Lemme 3.6 : toute fonction booléenne, loi raisonnable, influence totale ≤ γ·2n (« p. 16 ») | **Exact sur le fond**. Le lemme est p. 18 de la v2, pas p. 16. γ dépend de (Ω, δ) et n'est pas explicite ; la note ne le dit pas. |
| BGS lemme 4.4 : valeur de Shapley ≥ δ, influence ≥ τ avec probabilité ≥ τ | **Exact** (BM, théorème 3.5, p. 16). La note omet que \(f\) doit être croissante d'arité \(2n\ge N(\delta)\). |
| « relies heavily on monotonicity » (« p. 15 ») | **Exact**, p. 16. |
| Recette en trois étapes (« p. 16 ») | **Exact**, p. 18. |
| Rich 2-to-1 renforce 2-to-1 en complétude parfaite (« p. 15 ») | **Exact**, p. 15 et 16. |
| Exemples 3.1 et 3.2 (p. 13 et 14) | **Exact**. L'exemple 3.2 vaut pour des mineurs 2-à-1 **non aléatoires**. |
| Kun et Szegedy, « limited success » (p. 6) | **Exact**. |
| Théorème 1.1 : unate et seuils polynomiaux de degré borné | **Exact**. |
| BGKR : preuves surtout trouvées par ChatGPT-6 Astra, certaines encore non vérifiées | **Exact** (déclaration de provenance). |
| 1 046 symétries d'arité 5, 195 non unates | **Confirmé** par un second programme du bibliothécaire (non audité) et par la case vide d'AHM. |
| « AHM : on n'a pas vérifié si un critère d'influence y est discuté » | **Vérifié** : aucune occurrence d'influence, de Fourier ni de Rich 2-to-1 dans AHM. |
| Non relevé par la note | AHM signalent pour ce prédicat des symétries bloc-symétriques (7, 8), et l'absence de famille connue à affectations fixantes non bornées. |

## 7. Ce qui reste à vérifier

- Les textes de BGS23, de Banakh et Kozik et de Michno 2025 n'ont pas été lus : leurs énoncés viennent de BM.
- La preuve du lemme 3.6 (annexe A) n'a été lue qu'au début (affirmations A.1, A.2, lemme A.3). La recopie de la proposition 4.5 à une loi raisonnable quelconque est une inférence du bibliothécaire, à relire.
- Une recherche systématique des prépublications de 2026 sur arXiv (API refusée) et ECCC reste à faire, en particulier toute suite d'AHM.
- Le statut de la conjecture Rich 2-to-1 après les prépublications d'OpenAI et de Fei, Minzer et Wang : aucune source lue ne la dit démontrée.
- Le contrôle de non-unateness et le compte 1 046/195 sont des calculs du bibliothécaire, non audités ; R2 doit les refaire avec son propre programme.

## Sources

- D. Banakh, K. Michno, « Boolean PCSPs through the lens of Fourier Analysis », arXiv 2604.22742 v2, 29 octobre 2026 : [résumé](https://arxiv.org/abs/2604.22742), [PDF v2](https://arxiv.org/pdf/2604.22742v2) **[lu]** (pages listées plus haut).
- P. Austrin, J. Håstad, B. Martinsson, « On the Usefulness of Promises », SODA 2026, arXiv 2511.21450 v1 : [PDF](https://www.csc.kth.se/~johanh/AHMPCSP.pdf) **[lu]** (définition 2.13, théorème 2.15, §2, §5.1, §8.1, annexes A.1, A.4, tableaux 19 et 20).
- J. Brakensiek, V. Guruswami, M. Kozik, X. Ren, « Approximate Coloring Is a Promise CSP », hexagon 2611.01095 v1, 26 novembre 2026 : [page](https://hexagonmath.org/2611.01095v1) **[lu]** (résumé, provenance, introduction, §2.3, §2.7).
- J. Brakensiek, V. Guruswami, S. Sandeep, « Conditional Dichotomy of Boolean Ordered Promise CSPs », TheoretiCS 2 (2023) **[résumé seulement]**.
- D. Banakh, M. Kozik, « Injective hardness condition for PCSPs », LICS 2024 **[résumé seulement]**.
- K. Michno, « On Boolean PCSPs with Polynomial Threshold Polymorphisms », [arXiv 2509.26248](https://arxiv.org/abs/2509.26248) **[résumé seulement]**.
- M. Braverman, S. Khot, D. Minzer, « On Rich 2-to-1 Games », ITCS 2021 **[résumé seulement]**, via BM annexe E.
- Recherche web du 2 décembre 2026 : [arXiv 2602.10368](https://arxiv.org/abs/2602.10368), [arXiv 2602.00778](https://arxiv.org/html/2602.00778v1), [arXiv 2511.23445](https://arxiv.org/html/2511.23445) **[résumé seulement]**, sans rapport direct avec le cas nº 16.
- R. O'Donnell, *Analysis of Boolean Functions*, 2014 **[de mémoire]** (influence totale de la majorité).
