---
aliases:
  - "Famille 274 · Pourquoi la parité échappe aux circuits quantiques de profondeur constante"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-274/README.md"
---

# Famille 274 · Pourquoi la parité échappe aux circuits quantiques de profondeur constante

Statut — Deux prépublications établissent une borne dans QAC⁰. Aucun appui établi à une conclusion P/NP du laboratoire.  
Relevé — 2026-11-28  
Mots-clés — parité, circuits quantiques, Toffoli, profondeur constante, masque affine  
Concepts — borne, modele, uniforme, affine, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 41)

## Questions et réponses

**Peut-on garantir un avantage fixe pour décider si un mot contient un nombre impair de bits à un, quand le nombre de couches reste borné ?** Dans le modèle étudié, le nombre total de qubits est borné par un polynôme et les portes de chaque couche ont des supports disjoints. À toute profondeur fixée, un mot assez long met en défaut la garantie de succès uniforme visée.

**Quelle garantie pour la parité échoue à profondeur quantique constante ?** À profondeur et exposant du nombre de qubits fixés, pour tout avantage constant $\varepsilon>0$ au plus $1/2$ et tout $n$ assez grand, chaque circuit QAC⁰ du modèle a une entrée où son succès est strictement inférieur à $1/2+\varepsilon$.

**Pourquoi le calcul de la parité de huit bits en trois couches reste-t-il compatible avec cette borne ?** Un arbre de sept portes CNOT calcule exactement ce cas fini. La même construction sur $2^j$ bits nécessite $j$ couches. Le test du laboratoire sur huit lectures n’offre donc pas une profondeur fixe à toutes les tailles.

## En mots simples

Changer un seul bit suffit à inverser la réponse sur la parité d’un mot. Une porte peut consulter beaucoup de bits à la fois, mais son action dépend de la valeur de tous ses contrôles. En remontant la mesure finale à travers un nombre fixe de couches, on borne la part de la réponse qui dépend de la parité de tout le mot. Pour des mots assez longs et une mémoire de taille polynomiale, cette part est trop faible pour garantir le même avantage sur chaque mot.

## Ce qui a débloqué

- **Familles** — approximation, contradiction
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Transformer la réussite sur chaque mot en une exigence sur un coefficient de la probabilité de sortie, que la localisation permet de majorer.
- **Sphère d’accueil** — analyse
- **Outil** — Transporter la mesure de sortie vers les entrées pour estimer un élément de matrice. — ancrage : « La preuve remonte la mesure de sortie à travers le circuit. »
- **Hypothèse qui rend l’outil applicable** — La profondeur et l’exposant qui borne le nombre total de qubits sont fixés avant la longueur du mot. — ancrage : « À profondeur et exposant du nombre de qubits fixés, pour tout avantage constant $\varepsilon>0$ au plus $1/2$ et tout $n$ assez grand, chaque circuit QAC⁰ du modèle a une entrée où son succès est strictement inférieur à $1/2+\varepsilon$. »
- **Forme d’obstacle levé** — Une réussite uniforme imposerait une contribution de parité qui resterait minorée. — ancrage : « Réussir partout forcerait ce coefficient à être au moins $\varepsilon$. »
- **Ce que l’outil ne donne pas** — Le passage au calcul sur les clauses demanderait de le représenter dans le modèle soumis à la borne.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Ce que prouvent les deux manuscrits

La parité de $n$ bits vaut 1 quand le nombre de 1 est impair. Une porte de Toffoli peut consulter tous les bits en une seule étape, mais elle ne retourne sa cible que si **tous** ses contrôles valent 1. Les manuscrits autorisent aussi toute porte unitaire sur un qubit. Dans une même couche, deux portes doivent agir sur des qubits disjoints. Le circuit peut dépendre librement de la longueur $n$, indépendamment du mot reçu. Les qubits auxiliaires commencent à zéro. On mesure un seul bit à la fin, et tous les autres registres peuvent être jetés dans un état quelconque. Le modèle exclut les mesures intermédiaires, la post-sélection et la copie simultanée d’un contrôle vers un nombre arbitraire de cibles en une seule porte. [M2, p. 1–2, modèle et théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Regular-trajectories-pruning-and-quantum-parity-September-24-2026/paper.pdf)

**M1 · Localiser l’effet d’une projection.** Fixons une profondeur entière $d\ge0$, un réel $c\ge1$ et un avantage $0<\varepsilon\le1/2$. Pour tout $n$ assez grand, tout circuit de profondeur au plus $d$ utilisant au total $N\le n^c$ qubits a une entrée sur laquelle sa probabilité de succès est **strictement inférieure** à $1/2+\varepsilon$. En particulier, $\varepsilon=1/6$ exclut le succès $2/3$ sur toutes les entrées. La preuve remonte la mesure de sortie à travers le circuit. Pour deux états produits en base de Hadamard qui diffèrent sur les $n$ entrées, l’élément de matrice correspondant est au plus $e^{-N^s}$ en valeur absolue, avec $0<s<t<1/c$ fixés. Sa moyenne donne le coefficient de parité de la probabilité de sortie zéro. Réussir partout forcerait ce coefficient à être au moins $\varepsilon$. [M1, p. 1, théorème 1, p. 5, théorème 2, et p. 13, équations (6.1)–(6.2)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Product-projection-localization-and-the-QAC0-parity-lower-bound-September-24-2026/paper.pdf)

**M2 · Éliminer des portes le long d’une trajectoire.** Pour tous entiers $d,k,C\ge1$ et tout $0<\varepsilon\le1/2$, il existe un seuil $n_0(d,k,C,\varepsilon)$ tel que l’échec précédent survient à chaque $n\ge n_0$ pour tout circuit de profondeur au plus $d$ sur au plus $C(n+1)^k$ qubits. M2 donne une autre preuve. Sur un état initial produit fixé, on retire les réflexions dont l’effet est suffisamment faible sur l’état courant. Pour $t$ couches analytiques et $m$ qubits, la distance entre vecteurs de sortie est au plus $2t/m^2$. Cette approximation porte sur la trajectoire choisie. Des qubits de référence conservent les étiquettes des entrées et permettent d’en déduire la contradiction sur la parité. [M2, p. 2, théorème 1.1, p. 22, proposition 6.5, et p. 23–24, preuve finale](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Regular-trajectories-pruning-and-quantum-parity-September-24-2026/paper.pdf)

## Les témoins booléens du laboratoire

Dans CYC-0009, les circuits sont eux aussi non uniformes. Les portes booléennes binaires, dont XOR, disposent toutefois du partage libre des fils et d’une profondeur libre. Pour 44 variables, le test lit seulement **huit** des $2^{44}$ bits de la table. Ces huit adresses forment un cube de dimension trois. Avec le budget intérieur d’une porte, la fonction masquée y est de degré au plus deux. Sept XOR calculent la parité de ces huit valeurs. L’« avantage » local compare les probabilités d’acceptation sous deux lois sur les tables. Dans M1 et M2, il mesure le succès au-dessus de $1/2$ exigé sur chaque mot. [Énoncé de CYC-0009](../../../laboratoire/01_PROBLEM/cycle-0009/spec.md) · [Témoin à 44 variables](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009.md)

**Calcul de contrôle.** Sur le cube, chaque monôme de degré 0, 1 ou 2 prend la valeur 1 respectivement 8, 4 ou 2 fois. Toute somme modulo deux de tels monômes donne donc une table de parité paire. L’énumération des $2^7=128$ polynômes de degré au plus deux le confirme. Parmi les $2^8=256$ tables quelconques, 128 ont une parité impaire. L’écart du test vaut $128/256-0=1/2$. Sur les mêmes 256 mots, un arbre réversible de sept portes NON contrôlé (CNOT), réparties en trois couches de quatre, deux puis une porte, rend aussi la bonne parité dans 256 cas. Pour $2^j$ entrées, cet arbre utilise $j$ couches. Le témoin à huit entrées est ainsi compatible avec la borne à profondeur fixée.

Dans CYC-0014, l’entrée est une liste de clauses. Le programme essaie les huit affectations de trois fils visibles et cherche pour chacune un prolongement aux variables privées. Il reconnaît des relations XOR dans le fichier de 74 clauses. Un encodage de 117 clauses garde la même relation visible et fait échouer cette règle. Transférer la borne quantique demanderait de transformer ce calcul sur les clauses en un circuit admissible de profondeur constante qui calcule la parité de mots arbitrairement longs. Les cycles cités ne donnent pas cette transformation. La borne de taille de CYC-0005 porte, elle, sur le nombre de portes **non affines** de séparateurs de tables Gap-MCSP. Une parité se calcule avec des XOR seuls, donc avec zéro porte non affine. [Reconnaissance et contre-exemple de CYC-0014](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0014.md) · [Modèle et borne de CYC-0005](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0005.md)

**Verdict.** La famille explique pourquoi l’arbre de parité ne peut garder une profondeur constante dans QAC⁰ quand l’entrée grandit. Elle ne renforce ni le minorant de taille pour Gap-MCSP ni la portée du détecteur de clauses.

**Contrôles et limites.** Lecture ciblée des deux textes paginés et de leurs PDF (21 et 27 pages). Les pages 1 et 5 de M1, 2 et 22 de M2 ont été vérifiées sur image. La contre-lecture a porté sur l’ordre des quantificateurs, le seuil strict et l’état auquel s’applique l’élagage. Les deux énumérations sur huit bits ont été exécutées pour cette fiche. L’index officiel associe à la famille les déclarations Lean `OAI.QAC.parity_lower_bound` et `OAI.QAC.parity_lower_bound_polynomial_size`. Cette lecture vérifie leur référencement. La compilation et l’audit indépendant des démonstrations restent hors de ce contrôle. [Notice Lean de la famille 274](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/docs/274.md)

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages d’emploi des manuscrits [M1 (références p. 19)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Product-projection-localization-and-the-QAC0-parity-lower-bound-September-24-2026/paper.pdf#page=19), [M2 (références p. 26)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Regular-trajectories-pruning-and-quantum-parity-September-24-2026/paper.pdf#page=26).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Anurag Anshu et Tony Metger, *Concentration bounds for quantum states and limitations on the QAOA from polynomial approximations* | 2023 | Lien entre le degré d’un opérateur local et le déplacement du nombre d’excitations. M2, p. 7 (réf. 2). Voir aussi M1, p. 6. | à verser |
| Lucas Gretta, Meghal Gupta et Malvika Raj Joshi, *Parity ∉ QAC⁰ ⇐⇒ QAC⁰ is Fourier-Concentrated* | 2026 | Construction d’états à partir du poids de la composante de parité. M2, p. 25 (réf. 9). Voir aussi M1, p. 13–16. | à verser |
| Daniel Grier, Jackson Morris et Kewen Wu, *QAC0 contains TC0 (with many copies of the input)* | 2026 | Amplification exacte en un tour dans le corollaire sur la préparation d’états. M2, p. 25 (réf. 10). | à verser |
| Shivam Nadimpalli, Natalie Parham, Francisca Vasconcelos et Henry Yuen, *On the Pauli spectrum of QAC0* | 2024 | Principe de suppression des grandes portes, ici conditionné à la trajectoire. M2, p. 19 (réf. 17). | à verser |
| OpenAI, *Product-projection localization and the QAC0 parity lower bound* | 2026 | Passage au modèle de sortie et formulation des conséquences pour d’autres fonctions. M2, p. 25–26 (réf. 18). | [[3 - Veille OpenAI Math/openai-math-274\|fiche de la famille 274]] |
| Gregory Rosenthal, *Bounds on the QAC0 complexity of approximating parity* | 2021 | Écriture des portes contrôlées comme des réflexions sur des états produits. M2, p. 5 (réf. 20). Voir aussi M1, p. 5. | à verser |
| Alexander A. Sherstov, *Approximate inclusion-exclusion for arbitrary symmetric functions* | 2009 | Approximation polynomiale avec racines imposées aux premiers entiers. M2, p. 8 (réf. 21). Voir aussi M1, p. 6. | à verser |
| Boyan Xu et Lvzhou Li, *Fanout complexity of symmetric Boolean functions in QAC0* | 2026 | Réduction étendant la borne de parité aux fonctions symétriques. M2, p. 24–25 (réf. 22). Voir aussi M1, p. 14, 17–18. | à verser |
| Ramamohan Paturi, *On the degree of polynomials that approximate symmetric Boolean functions (preliminary version)* | 1992 | Lien entre degré d’approximation et position d’une transition d’une fonction symétrique. M1, p. 17 (réf. Pat92). | à verser |
| Anurag Anshu, Yangjing Dong, Fengning Ou et Penghui Yao, *On the computational power of QAC0 with barely superlinear ancillae* | 2025 | Approximation de faible degré d’un observable conjugué, adaptée ici aux projections sur une trajectoire régulière. M2, p. 12 (réf. 3). | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-274/README.md`](../../../fiches/openai-math-274/README.md)
