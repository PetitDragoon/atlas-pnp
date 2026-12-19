---
aliases:
  - "Blocage · Pourquoi chaque borne sur la longueur des preuves s’effondre-t-elle dès que le système de preuve gagne un niveau ?"
origine: "laboratoire"
releve: "2026-12-06"
source: "fiches/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md"
---

# Blocage · Pourquoi chaque borne sur la longueur des preuves s’effondre-t-elle dès que le système de preuve gagne un niveau ?

Statut — Blocage ouvert. Fiche de cadrage de la route « Montrer qu’une réfutation est longue », écrite par le lead de cette route le 6 décembre 2026 avant tout cycle. Elle rassemble des constats du carnet et un contrôle d’antériorité fait par des recherches web, à partir des résumés seulement (`[résumé seulement]`). Rien n’est audité ni inscrit au registre.  
Relevé — 2026-12-06  
Mots-clés — complexité des preuves, Cook–Reckhow, NP contre coNP, Frege de profondeur bornée, seuil de profondeur, Nullstellensatz, degré de réfutation, 3-coloration, graphes de Mycielski généralisés, maille impaire, générateurs de complexité des preuves, Nisan–Wigderson, structures pseudofinies, forcing avec variables aléatoires, uniformité en niveau, une borne qui s’affaiblit à chaque cran, échelle sans borne  
Concepts — barriere, borne, transfert, verification, recherche
Repasse — 2026-12-06, lead de la route des preuves (Claude Opus), fiche écrite au format de la repasse

## Questions et réponses

**Comment montrer qu’une contradiction n’a aucune preuve courte quand chaque borne obtenue s’affaiblit, ou change d’exemple, dès qu’on autorise un niveau de raisonnement de plus ?** Il faudrait une borne qui reste forte quel que soit le niveau, ou un exemple difficile à tous les niveaux à la fois. Aujourd’hui, la borne baisse à chaque niveau de profondeur. Au niveau suivant, l’exemple difficile change. Et toutes les familles déjà bornées admettent des preuves courtes dans le système complet. Le morceau qui manque est cette uniformité en niveau.

**Quelles transformations la fiche retient-elle pour ce blocage, et que donne le contrôle d’antériorité ?** Trois. La première, en théorie des modèles, met tous les niveaux dans une seule structure pseudofinie : NP ≠ coNP s’y reformule exactement, mais aucune borne contre Frege n’en est sortie. La deuxième, en pseudo-aléa, utilise des générateurs dont aucun système ne prouve qu’un mot est hors de l’image : on sait les rendre difficiles jusqu’à Frege de profondeur bornée, et une barrière de type « preuves naturelles » est démontrée sous hypothèse. La troisième passe par la topologie et la coloration locale, pour minorer le degré des réfutations algébriques de la 3-coloration. C’est l’« échelle sans borne » relevée par pequalnp, et le contrôle n’a trouvé aucun résultat sur ces graphes.

**Que propose la direction pour le premier cycle ?** Ouvrir la troisième transformation, de portée locale déclarée : montrer que le degré de réfutation de la 3-coloration croît sans borne sur une famille de graphes de Mycielski généralisés. Cette voie est la seule dont les petits cas se calculent exactement et dont un lemme peut viser Lean. Les deux autres deviennent des lectures nécessaires.

## En mots simples

On veut montrer qu’une contradiction ne peut pas être démontrée en peu de lignes, quelle que soit la méthode de preuve. On sait le faire pour des méthodes faibles. Mais chaque fois qu’on autorise un cran de raisonnement en plus, la borne s’affaiblit, ou bien il faut changer d’exemple. Pire : les exemples qu’on sait traiter ont tous une preuve courte dès qu’on enlève la limite de crans. On cherche donc un exemple qui reste difficile à tous les crans à la fois, ou une mesure de difficulté qui ne s’use pas en montant les crans.

## Ce qui manquait

**L’ingrédient qui manque : une borne uniforme en le niveau du système.** Il faut une minoration dont la force ne baisse pas quand la profondeur des lignes, leur degré ou leur type grandit. Il faut aussi une famille de tautologies qui n’a pas de preuve courte connue dans le système sans limite de niveau. Les deux formes se rejoignent : sans la seconde, la première est impossible.

- **Seuil chiffré, côté profondeur.** Pour Frege de profondeur d, un exposant δ = ω(1/d) dans une borne exp(n^δ) suffirait à minorer Frege tout entier, mais il n’est pas connu (Krajíček 2019, p. 335, lu dans la [[2 - Constatations du laboratoire/2026-12-03-resolution-lemme-de-commutation-par-codage|fiche du lemme de commutation]]). Filmus, Pitassi et Santhanam (2011) transforment toute preuve de Frege de taille polynomiale en preuves de profondeur bornée de taille sous-exponentielle. Une borne vraiment exponentielle à profondeur constante minorerait donc Frege `[résumé seulement]`. La meilleure borne connue pour Tseitin sur la grille est de la forme exp(n^{Ω(1/d)}) (Håstad et Risse, 2025) `[résumé seulement]`.
- **Côté degré.** Au degré fixé, une réfutation algébrique se trouve en temps polynomial (Krajíček 2019, lemme 18.3.2, catalogue OUT-20864). Une annonce de P = NP s’appuyait sur ce fait, et pequalnp l’a démentie avec un graphe de 22 sommets dont le degré requis est 5. Sur les deux membres de la famille essayés, le degré croît, mais rien ne prouve que la croissance continue ([[2 - Constatations du laboratoire/2026-12-06-pequalnp-tranche-de-clique-et-annonce-p-egale-np|fiche du 6 décembre]]).
- **Côté système.** L’interpolation faisable échoue pour tout système qui prouve le principe des tiroirs faible. Sous hypothèse cryptographique, elle échoue aussi pour Frege étendu ([[2 - Constatations du laboratoire/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation|clique monotone]]). La largeur n’a pas d’analogue qui décroisse sous restriction pour les plans sécants ni pour Frege ([[2 - Constatations du laboratoire/2026-12-03-resolution-taille-par-la-largeur-en-resolution|taille par la largeur]]).

Aucune affirmation du registre ne porte cet énoncé. `affirmations.py fragiles` : « Aucune affirmation fragilisée par ses appuis ».

## Témoin

1. **La famille change avec le niveau.** Alekseev et ses coauteurs (2026) construisent, pour chaque profondeur d ≥ 2, une famille superpolynomiale en Frege sémantique AC⁰[2] de profondeur d et polynomiale à la profondeur d + 1. La famille dépend de d ([[1 - Fiches de fond/10-parites|fiche 10]]).
2. **Les familles bornées ont des preuves Frege courtes.** Le principe des tiroirs a des preuves de Frege de taille polynomiale (Krajíček 2019, p. 70, catalogue OUT-19396), alors qu’il exige des preuves exponentielles en profondeur bornée ([[2 - Constatations du laboratoire/2026-12-03-resolution-lemme-de-commutation-par-codage|commutation]]). Les tautologies de Kneser–Lovász, exponentielles en profondeur bornée, ont des preuves polynomiales en Frege pour chaque k fixé ([[2 - Constatations du laboratoire/2026-12-03-resolution-kneser-par-borsuk-ulam|Kneser]]). `[Inférence]` Toute borne en profondeur d sur ces familles reste donc sous le seuil de Frege. Ce n’est pas une faiblesse de la méthode, mais une limite des exemples.
3. **Le degré monte sur les cercles du carnet.** Sur la famille du [[2 - Constatations du laboratoire/2026-11-29-blocage-certificat-qui-paie-les-recouvrements|blocage du certificat]], le degré nécessaire croît avec la taille. C’est une borne inférieure de degré pour un certificat d’inclusion-exclusion, pas une borne de taille.
4. **Un système peut prouver ses propres bornes.** Davis et Robere (2026) montrent qu’un fragment de Frege de profondeur d réfute l’existence de courtes preuves de profondeur d du principe des tiroirs, dans un régime de paramètres limité `[résumé seulement]`. `[Inférence]` Les bornes en profondeur bornée ne buttent donc pas sur une impossibilité de les formaliser à ce niveau.

## Ce que le carnet savait déjà

Index par le sens construit le 6 décembre 2026 à 21 h 19, après la dernière fiche lue.

- **Par le sens** (`mots_sens.py -k 10`), quatre questions :
  - « Comment montrer qu’aucun système de preuve ne donne une preuve courte de chaque tautologie, pour séparer NP et coNP ? » : [[1 - Fiches de fond/09-complexite-preuves|fiche 09]] au rang 1, puis [[2 - Constatations du laboratoire/2026-12-03-resolution-kneser-par-borsuk-ulam|Kneser]], [[2 - Constatations du laboratoire/2026-12-06-pequalnp-tranche-de-clique-et-annonce-p-egale-np|pequalnp du 6 décembre]], [[2 - Constatations du laboratoire/2026-11-29-formes-de-p-contre-np|formes de P contre NP]], [[2 - Constatations du laboratoire/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation|clique monotone]], [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|prouver une absence]], [[2 - Constatations du laboratoire/2026-12-01-resolution-ip-pspace-par-l-arithmetisation|IP = PSPACE]], deux notes de concepts et la [[1 - Fiches de fond/06-williams|fiche 06]].
  - « Quelle transformation ramène une borne inférieure sur la longueur des réfutations à une autre branche des mathématiques ? » : [[1 - Fiches de fond/10-parites|fiche 10]], [[2 - Constatations du laboratoire/2026-12-03-resolution-taille-par-la-largeur-en-resolution|taille par la largeur]], [[1 - Fiches de fond/09-complexite-preuves|fiche 09]], [[1 - Fiches de fond/08-comptage-bornes|fiche 08]], [[2 - Constatations du laboratoire/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation|clique monotone]], [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|quatre pistes]], [[2 - Constatations du laboratoire/2026-11-29-bibliotheque-transversale-des-methodes|bibliothèque transversale]].
  - « Pourquoi le degré d’une réfutation algébrique peut-il croître sans borne et comment le minorer ? » : [[2 - Constatations du laboratoire/2026-12-03-resolution-taille-par-la-largeur-en-resolution|taille par la largeur]], [[2 - Constatations du laboratoire/2026-12-03-resolution-arbres-algebriques-par-les-composantes-connexes|arbres algébriques]], [[2 - Constatations du laboratoire/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation|clique monotone]], [[3 - Veille OpenAI Math/openai-math-193|famille 193]], [[1 - Fiches de fond/10-parites|fiche 10]], [[2 - Constatations du laboratoire/2026-12-03-resolution-pcp-par-amplification-de-l-ecart|PCP par amplification]], [[2 - Constatations du laboratoire/2026-11-28-deux-minima-sur-base-2cnf-minimale|deux minima sur base 2-CNF]].
  - « Comment transporter une borne inférieure d’un système de preuve faible vers un système plus fort comme Frege ? » : [[2 - Constatations du laboratoire/2026-12-03-resolution-lemme-de-commutation-par-codage|commutation]], [[1 - Fiches de fond/10-parites|fiche 10]], [[2 - Constatations du laboratoire/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation|clique monotone]], [[2 - Constatations du laboratoire/2026-12-03-resolution-kneser-par-borsuk-ulam|Kneser]], [[2 - Constatations du laboratoire/2026-12-01-methode-magnification|magnification]], [parité hors de AC⁰[p]](2026-12-03-resolution-parite-hors-de-ac0p-par-polynomes.md), [[2 - Constatations du laboratoire/2026-12-03-resolution-szemeredi-quantitatif-par-les-normes-de-gowers|Szemerédi par les normes de Gowers]].
- **Par les mots** (`memoire.py mots`) : « réfutation Frege » rend les fiches 10, clique monotone et taille par la largeur. « Nullstellensatz degré » rend la méthode polynomiale, pequalnp du 6 décembre et la famille 201. « Sherali Adams » rend le blocage du certificat et les problèmes à promesse. « interpolation faisable » rend la seule fiche clique monotone. « coNP » rend les fiches 09, 39, IP = PSPACE et pequalnp du 6 décembre.
- **Lues en entier** : fiches [[1 - Fiches de fond/09-complexite-preuves|09]] et [[1 - Fiches de fond/10-parites|10]], [[2 - Constatations du laboratoire/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation|clique monotone]], [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|quatre pistes]], [[2 - Constatations du laboratoire/2026-12-06-pequalnp-tranche-de-clique-et-annonce-p-egale-np|pequalnp du 6 décembre]], [[2 - Constatations du laboratoire/2026-12-01-methode-verification-locale|vérification locale]], [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|méthode polynomiale]], [[2 - Constatations du laboratoire/2026-12-03-resolution-taille-par-la-largeur-en-resolution|taille par la largeur]], [[2 - Constatations du laboratoire/2026-11-29-blocage-certificat-qui-paie-les-recouvrements|blocage du certificat]]. **Lues en partie** : [[2 - Constatations du laboratoire/2026-12-03-resolution-kneser-par-borsuk-ulam|Kneser]] (transport en complexité des preuves) et [[2 - Constatations du laboratoire/2026-12-03-resolution-lemme-de-commutation-par-codage|commutation]] (transport vers Frege de profondeur bornée).
- **Atelier et registres.** [Ponts des blocages](../../atelier_3d/Ponts%20des%20blocages.md) : le blocage du certificat a pour candidats « taille par la largeur » et « PCP par amplification », non lus par l’atelier. [Lectures nécessaires](../../../laboratoire/02_LITERATURE/lectures-necessaires.md) : Krajíček 2019 pour Tseitin et les sommes de carrés, Fleming, Kothari et Pitassi pour les preuves semi-algébriques, Fleming 2022 pour le corbeau des recouvrements. [Mémoire des échecs](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md) : aucune entrée sur une borne de longueur de preuve ; les entrées voisines (C-345, C-363) portent sur la largeur quatre d’une famille du carnet.
- **Catalogue des outils** (`memoire/catalogue-outils.csv`). Krajíček 2019 y a 1 768 lignes, dont les trois énoncés-pivots ci-dessous : lemmes 19.4.1, 20.1.6 et 20.2.3 (OUT-20704, OUT-20781, OUT-20792). Buss et Nordström 2021 en a 399. La [carte MSC](../../../memoire/carte-transformations-msc.tsv) place la logique (03) à 12 887 documents croisés avec 68 (informatique).
- **Veille pequalnp.** Le dépôt local (`git show`, version 1f99022eb) compte 426 fichiers `L_pcx`. On y trouve de petits cas finis (tiroirs 4/3 et 5/4 en Res(lin) et Res(2)), de l’outillage sur le calcul polynomial modulo 2 et un lemme de composition par cas (L_pcx_382 : si chaque branche d’un recouvrement se réfute en degré D_j, le tout se réfute en degré Σ D_j). Aucun énoncé asymptotique de borne inférieure n’a été vu sur l’échantillon lu. `[Inférence]` Le lemme de composition est l’outil de l’« échelle » : il additionne les degrés, il ne les borne pas.
- **Bilan.** Le carnet avait chacun des morceaux, sans les relier. Il savait que la borne dépend du système (fiche 09), que la famille dépend de la profondeur (fiche 10) et que l’interpolation échoue pour les systèmes forts (clique monotone). Il ignorait le seuil de profondeur de Filmus, Pitassi et Santhanam et les générateurs de complexité des preuves, qui n’avaient pas de fiche. Il ignorait aussi les bornes de degré pour la coloration (Romero et Tunçel, 2022 ; Lauria et Nordström, 2017 ; Conneryd et ses coauteurs, 2023).

## Ce qui débloquerait

Chaque ligne est une hypothèse de lecture. Les trois transformations ne sont pas classées entre elles par leur proximité avec P contre NP. La recommandation qui suit les compare sur les quatre critères du protocole.

### T1 · Théorie des modèles : tous les niveaux dans une structure pseudofinie

- **Transformation.** On remplace « pour chaque taille et chaque niveau, une preuve courte existe » par une seule structure infinie qui vérifie toutes les phrases vraies dans les structures finies. Krajíček 2019 en tire deux équivalences exactes. NP diffère de coNP si et seulement si un petit modèle canonique contient une tautologie qui devient falsifiable dans une extension (lemme 20.1.6, p. 447, OUT-20781). C’est aussi le cas si et seulement si toute structure pseudofinie admet une expansion pseudofinie du type décrit (lemme 20.2.3, p. 450, OUT-20792). L’outil de construction est le forcing avec variables aléatoires (Krajíček 2011).
- **Pourquoi pour ce blocage.** `[Inférence]` La compacité règle d’un coup l’uniformité en niveau : un élément non standard joue tous les niveaux à la fois. C’est par un argument de forcing qu’Ajtai (1988) a obtenu la première borne superpolynomiale en profondeur bornée, pour le principe des tiroirs `[de mémoire]`.
- **Antériorité.** La transformation est publiée et c’est un programme de Krajíček depuis 2011. Aucune borne contre Frege n’en est sortie d’après les sources lues (résumés et extrait de l’éditeur, `[résumé seulement]`). Le carnet n’a aucune fiche sur ce programme.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé. `[Inférence]` Il existe des oracles où NP = coNP et d’autres où les deux classes diffèrent (Baker, Gill et Solovay 1975). Une preuve complète doit donc employer un ingrédient non relativisant, que la reformulation ne fournit pas.
- Familles : compacité et limite, logique · sphère de départ : complexité et algorithmes · sphère visée : logique et preuve (théorie des modèles)

### T2 · Pseudo-aléa : un générateur qu’aucun système ne sait contourner

- **Transformation.** On remplace « une tautologie difficile pour chaque système » par une seule application qui allonge les mots. Elle est difficile pour tous les systèmes de preuve si et seulement si son image rencontre tout ensemble NP infini (Krajíček 2019, lemme 19.4.1, p. 427, OUT-20704). Les tautologies « ce mot est hors de l’image » fournissent des familles candidates qui n’ont pas de preuve Frege courte connue. C’est la seconde moitié de l’ingrédient (témoin 2).
- **Antériorité.** Le générateur de Nisan–Wigderson est difficile pour la résolution et le calcul polynomial (Alekhnovich, Ben-Sasson, Razborov et Wigderson 2004). Il l’est aussi pour la résolution sur les k-DNF (Razborov 2015). Une forme en est prouvée pour Frege de profondeur bornée, dans un cadre naturel (Khaniki 2022). Razborov conjecture la difficulté pour Frege étendu (Krajíček 2019, p. 438, OUT-20749). Pich et Santhanam (2023) tirent P ≠ NP de bornes inférieures pour Frege étendu sur des formules de ce genre. Toutes ces sources sont lues `[résumé seulement]`. Le carnet n’a aucune fiche sur ces générateurs.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : soumis (Pich et Santhanam 2019, sous hypothèses de difficulté : il existe des lois naturelles sur des tautologies difficiles pour lesquelles minorer les systèmes assez forts est infaisable ; `[résumé seulement]`) ; algébrisation : non analysé.
- Familles : probabilités, construction · sphère de départ : logique et preuve · sphère visée : probabilités (pseudo-aléa)

### T3 · Topologie et coloration locale : le degré qui doit monter

- **Blocage visé.** C’est l’« échelle sans borne » relevée par pequalnp. Chaque degré fixé se traite en temps polynomial. Il faut montrer que, sur une famille de graphes sans 3-coloration, le degré nécessaire ne reste borné par aucune constante.
- **Transformation.** On remplace la recherche d’un certificat de bas degré par une propriété locale du graphe : tout petit morceau se colorie. Une obstruction globale, de nature topologique, garantit pourtant l’absence de coloration de l’ensemble.
  - **Outil existant.** Romero et Tunçel (2022) montrent qu’un graphe sans k-coloration, de maille g > 4k, n’a pas de certificat du Nullstellensatz de degré d tant que d + k − 1 < g/(4k). Leur preuve repose sur un seul fait : les petits voisinages sont des forêts, donc coloriables `[résumé seulement]`.
  - **Famille.** Les graphes de Mycielski généralisés d’un cycle impair ont 4 comme nombre chromatique, par une borne topologique (Stiebitz 1985 `[de mémoire]` ; méthode décrite dans la [[2 - Constatations du laboratoire/2026-12-03-resolution-kneser-par-borsuk-ulam|fiche Kneser]]). Leur maille impaire croît, mais leur maille vaut 4, donc le théorème de Romero et Tunçel ne s’applique pas.
  - **Question transformée.** Le théorème reste-t-il vrai si l’on remplace « les petits voisinages sont des forêts » par « les petits voisinages sont biparts » ? La maille impaire jouerait alors le rôle de la maille. *Réponse du cycle 87 (7 décembre 2026) : non sur 𝔽₂, où le degré vaut 3 pour toute la famille (C-503, réfuté) ; ouvert sur ℚ, où 5 ≤ degré ≤ min(2k + 4, r + 5). Le premier auteur de Romero et Tunçel est Julian Romero.*
- **Antériorité.** La 3-coloration exige un degré linéaire en calcul polynomial sur des graphes explicites (Lauria et Nordström 2017) et sur les graphes aléatoires (Conneryd et ses coauteurs, 2023). Tout certificat du Nullstellensatz pour la 3-coloration a un degré au moins 4 (De Loera, Lee, Margulies et Onn 2009) ; *correction du 7 décembre 2026 : ce minorant vaut pour le codage de Bayer sur ℂ (degré des multiplicateurs), pas pour le codage booléen, où le degré 3 suffit sur 𝔽₂ pour toute la famille ([[2 - Constatations du laboratoire/2026-12-07-degre-de-refutation-de-la-3-coloration-sur-les-mycielski-generalises|résultat du cycle 87]])*. Les graphes de Mycielski figurent dans les familles testées par ce groupe, mais aucun résultat publié sur leur degré n’a été trouvé. Aucun lien n’a été trouvé entre les bornes topologiques du nombre chromatique et le degré du Nullstellensatz ou du calcul polynomial. Lectures `[résumé seulement]` ; requêtes listées dans « Pièces ».
- **Portée.** Locale : un seul système, et une borne de degré, pas de taille. `[Inférence]` Le résultat attendu ferait du démenti de pequalnp un théorème sur toute la famille. Il dirait aussi si une obstruction globale suffit à forcer le degré quand les voisinages ne sont pas des forêts.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet.
- Familles : local-global, géométrisation · sphère de départ : algèbre · sphère visée : combinatoire et graphes, géométrie et topologie

### Écartées pour ce jalon, sans classement

Les sphères suivantes ont été examinées. `[Inférence]` Elles agissent sur un système dont la forme des lignes est fixée, et non sur l’uniformité en niveau.

- **Géométrie des polytopes et hiérarchies.** La taille de toute extension linéaire se lit sur un rang de matrice (Yannakakis 1991). Le degré des sommes de carrés borne toutes les petites relaxations semi-définies (Lee 2015).
- **Communication.** Le relèvement de la largeur vers les circuits monotones (Garg 2018).
- **Jeux.** Le jeu de Buss–Pudlák pour Frege arborescent (catalogue OUT-19372 à OUT-19386).

## Recommandation de la direction

Ouvrir un cycle au protocole 2 sur T3, de portée locale déclarée, avec `--direction separation` et `--methode-de` en citant cette fiche. Motifs, selon les quatre critères du protocole :

- **Pertinence.** La question vise un blocage nommé du carnet : l’échelle du démenti de pequalnp et le témoin 3.
- **Nouveauté.** Aucun antécédent n’a été trouvé pour les graphes de Mycielski généralisés, ni pour le passage de la maille à la maille impaire.
- **Faisabilité.** Le degré minimal d’un certificat du Nullstellensatz se calcule exactement par algèbre linéaire sur les petits membres de la famille, avec des entiers exacts.
- **Vérifiabilité.** Un lemme de transfert local, « voisinages biparts ⇒ pas de certificat de degré d », peut viser un énoncé Lean figé avant la phase 6.

T1 et T2 entrent dans la liste des lectures nécessaires. Pour T2, il faudrait d’abord des fiches sur Alekhnovich, Ben-Sasson, Razborov et Wigderson 2004, Razborov 2015 et Khaniki 2022, avant tout cycle. Plafond proposé pour le cycle : 9 appels d’agents, environ 1,1 à 1,2 million de tokens. Les deux critères pesés sont la faisabilité du calcul exact et le coût d’un lemme Lean.

## Conditions de réexamen

- Une source montre que le degré du Nullstellensatz ou du calcul polynomial pour la 3-coloration des graphes de Mycielski généralisés est déjà connu : T3 devient une lecture.
- Une famille de tautologies sans preuve Frege courte connue reçoit une borne exp(n^δ) avec δ = ω(1/d) en profondeur d : le seuil est franchi et le blocage change de nature.
- Un générateur reçoit une borne contre Frege de profondeur bornée valable à toutes les profondeurs : T2 devient prioritaire.

## Pièces

- Fiches citées ci-dessus ; catalogue `memoire/catalogue-outils.csv`, lignes OUT-19396, OUT-20704, OUT-20749, OUT-20781, OUT-20792, OUT-20864 ; dépôt pequalnp, fichiers `L_pcx_382`, `L_pcx_401` et `L_pcx_201` (version 1f99022eb, `git show`).
- Recherches web du 6 décembre 2026, sans aucune donnée du projet, en mode standard sauf mention :
  - forcing avec variables aléatoires et structures pseudofinies ;
  - générateurs de Nisan–Wigderson en complexité des preuves ;
  - Pich et Santhanam 2019 ;
  - degré du Nullstellensatz pour la 3-coloration et graphes de Mycielski (deux requêtes) ;
  - coloration difficile pour le calcul polynomial ;
  - Frege AC⁰[2] en 2025 et 2026 (mode étendu) ;
  - bornes topologiques et degré ;
  - seuil de profondeur de Frege (deux requêtes) ;
  - Tseitin sur la grille ;
  - Davis et Robere 2026 ;
  - maille et Nullstellensatz.
- Sources consultées par leur résumé :
  - [Krajíček, extrait du livre de 2011](https://assets.cambridge.org/97805211/54338/excerpt/9780521154338_excerpt.pdf) ;
  - [Khaniki, CCC 2022](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CCC.2022.17) ;
  - [Pich et Santhanam, FOCS 2019](https://ora.ox.ac.uk/objects/uuid:b038d171-928d-4dfe-abf5-a6fdb03217b2) ;
  - [Romero et Tunçel, arXiv:2212.05365](https://arxiv.org/abs/2212.05365) ;
  - [Lauria et Nordström, arXiv:2306.00125](https://arxiv.org/abs/2306.00125) ;
  - [Conneryd et ses coauteurs, arXiv:2503.17022](https://arxiv.org/abs/2503.17022) ;
  - [De Loera, Lee, Margulies et Onn, arXiv:0706.0578](https://arxiv.org/abs/0706.0578) ;
  - [Håstad et Risse, arXiv:2209.05839](https://arxiv.org/abs/2209.05839) ;
  - [Davis et Robere, ECCC TR26-055](https://eccc.weizmann.ac.il/report/2026/055/) ;
  - [Filmus, Pitassi et Santhanam, notice](https://yuvalfilmus.cs.technion.ac.il/publications/papers/?id=934).

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md`](../../../fiches/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md)
