---
aliases:
  - "Famille 116 · Comparer deux ensembles de mots par une évaluation matricielle"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-116/README.md"
---

# Famille 116 · Comparer deux ensembles de mots par une évaluation matricielle

Statut — Appui démontré pour la comparaison des supports déjà projetés de CYC-0013. Gain de coût non établi.  
Relevé — 2026-11-28  
Mots-clés — identité polynomiale non commutative, programmes de chemins, évaluation matricielle, support projeté, mot manquant  
Concepts — verification, oracles, modele, uniforme, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 26)

## Questions et réponses

**Comment détecter une différence entre deux ensembles de mots de même longueur quand ils ont autant d’éléments ?** On code chaque mot par le produit de ses lettres en conservant leur ordre. Lorsque la taille des programmes de chemins est bornée, une seule substitution de matrices convenablement choisies suffit pour détecter une différence entre les supports.

**Comment encoder un support projeté pour tester l’égalité de deux ensembles de mots par identité polynomiale ?** Dans l’algèbre libre, chaque mot indexe un monôme distinct à coefficient un. La différence des deux polynômes est nulle exactement lorsque les supports coïncident, y compris en caractéristique deux.

**Comment traiter les niveaux sautés d’un diagramme ordonné converti en programme de chemins ?** Au niveau sauté, les deux lettres conduisent au même état au niveau suivant. Chaque mot accepté conserve ainsi son propre chemin et son propre monôme.

## En mots simples

Deux ensembles peuvent contenir autant de mots alors qu’un mot du premier manque dans le second. Chaque mot reçoit une écriture qui garde la trace de l’ordre de ses lettres. Lorsque les deux ensembles sont égaux, leurs écritures se compensent terme à terme. Avec une borne sur la taille des graphes qui les décrivent, on peut choisir à l’avance des matrices qui détecteront toute différence.

## Ce qui a débloqué

- **Familles** — algébrisation, construction
- **Sphère de départ** — algèbre
- **Transformation** — M2 associe une série d’intégrales itérées à chaque mot. M1 utilise des décalages de séries en caractéristique positive. M3 ramène la présence d’inverses à l’inversibilité simultanée de matrices affines (M2, §§ 2–4, M1, §§ 2–4 et M3, § 4).
- **Sphère d’accueil** — analyse
- **Outil** — Coder les mots par des intégrales itérées en caractéristique zéro et limiter le nombre de coefficients à conserver. — ancrage : « Les mots sont ici codés par des intégrales itérées. Une borne sur l’ordre du premier coefficient non nul garantit qu’il survit à la troncature. »
- **Hypothèse qui rend l’outil applicable** — Le choix des matrices utilise une borne commune sur la taille des programmes représentant les ensembles. — ancrage : « La famille 116 explique comment choisir à l’avance deux matrices à substituer à ces lettres pour détecter toute différence, si l’on dispose d’une borne sur la taille du programme qui représente les ensembles. »
- **Forme d’obstacle levé** — Distinguer les ensembles par une évaluation qui conserve l’ordre des lettres même quand les effectifs coïncident. — ancrage : « Lorsque la taille des programmes de chemins est bornée, une seule substitution de matrices convenablement choisies suffit pour détecter une différence entre les supports. »
- **Ce que l’outil ne donne pas** — Le test part déjà d’une représentation de l’ensemble des mots qui ont un prolongement.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Deux ensembles de mots binaires peuvent avoir le même effectif et différer par leurs éléments. On peut les comparer en représentant chaque mot par un produit de deux lettres dont l’ordre compte. Ainsi, 01 et 10 donnent des produits distincts. La famille 116 explique comment choisir à l’avance deux matrices à substituer à ces lettres pour détecter toute différence, si l’on dispose d’une borne sur la taille du programme qui représente les ensembles. Le cycle 13 dispose d’un tel programme une fois son diagramme de décision construit.

## Ce que démontrent les trois manuscrits

**M1 · Un seul point dans chaque caractéristique première.** Le générateur reçoit un entier premier promis $p$ en binaire et deux entiers $n,s\geq1$ en unaire. Il produit $n$ matrices sur $\mathbb F_p$, de dimension $O(n^3s^6)$, en un nombre d’opérations binaires polynomial en $n+s+\lceil\log_2 p\rceil$. Le même tuple donne une matrice non nulle pour tout polynôme libre non nul calculé par une formule d’au plus $s$ sommets sur **tout** corps de caractéristique $p$, y compris pour $p=2$. La formule est un arbre d’additions et de multiplications ordonnées, feuilles comprises. Le corollaire couvre aussi les graphes acycliques à arêtes étiquetées par un scalaire ou une variable, en remplaçant $s$ par le nombre de sommets. La preuve code chaque mot en série et remplace la dérivation par le décalage $z\mapsto tz$, avec $t$ indéterminée. Les diviseurs $t^r-1$ restent non nuls pour tout entier $r\geq1$, même en petite caractéristique. [M1, p. 1–3, théorème 1.1 et stratégie, puis p. 13, corollaire 5.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Matrix-Hitting-Points-in-Every-Positive-Characteristic-October-4-2026/uniform-matrix-hitting-points-positive-characteristic.pdf)

**M2 · Un seul point rationnel en caractéristique zéro.** Pour $n,s\geq1$, un algorithme déterministe construit en temps binaire polynomial en $n,s$ un tuple rationnel de dimension $d\leq2ns^2$. Le tuple détecte par une seule évaluation exacte tout polynôme non nul représenté par un arbre sans division d’au plus $s$ sommets, sur tout corps de caractéristique zéro. Les mots sont ici codés par des intégrales itérées. Une borne sur l’ordre du premier coefficient non nul garantit qu’il survit à la troncature. Dans un programme acyclique à $m$ sommets, même avec des sous-chemins partagés, la dimension $d=(n-1)\binom m2+m$ suffit. Cette variante est celle qui sert au laboratoire. Le coût annoncé concerne la génération du tuple. L’accès à une évaluation exacte est une opération supplémentaire. [M2, p. 2, théorème 1.1, p. 10, équation (13), et p. 11–12, proposition 5.1 et application aux chemins](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026.pdf)

**M3 · Une liste rationnelle lorsque l’arbre contient des inverses.** Pour $n,s\geq1$ fournis en unaire, le générateur produit une liste fixe de tuples de matrices rationnelles en temps et longueur totale de sortie polynomiaux en $n+s$. Soit un arbre d’au plus $s$ sommets à constantes rationnelles. S’il admet une évaluation rationnelle définie de valeur non nulle, il existe dans la liste un tuple où tous les inverses de cet arbre sont définis et où sa valeur finale est **inversible**. Le bon tuple peut varier avec l’arbre. La hauteur des constantes et la profondeur des inverses n’exigent aucune borne supplémentaire. La preuve attache aux inverses et à la racine au plus $s+1$ matrices affines d’ordre au plus $2s+1$ dont l’inversibilité simultanée certifie le domaine et le résultat. Cela traite une difficulté absente du codage des supports, qui utilise seulement l’addition et la multiplication. [M3, p. 1, théorème 1.1, et p. 14–15, proposition 4.2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Polynomial-Hitting-Lists-for-Noncommutative-Rational-Formulas-September-24-2026/Polynomial-Hitting-Lists-for-Noncommutative-Rational-Formulas-September-24-2026.pdf)

## Ce que teste le laboratoire

Le cycle 13 reçoit des clauses et un bord ordonné de $k$ bits. Il construit le support $R$ des mots visibles qui admettent **au moins un** prolongement satisfaisant. Il compare $R$ au support $T$ d’une parité gardée et, en cas d’omission, vérifie que la remise du mot trouvé rétablit exactement $T$. Dans le même gestionnaire de diagrammes ordonnés réduits, l’égalité des supports se lit déjà sur leurs racines canoniques. Le cycle constate aussi qu’un oracle répondant seulement à la question « ce mot a-t-il un prolongement ? » doit examiner tous les mots de $T$ pour distinguer avec certitude le modèle intact d’une omission quelconque. [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0013/spec.md) · [Preuve et borne par requêtes](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md)

## Transfert et contrôle sur les clauses

**Construction.** À tout support $S$ associons $P_S=\sum_{w\in S}X_{w_1}\cdots X_{w_k}$, dans l’algèbre libre sur $X_0,X_1$. Chaque mot a son propre coefficient, égal à zéro ou un. Ainsi $P_T-P_R=0$ exactement quand $T=R$, également sur $\mathbb F_2$. Un diagramme ordonné de $N$ nœuds dans l’ordre commun des bits se convertit en programme de chemins en conservant comme état le niveau courant et le nœud restant à lire. Aux niveaux sautés, les deux arcs, d’étiquettes $X_0$ et $X_1$, rejoignent le même état au niveau suivant. Le terminal vrai accepte après le dernier bit. Chaque mot accepté possède alors un unique chemin et le graphe a $O(k(N+2))$ sommets. Deux graphes réunis par des arcs initiaux de poids $+1,-1$ calculent la différence. M1 ou M2 applique son test à ce graphe, avec une borne sur sa taille totale. Ce procédé permet aussi de vérifier la réparation en ajoutant le seul monôme du mot retrouvé.

**Calcul exact.** J’ai énuméré les extensions des 19 premières clauses du témoin historique et recommencé après ajout de $(1\lor2\lor18)$ et $(\neg18\lor3\lor4)$, où les nombres désignent les variables du fichier. Sur les ports 1 à 4, il reste respectivement 12 et 11 mots, avec la seule différence 0000. L’écart polynomial vaut donc $X_0^4$. J’ai ensuite substitué aux lettres 0 et 1 les matrices d’indices 1 et 2 de M2, équation (13), en conservant les cinq premiers coefficients de leur première colonne après évaluation. Au degré quatre, les supports donnent respectivement $55/384$ et $13/128$, soit une différence de $1/24$. On retrouve directement cette valeur pour $X_0^4$ en multipliant les quatre entrées successives de la première sous-diagonale, $1\times(1/2)\times(1/3)\times(1/4)$. La remise de 0000 égalise les cinq coefficients. Cette troncature de dimension cinq suffit pour ce témoin précis. La garantie uniforme dépend de la taille du programme. [Clauses du témoin](../../../laboratoire/07_EXPERIMENTS/CYC-0012/contre-exemple-3-donnees.cnf) · [Variante historique et contrôles du laboratoire](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0013-experience.md)

**Limite de l’appui.** Une substitution matricielle interroge simultanément les coefficients du polynôme. Un oracle d’appartenance mot par mot ne fournit pas cette opération. Compter les prolongements internes au lieu de projeter changerait aussi les coefficients, jusqu’à pouvoir en annuler certains modulo deux. Le passage aux programmes de chemins prend donc pour entrée le support déjà projeté. Les manuscrits ne bornent pas le coût de sa construction depuis les clauses. Le cycle dispose déjà d’une comparaison de racines et d’une recherche du mot par restrictions successives. Aucun gain de temps sur ces opérations n’a été mesuré. [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Comparaison, recherche du témoin et coût de la projection]]

**Verdict.** M1 et M2 donnent un contrôle algébrique exact de l’égalité des supports et de la réparation dans CYC-0013 lorsque leurs diagrammes sont disponibles. M3 élargit le modèle aux inverses sur les rationnels, sans étape supplémentaire identifiée dans ce cycle.

**Portée des vérifications.** Lecture ciblée des trois PDF figés et de leurs textes paginés, avec contrôle visuel de M1 p. 1, M2 p. 2 et 10, M3 p. 1. La contre-lecture a porté sur le partage des chemins, les niveaux sautés, l’unicité des mots et le domaine des inverses. Le calcul sur quatre ports utilise des fractions exactes. L’index officiel de cette révision répertorie M3 et la déclaration Lean `OAI.RationalHitting.main`. Aucune compilation locale, reproduction complète des générateurs ni revue indépendante des démonstrations n’a été effectuée pour cette fiche. [Index officiel de formalisation](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies des trois manuscrits et les passages où chacun emploie ces travaux. [M1, p. 14](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-Matrix-Hitting-Points-in-Every-Positive-Characteristic-October-4-2026/uniform-matrix-hitting-points-positive-characteristic.pdf#page=14) · [M2, p. 12–13](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026/One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas-September-24-2026.pdf#page=12) · [M3, p. 23–25](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Polynomial-Hitting-Lists-for-Noncommutative-Rational-Formulas-September-24-2026/Polynomial-Hitting-Lists-for-Noncommutative-Rational-Formulas-September-24-2026.pdf#page=23)

Les 19 travaux et leurs passages d’emploi figurent dans la [liste complète](../../../laboratoire/02_LITERATURE/identites-matricielles-non-commutatives-travaux-anterieurs.md). Les étapes décisives sont reprises ici.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Bostan et Dumas, *Wronskians and linear independence* | 2010 | M1, réf. 2, p. 8 · Échelonne les séries par ordre initial. La preuve remplace les dérivées par des décalages multiplicatifs. <br> M2, réf. 4, p. 8 · Une base de séries à ordres distincts donne le premier terme non nul du déterminant de leurs dérivées. <br> M3, réf. 6, p. 5 · Calcul du terme dominant du wronskien pour contrôler les ordres d’annulation en plusieurs points. | à verser |
| Deneufchâtel et al., *Independence of hyperlogarithms over function fields via algebraic combinatorics* | 2011 | M1, réf. 4, p. 5 · Adapte l’argument de relation minimale pour établir l’indépendance des séries de mots. <br> M2, réf. 6, p. 4 · Critère d’indépendance linéaire des hyperlogarithmes, spécialisé aux lettres choisies. | à verser |
| Moura, *Bounds for the vanishing order for solutions of a linear differential system* | 2003 | M1, réf. 7, p. 8 · Adapte la comparaison de lignes dérivées et de mineurs afin de borner l’ordre d’annulation. <br> M2, réf. 11, p. 8–9 · Borne l’ordre d’annulation d’une composante d’un système différentiel rationnel. | à verser |
| OpenAI, *One Rational Matrix Hitting Point for Noncommutative Formulas* | 2026 | M1, réf. 9, p. 6, 8 · Reprend de M2 la représentation des coefficients par des chemins et la forme de l’estimation de multiplicité. | [[3 - Veille OpenAI Math/openai-math-116\|Fiche du carnet]] |
| Nisan, *Lower bounds for non-commutative computation (extended abstract)* | 1991 | M2, réf. 13, p. 6 · Représente une formule à produits ordonnés par un graphe acyclique. | à verser |
| Fortin et Reutenauer, *Commutative/noncommutative rank of linear matrices and subspaces of matrices of low rank* | 2004 | M3, réf. 12, p. 8, 21 · Obstruction par sous-espace commun et invariance du rang par changement de générateurs de l’espace des coefficients. | à verser |
| Hrubeš et Wigderson, *Non-commutative arithmetic circuits with division* | 2015 | M3, réf. 17, p. 13–15 · Linéarise les inverses et conserve les conditions de domaine des sous-expressions. | à verser |
| Ivanyos et al., *Constructive non-commutative rank computation is in deterministic polynomial time* | 2018 | M3, réf. 19, p. 9, 22 · Régularité et réalisation du rang non commutatif comme rang normalisé maximal des agrandissements matriciels. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Tester une preuve avec accès à une boîte noire|Tester une preuve avec accès à une boîte noire]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-116/README.md`](../../../fiches/openai-math-116/README.md)
