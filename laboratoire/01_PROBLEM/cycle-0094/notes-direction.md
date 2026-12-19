# CYC-0094 · Notes de la direction

Ces notes ne sont transmises à aucun explorateur (protocole 2). Auteur : lead de la route « Importer une séparation algébrique ». Rédigées le 9 décembre 2026.

Cadrage : `fiches/2026-12-08-cadrage-c496-la-borne-d-openai-au-dela-du-degre-n.md`. Accord de l'auteur du carnet, relayé par l'orchestration le 9 décembre 2026 : « Oui, ouvre-le ».

## Méthodes pressenties

1. **Format par sommes de support.** On remplace Y par Y^Σ. Sa coordonnée x est la somme des coefficients de support S_x, sur tous les degrés t ≤ D, du polynôme non homogène. Par le lemme B, un circuit fonctionnel de degré ≤ D donne exactement π(c). Y^Σ est de degré ≤ 2D − 1 en les paramètres et n'est pas homogène.
2. **Rejeu à arbres de D feuilles (H1′).** On devine le degré t ≤ D et un arbre d'analyse à t feuilles, puis on valide que le support des feuilles est S_x. Le coût est Õ(D) par case au lieu de Õ(n) (l. 863–864).
   - Avec un coût Õ(rD) par équipe, la longueur chargée (l. 1072–1078) donne D ≲ n^(1+2τ/3).
   - V₀ (compilation l. 870, B = n^(0,2)) donne D ≲ n^(1,2−τ/3).
   - L'énoncé du lemme de rejeu (l. 310–326) dit « F de degré ≤ L/(2n) » : il devient L/(2D). Vérifier ce que cela change aux l. 1292 et 343–347.
3. **Constantes dans F_p seules.** Pour un circuit exact à constantes dans F_p, des poids scalaires suffisent (lemme R, C′). On n'a pas besoin du lemme d'évaluation au bord (l. 328–335), ni des §§ 4–5. **Frobenius** (v2 du cycle 88, « Objection 3 ») ne sert que pour des constantes dans une extension ou pour des circuits de bord : c'est une obligation secondaire.
4. **Repliement par dérivées de Hasse** (état initial). L'opérateur Z·D^(1+κ)_Z envoie Z^(1+κ) sur Z et annule les monômes mixtes du groupe. Son coût total est C(2n + e, e)·poly(n). Il donne D ≤ n + o(n^σ / log n). Le bibliothécaire du cadrage l'a contrôlé en caractéristiques 2 et 3 (`laboratoire/02_LITERATURE/route-algebrique-2026-12-08/cadrage-c496-anteriorite.md`).
5. **Portée booléenne.** Sur F₂, la classe couverte contient les circuits {∧ à deux entrées, ⊕} de profondeur en ∧ ≤ log₂ D. Elle se rééquilibre en profondeur O(log s · log D) (Valiant 1983, de mémoire).

## Pièges à surveiller

- Le lemme de rejeu est énoncé pour une application Y homogène de degré 2n − 1. Il faut vérifier que rien, dans les §§ 6–9, n'utilise l'homogénéité de Y ou le degré exact 2n − 1, au-delà des endroits relevés.
- L'agrégation par histogrammes de paramètres (l. 857–862) dépend du degré total r(2n − 1) des vecteurs d'exposants, qui devient r(2D − 1).
- Le rééquilibrage et l'homogénéisation : un circuit de taille s et de degré ≤ D donne ses composantes homogènes en taille O(s·D²). La taille admise devient donc M/poly(D).
- Ne pas confondre le degré formel deg [C] et le degré syntaxique.

## Plafond et budget

- Plafond : 8 à 10 appels d'agents Opus, plus une à deux reprises.
- Budget : 1,2 à 1,6 million de tokens. Le coût mesuré sera noté à la clôture.
- Priorité : c'est la seule ouverture de la route qui peut donner un énoncé démontré. Q4 (C-497) et I1 sont sans prise (passe du 8 décembre).

## Rôles prévus

| Rôle | Auteur au registre |
|---|---|
| C | Opus-C-cyc94 |
| bibliothécaire | Opus-bibliothecaire-cyc94 |
| A | Opus-A-cyc94 |
| B | Opus-B-cyc94 |
| seconde recherche | direction-route-algebrique |
| rédacteur | Opus-redacteur-cyc94 |
| contradicteur | Opus-contradicteur-cyc94 |
| formaliseur | Opus-formaliseur-cyc94 |
| auditeur | Opus-auditeur-cyc94 |

## Questions du bilan

Questions de la fiche transversale de la route Blocs, demandées par l'orchestration :
- si la mesure est petite, qu'obtient-on ?
- contre quel théorème démontré cela bute-t-il ?
