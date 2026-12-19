---
aliases:
  - "Famille 283 · Synthétiser une opération quantique à partir d’un oracle booléen"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-283/README.md"
---

# Famille 283 · Synthétiser une opération quantique à partir d’un oracle booléen

Statut — Lecture ciblée d’une prépublication. Appui local au repérage d’une omission dans CYC-0013.  
Relevé — 2026-11-28  
Mots-clés — synthèse unitaire, norme diamant, oracle booléen, sommes de puissances, marges, mot manquant  
Concepts — oracles, uniforme, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 42)

## Questions et réponses

**Une machine de taille polynomiale peut-elle approcher toute opération réversible si on ne lui fournit que des réponses d’un bit ?** Une fonction choisie pour la cible peut être interrogée plusieurs fois en superposition. Le générateur du circuit ne dépend que du nombre de qubits et l’erreur garantie en norme diamant est au plus un demi.

**L’oracle booléen de synthèse est-il calculé efficacement à partir de l’unitaire cible ?** Le théorème garantit l’existence d’un oracle adapté à chaque cible. Le circuit est généré en temps polynomial à partir du nombre de qubits, pour une erreur diamant au plus 1/2.

**Que donne la différence des premiers moments quand un seul mot manque dans CYC-0013 ?** En numérotant les mots, la somme des indices du support attendu moins celle du support observé est exactement l’indice manquant. Il faut disposer des marges nécessaires à ces sommes.

## En mots simples

La machine doit agir correctement sur toute entrée, même liée à un autre système. On garde le même circuit pour une taille donnée et on change la table de bits selon la transformation voulue. On ramène le calcul à une transformation plus petite. Un seul appel à cette transformation suffit à chaque étape, ce qui évite que le circuit double à chaque réduction. Le résultat garantit l’existence de la table.

## Ce qui a débloqué

- **Familles** — réduction, construction
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Reboucler un bloc contractant et coder l’opération de dimension réduite de part et d’autre d’un seul appel récursif.
- **Sphère d’accueil** — algèbre
- **Outil** — Encadrer un unique appel récursif par deux codages. — ancrage : « Deux codages encadrent **un seul appel** au circuit récursif, ce qui évite de doubler sa taille à chaque étape. »
- **Hypothèse qui rend l’outil applicable** — Les requêtes peuvent interroger en superposition une fonction choisie selon la cible. — ancrage : « Le manuscrit M1, seul texte de la famille, répond oui à erreur constante, si la machine peut interroger en superposition une fonction booléenne choisie pour la transformation voulue. »
- **Forme d’obstacle levé** — Il fallait réduire la dimension sans multiplier par deux le coût de chaque étape. — ancrage : « Deux codages encadrent **un seul appel** au circuit récursif, ce qui évite de doubler sa taille à chaque étape. »
- **Ce que l’outil ne donne pas** — L’existence de l’oracle laisse ouverte la fabrication efficace de sa table.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

Peut-on construire une seule machine pour toutes les transformations réversibles de $n$ qubits ? Le manuscrit M1, seul texte de la famille, répond oui à erreur constante, si la machine peut interroger en superposition une fonction booléenne choisie pour la transformation voulue. L’oracle fournit un bit à chaque adresse et le circuit peut l’appeler plusieurs fois au cours du calcul. [M1, p. 1, équation (1.1) et p. 2, théorème 1.1.] [Manuscrit du 5 octobre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Polynomial-Time-Unitary-Synthesis-from-a-Boolean-Oracle-October-5-2026/paper.pdf)

Il existe un polynôme $p$ et un générateur classique déterministe qui, pour tout entier $n\ge1$, reçoit $1^n$ et produit en temps au plus $p(n)$ un circuit quantique $A_n$. Pour **chaque** matrice unitaire $U$ de dimension $2^n$, il **existe** une fonction $f$ telle que le canal produit par $A_n$ avec cet oracle soit à distance au plus $1/2$ du canal idéal $\rho\mapsto U\rho U^\dagger$. La norme diamant employée est entière, sans facteur $1/2$, et couvre les entrées intriquées avec un registre de référence. Le nombre de qubits, de portes élémentaires ($H,T,T^\dagger,\mathrm{CNOT}$), d’appels et de bits d’une adresse sont chacun bornés par $p(n)$. Le générateur reçoit uniquement la taille. La complexité classique de $f$ est libre et le manuscrit ne fournit pas de construction efficace de sa table à partir de $U$. [M1, p. 2, théorème 1.1.]

La preuve isole par changement de base un bloc de norme au plus $3/4$. En rebouclant ses sorties sur ses entrées à travers des phases, elle obtient une transformation unitaire de dimension plus petite. Deux codages encadrent **un seul appel** au circuit récursif, ce qui évite de doubler sa taille à chaque étape. Pour construire ces codages, chaque indice interne $i$ reçoit le vecteur $(1,i,\ldots,i^L)$, où $L$ est la longueur de troncature. Additionner de tels vecteurs sur au plus $L$ indices conserve leur nombre et leurs sommes de puissances, avec un module assez grand pour éviter tout débordement. Les identités de Newton restituent le polynôme dont les racines sont ces indices, avec leurs multiplicités. À fréquence non nulle, seuls les indices du multiensemble ainsi déterminé peuvent contribuer à la ligne correspondante du codage. Chaque ligne possède donc au plus $L$ entrées non nulles, même si une colonne en a beaucoup. [M1, p. 3, § 1.3 et p. 11–12, proposition 4.3.]

## Ce que le laboratoire a établi

CYC-0013 reçoit les clauses et les bits visibles d’un bloc. Il construit le support $R$ des mots visibles prolongeables et calcule son cardinal ainsi que le déséquilibre de chaque bit entre ses valeurs 1 et 0. Avec au moins trois bits de données, ces déséquilibres repèrent la garde d’une parité gardée, même après une omission unique. Pour chaque modèle théorique $T$ encore candidat, le détecteur suit un chemin de désaccord dans les diagrammes, remet le mot trouvé et exige l’égalité exacte avec $T$. Cette dernière étape écarte aussi des intrus. [Preuve de CYC-0013](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md) · [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Résultats et limites du cycle]]

## Transfert et épreuve adverse

**Inférence.** La preuve de la proposition 4.3 fournit une autre manière de retrouver le candidat à la réparation. Numérotons chaque mot visible par sa valeur binaire $x$ dans un ordre fixé. Si $R=T\setminus\{h\}$, le cardinal et la somme des indices du défaut valent respectivement $1$ et $h$. C’est le cas à un seul indice du décodage par sommes de puissances. La somme se calcule avec les grandeurs déjà disponibles. Pour un support $S$, si $d_j(S)$ est le nombre de 1 moins le nombre de 0 au bit $j$, alors $(|S|+d_j(S))/2$ compte les 1. Il suffit de multiplier ce compte par $2^j$ et de sommer sur les bits pour obtenir $\sum_{x\in S}x$. Le cardinal est indispensable quand le mot absent vaut zéro.

**Calcul.** Prenons trois données et une garde de poids 8, la garde à zéro imposant la parité paire. Les douze mots de $T$ ont pour indices $0,3,5,6,8,9,10,11,12,13,14,15$ et leur somme vaut 106. Après retrait de $0011$, le cardinal vaut 11 et la somme 103. La différence rend bien $3$. En retirant plutôt $3,5,6$ puis en ajoutant $4,7$, on obtient aussi 11 mots de somme 103, avec exactement les mêmes nombres de 1 par bit, soit $(5,5,6,8)$ du poids faible au poids fort. Réinsérer $3$ dans ce second support laisse deux omissions et deux intrus. Ce témoin explique pourquoi le contrôle final d’égalité des diagrammes reste nécessaire.

**Verdict.** Le premier moment permet de proposer le mot manquant de CYC-0013 à partir des marges déjà calculées. Le cycle possède déjà une reconstruction en un parcours du bord. Aucun gain de temps n’a été mesuré, et le coût de la projection des clauses demeure potentiellement exponentiel. Le théorème de synthèse quantique ne fournit pas au laboratoire l’oracle de cette projection.

**Vérifications.** Lecture ciblée du texte paginé, contrôle visuel du théorème et des formules sur les pages PDF 2, 3 et 11, puis relecture de la distinction entre l’existence de l’oracle et son calcul. Une énumération a retrouvé l’indice retiré dans les 144 cas à trois et quatre données couvrant les deux valeurs actives de la garde, les deux phases et chaque omission admissible, garde au poids fort. Le cas adverse ci-dessus a été calculé séparément. Ces contrôles d’un seul lecteur portent sur le transfert arithmétique. La preuve quantique complète et le banc logiciel de CYC-0013 n’ont pas été reproduits, et aucun audit indépendant de cette fiche n’a été réalisé.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui emploient chaque travail. [M1, p. 21](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Polynomial-Time-Unitary-Synthesis-from-a-Boolean-Oracle-October-5-2026/paper.pdf>).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Gilles Brassard, Peter Høyer, Michele Mosca et Alain Tapp, [*Quantum amplitude amplification and estimation*](<https://arxiv.org/abs/quant-ph/0005055v1>) | 2002 | M1, réf. [6], p. 12. Amplifier les composantes singulières par deux réflexions. | à verser |
| Adriano Barenco, Charles H. Bennett, Richard Cleve, David P. DiVincenzo, Norman Margolus, Peter Shor, Tycho Sleator, John A. Smolin et Harald Weinfurter, [*Elementary gates for quantum computation*](<https://doi.org/10.1103/PhysRevA.52.3457>) | 1995 | M1, réf. [3], p. 17. Préserver les phases scalaires lors de la compilation sous contrôle cohérent. | à verser |
| Ville Bergholm, Juha J. Vartiainen, Mikko Möttönen et Martti M. Salomaa, [*Quantum circuits with uniformly controlled one-qubit gates*](<https://doi.org/10.1103/PhysRevA.71.052330>) | 2005 | M1, réf. [4], p. 4–5. Préparer des états par des rotations à un qubit uniformément contrôlées. | à verser |
| P. Oscar Boykin, Tal Mor, Matthew Pulver, Vwani Roychowdhury et Farrokh Vatan, [*A new universal and fault-tolerant quantum basis*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Polynomial-Time-Unitary-Synthesis-from-a-Boolean-Oracle-October-5-2026/paper.pdf#page=17>) | 2000 | M1, réf. [5], p. 17. Établir la densité du jeu de portes par des rotations irrationnelles. | à verser |
| Christopher M. Dawson et Michael A. Nielsen, [*The Solovay–Kitaev algorithm*](<https://doi.org/10.26421/QIC6.1-6>) | 2006 | M1, réf. [7], p. 17. Affiner la compilation des rotations par des commutateurs. | à verser |
| Bernd Fritzsche, Victor Katsnelson et Bernd Kirstein, [*The Schur algorithm in terms of system realizations*](<https://doi.org/10.1007/978-3-0346-0183-2_9>) | 2009 | M1, réf. [9], p. 9. Reboucler les coordonnées internes par la fonction de transfert d’une matrice unitaire. | à verser |
| András Gilyén, Yuan Su, Guang Hao Low et Nathan Wiebe, [*Quantum singular value transformation and beyond: exponential improvements for quantum matrix arithmetics*](<https://arxiv.org/abs/1806.01838>) | 2019 | M1, réf. [10], p. 12. Inscrire la matrice à réaliser dans un bloc d’un opérateur unitaire. | à verser |
| Mikko Möttönen, Juha J. Vartiainen, Ville Bergholm et Martti M. Salomaa, [*Transformation of quantum states using uniformly controlled rotations*](<https://doi.org/10.26421/QIC5.6-5>) | 2005 | M1, réf. [13], p. 5. Construire les préparations conditionnelles par une suite de rotations. | à verser |
| Joel A. Tropp, [*Second-order matrix concentration inequalities*](<https://doi.org/10.1016/j.acha.2016.07.005>) | 2018 | M1, réf. [17], p. 5. Contrôler la norme du bloc contractant par des moments de trace. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Tester une preuve avec accès à une boîte noire|Tester une preuve avec accès à une boîte noire]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-283/README.md`](../../../fiches/openai-math-283/README.md)
