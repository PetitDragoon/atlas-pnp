---
aliases:
  - "La masse garantie par C-133 tend vers zéro : le passage au cube (cycle 84)"
origine: "laboratoire"
releve: "2026-12-04"
source: "fiches/2026-12-04-la-masse-garantie-par-c-133-tend-vers-zero.md"
---

# La masse garantie par C-133 tend vers zéro : le passage au cube (cycle 84)

Statut — Résultat reproduit, niveau 3 (démontré avec constantes, critiqué, audité, expérience exécutable). Mécanisme publié dans son principe (Chow 2011) ; constantes, exposant et seconde preuve propres au cycle. Ne touche ni Bₙ + Rₙ, ni C-090, ni P contre NP.  
Relevé — 2026-12-04  
Mots-clés — Mission Floki, cycle 84, longueur 49, critère de CYC-0011, θₙ, isopérimétrie des arêtes du cube, Plünnecke–Ruzsa, sommes de parties, combinatoire additive, comptage de Shannon, coût d'un minterme, Chow, preuves presque naturelles, corbeau, probabilités  
Concepts — borne, meta, transfert, verification

## Questions et réponses

**La part θₙ des fonctions calculables avec d portes de moins tend-elle vers zéro ?** Oui, et très vite. Pour c ≥ 1 et β ∈ (0, 1), θₙ ≤ (Lₙ/2ⁿ)^binom(n,2), soit 2^(−(1−β)n³/2·(1−o(1))). Pour (c, β) = (1, 1/4), la première longueur admissible est n = 103, où θ₁₀₃ ≤ 2^(−412 571) ([C-488](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-488)).

**Qu'est-ce que cela change au blocage de la longueur 49 ?** La minoration de rejet que garantit [C-133](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-133) devient vide, et les majorants de C-128 et C-129 aussi. Mais la question de réexamen de la fiche était mal posée : le bon seuil n'était pas 1/4, et une minoration du rejet ne peut jamais réfuter C-090. Cette voie est fermée ([C-489](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-489)). La masse réellement rejetée reste inconnue.

**Qu'apporte le cycle de neuf, puisque Chow l'avait vu ?** Les constantes exactes dans notre modèle, l'exposant binom(n,2), et surtout une seconde preuve par la combinatoire additive (inégalité de Plünnecke–Ruzsa dans (F₂)^N). L'explorateur C l'a trouvée sans littérature, et la seconde recherche ne l'a retrouvée nulle part.

## En mots simples

On range les tables de vérité dans un immense cube : chaque table est un sommet, et deux tables voisines diffèrent en une seule case. Changer une case ne coûte que n portes. Donc, si l'on a d = n·binom(n,2) portes de plus, toutes les voisines, et les voisines des voisines, restent atteignables. Une inégalité classique du cube dit qu'un ensemble qui contient tant de voisinages complets doit être énormément plus gros. La petite classe est donc une poussière dans la grande.

C, parti sans rien lire, a pris un autre chemin. Il voit les tables comme des nombres qu'on additionne bit à bit. Ajouter d portes permet d'ajouter n'importe quelle « petite tache » de binom(n,2) cases. Si la petite classe n'était pas une poussière, les additions répétées de taches resteraient petites. Or elles remplissent tout. Deux bateaux partis de ports différents arrivent sur la même île.

## Ce qui manquait

- **Familles** — transformation, combinatoire
- **Sphère de départ** — complexité et algorithmes (compter des circuits de tailles voisines)
- **Sphère d'accueil** — combinatoire du cube (isopérimétrie) ; combinatoire additive (sommes de parties dans un groupe)
- **Outil** — L'inégalité des arêtes du cube, appliquée à l'ensemble des tables calculables, avec le coût d'un minterme ; en seconde preuve, Plünnecke–Ruzsa (Petridis 2012, théorème 1.1). — ancrage : « θₙ ≤ (log₂\|Eₘ\|/N)^binom(n,2) ≤ (Lₙ/N)^binom(n,2) » (démonstration v2, théorème 2)
- **Hypothèse qui rend l'outil applicable** — Une base complète, qui permet de modifier une valeur pour n portes. Avec une base monotone, le lemme du minterme tombe et le résultat ne se transporte pas (critique, tableau des transports).
- **Forme d'obstacle levé** — Le comptage direct ne connaît log|Eₛ| qu'à O(s) près, ce qui ne décide rien pour un écart d ≪ m/log m. Les deux transformations contournent ce défaut : l'isopérimétrie le répartit sur binom(n,2) pas, Plünnecke ne demande de compter que la petite classe.
- **Ce que l'outil ne donne pas** — Un minorant de θₙ ; la masse réellement rejetée sous ν (la vraie constante de domination κ peut valoir 0,815 quand θ = 0, à n = 4, j = 6) ; quoi que ce soit sur Bₙ + Rₙ.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : non analysé (`[Inférence]` le mécanisme est celui de Chow 2011, écrit pour les preuves « presque naturelles », à relire avant toute piste qui s'en servirait contre la barrière) ; algébrisation : sans objet.

## Résultat

| Cas | Énoncé | Source |
|---|---|---|
| β ∈ (0,1), c ≥ 1 | θₙ ≤ (log₂\|Eₘ\|/N)^binom(n,2) ≤ (Lₙ/N)^binom(n,2) ; log₂ θₙ ≤ −binom(n,2)·[(1−β)n − log₂(2β/c) − oₙ], oₙ ≤ 0 et oₙ → 0 | démonstration v2, théorèmes 1 et 2 |
| Sous 1/4 | à toute longueur admissible si β ≤ 14/15 ; pour n ≥ 2/(1−β) en général ; (1, 999/1000) non décidé de 22 à 29 | réponse à la critique, objection 1 |
| (1, 1/4) | n₀ = 103 ; θ₁₀₃ ≤ 2^(−412 571) ; 2^(−455 063) par Plünnecke (arithmétique exacte) ; θₙ ≤ 2^(−411 047) pour n ≥ 103 | démonstration, expérience |
| β = 1, c = 1 (hors domaine) | θₙ < 1/4 sauf aux longueurs 21 à 44, non décidées | démonstration, annexe des cas limites |
| β > 1 | θₙ = 1 à partir d'un rang | démonstration |
| Transports | autre base complète, constantes payantes, autre écart d (exposant ⌊d/n⌋) : oui ; base monotone : non ; autre loi : oui pour θₙ, non pour le lien avec C-129 et C-133 | critique |

## Ce que le carnet savait déjà

- La [[2 - Constatations du laboratoire/2026-11-28-blocage-critere-faux-a-la-seule-longueur-calculee|fiche du blocage]] portait l'estimation non vérifiée du contre-auditeur (« θ tend très vite vers zéro ») et la condition de réexamen « comparer θₙ(1 − o(1)) à 1/4 ».
- La [[2 - Constatations du laboratoire/2026-12-04-corbeaux-les-manques-des-blocages-face-au-catalogue|fiche des corbeaux]] esquissait l'argument isopérimétrique à partir de deux lignes du catalogue (Jukna 2012, Arora 2009) et d'une inégalité ajoutée par le juge.
- Requêtes du bibliothécaire (par les mots et par le sens, quatre questions) et de la seconde recherche : voir le [dossier de littérature](../../../laboratoire/02_LITERATURE/CYC-0084-litterature.md) et la [seconde recherche](../../../laboratoire/02_LITERATURE/CYC-0084-recherche-c.md). Le carnet n'avait ni Chow 2011, ni l'itération, ni les constantes, ni aucun emploi de Plünnecke.

## Pièces

[Énoncé](../../../laboratoire/01_PROBLEM/cycle-0084/spec.md) · [Confrontation](../../../laboratoire/03_EXPLORATION/CYC-0084-confrontation.md) · [Démonstration v2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0084-v2.md) · [Critique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0084-critique.md) · [Réponse](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0084-reponse.md) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0084-audit.md) · [Expérience](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0084-experience.md) · [Formalisation](../../../laboratoire/06_LEAN/CYC-0084/formalisation.md)

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-11-28-blocage-critere-faux-a-la-seule-longueur-calculee|Blocage · Le critère distributionnel survit-il au-delà de la longueur 49 ?]] (résout la condition de réexamen de la fiche : θₙ tend vers zéro, et la comparaison à 1/4 était mal posée)
- éprouve : [[2 - Constatations du laboratoire/2026-12-04-corbeaux-les-manques-des-blocages-face-au-catalogue|Les corbeaux : les manques des blocages face au catalogue des outils]] (éprouve le corbeau de la longueur 49 dans un cycle complet et retrouve son antériorité (Chow 2011))
- éclaire : [[1 - Fiches de fond/03-preuves-naturelles|Pourquoi une propriété fréquente des tables de vérité peut échouer]] (éclaire la grille des preuves naturelles : le même mécanisme sert chez Chow aux preuves presque naturelles, à relire)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-04-la-masse-garantie-par-c-133-tend-vers-zero.md`](../../../fiches/2026-12-04-la-masse-garantie-par-c-133-tend-vers-zero.md)
