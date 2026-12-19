# CYC-0085 · Notes de la direction (transmises à aucun explorateur)

## Origine de la piste

Bilan du cycle 84 ([fiche](../../../fiches/2026-12-04-la-masse-garantie-par-c-133-tend-vers-zero.md)) : la voie « C-133 comme témoin » est close (C-489) ; la nouvelle condition de réexamen du [blocage de la longueur 49](../../../fiches/2026-11-28-blocage-critere-faux-a-la-seule-longueur-calculee.md) demande un majorant de r_Q + r_K sur une queue de longueurs, ou un minorant de κ indépendant de n. Ouverture décidée par l'auteur le 4 décembre 2026 (« Oui, ouvre-le »), sur la proposition de la poser comme une transformation.

## Transformation qui ouvre la piste (orientation du 1er décembre 2026)

Passer de la loi d'un profil de coefficients sous ν à l'**analyse de Fourier sur le cube** : chaque coefficient a_S(F) = ⊕_{T⊆S} F(1_T) est une parité des valeurs de F sur la boule de Hamming de rayon 3 autour de 0. Tout caractère du profil est donc une parité de F sur une partie de cette boule. La distance Δₙ, ou la probabilité d'un événement linéaire (Q et K sont des réunions de systèmes linéaires homogènes), s'écrit avec les biais de ces parités sous ν : ν(Mx = 0) = 2^(−rang) Σ_{χ ∈ lignes de M} ν̂(χ). La question devient : **une fonction tirée uniformément dans Eₘ a-t-elle un petit biais sur les parités de ses valeurs dans la boule de rayon 3 ?** C'est une question d'équirépartition (petit biais, au sens de Vazirani et de Naor–Naor), dans la sphère de l'analyse sur le cube.

## Méthode pressentie (hors de spec)

- **Symétries exactes de Eₘ.** Translation des entrées x ↦ x ⊕ a, négation de la sortie, permutation des variables : gratuites (CYC-0017, fiche 54). La négation de sortie annule le biais des parités sur un nombre impair de points, mais les coefficients a_S, |S| ≥ 2, sont des parités sur 2^|S| points (nombre pair) : elle ne suffit pas. Aucune symétrie gratuite connue ne déplace un seul coefficient quadratique (ajouter x_i x_j coûte deux portes).
- **Translations bon marché.** Eₘ₋ₖ ⊕ H ⊆ Eₘ pour H de coût k. La tension est celle du cycle 84 : la croissance explosive de |Eⱼ| (C-488) concentre ν sur le « bord » de Eₘ, si bien que les injections Eₘ₋d ⊕ H ne contrôlent qu'une part θₙ ≈ 0. Il faut un argument qui ne passe pas par la comparaison de |Eₘ₋d| et |Eₘ| : par exemple un couplage, sur le bord lui-même, entre F et F ⊕ x_i x_j, ou un argument de normes de Gowers.
- **Angle des preuves naturelles.** [Inférence] Si Q ou K distinguait ν de l'uniforme avec un avantage fixe, ce serait un test de taille polynomiale en n, lisant O(n³) valeurs, qui sépare les fonctions de circuits de taille 2^(βn)/(cn) des fonctions aléatoires. La comparaison avec Razborov–Rudich (fiche 03) et Chow 2011 ne s'applique pas directement : ν n'est pas la loi d'une famille pseudo-aléatoire. À examiner sans conclure trop vite.
- **Barrière de localité** (veille) : les règles ne lisent que la boule de rayon 3.

## Ce que le carnet savait déjà (requêtes de la direction avant ouverture)

- Mots : « petit biais », « équirépartition », « Fourier cube », « pseudo-aléatoire circuit ».
- Sens : trois questions (coefficients de degré deux sous l'uniforme des petits circuits ; distance à l'uniforme par Fourier ; test local qui distingue un petit circuit du hasard).
- Rendu principal : la [fiche 54](../../../fiches/54-loi-du-poids-cubique-dans-la-boule.md) (CYC-0017) bute **exactement sur le même ingrédient** : la loi d'un profil de coefficients sur toute la boule quand m/n → ∞ (« il manque une borne sur les fréquences Pⱼ »). Les fiches 52, 03, la veille Hirahara 2018, la veille sur la barrière de localité, la fiche Gowers quantitatif. Rien sur l'équirépartition des classes de circuits.
- [Inférence] Une issue (a) déciderait aussi C-169 (collisions du préfixe cubique, CYC-0017) dans le sens de la conjecture, et toucherait C-145. Ne pas le dire aux explorateurs ; le vérifier au bilan.

## Pronostic de la direction (non transmis)

[Inférence] Issue (a) attendue : κ ≈ 0,815 à n = 4, j = 6, et le profil a 2^(n³/6) valeurs pour |Eₘ| ≈ 2^(Θ(m log m)). Si c'est le cas, les deux règles ne témoignent de rien et la branche « Q et K » se ferme. Le gain serait l'outil (équirépartition d'un profil local sous ν), réutilisable pour CYC-0015 et CYC-0017.

## Points à surveiller

- **ν n'est pas échantillonnable** à grande longueur : un tirage de circuits aléatoires de taille m n'est pas l'uniforme des fonctions distinctes. Toute expérience par simulation doit le dire.
- n = 5 exact : |Eⱼ| sur 2³² tables, faisable seulement pour de petits j.
- Les seuils : 7/4 pour r_Q + r_K, 7/8 pour la masse commune ; ne pas les confondre avec 1/4.
- L'idée de C, si elle diffère : à garder à la confrontation.

## Plafond et priorité

Priorité : moyenne-haute. La question ferme ou ouvre la condition de réexamen d'un blocage, et l'ingrédient manquant est commun à trois cycles (11, 15, 17). Plafond cumulé : 9 appels d'agents (C, bibliothécaire, A, B, seconde recherche si l'idée de C n'est pas retrouvée, rédacteur, contradicteur, formaliseur, auditeur). Progrès attendu : l'une des issues (a), (b), (c), au moins partielle, avec une expérience exacte à n = 4. Pièces qui le constateraient : `demonstration`, puis `audit`. Si aucune des trois issues n'est atteinte, arrêter après la confrontation et nommer l'ingrédient manquant.

## Pronostic révisé (4 décembre 2026, après le dossier de littérature, avant toute lecture du rapport scellé de C)

Le bibliothécaire signale l'événement « une variable inessentielle » : Q et K y acceptent, sa masse sous U_π est minuscule, et ν(∃ i inessentielle) ≥ δ > 1/8 sur une queue ferait témoigner les deux règles (issue b), donc réfuterait C-090 pour ce couple. [Inférence de la direction, heuristique non démontrée] Un comptage à la Shannon suggère que cette masse **ne tend pas vers zéro** : le nombre de circuits de taille s sur n entrées varie comme (s + n)^(2s), si bien que retirer une entrée ne divise ce nombre que par (1 + 1/(s+n−1))^(2s) → e² ; dans un circuit typique, chaque entrée est lue un nombre de fois proche d'une loi de Poisson de paramètre 2, nul avec probabilité e⁻² ≈ 0,135. Si la loi des fonctions distinctes suivait celle des descriptions sur ce point, une fonction typique de Eₘ ignorerait environ n·e⁻² variables, et r_Q, r_K → 0. Ce serait l'issue opposée au pronostic initial. Le point dur est le passage des descriptions aux fonctions distinctes (comptages connus seulement à 2^(O(m)) près). Je verse cette question à la carte comme obligation O5, sans l'heuristique chiffrée dans l'énoncé.

## Après la confrontation (4 décembre 2026)

Aucune issue de R2 n'est atteinte. Je ne m'arrête pas comme ces notes le prévoyaient : l'énoncé (« Réussite ») demande, pour un résultat partiel, l'énoncé démontré et l'ingrédient manquant, et la confrontation dégage des énoncés démontrés qui expliquent les blocages des cycles 15, 17, 22 et 27. La phase 6 rédige ce résultat partiel. Le pronostic révisé (une part fixe de variables inessentielles) est contredit par les valeurs exactes et par les trois explorateurs. Appels utilisés : 4 sur 9 (la seconde recherche a été faite par la direction) ; restent rédacteur, contradicteur, formaliseur, auditeur.
