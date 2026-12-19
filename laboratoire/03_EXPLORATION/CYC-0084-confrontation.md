# CYC-0084 · Confrontation des explorations A, B et C (4 décembre 2026)

Rapports ouverts ensemble à la phase 5 :
- A (`CYC-0084-A.md`, empreinte 97eb2be4…, énoncé et littérature) ;
- B (`CYC-0084-B.md`, 2b1f6a74…, énoncé et carte) ;
- C (`CYC-0084-C.md`, dfaff114…, énoncé seul, scellé jusqu'à cette phase ; l'empreinte du fichier versé au dossier est celle du dépôt).

Littérature : `02_LITERATURE/CYC-0084-litterature.md` (67e37365…). Seconde recherche avec les mots de C : `02_LITERATURE/CYC-0084-recherche-c.md` (845cee99…).

## Verdicts

| | A | B | C |
|---|---|---|---|
| Mécanisme | isopérimétrie des arêtes du cube {0,1}^N, pas de n portes, p = binom(n,2) pas | même mécanisme, pas renforcé : \|S\|(2N − log₂\|S\|) ≤ \|T\|·log₂\|T\| | **Plünnecke–Ruzsa dans (F₂)^N** : A = Eₘ₋d, B = indicatrices de p points, hB contient les indicatrices de poids hp |
| Énoncé (β < 1) | θₙ ≤ (log₂\|Eₘ\|/N)^p, donc θₙ ≤ ((2β/c)·2^(−(1−β)n))^p | θₙ ≤ (Λ/(2N − Λ))^p, Λ avec −log₂(m!) | θₙ ≤ (2^U/binom(N, hp))^(1/h), U majorant de log₂\|Eₘ₋d\| ; forme close (2(U+p)/N)^p |
| (c, β) = (1, 1/4), n = 103 | log₂θ ≤ −412 571 | −412 571 (forme simple), −421 930 (pas renforcé), −446 077 (isopérimétrie des sommets) | −446 700 (forme close), −447 480 (meilleur h) ; la seconde recherche recalcule −455 062 |
| β = 1 | c ≥ 1 par le lemme M (comptage par m!) : < 1/4 dès n = 46 pour c = 1 | même comptage, rédigé seul : borne non vide dès n = 44 pour c = 1 | même comptage (lemme 2) : < 1/4 pour n = 15 à 20 et 45 à 999 ; 21 à 44 non décidés |
| β > 1 | θₙ = 1 à terme (forme normale disjonctive) | θₙ = 1 à terme (Lupanov) | θₙ = 1 à terme (multiplexeur, C(f) ≤ 2^(n+1) − 3) |
| Portée | seule la garantie de C-133 tombe | id., avec un témoin : κ = 0,815 quand θ = 0 (n = 4, j = 6) | id. |

**Contrôle de la direction.**
- J'ai relu à la main :
  - l'identité d = n·binom(n,2) ;
  - le lemme du minterme (n − 1 portes, plus un XOR) ;
  - le pas isopérimétrique de B ;
  - la chaîne de C : Eₘ₋d ⊕ G_p ⊆ Eₘ, puis |hG_p| ≤ K^h|Eₘ₋d| par Plünnecke, puis hG_p ⊇ {δ_S : |S| = hp} en découpant S en h blocs de p points.

  Je n'y ai trouvé aucune erreur.
- L'énoncé de Plünnecke employé par C est vérifié dans Petridis 2012, théorèmes 1.1 et 1.2, lus sur ar5iv par la seconde recherche.
- Cette relecture n'est pas la critique, puisque la direction a écrit la carte et rédige cette confrontation.

## Prémisses communes

Les trois explorateurs ont trouvé indépendamment les mêmes trois briques :
1. **Le minterme coûte n − 1 portes de B₂.** Modifier une valeur coûte donc au plus n portes. B mesure n − 1 aux longueurs 2, 3 et 4.
2. **d = n·binom(n,2) exactement.** L'écart d entre les deux classes se découpe en p tranches de n portes (A, B) ou en un seul ajout de p indicatrices (C).
3. **Le comptage de Shannon divisé par m!.** Dans un circuit minimal, les fonctions des portes sont deux à deux distinctes, donc les m! étiquetages donnent des descriptions distinctes. C'est le lemme M de A, le point 7(ii) de B et le lemme 2 de C : trois rédactions indépendantes. Il ne sert qu'au cas limite β = 1, hors du domaine de l'énoncé (β ∈ (0, 1)).

Aucun des trois n'a besoin de la condition |Eⱼ| ≤ 2^(N−1) de la carte (O2, O4, O6). A et B la retirent, C ne la rencontre pas. Ce sont des **obligations qui tombent en notre faveur**.

## Mécanismes distincts

1. **Isopérimétrie (A, B).** On regarde Eⱼ comme un ensemble de sommets du cube des tables. Chaque table de Eⱼ₋ₙ a ses N voisines dans Eⱼ. L'inégalité des arêtes (Harper 1964, Bernstein 1967, Hart 1976 ; O'Donnell 2014, th. 2.39) dit qu'un ensemble qui contient tant de voisinages complets doit être bien plus gros. On avance de n portes en n portes. Il faut majorer la plus grosse classe, Eₘ. C'est le mécanisme de Chow 2011, avec ses constantes.
2. **Sommes de parties (C).** On regarde Eⱼ comme une partie du groupe (F₂)^N. Ajouter d portes permet d'ajouter, par XOR, toute indicatrice de p points : Eₘ ⊇ Eₘ₋d + G_p. Si θ était grand, la somme Eₘ₋d + G_p serait petite, donc par Plünnecke toutes les sommes itérées hG_p le seraient aussi. Or hG_p contient toutes les indicatrices de poids hp, un coefficient binomial énorme. On n'a besoin de majorer que la **petite** classe Eₘ₋d. C'est une transformation : une question de croissance de classes de circuits devient une question de doublement en combinatoire additive.

**Comparaison** (seconde recherche, § 4, relue par la direction) :
- à comptage égal, la route de C gagne au moins un facteur (ln 2)^p sur la route isopérimétrique de A ;
- elle gagne beaucoup plus quand m − d ≪ m ;
- elle demande moins d'hypothèses ;
- la route de A garde un avantage : elle vaut pour tout écart multiple de n, pas à pas, sans coefficient binomial.

Le pas renforcé de B et la variante par les sommets réduisent l'écart, sans l'annuler à n = 103.

## Doublons et dépendances

- A et B sont un doublon de mécanisme, avec des rédactions indépendantes. A part de la littérature, B de la carte et du calcul.
- **Le calcul de B ne dépend d'aucune preuve.** Il donne les tables exactes : |Eⱼ| à n = 2, 3, 4, deux implantations concordantes. Il contrôle les lemmes de A, de B et de C à petite longueur. C a aussi contrôlé sa propre chaîne pour n = 2, 3 et pour (n = 4, s = 0, t = 1).
- **Écart numérique à trancher.** Au même point, C annonce 447 480 bits, et la seconde recherche en recalcule 455 062. L'écart tient probablement à la valeur de U (somme exacte ou forme close) ou à la précision de lgamma. Il ne change pas la conclusion, mais l'expérience doit le régler en arithmétique exacte.
- Le cas β = 1, c = 1 repose sur des marges minces (≈ 10⁻³ par pas vers n = 44 à 46), évaluées en flottants dans les trois rapports. Hors du domaine de l'énoncé, il reste un cas limite.

## Idée de C

**Verdict — non retrouvée après la seconde recherche.** Ni le carnet ni la littérature consultée n'emploient Plünnecke–Ruzsa, ni aucun outil de sommes de parties, pour comparer des classes de circuits de tailles voisines ou des ensembles de tables de vérité. Le but de C, montrer que θₙ tend vers zéro, est déjà atteint par Chow 2011 par un autre mécanisme.

**Test proposé par la seconde recherche.**
1. Auditer le lemme 2 de C et le coût t·n de G_t.
2. Recalculer en entiers exacts les deux bornes au premier n défini, et dans la fenêtre β = 1, c = 1.
3. L'idée apporte quelque chose si sa borne reste strictement meilleure, ou si elle décide un cas que l'isopérimétrie laisse ouvert.

**État.** Le premier critère est passé en flottants : la borne de C est meilleure à n = 103 dans les trois recalculs. Le second, décider la fenêtre n = 15 à 20 pour β = 1, c = 1 alors que l'isopérimétrie raffinée ne mord qu'à 44, est annoncé par C mais n'est pas recalculé.

**Ce que l'idée apporte au-delà du cycle** `[Inférence]` : un procédé. Une classe de fonctions qui contient « elle-même plus un petit ensemble générateur » a un doublement petit. Plünnecke transporte ce doublement aux sommes itérées, qui remplissent l'espace. Le procédé ne demande que deux choses :
- une borne supérieure sur la petite classe ;
- une structure de groupe sur les tables (le XOR).

C'est un candidat d'outil pour le second cerveau, à éprouver sur d'autres classes : formules, circuits monotones, autres bases.

## Choix de la piste

**On retient l'énoncé :** pour tout c ≥ 1 et tout β ∈ (0, 1), avec p = binom(n,2) et dès que m ≥ d :
- θₙ ≤ (log₂|Eₘ|/N)^p ;
- θₙ ≤ (2(U + p)/N)^p, où U majore log₂|Eₘ₋d| ;
- donc log₂ θₙ ≤ −binom(n,2)·[(1−β)n − log₂(2β/c) − o(1)] → −∞.

Pour (c, β) = (1, 1/4), le premier n est 103, où θ₁₀₃ ≤ 2^(−412 571). Pour β > 1, θₙ = 1 à terme.

**La démonstration (phase 6)** :
- **Preuve principale** : la route isopérimétrique, théorème 1 de A, avec son lemme d'isopérimétrie démontré par récurrence et son lemme du minterme.
- **Seconde preuve indépendante, en annexe** : la route de C par Plünnecke, avec le théorème 1.1 de Petridis 2012 cité exactement. Elle porte aussi la meilleure constante.
- **Cas limites, en section séparée** : β = 1 par le comptage en m!, rédigé une seule fois pour les deux routes ; β > 1 par la forme normale disjonctive.

**Motif.** La route isopérimétrique est autonome, prouvée en quelques lignes et publiée dans son principe (Chow 2011). Le calcul exact de B la contrôle pas à pas. La route de C est neuve dans ce cadre et donne de meilleures constantes. On la garde comme contrôle indépendant et comme outil, plutôt que comme preuve principale, parce qu'elle dépend d'un théorème extérieur.

**L'expérience (R3)** réunit, dans `07_EXPERIMENTS/CYC-0084/` :
- `couts.py`, `naif.py` et `analyse.py` de B ;
- `controle.py` de C ;
- un recalcul en **entiers exacts** des deux bornes à n = 103 (c = 1, β = 1/4), qui règle l'écart 447 480 / 455 062 ;
- la fenêtre β = 1, c = 1, de n = 15 à 50.

**Budget.** Cinq appels sont faits sur le plafond de huit : bibliothécaire, C, A, B, seconde recherche. Il en reste trois : la démonstration avec l'expérience, le contradicteur et l'audit.

## Portée, à confirmer par la critique

- **Ce qui tombe.**
  - La garantie de C-133, θₙ(1 − o(1)), passe sous 1/4 à toute longueur admissible et tend vers zéro.
  - Les majorants 1 − θ de C-129 et 1 − |Eₘ₋₂ₚ|/|Eₘ| de C-128 deviennent vides : point 5 des « Points de rupture » de B.
  - La condition de réexamen de la fiche du blocage (« comparer θₙ(1 − o(1)) à 1/4 ») est remplie, et la réponse est négative.
- **Ce qui ne tombe pas.** On ne sait rien de la masse réellement rejetée par les deux règles : la vraie constante de domination κ n'a aucun majorant (B, § 10), ni de Bₙ + Rₙ, ni de C-090. La version plus forte θ′ (translatés par les polynômes de degrés 2 et 3) ne tend vers zéro que pour β < 2/3 environ (B, § 10).
- **Antériorité.** Le mécanisme isopérimétrique est celui de Chow 2011, proposition 2 (Jukna 2012, remarque 1.20). Les constantes, l'exposant binom(n,2) et la traduction exacte dans le modèle sont propres au cycle. L'emploi de Plünnecke–Ruzsa n'a pas été retrouvé.

## Coût mesuré

| Intervenant | Tokens |
|---|---|
| Bibliothécaire | 175 000 |
| C | 134 000 |
| A | 184 000 |
| B | 201 000 |
| Seconde recherche | 157 000 |
| **Total à cette phase** | **≈ 851 000** |

Le calcul de B a pris environ 1 minute, ceux de A et C quelques minutes.
