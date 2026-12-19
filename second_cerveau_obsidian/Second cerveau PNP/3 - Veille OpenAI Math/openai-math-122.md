---
aliases:
  - "Famille 122 · Retrouver un mot à partir de copies incomplètes"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-122/README.md"
---

# Famille 122 · Retrouver un mot à partir de copies incomplètes

Statut — Trois prépublications, appui local à CYC-0013 sur la localisation d’une omission et le coût des requêtes.  
Relevé — 2026-11-28  
Mots-clés — reconstruction de traces, canal de suppression, moments, préfixe, mot manquant, requêtes d’appartenance  
Concepts — recherche, uniforme, borne, oracles, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 27)

## Questions et réponses

**Comment retrouver une suite de bits quand chaque copie a perdu des positions différentes et ne porte plus leurs numéros ?** À partir des copies, on teste quel bit peut prolonger le début déjà reconstitué. Pour un taux de conservation rationnel connu et fixé, le décodeur emploie un temps et un nombre de copies quasipolynomiaux. À taux de suppression fixe entre zéro et un, certaines paires de mots demandent plus que tout nombre polynomial de copies, même si le calcul est illimité.

**Quelle est la différence entre une trace du canal de suppression et une requête d’appartenance au support ?** Une trace conserve, dans leur ordre, les symboles retenus indépendamment avec une probabilité connue. Une requête d’appartenance teste un mot désigné. La garantie de reconstruction par traces dépend du premier mode d’accès.

**Comment retrouver les bits d’un mot omis avec les marges unaires déjà calculées ?** Si R s’obtient en retirant z de T, la différence des nombres de mots dont le bit i vaut un est exactement zᵢ. Cette lecture suppose que l’omission est unique.

## En mots simples

Chaque copie conserve l’ordre des lettres, mais une lettre observée peut venir de plusieurs positions. On cherche des mesures dont les valeurs moyennes changent dès le premier désaccord entre deux suites. Ces mesures permettent de prolonger un début connu sans essayer toutes les fins. Des suites presque impossibles à distinguer imposent pourtant un grand nombre de copies.

## Ce qui a débloqué

- **Familles** — probabilités, décomposition
- **Sphère de départ** — information
- **Transformation** — Comparer les statistiques des traces en fonction du premier désaccord, puis tester séparément chaque prolongement du préfixe. Des paires difficiles à plusieurs échelles donnent la borne opposée.
- **Sphère d’accueil** — probabilités
- **Outil** — Une statistique bornée sépare les moyennes des traces de deux candidats dès leur premier désaccord. — ancrage : « À partir du premier désaccord entre deux candidats, la preuve construit une statistique de trace bornée qui sépare leurs espérances. »
- **Hypothèse qui rend l’outil applicable** — Chaque position du mot est conservée indépendamment avec une probabilité connue, identique pour toutes les positions. — ancrage : « À chaque copie, chaque position est conservée indépendamment avec la probabilité connue \(p\). »
- **Forme d’obstacle levé** — Il fallait retrouver le mot sans passer en revue toutes ses complétions. — ancrage : « Ces mesures permettent de prolonger un début connu sans essayer toutes les fins. »
- **Ce que l’outil ne donne pas** — Les nombres de copies suffisants et nécessaires n’ont pas le même ordre dans les bornes démontrées à taux de suppression fixe.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Ce que démontrent les trois manuscrits

Un mot de longueur connue \(n\) est recopié à plusieurs reprises. À chaque copie, chaque position est conservée indépendamment avec la probabilité connue \(p\). Les lettres survivantes restent dans l’ordre et perdent leurs numéros de position. Par exemple, la trace `01` d’un mot `001` ne dit pas lequel des deux zéros a survécu. La garantie de reconstruction porte sur **chaque mot source**, y compris le plus difficile. À taux de suppression fixe strictement compris entre zéro et un, M2 donne un nombre suffisant de copies, M1 construit un décodeur uniforme pour un taux de rétention rationnel, et M3 montre qu’aucun nombre polynomial de copies ne suffit au pire cas. Les exposants supérieur et inférieur laissent une marge.

**M2 · Combien de traces suffisent.** Pour tout entier \(n\ge2\), tout réel \(0<p\le1\) et chaque mot binaire, la probabilité de récupération atteint au moins \(2/3\) avec au plus \(\exp(O(p^{-1}(\log n)^3(1+\log\log(2n))^6))\) traces. Les constantes sont absolues et les logarithmes naturels. Pour \(q=1-p>0\), posons \(X=1+\log n/(1+\log(1/q))\) et \(B=p^{-1}(\log n)X^2(1+\log X)^6\). La borne plus fine vaut \(\exp(O(B))\). À partir du premier désaccord entre deux candidats, la preuve construit une statistique de trace bornée qui sépare leurs espérances. Elle regroupe les positions sélectionnées selon leur dernière position et contrôle les fréquences des facteurs introduits à chaque échelle. Le vrai candidat l’emporte sur tous ses rivaux avec forte probabilité, même en réutilisant les mêmes traces. Leur nombre peut être exponentiel. La garantie d’échantillonnage s’étend à tout alphabet dont les symboles survivants sont observés exactement. [M2, p. PDF 2, théorème 1, et p. 14–15, comparaison et extension](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-latest-anchor-induction-with-spectrally-compact-masks-for-worst-case-trace-reconstruction-October-5-2026/paper.pdf)

**M1 · Comment retrouver le mot.** Pour tout \(n\ge2\), tout rationnel connu \(p=a/b\in(0,1]\) en écriture irréductible et tout mot binaire, une même machine tire au plus \(M=\lceil\exp(CB)\rceil\) traces et rend le mot avec probabilité au moins \(2/3\). On pose \(X=1\) si \(p=1\). Le coût est au plus \((n+L+M)^c\) opérations sur bits pour des constantes absolues \(C,c\ge1\), où \(L\) compte les bits de \(a,b\). Cette borne de temps vaut même pour tout flux de traces bien formé et tout tirage interne. Pour \(p\) fixe, temps et échantillonnage sont quasipolynomiaux en \(n\). Pour \(q\le n^{-\varepsilon}\) avec \(\varepsilon>0\) fixé, les traces sont en nombre polynomial en \(n\) et le temps polynomial en \(n+L\). Le décodeur essaie le bit suivant du préfixe. Pour \(0<p<1\), toute complétion par des moments de positivité et d’ordre suffisants qui fixe le premier bit erroné contredit au moins une statistique de rang de plus de \(\exp(-C_{\rm sep}B)\). Cela exclut même des moments sans distribution réalisatrice. Sur l’événement de bonne estimation, un préfixe correct admet au contraire une complétion avec une marge strictement positive, exploitable en arithmétique rationnelle. [M1, p. PDF 1–2, théorème 1.1, p. 5, théorème 2.2, et p. 23, lemme 5.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-quasipolynomial-time-trace-reconstruction-October-5-2026/uniform-trace-reconstruction.pdf)

**M3 · Quand trop peu de traces rendent deux mots indiscernables.** Fixons une probabilité de succès \(s\in(0,1]\) et \(0<c<1/(4\log 2)\). Pour toute suite où \(n\to\infty\), \(q\in(0,1)\) et \(q^3\log n\to\infty\), le nombre minimal de traces complètes indépendantes permettant de retrouver chaque mot avec probabilité au moins \(s\) vérifie, à partir d’un certain rang,

\[
T_{q,s}(n)\ \ge\ n^{c\log(q^3\log n)}.
\]

Le calcul du décodeur peut être illimité. À \(q\) fixe, la borne devient \(n^{\Omega(\log\log n)}\). La preuve construit des paires dont les différences de position sont masquées à plusieurs échelles. Avec une seule trace, la plus petite distance en variation totale entre les lois de deux mots distincts est \(o(n^{-A})\) pour tout \(A>0\) fixé. Plusieurs blocs difficiles indépendants étendent ensuite l’obstruction à chaque succès positif fixé. Dans le régime de faibles suppressions \(q\le n^{-\varepsilon}\), le produit \(q^3\log n\) tend vers zéro, ce qui explique la compatibilité avec M1 et M2. [M3, p. PDF 1–3, théorèmes 1.1–1.2 et mécanisme, et p. 39–41, comparaison à deux hypothèses et amplification](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/quantitative-lower-bounds-for-trace-reconstruction-September-24-2026/paper.pdf)

## Ce que possèdent déjà les agents

Dans CYC-0013, l’entrée est un bloc de clauses et une liste ordonnée de \(k\ge4\) ports. Après projection des variables privées, le support \(R\) contient chaque mot visible ayant un prolongement, compté une fois. Le modèle candidat \(T\) autorise tous les mots sur une tranche de la garde et la moitié sur l’autre, donc \(N=3\cdot2^{k-2}\) mots. Les agents mesurent le cardinal et les marges de chaque coordonnée, trouvent un mot de désaccord entre diagrammes puis vérifient l’égalité après réparation. Leur borne par observation individuelle est déterministe et exacte. Même si \(T\) est fourni, certifier qu’il est intact exige d’en interroger les \(N\) mots si l’on dispose uniquement d’un test d’appartenance à \(R\). [Énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0013/spec.md) · [Démonstration et modèle d’observation](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md) · [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Campagne sur 42 blocs]]

## Deux conséquences locales de la comparaison des observations

**Retrouver le mot dans les comptes déjà disponibles.** M1 part d’une différence de moments sur des bits pour reconnaître un mauvais préfixe. Ici la différence est plus simple à lire. Si \(R=T\setminus\{z\}\), la différence des deux mesures de comptage est la masse unité en \(z\). En posant \(C_i(S)=|\{x\in S:x_i=1\}|\), chaque bit vaut donc \(z_i=C_i(T)-C_i(R)\). Ces comptes se déduisent de la marge signée et du cardinal par \(C_i=(|S|+d_i)/2\). Pour le modèle où le quatrième bit à zéro impose la parité paire, retirer `1011` fait passer les comptes de \((6,6,6,8)\) à \((5,6,5,7)\). Leur différence restitue le mot directement. Une entrée hors promesse peut imiter ces marges et ce cardinal. Dans le même modèle, retirer `0000` et `1111` puis ajouter `0100` donne exactement les mêmes comptes, alors que `1011` est toujours présent. Le contrôle d’égalité après réparation reste donc nécessaire. Cette déduction utilise les moments exacts du support projeté. La tolérance statistique de M1 ne se transpose pas aux clauses.

**Décider avec un oracle d’appartenance et une erreur permise.** On peut aussi reprendre la comparaison de deux lois d’observation de M3 [p. PDF 39, §8.1]. Supposons \(T\) connu et promettons que \(R=T\) ou \(R=T\setminus\{z\}\). Pour la seule décision « intact ou amputé », avec succès au moins \(2/3\) sur chaque entrée, le budget optimal de requêtes aléatoires adaptatives est \(\lceil N/2\rceil\). En effet, soit \(\alpha\ge2/3\) la probabilité de déclarer le modèle intact lorsqu’il l’est. Fixons les tirages internes d’une exécution qui le déclare intact. Après au plus \(m\) requêtes, au moins \(N-m\) omissions possibles donneraient exactement les mêmes réponses et donc la même déclaration erronée. En moyennant sur un trou uniforme et sur ces exécutions, l’erreur moyenne sur les entrées amputées est au moins \(\alpha(1-m/N)\). La garantie par entrée impose \(\alpha(1-m/N)\le1/3\), donc \(m\ge N/2\). Réciproquement, interroger \(\lceil N/2\rceil\) mots distincts uniformément, annoncer l’amputation dès qu’un trou est trouvé et, sinon, déclarer « intact » avec probabilité \(2/3\) atteint la garantie. Ce seuil porte sur la décision binaire. Produire le mot absent est une exigence supplémentaire.

**Verdict.** La famille apporte à CYC-0013 une lecture directe du témoin par les marges sous promesse et un seuil exact pour la décision randomisée par requêtes individuelles. Ces deux déductions concernent des étapes du cycle. Les prépublications ne fournissent ni les comptes projetés à partir des clauses ni une borne polynomiale pour les construire. Le niveau du cycle et la question P/NP restent inchangés.

**Contrôles réalisés.** Lecture des textes paginés des trois originaux (29, 15 et 42 pages) aux passages indiqués, avec vérification visuelle de M1 p. 1 et 5, M2 p. 2 et M3 p. 1. Les pages citées sont celles du PDF, la couverture de M2 décalant sa numérotation imprimée. Relecture adverse des quantificateurs, des deux régimes de \(q\) et du cas hors promesse. Une énumération locale a vérifié la formule du mot sur les 192 couples modèle–omission à quatre ports et retrouvé l’exemple trompant les marges. Pour \(N=12\), chacune des 12 omissions appartient à 462 des 924 ensembles de six requêtes, ce qui donne exactement \(2/3\) de succès sur chaque omission pour le test décrit. Aucun des trois titres ne figure dans l’index Lean fourni pour la révision `3344da59991ed94f9ba711217b29c1d760badfa6`. Aucune compilation Lean ni reproduction intégrale des preuves analytiques n’a été effectuée ici. La contre-lecture et les calculs sont ceux du rédacteur, sans audit indépendant de la fiche.

## Travaux antérieurs employés

Liste établie d’après les notices bibliographiques et leurs renvois dans le texte de [M1, bibliographie p. PDF 28–29](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-quasipolynomial-time-trace-reconstruction-October-5-2026/uniform-trace-reconstruction.pdf#page=28) et [M2, bibliographie p. PDF 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-latest-anchor-induction-with-spectrally-compact-masks-for-worst-case-trace-reconstruction-October-5-2026/paper.pdf#page=15) et [M3, bibliographie p. PDF 41–42](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/quantitative-lower-bounds-for-trace-reconstruction-September-24-2026/paper.pdf#page=41).

La [liste complète des 21 travaux](../../../laboratoire/02_LITERATURE/reconstruction-de-traces-travaux-anterieurs.md) détaille aussi les autres étapes de la preuve.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Arnav Burudgunte, Paul Valiant et Hongao Wang, *[Quasipolynomial trace reconstruction](https://arxiv.org/abs/2607.04073v1)* | 2026 | Les statistiques non locales et la propagation à plusieurs échelles servent de point de départ au traitement des préfixes et aux comparaisons de phases (M1, §3 et M2, introduction). | à verser |
| N. J. Fine et H. S. Wilf, *[Uniqueness theorems for periodic functions](https://doi.org/10.1090/S0002-9939-1965-0174934-9)* | 1965 | L’accord de mots périodiques force une période commune et permet de choisir une extension sans petite période (M2, p. PDF 5). | à verser |
| Jean B. Lasserre, *[Global optimization with polynomials and the problem of moments](https://doi.org/10.1137/S1052623400366802)* | 2001 | La positivité des matrices de moments définit la relaxation des complétions possibles d’un préfixe (M1, §2.2). | à verser |
| Xi Chen, Anindya De, Chin Ho Lee, Rocco A. Servedio et Sandip Sinha, *[Polynomial-time trace reconstruction in the smoothed complexity model](https://arxiv.org/abs/2008.12386)* | 2021 | L’identité génératrice multivariée transporte les moments des positions sources vers les rangs observés (M1, §4, p. 19). | à verser |
| Z. Chase, *[New lower bounds for trace reconstruction](https://arxiv.org/abs/1905.03031v2)* | 2021 | La paire de défauts décalés sert de germe à la construction difficile. Sa séparation en régions typiques et atypiques est reprise (M3, §§3.2 et 4). | à verser |
| J.-P. Allouche et J. Shallit, *[The ubiquitous Prouhet–Thue–Morse sequence](https://cs.uwaterloo.ca/~shallit/Papers/ubiq15.pdf)* | 1999 | Le zéro d’ordre élevé du polynôme de signes transforme une convolution en différence finie (M3, §4). | à verser |
| A. McGregor, E. Price et S. Vorotnikova, *[Trace reconstruction revisited](https://www.cs.utexas.edu/~ecprice/papers/traces.pdf)* | 2014 | La partie commune, la monotonie par remplissage et l’amplification par blocs interviennent dans M3 (§§3 et 8). | à verser |

## Liaisons

- précise : [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Retrouver la garde d’une parité et le mot qui manque]] (borne le nombre de requêtes aléatoires pour décider l’omission du modèle de)

## Liens Obsidian

- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Tester une preuve avec accès à une boîte noire|Tester une preuve avec accès à une boîte noire]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-122/README.md`](../../../fiches/openai-math-122/README.md)
