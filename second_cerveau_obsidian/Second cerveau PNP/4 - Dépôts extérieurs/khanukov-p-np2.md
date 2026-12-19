---
aliases:
  - "Ce que formalise le dépôt `khanukov/p-np2`"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/khanukov-p-np2/README.md"
---

# Ce que formalise le dépôt `khanukov/p-np2`

Statut — Théorème conditionnel formalisé en Lean, borne de circuits R ouverte  
Relevé — 2026-11-27  
Mots-clés — khanukov, p-np2, Lean, MCSP, complexité des circuits, P/poly  
Concepts — verification, modele, uniforme, borne, meta
Repasse — 2026-12-02, GPT (repasse complète, lot 9)

## Questions et réponses

**Comment transformer la difficulté de retrouver une formule à partir de sa table en une difficulté de répondre par oui ou par non ?** On demande si le début d’un code de formule peut encore être complété. Si de petits circuits savaient répondre à cette question, ils permettraient, sur toute table promise, de choisir les bits un à un jusqu’à obtenir une formule correcte.

**Quelle hypothèse R porte la séparation conditionnelle du dépôt khanukov/p-np2 ?** Il existe un k tel que, pour tout degré d, toute famille de circuits non uniformes bornés par N^d+d par bit de sortie doit échouer à reconstruire une formule de taille au plus n^k+k sur au moins une table promise de longueur N = 2ⁿ.

**Pourquoi un bit décidant l’existence d’une petite formule ne résout-il pas la tâche de reconstruction ?** Le solveur doit produire tous les bits d’un code de formule correcte. À n = 2, k = 1, la table du ET respecte le seuil de trois nœuds et demande un témoin codé sur 18 bits. Le théorème prend la difficulté de reconstruction en hypothèse.

## En mots simples

On reçoit la liste complète des valeurs d’une fonction avec la garantie qu’une petite formule les reproduit toutes. Pour retrouver cette formule, on peut essayer de prolonger le début de son code d’un chiffre à la fois. Si le choix essayé empêche toute solution, l’autre choix conserve au moins une formule possible. De petits circuits capables de répondre à chacune de ces questions permettraient ainsi de produire le code entier. Pour conclure à une séparation, il reste à prouver que de petits circuits échouent à produire ce code sur au moins une table promise.

## Ce qui a débloqué

- **Familles** — réduction, construction
- **Sphère de départ** — complexité et algorithmes (recherche d’une formule sur une table promise)
- **Sphère d’accueil** — complexité et algorithmes (décision sur les préfixes des codes de formules)
- **Outil** — tester si le préfixe suivi du bit un possède encore un prolongement valide pour déterminer le bit suivant — ancrage : « Si de petits DAG décidaient $L_k$, on pourrait leur demander si le préfixe courant prolongé par 1 admet encore un témoin. »
- **Hypothèse qui rend l’outil applicable** — la séparation exige un seuil de formule fixé pour lequel aucun degré polynomial par bit de sortie ne suffit à reconstruire un témoin correct sur toutes les tables promises — ancrage : « R affirme qu’il existe **un même** $k$ tel que, **pour tout** degré naturel $d$, aucun solveur correct sur toutes les tables promises à toutes les longueurs ne respecte la borne $N^d+d$ pour **chacun** de ses circuits de sortie. »
- **Forme d’obstacle levé** — il fallait produire tous les bits d’un même témoin alors que chaque réponse sur un préfixe ne donne qu’un choix entre deux valeurs — ancrage : « Sur une table promise, on conserve 1 si la réponse est positive, et 0 sinon. À la fin, le code entier est un témoin. »
- **Ce que l’outil ne donne pas** — la séparation du modèle reste conditionnelle à la borne de reconstruction R.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

La fiche porte sur la révision `88f8c84` du 9 novembre 2026. [Révision étudiée](https://github.com/khanukov/p-np2/commit/88f8c84eb0026a2f991640a7cc45c337ee2251c0) · [Contrôles et sources](../../../fiches/khanukov-p-np2/CONTROLES.md)

**[Dépôt] Le résultat central est conditionnel.** Si une certaine tâche de reconstruction de formules booléennes résiste à toute famille de circuits de taille polynomiale, alors il existe un langage que le modèle du dépôt sait vérifier en temps polynomial avec certificat, mais qu’aucune famille de circuits DAG de taille polynomiale ne décide. Ce même langage échappe aussi aux machines déterministes polynomiales du modèle. Le dépôt nomme l’hypothèse **R**, la déclare ouverte et la prend en argument de son théorème `close`. La question du millénaire reste ouverte. [Présentation du dépôt][entree] · [Signature de `close`][close] · [Statut officiel du problème](https://www.claymath.org/millennium/p-vs-np/)

## Quel objet faut-il reconstruire ?

**[Dépôt]** L’entrée est la table complète d’une fonction à $n$ variables, soit $N=2^n$ bits. Le seuil $T=n^k+k$ est fixé par un entier naturel $k$. La promesse assure qu’une formule d’au plus $T$ nœuds calcule toute la table. La tâche consiste à produire le code d’une formule qui convient. Le solveur est libre de sa sortie hors promesse. [Seuil][seuil] · [Promesse sur la table][promesse] · [Relation de vérification][relation] · [Condition de correction][solveur]

| Objet | Définition dans le dépôt |
| --- | --- |
| **Formule à retrouver** | C’est un arbre. Une variable ou une constante vaut un nœud. Une porte NON, ET ou OU ajoute un nœud à ses sous-arbres. Deux occurrences identiques sont comptées deux fois. [Constructeurs et taille][arbre] |
| **Code du témoin** | Il occupe $W=(\operatorname{bitLength}(n)+4)T$ bits. Pour $n>0$, $\operatorname{bitLength}(n)$ est le nombre de chiffres de son écriture binaire. Il vaut zéro pour $n=0$. Le décodeur lit un arbre complet et ignore la fin inutilisée. La relation vérifie aussi la taille et l’accord avec toute la table. [Codage][largeur] · [Relation][relation] |
| **Circuits du solveur** | À chaque $n$ et à chaque position du code correspond un circuit booléen à $N$ entrées. C’est un graphe orienté acyclique (DAG) dont plusieurs portes peuvent réutiliser un même résultat. Sa taille est le nombre de portes plus un pour la sortie. Aucune génération uniforme de la famille n’est exigée. [Structure des DAG][convention] · [Famille de sortie][solveur] |

**[Inférence — exemple]** Prenons $n=2$ et $k=1$. La table du ET comporte quatre bits. La formule $x_1\land x_2$ a trois nœuds et respecte exactement le seuil $T=3$. Sur cette table, la famille de circuits doit produire un code valide de $(2+4)\times3=18$ bits. Un seul bit annonçant l’existence de la formule ne suffit pas à la reconstruire. [Taille de l’arbre][arbre] · [Largeur du code][largeur]

## Que dit exactement R ?

**[Dépôt]** R affirme qu’il existe **un même** $k$ tel que, **pour tout** degré naturel $d$, aucun solveur correct sur toutes les tables promises à toutes les longueurs ne respecte la borne $N^d+d$ pour **chacun** de ses circuits de sortie. Le solveur désigne ici toute la famille de circuits. Le degré mesure la croissance en fonction de la longueur de la **table entière**. Les quantificateurs incluent zéro. [Définition Lean de R][r] · [Taille et correction du solveur][solveur]

**[Dépôt]** Une formulation équivalente précise où chercher une obstruction. Une fois $k$ choisi, pour chaque $d$ il doit exister une longueur $n$ où **tout** choix de circuits de sortie respectant la borne échoue sur **au moins une** table promise. Cette table peut dépendre des circuits choisis. Échouer signifie que leur sortie commune ne représente **aucun** témoin valide pour cette table. [Ordre des quantificateurs][longueur] · [Contre-exemple requis][echec] · [Preuve de l’équivalence][equi]

## Pourquoi R suffirait-elle ?

**[Dépôt]** Le langage $L_k$ de la conclusion porte sur les **préfixes de témoins**. Une requête canonique fournit la table et les premiers bits d’un code. Elle demande si ces bits peuvent être complétés en une formule valide. Au niveau des définitions, pour tout mot physique $y$ de longueur $m$, $L_k(y)$ vaut vrai si et seulement s’il existe un certificat $w$ de longueur $m+1$ tel que le test de contenu accepte leur concaténation. Le test détermine la fenêtre de requête à partir de l’en-tête lu. Cette précision compte pour les longueurs non canoniques. [Format d’une requête][format] · [Définition sur tous les mots][total] · [Lecture du certificat][physique]

1. **[Dépôt] Vérifier.** Pour chaque $k$, le dépôt fournit un vérificateur polynomial de $L_k$, indépendamment de R. Le modèle `Ordinary` fixe la machine, son alphabet de six symboles et ses exposants avant les entrées. Il borne la longueur du témoin en fonction de l’entrée initiale et le temps de vérification en fonction de la longueur de la paire encodée. [Théorème d’appartenance à NP][np] · [Définitions du modèle][verif]
2. **[Dépôt] Reconstruire.** Si de petits DAG décidaient $L_k$, on pourrait leur demander si le préfixe courant prolongé par 1 admet encore un témoin. Sur une table promise, on conserve 1 si la réponse est positive, et 0 sinon. À la fin, le code entier est un témoin. Le dépôt borne la taille des circuits obtenus. Pour le $k$ de R, cette construction contredirait précisément l’exclusion des solveurs polynomiaux. [Choix du bit suivant][bit] · [Transfert avec la croissance du codage][transfert]
3. **[Dépôt] Séparer.** Tout langage de la classe `Ordinary.UniformP` peut être décidé par une famille de DAG de taille polynomiale. Sous R, le **même** $L_k$ appartient donc à `Ordinary.UniformNP`, se trouve hors de `PpolyDAG` et hors de `Ordinary.UniformP`. [Simulation][simulation] · [Composition finale][fin]

## Quelles pistes faut-il distinguer ?

- **[Dépôt] `pnp3` et la formule câblée.** Cette voie historique porte sur des tables partielles et cherche à amplifier une borne restreinte. Un ancien énoncé exigeait une borne sur le support des formules, c’est-à-dire sur les variables qui apparaissent dans leur écriture. Pour une longueur fixée, le dépôt construit une formule qui contient toute la table de réponses du langage. La famille renvoie faux à toutes les autres longueurs. La formule peut être immense, mais sa taille à cette longueur est une constante que la borne polynomiale de la famille peut absorber. Le code en déduit `False` de l’ancien énoncé. Avec `fixedParams` seul, les paramètres sont imposés avant le choix de la formule. L’attaque connue les ajustait à chaque formule et ne se transpose donc pas directement. La borne à paramètres fixés reste sans preuve. Si on lui ajoute `uniformProvenance` pour toutes les formules, cette conjonction redonne l’ancien énoncé et le dépôt en déduit `False`. [Piste historique][pistes] · [Support syntaxique][support] · [Famille explicite][cable] · [Contradiction][contradiction] · [Statut de la variante][param] · [Réfutation de la conjonction][conj]
- **[Dépôt] `pnp4` et les deux anciennes hypothèses.** Le théorème historique `NP_not_subset_PpolyDAG_treePolyCT` demande une borne de recherche **et** un témoin d’appartenance à NP pour son interface. La voie autonome `conditional_separation` fournit séparément l’appartenance à `Ordinary.UniformNP` de son langage et demande seulement R. Les travaux sur les circuits restreints, dont $\mathrm{AC}^0[p]$, ont une portée distincte de l’exclusion des DAG généraux. [Deux arguments Lean][legacy] · [Périmètre du paquet autonome][diff] · [Circuits restreints][ac]

  **[Contrôle de lecture]** Sur cette piste secondaire, le placement d’une parenthèse change la borne attribuée au théorème 2 de CKLM. [Vérification du théorème 2 de CKLM](../../../fiches/khanukov-p-np2/CONTROLES.md#une-formule-presque-quadratique-dans-pnp4)

- **[Dépôt] `research/solver_to_dag`.** À partir d’un solveur supposé, ce travail construit un DAG qui décide, pour toute table, si elle possède une petite formule. Avec $k$ et $d$ fixés, il existe un degré $e$ dépendant seulement de ces deux paramètres tel que le DAG obtenu ait taille au plus $N^e+e$, à chaque longueur et pour tout solveur respectant la borne. Sur une table hors promesse, aucun code ne passe la vérification. Une borne superpolynomiale pour **ce problème de décision** suffirait donc à établir R. Cette seconde borne reste elle-même une hypothèse. Le langage de décision ici et le langage de préfixes $L_k$ jouent des rôles différents. [Construction][other] · [Dépendance du degré][deg] · [Borne de décision exacte][lb] · [Implication vers R][implique]
- **[Dépôt, expérience rapportée] `research/idea_lean_pilot`.** Les deux essais de recherche de preuve ont établi qu’à tout budget d’au moins deux correspond un circuit qui accepte toutes les entrées. Ils ont laissé deux énoncés au statut `UNKNOWN` sous leur budget d’appels, à savoir R et le renforcement selon lequel *tout* circuit respectant le budget accepte toute entrée. Une recherche de réfutation séparée a établi la négation de ce seul renforcement. Le témoin est le circuit constant faux, de taille deux, à zéro entrée. Le dépôt décrit une petite comparaison à ordre fixe et ne conclut pas à un gain de vitesse. [Témoin Lean][fixture] · [Résultats rapportés][pilot]

## Comment réexaminer le statut ?

**[Inférence]** Commencer par l’argument `hR` de `close`, dérouler la définition de R, puis relire les quantificateurs et la mesure de taille. Une avancée décisive pour cette voie serait une déclaration Lean **fermée** du type exact `ConditionalSeparation.OpenProblem.R` dont les dépendances passent l’audit. Une équivalence avec une autre obligation ouverte, une preuve limitée à un degré ou quelques calculs finis laissent cet argument à fournir. Le dépôt indique que l’équivalence de ses modèles avec les formulations usuelles de P et NP dans les manuels reste à établir indépendamment. Sa note bibliographique relève des différences de promesse, de paramètres et de modèle qui restent à justifier avant d’appliquer un résultat publié. [Contrôle d’une preuve candidate][workshop] · [Portée du modèle][modeles] · [Comparaison avec la littérature par le dépôt][biblio]

**[Dépôt]** Le paquet autonome prescrit Lean `4.22.0-rc2` et fige ses dépendances dans un manifeste. L’annexe consigne les vérifications effectuées pour cette fiche. [Procédure du paquet][tech] · [Contrôles et sources](../../../fiches/khanukov-p-np2/CONTROLES.md)

[support]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/pnp3/Complexity/Interfaces.lean#L98-L104
[promesse]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/core/Pnp4/Frontier/SearchMCSPConcreteTargets.lean#L107-L122
[close]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/ConditionalSeparation/Conditional.lean#L7-L16
[entree]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/README.md#L5-L19
[modeles]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/PROOF_MAP.md#L196-L207
[seuil]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/core/Pnp4/Frontier/ContractExpansion/ThresholdGrowth.lean#L35-L36
[arbre]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/core/Models/Model_PartialMCSP.lean#L42-L56
[relation]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/core/Pnp4/Frontier/SearchMCSPConcreteTargets.lean#L61-L70
[largeur]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/PROOF_MAP.md#L78-L90
[convention]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/core/Complexity/Interfaces.lean#L181-L195
[solveur]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/core/Pnp4/Frontier/SearchMCSPMagnification.lean#L57-L67
[r]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/ConditionalSeparation/OpenProblem.lean#L12-L19
[longueur]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/research/lengthwise_search/Attempt/RNormalForm.lean#L17-L26
[equi]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/research/lengthwise_search/Attempt/RNormalForm.lean#L34-L43
[echec]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/research/lengthwise_search/Attempt/Lengthwise.lean#L23-L32
[format]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/PROOF_MAP.md#L135-L147
[total]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/core/Pnp4/Frontier/ContractExpansion/ContentPrefixExtension.lean#L170-L182
[physique]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/PROOF_MAP.md#L151-L167
[np]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/core/FullFinalClosure/Surface.lean#L154-L162
[verif]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/core/UniformClassBridgeClosure/Model.lean#L20-L40
[bit]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/core/Pnp4/Frontier/ContractExpansion/ContentPrefixExtensionTransfer.lean#L64-L79
[transfert]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/core/Pnp4/Frontier/ContractExpansion/SingleResearchGap.lean#L22-L30
[simulation]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/core/UniformClassBridgeClosure/OrdinaryPpolyDAG.lean#L10-L22
[fin]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/core/Pnp4/Frontier/ContractExpansion/SingleResearchGapFinal.lean#L24-L28
[pistes]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/README.md#L40-L55
[cable]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/pnp3/Tests/FormulaSupportBoundsFalsifiabilityProbe.lean#L218-L233
[contradiction]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/pnp3/Tests/FormulaSupportBoundsFalsifiabilityProbe.lean#L280-L292
[param]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/README.md#L124-L139
[conj]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/pnp3/Tests/FormulaSupportBoundsFalsifiabilityProbe.lean#L546-L550
[deg]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/research/solver_to_dag/Attempt/Codec.lean#L306-L313
[fixture]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/research/idea_lean_pilot/Fixtures.lean#L17-L28
[legacy]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/pnp4/Pnp4/Frontier/ContractExpansion/ContentConsolidatedSource.lean#L87-L95
[diff]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/README.md#L22-L33
[ac]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/pnp4/README.md#L35-L48
[other]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/research/solver_to_dag/README.md#L12-L16
[lb]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/research/solver_to_dag/Attempt/LowerBound.lean#L8-L19
[implique]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/research/solver_to_dag/Attempt/LowerBound.lean#L21-L36
[pilot]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/research/idea_lean_pilot/README.md#L115-L125
[workshop]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/README.md#L83-L99
[tech]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/README.md#L18-L33
[biblio]: https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/PROOF_MAP.md#L209-L216

## Liaisons

- s'appuie sur : [[1 - Fiches de fond/18-audit-formel|Ce que la vérification de la preuve de Riemann apprend à un projet sur SAT]] (applique la lecture du type exact d’un théorème expliquée dans)
- s'appuie sur : [[1 - Fiches de fond/05-circuits|Combien de portes faut-il à une fonction explicite ?]] (emploie pour ses solveurs le partage de sorties décrit dans)
- compare : [[4 - Dépôts extérieurs/DominicBreuker-p_versus_np|DominicBreuker/p_versus_np — Que démontre la piste des circuits ?]] (laisse à démontrer une hypothèse de borne sur les circuits, alors qu’un circuit constant réfute l’axiome de)

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Fiche d'origine, qui fait foi : [`fiches/khanukov-p-np2/README.md`](../../../fiches/khanukov-p-np2/README.md)
