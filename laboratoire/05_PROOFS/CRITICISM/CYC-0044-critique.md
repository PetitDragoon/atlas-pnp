# CYC-0044 · Critique indépendante

Relecture de [l’énoncé](../../01_PROBLEM/cycle-0044/spec.md) et de [la démonstration](../DRAFTS/CYC-0044.md). Empreintes SHA-256 relues, respectivement `c7ebf997965ee0bc9b069ccf3bba142357a913d0392e3194ef203754fddb579a` et `4cf024cc9bf4a9c1c6a2f4caa95df39ae02ae9c81225caf29b1c820755f1102e`.

## Recollement et verdict

La partition des occurrences assure que chaque clause reçoit un témoin. La définition des états partagés assure que deux témoins s’accordent sur tout leur domaine commun. Le recollement vaut pour une interface d’arité quelconque. La réduction au 2-SAT demande en plus une représentation de Krom exacte de chaque relation au mot fixé. La preuve par majorité du § 6 justifie la limite ternaire.

Sur le cercle, sommer toutes les équations annule deux fois chaque état. Réciproquement, fixer un état et parcourir le cercle détermine tous les autres. La dernière arête se satisfait exactement à parité nulle. Le mot avec un seul bit à 1 pour une multiplicité impaire est bien un témoin NON à blocs individuellement satisfaisables. Sur plusieurs circuits, la propagation sur la forêt demande une condition par corde, avec simplification possible des conditions publiques redondantes. Le témoin des deux triangles interdit de remplacer ces conditions par leur somme.

## Une autre compilation depuis le DIMACS

Sur la famille principale, grouper les ternaires par leurs trois noms et vérifier leurs quatre motifs de signes. Chaque quartet fournit directement une arête entre ses deux noms privés, étiquetée par son bit public et sa constante. Chaque paire de liaison fournit une arête entre ses deux noms privés, étiquetée par sa constante. Cette construction utilise les occurrences et la liste publique. Elle se passe de la partition en chemins et de l’élimination des milieux.

Le graphe brut est le cercle qui visite successivement $l_i,h_i,t_i,l_{i+1}$. Il possède $3k$ sommets, $3k$ arêtes et une seule corde. L’accumulation des constantes et des noms publics modulo deux en un parcours calcule le même test. La préparation coûte $Θ(k)$ dans le modèle de hachage du § 5 et une requête coûte $Θ(r)$ pour $d$ impair. Une inversion d’un nom privé modifie les constantes de ses deux arêtes incidentes. Leur somme demeure identique. Une inversion d’un nom public se transporte avec sa coordonnée dans la liste.

Cette construction suffit à écarter toute attribution du gain d’ordre à l’élimination des milieux sur le cercle. Le comparatif direct du cycle porte sur le 2-SAT rejoué pour chaque mot. Cette contre-proposition est un argument d’ordre sur la famille principale. Elle ne fournit ni chronométrage ni analyseur des autres types de blocs.

## Conditions pour un gain sur un lot

Avec $k=rd$, le quotient des deux coûts annoncés vaut en ordre $d(1+Q)/(d+Q)$. Un gain d’ordre non borné exige simultanément $Q→∞$ et $d→∞$. À multiplicité fixée, augmenter le lot laisse un facteur borné. À nombre de mots fixé, augmenter la multiplicité laisse également un facteur borné. Un lot de mots distincts impose $Q≤2^{2r}$. Une suite de bancs avec gain non borné exige donc aussi que $r$ puisse croître. Par exemple, prendre $r=n$, $d=2n+1$ et $Q=n$ pour $n≥2$ respecte toutes les contraintes. La minoration par lecture de chaque bit vaut pour un mot explicite individuel, puisque l’inversion de tout bit en change le verdict.

## Vérifications confiées à l’audit

1. **Découverte et projections.** Contrôler la construction unique des listes d’incidence et le traitement local des groupes. Un balayage de la formule ou une copie du dictionnaire de tous les ports pour chacun des $k$ blocs invaliderait la préparation linéaire. Un tri par comparaison d’une liste de $Θ(k)$ clés arbitrairement renommées demande une justification propre. L’usage éventuel de tableaux indexés par l’identifiant maximal demande de préciser la convention de numérotation.
2. **Compilation.** Sur le cercle, vérifier que l’accumulateur de parité change au coût des seuls termes de l’étiquette. Recopier le support courant à chaque arête peut dépasser le coût linéaire. Sur un graphe quelconque, la borne exprimée en longueurs des circuits demande que la recherche d’un chemin coûte sa longueur, préparation comprise. Une recherche qui explore de longues branches hors du circuit doit être comptée séparément.
3. **Requête.** Vérifier que les travaux effectués à chaque mot compilé se bornent au décodage des $2r$ coordonnées et à l’évaluation des tests. Pour le direct, la fixation doit effectivement parcourir les $10k$ occurrences. Pour les interfaces, vérifier le passage sur les $k$ équations de segment, les $2k$ clauses de liaison et les $4k$ binaires produites.
4. **Mesures.** Vérifier séparément OUI, NON et lots, chacun depuis l’ouverture du même fichier jusqu’au dernier verdict, avec une seule préparation par lot. Vérifier la distinction des mots et l’identité des verdicts aux trois voies sous renommage signé. Sur le chemin à deux liaisons, la formule du § 6 redonne six OUI et la chaîne annoncée. Le rapprochement avec les 19 occurrences originales et les temps d’exécution relève de l’audit expérimental.

Le lemme de recollement, le verdict du cercle et les bornes d’algorithmes décrits résistent à cette relecture. L’attribution de ces bornes à l’implémentation dépend des contrôles précédents. La décision générale de recollement inclut 3-SAT, tandis que le classement du cercle porte sur une famille déjà décidable en temps polynomial en direct.
