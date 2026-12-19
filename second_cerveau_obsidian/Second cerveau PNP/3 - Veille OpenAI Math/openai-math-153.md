---
aliases:
  - "Famille 153 · Où se concentrent les sommes de signes aléatoires"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-153/README.md"
---

# Famille 153 · Où se concentrent les sommes de signes aléatoires

Statut — Prépublication lue. Appui méthodologique au comptage des prolongements de CYC-0037.
Relevé — 2026-11-28
Mots-clés — convolution de Bernoulli, nombres de Salem, singularité, automate pondéré, lampes en cercle
Concepts — comptage, transfert, asymptotique, compression
Repasse — 2026-12-02, GPT (repasse complète, lot 30)

## Questions et réponses

**Comment reconnaître les paramètres pour lesquels une somme infinie de signes aléatoires se concentre sur un ensemble de longueur nulle ?** On compte, à chaque longueur, les débuts de sommes qui s’accumulent près de certaines racines de polynômes. Le manuscrit donne une condition nécessaire et suffisante sur ces comptages et précise l’ordre dans lequel les seuils doivent être atteints.

**Quel rôle joue l’automate pondéré dans le contrôle d’une convolution de Bernoulli ?** Dans le calcul de degré 31, ses sept états suivent les annulations possibles pour les blocs de chiffres. Les poids des parcours sont cumulés sur les trois états terminaux admissibles.

**Pourquoi le comptage par transfert du cercle dépend-il du câblage des clauses disjointes ?** Le long d’un ordre de lecture, l’état doit conserver quelles clauses attendent encore une décision. Étendre le calcul exige de borner cette information de frontière et de respecter la fermeture du cercle.

## En mots simples

On ajoute des nombres de plus en plus petits en choisissant leur signe à pile ou face. Plusieurs débuts de somme peuvent aboutir presque au même endroit. On compte ces rapprochements à des échelles de plus en plus fines pour savoir si toute la probabilité tient sur un ensemble de longueur nulle. Chaque comptage est fini, mais un seul niveau ne suffit pas pour conclure.

## Ce qui a débloqué

- **Familles** — algébrisation, combinatoire
- **Sphère de départ** — probabilités
- **Transformation** — On remplace la question de mesure par une suite de comptages de vecteurs de coefficients autour de racines algébriques.
- **Sphère d’accueil** — théorie des nombres
- **Outil** — Prolonger des différences de préfixes proches en polynômes irréductibles. — ancrage : « Réciproquement, des préfixes proches commençant par des bits opposés donnent des différences que l’on complète en polynômes irréductibles. »
- **Hypothèse qui rend l’outil applicable** — Entre un demi et un, le test arithmétique retient des polynômes dont les coefficients sont restreints et dont la réduction modulo deux est irréductible. — ancrage : « Pour $1/2<\lambda<1$, le critère utilise des racines $r\in(1/2,1)$ dont le polynôme minimal, de degré $dn$, a des coefficients dans $\{-1,0,1\}$ et est irréductible modulo 2. »
- **Forme d’obstacle levé** — Détecter la concentration de la loi entière à partir d’amas de débuts de sommes. — ancrage : « Dans la preuve, les amas de préfixes forcent la concentration de la mesure. »
- **Ce que l’outil ne donne pas** — Le critère comporte des conditions sur une infinité de longueurs.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Le résultat de la famille

On tire à pile ou face le signe de chacun des nombres $1,\lambda,\lambda^2,\ldots$, puis on les additionne, avec $0<\lambda<1$. La somme possède une loi $\nu_\lambda$. Peut-elle placer toute sa probabilité sur un ensemble de longueur totale nulle ? On dit alors que la loi est *singulière*. L’unique manuscrit de cette famille, signé OpenAI le 3 octobre 2026, caractérise tous les paramètres singuliers et donne deux constructions au-delà des inverses de nombres de Pisot. [M1, p. 1–3, introduction et théorème 2.1] [Prépublication originale](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Arithmetic-classification-and-non-Pisot-singularity-for-Bernoulli-convolutions-October-3-2026/paper.pdf)

Pour $\lambda<1/2$, la loi est singulière. À $\lambda=1/2$, elle est uniforme sur $[-2,2]$. Pour $1/2<\lambda<1$, le critère utilise des racines $r\in(1/2,1)$ dont le polynôme minimal, de degré $dn$, a des coefficients dans $\{-1,0,1\}$ et est irréductible modulo 2. On choisit son signe pour que le coefficient constant soit $-1$. Autour de $r$, on réunit les vecteurs des $n$ premiers coefficients de toutes les racines admissibles à distance au plus $4^{-n}$, en comptant chaque vecteur une fois. Un mot binaire détermine les signes autorisés coordonnée par coordonnée, zéro étant compatible avec les deux signes. Le centre $r$ convient au niveau $j$ si au moins $2^n/d$ mots admettent chacun au moins $j(2r)^n$ vecteurs. [M1, p. 3–4, (2.1)–(2.3) et lemme 2.2]

La loi est singulière exactement quand il existe un entier $d\ge2$ tel que, pour chaque entier $j\ge1$ et pour tout $n$ assez grand selon $j$, un centre convenable vérifie $r-4^{-n}\le\lambda<r$. Demander une infinité de longueurs $n$ pour chaque $j$ donne le même ensemble de paramètres. Chaque niveau se calcule par énumération finie. La classification porte sur une entrée réelle et laisse ouverte la question de savoir quand arrêter ces tests pour un paramètre arbitraire. Dans la preuve, les amas de préfixes forcent la concentration de la mesure. Réciproquement, des préfixes proches commençant par des bits opposés donnent des différences que l’on complète en polynômes irréductibles. [M1, p. 3, théorème 2.1, p. 5–6 et 9–10, propositions 3.2 et 3.5]

Le premier exemple vaut pour **tout** nombre de Salem $\beta$ de degré quatre dans $(1,2)$. La loi $\nu_{1/\beta}$ est singulière. Ses deux conjugués sur le cercle unité forment une paire, que la preuve contrôle pour construire des moyennes de Fourier distinguant les deux mesures. Le second exemple vise **une racine précise** du polynôme $p(t)=t^{31}-2t^{30}+\sum_{j=0}^{9}(t^{3j+1}-t^{3j})$. Son unique racine réelle vérifie $1{,}8392<\beta<1{,}8393$. Elle est non-Pisot et $\nu_{1/\beta}$ est singulière. Ici, le comptage de préfixes typiques donne des unions d’intervalles de longueur tendant vers zéro et de probabilité tendant vers un. [M1, p. 12, théorème 5.1, p. 17–18, (6.1) et théorème 6.1, p. 25, (6.28)–(6.29)]

## Une étape commune avec le cercle de lampes

**Dans le manuscrit.** La preuve de degré 31 lit des blocs de 21 chiffres dans $\{-1,0,1\}$, du plus fort exposant au plus faible. Un automate à sept états garde la trace des annulations possibles. Il part de $0$ et accepte les arrivées en $0,C_+,C_-$. Les motifs interdits ont une intégrale nulle dans la preuve. Pour borner le poids total des autres, le lemme 6.6 donne un poids $x$ à chaque chiffre non nul, avec $x=0{,}199$. En propageant les poids sur les flèches de la figure, puis en retranchant le mot tout nul, j’obtiens environ $0{,}07668646$. Le majorant (6.18) vaut environ $0{,}07784820$, bien en dessous de $0{,}081$. Les deux comparaisons ont été faites en arithmétique rationnelle avant arrondi. [M1, p. 20–23, figure 1, lemme 6.6 et preuve de la proposition 6.7]

**Au laboratoire.** Dans CYC-0037, on compte les mots d’un cercle étiqueté dont aucune fenêtre de trois lampes n’est constante. Sur le témoin à six lampes, la clause supplémentaire exige qu’au moins une des lampes 1, 3 et 5 soit allumée. Pour un réglage fixé de ces trois ports, les deux derniers bits suffisent à décider si le bit suivant fermerait un triplet interdit. On additionne donc les nombres de préfixes arrivés au même couple. À la fermeture, on ne garde que les chemins revenus au couple initial. Chaque mot complet détermine un unique couple initial par ses deux derniers bits. [Démonstration de CYC-0037, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

**Transfert et test.** L’opération commune consiste à additionner, dans chaque état, les poids des chemins qui y arrivent et ont les mêmes continuations admissibles. Sur le cercle, chaque prolongement permis reçoit le poids 1. Les quatre couples de bits remplacent les sept états arithmétiques et le retour à l’origine impose les deux fenêtres qui traversent la fermeture. J’ai comparé ce calcul aux 64 mots de six bits. Les six réglages de ports contenant à la fois 0 et 1 admettent trois prolongements chacun. Le réglage $111$ en admet un. Le réglage $000$, qui admettrait lui aussi un prolongement, viole la clause. Les deux calculs donnent donc $6\times3+1=19$ mots complets. Le contrôle explique pourquoi compter une seule voix par réglage de ports donnerait à tort 7. [Témoin et portée du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

**Verdict.** L’automate de M1 éclaire le comptage pondéré déjà établi dans CYC-0037. Le passage à un câblage disjoint quelconque demanderait de déterminer quelles clauses restent à satisfaire après chaque préfixe et de borner le nombre d’états nécessaires. La prépublication laisse cette étape et P contre NP ouverts.

## Portée de la vérification

Lecture ciblée du texte paginé et contrôle sur les images du PDF à 200 ppp des pages 3, 12, 17, 18, 21 et 25. La contre-lecture a porté sur l’ordre des quantificateurs, le côté ouvert de l’intervalle, les trois états d’arrivée et la fermeture du cercle. Les deux petits calculs ci-dessus ont été rejoués. Le certificat rationnel complet de l’annexe A reste hors de ce rejeu. L’index officiel fourni ne contient aucune entrée au titre de M1. Aucun contrôle Lean ni audit par un second lecteur n’a été effectué.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Arithmetic-classification-and-non-Pisot-singularity-for-Bernoulli-convolutions-October-3-2026/paper.pdf) et les passages du manuscrit qui reprennent ces travaux. Les numéros de référence sont ceux de chaque texte.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Paul Erdős, *On a family of symmetric Bernoulli convolutions* | 1939 | M1, réf. 3. La proposition 4.2 retrouve le cas du réciproque d’un nombre de Pisot. L’argument de trace est repris pour les multiplicateurs de la section 5. | à verser |
| Adriano Mario Garsia, *Arithmetic properties of Bernoulli convolutions* | 1962 | M1, réf. 4. La proposition 4.1 confronte le critère à la classe de norme deux et retrouve sa continuité absolue. | à verser |
| Ofir Gorodetsky et Valeriya Kovaleva, *Equidistribution of high traces of random matrices over finite fields and cancellation in character sums of high conductor* | 2024 | M1, réf. 6. Le théorème 3.2 et le lemme 3.3 fournissent l’estimation des sommes de caractères dont le lemme 3.4 déduit l’existence de polynômes irréductibles à coefficients initiaux imposés. | à verser |
| Børge Jessen et Aurel Wintner, *Distribution functions and the Riemann zeta function* | 1935 | M1, réf. 8. Le théorème 11 donne l’alternative de type pur, employée pour passer de l’absence de singularité à la continuité absolue. | à verser |
| Douglas Lind et Klaus Schmidt, *Homoclinic points of algebraic Zᵈ-actions* | 1999 | M1, réf. 10. Le lemme 4.5 et l’exemple 4.7 donnent le précédent d’une inversion par une suite bilatère à décroissance exponentielle. M1 en tire les caractères utilisés au degré 31. | à verser |
| Jacques Peyrière, *Étude de quelques propriétés des produits de Riesz* | 1975 | M1, réf. 13. Le théorème 1.2 du § 1.1 est le précédent de la séparation de deux mesures par des moyennes de phases. Les estimations pour les signes sont refaites au § 5. | à verser |
| Raphaël Salem, *Sets of uniqueness and sets of multiplicity* | 1943 | M1, réf. 14. La décroissance de la transformée pour un réciproque non Pisot explique au § 1 pourquoi la preuve au degré quatre doit séparer les mesures autrement. | à verser |
| Raphaël Salem, *Algebraic Numbers and Fourier Analysis* | 1963 | M1, réf. 15. Le théorème III du chapitre III, § 3, fournit la construction arithmétique de petits conjugués adaptée aux multiplicateurs du § 5. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-153/README.md`](../../../fiches/openai-math-153/README.md)
