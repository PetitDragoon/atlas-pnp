---
aliases:
  - "Famille 281 · Approcher l’énergie optimale d’un verre de spins quand la taille tend d’abord vers l’infini"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-281/README.md"
---

# Famille 281 · Approcher l’énergie optimale d’un verre de spins quand la taille tend d’abord vers l’infini

Statut — Appui local à CYC-0018 pour fixer la précision d’un comptage pondéré. L’existence d’un calcul efficace de ce comptage reste ouverte.  
Relevé — 2026-11-28  
Mots-clés — verre de spins, QAOA, mesure de Parisi, fonction de partition, lampes équilibrées  
Concepts — asymptotique, borne, comptage, decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 42)

## Questions et réponses

**Comment approcher la meilleure énergie moyenne par spin avec les mêmes angles pour toutes les tailles et tous les tirages ?** On fixe la précision, puis on réalise sur un arbre un calcul classique issu d’une diffusion et on le traduit en circuit. Pour le modèle sans champ extérieur, la garantie sur l’énergie moyenne vaut après le passage à la limite de taille.

**Dans quel ordre la taille et la profondeur tendent-elles vers l’infini pour l’optimalité de QAOA ?** La taille tend d’abord vers l’infini pour des angles et une profondeur fixés, indépendants du désordre. Ensuite la profondeur peut croître pour approcher l’énergie de Parisi.

**Quelle précision sur le comptage pondéré suffirait à décider la coïncidence de deux lampes au cycle 18 ?** Avec K états et un poids 4K pour chaque coïncidence, Z vaut K sans coïncidence et dépasse 4K dès qu’il y en a une. Une estimation à facteur deux distingue les deux cas, mais son calcul à partir des clauses reste à obtenir.

## En mots simples

Les interactions entre les spins changent à chaque tirage. On cherche pourtant une seule suite d’opérations qui donne presque la meilleure énergie moyenne par spin pour de très grands systèmes. Un premier calcul écarte les intervalles vides dans les échelles de recouvrement. Il permet de choisir un calcul sur un arbre que l’on traduit ensuite en opérations quantiques. On fixe ces opérations avant de laisser grandir le système.

## Ce qui a débloqué

- **Familles** — approximation, compacité et limite
- **Sphère de départ** — physique mathématique
- **Transformation** — Partir d’une diffusion à support plein, en tirer un calcul fini, puis le traduire en circuit avant la limite de taille.
- **Sphère d’accueil** — probabilités, complexité et algorithmes
- **Outil** — Réaliser le calcul sur un arbre et éliminer les contrôles auxiliaires du circuit. — ancrage : « M1 le réalise sur un arbre, le compile en un circuit muni de contrôles auxiliaires puis élimine ces contrôles avant de passer à la limite de taille. »
- **Hypothèse qui rend l’outil applicable** — Le modèle pur est pris sans champ extérieur, à température nulle pour le résultat de support. — ancrage : « Dans le même modèle pur, sans champ extérieur et à température nulle, soit $\gamma$ un minimiseur du problème variationnel de Parisi parmi les fonctions non négatives, croissantes au sens large, continues à droite et intégrables sur $[0,1)$. »
- **Forme d’obstacle levé** — Il fallait choisir une profondeur et des angles indépendants du désordre avant le passage à la limite de taille. — ancrage : « La taille tend d’abord vers l’infini pour des angles et une profondeur fixés, indépendants du désordre. »
- **Ce que l’outil ne donne pas** — Le théorème d’existence ne chiffre pas les paramètres nécessaires pour une précision donnée.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontrent les deux manuscrits

**M1. Une profondeur commune à toutes les tailles.** Chacun des $n$ spins vaut $-1$ ou $+1$. Chaque paire de spins reçoit un poids gaussien standard indépendant $J_{ij}$. On cherche à maximiser la somme des produits de deux spins par leur poids, divisée par $\sqrt n$, en l’absence de champ extérieur. On note $P_*$ la limite du maximum moyen par spin. Le circuit quantique QAOA alterne une opération qui dépend de ces poids et une opération qui mélange les états. Pour toute erreur $\varepsilon>0$, il existe une profondeur finie $p$ et deux listes déterministes de $p$ angles, indépendantes de $n$ et de tous les poids, telles que l’énergie moyenne par spin du circuit, **à la limite où $n$ tend vers l’infini**, vaut au moins $P_*-\varepsilon$. La moyenne porte sur les poids et sur la mesure du circuit. Le théorème ne chiffre ni la taille à atteindre ni la profondeur requise et ne donne pas de procédure efficace pour choisir les angles. [M1, p. 3, théorème 1.1 et équations (1.1)–(1.5) ; p. 4, § 1.2.] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/QAOA-attains-the-SK-ground-state-energy-in-the-thermodynamic-first-limit-September-25-2026/QAOA-attains-the-SK-ground-state-energy-in-the-thermodynamic-first-limit-September-25-2026.pdf)

**M2. Aucune lacune parmi les échelles de recouvrement.** Dans le même modèle pur, sans champ extérieur et à température nulle, soit $\gamma$ un minimiseur du problème variationnel de Parisi parmi les fonctions non négatives, croissantes au sens large, continues à droite et intégrables sur $[0,1)$. La mesure définie par $\mu_\gamma([0,t])=\gamma(t)$ a pour support relatif tout $[0,1)$. En particulier, $\gamma(b)>\gamma(a)$ pour tous $0\le a<b<1$. La preuve écarte un intervalle intérieur hypothétique de valeur constante positive en comparant deux calculs du même accroissement. Les conditions aux extrémités le forcent à valoir la longueur de l’intervalle, alors qu’une inégalité stricte de courbure le rend plus petit. Les extrémités du domaine font l’objet d’arguments séparés. M2 signale que Chen avait déjà obtenu le support plein. [M2, p. 1–2, théorème 1.1 ; p. 4, figure 1 et § 1.2.] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Full-support-of-the-zero-temperature-Sherrington-Kirkpatrick-order-parameter-September-27-2026/main.pdf)

**Articulation.** Dans la preuve principale de M1, la diffusion de M2 fournit un calcul classique fini sur des variables gaussiennes dont l’énergie approche $P_*$. M1 le réalise sur un arbre, le compile en un circuit muni de contrôles auxiliaires puis élimine ces contrôles avant de passer à la limite de taille. L’annexe A de M1 obtient l’entrée classique par une seconde voie, à température positive, indépendante de M2. Par ailleurs, M2 applique un théorème classique d’El Alaoui, Montanari et Sellke. Pour chaque $\varepsilon>0$ fixé, leur algorithme aléatoire obtient une configuration à distance en énergie d’au plus $\varepsilon n$ du maximum avec une probabilité tendant vers un, sur les couplages gaussiens et les tirages de l’algorithme. La borne $C(\varepsilon)n^2$ compte des opérations arithmétiques réelles à coût unitaire. La précision en bits et le prétraitement numérique des fonctions scalaires restent à chiffrer. [M1, p. 3–4 et p. 58, preuve du théorème 1.1 ; M2, p. 24, proposition 7.2 et p. 25, corollaire 7.3.]

## Quelle étape peut servir aux deux lampes ?

**Fait du laboratoire.** Le montage de CYC-0018 associé à une formule sur $r$ variables possède exactement $K=2^{r+1}$ états complets. Chaque lampe s’allume dans la moitié de ces états. Le nombre $s$ d’états où les deux s’allument est exactement le nombre de solutions de la formule. Le test doit distinguer $s=0$ de $s\ge1$, même si un seul état sur $K$ donne la réponse. [Démonstration de CYC-0018](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md) · [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Deux exemples à trois variables]]

**Outil du manuscrit.** Pour passer d’une somme sur tous les états à l’énergie du meilleur état, M1 encadre la somme des poids exponentiels entre son plus grand terme et ce terme multiplié par le nombre d’états. Sur les $2^n$ configurations du verre de spins, prendre le logarithme puis diviser par $n\beta_0$ borne l’écart entre énergie libre et maximum par spin par $(\log 2)/\beta_0$, à toute température inverse $\beta_0>0$. Cette comparaison élémentaire se transporte à un autre ensemble fini dès que son cardinal est connu. [M1, annexe A.1, p. 60, entre (A.2) et (A.3).]

**Inférence et contrôle.** Donnons à chaque état du montage un poids de $1$, porté à $L=4K$ si les deux lampes s’allument. La somme pondérée est $Z=K+(L-1)s$. Si $s=0$, alors $Z=K$. Dès que $s\ge1$, on a $Z\ge5K-1>4K$ car $K\ge2$. Ainsi, même une estimation $\widehat Z$ garantie entre $Z/2$ et $2Z$ décide la coïncidence par le test strict $\widehat Z>2K$. Le poids $L=2^{r+3}$ s’écrit en $r+4$ bits. Sur les deux formules de la fiche locale, l’énumération des seize couples formés d’un réglage source et de la première lampe donne respectivement un double allumage et zéro. Pour $L=64$, les sommes valent $79$ et $16$. Les intervalles d’estimation commencent à $39{,}5$ dans le premier cas et s’arrêtent à $32$ dans le second.

**Verdict.** L’encadrement de l’annexe de M1 donne à CYC-0018 un seuil de décision robuste pour sa famille de montages à nombre d’états connu. Le coût manquant est celui d’une estimation de $Z$ à facteur deux à partir des clauses. Ni l’énergie moyenne de QAOA pour des couplages gaussiens ni le support de la mesure de Parisi ne fournissent cette estimation pour chaque formule du cycle.

**Portée des contrôles.** Lecture ciblée des textes paginés de M1 (p. 1–5, 58 et 60) et de M2 (p. 1–4 et 24–26). Les rendus originaux de M1 p. 3 et 60 et de M2 p. 2 et 25 ont servi à vérifier les quantificateurs, les normalisations et les sens d’inégalité. Les seize états de chaque exemple ont été recomptés pour cette fiche. La contre-lecture a distingué la limite thermodynamique de la décision à taille finie et l’algorithme classique du circuit quantique. Ces vérifications d’un seul lecteur ne constituent ni une reproduction numérique de QAOA ni un audit indépendant des preuves.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages qui emploient chaque travail. [M1, p. 69–70](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/QAOA-attains-the-SK-ground-state-energy-in-the-thermodynamic-first-limit-September-25-2026/QAOA-attains-the-SK-ground-state-energy-in-the-thermodynamic-first-limit-September-25-2026.pdf>) et [M2, p. 26–27](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Full-support-of-the-zero-temperature-Sherrington-Kirkpatrick-order-parameter-September-27-2026/main.pdf>).

Le tableau retient 8 travaux décisifs. Le [relevé complet des 20 travaux](../../../laboratoire/02_LITERATURE/openai-math-281-energie-des-verres-de-spins-travaux-anterieurs.md) indique chaque passage d’emploi.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| J. Basso, E. Farhi, K. Marwaha, B. Villalonga et L. Zhou, [*The Quantum Approximate Optimization Algorithm at High Depth for MaxCut on Large-Girth Regular Graphs and the Sherrington–Kirkpatrick Model*](<https://arxiv.org/abs/2110.14206v3>) | 2022 | M1, réf. [4], p. 6,58–59. Relier l’énergie du circuit à profondeur fixée à la récurrence sur l’arbre et à la coupe sur graphe régulier. | à verser |
| Ahmed El Alaoui, Andrea Montanari et Mark Sellke, [*Optimization of mean-field spin glasses*](<https://arxiv.org/abs/2001.00904v1>) | 2021 | M1, réf. [8], p. 25,60,65. Choisir les coefficients du passage de messages et comparer les discrétisations de la martingale. M2, réf. [9], p. 22,25. Appliquer l’algorithme classique une fois établie l’absence de lacune dans les recouvrements. | à verser |
| Patrick Lopatto, [*Full replica symmetry breaking in the Sherrington–Kirkpatrick model*](<https://arxiv.org/abs/2607.11756v3>) | 2026 | M1, réf. [16], p. 60–61. Fournir le support en intervalle à température positive pour la preuve de l’annexe. M2, réf. [13], p. 12. Transformer la densité sur un intervalle où le paramètre est constant. | à verser |
| Andrea Montanari, [*Optimization of the Sherrington–Kirkpatrick Hamiltonian*](<https://arxiv.org/abs/1812.10897v2>) | 2025 | M1, réf. [18], p. 25,60. Choisir les messages incrémentaux à partir de la martingale du gradient. M2, réf. [14], p. 22. Discrétiser la martingale du gradient pour obtenir le calcul fini. M2 cite la prépublication de 2019. | à verser |
| OpenAI, [*Full support of the zero-temperature Sherrington–Kirkpatrick order parameter*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Full-support-of-the-zero-temperature-Sherrington-Kirkpatrick-order-parameter-September-27-2026/main.pdf>) | 2026 | M1, réf. [19], p. 24–25. Fournir la diffusion à température nulle et la limite des sommes qui fixent l’énergie du calcul classique. | [[3 - Veille OpenAI Math/openai-math-281\|cette fiche de famille]] |
| M. Talagrand, [*The Parisi formula*](<https://doi.org/10.4007/annals.2006.163.221>) | 2006 | M1, réf. [23], p. 60. Identifier l’énergie libre à température positive avant de la comparer au maximum. | à verser |
| Hong-Bin Chen, [*FRSB in the SK spin glass: convergence to full-interval support at zero temperature*](<https://arxiv.org/abs/2607.18032v1>) | 2026 | M2, réf. [7], p. 20. Différencier les moments à température nulle pour établir la régularité du minimiseur. | à verser |
| Wei-Kuo Chen, Madeline Handschy et Gilad Lerman, [*On the energy landscape of the mixed even p-spin model*](<https://arxiv.org/abs/1609.04368v4>) | 2018 | M2, réf. [8], p. 5,18,20. Employer la formulation à température nulle, la première variation et l’identité pour la dérivée seconde. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-281/README.md`](../../../fiches/openai-math-281/README.md)
