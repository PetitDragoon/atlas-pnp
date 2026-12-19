# CYC-0087 · Notes de la direction (transmises à aucun explorateur)

## Origine de la piste

Le cycle vient de la route « Montrer qu'une réfutation est longue ». Sa fiche de cadrage est [le blocage de la borne qui tombe quand le système monte d'un cran](../../../fiches/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md), transformation T3. L'auteur du carnet a donné son accord le 7 décembre 2026 (« Oui, ouvre le cycle »).

Le blocage nommé est l'« échelle sans borne ». Chaque degré fixé se traite en temps polynomial, mais le nombre de degrés n'est pas borné. Le démenti de pequalnp (article A-393, [fiche du 6 décembre](../../../fiches/2026-12-06-pequalnp-tranche-de-clique-et-annonce-p-egale-np.md)) en donne un témoin sur G_{3,2}, sans preuve que la croissance continue.

## Transformation qui ouvre la piste

On ne cherche pas un certificat de bas degré. On remplace cette recherche par une propriété locale du graphe : les petits voisinages se colorient. L'absence de coloration globale est garantie par un invariant topologique (géométrisation, local-global).

## Méthodes pressenties (ne pas transmettre à C ; A les reçoit par la littérature, B par la carte)

1. **Romero et Tunçel (2022, arXiv:2212.05365).** Si χ(G) = k + 1 et si la maille vérifie g > 4k, il n'existe pas de certificat du Nullstellensatz de degré d tant que d + k − 1 < g/(4k). Leur preuve repose sur un fait : les petits voisinages sont des forêts. Idée à éprouver : « voisinages biparts » à la place de « forêts », avec la maille impaire à la place de la maille. Les G_{k,r} ont une maille de 4 et une maille impaire min(2k + 1, 2r + 3) `[à vérifier]`.
2. **Bornes de degré par conception (designs) ou cohérence locale.** On construit une fonctionnelle linéaire sur les monômes de degré ≤ d qui annule les multiples de chaque axiome. Pour la coloration : Lauria et Nordström (2017), et Conneryd et ses coauteurs (2023) avec leur idée nouvelle pour les grandes mailles.
3. **Borne topologique du nombre chromatique** (Stiebitz 1985 ; méthode décrite dans la [fiche Kneser](../../../fiches/2026-12-03-resolution-kneser-par-borsuk-ulam.md)). Elle garantit l'absence de coloration globale. À tester : un certificat de bas degré donnerait-il un objet que la topologie interdit ?
4. **Calcul exact.**
   - Le degré minimal du Nullstellensatz est le plus petit d pour lequel 1 appartient à l'espace engendré par les m·p, où m parcourt les monômes multilinéaires et deg(m·p) ≤ d.
   - On peut réduire par les symétries : le groupe diédral du cycle, et les permutations des couleurs.
   - Le codage de Bayer (x_v³ = 1) est une alternative à ne pas confondre avec le codage booléen figé.
   - Le programme est à écrire par le laboratoire ; aucun code tiers ne doit être exécuté.
   - Méthode reprise du cycle 32 (`laboratoire/07_EXPERIMENTS/certificats/degre.py`).
5. **Risques connus.**
   - Sur 𝔽₂, le codage de Bayer donne des certificats de degré 1 pour les roues impaires (Li, Lowenstein et Omar). Le codage booléen est différent, mais le cas de la caractéristique 2 demande une attention particulière.
   - De Loera et ses coauteurs n'ont trouvé que des certificats de degré 4 sur les graphes qu'ils ont testés : la croissance n'est pas acquise.

## Critère de progrès et plafond

- **Progrès attendu, local.** Une minoration f(k) → ∞ démontrée pour un corps fixé, ou une famille de certificats de degré borné qui renverse la lecture du démenti. Dans les deux cas, les petites valeurs doivent être calculées exactement.
- **Pièce qui le constaterait.** La démonstration, son audit et le programme de calcul exact rejoué.
- **Plafond : 9 appels d'agents** :
  - bibliothécaire, C, A et B ;
  - seconde recherche avec les mots de C ;
  - rédacteur (démonstration et expérience) ;
  - contradicteur, formaliseur, auditeur.

  Enveloppe : environ 1,1 à 1,2 million de tokens. Motifs : quatre rôles d'exploration exigés par le protocole 2, quatre rôles de revue distincts, et une seconde recherche. Aucun appel de réserve. Si un appel échoue, la direction suspend plutôt que d'élargir.
- **Niveau 4 visé si la confrontation dégage un lemme formalisable.** Exemples :
  - la maille impaire de G_{k,r} ;
  - « tout sous-graphe induit sur moins de s sommets est 3-coloriable » ;
  - le lemme de transfert des voisinages biparts sur un cas fini.

  La proposition Lean doit être figée (`labo.py figer-cible`) avant la phase 6.

## Critère d'arrêt (pour `pilotage.py piste`)

- **Fermer la transformation T3 pour ce codage** si l'on exhibe des réfutations du Nullstellensatz de degré borné pour tout k sur un corps : l'échelle était une limite de la méthode employée par pequalnp, pas une propriété de la famille.
- **Réexaminer**, si la minoration n'est obtenue que pour le Nullstellensatz, la question du calcul polynomial, puis celle de la taille.

## Réserves de l'orchestration, intégrées le 7 décembre 2026 après l'accord de l'auteur (« Oui, les trois »)

- **Système, corps et codage.** L'énoncé figé les fixe : codage booléen B, S, U, A ; Nullstellensatz et calcul polynomial définis séparément ; 𝔽₂ et ℚ. Les sources n'emploient pas toutes le même codage : le codage de Bayer chez De Loera et ses coauteurs, et peut-être un autre chez pequalnp. Toute comparaison de valeurs doit nommer le codage.
- **Le calcul exact s'arrêtera vite.**
  - Sur la famille G_{k,k−1}, il y a 11, 22 et 37 sommets pour k = 2, 3 et 4, soit 33, 66 et 111 variables.
  - Le nombre de monômes multilinéaires de degré au plus 5 dépasse 10⁶ dès 66 variables.
  - Seuls deux ou trois membres seront calculables, même avec la réduction par symétrie. La preuve doit porter le poids.
  - **Plafond de calcul** pour l'expérience : G_{2,1} et G_{3,2}, sur 𝔽₂ et sur 𝔽₃, en au plus une heure de calcul par cas. Au-delà, on consigne l'arrêt sans l'étendre.
- **Échelle pour le bilan.** On connaît déjà des familles explicites de degré linéaire (Lauria et Nordström 2017). Ce qui serait neuf, c'est le lemme de transfert « voisinages biparts » et son application aux graphes de Mycielski généralisés. Le bilan doit le dire tel quel.
