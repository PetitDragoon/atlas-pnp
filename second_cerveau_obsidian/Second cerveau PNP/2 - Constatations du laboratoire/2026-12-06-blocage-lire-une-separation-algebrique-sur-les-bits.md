---
aliases:
  - "Blocage · Que doit lire une séparation algébrique pour dire quelque chose d'un calcul sur des bits ?"
origine: "laboratoire"
releve: "2026-12-06"
source: "fiches/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits.md"
---

# Blocage · Que doit lire une séparation algébrique pour dire quelque chose d'un calcul sur des bits ?

Statut — Blocage ouvert. Fiche de cadrage de la route « Importer une séparation algébrique », 6 décembre 2026, rédigée par le lead de la route (Claude Opus 5.5) avant toute reprise du cycle 81. Deux constats marqués `[Inférence]` : le premier n'a pas été retrouvé dans la littérature et attend une relecture indépendante ; le second est déjà connu (Hrubeš 2016).  
Relevé — 2026-12-06  
Mots-clés — passage au booléen, VP ≠ VNP, borne fonctionnelle, idéal du cube, x² − x, multilinéarisation, homogénéisation de Strassen, composante de degré n, jets, ordre d'accord, dérivées discrètes, polynômes non classiques, comptage modulaire, ⊕P, Valiant–Vazirani, algébrisation, Aaronson–Wigderson, extension multilinéaire, cycle 81 ; mesure qui ne dépend que des valeurs, information lue sur un calcul, représentant canonique  
Concepts — barriere, transfert, borne, modele, comptage

## Questions et réponses

**La question figée du cycle 81 (« jusqu'à quel degré la preuve d'OpenAI de VP ≠ VNP tient-elle ? ») reste-t-elle la bonne ?** Non. Son propre bibliothécaire a montré le 29 novembre que le degré du circuit ne compte pas : l'homogénéisation de Strassen extrait la composante de degré n de tout circuit, quel que soit son degré. La variante naturelle, « jusqu'à quel ordre d'accord avec la cible la preuve tient-elle ? », tombe aussi : tant que l'ordre ne dépasse pas n, cet accord ne contraint en rien la composante de degré n. Il faut donc changer de question, pas de paramètre.

**Qu'est-ce qui manque, en une phrase ?** Une information sur un circuit arithmétique qui ne dépend que des valeurs qu'il prend sur {0,1}ⁿ, qui se contrôle porte par porte pour des circuits généraux, et qui reste grande pour une cible explicite. Les deux preuves de VP ≠ VNP lisent au contraire une partie de l'expression formelle, que des termes nuls sur les bits changent à volonté.

**Quelle suite recommander ?** Clore le cycle 81 et ouvrir un cycle neuf au protocole 2 sur une transformation : relire la branche « diagonalisation » des preuves de VP ≠ VNP comme un argument de comptage modulaire sur les valeurs, et dire quelles informations sur le circuit supposé elle consulte. La lecture des valeurs seules algébrise : ce cycle doit donc aussi dire où l'argument utilise la structure du circuit. Décision attendue de l'auteur du carnet.

## En mots simples

On sait prouver qu'une formule algébrique ne peut pas s'écrire avec peu d'opérations, à condition d'exiger que l'expression écrite soit exactement la bonne. Un ordinateur n'exige pas cela : il lui suffit que la réponse soit juste pour chaque entrée faite de zéros et de uns. Entre ces deux exigences, il existe une infinité d'expressions qui donnent les mêmes réponses et diffèrent partout ailleurs. Les preuves connues regardent une partie de l'expression que ces variantes déforment librement. On peut bien demander aux variantes de coller à la cible « plus fort », à un ordre plus élevé, mais tant que cet ordre reste sous le nombre d'entrées, la partie regardée reste libre ; et forcer l'ordre complet coûte, d'après la séparation elle-même, plus que tout polynôme. Ce qu'il faut, c'est une mesure qui ne voit que les réponses et qui reste pourtant assez fine ; ou bien un argument qui lit la structure du calcul sans passer par une expression canonique.

## Ce que le carnet savait déjà

Requêtes tapées le 6 décembre 2026 (index par le sens daté du 6 décembre, 21 h 19, plus récent que les dernières fiches lues) :

- `memoire.py mots "VNP"` : fiches 12, « deux preuves par la méthode », blocage de la partie multilinéaire, résolution VP ≠ VNP par la géométrie métrique, méthode GCT, famille 379, formes de P contre NP, résolution de la parité hors de AC⁰[p], Stepanov–Bombieri, veilles pequalnp et P = BQP du 6 décembre.
- `mots_sens.py -k 10`, quatre questions :
  - « Une borne de circuit arithmétique survit-elle quand le circuit n'a qu'à être juste sur les entrées 0 et 1 ? » : blocage de la partie multilinéaire (rang 1), fiche 15 (représentations), concepts « transporter un résultat » et « limite de méthode », résolution VP ≠ VNP, lemme de commutation, MA_EXP hors de P/poly, veilles pequalnp a167 et OpenAI 182.
  - « Comment transformer une séparation de polynômes formels en séparation de fonctions booléennes ? » : fiche 12 (rang 1), sensibilité par le spectre, veilles 379, 008, 132, 159, 135, fiche 04 (algébrisation), dépôt Breuker.
  - « La preuve de VP différent de VNP algébrise-t-elle ? » : « deux preuves », fiche 12, blocage multilinéaire, méthode GCT, résolution VP ≠ VNP, fiches 05 et 18, panorama, formes de P contre NP. Aucune ne répond : les deux articles n'analysent pas l'algébrisation.
  - « mesure de complexité invariante modulo x carré moins x » : veilles 358, 050, 003, 309, 251, 253, 313, 148, résolution de la parité hors de AC⁰[p], blocage multilinéaire (rang 6). Aucune mesure de ce type.
- `memoire.py mots` et `sens` servent ici aux relations ; `affirmations.py fragiles` : aucune affirmation fragilisée.
- Lues en entier : fiches 12, 04, « deux preuves par la méthode », résolution VP ≠ VNP par la géométrie métrique, méthode GCT, quatre pistes de transformation, blocage de la partie multilinéaire ; énoncé et sources du cycle 81 et son journal ; jet 07 du schéma transportable ; critique de GPT sur la grammaire (section du cube) ; ponts du blocage multilinéaire dans l'atelier ; catalogue d'outils (O'Donnell, Arora–Barak : multilinéarisation de la remarque 8.19, amplification de module de Toda) ; carte des transformations et des barrières du 1er décembre ; liste des lectures.

Ce que le carnet savait :
1. Le degré du circuit est sans effet (cycle 81, Strassen) ; l'obstacle est l'idéal I = (xᵢ² − xᵢ) (blocage de la partie multilinéaire).
2. Dans l'algèbre des fonctions du cube, tout idéal vérifie J² = J : aucune multiplicité n'y vit ; dans l'anneau ambiant, les jets existent mais dépendent du représentant (critique de GPT, refaite par la direction).
3. Le jet 07 proposait de mesurer la tolérance des preuves à l'ordre d'accord m, avec un seuil m ≥ ⌊n/2⌋ + 1 pour fixer la composante de degré n, et un coût de relèvement de l'ordre de n^(O(m)) (non vérifié).
4. Les ponts automatiques de l'atelier pour ce blocage sont faibles ; le seul pont lu (fiche 15, rang d'une table) est déjà connu.
5. La mémoire des échecs n'a aucune entrée pour le cycle 81 : sa suspension du 29 novembre n'y a pas été versée.

Ce qu'il ignorait : les deux constats ci-dessous, et l'état de la littérature sur les trois transformations (section « Antériorité »).

## Ce qui manquait

Une borne inférieure superpolynomiale, pour des circuits arithmétiques généraux, valable pour **tout** polynôme qui coïncide avec la cible sur {0,1}ⁿ (égalité modulo I). Sur F₂, c'est exactement une borne de circuits booléens pour la fonction cible, donc, pour le polynôme du cycle hamiltonien, l'énoncé « compter les cycles hamiltoniens modulo 2 exige des circuits booléens de taille superpolynomiale ». Aucune affirmation du registre ne porte cet énoncé.

## Témoin

Deux constats nouveaux, `[Inférence]` de la direction de route, à faire relire par un intervenant distinct. Ils corrigent le jet 07, qui reste scellé ; l'erratum est ici.

**Constat 1 · L'ordre d'accord ne fixe la composante de degré n qu'à partir de m = n + 1.** Tout générateur xᵢ² − xᵢ s'annule en 0, donc I ⊆ 𝔪 = (x₁, …, xₙ) et Iᵐ ⊆ 𝔪ᵐ : un élément de Iᵐ n'a aucun terme de degré inférieur à m. Si C − f ∈ I^(n+1), les composantes de degré au plus n de C et de f coïncident. Le seuil est exact : pour m ≤ n, tout monôme x^α de degré n est la composante de degré n d'un élément de Iᵐ. On choisit m indices i₁, …, iₘ dans α (avec répétitions), et Q = x^α / (x_{i₁} ⋯ x_{iₘ}), homogène de degré n − m. Le produit Π (x_{iₖ}² − x_{iₖ}) a pour terme de plus bas degré (−1)ᵐ x_{i₁} ⋯ x_{iₘ}, de degré m ; multiplié par Q, il donne (−1)ᵐ x^α en degré n, et rien d'autre en degré n. Exemple : n = 4, m = 3 ≥ ⌊4/2⌋ + 1 ; (x₁² − x₁)³·x₂ ∈ I³ a pour composante de degré 4 le monôme −x₁³x₂ ≠ 0. Le seuil ⌊n/2⌋ + 1 du jet 07 confondait la forme de plus haut degré des éléments de Iᵐ (dans ⟨xᵢ²⟩ᵐ, donc de degré au moins 2m) avec leur partie de plus bas degré. **Conséquence** : un argument qui ne lit que la composante de degré n n'a aucune prise sur un circuit qui colle à la cible à un ordre m ≤ n. La « bande intermédiaire » que gardait en réserve la suspension du cycle 81 est vide pour ces arguments.

**Constat 2 · Relever un circuit jusqu'à l'ordre d + 1 (d : degré de la cible) ne peut pas être bon marché en général, si VP ≠ VNP.** Sur un corps de caractéristique nulle, soit g = Πᵢ (Σⱼ xᵢⱼ yⱼ), calculé par un circuit de taille O(n²). La fonction de g sur le cube a pour représentant multilinéaire f = ML(g), dont la composante multilinéaire de degré 2n vaut per(X)·y₁⋯yₙ (les autres termes de degré 2n répètent un yⱼ et disparaissent). Si toute paire (circuit C de taille s, C ≡ f mod I) se relevait en C′ ≡ f mod I^(2n+1) de taille poly(s, n), le constat 1 et l'homogénéisation donneraient per(X)·y₁⋯yₙ, puis per(X) en posant yⱼ = 1, par un circuit de taille polynomiale : VP = VNP, contre la séparation annoncée. La séparation annoncée interdit donc tout relèvement générique de coût polynomial ; quantitativement, un relèvement de coût L donnerait au permanent n × n un circuit de taille O(L·n²), donc L dépasse la borne annoncée pour le permanent (n^(c·(log n)^(1/3)) chez Anthropic, fiche 12) divisée par O(n²). Le jet 07 estimait le coût à n^(O(m)) sans le vérifier ; le constat 2 en donne une minoration sous la séparation annoncée, pas une majoration. **Déjà connu dans la littérature**, sous une forme plus forte : Hrubeš (ECCC TR15-067, ToCT 2016, résumé seulement) montre que si VP ≠ VNP, une fonction booléenne calculable en temps polynomial (une 2-CNF monotone, ou un produit de fonctions affines) a un polynôme multilinéaire hors de VP, sur tout corps, caractéristique 2 comprise. L'exemple g ci-dessus est un calcul de la direction de route, non retrouvé tel quel dans une source. Un relèvement utile devrait exploiter la cible, pas seulement l'ordre. *Précision du 7 décembre 2026 (contradicteur du CYC-0088, objection 12) : dans l'exemple, la cible a le degré d = 2n et l'ordre utilisé est 2n + 1 ; un relèvement propre à la seule cible ML(g) suffit déjà à contredire VP ≠ VNP. Le contradicteur a relu les constats 1 et 2 et les juge justes.*

## Ce qui débloquerait

Chaque ligne est une hypothèse de lecture.

- Une mesure de complexité définie sur les fonctions du cube (et non sur les expressions), sous-additive ou contrôlée par porte pour des circuits généraux, grande sur une cible explicite.
- Une relecture d'une des deux preuves de VP ≠ VNP qui ne consulte que des valeurs sur {0,1}ⁿ, ou des valeurs comptées modulo un premier, plus une information structurelle sur le circuit que l'algébrisation n'accorde pas.
- Un relèvement dépendant de la cible, au coût contrôlé pour une famille précise.
- Familles : transformation, algébrisation · sphère de départ : algèbre (circuits arithmétiques) · sphères visées : logique et preuve (comptage modulaire), analyse (Fourier d'ordre supérieur sur le cube), algèbre commutative (jets).

## Trois transformations candidates

Ordre de présentation : le coût, mesuré par la disponibilité des textes dans le carnet. Ce n'est jamais une proximité supposée avec P contre NP.

| | T1 · Comptage modulaire | T2 · Dérivées discrètes | T3 · Jets de l'idéal du cube |
|---|---|---|---|
| Sphère d'accueil | logique et preuve, classes de comptage (MSC 03D15, 68Q15) | analyse de Fourier d'ordre supérieur, combinatoire additive (MSC 11B30, 42C10) | algèbre commutative (MSC 13D, 13N) |
| Ce qu'on transporte | la branche « diagonalisation » des preuves de VP ≠ VNP (OpenAI §§ 6–9, Anthropic annexe K), qui somme sur les exécutions puis réduit modulo un premier | la multiplicité, remplacée par l'annulation de dérivées discrètes itérées sur le groupe F₂ⁿ, qui existent sur les fonctions | la multiplicité, prise dans l'anneau ambiant modulo Iᵐ, relevée par les dérivées de Baur–Strassen |
| Théorème importé | Bürgisser 2024 (remarque 4.5, théorème 4.8) : sur F₂, les classes sans borne de degré coïncident, comme fonctions, avec P/poly et ⊕P/poly ; Valiant–Vazirani et Toda (amplification de module) | inégalité inverse des normes de Gowers et polynômes non classiques (Tao–Ziegler) ; normes et lemmes XOR (Viola–Wigderson) | homogénéisation de Strassen ; dérivées partielles en O(s) (Baur–Strassen) ; multiplicités sur le cube (Sauermann–Wigderson) |
| Hypothèse à vérifier | la branche ne consulte que des valeurs du circuit supposé sur le cube, ou modulo p, plus sa structure | la mesure se contrôle porte par porte pour des circuits généraux | un relèvement dépendant de la cible, de coût polynomial |
| État après ce cadrage | ouverte, testable par lecture | voir l'antériorité | fermée sous sa forme générique (constats 1 et 2) |

## Antériorité et filtre des barrières

Recherche faite le 6 décembre 2026 par un sous-agent Claude Opus 5.5 (bibliothécaire), requêtes mathématiques génériques, pages HTML seulement, aucun PDF ouvert. Niveaux de lecture repris de son rapport.

**Ce que la littérature tranche déjà.**
- Multilinéariser coûte cher : Hrubeš 2016 (ci-dessus, `[résumé seulement]`) ; VP, VF et VBP ne sont pas clos par extraction de coefficients si VP ≠ VNP (Bürgisser 2024, exemple qui suit la proposition 3.1, `[lu]` ; la proposition elle-même établit la clôture de VNP. Précision du 8 décembre 2026 : l'extraction y porte sur des variables auxiliaires, non sur les variables de la sortie, voir [l'antériorité de l'ingrédient](../../../laboratoire/02_LITERATURE/route-algebrique-2026-12-08/ingredient.md)).
- Le pont connu entre booléen et algébrique va dans l'autre sens : une séparation booléenne non uniforme entraîne VP ≠ VNP, sur les corps finis et, sous GRH, en caractéristique nulle (Bürgisser, TCS 2000, `[résumé seulement]` ; Bürgisser 2024, § 1 et théorème 4.10, `[lu]`). Le sens « algébrique ⇒ booléen » n'est établi nulle part.
- Sur F₂, les classes sans borne de degré se lisent comme P/poly et ⊕P/poly (Bürgisser 2024, remarque 4.5, `[lu]`), et l'égalité VP = VNP équivaut à leur égalité (théorème 4.8, `[lu]`). Le texte ne distingue pas polynômes formels et fonctions : le passage « fonctionnel ⇒ formel » est exactement le blocage, et il n'est pas couvert (remarque du bibliothécaire).
- Bornes fonctionnelles : profondeur 3 et 4 seulement (Forbes–Kumar–Saptharishi 2016, définition 1.2 et lemme 1.3, `[lu]`) ; modèles restreints et bornes pour les multiples (Forbes–Shpilka–Tzameret–Wigderson, `[résumé seulement]`).
- Calcul « modulo Iᵐ » ou accord d'ordre m sur le cube : **aucun travail de complexité de circuits trouvé**. Les multiplicités sur le cube existent en combinatoire (Alon–Füredi 1993, Ball–Serra 2009, Kós–Rónyai 2012, Sauermann–Wigderson 2020, paru au J. London Math. Soc. en 2022 : degré minimal n + 2k − 3, `[lu, résumé]`). Le constat 1 n'a pas été retrouvé ; c'est un calcul élémentaire.

**T1 · Comptage modulaire.**
- Antériorité : les ingrédients sont publiés (Bürgisser 2024 ; Valiant–Vazirani non uniforme, NP/poly ⊆ ⊕P/poly, théorème 4.10 du livre de Bürgisser 2000, cité par Grenet–Kaltofen–Koiran–Portier, `[lu, source secondaire]` ; ⊕HC est ⊕P-complet, Valiant 2005, cité par Mertens–Moore, `[lu]`). Aucune relecture publiée des branches « diagonalisation » de novembre 2026 en termes de valeurs : non trouvée.
- Relativisation : la diagonalisation lit les paramètres du circuit supposé (`[Inférence]` du carnet, fiche « deux preuves ») ; non analysée par les auteurs.
- Preuves naturelles : l'argument ne définit pas de propriété des tables de vérité ; Anthropic dit ses points spectraux non explicites. Non analysé.
- **Algébrisation, centrale.** Aaronson–Wigderson construisent un oracle A et une extension Ã avec NEXP^Ã ⊆ P^A/poly (forme confirmée par Chen–Hu–Ren 2025, `[lu]`). `[Inférence]` Comme ⊕P ⊆ NEXP relativement à tout oracle, ⊕P^Ã ⊆ P^A/poly : toute preuve que ⊕HC exige des circuits booléens superpolynomiaux est non algébrisante. Or l'extension multilinéaire d'une fonction booléenne, celle qu'accorde Ã, est exactement la « partie multilinéaire » que lisent les preuves de VP ≠ VNP. Conséquence pour T1 : une relecture qui ne consulterait que les valeurs du circuit supposé sur le cube, ou celles de son extension de faible degré, algébriserait et ne pourrait pas conclure seule. Le cycle doit donc nommer l'étape qui lit la **structure** du circuit (ses portes, son rejeu) et dire si elle survit au passage au fonctionnel. C'est le test, pas un défaut.
- Aucune discussion publiée de l'algébrisation des bornes de type VP ≠ VNP n'a été trouvée.

**T2 · Dérivées discrètes et polynômes non classiques.**
- Antériorité : défavorable. Bhowmick–Lovett (CCC 2015, théorème 1.2, `[lu]`) : un polynôme non classique de degré log n + 1 corrèle avec MAJ ; la technique de Razborov–Smolensky ne s'étend pas. Viola–Wigderson (2008) et Tao–Ziegler (2012), `[résumé seulement]`. Aucune borne pour des circuits booléens généraux par normes de Gowers n'a été trouvée.
- Preuves naturelles : `[de mémoire, non sourcé]` la norme U^d se calcule en temps 2^(O(dn)) et une fonction aléatoire a une petite norme ; la propriété serait donc constructive et large, ce qui la place sous la barrière de Razborov–Rudich si des fonctions pseudo-aléatoires existent dans P/poly. Aucune analyse publiée trouvée.
- Algébrisation : non analysée.
- Verdict : non retenue pour un cycle maintenant ; à rouvrir si une source situe ces mesures face aux preuves naturelles.

**T3 · Jets de l'idéal du cube.**
- Antériorité : sous sa forme générique, déjà fermée par Hrubeš 2016 ; le constat 1 montre en plus que la composante de degré n reste libre jusqu'à l'ordre n.
- Barrières : sans objet sous la forme générique. Une version dépendant de la cible reste concevable, mais aucun lemme n'en donne l'idée.
- Verdict : fermée sous sa forme générique.

**Piste écartée en passant.** Le relèvement p-adique (vecteurs de Witt, polynômes amplificateurs de module de Toda, Yao, Beigel–Tarui) donne une multiplicité en p bon marché, au contraire de la multiplicité en x. Il sert déjà à la borne ACC⁰ de Williams. Aucun travail ne s'en sert pour une borne fonctionnelle (non trouvé). Il reste une ligne de la liste des lectures, pas une transformation candidate.

## Recommandation

1. **Ne pas poursuivre le cycle 81 tel quel, ni le recentrer.** Sa question figée est mal posée : son bibliothécaire l'a montré. Sa seule variante naturelle, l'ordre d'accord, est vide (constat 1) ou déjà connue (constat 2, Hrubeš). Le clore par `labo.py decider CYC-0081 … abandonner`, cause `question-mal-posee`, et verser enfin son entrée dans la mémoire des échecs, avec ce qu'il laisse d'utilisable : le dossier de sources, le lien avec Strassen et Bürgisser.
2. **Ouvrir un cycle neuf au protocole 2 sur T1.** Question à figer avec l'auteur : pour la séparation du polynôme du cycle hamiltonien sur F₂ (Anthropic), ou pour la famille d'OpenAI, lister les informations sur le circuit supposé que consulte la branche « diagonalisation ». Il y en a de trois sortes : des valeurs sur le cube, des valeurs de l'extension de faible degré, des données de structure. Dire pour chacune si elle existe encore quand le circuit n'est juste que sur le cube.
   - La réponse est vérifiable ligne à ligne, et le niveau 3 est visé.
   - Échec utile : si toutes les étapes décisives lisent l'expression formelle, la branche est fermée pour le passage au booléen, et on le saura avec la ligne qui casse.
   - Méthodes pressenties, à garder dans les notes de la direction : Bürgisser 2024 (remarque 4.5, théorème 4.8), Valiant–Vazirani, le critère d'algébrisation ci-dessus.
   - Déclaration : `pilotage.py piste --nouvelle --direction separation --portee locale --methode-de` (cycle source à choisir avec l'auteur), en citant cette fiche.
3. **Plafond proposé** : 9 appels d'agents Opus (C, bibliothécaire, carte, A, B, rédacteur, contradicteur, formaliseur, auditeur), environ 1,1 à 1,2 million de tokens d'après les cycles 80 et 83. Motif : la lecture des sections 6 à 9 d'OpenAI et de l'annexe K d'Anthropic est le poste lourd ; une formalisation Lean n'est utile que pour un lemme local, à figer avant la phase 6 si le cycle en produit un.

## Conditions de réexamen

- Une borne fonctionnelle superpolynomiale est publiée pour une classe de circuits au-delà de la profondeur 4.
- Une des preuves de VP ≠ VNP est réécrite en termes de valeurs sur {0,1}ⁿ.
- Un relèvement d'ordre dépendant de la cible, de coût polynomial pour une famille de VNP, est proposé : réexaminer alors le constat 2.
- Une relecture indépendante réfute le constat 1 ou le constat 2.

## Pièces

[Énoncé du cycle 81](../../../laboratoire/01_PROBLEM/cycle-0081/spec.md) · [Sources du cycle 81](../../../laboratoire/02_LITERATURE/CYC-0081-sources.md) · [[2 - Constatations du laboratoire/2026-11-29-blocage-partie-multilineaire|Blocage de la partie multilinéaire]] · [Jet 07 du schéma transportable](../../../laboratoire/02_LITERATURE/schema-transportable/jets/07-partie-multilineaire.md) · [Critique de GPT](../../../laboratoire/02_LITERATURE/grammaire-critique-gpt.md) · [[2 - Constatations du laboratoire/2026-11-29-deux-preuves-de-vp-vnp-par-la-methode|Deux preuves par la méthode]] · [[1 - Fiches de fond/12-vp-vnp|Fiche 12]] · [[1 - Fiches de fond/04-algebrisation|Fiche 04]] · [Carte des transformations et des barrières](../../../laboratoire/02_LITERATURE/transformations-et-barrieres/2026-12-01-carte.md)

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-29-blocage-partie-multilineaire|Blocage · Une borne pour les circuits arithmétiques survit-elle quand le circuit n’a qu’à être juste sur les entrées 0 et 1 ?]] (précise que la composante de degré n reste libre jusqu'à l'ordre n d'accord, dans le blocage décrit par)
- s'appuie sur : [[1 - Fiches de fond/04-algebrisation|L’algébrisation étend le test de l’oracle]] (s'appuie sur l'oracle NEXP^Ã ⊆ P^A/poly pour exiger une étape non algébrisante, d'après)
- prolonge : [[2 - Constatations du laboratoire/2026-11-29-deux-preuves-de-vp-vnp-par-la-methode|Comment les deux preuves annoncées de VP ≠ VNP s’y prennent-elles ?]] (prolonge par un filtre d'algébrisation la question du passage au booléen posée dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits.md`](../../../fiches/2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits.md)
