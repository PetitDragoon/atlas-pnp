# CYC-0094 · Seconde recherche avec les mots de C

Direction de la route « Importer une séparation algébrique », 11 décembre 2026, après l'ouverture des trois rapports (phase 5).

## L'idée de C, dans ses mots

1. **Lire la « case multilinéaire » plutôt que la composante de degré n.** C pose Y♭_x(X) = Σ_(k=n..D) Σ_(supp ν = S_x) Y^(k)_ν(X). C'est la somme, sur les analyses des composantes de degrés n à D, de celles dont les feuilles ont exactement le support S_x. Par le lemme B, Y♭_x(a) = c_x pour un circuit juste sur le cube.
2. **Poids scalaires.** Le circuit est exact, avec des constantes dans F_p. On prend donc W_μ = a^μ·Id (l. 339–341), sans le lemme de bord ni les §§ 4–5.
3. **Payer le degré dans la marge du tassement.** Une requête coûte Õ(D) au lieu de Õ(n) (l. 859–864). La longueur chargée après T époques laisse une marge n^(2τ/3) face à X₀ (l. 1076–1078). D'où D = n^(1+ε) pour tout ε < 199τ/300 = 2τ/3 − ξ/100.
4. **État initial, par une autre voie.** C plie les blocs en excès par des spécialisations à 0 et 1 : Φ_i(P) = Z_(i,0)(P|(1,0) − P|(0,0)) + Z_(i,1)(P|(0,1) − P|(0,0)). Il tronque aux ensembles J d'au plus k blocs, avec des poids w_|J| solutions d'un système triangulaire de diagonale 1, résoluble sur tout anneau. Coût : s·(3n)^k·poly(n), d'où D = n + o(n^σ / log n).

## Requêtes tapées et ce qu'elles ont rendu

Par le sens (`mots_sens.py --index ~/.cache/second-cerveau/pnp … -k 10`) :

- « Remplacer la case de degré n par la somme des arbres d'analyse filtrés par support, poids scalaires, marge du tassement ». Résultats : familles de la veille OpenAI 192, 306, 135, 256, 279, 200, 207, et deux fiches du 28 novembre sur les supports masqués. Aucune ne traite le rejeu d'OpenAI. L'index ne fait pas ressortir la fiche de cadrage du 8 décembre.
- « Pliage bloc par bloc par spécialisations 0 et 1, tronqué aux blocs en excès, poids triangulaires ». Résultats : familles 107, 156, 202, 090, 365, 330, et des fiches sur les blocs disjoints, les mesures partagées et le reste cubique. Toutes sont hors sujet.

Par les mots :

- `memoire.py mots "spécialisations pliage"` : aucune fiche ne contient les deux mots.
- `grep "sommes de support"` dans fiches/, laboratoire/05_PROOFS/DRAFTS/ et laboratoire/02_LITERATURE/ : la fiche de cadrage C-496 (8 décembre), la démonstration v2 du cycle 88, le dossier du bibliothécaire de ce cycle, et la fiche de veille openai-math-208 (hors sujet).
- `grep "trois spécialisations"` : v2 du cycle 88, § R4 (a) : « le pliage bloc par bloc, à trois spécialisations par groupe, 3ⁿ·s ». C'est le pliage complet, non tronqué.

Littérature : aucune requête nouvelle. Le contrôle du cadrage (`route-algebrique-2026-12-08/cadrage-c496-anteriorite.md`) et le dossier du bibliothécaire couvrent déjà les questions : bornes fonctionnelles, repliement, suites du texte d'OpenAI. Ils ne trouvent aucun antécédent publié.

## Ce que le carnet et la bibliographie avaient déjà

- **Points 1 à 3.** Ils étaient déjà dans le carnet :
  - la v2 du cycle 88, section « Ce qui reste de la réparation par les valeurs » : format Y^Σ, coût Õ(D), D ≲ n^(1+2τ/3), en `[Inférence d'échelle]` ;
  - la fiche de cadrage C-496 ;
  - le dossier du bibliothécaire, voie B.

  C les retrouve sans les avoir lus, avec deux apports :
  - une vérification ligne à ligne des l. 725–1293, avec une table de sept contraintes ;
  - la borne plus fine 199τ/300, qui tient compte de l'absorption des polylogs dans n^(ξ/100) (l. 836–838).
- **Point 4.** Il est en partie dans le carnet. Le pliage complet par trois spécialisations figurait dans la v2 du cycle 88, au coût 3ⁿ·s. La troncature à k blocs, avec des poids triangulaires, est nouvelle pour le carnet. Le bibliothécaire obtient la même fenêtre par une autre construction, les dérivées de Hasse, au coût C(2n + e, e)·poly(n). B trouve, de son côté, un pliage tronqué par spécialisations voisin de celui de C.

Verdict — déjà dans le carnet

Test — L'idée de C vaut si la démonstration établit trois choses :
- (i) l'algorithme par lots des l. 854–866 est la seule ligne des §§ 6–9 où le coût dépend du degré du circuit, après examen des candidats que C désigne : la reconstruction publique (l. 1088), le terme Z du lemme d'époque, et l'indexation des paramètres et des histogrammes à degré total non fixe (l. 298–299, 856) ;
- (ii) la longueur chargée des l. 1074–1078 tient pour ε < 199τ/300, ou pour ε < 2τ/3 si ρ est pris assez petit après ε ;
- (iii) la troncature du pliage donne exactement la fenêtre n + o(n^σ / log n), en caractéristique 2.

Elle serait réfutée par une ligne du texte qui exige W₀ = O(rn) exactement, et non o(2^T·X₀).
