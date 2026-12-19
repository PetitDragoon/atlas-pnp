---
aliases:
  - "Combien de coups de phare pour voir un bateau caché ? · L'erreur optimale à q évaluations du prolongement masqué"
origine: "laboratoire"
releve: "2026-12-15"
source: "fiches/2026-12-15-erreur-optimale-a-q-evaluations-du-prolongement-masque.md"
---

# Combien de coups de phare pour voir un bateau caché ? · L'erreur optimale à q évaluations du prolongement masqué

Statut — Résultat du contre-audit indépendant, versé au carnet le 15 décembre 2026 sur décision de l'auteur du carnet. Aucun cycle ouvert. Il répond à la question laissée en attente par la [[2 - Constatations du laboratoire/2026-12-15-le-masque-rend-le-prolongement-idempotent-muet|fiche du masque]]. Consolidé depuis par le cycle CYC-0097, clos au niveau 3 le 15 décembre 2026 : la valeur de la décision et la région (c, s) sont confirmées, la borne de restitution est une minoration et non la valeur, cinq phrases ont été corrigées d'après son audit, et les énoncés audités sont au registre (C-564 à C-566, C-569) ; voir la [[2 - Constatations du laboratoire/2026-12-15-cycle-97-le-prolongement-masque-reste-muet-borne-affinee-et-restitution-exacte|fiche du cycle 97]]. Résultat local en boîte noire, dans un semi-anneau idempotent, pas sur P contre NP.  
Relevé — 2026-12-15  
Mots-clés — Mission Floki, prolongement masqué, semi-anneau idempotent, témoins visibles, boîte noire, complexité en requêtes, erreur optimale, union maximale, jeu de couverture, minimax, symétrie des deux rails, décision, restitution d'un témoin, épreuve interactive, complétude, sûreté, mot manquant, couplage, plats affines, Fortnow–Sipser, Yao  
Concepts — oracles, borne, decision, recherche, verification

## Questions et réponses

**Combien de questions faut-il poser à une boîte noire pour savoir si elle cache un témoin parmi N, et avec quelle erreur ?** Chaque question éclaire un petit ensemble de témoins. Si C est le plus grand nombre de témoins que q questions peuvent éclairer ensemble, la plus petite erreur possible vaut (N − C)/(2N − C). Il faut pour cela pouvoir déplacer ses questions par symétrie.

**Est-il aussi facile de trouver le témoin que de savoir qu'il existe ?** Non. Trouver le témoin coûte une erreur d'au moins (N − C)/(N + 1), et davantage quand la réponse dit « il y en a un » sans dire lequel.

**Un prouveur peut-il aider le vérificateur dans ce cadre ?** Non. Avec complétude c, l'erreur de sûreté est au moins c·(1 − C/N), et un vérificateur seul atteint cette valeur.

## En mots simples

On reprend l'image de la [[2 - Constatations du laboratoire/2026-12-15-le-masque-rend-le-prolongement-idempotent-muet|fiche du masque]]. Chaque point d'interrogation est un phare qui n'éclaire que quelques bateaux, et tout le reste se perd dans la brume. On cherche à savoir si un bateau est caché parmi N.

Avec q coups de phare, on éclaire au mieux C bateaux. La bonne façon de jouer est de tourner les phares au hasard, pour qu'aucun bateau ne soit mieux caché qu'un autre. Si l'on ne voit rien, on ne peut pas conclure : on dit « personne » la plupart du temps, et « quelqu'un » de temps en temps, dans une proportion calculée. Aucune ruse ne fait mieux, même en choisissant chaque coup de phare d'après les précédents.

Deux mises en garde. Si certains phares ne peuvent pas tourner, un bateau peut rester toujours dans l'ombre, et le compte C ne suffit plus. Et un phare peut montrer qu'il y a un bateau sans dire lequel : savoir n'est pas trouver.

## Ce qui a débloqué

- Familles : probabilités, combinatoire · sphère de départ : complexité et algorithmes (complexité en requêtes, épreuve interactive en boîte noire) · sphère visée : combinatoire et graphes (couverture du cube par des réunions d'ensembles)
- **Transformation** — Lire un algorithme en boîte noire comme le choix d'une réunion de q ensembles de témoins visibles, puis lire l'erreur comme la valeur d'un jeu de couverture.
- **Outil** — Couplage de l'exécution sur la fonction nulle avec l'exécution sur un témoin non couvert. Translation uniforme du cube par l'échange des deux rails.
- **Forme d'obstacle levé** — La fiche du masque n'avait qu'une borne, qβ/2ⁿ. Il manquait la valeur exacte de l'erreur et la condition sous laquelle un seul nombre la donne.

## L'énoncé

**Cadre.** Les notations sont celles de la fiche du masque : semi-anneau S commutatif à addition idempotente, entrées à deux rails, masque H, prolongement f̂, témoins visibles A(z) = {a : G_a(z) ≠ H(z)}, N = 2ⁿ.
- Un algorithme adaptatif et aléatoire évalue f̂ en au plus q points d'un ensemble 𝒵 de points autorisés.
- C_q est la taille maximale d'une réunion de q ensembles A(z), z ∈ 𝒵.
- κ_q est la meilleure probabilité de couverture garantie à tous les témoins : le maximum, sur les lois portant sur ces réunions U, de min_a Pr[a ∈ U].

**Théorème.**
1. **Valeur exacte.** Pour décider « f ≡ 0 » contre « f a un témoin », l'erreur optimale au pire cas vaut (1 − κ_q)/(2 − κ_q).
2. **Quand C_q suffit.** Toujours κ_q ≤ C_q/N. Il y a égalité si 𝒵 est stable par l'échange des deux rails de chaque coordonnée, par exemple 𝒵 = S²ⁿ. L'erreur optimale vaut alors (N − C_q)/(2N − C_q).
3. **Témoin uniforme.** Sans hypothèse sur 𝒵, la formule en C_q donne l'erreur optimale en moyenne sur un témoin uniforme.
4. **Encadrement.** min(N, q) ≤ C_q ≤ min(N, qν(S)) ≤ min(N, qβ(S)) quand 𝒵 contient le cube, où ν(S) est l'invariant plus fin que la largeur établi par CYC-0097. C_q = min(N, q) dans une chaîne, min(N, qK) dans 𝔹^K.

**Stratégie optimale.** Tirer une translation uniforme du cube, évaluer une famille de q points de réunion maximale ainsi translatée, signaler toute réponse différente de H. Sinon répondre « nul » avec probabilité N/(2N − C_q).

**Idée de la preuve.**
- Sur la fonction nulle, toutes les réponses valent H(z), connu d'avance. Un algorithme déterministe y suit donc un chemin fixe, qui couvre une réunion U.
- Sur un témoin hors de U, il suit le même chemin et rend la même réponse.
- L'erreur est donc au moins (1 − p)(1 − κ_q), où p est la probabilité de répondre « non nul » sur la fonction nulle. On égalise avec p.
- L'échange des rails de la coordonnée i translate A(z) par eᵢ et laisse H inchangé. Une translation uniforme couvre chaque témoin avec la même probabilité C_q/N.

La preuve complète est dans le [rapport du contre-auditeur](../../../laboratoire/02_LITERATURE/passe-objet-manquant-2026-12-11/O-contre-audit.md), section 4.

**Trois remarques.**
- L'adaptativité n'apporte rien. L'aléa est indispensable : sans lui, l'erreur vaut 0 ou 1.
- La promesse « exactement un témoin » est inutile : le témoin unique est le pire cas de « f ≡ 0 contre f ≢ 0 ».
- La borne q ≥ (1 − 2ε)·2ⁿ/β de la fiche du masque reste juste, sans être optimale.

## Décider n'est pas restituer

L'algorithme doit maintenant rendre le témoin, ou « aucun ».
- **Borne, sans hypothèse :** l'erreur est au moins (N − C_q)/(N + 1).
- **Atteinte** sous la symétrie des rails, si la réponse en z désigne le témoin dans A(z). C'est le cas quand des morphismes (qui respectent ⊕ et ⊗) vers des chaînes séparent S, et dans un treillis distributif. Sous la symétrie seule, la valeur exacte est L_q, en (M_q, M′_q), et peut dépasser (N − C_q)/(N + 1) : Π₃, n = 2, q = 1, 3/5 contre 2/5. Sans symétrie, même max(L_q, ε*) n'est pas la valeur (CYC-0097).
- **Sinon C_q ne suffit pas.** Dans les plats affines de 𝔽₃, avec n = 1 et q = 1, la décision a une erreur 0 et la restitution une erreur 1/3 : les deux témoins rendent la même droite.

**Requêtes contre construction.** Le théorème compte les évaluations. Il ne compte ni le calcul des H(z), ni la lecture du témoin par les préfixes, ni la recherche d'une famille de q points de réunion maximale. Cette recherche est immédiate dans une chaîne ou dans 𝔹^K ; elle n'est pas chiffrée ailleurs.

## Version interactive en boîte noire

**Cadre.** Le vérificateur accède à g par au plus q évaluations et dialogue avec un prouveur sur l'affirmation « ⊕_w g(w) = 0 ». Complétude c sur g = H. Erreur de sûreté s sur tout G_a et tout prouveur.

**Énoncé.** Les couples réalisables sont exactement ceux qui vérifient s ≥ c·(1 − κ_q), soit s ≥ c·(1 − C_q/N) sous la symétrie des rails.

| Ce qui est optimal | Ce qui n'est qu'une borne | Ce qui est hors de portée |
|---|---|---|
| La région (c, s), pour tout nombre de tours ; un vérificateur sans prouveur l'atteint | Tout énoncé où qβ remplace C_q, dont s ≥ c − qβ/2ⁿ | Un vérificateur qui lit le circuit : IP contient coNP en quittant S pour un corps (Lund, Fortnow, Karloff et Nisan 1992) |

L'affirmation inverse, « il existe un témoin », est triviale : le prouveur envoie le point, et une évaluation suffit.

## Les généralisations qui tombent

| Généralisation | Contre-exemple (n = 1, q = 1) |
|---|---|
| « C_q caractérise l'erreur quels que soient les points autorisés » | Un seul point autorisé, le sommet 0 du cube : C₁ = 1 donnerait 1/3, mais l'autre témoin est invisible et l'erreur vaut 1/2 |
| « Une évaluation vaut une lecture de la fonction » | Dans 𝔹², le point ((1,0), (0,1)) voit les deux témoins : erreur 0, contre 1/3 pour une lecture |
| « On peut remplacer C_q par qβ » | Losange 𝔹[ε]/(ε²) : β = 2 mais C₁ = 1, erreur 1/3 et non 0 |
| « Décider et restituer ont la même valeur » | Plats affines de 𝔽₃ : 0 contre 1/3 |

## Confrontation avec la famille 284

La [[3 - Veille OpenAI Math/openai-math-284|famille 284]] borne par couplage le coût de décision du mot manquant de CYC-0013 : q ≥ N/2 à erreur 1/3.
- **Même mécanisme.** C'est le théorème avec C_q = q : une lecture éclaire un mot.
- **Accord chiffré.** (N − q)/(2N − q) ≤ 1/3 équivaut à q ≥ N/2. Le contrôle à six mots sur douze est rejoué : 462 échantillons sur 924 évitent le trou, erreur 1/3.
- **Précision.** À cinq mots, la stratégie de la famille 284 répond « intact » avec probabilité 2/3 et donne 7/18. L'optimum est 7/19, en répondant « intact » avec probabilité 12/19. La fiche 284 ne prétend pas que 7/18 est optimal.
- **Apport.** La courbe entière de l'erreur, le passage d'une lecture à une évaluation qui voit plusieurs témoins, la condition de symétrie (implicite dans la famille 284, où tout mot est interrogeable), une minoration de la restitution, qui n'en est la valeur que sous la symétrie et quand la réponse désigne le témoin.
- **Non repris.** L'inférence quantique de la famille 284 n'a pas été auditée.

## Contrôles

Par énumération de tous les points, n = 1 et 2 (N = 4), calculs en mémoire :

| Semi-anneau | max \|A(z)\| | C₁, C₂, C₃ | Erreur optimale pour q = 1, 2, 3 |
|---|---|---|---|
| chaîne à 3 éléments (max, min) | 1 | 1, 2, 3 | 3/7, 1/3, 1/5 |
| 𝔹² | 2 | 2, 4, 4 | 1/3, 0, 0 |
| losange 𝔹[ε]/(ε²) | 1 | 1, 2, 3 | 3/7, 1/3, 1/5 |
| plats affines de 𝔽₃ | 2 | 2, 4, 4 | 1/3, 0, 0 |
| 𝒫(ℤ₃) | 2 | 2, 4, 4 | 1/3, 0, 0 |

Les cinq familles d'ensembles A(z) sont stables par translation. Ces contrôles donnent C_q. Les valeurs exactes du jeu ont depuis été calculées sur tous les arbres adaptatifs par trois programmes indépendants (CYC-0097), qui les confirment.

## Ce que la fiche ne dit pas

- Elle ne dit rien de P contre NP, ni d'un vérificateur qui lit le circuit.
- Elle vaut pour le prolongement masqué f̂. Sans le masque ou sans les carrés, une évaluation peut voir tout le cube.
- Elle ne traite que le pire cas, et le témoin uniforme. Une autre loi sur f n'est pas couverte.
- L'antériorité de la valeur exacte n'a pas été cherchée. L'argument est celui de l'aiguille et du minimax (Yao 1977), et la borne relative est celle de Fortnow et Sipser 1988. « Non cherché » ne veut pas dire « nouveau ».
- Les preuves n'ont eu qu'un lecteur.

## Ce que le carnet savait déjà

Requêtes par le sens (`mots_sens.py -k 10`, index du 15 décembre 2026) :
- « erreur optimale pour distinguer la fonction nulle d'un témoin unique avec q requêtes en boîte noire » : la [[3 - Veille OpenAI Math/openai-math-284|famille 284]], le [[2 - Constatations du laboratoire/2026-11-29-blocage-temoin-choisi-par-oracle|blocage du témoin choisi par oracle]] (lu : il porte sur le choix d'un témoin canonique, pas sur le compte des requêtes), la famille 004, la veille CIKP 2008.
- « valeur exacte d'un jeu de couverture, union de q ensembles, principe minimax de Yao » : des fiches de veille sans rapport direct. Par les mots (`memoire.py mots "minimax Yao couverture"`), la famille 284 seule ressort.
- « épreuve interactive en boîte noire, région exacte complétude et sûreté, le prouveur n'apporte rien » : la famille 284, la [[2 - Constatations du laboratoire/2026-12-01-resolution-ip-pspace-par-l-arithmetisation|résolution d'IP = PSPACE]], la fiche du masque (étage 3).
- « restituer le témoin plutôt que décider, coût en requêtes » : la veille CIKP 2008, la famille 284, le blocage du témoin choisi par oracle.

En bref : le carnet avait la borne de décision à erreur 1/3 pour une lecture mot par mot, et la borne qβ/2ⁿ de la fiche du masque. Il n'avait ni la valeur exacte, ni la condition de symétrie, ni la minoration de la restitution, ni la région (c, s).

## Pièces

- [Rapport du contre-auditeur](../../../laboratoire/02_LITERATURE/passe-objet-manquant-2026-12-11/O-contre-audit.md) : preuves complètes du théorème sur H et G_a, de l'erreur optimale, de la restitution et de la version interactive ; recalculs.

## Sources

- Fortnow et Sipser 1988, *Information Processing Letters* 28(5), p. 249-251.
- Yao 1977, *Probabilistic computations: toward a unified measure of complexity*.
- Lund, Fortnow, Karloff et Nisan 1992.

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-12-15-le-masque-rend-le-prolongement-idempotent-muet|Le masque rend le prolongement idempotent muet · Consolidation de la proposition M et du théorème sur H et G_a]] (résout la question laissée en attente, l'erreur optimale à q évaluations, par la valeur exacte (N − C_q)/(2N − C_q) sous la symétrie des deux rails, pour le prolongement construit dans)
- prolonge : [[3 - Veille OpenAI Math/openai-math-284|Famille 284 · Combien de lectures faut-il pour trouver un mot manquant ?]] (généralise le couplage de la décision du mot manquant, où une lecture voit un mot, au cas où une évaluation voit un ensemble de témoins, pour la borne établie dans)
- précise : [[2 - Constatations du laboratoire/2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler|L'objet manquant · Garder « il existe », c'est additionner sans cumuler, et alors rien ne s'amplifie]] (précise la réserve sur la sûreté d'une épreuve de somme idempotente par la région exacte des couples complétude et sûreté en boîte noire, pour la passe consignée dans)
- compare : [[2 - Constatations du laboratoire/2026-12-01-resolution-ip-pspace-par-l-arithmetisation|Résolution · Un vérificateur rapide peut-il se laisser convaincre de tout ce que calcule l’espace polynomial ?]] (compare la boîte noire idempotente, où le prouveur n'apporte rien, à l'épreuve de somme sur un corps décrite dans)

## Liens Obsidian

- Concept : [[Concepts/Tester une preuve avec accès à une boîte noire|Tester une preuve avec accès à une boîte noire]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-15-erreur-optimale-a-q-evaluations-du-prolongement-masque.md`](../../../fiches/2026-12-15-erreur-optimale-a-q-evaluations-du-prolongement-masque.md)
