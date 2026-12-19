---
aliases:
  - "Où sont les petits problèmes à promesse booléens encore ouverts ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-problemes-a-promesse-booleens-etat-de-l-art.md"
---

# Où sont les petits problèmes à promesse booléens encore ouverts ?

Statut — Veille bibliographique avant le cycle sur les promesses. Recherche web par une session GPT-6.2 Astra, arrêtée au 29 novembre 2026 ; la direction n’a relu aucune source.  
Relevé — 2026-11-29  
Mots-clés — CSP à promesse, PCSP booléen, polymorphismes, minion, BLP, AIP, seuil alterné, catalogue de petits gabarits, utilité des promesses, cas ouverts, antériorité  
Concepts — recherche, barriere, transfert, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 14)

## Questions et réponses

**Pour classer un petit problème à deux valeurs, comment savoir si fixer quelques entrées suffit à imposer la sortie, quelle que soit la taille ?** Pour le cas nº 16 du catalogue étudié, le calcul donne les tailles minimales 3, 3, 4, 4 et 5 aux arités de 5 à 9. Une borne indépendante de l’arité permettrait d’appliquer le critère de dureté cité. Ces cinq mesures ne tranchent pas son existence.

**Existe-t-il déjà un catalogue des petits gabarits à promesse booléens ?** Oui, partiel. Pour la cible OU avec négations et constantes, l’arité 3 est entièrement classée, l’arité 4 aussi, et 189 cas restent ouverts en arité 5. Sans négations, six classes quaternaires sur 553 restent ouvertes.

**Quelle est la plus petite arité où un cas reste indécis ?** L’arité 4, d’après les sources trouvées.

## En mots simples

On cherche à classer un problème dont chaque variable a deux valeurs possibles. Dans un cas encore indécis, il suffirait de montrer que, pour chaque fonction autorisée, on peut en fixer la sortie en imposant un nombre borné d’entrées. Le même plafond devrait convenir quel que soit le nombre total d’entrées. Sur les cinq tailles examinées, le nombre nécessaire passe de trois à cinq. Ces mesures laissent ouverte la possibilité d’un plafond commun.

## Ce qui a débloqué

- **Familles** — combinatoire, logique
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Pour le cas nº 16, ramener la recherche d’une petite affectation qui fixe la sortie à des calculs de satisfaisabilité en arité fixée.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Mesurer avec deux solveurs la taille minimale qui convient à tous les polymorphismes d’une arité donnée. — ancrage : « Mesure par deux solveurs SAT (CaDiCaL et Kissat) : la plus petite taille qui suffit à tous les polymorphismes vaut **3, 3, 4, 4, 5** aux arités 5, 6, 7, 8, 9. »
- **Hypothèse qui rend l’outil applicable** — Le calcul porte sur les polymorphismes pliés et idempotents du couple précis du cas nº 16. — ancrage : « Le couple : A = {00111, 01011, 01100, 01101, 10001, 10010}, cible OU₅, polymorphismes pliés et idempotents. »
- **Forme d’obstacle levé** — Il fallait comparer le nombre minimal d’entrées à fixer d’une arité à l’autre dans la plage mesurée. — ancrage : « Elle coïncide avec la moitié de l’arité, arrondie au-dessus. »
- **Ce que l’outil ne donne pas** — Les réponses négatives aux arités testées ne sont pas accompagnées d’une réfutation vérifiée. Ces mesures ne tranchent pas l’existence d’une borne uniforme.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Pourquoi cette veille

Le cycle suivant de la série sur les symétries des contraintes vise la frontière des problèmes à promesse. Avant de l’ouvrir, il fallait savoir si un catalogue des petits cas existe déjà, pour ne pas le refaire. Le texte ci-dessous est celui du bibliothécaire, reproduit tel quel.


Recherche arrêtée au **29 novembre 2026**. On considère la décision et on note \(M=\mathrm{Pol}(A,B)\) le minion des homomorphismes \(A^n\to B\), toutes arités confondues. [Barto, Bulín, Krokhin et Opršal, *Algebraic Approach to Promise Constraint Satisfaction*, 2021](https://doi.org/10.1145/3457606).

## Classifications complètes · 1. Classifications complètes

**Établi.**

- **Symétrique avec négations** (\(\ne\) disponible des deux côtés). Le problème est dans P si \(M\) contient, en toute arité impaire, les majorités, les parités ou les seuils alternés, éventuellement complémentés en sortie. Sinon il est NP-dur. [Brakensiek et Guruswami, *Promise Constraint Satisfaction: Algebraic Structure and a Symmetric Boolean Dichotomy*, 2021, th. 2.16](https://doi.org/10.1137/19M128212X).
- **Symétrique sans imposer les négations.** Le cas polynomial correspond à une constante ou à une famille entière ET, OU, parité impaire, seuil alterné ou seuil de proportion rationnelle \(q\in(0,1)\), compléments en sortie compris. Le seuil \(q\) porte sur les arités \(n\) où \(nq\notin\mathbb Z\). Sinon, NP-dureté. [Ficak, Kozik, Olšák et Stankiewicz, *Dichotomy for Symmetric Boolean PCSPs*, 2019, th. 1](https://doi.org/10.4230/LIPIcs.ICALP.2019.57).
- **Ordonné** (\(\le\) commun). Si \(M\) admet des polymorphismes dont la valeur de Shapley maximale est arbitrairement petite, le problème est dans P. Sinon, la NP-dureté est démontrée sous la conjecture *Rich 2-to-1*. Voir §5 pour l’annonce inconditionnelle. [Brakensiek, Guruswami et Sandeep, *Conditional Dichotomy of Boolean Ordered Promise CSPs*, 2021](https://doi.org/10.4230/LIPIcs.ICALP.2021.37).
- **Une relation.** Si \(A\) impose exactement \(t\) uns parmi \(k\), avec \(1\le t<k\) et \(k\ge3\), toute cible booléenne compatible \(T\) donne P lorsque \(T=\mathrm{NAE}\) (« pas tous égaux ») ou que \(\mathrm{CSP}(T)\) est polynomial, et NP-dureté sinon. Plus généralement, si \(A\) est symétrique, remplacer chaque relation de \(B\) par sa plus grande sous-relation symétrique conserve la complexité. [Brandts et Živný, *Beyond PCSP(1-in-3, NAE)*, 2022, th. 13 et prop. 16](https://doi.org/10.1016/j.ic.2022.104954).

**Ouvert.** Théorème général pour une relation arbitraire d’arité quelconque, **non trouvé**. [Austrin, Håstad et Martinsson, *On the Usefulness of Promises*, 2025–2026](https://doi.org/10.1137/1.9781611978971.228).

## 2. Catalogues de petits gabarits

**Établi.** Pour la cible OU, avec négations et constantes imposables, l’énumération donne, à équivalence près, **33 cas polynomiaux et 6 NP-durs en arité 3**, puis **956 et 1 035 en arité 4**. Les auteurs laissent 189 cas en arité 5. Leur classement de l’« utilité » répond à une question distincte, l’existence d’au moins une cible non triviale traitable pour \(A\). [Austrin, Håstad et Martinsson, 2025, tables 1–2 et annexe B](https://www.csc.kth.se/~johanh/AHMPCSP.pdf).

**Ouvert.** Catalogue exhaustif des couples à une ou deux relations d’arité ≤3 ou ≤4, **non trouvé**. La plus petite arité explicitement indécise repérée est **4**. Sans négations, Daoud tranche les douze classes ternaires pour l’utilité et laisse **six classes quaternaires sur 553**. L’utilité équivaut ici à la traitabilité contre NAE. [Daoud, *Promise-usefulness without Negations*, 2026, résumé](https://www.essays.se/essay/fcbca25e1f/) · [Austrin, Håstad et Martinsson, 2025, rem. 3.3](https://www.csc.kth.se/~johanh/AHMPCSP.pdf).

## 3. Algorithmes et dureté

**Établi.** BLP se caractérise par la présence de polymorphismes symétriques de toute arité, AIP par des polymorphismes alternants de toute arité impaire, et BLP+AIP par la symétrie dans deux blocs de tailles \(m,m+1\) pour tout \(m\ge1\). CLAP et les hiérarchies de Sherali–Adams, d’IP affine, de sommes de carrés et de BLP+AIP fournissent d’autres tests. [Brakensiek, Guruswami, Wrochna et Živný, *The Power of the Combined Basic Linear Programming and Affine Relaxation for Promise Constraint Satisfaction Problems*, 2020](https://doi.org/10.1137/20M1312745) · [Ciardo et Živný, *CLAP: A New Algorithm for Promise CSPs*, 2023](https://doi.org/10.1137/22M1476435) et [*Hierarchies of Minion Tests for PCSPs through Tensors*, 2022](https://arxiv.org/abs/2207.02277).

L’arité essentielle uniformément bornée sans constante, ou l’absence de polymorphisme d’Olšák, suffit à la NP-dureté. Autre critère suffisant, chaque opération possède un petit *smug set* \(\{i:x_i=f(x)\}\), avec une borne uniforme sur le nombre d’ensembles disjoints. La topologie établit notamment la dureté de \(\mathrm{PCSP}(H,K_3)\) pour \(H\) non biparti 3-coloriable. [Barto et al., 2021](https://doi.org/10.1145/3457606) · [Brandts, Wrochna et Živný, *The Complexity of Promise SAT on Non-Boolean Domains*, 2020, cor. 12](https://doi.org/10.4230/LIPIcs.ICALP.2020.17) · [Krokhin, Opršal, Wrochna et Živný, *Topology and Adjunction in Promise Constraint Satisfaction*, 2023](https://doi.org/10.1137/20M1378223).

**Ouvert.** Gabarit booléen traitable échappant à BLP+AIP, **non trouvé**. Le gabarit booléen de minion \(ST\) est NP-dur et échappe au critère de choix en couches. Sa dureté relève du critère injectif. [Austrin et al., 2025, §1.2](https://www.csc.kth.se/~johanh/AHMPCSP.pdf) · [Banakh et Kozik, *Injective Hardness Condition for PCSPs*, 2024](https://arxiv.org/abs/2405.10774).

## 4. Logiciels

**Établi.** `pcsptools.polymorphisms(A,B,arity)` énumère les polymorphismes à arité fixée. Le logiciel teste aussi les identités de mineurs. Les tables de Promise-SAT disposent d’un vérificateur public. [Opršal, *pcsptools*, 2021](https://github.com/jakub-oprsal/pcsptools) · [Martinsson, *On-the-Usefulness-of-Promises*, 2025](https://github.com/bjorn-martinsson/On-the-Usefulness-of-Promises).

**Ouvert.** Logiciel déduisant de ces calculs le statut de tout gabarit booléen, **non trouvé**.

## 5. Résultats de 2024 à 2026

**Établi.** Le 17 mai 2024, Banakh et Kozik classent les minions de seuils linéaires selon le poids maximal normalisé. Le 30 septembre 2025, Michno obtient une dichotomie par régularité pour les seuils polynomiaux de degré borné à coefficients positifs ou nuls. [Banakh et Kozik, 2024, th. 3.2](https://arxiv.org/pdf/2405.10774) · [Michno, *On Boolean PCSPs with Polynomial Threshold Polymorphisms*, 2025](https://arxiv.org/abs/2509.26248).

Le 24 avril 2026, Banakh et Michno étendent les critères d’influence et de seuil abrupt. Le **26 novembre 2026**, une prépublication annonce la dichotomie inconditionnelle **BLP+AIP ou NP-dureté** lorsque chaque polymorphisme est monotone en chaque variable, avec un sens propre à celle-ci (*unate*). Cela couvre le cas ordonné. [Banakh et Michno, *Boolean PCSPs through the Lens of Fourier Analysis*, 2026](https://arxiv.org/abs/2604.22742v2) · [Brakensiek, Guruswami, Kozik et Ren, *Approximate Coloring Is a Promise CSP*, 2026, th. 2.6](https://hexagonmath.org/2611.01095v1).

**Ouvert.** Les auteurs indiquent que certaines démonstrations attendent vérification. [Brakensiek et al., 2026, déclaration de provenance](https://hexagonmath.org/2611.01095v1).

## Complément du 29 novembre 2026

Le cycle CYC-0078 a traité un couple précis sans négations, (R, NAE₄) avec R = {0001, 0010, 0100, 1000, 0011} : il le classe NP-dur par un lemme de forçage et le critère de choix borné. Voir la [[2 - Constatations du laboratoire/2026-11-29-un-couple-a-promesse-classe-difficile|fiche du résultat]]. Sa place parmi les six classes ouvertes de Daoud reste à confirmer sur le texte du mémoire.

### Reconnaissance du cas nº 16 d’Austrin, Håstad et Martinsson

Le couple : A = {00111, 01011, 01100, 01101, 10001, 10010}, cible OU₅, polymorphismes pliés et idempotents. Leur théorème 2.15 donne la NP-dureté si une affectation partielle de taille bornée, la même borne à toute arité, fixe la valeur de chaque polymorphisme.

Mesure par deux solveurs SAT (CaDiCaL et Kissat) : la plus petite taille qui suffit à tous les polymorphismes vaut **3, 3, 4, 4, 5** aux arités 5, 6, 7, 8, 9. Elle coïncide avec la moitié de l’arité, arrondie au-dessus. [Relevé](../../../laboratoire/07_EXPERIMENTS/promesses/cas16-resultats.txt) · [programme](../../../laboratoire/07_EXPERIMENTS/promesses/cas16_sat.py).

`[Inférence]` : la taille semble croître avec l’arité, donc ce critère ne s’appliquerait pas tel quel à ce cas. Cinq arités ne prouvent pas la croissance, et un autre critère de dureté reste possible. Aucun cycle n’a été ouvert ; les réponses négatives reposent sur les solveurs, sans preuve d’insatisfaisabilité vérifiée.

## Vérifications manquantes

- Tables de vérité des six prédicats de Daoud et minimalité absolue parmi les gabarits à deux relations.
- Exemple booléen NP-dur échappant à tous les critères actuels.
- Publications du 30 novembre 2026, date postérieure à la recherche.

## Autres questions

**Qu’est-ce qui a changé en 2026 ?** Une prépublication du 26 novembre 2026 annonce une dichotomie quand tous les polymorphismes sont monotones en chaque variable ; ses auteurs signalent que certaines démonstrations attendent vérification.

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|Quelle transformation du problème choisir ? État de l’art de quatre pistes]] (précise l’état des catalogues de petits gabarits et les cas laissés ouverts annoncés dans)

## Liens Obsidian

- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-problemes-a-promesse-booleens-etat-de-l-art.md`](../../../fiches/2026-11-29-problemes-a-promesse-booleens-etat-de-l-art.md)
