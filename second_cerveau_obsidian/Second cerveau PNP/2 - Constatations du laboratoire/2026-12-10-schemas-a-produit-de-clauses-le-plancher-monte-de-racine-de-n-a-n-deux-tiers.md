---
aliases:
  - "Schémas à produit de clauses : le plancher monte de √n à n^{2/3}, et l’absorption à plusieurs lignes est bornée (cycle 95)"
origine: "laboratoire"
releve: "2026-12-10"
source: "fiches/2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers.md"
---

# Schémas à produit de clauses : le plancher monte de √n à n^{2/3}, et l’absorption à plusieurs lignes est bornée (cycle 95)

Statut — Résultat nouveau candidat, niveau 3 (trois explorations, démonstration critiquée puis corrigée en version 2, audit accepté avec quatre réserves dont aucune ne touche une preuve, expériences exactes rejouées, arithmétique et comptages compilés en Lean). Le résultat principal vaut pour le coût « de type produit » du modèle de Dias et Lima, sur la famille de formules expansives du cycle 93. Il ne vaut ni pour l’autre type de coût de la source, ni pour la famille de son plancher publié. Portée : un modèle de coût déclaré. Ne touche ni un algorithme réel, ni la voie par contraction, ni l’hypothèse du temps exponentiel, ni P contre NP.  
Relevé — 2026-12-10  
Mots-clés — Mission Floki, cycle 95, comptage de 3-SAT, interpolation, schéma à produit de clauses, Dias et Lima, lignes de mesure, absorption, matrice de polynômes, chute de rang, déterminant, forme de Smith, rang par blocs, famille aléatoire, écart-type, écart moyen absolu, formule expansive, trou spectral, schéma statique, schéma par horaires, modèle affaibli, petits cas exacts, plancher d’exposant, C-538, C-539, C-540, C-541, C-542, C-543, C-544, C-545, C-546, C-547  
Concepts — borne, comptage, asymptotique, coupure, modele, transfert, verification

## Questions et réponses

**Que vaut le plancher du modèle publié le plus large de la voie par interpolation ?** Sur les formules expansives du cycle 93, tout schéma à produit de clauses coûte au moins 2^{θ·n^{2/3}/29,1 − 1}, pour le coût de type produit. Le plancher connu sur cette famille était d’ordre 2^{√n}. La conception en √n que les auteurs du modèle envisageaient au conditionnel est donc exclue sur ces formules. Le plafond reste celui du manuscrit, d’ordre 2^{n·(log log n)²/√log n} : la vraie valeur est quelque part entre les deux.

**La question que les auteurs disaient ouverte, sur plusieurs lignes de mesure, a-t-elle une réponse ?** Oui. Un groupe à d lignes ne peut loger k occurrences étrangères de variables distinctes, k > d, qu’en au plus ⌊kR/(k − d)⌋ points. Pour deux occurrences et une ligne, on retrouve leurs 2R points. La borne est atteinte.

**Qu’est-ce que cela change pour les cycles 89 et 93 ?** Leurs planchers portent sur le nombre de lignes que le manuscrit compte, pas sur le coût du modèle publié. Dans ce modèle, le schéma par horaires emploie moins de lignes, et le seul plancher qui vaille pour lui est celui en n^{2/3}. Sur dix petits cas sur douze, le modèle général fait strictement mieux que le schéma par horaires, quelle que soit la matrice choisie.

## En mots simples

On suit une grille de nombres qui change d’étape en étape, chaque case suivant une courbe simple, et qui part de la grille la plus simple : des uns sur la diagonale. À chaque étape, les colonnes sont rangées en paquets, et dans chaque paquet presque toutes les lignes doivent tenir dans un petit résumé. On tire au hasard un échantillon de lignes et de colonnes. Dans chaque paquet, le nombre de colonnes tirées dépasse souvent, par simple hasard, ce que le résumé et les lignes libres peuvent couvrir : l’excédent est de l’ordre d’un écart-type. Chaque excédent force la grille échantillonnée à perdre du rang, et une grille qui part de l’identité ne peut pas perdre du rang trop souvent, parce que son déterminant n’a qu’un nombre limité de racines. Il faut donc de gros résumés, de gros paquets, ou beaucoup de relevés à chaque étape.

## Ce qui a débloqué

- **Familles** — algébrisation, probabilités
- **Sphère de départ** — complexité et algorithmes (comptage exact de SAT)
- **Transformation** — lire les formes de remplacement comme une matrice de polynômes qui vaut l’identité en zéro, et les lignes de mesure comme ce qui borne son rang en chaque point, bloc de colonnes par bloc de colonnes ([[2 - Constatations du laboratoire/2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n|cadrage du 9 décembre]], transformation X1)
- **Sphère d’accueil** — algèbre (matrices de polynômes, forme de Smith locale), probabilités (fluctuations d’un échantillon)
- **Outil** — la chute de rang d’une matrice de polynômes est au plus la multiplicité de la racine de son déterminant, appliquée à une famille d’occurrences tirée au hasard — ancrage : « Chaque excédent force la grille échantillonnée à perdre du rang, et une grille qui part de l’identité ne peut pas perdre du rang trop souvent, parce que son déterminant n’a qu’un nombre limité de racines. »
- **Hypothèse qui rend l’outil applicable** — toutes les coordonnées des formes, et pas seulement les coefficients propres, sont des polynômes de degré borné — ancrage : « Le modèle affaibli, où seuls les coefficients propres sont des polynômes, admet un schéma de coût 2^{⌈√n⌉} pour toute formule. »
- **Forme d’obstacle levé** — une borne qui ne regardait qu’un point et s’arrêtait à une racine carrée, dépassée par un comptage sur un échantillon aléatoire et sur tous les points à la fois — ancrage : « Dans chaque paquet, le nombre de colonnes tirées dépasse souvent, par simple hasard, ce que le résumé et les lignes libres peuvent couvrir : l’excédent est de l’ordre d’un écart-type. »
- **Ce que l’outil ne donne pas** — rien au-delà de n^{2/3} par cette voie ; rien pour le coût de type « programmation dynamique » ; rien sur la 3-CNF aléatoire de la source ; rien sur un algorithme réel
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet (plancher d’un modèle de coût déclaré, pas une séparation de classes)

## Résultat

Le modèle est celui de Dias 2026 (définition 5.1), recopié dans l’[énoncé du cycle](../../../laboratoire/01_PROBLEM/cycle-0095/spec.md) : des formes P_o(T) de degré ≤ R qui valent e_v en 0 ; des points, des ordres q_t et une récupération exacte ; en chaque point des groupes, un groupe par clause, et des espaces de mesure 𝓡_{t,h} de dimension totale ρ_t. Le coût de type produit est le plus grand, sur les points, de 2^{taille du plus grand groupe}, 2^{ρ_t} et C(n, q_t). La famille 𝓕(λ₀) est celle du cycle 93, avec θ = 1 − λ₀/3. Les énoncés certifiés sont ceux de la section « Portée exacte » de l’[audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0095-audit.md).

**La chute de rang et l’absorption** ([C-538](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-538)).

- Pour k occurrences de variables distinctes, la matrice de leurs coefficients sur ces variables vaut I en 0, et son déterminant a un degré ≤ kR.
- En un point, son rang est au plus Σ_h min(m_h, d_h + b_h) : m_h variables de la famille dans le groupe h, d_h lignes de mesure, b_h occurrences de la famille dont la clause est affectée à h.
- Donc la somme, sur tous les points, des parties positives de m_h − d_h − b_h est au plus kR.
- Un groupe à d lignes loge k > d occurrences étrangères en au plus ⌊kR/(k − d)⌋ points. La borne est atteinte par une vraie absorption, sans qu’aucune occurrence perde sa variable.

**Le plancher général** ([C-539](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-539), [C-540](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-540)). Pour toute formule de 𝓕(λ₀) et tout schéma, coût de type produit, sur les rationnels :

  E_DL(F) ≥ θ·n^{2/3}/29,1 − 1.

- La preuve tire une famille au hasard : chaque variable avec une petite probabilité, et une de ses trois occurrences. Dans chaque groupe, « variables tirées moins clauses tirées » fluctue comme un écart-type ; les lignes de mesure doivent couvrir ces fluctuations en presque tous les points.
- Le plancher ne dépasse celui en √n qu’à partir de n ≈ 1,15·10¹², pour λ₀ = 2√2 + 0,01. Aux tailles accessibles, il ne dit rien.
- Aucun schéma n’a à la fois des groupes, un nombre de lignes et un ordre de Taylor d’ordre n^{2/3−δ}. La conception « √n groupes, peu de lignes, ordre √n » est exclue sur 𝓕(λ₀) ([C-545](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-545)).
- La lecture « sur une famille infinie » repose sur un théorème publié cité (Brito 2022), dont la preuve n’a pas été lue.

**Ce qui arrête les arguments** ([C-541](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-541)).

- Le modèle affaibli, où seuls les coefficients propres sont des polynômes, admet un schéma de coût 2^{⌈√n⌉} pour toute formule. Un plancher au-delà de √n doit donc employer les coefficients croisés.
- L’argument par famille aléatoire à probabilité uniforme ne peut pas dépasser n^{2/3}·√log n : un profil de paramètres satisfait toutes ses inégalités.
- Planchers par classe, sur 𝓕(λ₀) : groupes fixes, coût linéaire en n ; au plus une ligne par groupe, de l’ordre de √(n·log n) ; schémas statiques, (θ²n²/768)^{1/3}.

**Le schéma par horaires dans le modèle** ([C-542](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-542), [C-546](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-546)).

- C’est un schéma du modèle, et il est statique : ses coefficients hors du groupe de la clause ne dépendent pas du point.
- Son nombre de lignes au sens du modèle est au plus min(n, r·h·c), souvent bien moins que le compte r·h·c du manuscrit. Sur le plan de Fano : 7 contre 96.
- Les planchers des cycles 89 et 93 minorent r·h·c. Ils ne sont pas des planchers du coût du modèle. Le minorant de rang du cycle 93 revient sans le facteur r sur les mesures du manuscrit ; rien n’est connu pour les plus petits espaces que le modèle autorise.
- La majoration passe : E_DL(F) ≤ 4·n·(log₂ log₂ n)²/√(log₂ n) pour n ≥ 2^{2^{16}}.

**Les petits cas** ([C-543](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-543)). Sur douze instances de 4 à 10 variables, le plus petit nombre de lignes est certifié onze fois et encadré une fois. Il est strictement sous celui du schéma par horaires dans dix cas, pour toute matrice admissible. La cause : le modèle choisit, occurrence par occurrence, les points où elle perd sa variable et ceux où sa variable est mesurée. Dans la famille qu’on sait résoudre exactement, ce gain est un facteur (Q − R)/Q, qui disparaît à grande échelle : les petits cas ne sont pas l’indice d’un gain asymptotique.

**Ce que le résultat ne dit pas.** Rien d’un algorithme réel : c’est un plancher du modèle de coût. Rien du coût de type « programmation dynamique » de la source, qui ne facture pas les lignes de mesure. Rien de la 3-CNF aléatoire sur laquelle porte le plancher publié. Rien de la voie par contraction. Le résultat ne contredit aucune affirmation des auteurs du modèle : il tranche, sur une famille, une question qu’ils posaient au conditionnel. Les réserves de l’audit sont dans l’[errata](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2-errata.md).

## Ce qui manque encore

La valeur entre n^{2/3} et n·(log log n)²/√log n ([C-547](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-547)). Deux issues sont possibles, et aucune n’est exclue.

- Un schéma qui suivrait le profil « groupes de taille n^{2/3}, de l’ordre de √(s·log n) lignes par groupe » : ce serait un gain réel sur le manuscrit.
- Une inégalité de rang conjointe, qui emploie que les espaces de mesure sont les mêmes pour toutes les familles : elle monterait le plancher.

Restent aussi ouverts : un plancher au-delà de √n pour le coût de type « programmation dynamique » ; le transport à la 3-CNF aléatoire, qui demande un lemme de coupe pour cette famille ; un minorant du nombre de lignes du schéma par horaires avec les plus petits espaces ; les constantes, qui ne sont pas optimisées (l’auditeur trouve, en flottants, que la chaîne exclut déjà 0,080·θ·n^{2/3}).

- Familles : algébrisation, construction · sphère de départ : complexité et algorithmes · sphère visée : algèbre (rigidité de matrices de polynômes), combinatoire et graphes (familles adaptées), information (codes).

## Comment le cycle s’est déroulé

- **Protocole 2.** C est parti de l’énoncé seul, scellé. Il a isolé la classe des schémas statiques et lui a donné un plancher en n^{2/3} par un lemme de rang des matrices creuses. Usage de son idée : en partie.
- **Les trois explorateurs** ont trouvé séparément la chute de rang par blocs et la borne d’absorption. Un seul, B, a trouvé le plancher général : A et C écrivaient ne pas savoir dépasser √n, et C conjecturait même des schémas meilleurs.
- **Le bibliothécaire** a relu la source et le manuscrit sans outil qui résume, et vu le premier que le schéma par horaires compte moins de lignes dans le modèle que dans le manuscrit.
- **Le rédacteur** a redémontré le plancher étape par étape, puis prouvé, en réponse à la critique, un minorant du schéma par horaires valable pour toute matrice.
- **Le contradicteur** avait pour consigne de chercher l’erreur dans le résultat principal. Il ne l’a pas trouvée, sur 16 vrais schémas et 68 592 familles. Il a fait restreindre la portée : type produit, famille 𝓕(λ₀), petits cas.
- **Le formaliseur** a compilé 60 théorèmes d’arithmétique et de comptage, et trouvé une constante arrondie du mauvais côté, sans effet sur la borne.
- **L’auditeur** a refait la preuve par un second chemin, sur 15 schémas d’un autre générateur, et rejoué toutes les pièces. Verdict : accepté avec réserves, niveau 3.

## Ce que le carnet savait déjà

Le [[2 - Constatations du laboratoire/2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n|cadrage du 9 décembre]] (quatre recherches par les mots, quatre par le sens) donnait l’inégalité de chute de rang sous une forme grossière et la croyait limitée à √n : c’est réfuté ([C-544](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-544)). Le carnet avait le modèle de Dias et Lima en résumé et la famille 𝓕(λ₀) du cycle 93. Il n’avait ni le rang par blocs, ni la famille aléatoire, ni la classe des schémas statiques, ni aucun petit cas calculé. La seconde recherche, avec les mots de C, a retrouvé son lemme de rang dans un dossier du 8 décembre, pas son emploi.

## Provenance, coûts et limites

- **Rôles.** Direction : relecture des sources, énoncé, carte, confrontation, seconde recherche dans le carnet, errata, registre, cette fiche. Huit agents Claude Opus distincts : explorateur C, bibliothécaire, explorateurs A et B, rédacteur, contradicteur, formaliseur, auditeur.
- **Coûts mesurés** (tokens) : C 175 625 ; bibliothécaire 293 399 ; A 295 329 ; B 363 213 ; rédacteur 542 231 (deux versions) ; contradicteur 229 972 ; formaliseur 188 269 ; auditeur 266 828. Total : 2 354 866, pour 2,0 à 2,3 millions annoncés. S’y ajoutent les 523 187 tokens des deux bibliothécaires du cadrage. Deux agents ont été coupés une fois par la limite d’usage puis relancés ; leurs compteurs sont lus comme cumulés. La consommation de la session de la direction n’est pas mesurée.
- **Une même famille de modèles** a produit toutes les pièces : biais commun possible. Le résultat principal vient d’un seul explorateur ; trois intervenants l’ont ensuite refait, dont un par un autre chemin.
- **Sources.** Personne n’a lu les preuves de Dias 2026, de Brito 2022, de Nilli 1991 ni de Hoeffding 1963. Aucun PDF ouvert, aucun téléchargement, aucune donnée du projet dans une requête, aucun code tiers exécuté. La recherche web était indisponible pour le bibliothécaire, qui a cherché par d’autres moyens.
- **Antériorité.** Aucun travail trouvé n’étend l’absorption à plusieurs lignes ni ne monte ce plancher. La recherche est mince : cela ne prouve pas l’absence.
- **Lean** vérifie l’arithmétique, les comptages et un cas 2 × 2 de la chute de rang. Il ne vérifie ni le déterminant général, ni les probabilités, ni le modèle.

## Relations proposées à l’orchestration

Non écrites dans `relations.json`. Source de chaque ligne : cette fiche.

- vers `2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n` : « résout en partie le blocage : le plancher du modèle général monte à n puissance deux tiers sur les formules expansives, et l’idée que la chute de rang s’arrête à racine de n est réfutée, contre ce qu’écrivait »
- vers `2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees` : « précise la portée du plancher du cycle 93 : il porte sur le compte de lignes du manuscrit, pas sur le coût du modèle publié, ce que ne disait pas »
- vers `2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation` : « précise la portée du plancher du cycle 89 : il porte sur le compte de lignes du manuscrit, pas sur le coût du modèle publié, ce que ne disait pas »
- vers `14-limites-compression` : « prolonge les limites de Dias et Lima par l’absorption à plusieurs lignes et par un plancher en n puissance deux tiers sur une famille expansive, au-delà de ce que résume »
- vers `2026-11-29-methode-polynomiale` : « applique la propagation des zéros au déterminant d’une matrice de polynômes pour borner des chutes de rang, geste voisin de ceux que décrit »
- vers `11-sat-sous-exponentiel` : « borne le coût de tout schéma à produit de clauses, la famille qui contient le comptage par interpolation rappelé dans »

## Pièces

- Registre : [C-538](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-538) à [C-547](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-547).
- [Énoncé](../../../laboratoire/01_PROBLEM/cycle-0095/spec.md) · [carte](../../../laboratoire/01_PROBLEM/cycle-0095/carte.md) · [littérature](../../../laboratoire/02_LITERATURE/CYC-0095-litterature.md) · [seconde recherche](../../../laboratoire/02_LITERATURE/CYC-0095-recherche-c.md).
- Explorations [A](../../../laboratoire/03_EXPLORATION/CYC-0095-A.md), [B](../../../laboratoire/03_EXPLORATION/CYC-0095-B.md), [C](../../../laboratoire/03_EXPLORATION/CYC-0095-C.md) · [confrontation](../../../laboratoire/03_EXPLORATION/CYC-0095-confrontation.md).
- Démonstration : [version 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0095.md), [version 2](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2.md), [errata](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0095-v2-errata.md).
- [Critique](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0095-critique.md) · [réponse](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0095-reponse.md) · [audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0095-audit.md).
- Lean : [Plancher.lean](../../../laboratoire/06_LEAN/CYC-0095/Plancher.lean) et [compte rendu](../../../laboratoire/06_LEAN/CYC-0095/formalisation.md).
- Expériences : [programme](../../../laboratoire/07_EXPERIMENTS/CYC-0095/experience_v2.py), [sortie](../../../laboratoire/07_EXPERIMENTS/CYC-0095/sortie_experience_v2.txt), [compte rendu](../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0095-experience-v2.md) ; dossiers des explorateurs, du contradicteur et de l’auditeur dans `laboratoire/07_EXPERIMENTS/CYC-0095/`.
- Cadrage : [[2 - Constatations du laboratoire/2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n|fiche du 9 décembre]].

## Liaisons

- résout : [[2 - Constatations du laboratoire/2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n|Blocage · Hors du schéma par horaires, jusqu’où peut descendre un comptage de 3-SAT par évaluation point par point ?]] (résout en partie le blocage : le plancher du modèle général monte à n puissance deux tiers sur les formules expansives, et l'idée que la chute de rang s'arrête à racine de n est réfutée, contre ce qu'écrivait)
- précise : [[2 - Constatations du laboratoire/2026-12-08-horaires-libres-le-plancher-tient-sans-etiquettes-toutes-peuplees|Horaires libres : le plancher du comptage par interpolation tient sans étiquettes toutes peuplées (cycle 93)]] (précise la portée du plancher du cycle 93 : il porte sur le compte de lignes du manuscrit, pas sur le coût du modèle publié, ce que ne disait pas)
- précise : [[2 - Constatations du laboratoire/2026-12-07-mesures-partagees-le-plancher-du-comptage-par-interpolation|Aucune matrice ne fait mieux : le plancher du comptage par interpolation (cycle 89)]] (précise la portée du plancher du cycle 89 : il porte sur le compte de lignes du manuscrit, pas sur le coût du modèle publié, ce que ne disait pas)
- prolonge : [[1 - Fiches de fond/14-limites-compression|Où l’interpolation et l’ordre des variables rencontrent une limite]] (prolonge les limites de Dias et Lima par l'absorption à plusieurs lignes et par un plancher en n puissance deux tiers sur une famille expansive, au-delà de ce que résume)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|Méthode · Comment montrer qu’un ensemble qui évite une configuration est petit, quand compter les chevauchements perd trop ?]] (applique au déterminant d'une matrice de polynômes, en comptant les zéros avec leur multiplicité, le principe qu'un polynôme non nul d'une variable a au plus autant de zéros que son degré, énoncé sans multiplicité dans)
- précise : [[1 - Fiches de fond/11-sat-sous-exponentiel|Compter les solutions de SAT en temps sous-exponentiel]] (borne par en dessous, sur les formules expansives du cycle 93 et pour le coût de type produit, le coût de tout schéma à produit de clauses, famille qui contient le comptage par interpolation rappelé dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers.md`](../../../fiches/2026-12-10-schemas-a-produit-de-clauses-le-plancher-monte-de-racine-de-n-a-n-deux-tiers.md)
