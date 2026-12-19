---
aliases:
  - "La géométrie arithmétique des tenseurs (OpenAI 382) ne fournit pas le passage au booléen : un dilemme, et deux épreuves"
origine: "laboratoire"
releve: "2026-12-15"
source: "fiches/2026-12-15-la-geometrie-arithmetique-des-tenseurs-ne-passe-pas-au-booleen.md"
---

# La géométrie arithmétique des tenseurs (OpenAI 382) ne fournit pas le passage au booléen : un dilemme, et deux épreuves

Statut — Étude de faisabilité avant cycle, 15 décembre 2026, route « Importer une séparation algébrique », toujours en veille. Version 2 après une critique : une objection bloquante, huit à corriger, toutes acceptées. Cinq intervenants en contextes séparés :
- la direction ;
- un lecteur des manuscrits, sur les sources TeX ;
- un explorateur C, sans carnet ni littérature, scellé jusqu'à la confrontation ;
- un contradicteur.

Résultats négatifs et lemmes courts, non inscrits au registre et non formalisés. Rien sur P contre NP.  
Relevé — 2026-12-15  
Mots-clés — Mission Floki, OpenAI 382, géométrie arithmétique des tenseurs, théorème plan à deux erreurs, restriction approchée, erreur 2-adique, dénominateur dyadique, comparaison adélique, abc, hypothèse de Riemann étendue, Schanuel, formule du produit, idéal du cube, idempotents, base de Mahler, relèvement de Teichmüller, borne de l'étoile, disjonction d'ensembles, égalité, permanent, cycle hamiltonien, Hrubeš, réduction de degré, NC², relaxation produit, LWPP, GapP, cycle 94  
Concepts — transfert, barriere, borne, modele

## Questions et réponses

**La géométrie arithmétique des tenseurs aide-t-elle à passer d'une borne algébrique à une borne booléenne ?** Non. Elle tolère une erreur petite et une erreur divisible par 2^q, mais seulement autour d'un produit d'égalités. Or toute lecture d'un circuit booléen tombe dans l'un de deux cas. Soit elle ne voit que la fonction, et elle se ramène à la table de valeurs, dont le prix est le même pour une fonction facile et pour une fonction difficile. Soit elle lit une expression, et l'idéal du cube la déforme sans que l'écart soit petit ni divisible.

**Peut-on transformer l'ambiguïté du cube (x² − x) en erreur 2-adique ?** Oui, mais l'objet obtenu ne contient que la table de f. Dans la base des binomiaux (Mahler), tout circuit juste sur le cube devient une image locale de sa table, plus une erreur divisible par 2^{k+1}, quel que soit son degré. Une substitution formelle fait pire : les idempotents de (ℤ/2^q)[y] sont 0 et 1, coefficient par coefficient, et elle ne garde que la valeur en un point.

**Quelle épreuve appliquer à toute transformation future qui passe par un polynôme formel ?** Deux épreuves. Le permanent et le cycle hamiltonien ont tous deux des bornes formelles, mais décider le premier est facile (couplage parfait). Les 2-CNF monotones sont faciles à décider, alors que leur représentant multilinéaire est difficile si VP ≠ VNP, en toute caractéristique (Hrubeš 2016). Une transformation qui ne sépare pas ces cas ne dit rien de la décision.

## En mots simples

Le navire d'OpenAI a reçu une coque plus tolérante. Il accoste même si le quai est un peu de travers ou décalé d'un nombre pair de pas. Mais ce quai doit être une rangée de bornes identiques, un produit d'égalités.

Sur l'île des bits, deux quais se présentent. Celui de la fonction elle-même, tout navire l'atteint au même prix, gros ou petit. Celui de l'expression écrite, la marée du cube le déplace n'importe où. La nouvelle coque ne sert ni pour l'un ni pour l'autre.

## Ce qui a été examiné

- **Familles** — transformation, géométrisation
- **Sphère de départ** — complexité et algorithmes (taille des circuits booléens)
- **Sphère d'accueil visée** — théorie des nombres et géométrie et topologie (géométrie arithmétique des tenseurs, comparaison adélique, formule du produit)
- **Outil examiné** — la monotonie de 𝒫 sous restriction approchée ⪯_M, le théorème plan à deux erreurs et le minorant de rang (ATG l. 234–268, 457–473, 938–949) — ancrage : « Elle tolère une erreur petite et une erreur divisible par 2^q »
- **Hypothèse qui en limite l'usage** — Y doit être un produit d'indices partagés (ATG l. 253–255) ; une table booléenne de cette forme est une conjonction d'égalités, donc triviale — ancrage : « mais seulement autour d'un produit d'égalités »
- **Ce que l'outil ne donne pas** — ni lecture d'un circuit booléen, ni réduction de degré, ni traitement par lots : aucun des deux ingrédients du cycle 94
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : non analysé ; algébrisation : non analysé
- **Note sur les barrières** — `[Inférence]` La table T_f et ses rangs sont constructifs, mais la borne de l'étoile les rend inutiles avant toute barrière. La relaxation produit évalue l'extension multilinéaire hors du cube, sommes signées comprises ; son algébrisation n'a pas été analysée.

## Résultat

| Énoncé | Statut |
|---|---|
| Dilemme : une lecture fonctionnelle se ramène à T_f ; une lecture formelle subit A(I), qui contient tout ((x² − x)·(m/x) a pour partie set-multilinéaire −e_m), ni petit ni divisible | démontré (contradicteur, C1) |
| Idempotents de (ℤ/2^q)[y] : 0 et 1, coefficient par coefficient ; faux point par point (y^{2^q}, Teichmüller) | démontré ; calculé pour q ≤ 6 |
| O1 : tout morphisme unitaire de l'algèbre des fonctions du cube vers un anneau commutatif est une restriction à un sous-ensemble de points | démontré (C ; contradicteur) |
| Mahler : C juste sur le cube ⇒ Mahler(C(y^{2^k})) = Loc(T_f) + G, G ∈ 2^{k+1}ℤ, sans borne de degré | démontré et calculé (contradicteur) |
| Borne de l'étoile : H(T_f) ≤ Σ_i \|a_i − o\| pour toute fonction f | démontré (direction) |
| EQ, tenseur unité, sature avec la robustesse complète ; DISJ, unimodulaire, est maximale sous l'erreur 2-adique et vaut ≈ 2^{0,55 n} sous l'erreur en norme ; les deux se calculent en taille linéaire | calculé (C, direction, contradicteur) |
| Une réduction de degré générale bon marché sur 𝔽₂ entraînerait P/poly ⊆ NC²/poly | inférence (Valiant–Skyum–Berkowitz–Rackoff 1983, de mémoire) |
| per ≡ det mod 2 coefficient par coefficient : aucune borne pour le permanent ne résiste à une erreur 2-adique | démontré |
| Relaxation produit des projections : ⊇ ⊕P/poly ⊇ NP en caractéristique p ; ≈ LWPP/poly sur ℚ ; une borne pour SAT y voudrait NP ⊄ LWPP/poly | inférence (contradicteur ; Fenner, Fortnow et Kurtz 1994 de mémoire) |

**Ce que la famille 382 apporte vraiment** `[Texte]`. Par rapport à la géométrie exacte de la famille 379 (M1), elle donne quatre choses :
- une monotonie sous restriction approchée, qui tolère une erreur 2-adique et une erreur archimédienne ;
- un théorème plan quantitatif ;
- des fonctionnelles locales par place, avec une inégalité de produit ;
- un théorème de corrélation, qui fixe la perte quand on garde r des q entrées d'un indice partagé.

Elle ne contient aucune borne de circuits ni de fonctions booléennes, et aucun énoncé tensoriel en Lean.

**Les mécanismes d'abc et d'ERH.** Ils reposent sur un socle classique : un objet auxiliaire non nul, des gains locaux et la formule du produit. Ce qui est propre au tenseur, c'est la position des indices dans le plan.
- **abc.** Enregistrer la position d'une sonde en un seul site évite un terme en log m qui absorberait le gain (ABC l. 614–616, 648–650). Sur la route, ce procédé ne toucherait que la pénalité de somme de M2.
- **ERH.** Une hausse de rang remplace la non-annulation à la Stepanov. Sa transposition fidèle est l'isolement de Valiant et Vazirani 1986, déjà connu.

## Ce que le carnet savait déjà

Requêtes par le sens (`mots_sens.py -k 10`, index du 13 décembre) :
- « Quelle propriété de complexité d'un tenseur associé à un problème booléen survit à la spécialisation aux entrées 0 et 1 ? » ;
- « Comment transporter une borne sur un polynôme formel à une décision booléenne malgré les annulations et les changements de représentation ? » ;
- « Que permet la géométrie arithmétique des tenseurs avec une erreur de congruence et un dénominateur ? » ;
- « Rang tensoriel ou rang de coupure de la table d'une fonction booléenne sur F2 et taille de circuit ».

Elles ont rendu :
- la [[3 - Veille OpenAI Math/openai-math-379|famille 379]] ;
- les veilles [[2 - Constatations du laboratoire/2026-12-13-veille-openai-382-schanuel-periodes-et-tenseurs|382]], [[2 - Constatations du laboratoire/2026-12-13-veille-openai-383-abc-effectif-et-exceptions|383]] et [[2 - Constatations du laboratoire/2026-12-13-veille-openai-384-riemann-etendue-dedekind|384]] ;
- la [[2 - Constatations du laboratoire/2026-12-13-methode-rang-de-coupure-et-deux-erreurs|méthode du rang de coupure]] ;
- le [[2 - Constatations du laboratoire/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits|blocage du 6 décembre]] ;
- la [[2 - Constatations du laboratoire/2026-12-11-la-borne-d-etirement-au-dela-du-degre-n|borne d'étirement]] ;
- le [[2 - Constatations du laboratoire/2026-12-12-le-degre-de-decomposition-tensorielle-vaut-3d-sauf-en-caracteristique-2|cycle 96]] ;
- la [[2 - Constatations du laboratoire/2026-12-11-resolution-meta-mathematiques-des-bornes-de-circuits-algebriques|fiche méta sur les bornes algébriques]].

J'ai lu aussi [[2 - Constatations du laboratoire/2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler|l'objet manquant]] et [[1 - Fiches de fond/69-existence-et-annulations-dans-la-contraction|le cycle 69]].

Le carnet savait déjà que le degré du circuit est sans effet sur l'homogénéisation (constat du cycle 81), et que multilinéariser peut être VNP-difficile. Il ne savait pas :
- que le théorème plan exige un produit d'égalités ;
- la décomposition de Mahler et sa réduction à T_f ;
- la borne de l'étoile ;
- l'effondrement vers NC² qu'entraînerait une réduction de degré générale.

## Ce qui reste et ce qui réorientera la suite

La route reste en veille. Ses conditions de réouverture se précisent :
- **un traitement par lots** dont le coût par requête ne dépend pas du degré formel ;
- **une réduction de degré seulement restreinte**, de n^{1+ε′} à n^{1+ε} : la forme générale est exclue sous P/poly ⊄ NC²/poly ;
- **une lecture d'un circuit booléen qui échappe au dilemme**, ni fonctionnelle, ni perturbée sans contrôle par l'idéal du cube.

Pistes signalées :
- **Relaxation produit.** Une vérification bibliographique ciblée sur Fenner, Fortnow et Kurtz 1994 suffirait. Elle classerait la piste comme reformulation d'une séparation de classes de comptage, à verser à l'[[2 - Constatations du laboratoire/2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide|inventaire des transformations globales]].
- **Robustesse des bornes formelles aux dénominateurs dyadiques et à l'erreur en norme** (la partie 2-adique seule est déjà dans M2 sur 𝔽₂). Elle concerne le cycle 69 et la méthode du rang de coupure, pas la route.

## Pièces

Dossier [route-algebrique-2026-12-15](../../../laboratoire/02_LITERATURE/route-algebrique-2026-12-15) :
- [étude de faisabilité v2](../../../laboratoire/02_LITERATURE/route-algebrique-2026-12-15/etude-faisabilite-v2.md) et [v1](../../../laboratoire/02_LITERATURE/route-algebrique-2026-12-15/etude-faisabilite.md) ;
- [analyse de la direction](../../../laboratoire/02_LITERATURE/route-algebrique-2026-12-15/direction-analyse.md) ;
- [lecture des manuscrits 382 à 384](../../../laboratoire/02_LITERATURE/route-algebrique-2026-12-15/lecture-manuscrits-382-384.md) ;
- [rapport de C](../../../laboratoire/02_LITERATURE/route-algebrique-2026-12-15/C-scelle.md) ;
- [critique](../../../laboratoire/02_LITERATURE/route-algebrique-2026-12-15/critique-etude.md).

Scripts : `direction-scripts/` (43 contrôles), `C-scripts/` (4 scripts), `contradicteur/` (14 176 contrôles), tous sans échec.

Coût mesuré : 660 648 tokens d'agents (lecteur 265 939, C 150 414, contradicteur 244 295), hors direction.

Références : OpenAI 2026 (ATG, ACT, ABC, ERH, SCH, M1, M2, M3), Strassen 1988, Hrubeš 2016, Valiant 1979, Hopcroft 1973, Valiant 1983, Valiant 1977 (« Graph-theoretic arguments in low-level complexity », BIB-08882), Valiant 1986, Fenner 1994, Skyum et Valiant 1985, Mahler 1958, Eckart et Young 1936, Alman 2017, Razborov 1987, Smolensky 1987.

## Liaisons

- éprouve : [[2 - Constatations du laboratoire/2026-12-13-veille-openai-382-schanuel-periodes-et-tenseurs|Veille OpenAI 382 · Indépendance algébrique, périodes et géométrie arithmétique des tenseurs]] (éprouve la géométrie arithmétique des tenseurs sur le passage au booléen : le théorème plan exige un produit d'indices partagés)
- précise : [[2 - Constatations du laboratoire/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits|Blocage · Que doit lire une séparation algébrique pour dire quelque chose d'un calcul sur des bits ?]] (précise le blocage par un dilemme entre lecture fonctionnelle, ramenée à la table de f, et lecture formelle, perturbée par l'idéal du cube)
- précise : [[2 - Constatations du laboratoire/2026-12-11-la-borne-d-etirement-au-dela-du-degre-n|La borne d'étirement de VP ≠ VNP s'étend aux circuits justes sur le cube de degré formel n^(1+ε) (cycle 94)]] (précise les conditions de réouverture : une réduction de degré générale entraînerait P/poly ⊆ NC²/poly)
- prolonge : [[2 - Constatations du laboratoire/2026-12-13-methode-rang-de-coupure-et-deux-erreurs|Deux erreurs peuvent-elles faire disparaître le rang d’une matrice d’égalité ?]] (prolonge la limite de transfert : la partie 2-adique est déjà dans M2 sur F2, seuls les dénominateurs et l'erreur en norme restent)
- s'appuie sur : [[3 - Veille OpenAI Math/openai-math-379|Famille 379 — Géométrie des tenseurs, circuits arithmétiques et tournesols]] (s'appuie sur la décomposition de M2 pour situer où la taille du circuit entre dans la preuve)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-15-la-geometrie-arithmetique-des-tenseurs-ne-passe-pas-au-booleen.md`](../../../fiches/2026-12-15-la-geometrie-arithmetique-des-tenseurs-ne-passe-pas-au-booleen.md)
