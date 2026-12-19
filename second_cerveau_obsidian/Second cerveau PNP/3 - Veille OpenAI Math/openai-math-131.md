---
aliases:
  - "Famille 131 · Tirer un graphe au hasard en conservant ses degrés"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-131/README.md"
---

# Famille 131 · Tirer un graphe au hasard en conservant ses degrés

Statut — Lecture ciblée d’une prépublication et contrôle sur deux réseaux de glace Ih  
Relevé — 2026-11-28  
Mots-clés — chaîne de Markov, échange d’arêtes, degrés prescrits, échantillonnage uniforme, glace Ih  
Concepts — uniforme, borne, restriction, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 27)

## Questions et réponses

**Combien d’échanges de deux arêtes faut-il pour que tous les graphes ayant les nombres de voisins prescrits deviennent presque équiprobables ?** Quand toutes les paires distinctes sont autorisées, la chaîne du manuscrit atteint une distance d’au plus un quart de la loi uniforme en au plus deux fois la huitième puissance du nombre de sommets, dès quatre sommets. Un autre algorithme corrige le biais restant et donne un tirage exactement uniforme en temps moyen polynomial.

**Le mélange par échanges de deux arêtes à degrés prescrits couvre-t-il un graphe hôte arbitraire ?** Le théorème de mélange présenté suppose que toute paire distincte peut être une arête. Un réseau de glace impose au contraire sa liste de liaisons et les sens déjà observés.

**Quel mouvement conserve les quotas et toutes les lectures quand on échantillonne des orientations compatibles ?** Retourner un cycle dirigé entièrement constitué de liaisons cachées conserve à chaque site le nombre d’entrées et de sorties. Cela fournit un mouvement valide sans établir à lui seul une vitesse de mélange.

## En mots simples

On connaît le nombre de voisins de chaque sommet et on veut tirer au sort les liens eux-mêmes. On peut échanger les extrémités de deux liens sans changer aucun de ces nombres. Quand toute paire de sommets distincts est autorisée, on sait borner le temps nécessaire pour presque oublier le graphe de départ. Sur un réseau qui interdit certaines paires, il peut exister plusieurs états alors que tous les échanges sont bloqués.

## Ce qui a débloqué

- **Familles** — probabilités, spectral
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Comparer l’échange de deux arêtes à la redistribution des voisins de deux sommets, puis borner l’écart spectral de la chaîne.
- **Sphère d’accueil** — probabilités
- **Outil** — La redistribution des voisins propres à deux sommets, à quota constant, sert de comparaison pour les pas élémentaires. — ancrage : « Les voisins attachés à exactement un des deux peuvent être répartis à nouveau, à quota constant. »
- **Hypothèse qui rend l’outil applicable** — Le graphe est simple et non orienté, et toutes les paires distinctes sont autorisées. — ancrage : « Dans le modèle du manuscrit, toute paire de sommets distincts peut être une arête. Les graphes sont simples et non orientés. »
- **Forme d’obstacle levé** — Il fallait majorer le temps d’oubli du graphe initial pour toute liste de degrés réalisable. — ancrage : « Pour tout \(n\ge4\), tout vecteur de degrés réalisable \(d\) et tout graphe initial réalisant \(d\), **au plus \(2n^8\) pas** suffisent pour atteindre une distance en variation totale d’au plus \(1/4\) de la loi uniforme. »
- **Ce que l’outil ne donne pas** — Si certaines arêtes sont interdites, les seuls échanges sur quatre sommets peuvent laisser chaque état immobile.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict — Sur le témoin à quatre observations de CYC-0020, quatre échanges indépendants permettent de tirer exactement au hasard l’un des 16 prolongements. Sur le réseau de période 4, deux prolongements d’une même observation existent alors qu’aucun de ces échanges n’est possible.**

## Résultat du manuscrit

**M1.** On connaît le nombre de voisins que doit avoir chacun des \(n\) sommets nommés. On souhaite tirer au hasard un graphe réalisant cette liste, avec la même probabilité pour chacun. Un échange retire deux arêtes sans sommet commun et apparie autrement leurs quatre extrémités, à condition que les deux nouvelles arêtes soient absentes. Dans le modèle du manuscrit, toute paire de sommets distincts peut être une arête. Les graphes sont simples et non orientés.

Pour tout \(n\ge4\), tout vecteur de degrés réalisable \(d\) et tout graphe initial réalisant \(d\), **au plus \(2n^8\) pas** suffisent pour atteindre une distance en variation totale d’au plus \(1/4\) de la loi uniforme. La convention du pas compte dans cette borne. Avec probabilité \(1/2\), on reste sur place. Sinon, on tire uniformément quatre sommets puis l’un des six couples ordonnés d’appariements distincts sur ces sommets. Une proposition impossible laisse le graphe inchangé. S’il existe plusieurs réalisations, l’écart spectral est au moins \(1/[24n^2\binom n4]\). [M1, p. 1, théorème 1.1]

La preuve examine les décisions qui restent libres quand on fixe tout sauf les voisins de deux sommets. Les voisins attachés à exactement un des deux peuvent être répartis à nouveau, à quota constant. Si \(N\) voisins sont dans ce cas et que le premier sommet doit en recevoir \(q\), les \(\binom Nq\) choix sont équiprobables. L’analyse compare cette redistribution aux échanges élémentaires. Le lemme de connexité utilise le fait que toute nouvelle paire requise par la construction est autorisée dans le graphe hôte complet. [M1, p. 4, § 2 et p. 16, lemme 7.2]

Un second algorithme fournit une réalisation **exactement uniforme** pour tout vecteur fini réalisable, y compris si \(n<4\). Il utilise des bits indépendants et équitables et termine presque sûrement. Son coût moyen en opérations sur les bits est polynomial en la longueur du vecteur explicitement codé en binaire. Une branche très rare énumère toutes les réalisations pour corriger exactement le biais des pas en nombre fini. Cette branche peut avoir un coût exponentiel. [M1, p. 2, corollaire 1.2 et p. 19–21, § 8] [Prépublication M1, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Polynomial-Mixing-of-the-Switch-Chain-for-Every-Graphical-Degree-Sequence-September-25-2026/main.pdf)

## Transfert aux observations des agents

**Fait du laboratoire.** Le réseau physique biparti est fourni, ainsi que le sens de certaines liaisons. Chaque site doit recevoir et émettre deux flèches. Le flot décide si les observations admettent un prolongement. À partir d’un témoin, l’inversion d’un cycle orienté de liaisons cachées conserve les observations et les quotas. Pour une liaison cachée donnée, l’existence d’un tel cycle la contenant caractérise la possibilité de changer son sens. [Preuve de CYC-0016](../../../laboratoire/01_PROBLEM/cycle-0016/reponse.md)

**Traduction.** On sélectionne les liaisons orientées de la classe \(A\) vers la classe \(B\). Chaque sommet doit appartenir à deux liaisons sélectionnées. Une fois les observations retirées, il lui en faut encore \(2-r_v\), où \(r_v\) compte ses liaisons déjà observées dans ce sens. Un échange de M1 autorisé par le réseau inverse un carré de quatre liaisons cachées, alternativement sélectionnées et non sélectionnées. Il fournit aussitôt un deuxième témoin. L’existence d’un tel carré dépend de la géométrie.

**Période 2, témoin de CYC-0020.** Les lectures des liaisons 0, 4, 8 et 12 sont respectivement 0, 1, 1 et 0. J’ai repris l’énumération des prolongements et comparé les \(\binom{16}{2}=120\) paires de mots obtenus. Dans 32 paires, les deux mots diffèrent sur quatre liaisons. Le tableau donne les quatre supports distincts de ces différences, en numérotation depuis zéro.

| Carré | Numéros des quatre liaisons | Paires de mots reliées |
|---|---|---:|
| 1 | 1, 2, 13, 14 | 8 |
| 2 | 5, 6, 9, 10 | 8 |
| 3 | 17, 18, 29, 30 | 8 |
| 4 | 21, 22, 25, 26 | 8 |

Les carrés sont disjoints. En partant d’un témoin, inverser ou conserver chacun d’eux donne les \(2^4=16\) mots distincts de l’énumération. Quatre bits équitables indépendants suffisent donc pour tirer un prolongement exactement uniforme. La liaison 16 vaut zéro dans le témoin et n’appartient à aucun des quatre carrés. On retrouve ainsi les comptes du cycle pour les deux observations suivantes possibles, **16** si elle vaut zéro et **0** si elle vaut un. L’énumération établit ici que les quatre échanges couvrent tous les états. [Témoin et énumérateur](../../../experiences/temoin_glace_periode_deux.py) · [Audit de CYC-0020](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0020-audit.md)

**Période 4, limite vérifiée.** Parmi les \(\binom{64}{2}=2\,016\) paires de sites de classe \(A\), 384 ont un voisin commun et 1 632 n’en ont aucun. Un carré en demanderait deux. Le réseau entier de 128 sites est donc dépourvu de carrés. Pourtant, sous la même observation « liaison 0 orientée de \(A\) vers \(B\) », j’ai contrôlé deux orientations complètes distinctes. Dans la première, on sélectionne les liaisons de numéro congru à 0 ou 1 modulo 4. Dans la seconde, on sélectionne celles de numéro congru à 0 ou 2. Chaque orientation respecte les quotas des 128 sites. La chaîne restreinte aux échanges de quatre liaisons reste donc indéfiniment dans son état de départ. Le critère de CYC-0016 autorise des cycles plus longs. [Construction numérotée du réseau](../../../experiences/reseau_glace.py) · [Contrôle des orientations](../../../experiences/essai_glace.py)

M1 réserve expressément son théorème de mélange à l’hôte complet. Pour un hôte arbitraire donné explicitement, il renvoie à un autre manuscrit pour le comptage approché et l’échantillonnage approché des sous-graphes à degrés prescrits. La famille 113 a déjà rattaché cet autre résultat à la glace. Le tirage à quatre bits ci-dessus concerne le seul masque contrôlé. Il ne fournit aucune décision nouvelle pour SAT général. [M1, p. 2–3, introduction] [[3 - Veille OpenAI Math/openai-math-113|Fiche de la famille 113]]

## Contrôles effectués

J’ai confronté le texte paginé au PDF de 22 pages. J’ai examiné à 200 dpi les pages PDF 1–4, 16, 19 et 20 pour vérifier les quantificateurs, le sens des bornes, l’hôte complet et la correction du biais. Une seconde énumération, en choisissant les deux entrées des sites B avant de vérifier les sites A, retrouve les mêmes 16 mots. J’ai contrôlé les quatre supports par comparaison des mots, les 16 combinaisons d’inversions, les intersections de voisinages en période 4 et les deux témoins sous observation. La relecture adverse a porté sur le passage du temps moyen au pire cas et sur l’usage de la connexité après restriction du graphe. L’index Lean fourni ne répertorie pas ce manuscrit sous son titre ou son chemin. Je n’ai compilé aucune preuve Lean ni reproduit la preuve spectrale complète. Il s’agit d’un contrôle ciblé par un seul lecteur.

## Travaux antérieurs employés

Liste établie d’après les notices bibliographiques et leurs renvois dans le texte de [M1, bibliographie p. PDF 21–22](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Polynomial-Mixing-of-the-Switch-Chain-for-Every-Graphical-Degree-Sequence-September-25-2026/main.pdf#page=21).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| P. L. Erdős, C. Greenhill, T. R. Mezei, I. Miklós, D. Soltész et L. Soukup, *[The mixing time of switch Markov chains: a unified approach](https://arxiv.org/abs/1903.06600v5)* | 2022 | Les probabilités de transition hors diagonale fixent la normalisation de la chaîne étudiée (M1, §1). | à verser |
| W. Fu, Q. Qin et G. Wang, *[Spectral Gap for the Binary Fixed-Margin Swap Chain](https://arxiv.org/abs/2606.22636v2)* | 2026 | La comparaison avec le rééchantillonnage de deux lignes et l’inégalité de variance à trois lignes sont reprises et démontrées (M1, §§1 et 3). | à verser |
| C. J. Carstens, A. Berger et G. Strona, *[A unifying framework for fast randomization of ecological networks with fixed (node) degrees](https://arxiv.org/abs/1609.05137v3)* | 2018 | Le partage uniforme des voisins donne la mise à jour par paire. Le décompte de ses réalisations intervient dans la comparaison finale (M1, §§2, 5 et 7.3). | à verser |
| M. Dyer, C. Greenhill et M. Ullrich, *[Structure and eigenvalues of heat-bath Markov chains](https://doi.org/10.1016/j.laa.2014.04.018)* | 2014 | La moyenne sur chaque fibre est une projection orthogonale. Leur somme définit l’opérateur à comparer (M1, §2). | à verser |
| P. Caputo, *[On the spectral gap of the Kac walk and other binary collision processes](https://alea.impa.br/articles/v4/04-10.pdf)* | 2008 | Le carré du générateur permet de regrouper les interactions suivant les triplets de sommets (M1, §7). | à verser |
| E. Carlen, E. H. Lieb et M. Loss, *[An Inequality of Hadamard Type for Permanents](https://arxiv.org/abs/math/0508096v1)* | 2006 | Les transpositions et les coordonnées invariantes inspirent le contrôle de variance à tailles de blocs fixées (M1, §3). | à verser |
| Y. Filmus, *[An Orthogonal Basis for Functions over a Slice of the Boolean Hypercube](https://doi.org/10.37236/4567)* | 2016 | Les parties de degrés un et deux de la tranche contiennent les indicatrices nécessaires au contrôle des erreurs (M1, §6). | à verser |
| V. Havel, *[Poznámka o existenci konečných grafů [A remark on the existence of finite graphs]](https://doi.org/10.21136/CPM.1955.108220)* | 1955 | Les échanges de réalisation prouvent la connexité et construisent le graphe initial du tirage exact (M1, §§7.2 et 8). | à verser |
| C. J. Carstens et P. Kleer, *[Speeding up Switch Markov Chains for Sampling Bipartite Graphs with Given Degree Sequence](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2018.36)* | 2018 | La comparaison fibre par fibre relie le rééchantillonnage aux échanges individuels (M1, §7.3). | à verser |
| A. Göbel, J. Liu, P. Manurangsi et M. Pappik, *[Perfect sampling from rapidly mixing Markov chains](https://arxiv.org/abs/2410.00882v2)* | 2024 | La correction résiduelle rare transforme une loi approchée en tirage exactement uniforme (M1, §8). | à verser |
| OpenAI, *[Exact Uniform Sampling of Contingency Tables with Arbitrary Margins](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Exact-Uniform-Sampling-of-Contingency-Tables-with-Arbitrary-Margins-September-24-2026/main.pdf)* | 2026 | La tabulation exacte sur la branche de correction a un précédent dans l’échantillonneur de tables à marges imposées (M1, §8). | [[3 - Veille OpenAI Math/openai-math-115\|Famille 115]] |

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-glace-apres-propagation|Glace Ih après propagation locale jusqu’à stabilisation]] (précise comment échantillonner par quatre échanges disjoints les prolongements du témoin de)

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-131/README.md`](../../../fiches/openai-math-131/README.md)
