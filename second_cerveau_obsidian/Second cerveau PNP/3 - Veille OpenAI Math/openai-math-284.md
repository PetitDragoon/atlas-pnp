---
aliases:
  - "Famille 284 · Combien de lectures faut-il pour trouver un mot manquant ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-284/README.md"
---

# Famille 284 · Combien de lectures faut-il pour trouver un mot manquant ?

Statut — Appui local à CYC-0013 sur le coût de l’observation mot par mot.  
Relevé — 2026-11-28  
Mots-clés — complexité en requêtes, couplage, amplification quantique, parité gardée, omission unique  
Concepts — oracles, recherche, borne, promesse, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 42)

## Questions et réponses

**Jusqu’où des lectures en superposition peuvent-elles réduire le nombre de bits à interroger quand toute entrée doit recevoir une réponse ?** Le manuscrit construit des fonctions totales qui excluent tout exposant universel inférieur à quatre dans la comparaison avec les lectures classiques aléatoires. Le calcul entre deux lectures est libre dans les deux modèles.

**Quel exposant relie au mieux les complexités de requêtes aléatoire et quantique pour les fonctions totales ?** À erreur au plus 1/3 sur chaque entrée, les exemples excluent tout exposant strictement inférieur à quatre dans une majoration universelle. La majoration quartique connue atteint donc le bon exposant.

**Que faudrait-il chiffrer pour transformer le gain en requêtes du cycle 13 en un gain de temps sur les clauses ?** Le coût de l’oracle qui répond si le mot se prolonge doit être borné, avec accès cohérent pour la recherche quantique. La complexité en lectures de mots seule ignore ce coût.

## En mots simples

On dispose de colonnes de bits et on veut savoir si l’une d’elles gagne. Une colonne gagnante indique une position qui disqualifie chacune des autres et porte les pièces qui permettent de vérifier sa victoire. Des lectures en superposition permettent de proposer une candidate puis de chercher un défaut dans ses pièces. Pour des lectures classiques, deux tableaux aux réponses opposées restent indiscernables tant que l’on manque les positions modifiées. L’écart entre les nombres de lectures exclut tout exposant inférieur à quatre.

## Ce qui a débloqué

- **Familles** — construction, probabilités
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Mettre les certificats dans les colonnes d’une fonction totale et coupler deux entrées qui diffèrent aux positions décisives.
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Comparer avec les mêmes tirages deux exécutions jusqu’à leur première lecture différente. — ancrage : « Avec les mêmes tirages, les deux exécutions suivent le même chemin jusqu’à la première lecture d’une position modifiée. »
- **Hypothèse qui rend l’outil applicable** — Une colonne gagnante certifie chez chaque adversaire la présence d’un zéro. — ancrage : « Une colonne gagne si ses données valent toutes un, si son adresse est définie, si les transcriptions y sont correctes et si ses pointeurs désignent un zéro chez chacun de ses adversaires. »
- **Forme d’obstacle levé** — Il fallait exclure tous les exposants plus petits par des exemples de fonctions totales. — ancrage : « L’apport de l’unique manuscrit est de construire des fonctions qui excluent tout exposant universel plus petit. »
- **Ce que l’outil ne donne pas** — Le modèle mesure les lectures. Le transfert aux clauses dépend du coût de la réponse à chacune.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat du manuscrit

Une fonction booléenne totale doit rendre une réponse pour toute suite de $n$ bits. Combien de bits faut-il interroger pour obtenir cette réponse avec une erreur d’au plus $1/3$ sur chaque entrée ? Le manuscrit compare le minimum classique randomisé $R(f)$ au minimum quantique $Q(f)$. Il compte les requêtes au pire cas, y compris sur les tirages et les mesures. L’oracle quantique permet d’interroger des indices en superposition. Le calcul entre deux lectures est libre.

Pour toute taille $n\ge1$ et toute fonction totale, $R(f)\le C(1+Q(f))^4$ avec une constante universelle. Cette borne était connue. L’apport de l’unique manuscrit est de construire des fonctions qui excluent tout exposant universel plus petit. Pour chaque entier **fixé** $k\ge2$, il existe $c_k,C_k,b_k>0$ tels que, pour toute puissance de quatre $m$ assez grande, une fonction totale $F_{k,m}$ vérifie

$$
Q(F_{k,m})\le C_k\sqrt m\,(\log m)^{b_k},
\qquad R(F_{k,m})\ge c_k\,\frac{m^{2-1/k}}{(\log m)^2}.
$$

Pour exclure $0\le\alpha<4$, on choisit d’abord $k$ tel que $2-1/k>\alpha/2$, puis on fait croître $m$. Le rapport $R/(1+Q)^\alpha$ diverge. [M1, p. 1, théorème 1.1, et p. 14, démonstration et théorème A.1.] [Manuscrit du 5 octobre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Nearly-Quartic-Separation-Between-Randomized-and-Quantum-Query-Complexity-October-5-2026/quartic-query-separation.pdf)

Le paramètre $m$ compte les colonnes. Chacune contient $m$ bits de données, $r=\lceil20\log_2 m\rceil$ blocs de $km$ bits et $2^r$ cellules de certificat. Chaque cellule porte $m-1$ pointeurs de $\log_2 m$ bits et $r$ transcriptions de circuit de $S_{k,m}$ bits chacune. Les réponses à une fonction partielle de *Forrelation* donnent l’adresse à vérifier. Une colonne gagne si ses données valent toutes un, si son adresse est définie, si les transcriptions y sont correctes et si ses pointeurs désignent un zéro chez chacun de ses adversaires. Elle est alors seule à pouvoir gagner. Le tournoi quantique peut proposer une colonne malgré des comparaisons peu fiables entre perdants, puis une recherche de test échoué contrôle le certificat. Dans la preuve classique, on efface un zéro et on remplit une cellule. Avec les mêmes tirages, les deux exécutions suivent le même chemin jusqu’à la première lecture d’une position modifiée. [M1, p. 4, lemme 2.1, p. 5, §2.2, p. 8, proposition 3.2, p. 10, proposition 3.3, et p. 12, équation (18).]

## Transfert au mot manquant de CYC-0013

**Fait du laboratoire.** Fixons un modèle connu $T$ sur un bord de $b\ge4$ bits. Une valeur de la garde laisse libres les $b-1$ autres bits, l’autre impose leur parité. Le modèle admet $N=3\cdot2^{b-2}$ mots. Si l’on peut seulement demander si un mot a une extension, la certification déterministe exacte d’un support intact face à une omission possible exige les $N$ lectures. Le détecteur du laboratoire, lui, reçoit les clauses, projette les variables privées et compare deux diagrammes. [Preuve de CYC-0013, paragraphes « Vérification suffisante » et « Limite de l’observation mot par mot »](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md)

**Inférence classique.** Le couplage de M1 donne ici le coût randomisé exact de la **décision** avec erreur bilatérale d’au plus $1/3$. Face au support intact, un algorithme doit répondre « intact » sur au moins $2/3$ de ses tirages. Fixons l’un de ces tirages et effaçons un mot uniforme de $T$. Sur le chemin suivi avec le support intact, au plus $q$ des $N$ mots ont été interrogés. Avec probabilité au moins $1-q/N$, le mot effacé échappe à toutes ces requêtes et la même réponse devient fausse. L’erreur moyenne sur les omissions est donc au moins $(2/3)(1-q/N)$, d’où $q\ge N/2$. La borne s’atteint en interrogeant $N/2$ mots distincts choisis uniformément. On signale une omission dès qu’on la voit. Sinon, on répond « intact » avec probabilité $2/3$. Chaque omission est ainsi manquée avec probabilité $(1/2)(2/3)=1/3$. Lorsque la stratégie répond « omission » par son dernier tirage, elle ne fournit aucun mot témoin.

**Inférence quantique.** Si l’on fournit un **oracle d’appartenance cohérent** au support, on peut préparer uniformément les mots du modèle connu et marquer ceux qui sont absents. La probabilité marquée vaut zéro ou $1/N$. Le lemme 3.1 de M1, avec $\gamma=1/N$ et $\eta=1/3$, retrouve le mot omis avec probabilité au moins $2/3$ en $O(\sqrt N)$ appels et ne signale jamais de mot absent sur le modèle intact. Le coût de construire cet oracle de prolongeabilité depuis les clauses reste à établir. [M1, p. 7, lemme 3.1.] [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Entrées et mesures du détecteur à diagrammes]]

**Contrôle fini et portée.** Pour quatre bits, l’énumération des mots donne huit mots dans la branche libre et quatre dans la branche active. Pour chacun des douze trous, 462 des 924 échantillons de six mots évitent le trou, soit une erreur de décision de $1/3$ après le tirage final. Avec cinq mots, 462 des 792 échantillons l’évitent, soit $7/18$. Ce calcul contrôle la stratégie sur ce bord. La borne pour tous les algorithmes vient du couplage.

**Verdict.** M1 précise le coût de l’oracle mot par mot de CYC-0013 et fournit une recherche du témoin sous accès quantique cohérent. La séparation presque quartique appartient à la construction en colonnes. La transposition au temps de résolution de SAT sur clauses demanderait de borner le coût de chaque requête de prolongeabilité.

**Vérifications.** Lecture ciblée du texte paginé des sections 1 à 5 et du théorème A.1, contrôle sur les images des pages PDF 1, 7 et 12 des exposants, du seuil d’amplification et de l’événement de couplage. La contre-lecture a distingué le paramètre $m$ de la longueur de l’entrée, la décision randomisée de la restitution d’un mot et le coût d’un appel de son implémentation. Le calcul fini ci-dessus a été exécuté par énumération. Aucune compilation Lean ni relecture indépendante n’a été effectuée.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui emploient chaque travail. [M1, p. 17–19](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Nearly-Quartic-Separation-Between-Randomized-and-Quantum-Query-Complexity-October-5-2026/quartic-query-separation.pdf>).

Le tableau retient 8 travaux décisifs. Le [relevé complet des 16 travaux](../../../laboratoire/02_LITERATURE/openai-math-284-separation-en-requetes-travaux-anterieurs.md) indique chaque passage d’emploi.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Scott Aaronson et Andris Ambainis, *Forrelation: A problem that optimally separates quantum from classical computing* | 2018 | M1, réf. [1], p. 3. Fournir la fonction partielle dont les réponses adressent les cellules de certificat. | à verser |
| Scott Aaronson, Shalev Ben-David et Robin Kothari, *Separations in query complexity using cheat sheets* | 2016 | M1, réf. [2], p. 5. Rendre les certificats accessibles dans une cellule déterminée par les réponses aux sous-problèmes. | à verser |
| Scott Aaronson, Shalev Ben-David, Robin Kothari, Shravas Rao et Avishay Tal, *Degree vs. approximate degree and quantum implications of Huang’s sensitivity theorem* | 2021 | M1, réf. [3], p. 14–16. Établir la majoration quartique universelle par le degré et la sensibilité spectrale. | à verser |
| Nikhil Bansal et Makrand Sinha, *k-Forrelation optimally separates quantum and classical query complexity* | 2021 | M1, réf. [6], p. 3–4. Fournir les bornes classiques et quantiques aux seuils choisis pour la fonction partielle. | à verser |
| Michel Boyer, Gilles Brassard, Peter Høyer et Alain Tapp, *Tight bounds on quantum searching* | 1998 | M1, réf. [11], p. 7. Amplifier la probabilité d’échantillonner une position marquée. | à verser |
| Andrew Drucker, *Improved direct product theorems for randomized query complexity* | 2012 | M1, réf. [13], p. 11. Borner la probabilité de deviner simultanément les réponses qui forment l’adresse. | à verser |
| Hao Huang, *Induced subgraphs of hypercubes and a proof of the Sensitivity Conjecture* | 2019 | M1, réf. [17], p. 14,16. Relier le degré à la norme de la matrice de sensibilité du cube. | [[2 - Constatations du laboratoire/2026-11-29-resolution-sensibilite-par-le-spectre\|fiche de résolution]] |
| Andrew Chi-Chih Yao, *Probabilistic computations: Toward a unified measure of complexity* | 1977 | M1, réf. [27], p. 12. Passer des arbres de décision à une distribution difficile par minimax fini. | à verser |

## Liaisons

- résout : [[3 - Veille OpenAI Math/openai-math-122|Famille 122 · Retrouver un mot à partir de copies incomplètes]] (retrouve la borne de décision classique et précise ce que permet un oracle quantique pour le mot manquant de)

## Liens Obsidian

- Concept : [[Concepts/Tester une preuve avec accès à une boîte noire|Tester une preuve avec accès à une boîte noire]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-284/README.md`](../../../fiches/openai-math-284/README.md)
