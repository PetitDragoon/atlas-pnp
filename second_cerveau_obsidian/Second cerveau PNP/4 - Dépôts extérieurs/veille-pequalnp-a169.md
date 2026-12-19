---
aliases:
  - "Représenter une relation visible par les couvertures minimums d’un graphe"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/veille-pequalnp-a169/README.md"
---

# Représenter une relation visible par les couvertures minimums d’un graphe

Statut — Veille sur A-169 et L-lib-1501. Énoncé et preuve Lean lus, deux relations du laboratoire testées exhaustivement.  
Relevé — 2026-11-28  
Mots-clés — pequalnp.com, A-169, L-lib-1501, couverture minimum de sommets, graphe biparti, degré trois, inversion de bits, fermeture par union et intersection, réglages autorisés, table de mots, ports visibles, projection existentielle, couplage  
Concepts — modele, compression, recollement, frontiere_arbres, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 10)

## Questions et réponses

**Comment savoir, avant de tracer la moindre arête, si les couvertures minimums d’un graphe biparti de degré au plus trois pourront représenter ma liste de mots binaires sans omission ni doublon ?** La liste doit contenir au moins un mot. Il faut et il suffit de pouvoir inverser les mêmes positions dans tous les mots de sorte que, pour toute paire, l’intersection et l’union des positions actives donnent encore des mots de la liste.

**Quelles relations de ports sont en bijection avec les couvertures minimums d’un graphe biparti de degré au plus trois ?** Le théorème exige une famille non vide et un masque fixe qui, appliqué à tous ses mots, la rend fermée à la fois par intersection et par union. Il garantit alors au plus $4k^2+5k$ sommets pour $k$ bits et une paire de ports complémentaires par bit.

**Les choix visibles déduits d’un fichier de clauses admettent-ils toujours ce réseau ?** Les dix ports du bouquet d’arbres l’admettent après échange d’un bit sur deux. Pour le bloc à trois ports dont une garde désactive une égalité, chaque inversion laisse une combinaison manquante. La relation peut être connue exactement et échouer au test de représentation.

## En mots simples

On veut relier des points de façon que les choix autorisés correspondent un à un aux plus petites sélections de points qui touchent tous les liens. Chaque point peut avoir au plus trois voisins. On peut inverser le sens de certains interrupteurs, à condition de choisir les mêmes pour toute la liste. Pour deux choix autorisés, garder les interrupteurs allumés dans les deux doit encore donner un choix autorisé, tout comme garder ceux qui sont allumés dans au moins un des deux. Si la liste contient au moins un choix et passe ces deux tests pour chaque paire, on peut répartir les liens d’un interrupteur entre plusieurs copies qui prennent toujours la même valeur.

## Ce qui a débloqué

- **Familles** — transformation, construction
- **Sphère de départ** — combinatoire et graphes (familles de mots binaires)
- **Transformation** — Après inversion des mêmes positions dans tous les mots, traduire les positions constantes et les implications entre positions en contraintes sur les sommets d’une couverture minimum.
- **Sphère d’accueil** — combinatoire et graphes (couvertures de sommets des graphes bipartis)
- **Outil** — Les positions constantes et les implications entre deux positions décrivent exactement les mots de la famille recodée — ancrage : « Une fois $F$ non vide et fermée, les positions constantes et toutes les implications $i\Rightarrow j$ valables dans $F$ suffisent à retrouver exactement ses mots. »
- **Hypothèse qui rend l’outil applicable** — La famille est non vide et un même choix de positions à inverser la rend fermée par les deux opérations — ancrage : « Le théorème exige une famille non vide et un masque fixe qui, appliqué à tous ses mots, la rend fermée à la fois par intersection et par union. »
- **Forme d’obstacle levé** — Il fallait répartir les liens imposés par plusieurs implications tout en gardant une seule valeur pour chaque bit — ancrage : « Les copies d’un même bit sont synchronisées sur un cercle et répartissent les incidences des implications. »
- **Ce que l’outil ne donne pas** — La borne sur le nombre de sommets laisse ouvert le coût du passage d’un fichier de clauses avec des variables privées à la liste des mots visibles.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre la source

L’étude publique d’Open Goat présente une classification formalisée par li-zhixuan. Un mot se lit sur les ports vrais d’une couverture touchant toutes les arêtes avec le plus petit nombre de sommets possible. L’énoncé exige un graphe fini, simple, biparti, non pondéré. Les $2k$ ports sont distincts. Chaque optimum contient un seul des deux ports de chaque bit. Tout mot permis est lu, tout mot lu est permis, et deux optima qui donnent le même mot sont la même couverture, auxiliaires compris. Une couverture simplement minimale pour l’inclusion ne garantit pas l’optimalité requise. [Article A-169](https://pequalnp.com/article#A-169) · [Version figée de l’article](https://data.pequalnp.com/data/article/A-169.d1f02cc7b2bd.json) · [Énoncé L-lib-1501](https://pequalnp.com/lemma#L-lib-1501)

**Du graphe vers les mots.** Il existe au moins une couverture minimum. De deux optima, on prend l’intersection sur une rive et l’union sur l’autre, puis l’inverse. Chaque arête est encore couverte dans les deux résultats, et leurs cardinaux somment à deux fois l’optimum. Les deux sont donc optimaux. Le masque est l’ensemble des bits dont les ports vrais sont sur une rive fixée. La fermeture s’applique ainsi à tout couple. Cette partie de la preuve utilise seulement la bipartition et l’image exacte de tous les optima sur les ports vrais. [Preuve, `necessity`](https://github.com/open-goat/pequalnp-proofs/blob/61d1eb5380982b19f9647e07b55b8de74e11243a/lean/PEqualNP/Outside/L_lib_1501.lean#L115-L167)

**Des mots vers le graphe.** Pour le masque $P$, former $F=\{X\mathbin{\triangle}P:X\in R\}$. Une fois $F$ non vide et fermée, les positions constantes et toutes les implications $i\Rightarrow j$ valables dans $F$ suffisent à retrouver exactement ses mots. En particulier, pour un bit $i$ parfois allumé, l’intersection des mots qui l’allument appartient encore à $F$ et donne les bits forcés avec lui. Les unions de ces mots élémentaires et du socle commun permettent de reconstruire chaque réglage satisfaisant les constantes et les implications. Les paires de sommets appariés codent les valeurs. Les copies d’un même bit sont synchronisées sur un cercle et répartissent les incidences des implications. Une couverture optimale est entièrement déterminée par le choix d’un mot. Le graphe construit a un degré d’au plus trois et au plus $4k^2+5k$ sommets. [Reconstruction des mots](https://github.com/open-goat/pequalnp-proofs/blob/61d1eb5380982b19f9647e07b55b8de74e11243a/lean/PEqualNP/Outside/L_lib_1501.lean#L67-L94) · [Construction, injectivité et réciproque](https://github.com/open-goat/pequalnp-proofs/blob/61d1eb5380982b19f9647e07b55b8de74e11243a/lean/PEqualNP/Outside/L_lib_1501.lean#L437-L519)

## Travaux antérieurs employés

L’article A-169 et la preuve de L-lib-1501 ne citent aucune publication antérieure. La preuve établit dans le même fichier la reconstruction des mots et la correspondance avec les couvertures minimums. Le reçu indique que la liste des dépendances envers d’autres énoncés du projet est vide. [Article figé](https://data.pequalnp.com/data/article/A-169.d1f02cc7b2bd.json) · [Preuve à la révision citée](https://github.com/open-goat/pequalnp-proofs/blob/61d1eb5380982b19f9647e07b55b8de74e11243a/lean/PEqualNP/Outside/L_lib_1501.lean#L437-L519) · [Reçu du lemme](https://data.pequalnp.com/data/lemma/L-lib-1501.bc8ed321f2ae.json)

## CYC-0047 · Les 144 mots sur dix ports

J’ai relu les **567 clauses** du DIMACS archivé, donné les ports positifs $1,\dots,10$ au projecteur du cycle, puis évalué sa sortie sur les $2^{10}=1\,024$ mots. Il reste les neuf clauses $x_i\lor x_{i+1}$ pour $1\le i\le9$. Les **144** mots qui les satisfont sont les mots visibles prolongeables aux variables intérieures. Ce test reprend la projection locale sur le fichier. La comparaison à CaDiCaL pour chaque mot figure dans l’oracle d’origine. [DIMACS](../../../laboratoire/07_EXPERIMENTS/CYC-0047/arbres-r9-h5.cnf) · [Projecteur](../../../laboratoire/07_EXPERIMENTS/CYC-0047/projection.py) · [Oracle d’origine](../../../laboratoire/07_EXPERIMENTS/CYC-0047/oracle.json) · [[1 - Fiches de fond/65-projection-des-arbres-de-clauses|Fiche sur la projection des arbres]]

Les caractères sont ordonnés $x_1,\ldots,x_{10}$ de gauche à droite. J’ai inversé les positions paires avec le masque **0101010101**. Sur les $144\times145/2=10\,440$ couples non ordonnés avec répétition, **0** intersection et **0** union sont sorties de la relation transformée. En effet, chaque clause devient une implication du bit pair recodé vers son voisin impair, et toute implication est préservée par les deux opérations. La borne générale est ici de **450 sommets**.

On peut exhiber un graphe plus petit sur cette instance. Chaque port vrai $t_i$ est relié au port faux $f_i$. On relie aussi $t_i$ à $t_{i+1}$ pour chacune des neuf clauses. Le chemin des dix sommets vrais et ses dix feuilles forment un graphe biparti sur **20 sommets**, de degré maximum trois. Les dix arêtes disjointes $f_it_i$ obligent à choisir au moins dix sommets. À cardinal dix, choisir un sommet par paire couvre les neuf arêtes restantes exactement pour les mots autorisés. J’ai parcouru les $2^{20}$ sous-ensembles, écarté ceux de taille supérieure à dix, puis testé les 19 arêtes. Il restait **144 couvertures de cardinal dix donnant 144 lectures différentes**.

## CYC-0036 · Les huit masques de l’égalité gardée

J’ai relu le DIMACS à 12 ports, localisé le bloc de 871 clauses et utilisé la référence des huit réglages pour retrouver son support sur les ports $(1,2,3)$. L’équation $x_1\lor(x_2=x_3)$ autorise exactement **000, 011, 100, 101, 110, 111**. Ces six mots concernent le bloc avant de lui adjoindre le reste du fichier. [Instance originale](../../../laboratoire/07_EXPERIMENTS/CYC-0036/cycle-12-deux-egalites.cnf) · [Localisation et huit réglages](../../../laboratoire/07_EXPERIMENTS/CYC-0036/interface.py) · [[1 - Fiches de fond/61-binaires-et-tomographie-du-cycle-attache|Fiche sur le bloc à deux égalités]]

Pour chaque masque $m$, les colonnes $u,v$ contiennent deux mots autorisés **après** inversion par XOR avec $m$. Le mot produit n’appartient pas à cet ensemble recodé. La dernière colonne le relit dans les coordonnées d’origine, où seuls 001 et 010 sont interdits.

| Masque $m$ | $u$ | $v$ | Opération | Résultat absent | Après retour par XOR $m$ |
|---|---|---|---|---|---|
| 000 | 011 | 101 | intersection | 001 | 001 |
| 001 | 001 | 010 | intersection | 000 | 001 |
| 010 | 001 | 010 | intersection | 000 | 010 |
| 011 | 011 | 101 | intersection | 001 | 010 |
| 100 | 001 | 100 | union | 101 | 001 |
| 101 | 001 | 110 | union | 111 | 010 |
| 110 | 001 | 110 | union | 111 | 001 |
| 111 | 001 | 100 | union | 101 | 010 |

Le calcul essaie, pour chaque masque, les 21 paires non ordonnées avec répétition parmi les six mots recodés et les deux opérations bit à bit. Les huit échecs excluent la représentation garantie par le théorème. Ils n’empêchent ni la formule de décrire la relation, ni le décideur du cycle de la reconnaître.

## Décision sur une relation et acquisition depuis le DIMACS

Si la table $R$ est connue, tester sa non-vacuité, énumérer les $2^k$ masques, puis chercher un masque qui ferme toutes les paires, donne une décision finie exacte. Pour construire le graphe, on peut alors calculer les bits constants et les implications sur la famille orientée. Si l’entrée est un DIMACS avec des variables privées et des ports désignés, une affectation visible n’est admissible que si elle se prolonge en un modèle. Il faut donc obtenir cette relation, ou établir la fermeture et les implications sans l’énumérer. En l’absence même d’une désignation des ports et de leur ordre, la projection visée doit aussi être précisée. Le cycle 47 sait projeter sa forêt et le cycle 36 sait localiser et interroger son bloc. L’existence d’un graphe quadratique en $k$ n’évalue pas le coût d’une telle extraction sur un DIMACS arbitraire. [Hypothèses du cycle 47](../../../laboratoire/01_PROBLEM/cycle-0047/spec.md) · [Hypothèses du cycle 36](../../../laboratoire/01_PROBLEM/cycle-0036/spec.md)

## Portée de la vérification

J’ai lu l’article, le reçu, la déclaration Lean finale et les arguments `recoverWord`, `necessity`, `sufficient` et `equivalence`. L’empreinte SHA-256 des octets de la preuve à la révision `61d1eb5380982b19f9647e07b55b8de74e11243a` est `33018b87f41df88969db0a69500c5dd2ae5a75e8cbe005096f17b2854e34b7cb`, identique au reçu `checked` du projet. Sa chaîne prescrit Lean 4.36.0 et le module importe `PEqualNP.Defs`. Le noyau disponible dans ce laboratoire est en 4.24.0. Aucune recompilation locale de cette preuve. Aux deux tests privés s’ajoute l’énumération des seize sous-ensembles d’un graphe sur quatre sommets pour le réglage à deux interrupteurs de l’article. [Déclaration finale](https://github.com/open-goat/pequalnp-proofs/blob/61d1eb5380982b19f9647e07b55b8de74e11243a/lean/PEqualNP/Outside/L_lib_1501.lean#L524-L559) · [Version de Lean](https://github.com/open-goat/pequalnp-proofs/blob/61d1eb5380982b19f9647e07b55b8de74e11243a/lean/lean-toolchain) · [Reçu public](https://data.pequalnp.com/data/lemma/L-lib-1501.bc8ed321f2ae.json)

## Autres questions

**J’ai une liste de réglages possibles. Puis-je dessiner un petit réseau où chacun se lit d’une seule manière en touchant tous les liens au moindre coût ?** Essaie d’échanger les valeurs de certaines positions, de la même façon pour toute la liste. Pour chaque paire de réglages, garde d’abord les positions actives dans les deux, puis celles actives dans l’un au moins. Si un même étiquetage réussit les deux tests pour toute paire et que la liste contient un mot, le réseau existe.

## Liaisons

- éprouve : [[1 - Fiches de fond/65-projection-des-arbres-de-clauses|Quand un arbre de clauses se résume-t-il à une clause de frontière ?]] (éprouve le critère de représentation sur la forêt du cycle 47 : après le masque 0101010101, les 144 mots visibles sont fermés par union et intersection, et un graphe biparti de 20 sommets les représente exactement, dans)
- éprouve : [[1 - Fiches de fond/61-binaires-et-tomographie-du-cycle-attache|Retrouver trois ports par les binaires et projeter la relation du cycle attaché]] (éprouve le critère de représentation sur le bloc attaché : la relation x₁ ∨ (x₂ = x₃) échoue pour chacun des huit masques, donc aucun graphe de couvertures minimums ne la représente, dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Décider la compatibilité de plusieurs relations sur des états partagés|Décider la compatibilité de plusieurs relations sur des états partagés]]
- Concept : [[Concepts/Éliminer les variables intérieures d'un arbre de clauses|Éliminer les variables intérieures d’un arbre de clauses]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/veille-pequalnp-a169/README.md`](../../../fiches/veille-pequalnp-a169/README.md)
