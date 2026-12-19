# CYC-0088 · Notes de direction (transmises à aucun explorateur)

Lead de la route « Importer une séparation algébrique », 7 décembre 2026. Cycle ouvert avec l'accord de l'auteur du carnet (« Oui, vas-y », 7 décembre 2026), après la fiche de cadrage [2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits](../../../fiches/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits.md), transformation T1 (comptage modulaire).

## Méthodes pressenties

- Bürgisser 2024 (arXiv 2406.06217), remarque 4.5 et théorème 4.8 : sur F₂, les classes sans borne de degré se lisent comme P/poly et ⊕P/poly.
- Valiant–Vazirani non uniforme (NP/poly ⊆ ⊕P/poly) ; ⊕HC est ⊕P-complet (Valiant 2005).
- Critère d'algébrisation : Aaronson–Wigderson donnent un oracle avec NEXP^Ã ⊆ P^A/poly. Une étape qui ne lit que (V), ou (V) et (E) avec une extension de faible degré, algébrise. Elle ne peut donc pas porter seule une borne booléenne contre ⊕P. La branche doit lire (S) quelque part, et la question est de savoir si cette lecture survit au passage au fonctionnel.
- Hrubeš 2016 : multilinéariser coûte cher si VP ≠ VNP, donc aucun relèvement générique « fonctionnel ⇒ syntaxique » n'existe.
- Pronostic de la direction, à ne pas transmettre : l'étape qui place le circuit supposé dans la famille paramétrée Y(X) (§3, lemme 3.2) lit (S) et la composante de degré n. Elle casserait dès le premier pas, et le reste de la branche (réduction modulo p, résidus, comptage) ne lirait le circuit qu'à travers elle. Si c'est le cas, le résultat est négatif mais net : la branche de rejeu ne contient aucune étape « valeurs seules » réutilisable telle quelle.

## Piste et portée

- `pilotage.py piste --nouvelle --direction separation --portee locale`, avec `--methode-de CYC-0081` (dossier de sources du rejeu et lien Strassen–Bürgisser).
- Critère d'arrêt : si la première étape qui lit le circuit casse pour les circuits fonctionnels, et que les suivantes ne lisent le circuit qu'à travers elle, la branche de rejeu est fermée pour le passage au booléen. La route passe alors à une autre transformation : une mesure définie sur les fonctions du cube, ou la branche sans raccourcissement.

## Plafond et motivation

9 appels d'agents Opus distincts : C, bibliothécaire, carte, A, B, rédacteur, contradicteur, formaliseur, auditeur. La seconde recherche (recherche-c) et l'expérience sont confiées au rédacteur ou au bibliothécaire, sans dépasser 11 appels au total. Budget indicatif : 1,1 à 1,2 million de tokens, d'après les cycles 80 et 83.
- Pertinence : la question est celle que la fiche de blocage de la partie multilinéaire range sous « une version des preuves de VP ≠ VNP qui ne lise que les valeurs ».
- Nouveauté : aucune relecture publiée de ces branches n'a été trouvée.
- Faisabilité : le texte est local et déjà lu une fois.
- Vérifiabilité : chaque verdict renvoie à une ligne, et chaque « casse » demande un témoin explicite.
- Lean : utile seulement si un lemme local apparaît, par exemple « la composante de degré n d'un élément de I est arbitraire » ; la cible serait alors figée avant la phase 6. Niveau visé : 3.

## Remarques de l'orchestration (message du 7 décembre 2026)

- L'orchestration a refait à la main les constats 1 et 2 de la fiche de cadrage, ainsi que l'argument d'algébrisation (⊕P^Ã ⊆ NEXP^Ã ⊆ P^A/poly), et les juge justes. Ce n'est pas une relecture indépendante : la confier au contradicteur (phase 7).
- Échelle à dire au bilan : même réussie, la voie viserait « compter modulo 2 exige des circuits superpolynomiaux ». Cela entraînerait EXP ⊄ P/poly (puisque ⊕P ⊆ PSPACE ⊆ EXP), mais pas P ≠ NP. Le cycle reste une lecture de portée locale.
- Décision de l'auteur relayée par l'orchestration : « Oui, les trois ». Elle concorde avec l'accord donné dans la session de route (« Oui, vas-y »).

## Coexistence

Aucun autre cycle n'est touché. Bibliographie dans `memoire/bibliographie-a-integrer/2026-12-07-route-algebrique-cyc88.csv`. Aucune réindexation.
