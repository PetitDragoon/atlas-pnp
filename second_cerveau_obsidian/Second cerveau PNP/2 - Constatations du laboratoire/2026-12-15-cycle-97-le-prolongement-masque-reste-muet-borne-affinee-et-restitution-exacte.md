---
aliases:
  - "Le prolongement masqué reste muet en boîte noire : au plus ν(S) témoins par évaluation, et une erreur de décision égale à (N − C_q)/(2N − C_q)"
origine: "laboratoire"
releve: "2026-12-15"
source: "fiches/2026-12-15-cycle-97-le-prolongement-masque-reste-muet-borne-affinee-et-restitution-exacte.md"
---

# Le prolongement masqué reste muet en boîte noire : au plus ν(S) témoins par évaluation, et une erreur de décision égale à (N − C_q)/(2N − C_q)

Statut — CYC-0097 clos au niveau 3 le 15 décembre 2026 (protocole 3, sans générateurs). Cycle de consolidation, ouvert sur décision de l'auteur du carnet : il a soumis à des intervenants distincts les deux résultats de la [[2 - Constatations du laboratoire/2026-12-15-le-masque-rend-le-prolongement-idempotent-muet|fiche du masque]] et de la [[2 - Constatations du laboratoire/2026-12-15-erreur-optimale-a-q-evaluations-du-prolongement-masque|fiche de l'erreur optimale]]. Résultat local, en boîte noire, dans un semi-anneau idempotent ; il ne porte pas sur P contre NP. [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0097-audit.md) · [démonstration validée, v2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0097-v2.md) avec les errata E1 et E2 de l'audit · affirmations C-560 à C-569. Antériorité non établie : aucun PDF n'a été ouvert.  
Relevé — 2026-12-15  
Mots-clés — Mission Floki, cycle 97, consolidation, semi-anneau idempotent, prolongement masqué, masque des termes croisés, indices distingués, témoins visibles, famille irrédondante, largeur d'un demi-treillis, invariant ν, carrés non absorbés, ensembles sans progression de trois termes, parties de ℤ₄, boîte noire, erreur optimale, jeu de couverture, symétrie des deux rails, décision, restitution, adaptativité, épreuve interactive, complétude, sûreté, 3-SAT, extraction de témoin, commutativité, plats affines, Fano, Lean  
Concepts — barriere, oracles, borne, decision, recherche, verification  
Repasse — 2026-12-15, direction du cycle 97 (Claude Fable 5.2), fiche écrite au format de la repasse

## Questions et réponses

**Si l'on prolonge une fonction booléenne dans un monde où 1 + 1 = 1 et qu'on l'interroge hors du cube, combien de témoins une question peut-elle voir ?** Très peu. Avec le prolongement masqué, une question voit au plus ν(S) témoins, un nombre qui ne dépend que du semi-anneau et qui vaut 1 dans une chaîne. Ce nombre est plus petit que la largeur que le carnet donnait jusqu'ici, et il n'est pas toujours atteint.

**Combien de questions faut-il pour savoir si un témoin est caché parmi N ?** Si C est le plus grand nombre de témoins que q questions voient ensemble, la plus petite erreur possible vaut (N − C)/(2N − C), pourvu que l'on puisse échanger les deux rails de chaque coordonnée. Trois programmes indépendants ont retrouvé cette valeur sur toutes les stratégies possibles des petits cas.

**Trouver le témoin coûte-t-il autant que savoir qu'il existe ?** Non, et le carnet se trompait d'un cran. Il donnait (N − C)/(N + 1) comme valeur de la restitution : ce n'est qu'une minoration. La valeur exacte dépend de ce que la réponse permet de distinguer, et peut être plus grande.

## En mots simples

On reprend l'image des deux fiches précédentes. Chaque question est un phare, la brume est le masque, et l'on cherche un bateau caché parmi N.

Le cycle a demandé à dix agents, chacun dans son coin, de refaire ou de casser les deux résultats. Personne n'a cassé quoi que ce soit, et trois choses ont bougé.
- **Le phare éclaire encore moins qu'on ne disait.** La bonne mesure n'est pas la largeur du semi-anneau, mais un nombre plus petit, ν. Et dans certains mondes, aucun phare n'atteint même ν.
- **Voir un bateau n'est pas le reconnaître.** Deux bateaux peuvent renvoyer la même lumière. La formule que le carnet donnait pour « trouver le bateau » n'était qu'un plancher.
- **Un calcul rapide demande de pouvoir ranger les facteurs.** L'extraction d'une solution de 3-SAT reste vraie sans commutativité, mais elle n'est plus rapide.

Rien de cela ne franchit le mur : un prolongement idempotent masqué n'amplifie rien, et le théorème ne dit rien d'un vérificateur qui lit le plan du navire.

## Ce qui a débloqué

- Familles : combinatoire, probabilités · sphère de départ : complexité et algorithmes (complexité en requêtes, épreuve interactive en boîte noire) · sphère visée : algèbre (semi-anneaux idempotents, ordre naturel, largeur)
- **Transformation** — Lire une évaluation hors du cube comme une somme dans l'ordre naturel, où tout terme sous le masque disparaît ; lire q évaluations comme un jeu de couverture du cube par des ensembles d'indices distingués.
- **Outil** — L'absorption (x ≤ h entraîne h ⊕ x = h) et la scission d'une somme ; le chemin fixe d'un algorithme sur la fonction nulle ; la translation du cube par l'échange des rails.
- **Forme d'obstacle levé** — Les deux résultats n'avaient eu qu'un lecteur chacun, la valeur du jeu n'avait jamais été calculée, et la borne par la largeur n'expliquait pas pourquoi certains semi-anneaux restaient en dessous.

## Résultat

**Cadre.** S est un semi-anneau commutatif, 0 ≠ 1, 0 absorbant, à addition idempotente. Entrées à deux rails Z_{i,0}, Z_{i,1} ; u_a = ⊗ᵢ Z_{i,aᵢ} ; masque H = ⊕_{a≠b} u_a ⊗ u_b ; prolongement f̂ = H ⊕ ⊕_{f(a)=1} u_a² ; G_a = f̂ pour f = δ_a ; D(z) = {a : G_a(z) ≠ H(z)} ; N = 2ⁿ. Les fiches précédentes notaient A(z) l'ensemble D(z).
- β(S) est la largeur : la taille maximale d'une famille dont aucun élément n'est sous la somme des autres.
- ν(S) est la taille maximale d'une famille y₁, …, y_m telle qu'aucun yᵢ² n'est sous la somme des produits croisés y_j y_k, j ≠ k.

**1 · Indices distingués** (C-560, C-561).
- |D(z)| ≤ ν(S) ≤ β(S), et β(S) ≤ ⌊log₂|S|⌋ si S est fini.
- Au plus 1 dans une chaîne. Au plus K s'il existe K applications additives vers des chaînes qui séparent S ; atteint dans 𝔹^K.
- Pour toute taille s ≥ 2, un semi-anneau de taille s atteint ⌊log₂ s⌋.
- ν est atteint si ν ≤ 2 ou si S est un treillis distributif. Il ne l'est pas toujours : dans 𝒫(ℤ₄), ν = 3 mais aucun point ne distingue trois indices, pour tout n.
- La largeur n'est pas la bonne borne : Λ = 𝔹[ε]/(ε²) a β = 2 et ν = 1 ; 𝒫(ℤ₃) a β = 3 et ν = 2.

**2 · Une évaluation** (C-563).
- f̂(z) = H(z) ⊕ ⊕_{a∈D(z), f(a)=1} u_a(z)² : la valeur ne dépend de f que sur D(z).
- La calculer coûte exactement |D(z)| requêtes à f au pire cas.
- D(z) se trouve sans requête, par l'arbre des préfixes, en au plus 1 + 2n|D(z)| tests d'égalité.
- f̂(z) détermine f sur D(z) si et seulement si aucun u_a² n'est sous H ⊕ la somme des autres carrés. C'est vrai sous des morphismes séparants (qui respectent ⊕ et ⊗) vers des chaînes et dans les treillis distributifs. C'est faux dans les plats affines de 𝔽₃.

**3 · Décision** (C-564).
- Pour distinguer f ≡ 0 d'un témoin unique avec q évaluations en des points d'un ensemble 𝒵, l'erreur optimale vaut (1 − κ_q)/(2 − κ_q), où κ_q est la meilleure couverture garantie à tous les témoins par une loi sur les réunions de q ensembles D(z).
- Si 𝒵 est stable par l'échange des deux rails de chaque coordonnée, κ_q = C_q/N, avec C_q la plus grande réunion. L'erreur vaut alors (N − C_q)/(2N − C_q).
- Sans cette stabilité, un seul nombre ne suffit pas. Dans 𝔹³ avec n = 3 et q = 2, les sept droites du plan de Fano et les trente-cinq triples ont la même couverture pour une évaluation, et des erreurs 4/13 et 2/7 pour deux.
- L'adaptativité n'apporte rien. Sans aléa, l'erreur vaut 0 ou 1.

**4 · Restitution** (C-565).
- Pour tout 𝒵, l'erreur est au moins L_q, qui vaut (N − M_q)/(N + 1) ou (N − M_q)/N selon qu'un arbre peut ou non restituer un témoin de plus en renonçant à répondre « aucun ». M_q compte les témoins qu'un arbre restitue.
- Sous la stabilité de 𝒵, l'erreur vaut exactement L_q.
- Si de plus la réponse désigne le témoin dans D(z), M_q = C_q et l'erreur vaut (N − C_q)/(N + 1).
- Dans les plats affines de 𝔽₃, n = 2 : 3/5 et 1/5 pour q = 1 et 2, contre 2/5 et 0 pour (N − C_q)/(N + 1).
- L'adaptativité peut aider la restitution : 1/5 contre 2/5 sur un ensemble de huit points.

**5 · Version interactive** (C-566). Les couples (complétude c, erreur de sûreté s) réalisables sont exactement ceux où s ≥ c·(1 − κ_q). Le prouveur et le nombre de tours n'apportent rien.

**6 · 3-SAT** (C-567).
- G_F = f̂ pour f l'indicatrice des solutions, sans commutativité. Donc F est insatisfaisable si et seulement si G_F = H, et tout point où ils diffèrent certifie la satisfaisabilité.
- Circuits de taille linéaire : 2r − 1 portes pour P_F, 7r − 5 pour H (r ≥ 2).
- Extraction d'une solution en exactement v tests d'égalité par les circuits, v comptant les variables qui ont au moins une occurrence ; ou en r évaluations de G_F en boîte noire, sans commutativité.
- L'énoncé tient sur la formule vide, la clause vide, les tautologies, les variables et les clauses répétées.

**7 · Nécessité des ingrédients.** Sans le masque, une évaluation lit « il existe » sur tout le cube. Sans les carrés, un point d'une chaîne distingue les 2ⁿ indices. Sans idempotence, sur les entiers, une évaluation rend f entière.

## Ce que le cycle corrige dans le carnet

| Ce que disaient les pièces | Ce qui est établi | Affirmation |
|---|---|---|
| \|D(z)\| ≤ β(S), « non toujours atteint » | \|D(z)\| ≤ ν(S) ≤ β(S) ; ν explique les cas où β n'est pas atteint | C-560 |
| — (conjecture de l'explorateur A : ν est toujours atteint) | Faux : 𝒫(ℤ₄) | C-562, réfutée |
| « L'extraction n'utilise pas la commutativité » | L'argument non ; les circuits de taille linéaire oui (faux dans les matrices booléennes 2 × 2) | C-568, réfutée |
| « (N − C_q)/(N + 1), valeur de la restitution » | Minoration ; valeur exacte sous symétrie donnée par L_q | C-569, réfutée |
| Séparation « par des chaînes » | Applications additives pour la borne ; morphismes multiplicatifs pour lire f sur D(z) | C-560, C-563 |
| « v tests » | v compte les variables qui ont au moins une occurrence | C-567 |

Les trois pièces ([[2 - Constatations du laboratoire/2026-12-15-le-masque-rend-le-prolongement-idempotent-muet|fiche du masque]], [[2 - Constatations du laboratoire/2026-12-15-erreur-optimale-a-q-evaluations-du-prolongement-masque|fiche de l'erreur optimale]], [rapport O](../../../laboratoire/02_LITERATURE/passe-objet-manquant-2026-12-11/O-contre-audit.md)) ont été corrigées phrase par phrase, selon la liste de l'audit (§ 10).

## Portée

- **Boîte noire seulement.** Le théorème ne dit rien d'un vérificateur qui lit le circuit : IP contient coNP en quittant le semi-anneau pour un corps.
- **Le prolongement f̂ seulement.** Les parties sur les jeux valent pour tout prolongement, avec ses propres ensembles D(z) ; les bornes de la partie 1 tombent sans le masque ou sans les carrés.
- **Coût en opérations, pas en bits.** Plusieurs exemples reposent sur des éléments de taille exponentielle.
- **Aucune ligne du tableau « Où la recherche bute » ne change.** Le résultat précise la barrière d'algébrisation du côté idempotent : sans soustraction, rien ne s'amplifie en boîte noire.
- **La piste se clôt comme outil local.** La seule échappée restante, un semi-anneau idempotent à égalité efficace qui distingue G_F de H avec une probabilité notable, équivaut à un algorithme pour SAT.

**Ce qui reste ouvert, dit par la démonstration et l'audit :**
- une description intrinsèque du maximum de |D(z)|, et son calcul même pour S fini ;
- une preuve à la main de la liste des familles maximales de 𝒫(ℤ₄), aujourd'hui établie par énumération exhaustive, retrouvée par quatre programmes ;
- la non-atteinte de ν dans 𝒫(ℤ₅) et 𝒫(ℤ₇) pour tout n (constatée pour n ≤ 3 ou 4) ;
- une formule fermée pour M_q, la valeur de la restitution sans symétrie, l'utilité de l'adaptativité quand tous les points sont permis ;
- le nombre optimal de tests pour trouver D(z), entre n + 1 et 1 + 2n|D(z)| ;
- le cas non commutatif, où seuls les circuits factorisés tombent dans les essais.

## Ce que le carnet savait déjà

Requêtes du bibliothécaire, de la seconde recherche et de l'audit (`mots_sens.py -k 10`, index du 15 décembre 2026) :
- « erreur optimale exacte pour chercher une aiguille parmi N avec q requêtes qui couvrent chacune un ensemble de candidats » : la fiche de l'erreur optimale, la fiche du masque, la [[3 - Veille OpenAI Math/openai-math-284|famille 284]].
- « prolongement d'une fonction booléenne dans un semi-anneau idempotent, test d'identité en boîte noire » : la fiche du masque, la fiche de fond 04, la [[2 - Constatations du laboratoire/2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler|passe du 11 décembre]], la [[2 - Constatations du laboratoire/2026-12-01-resolution-ip-pspace-par-l-arithmetisation|résolution d'IP = PSPACE]].
- « preuve interactive en boîte noire relativisée, région complétude et sûreté » : la résolution d'IP = PSPACE, les deux fiches du 15 décembre.
- « décider qu'un témoin existe sans pouvoir le restituer » : la fiche de l'erreur optimale, la veille CIKP 2008.
- Avec les mots de l'explorateur C (« lemme des paires », « absorption », « antichaîne », « test de groupe ») : le rapport O et les deux fiches. Verdict de la seconde recherche : le mécanisme était déjà dans le carnet, avec la largeur à la place de ν.

En bref : le carnet avait les deux résultats, par un seul lecteur chacun. Il n'avait ni l'invariant ν, ni sa non-atteinte, ni la valeur exacte de la restitution, ni aucun calcul de la valeur du jeu.

## Le cycle en image, et les réflexes des agents

Dix agents, chacun avec une consigne étroite et un contexte neuf.
- **L'explorateur C** n'a reçu que l'énoncé, sans les réponses. Il a tout retrouvé seul, et il a apporté ce que personne n'avait : le monde où ν n'est pas atteint.
- **Les explorateurs A et B** ont trouvé le même invariant fin chacun de son côté, sous deux autres noms. Trois découvertes séparées du même objet valent mieux qu'une relecture.
- **L'expérimentateur** a écrit ses propres programmes sans lire ceux des autres, et a énuméré les 16 777 216 points de 𝒫(ℤ₄) pour départager A et C.
- **Le contradicteur** n'a reçu que l'énoncé et la démonstration. Dix objections, aucune bloquante ; deux ont fait corriger le texte.
- **L'auditeur** a tranché le seul désaccord entre le rédacteur et le contradicteur, en donnant raison à chacun sur une moitié, et il a relevé une erreur de la direction dans un tableau d'empreintes.
- **Réflexe à garder** : poser les questions sans les réponses dans l'énoncé figé. C'est ce qui a permis à C de contredire une conjecture au lieu de la confirmer.

## Provenance et coûts

- **Rôles.** Protocole 3, sans générateurs. Dix intervenants distincts, tous des agents Claude Opus 5.5 en contexte neuf : bibliothécaire, explorateurs A, B et C (C scellé jusqu'à la confrontation), seconde recherche, rédacteur (démonstration, puis réponse et v2), expérimentateur, contradicteur, formaliseur, auditeur (audit, puis relecture des dix affirmations). Direction : Claude Fable 5.2, qui avait écrit le rapport O et n'a donc tenu ni la démonstration, ni la critique, ni la formalisation, ni l'audit.
- **Relectures.** Toutes d'origine interne. Une relecture par une autre famille de modèles ou par un humain est conseillée avant toute communication extérieure, d'abord sur 𝒫(ℤ₄) et sur les parties 3 et 4.
- **Coûts mesurés (tokens d'agents).**
  - Bibliothécaire : 214 k ; seconde recherche : 192 k.
  - Explorateurs : A 227 k, B 160 k, C 176 k.
  - Rédacteur : 439 k, compte cumulé sur ses deux passes ; expérimentateur : 242 k ; contradicteur : 233 k.
  - Formaliseur : 155 k ; auditeur : 366 k, compte cumulé.
  - Total : environ 2,40 millions de tokens, pour 12 appels (dont deux reprises), plafond déclaré de 12. Fourchette annoncée à l'ouverture : 2,2 à 2,6 millions.
- **Calcul.** Le plus long : 𝒫(ℤ₆) pour n = 3, 5 min 49 s sur huit processus. La session de direction n'est pas mesurée.
- **Formalisation.** [Noyau.lean](../../../laboratoire/06_LEAN/CYC-0097/Noyau.lean) : 43 théorèmes sans `sorry` ni axiome déclaré, compilés avec le binaire approuvé (Lean 4.24.0) : monotonie, scission, irrédondance, ν ≤ β, 2^m ≤ |S|, localisation, critère des préfixes. Aucune cible n'avait été figée : le niveau 4 n'est pas revendiqué. Les parties 3 à 7 ne sont pas formalisées.
- **Pièces non figées.** La v2 et la réponse du rédacteur sont rattachées au cycle par leurs empreintes, citées dans les affirmations et dans l'audit.
- **Faiblesses de procédure relevées par l'audit.** Une seule famille de modèles ; la direction auteur d'une pièce consolidée ; aucun PDF ouvert ; cible Lean non figée ; la v2 n'a eu d'autre contre-lecture que l'audit ; deux empreintes échangées dans un tableau de la confrontation.

## Pièces

- [Énoncé figé](../../../laboratoire/01_PROBLEM/cycle-0097/spec.md), [carte](../../../laboratoire/01_PROBLEM/cycle-0097/carte.md), [notes de direction](../../../laboratoire/01_PROBLEM/cycle-0097/notes-direction.md).
- [Littérature](../../../laboratoire/02_LITERATURE/CYC-0097-litterature.md) et [seconde recherche](../../../laboratoire/02_LITERATURE/CYC-0097-recherche-c.md).
- Explorations [A](../../../laboratoire/03_EXPLORATION/TEAM_A/CYC-0097-A.md), [B](../../../laboratoire/03_EXPLORATION/TEAM_B/CYC-0097-B.md), [C](../../../laboratoire/03_EXPLORATION/CYC-0097-C.md) ; [confrontation](../../../laboratoire/03_EXPLORATION/CYC-0097-confrontation.md).
- Démonstration : [v1 déposée](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0097.md), [v2 validée](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0097-v2.md) (SHA-256 a940d057…1cfa).
- [Critique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0097-critique.md), [réponse](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0097-reponse.md), [audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0097-audit.md).
- [Expérience](../../../laboratoire/07_EXPERIMENTS/CYC-0097/experience.md) ; programmes dans `laboratoire/07_EXPERIMENTS/CYC-0097/`.
- [Formalisation](../../../laboratoire/06_LEAN/CYC-0097/formalisation.md).
- Registre : [C-560](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-560) à [C-569](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-569).

## Sources

- Ditor 1984 et Notaro 2025 : largeur d'un demi-treillis. Notices et résumé seulement.
- Scheinerman et Ullman 1997, proposition 1.3.4 : couverture fractionnaire d'un hypergraphe transitif. Connue par une citation.
- Fortnow et Sipser 1988 : argument de l'aiguille pour les preuves interactives relativisées.
- Bloniarz, Hunt et Rosenkrantz 1984 : difficulté coNP de l'équivalence, codage à deux rails, prolongement sans masque.
- Salem et Spencer 1942 : ensembles sans progression de trois termes, rapprochés de ν sur les singletons par la seconde recherche.
- Yao 1977 : principe minimax ; non utilisé par la démonstration, qui procède par conditionnement.

La liste des PDF à ouvrir avant toute annonce est dans les [lectures nécessaires](../../../laboratoire/02_LITERATURE/lectures-necessaires.md).

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-15-le-masque-rend-le-prolongement-idempotent-muet|Le masque rend le prolongement idempotent muet · Consolidation de la proposition M et du théorème sur H et G_a]] (renforce la borne par la largeur en |D(z)| ≤ ν(S) ≤ β(S), confirme la localisation et l'identité de 3-SAT par un cycle audité au niveau 3, et corrige la commutativité de l'extraction, pour le théorème de)
- résout : [[2 - Constatations du laboratoire/2026-12-15-erreur-optimale-a-q-evaluations-du-prolongement-masque|Combien de coups de phare pour voir un bateau caché ? · L'erreur optimale à q évaluations du prolongement masqué]] (démontre la valeur exacte de la décision par trois calculs indépendants de toutes les stratégies, et précise que la borne de restitution n'est qu'une minoration, pour le résultat de)
- résout : [[2 - Constatations du laboratoire/2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler|L'objet manquant · Garder « il existe », c'est additionner sans cumuler, et alors rien ne s'amplifie]] (résout la troisième porte laissée ouverte, en la ramenant à un algorithme pour SAT, et la première suite proposée (rédiger et faire relire la proposition M), pour la passe consignée dans)
- précise : [[2 - Constatations du laboratoire/2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide|Inventaire des transformations globales · Ce qui n'a jamais été évoqué, et pourquoi c'est vide]] (précise la troisième loi (sans soustraction, pas d'amplification) par un théorème audité en boîte noire, pour la loi énoncée dans)
- compare : [[2 - Constatations du laboratoire/2026-12-01-resolution-ip-pspace-par-l-arithmetisation|Résolution · Un vérificateur rapide peut-il se laisser convaincre de tout ce que calcule l’espace polynomial ?]] (compare la boîte noire idempotente, où ni le prouveur ni l'interaction n'apportent rien, à l'épreuve de somme sur un corps décrite dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Tester une preuve avec accès à une boîte noire|Tester une preuve avec accès à une boîte noire]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-15-cycle-97-le-prolongement-masque-reste-muet-borne-affinee-et-restitution-exacte.md`](../../../fiches/2026-12-15-cycle-97-le-prolongement-masque-reste-muet-borne-affinee-et-restitution-exacte.md)
