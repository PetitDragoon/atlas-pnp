---
aliases:
  - "Famille 270 · Les états liés du modèle matriciel BFSS, au seuil et au-dessus"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-270/README.md"
---

# Famille 270 · Les états liés du modèle matriciel BFSS, au seuil et au-dessus

Statut — Lecture de deux manuscrits. Appui méthodologique local à une annulation de CYC-0043.  
Relevé — 2026-11-28  
Mots-clés — modèle BFSS, état lié, seuil spectral, symétrie, orthogonalité, appariement, solde signé  
Concepts — modele, restriction, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 41)

## Questions et réponses

**Comment prouver qu’un état d’énergie positive peut rester lié alors que certaines configurations peuvent s’éloigner indéfiniment ?** À taille deux, on choisit un secteur de rotation dont la symétrie exclut les premiers niveaux transverses le long d’une direction de fuite. Dans ce secteur, le premier niveau permis coûte assez d’énergie pour confiner les états.

**La présence d’un unique état de BFSS au seuil exclut-elle des états liés positifs ?** Non. Le noyau relatif SU(N) a dimension un pour N fini au moins égal à deux, tandis que le Hamiltonien relatif SU(2) possède aussi une infinité de valeurs propres positives.

**Pourquoi le solde signé de CYC-0043 vaut-il zéro sous une translation de poids impair qui conserve les degrés ?** La translation préserve le vecteur des degrés et renverse les signes de parité. Comme elle conserve le produit scalaire, le solde est égal à son opposé.

## En mots simples

Certaines configurations peuvent s’éloigner sans coût croissant en énergie. Cela laisse ouverte la possibilité que des états de même énergie restent concentrés dans une région finie. Pour les matrices de taille deux, on examine des états choisis selon la façon dont ils se transforment par rotation. Leur symétrie leur interdit les modes les moins coûteux d’une voie de fuite. Dans le secteur retenu, cette exclusion suffit à produire une infinité d’états liés d’énergie positive.

## Ce qui a débloqué

- **Familles** — spectral, décomposition
- **Sphère de départ** — physique mathématique
- **Transformation** — Décomposer les états selon les rotations et comparer les symétries permises dans chaque niveau transverse.
- **Sphère d’accueil** — algèbre
- **Outil** — Test de compatibilité des types de symétrie dans la restriction aux rotations qui fixent la fuite. — ancrage : « Pour qu’un état du secteur de rotation $\lambda$ ait une composante au niveau transverse $n$, il faut un type de symétrie commun. »
- **Hypothèse qui rend l’outil applicable** — Le poids du secteur doit exclure les types de tous les niveaux transverses jusqu’au seuil choisi. — ancrage : « Si $\lambda_2>m+M$, les projections aux niveaux $0$ à $m$ sont donc nulles. »
- **Forme d’obstacle levé** — Conserver le confinement dans un secteur assez grand pour contenir une infinité d’états. — ancrage : « Un seul de ces secteurs, de dimension infinie, suffit au théorème »
- **Ce que l’outil ne donne pas** — Les estimations d’unicité au seuil sont établies séparément à chaque taille finie.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Quels états restent liés ?

Les neuf matrices du modèle décrivent une configuration quantique. Certaines configurations peuvent s’éloigner indéfiniment sans que le potentiel augmente. Il faut donc distinguer une énergie accessible à des états qui s’échappent et une énergie possédant une fonction d’onde de carré intégrable sur tout l’espace. Les deux manuscrits cherchent ces dernières après retrait du mouvement libre du centre de masse. Le premier compte les états à énergie nulle. Le second en trouve à énergie strictement positive pour les matrices de taille deux.

**M1 — Un état au seuil pour toute taille finie.** Pour tout entier $N\ge 2$, l’hamiltonien relatif non déformé $H_N$ a un noyau de dimension exactement un. On travaille sur les états invariants de jauge, avec $9(N^2-1)$ coordonnées bosoniques réelles. L’opérateur provient de la fermeture de la forme définie par les seize supercharges. L’état est invariant sous les rotations de $\mathrm{Spin}(9)$ et pair pour la graduation fermionique choisie. Zéro est aussi le seuil du spectre continu. Les constantes de la preuve peuvent dépendre de $N$ [M1, p. 2, théorème 1.1, et p. 3]. [Manuscrit M1, PDF à la révision étudiée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-unique-threshold-bound-state-of-the-SU-N-BFSS-model-September-24-2026/paper.pdf)

Pour comprendre l’unicité, appeler $p(N)$ le nombre de partitions non ordonnées de $N$. Dans le problème déformé avec masse, la preuve obtient $p(N)$ directions indépendantes pour un couplage assez grand, dans l’espace invariant employé pour l’indice. À la limite, les partitions en plusieurs blocs fournissent $p(N)-1$ droites. La conservation des produits scalaires impose une direction supplémentaire dans le noyau recherché. Réciproquement, toute liste orthonormale de $s$ vecteurs de ce noyau se relève avec ces $p(N)-1$ droites. Leur projection reste indépendante et impose $p(N)-1+s\le p(N)$. La soustraction est légitime parce que les estimations empêchent une perte de norme aux échelles intermédiaires et à l’infini [M1, p. 5–6, p. 39, corollaire 6.6, et p. 45–46, §7.4].

**M2 — Une infinité d’énergies positives à taille deux.** Pour le modèle relatif $\mathrm{SU}(2)$ à 27 coordonnées bosoniques, il existe une suite orthonormale de vecteurs du domaine de $H$ vérifiant $H\Psi_j=E_j\Psi_j$, avec $E_j>0$ et $E_j\to+\infty$. Cette conclusion réfute, pour cet opérateur à $N=2$, l’exclusion d’autres états normalisables énoncée dans l’article BFSS initial [M2, p. 1–2, théorème 1.1]. [Manuscrit M2, PDF à la révision étudiée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positive-eigenvalues-of-the-relative-SU-2-BFSS-Hamiltonian-October-5-2026/positive-eigenvalues-relative-su2-bfss.pdf)

Le mécanisme fait intervenir les rotations qui fixent une direction de fuite. Pour qu’un état du secteur de rotation $\lambda$ ait une composante au niveau transverse $n$, il faut un type de symétrie commun. Sa première coordonnée $\nu_1$ doit vérifier $\lambda_2\le\nu_1\le n+M$, où $M$ borne la contribution des fermions. Si $\lambda_2>m+M$, les projections aux niveaux $0$ à $m$ sont donc nulles. Le premier niveau restant a une énergie au moins égale à $(m+9)|u|$, où $u$ est le vecteur fixé sur la tranche. En choisissant $m$ assez grand, la preuve obtient le confinement **dans le secteur sélectionné**. Un seul de ces secteurs, de dimension infinie, suffit au théorème [M2, p. 5–7, lemmes 3.1 à 3.3 et proposition 3.4, p. 8–9, lemme 4.2].

## Quelle étape du laboratoire retrouve-t-on ?

**Fait du laboratoire.** Au repère de 49 entrées et 49 portes, CYC-0043 classe des corrections $b$ qui sont des mots de huit bits. Le degré $j(b)$ compte les basculements qui font passer à 50 portes, avec la valeur zéro pour les positions exclues. Le cycle cherche le solde $C$ des degrés des positions de poids pair moins ceux des positions de poids impair. Pour ses classes à sélecteur, il démontre que l’inversion d’un bit du circuit réduit préserve les degrés sous la traduction $b\mapsto b\oplus h$. [Énoncé de CYC-0043](../../../laboratoire/01_PROBLEM/cycle-0043/spec.md) · [Rapport du cycle, section « Le filtre à l’épreuve d’un exemple »](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0043.md)

**Inférence de transfert.** On peut reprendre exactement l’étape d’orthogonalité du lemme 3.3 de M2. Pour une correction $h$ de poids impair, la traduction conserve le vecteur des degrés et change en son opposé le vecteur des signes de parité. Le produit scalaire de ces deux vecteurs est $C$. Comme une permutation conserve le produit scalaire, $C=-C$, donc $C=0$. Les deux types de symétrie deviennent ici les valeurs propres $+1$ et $-1$ d’une involution. Cette preuve explique l’annulation dès que le cycle a certifié la symétrie des degrés. La difficulté qui subsiste est de trouver une telle symétrie pour d’autres classes ou de borner leur contribution sans elle.

**Contrôle sur un cas du cycle.** Pour $h=1$, les quatre positions de degré un dans le relevé sont 104, 105, 150 et 151. L’inversion du dernier bit donne les paires $(104,105)$ et $(150,151)$. Leurs poids binaires sont respectivement $(3,4)$ et $(4,5)$, d’où $C=(-1+1)+(1-1)=0$. Les quatre degrés non nuls donnent pourtant une capacité $K=4$. Avec le poids de face $|\rho|=1/2$ du cycle, la capacité pondérée vaut $|\rho|K/8=1/4$. Ce calcul isole le gain exact de l’annulation sur cette classe. [Relevé numérique de CYC-0043](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0043-selecteurs.txt)

**Autre rapprochement examiné.** La dernière étape de M1 compte une direction manquante. CYC-0013 doit en outre identifier *quel* mot manque. Même si les mots autorisés et observés indexent deux bases de tailles différentes d’une unité, cette différence ne révèle aucune coordonnée du mot. Le cycle obtient le témoin en suivant un désaccord entre deux diagrammes de décision. M1 ne fournit pas ce parcours. [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Fiche de CYC-0013]]

**Verdict.** M2 fournit une seconde lecture mathématique d’un certificat d’annulation déjà acquis dans CYC-0043. La borne sur les classes restantes et la question P contre NP demeurent ouvertes.

**Portée des contrôles.** Lecture ciblée des textes paginés, principalement M1 p. 2–6, 39, 45–46 et M2 p. 1–3, 5–9. Les deux théorèmes, l’inégalité finale de M1 et les conditions de confinement de M2 ont été confrontés aux images des PDF à 200 dpi (M1 p. 2 et 46, M2 p. 2 et 7). La contre-lecture a vérifié que la dimension du noyau vaut un à chaque taille finie, que les constantes des estimations peuvent dépendre de cette taille et que le confinement de M2 porte sur les secteurs sélectionnés à taille deux. Le calcul des signes a été refait en Python à partir des quatre positions publiées. Les coûts minimaux des circuits et la chaîne complète des estimations analytiques n’ont pas été recalculés. L’index Lean de la révision fournie ne mentionne aucun des deux manuscrits. Aucune compilation locale ni relecture indépendante de cette fiche.

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages d’emploi des manuscrits [M1 (références p. 46)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-unique-threshold-bound-state-of-the-SU-N-BFSS-model-September-24-2026/paper.pdf#page=46), [M2 (références p. 9)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Positive-eigenvalues-of-the-relative-SU-2-BFSS-Hamiltonian-October-5-2026/positive-eigenvalues-relative-su2-bfss.pdf#page=9).

La [liste complète des 16 travaux](../../../laboratoire/02_LITERATURE/etats-lies-du-modele-matriciel-bfss-travaux-anterieurs.md) précise les emprunts de chaque manuscrit. Les étapes principales figurent ci-dessous.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| D. Berenstein, J. Maldacena et H. Nastase, *Strings in flat space and pp waves from N= 4 Super Yang Mills* | 2002 | Indexation des orbites de vide du modèle massif par les partitions. M1, p. 14 (réf. 2). | à verser |
| K. Dasgupta, M. M. Sheikh-Jabbari et M. Van Raamsdonk, *Matrix perturbation theory for M-theory on a PP-wave* | 2002 | Fréquences des fluctuations autour des orbites, reprises dans le calcul normal. M1, p. 14 (réf. 5). | à verser |
| D. Hasler et J. Hoppe, *Zero energy states of reduced Super Yang–Mills theories in d + 1 = 4, 6 and 10 dimensions are necessarily Spin(d) invariant* | 2002 | Primitive explicite des rotations par anticommutateur. M1, p. 11–12 (réf. 13). | à verser |
| T. Kato, *Perturbation Theory for Linear Operators* | 1995 | Stabilité du rang des projections spectrales isolées. M1, p. 14 (réf. 17). | à verser |
| S. Sethi et M. Stern, *Invariance theorems for supersymmetric Yang–Mills theories* | 2000 | Argument d’invariance par rotation des états d’énergie nulle. M1, p. 12 (réf. 25). | à verser |
| Elia Bisi et Nikos Zygouras, *Transition between characters of classical groups, decomposition of Gelfand–Tsetlin patterns and last passage percolation* | 2022 | Entrelacement des poids lors de la restriction au stabilisateur d’une direction. M2, p. 5 (réf. 3). | à verser |
| V. G. Kac et A. V. Smilga, *Normalized vacuum states in N = 4 supersymmetric Yang–Mills quantum mechanics with any gauge group* | 2000 | Dénombrement des vides après déformation par une masse, repris avec contrôle de la norme à masse nulle. M1, p. 3 (réf. 16). | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-270/README.md`](../../../fiches/openai-math-270/README.md)
