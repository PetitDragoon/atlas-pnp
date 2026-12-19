# CYC-0088 · Confrontation des explorations A, B et C (7 décembre 2026)

Rapports ouverts ensemble à la phase 5 :

- A (`CYC-0088-A.md`, énoncé et littérature) ;
- B (`CYC-0088-B.md`, énoncé et carte) ;
- C (dépôt `exploration-c`, énoncé seul, scellé jusqu'à cette phase ; empreinte 223fedd4…, recalculée et conforme, comme celles des six autres dépôts).

Littérature : `02_LITERATURE/CYC-0088-sources.md`. Seconde recherche avec les mots de C : `02_LITERATURE/CYC-0088-recherche-c.md`, verdict « retrouvée par la bibliographie » pour la thèse et la réparation par les valeurs. L'affinement au motif et le repli sur la borne linéaire n'y figuraient pas.

Numérotation. Les trois rapports ne numérotent pas les étapes de la même façon. On appelle ici **étape d'identification** le passage des l. 294–296, lues avec les l. 308, 329–330 et 344, de « un circuit de taille s pour f_n » à « c appartient à l'adhérence de l'image de Y ». C'est l'É3 de A et de C, et l'É2 de B.

## Verdict global

**Toute la branche survit, sauf l'étape d'identification, qui casse.** Les trois explorateurs, partis de contextes différents, arrivent au même verdict :

1. Le circuit supposé n'entre dans la chaîne qu'une fois, sous forme de structure (S). Il y devient un point de l'image du format universel Y.
2. Aucune étape ne lit de valeur du circuit sur le cube (sorte V). Les lectures non booléennes (sorte E), aux l. 517–530 et 699–723, portent sur le format universel T_X et non sur le circuit. Le décalage en conseil de la l. 522 lit la cible.
3. **La première étape qui casse est l'identification.** Le témoin vaut sur tout corps, F₂ compris : on ajoute à un circuit syntaxique un terme (Z_(1,0)² − Z_(1,0))·Z_(2,0)⋯Z_(n,0). Le circuit coïncide avec f_n sur tout le cube, mais sa composante de degré n perd une case du motif.
4. Les étapes en aval (réduction modulo p, fibre, courbe, résidus et Cartier, rejeu) restent vraies. Elles portent alors sur le point c′ fourni par le circuit, qui n'est plus c. La conclusion e_∗Ω = 0 tombe avec l'identification.
5. **Ce que la branche lit vraiment de la composante de degré n, ce sont les seules cases du motif** : les coefficients des monômes Z_(1,x₁)⋯Z_(n,xₙ). En effet, F est « la contraction avec table symbolique (emplacements indexés par x, autres emplacements ignorés) » (l. 743). A, B et C l'ont trouvé chacun de leur côté, sur la même ligne. Le bibliothécaire ne l'avait pas vu.
6. **Les deux réparations échouent**, et pour des raisons concordantes.
   - Convertir le circuit fonctionnel en circuit syntaxique est impossible sous forme générique (Hrubeš 2016). Pour f_n, c'est circulaire : cela revient à la borne fonctionnelle visée.
   - Changer de format pour lire des valeurs casse à l'évaluateur de Kronecker (l. 517–530), qui demanderait l'extension multilinéaire hors du cube. Cela casse aussi au traitement par lots (l. 854–868, l. 1292), où une requête coûterait son degré.

Le critère d'arrêt de la piste est donc atteint. La première étape qui lit le circuit casse pour les circuits fonctionnels, et les suivantes ne le lisent qu'à travers elle. La branche de rejeu est fermée pour le passage au booléen.

Ce résultat est négatif, mais il s'accompagne de deux acquis positifs. Il y a d'abord un seuil exact : la lecture est juste si et seulement si le « défaut de repliement » est nul, ce qui est le cas en degré formel ≤ n. Il y a ensuite une question qui éprouve la preuve d'OpenAI elle-même (point 5 ci-dessus et § Questions).

## Verdicts par explorateur

| | A | B | C |
|---|---|---|---|
| Lieux du circuit | É0–É3 seulement ; P est un point quelconque de la fibre (l. 444–449), pas le circuit | É0–É2 ; É3–É5 lisent le circuit à travers c′ et le point P de sa fibre | É1–É3 ; après, le texte ne nomme plus aucun circuit (l. 503 : pôles possibles) |
| Aucune lecture V | oui | oui (constat O2) | oui |
| Première cassure | identification (son É3) | identification (son É2) | identification (son É3) |
| Témoins | T1 : une porte (Z_(1,0) → Z_(1,0)²), qui fausse 2^(n−1) cases ; T2 : forme de l'énoncé, qui fausse une case ; T3 : contre-témoin hors motif | W1 = C₀ : deux portes (carrés sur le groupe 1), composante de degré n **nulle** ; W2 : forme de l'énoncé ; C_kill, C_ord | C'' : forme de l'énoncé ; C' : contre-témoin hors motif |
| Constat 1 | démontré (lemme A), avec la version au motif | démontré (lemme 1), avec le seuil exact I^(n+1) ⊆ 𝔪^(n+1) | utilisé tel que donné par l'énoncé |
| Apport propre | **Lemme B** : l'hypothèse fonctionnelle fixe la *somme* des coefficients de support S_x (sorte V, lisible par Möbius) ; la case du motif en diffère du défaut δ_x, qui ne vit qu'en degré ≥ n + 1. **Seuil exact** : la lecture tient en degré formel ≤ n et casse dès n + 1 (300 tirages : 0 violation au degré ≤ n). **Proposition C** : survie de la branche pour tout circuit à motif juste, avec une réserve sur le corps des constantes | Calcul explicite de la conclusion avec C₀ (c′ = 0, F(0) = 0, d'où F(c)Ω = e_∗Ω) ; traduction booléenne la plus complète (⊕P ⊄ P/poly ⇒ PSPACE ⊄ P/poly) ; filtre d'algébrisation cohérent : la seule étape non algébrisante est celle qui casse | Réparation par les valeurs sur F₂ par Möbius : une évaluation complète, d'ordre M, par requête, ce qui ramène à la borne linéaire que le texte écarte (l. 161–162) ; filtre par la relativisation |
| Réparation par les valeurs, borne de degré | D ≲ n^(1+2τ/3), `[Inférence d'échelle]` | D ≤ n^(1+δ), `[Inférence]` | — (D jusqu'à 2^M, hors budget) |
| Programme | `07_EXPERIMENTS/CYC-0088/explorateur-a/r5_motif.py` (n ≤ 4, ℤ et F₂) | `07_EXPERIMENTS/CYC-0088/explorateur-b/composante_lue.py` (n ≤ 3, ℤ, F₂, F₃, GF(256)) | brouillon non conservé (n = 2, 3, ℚ et F₂) |

**Contrôle de la direction.** J'ai refait à la main le lemme A, le lemme B (B1 par unicité du représentant multilinéaire, B2 par le décompte des exposants) et le calcul des quatre témoins. Je n'y ai trouvé aucune erreur. J'ai relu dans la source les l. 161–167, 743–746 et 855–862 : la lecture au motif y est explicite. Cette relecture ne remplace pas la critique.

## Prémisses communes

- La preuve est prise comme correcte dans le cas syntaxique (périmètre de l'énoncé).
- La lecture de la l. 743 : F ne lit que les cases indexées par x.
- L'homogénéisation en O(s·n²) (Bürgisser 2024, prop. 2.2), qu'aucun des trois n'a relue.
- Les résumés de Hrubeš 2016, de Forbes–Kumar–Saptharishi 2016 et d'Aaronson–Wigderson 2009 ont été lus en résumé seulement.

## Mécanismes distincts et désaccords

1. **Forme de la cassure.** A la décrit par le défaut δ (seuil en degré n + 1). B la décrit par la destruction totale de la composante de degré n (C₀), et C par une perturbation ciblée d'une case. Ces trois descriptions sont compatibles. Le lemme B de A est le plus précis : il dit exactement quelle quantité V l'hypothèse fonctionnelle fixe, et de combien la quantité S lue s'en écarte.
2. **Y a-t-il une borne fonctionnelle qui survit ?** Les rapports divergent en apparence. B écrit : « aucune borne sur la taille fonctionnelle ne sort de la branche ». A en tire une : tout circuit fonctionnel de degré formel ≤ n, ou de défaut nul, a une taille supérieure à 2^(n^σ)/O(n²). Les deux énoncés sont compatibles, car celui de B porte sur les circuits fonctionnels généraux. Celui de A demande deux choses : la version renforcée au motif (proposition C), et une hypothèse sur le corps des constantes, qui reste ouverte pour les constantes algébriques de grand degré. Il est à éprouver.
3. **Barrière.** C invoque la relativisation, A et B l'algébrisation. Les deux s'appliquent ; l'algébrisation est le filtre le plus fort, et c'est celui que le carnet retient.
4. **Échelle booléenne.** B : ⊕P ⊄ P/poly ⇒ PSPACE ⊄ P/poly, ce qui entraîne EXP ⊄ P/poly. L'orchestration avait écrit « au mieux EXP ⊄ P/poly » ; la forme de B est plus précise et compatible. Aucun des trois n'en tire P ≠ NP. Et l'échelle ne vaut que si la branche survivait en entier, ce qui n'est pas le cas.
5. **Réparation par les valeurs.** Les trois concordent : la rupture principale est l'évaluateur de Kronecker, puis la boucle par lots. Les bornes de degré de A et de B (D ≲ n^(1+O(τ))) sont des estimations d'échelle, non démontrées.
6. **Correction du dossier du bibliothécaire.** A corrige deux lignes : le point P n'est pas « le circuit de bord », et ce qui décide n'est pas « toutes les coordonnées » mais les cases du motif.

## Idée de C

Selon la seconde recherche, la thèse de C (consommation unique, identification, témoin) et sa réparation par les valeurs (Kronecker, degré par requête) étaient **retrouvées par la bibliographie**. A et B les retrouvent aussi. L'affinement au motif (D2 de C) était absent du carnet et du dossier ; A et B l'ont trouvé de leur côté sur la même ligne 743, ce qui en fait un résultat robuste du cycle.

L'apport propre de C est la **chute vers la borne linéaire** :

- sur F₂, la réparation par les valeurs se fait par Möbius en poly(M) par chemin, mais chaque requête coûte alors une évaluation complète au lieu de n ;
- on retombe donc sur « diagonalisation contre une borne linéaire au mieux » (l. 161–162), qui est triviale pour une fonction qui dépend de ses 2n entrées.

Cela donne un nom précis à ce que l'économie de la branche consomme : **le degré n comme coût d'une requête**. Le rédacteur le reprend en R4. Usage : retenue.

## Questions transmises au rédacteur et au contradicteur

- **Q1 (rédacteur) · Table unique.** Fusionner les trois tables en une seule, avec la numérotation de la confrontation. Chaque ligne doit avoir son renvoi, sa sorte, son verdict, son argument ou son témoin, et sa caractéristique.
- **Q2 (rédacteur) · Lemmes.** Rédiger les lemmes A et B et le seuil exact (degré formel ≤ n ou défaut nul ⇒ lecture juste ; degré n + 1 ⇒ témoin). Mettre au propre les témoins T1, C₀ et T2, et le contre-témoin hors motif.
- **Q3 (rédacteur) · Expérience R5.** Fondre les deux programmes en un seul, dans `07_EXPERIMENTS/CYC-0088/`. Il doit contrôler sur ℤ, F₂ et F₃ les témoins, le seuil, Möbius (B4) et la valeur de Kronecker.
- **Q4 (contradicteur) · La lecture au motif prouve-t-elle trop ?** C'est la question décisive pour la vraisemblance de la preuve d'OpenAI, et le cycle ne la tranche pas. Si F ne lit que les cases du motif, la branche réfute un énoncé plus fort que le théorème 1.1 : aucun petit circuit n'a une composante de degré n dont la **partie set-multilinéaire** (pour les groupes {Z_(i,0), Z_(i,1)}) vaut f_n. Or cette projection n'est pas bon marché : pour Π_j ℓ_j(Z), on obtient la case x = per(M_x), et Σ_x per(M_x)·Z_x est une projection du permanent. Il faut donc décider si la classe des projections set-multilinéaires de circuits de taille 2^(n^σ) contient f_n, qui est dans VNP. La question générale est de savoir si toute famille set-multilinéaire de VNP (blocs de taille 2) est la partie set-multilinéaire d'une famille de VP. Ce n'est pas immédiat, car l'extraction n'a que n variables témoins, liées aux groupes. Si la réponse est oui, la lecture au motif est fausse, ou la preuve l'est : il faudrait alors voir si le rembourrage des l. 859–860 fait lire d'autres cases (P3 de B).
- **Q5 (contradicteur) · Relecture indépendante** des constats 1 et 2 de la fiche de cadrage et de l'argument d'algébrisation (⊕P^Ã ⊆ NEXP^Ã ⊆ P^A/poly), à la demande de l'orchestration.
- **Q6 (contradicteur) · Proposition C de A.** Quelles hypothèses de la construction servent à transporter la branche de c à un c̃ qui ne coïncide avec c que sur le motif ? On regardera notamment le z ∈ 𝔽_p de la l. 553, le corps des constantes et la hauteur en caractéristique 0. Jusqu'où va cette garantie ?

## Pièces

Spec, carte, littérature, les trois explorations et la seconde recherche, dans les dépôts du cycle 88. Programmes : `laboratoire/07_EXPERIMENTS/CYC-0088/explorateur-a/r5_motif.py` et `laboratoire/07_EXPERIMENTS/CYC-0088/explorateur-b/composante_lue.py`.
