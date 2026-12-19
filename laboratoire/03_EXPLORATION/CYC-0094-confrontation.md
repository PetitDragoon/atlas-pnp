# CYC-0094 · Confrontation

Direction de la route « Importer une séparation algébrique », 11 décembre 2026. Les trois rapports ont été ouverts ensemble, après le gel des dépôts.

## Les trois rapports

| | A (énoncé et littérature) | B (énoncé et carte) | C (énoncé seul) |
|---|---|---|---|
| Format lu | somme des coefficients de chaque support, degrés n à D | Y^Σ_D, même définition, nul hors du motif | « case multilinéaire » Y♭, même définition |
| Conclusion | poids scalaires (l. 339–341), sans les §§ 4–5 | poids scalaires, sans le lemme de bord et sans H2 | poids scalaires, comme A |
| Ligne modifiée | algorithme par lots (l. 854–866) : analyse validée par son support, Õ(D) | idem | idem |
| Contrainte limitante | longueur chargée (l. 1074–1078) | idem (nº 45 de son inventaire) | idem (l. 1076–1078) |
| D(n) atteinte | n^(1+ε), ε < 199τ/300 | n^(1+ε), ε < 2τ/3 ; ε < τ − ξ si l'on abaisse ξ | n^(1+ε), ε < 199τ/300 |
| État initial | repris du bibliothécaire (dérivées de Hasse) | pliage tronqué par spécialisations, coût Σ_(k≤e) C(n,k)·3^k·s | pliage tronqué par spécialisations, poids triangulaires, coût s·(3n)^k·poly(n) |
| Contraintes éprouvées | une douzaine de postes ; 2 inférences d'échelle (l. 1088, 1216) | 62 passages recensés, 14 contraintes éprouvées ; 1 inférence (W + λZ = Õ(t_b·B)) | 7 contraintes ; 1 inférence (reconstruction publique) |
| Expérience | `controle_sigma.py` | `controle_b.py` : 4 272 égalités, p = 2, 3, 5 | `parse_plat.py`, `homog.py`, `etat_initial.py`, `budget.py` |

## Prémisses communes

- **Lecture au motif et lemme B** (cycle 88, C-495). Les trois rapports remplacent la case de degré n par la somme des coefficients de chaque support. Le lemme B garantit qu'un circuit juste sur le cube, de degré ≤ D, donne exactement c_x sur le motif.
- **Poids scalaires.** Le circuit est exact, avec des constantes dans F_p : W_μ = a^μ·Id suffit (l. 339–341). Les §§ 4–5 et le lemme de bord sortent du chemin. Les trois rapports s'appuient sur la remarque du texte et sur le lemme R du cycle 88.
- **Homogénéisation tronquée.** Les composantes ≤ D ne dépendent que des composantes ≤ D des portes. La taille devient O(s·D²), qui tient dans la palette pour σ′ < σ. A et C la vérifient explicitement ; B la contrôle (K4, avec annulation forcée).
- **H1★.** La preuve des §§ 6–9, et pas seulement son énoncé, reste valable quand on change le coût de l'algorithme par lots. B le nomme ; A et C l'utilisent sans le nommer. C'est la prémisse la plus forte du résultat, et elle est commune aux trois.

## Mécanismes distincts et écarts à trancher

1. **La borne sur ε.**
   - A et C trouvent ε < 199τ/300 = 2τ/3 − ξ/100. Ils appliquent la convention du texte : tout polylog fixe est absorbé dans n^(ξ/100) (l. 836–838).
   - B trouve ε < 2τ/3, en prenant ρ ≤ c·(τ − ξ − ε). Les vrais polylogs sont n^(o(1)), et les facteurs polylog(r) = n^(O(ρ)) se rendent aussi petits qu'on veut en choisissant ρ après ε.

   Les deux lectures sont compatibles. **Choix de la direction** : la démonstration énonce ε < 2τ/3 avec ρ pris assez petit après ε. Elle note que 199τ/300 suffit sous la lecture littérale de la convention. Le contradicteur jugera.
2. **La variante de B à ξ abaissé** (ε < τ − ξ). Il s'agit d'une modification déclarée des constantes. ξ entre aussi dans B = n^(1−ξ/2), X₀ et la place libre r·⌊n^(1−ξ)/R⌋. On la garde en remarque, non démontrée, pour le contradicteur.
3. **L'état initial.** Il y a trois constructions :
   - les dérivées de Hasse (bibliothécaire, au coût C(2n + e, e)·poly(n)) ;
   - les spécialisations tronquées avec poids triangulaires (C) ;
   - les spécialisations tronquées en formes F2 et F3 (B).

   Toutes donnent e = Θ(n^σ / log n), en toute caractéristique. **Choix** : la démonstration rédige la construction par spécialisations, qui n'utilise que des substitutions à 0 et 1 et se formalise le plus simplement en Lean. Elle mentionne celle par Hasse. C remarque une forme plus forte : le degré total est libre dès que les monômes du motif ont au plus k blocs en excès. Elle est à reprendre.
4. **Les inférences restantes.**
   - Reconstruction publique (l. 1088) : A, B et C la mettent à l'échelle linéairement en t. Elle mord vers ε ≈ 0,149.
   - Grand livre (l. 1216) : il mord vers ε ≈ 0,08 à 0,1.
   - W + λZ = Õ(t_b·B) : B l'infère des l. 1059–1071.

   Ces trois points ont une marge d'au moins n^(0,08), contre un besoin de n^ε avec ε < 10^(−7). La démonstration doit les écrire comme inférences d'échelle, chacune avec sa marge.
5. **La base du logarithme.** A établit que la l. 213 fixe la base 2 pour tout le texte. Donc T = ⌊τ log₂ n⌋ et 2^T ≥ n^τ/2. Ce point est acquis.

## Écart de procédure

B signale qu'il a lu la fiche de cadrage C-496 **après** avoir construit son théorème 0 et le format Y^Σ, et après avoir écrit son script. Cette fiche contient les méthodes pressenties par la direction. Elle n'aurait pas dû lui être accessible par les pièces qu'il a suivies depuis la carte, et la direction n'a pas filtré ces liens. L'ordre déclaré rend la contamination faible. Elle est consignée ici, et pèse sur l'indépendance de B, pas sur la justesse de ses calculs.

## Idée de C

La seconde recherche (`CYC-0094-recherche-c.md`) conclut « déjà dans le carnet » pour le mécanisme principal (format par sommes de support, poids scalaires, marge du tassement), et « en partie » pour la troncature du pliage.

C a retrouvé, sans carnet ni littérature, exactement la piste que le carnet pressentait. Il apporte trois choses :
- la vérification ligne à ligne des l. 725–1293 ;
- la borne 199τ/300, avec la convention des polylogs ;
- un pliage tronqué par spécialisations à poids triangulaires, plus simple que les dérivées de Hasse, et qui se formalise mieux.

Il désigne aussi trois candidats précis pour le contradicteur :
- la décomposition de la reconstruction publique (l. 1088) ;
- le terme Z du lemme d'époque ;
- l'indexation des paramètres et des histogrammes à degré total non fixe (l. 298–299, 856).

**Usage : retenue.** La démonstration suit le mécanisme de C, qui est aussi celui de A et de B, et rédige l'état initial par sa construction.

## Piste retenue et motif

Une seule piste : le rejeu au format par sommes de support, avec des poids scalaires, jusqu'à D = n^(1+ε). Les trois rapports concordent sur le mécanisme, la ligne modifiée et la contrainte limitante. Les écarts portent sur la constante d'ε et sur la construction de l'état initial, et ils se tranchent ci-dessus.

Consignes au rédacteur :
- énoncer le lemme de rejeu modifié ;
- refaire la comptabilité de chaque poste qui dépend du coût d'une requête, en reprenant la table de B, qui est la plus complète ;
- écrire H1★ comme une hypothèse explicite ;
- prouver l'état initial par les spécialisations ;
- donner la portée sur F₂ sans la surestimer.

## Décision de recherche

1. **Si cette piste réussit, quelle décision de recherche changerons-nous ?**
   - Le seuil n du cycle 88 n'est pas une propriété de la preuve d'OpenAI : il vient de la lecture au motif, et le budget le relève jusqu'à n^(1+ε). La série « passage au booléen par la branche de rejeu » se clôt alors sur un résultat local démontré.
   - La route passe en veille avec deux ingrédients nommés, qui sont les conditions de sa réouverture :
     - un traitement par lots dont le coût par requête ne dépend pas du degré formel ;
     - une réduction de degré bon marché sur le cube, de n^(1+ε′) à n^(1+ε).
   - On cesse de chercher un gain d'exposant dans les constantes du texte : ε reste de l'ordre de τ ≤ 10^(−7), quoi qu'on desserre.
2. **Quel résultat nous ferait prendre une autre direction ?** Une seconde ligne des §§ 6–9 où le coût dépend du degré du circuit, et qui mord sous D = 2n. Ce serait, par exemple, une exigence W₀ = O(rn) exacte, ou une indexation des histogrammes qui suppose un degré total r(2n − 1) fixe. Le résultat retomberait alors sur l'état initial, et C-496 serait réfutée au-delà de n + o(n^σ / log n). La suite passerait par Q4 (C-497) ou par la veille seule.
