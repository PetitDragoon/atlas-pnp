---
aliases:
  - "Résolution · Une formule qui dit « la précédente n'a pas de preuve courte » peut-elle être facile ?"
origine: "laboratoire"
releve: "2026-12-11"
source: "fiches/2026-12-11-resolution-formules-de-borne-inferieure-iterees.md"
---

# Résolution · Une formule qui dit « la précédente n'a pas de preuve courte » peut-elle être facile ?

Statut — Résultat publié (Santhanam et Tzameret, STOC 2021 ; version de revue SIAM Journal on Computing 2025, non vue). Lu en entier dans ECCC TR21-138 (version du 23 septembre 2021, 36 pages), le 11 décembre 2026, par un lecteur (agent Claude Opus) puis par le lead de la route « Montrer qu'une réfutation est longue », qui a relu l'énoncé 3.22 et les deux sens de sa preuve dans le texte. PDF téléchargé avec l'accord de l'auteur du carnet (« Oui, les deux »). Aucun contradicteur. Cette fiche sert au cadrage de T2.  
Relevé — 2026-12-11  
Mots-clés — formules de borne inférieure itérées, diagonalisation, pari à deux issues, dichotomie, complexité des preuves, système de preuve idéal, IPS, Grochow–Pitassi, VP contre VNP, permanent, circuits universels, extraction de coefficients, codage CNF, réflexion, cohérence propositionnelle, système raisonnablement fort, résolution, Atserias–Müller, Garlík, Pich–Santhanam, conjecture de Rudich, demi-bits, tables de vérité aléatoires, système optimal, conjecture de Razborov, générateurs de complexité des preuves  
Concepts — barriere, borne, meta, transfert, modele  
Repasse — 2026-12-11, lead de la route des preuves (Claude Opus), fiche écrite au format de la repasse  

## Questions et réponses

**Si une formule affirme qu'une autre formule n'a pas de preuve courte, peut-on savoir à l'avance qu'elle ne sera pas facile à prouver ?** Oui, sous une forme précise. Soit elle est vraie, et c'est elle-même une formule difficile. Soit elle est fausse, mais alors la formule dont elle parle a une preuve. Si l'on itère « la précédente n'a pas de preuve courte », on obtient une suite de formules qui sont toutes difficiles, ou bien qui alternent à partir d'un rang entre fausses et faciles. Le cas « toutes faciles » est exclu.

**Que démontrent Santhanam et Tzameret ?** Deux choses.
- Pour le système de preuve algébrique IPS sur un corps fini, VP ≠ VNP équivaut à l'absence, infiniment souvent, de réfutations courtes pour une famille explicite de CNF. Ces CNF disent qu'il existe une réfutation IPS courte de l'énoncé « le permanent a de petits circuits » (théorème 3.22).
- Pour tout système « raisonnablement fort », les formules itérées obéissent à la dichotomie de la question précédente (théorème 4.5). Leur hypothèse, selon laquelle toutes les itérées sont des tautologies difficiles, est démontrée pour la résolution sans condition (corollaire 4.8). Elle l'est pour un système qui simule Frege étendu sous la conjecture de Rudich, à chaque k fixé (théorème 4.12).

**Qu'est-ce que l'article ne donne pas ?** Il ne donne aucune borne sans condition pour Frege, Frege étendu, AC⁰[p]-Frege, le calcul polynomial ou le Nullstellensatz. On ne sait pas si les formules de l'énoncé 3.22 sont des tautologies. Le théorème 3.22 suppose VP ≠ VNP dans un sens et le conclut dans l'autre. L'hypothèse des itérées reste une hypothèse pour Frege et Frege étendu, et elle échoue s'il existe un système optimal raisonnablement fort (proposition 4.6).

## En mots simples

On veut montrer qu'une formule n'a pas de preuve courte, sans savoir si elle est vraie. L'astuce est de lui faire dire « telle autre formule n'a pas de preuve courte ».
- Si elle est vraie, l'autre formule est difficile.
- Si elle est fausse, l'autre formule a une preuve courte. Un système qui sait vérifier ses propres preuves, ce que font Frege et Frege étendu, prouve alors rapidement que la première est fausse.

On empile ces formules comme des miroirs face à face : chacune parle de la précédente. Ou bien toutes sont vraies et difficiles, ou bien, à partir d'un certain miroir, elles alternent entre « fausse » et « facile ». Elles ne peuvent jamais être toutes faciles.

Le moteur de l'alternance est exactement ce que Gödel interdit aux grandes théories et que les systèmes propositionnels possèdent : prouver sa propre réflexion en taille polynomiale.

## Ce qui a débloqué

- **Familles** — logique, transformation
- **Sphère de départ** — logique et preuve (complexité des preuves : montrer qu'une tautologie n'a pas de preuve courte, par diagonalisation et autoréférence)
- **Transformation** — remplacer « cette formule est difficile » par « la formule précédente n'a pas de preuve courte », puis itérer ; côté algébrique, lire VP ≠ VNP comme l'absence de réfutations courtes d'une CNF qui parle de réfutations IPS
- **Sphère d’accueil** — algèbre (complexité algébrique : VP, VNP, complétude du permanent, circuits universels de Raz), logique et preuve (réflexion, systèmes de Cook–Reckhow)
- **Outil** — la composition : une dérivation courte de « IPSref de la petite instance » à partir de « VNP = VP » à grande dimension, mise bout à bout avec une réfutation courte supposée — ancrage : « On empile ces formules comme des miroirs face à face : chacune parle de la précédente. »
- **Hypothèse qui rend l'outil applicable** — le système p-simule la résolution, est clos par affectation partielle et par modus ponens sur les DNF, et prouve en taille polynomiale sa propre réflexion lb_R(φ, s) ∨ φ (définition 4.2) — ancrage : « Un système qui sait vérifier ses propres preuves, ce que font Frege et Frege étendu, prouve alors rapidement que la première est fausse. »
- **Forme d'obstacle levé** — il fallait une borne inférieure de preuve, alors qu'on ne sait même pas si la formule visée est une tautologie ; la dichotomie écarte au moins le cas « facile » — ancrage : « Elles ne peuvent jamais être toutes faciles. »
- **Ce que l'outil ne donne pas** — une tautologie connue et difficile ; une borne pour une formule explicite dont on sait déjà qu'elle est vraie, comme un énoncé de coloration ; une borne en degré pour le Nullstellensatz
- **Rapport aux barrières** — relativisation : non analysé (seulement citée p. 2, comme justification de la difficulté en complexité des calculs) ; preuves naturelles : non analysé, mais les auteurs situent le travail par rapport à Pich et Santhanam 2019, l'analogue des preuves naturelles en complexité des preuves, qui vaut pour un système non uniforme et des instances aléatoires ; algébrisation : non analysé (absente du texte)

## Définitions exactes

- **IPS** (Grochow et Pitassi 2018 ; définition 2.2). Une réfutation est un circuit algébrique C(x, y, z) tel que C(x, 0, 0) = 0 et C(x, f₁, …, f_m, x² − x) = 1. Les auteurs le décrivent comme un Nullstellensatz écrit sous forme de circuit. La variante IPS^alg omet les axiomes booléens. Une clause devient Π_{i∈P}(1 − x_i)·Π_{j∈N} x_j = 0, les produits restant non développés.
- **« VNP = VP(t, n, d) »** (définition 3.16). C'est le système {Coeff_{M_i}(U(x, w)) = b_i}, en les seules variables d'arêtes w d'un circuit universel U de taille t et de degré d, où b est le vecteur des coefficients du permanent n × n.
- **IPSref(t, d, F)** (définition 3.18). Il dit qu'un circuit de taille t et de degré d est une réfutation IPS de F. Le réfuter revient à prouver une borne IPS pour F.
- **Formules itérées** (définitions 4.1 et 4.3). lb_R(⌈φ⌉, s) est une DNF qui dit que φ n'a pas de R-preuve de taille s(|φ|). On pose lb⁰_R(φ, s) = φ et lb^{k+1}_R(φ, s) = lb_R(lb^k_R(φ, s), s).
- **Système raisonnablement fort** (définition 4.2) : il remplit les quatre conditions de la ligne « Hypothèse » ci-dessus. Les auteurs affirment que Frege et Frege étendu les remplissent, sans donner de source.

## Les énoncés

- **Théorème 3.22** (relu dans le texte, p. 21). VP ≠ VNP sur 𝔽_q si et seulement si la famille {Φ_{t,r,m,d}} n'a pas de réfutation IPS de taille polynomiale infiniment souvent. Le quantificateur exact porte sur des constantes c₀, c₁ et c₂, ainsi que sur les contraintes t > |φ^cnf_{r,m,d}|^{c₁} et m^{c₁} < r < m^{c₂}. Il est à recopier sur le PDF avant toute citation.
  - Le sens (⇒) suppose VP ≠ VNP : c'est l'« Assumption 1 » de la p. 21.
  - Le sens (⇐) est un pari à deux issues. Si la famille est insatisfaisable, Grochow et Pitassi donnent VNP ≠ VP. Sinon, il existe une réfutation IPS de φ, et la correction d'IPS conclut.
- **Théorème 4.5** (dichotomie). Soit R raisonnablement fort. Il existe c tel que, pour tout s avec s(n) > n^c et tout φ sans R-preuve de taille s(|φ|), exactement une de ces deux situations se produit :
  1. pour tout k, φ_k est une tautologie sans R-preuve de taille s(|φ_k|) ;
  2. à partir d'un rang k, φ_{k+i} n'est pas une tautologie pour i impair, et c'est une tautologie avec des preuves de taille poly(s) pour i pair.
- **Hypothèse des bornes itérées** (p. 30). Pour R raisonnablement fort et non polynomialement borné, il existerait s superpolynomiale et φ tels que tous les φ_k soient des tautologies difficiles.
- **Proposition 4.6.** S'il existe un système optimal raisonnablement fort, l'hypothèse échoue.
- **Corollaire 4.8**, d'après Atserias et Müller 2020 et Garlík 2019. L'hypothèse vaut pour la résolution, sans condition, par exemple à partir du principe des tiroirs.
- **Théorème 4.12**, sous la conjecture de Rudich 1997. Pour un système R qui simule Frege étendu (Frege étendu auquel on ajoute les axiomes ttable(f^SAT_n, 2n^ℓ)) et pour des tables de vérité aléatoires D_N = Randtt(n, n^ℓ), chaque itérée lb^k_R(D_N, N^c), à k fixé, est une tautologie sans R-preuve courte avec probabilité 1 − o(1). Le théorème renforce le lemme 3 de Pich et Santhanam 2019, qui est le cas k = 2.

## Comment la preuve marche

1. **Certificat dans VNP.** Toute CNF insatisfaisable a un certificat IPS^alg dans VNP (lemme 2.5). Comme le permanent est VNP-complet par projections, une projection du permanent de dimension k = 6(ℓ + N′) est une réfutation de la petite instance. Cette valeur de k est à relire sur le PDF.
2. **Dérivation dans le système.** IPS^alg dérive IPSref de la petite instance à partir de « VNP = VP » à grande dimension. Les identités polynomiales y sont gratuites, les coefficients sont substitués, puis deux restrictions sont appliquées (lemme 3.25, proposition 3.26). Les détails du lemme 3.20 sont omis par les auteurs.
3. **Composition et correction.** On met bout à bout cette dérivation et une réfutation courte supposée de IPSref. On obtient une réfutation courte de « VNP = VP » à grande dimension, si bien que la formule IPSref correspondante est satisfaisable, ce qui contredit l'hypothèse.
4. **Dichotomie (lemme 4.4).** Si τ n'est pas une tautologie, lb_R(τ, s) a une preuve courte : on substitue un contre-exemple, puis on applique la réflexion et le modus ponens. C'est ce qui fait alterner les itérées dans le cas 2.

## Ce que les auteurs laissent ouvert

L'article n'a pas de liste formelle. Il laisse :
- l'hypothèse des itérées pour Frege et Frege étendu ;
- la question de savoir si Frege de profondeur constante prouve efficacement ses propres bornes (p. 5) ;
- l'innocuité, dans IPS, des axiomes d'extension à variables nouvelles (note 13) ;
- l'analogue algébrique de la conjecture de Razborov ;
- la question de Pudlák 2020 : un système raisonne-t-il efficacement sur ses propres bornes ?

## Ce que cela donne pour la route des preuves

`[Inférence du lead]`
- **Le mur de Gödel absent est un moteur, pas seulement une porte fermée.** Le [dossier des théorèmes de fermeture](../../../laboratoire/02_LITERATURE/route-blocs-2026-12-11-theoremes-de-fermeture.md) notait que Frege prouve sa propre cohérence en taille polynomiale. Ici, la condition 3 de la définition 4.2 (le système prouve sa propre réflexion) est exactement ce qui fait marcher la dichotomie. L'absence de fermeture « à la Gödel » au niveau propositionnel produit donc des formules qui ne peuvent pas être toutes faciles.
- **La méthode ne s'applique pas telle quelle à nos familles.** Les graphes de Mycielski donnent des formules dont on sait qu'elles sont des tautologies, puisque leur nombre chromatique est connu. Le pari à deux issues sert précisément quand on ne sait pas si la formule est vraie. Pour transporter la méthode, il faudrait une formule de coloration qui parle de ses propres réfutations.
- **Pour T2, la carte se précise.** Les auteurs comptent trois sortes de candidats explicites pour des tautologies difficiles en systèmes forts : les générateurs de preuves (Alekhnovich, Ben-Sasson, Razborov et Wigderson ; Krajíček), les principes de réflexion et les tautologies de bornes de circuits. Les formules itérées en sont une quatrième, et les tables de vérité aléatoires y sont des points fixes de lb² sous la conjecture de Rudich. Le cadrage de T2 doit donc partir de cette carte à quatre cases, et non des seuls générateurs.

## Travaux antérieurs employés

Grochow et Pitassi 2018 (système IPS ; pièce maîtresse) ; Atserias et Müller 2020 ; Garlík 2019 ; Pich et Santhanam 2019 ; Rudich 1997 ; Raz 2010 (circuits universels) ; Valiant 1979 ; Strassen 1973 ; Razborov 2015 ; Pudlák 2020 ; Pudlák 1986 ; Alekseev, Grigoriev, Hirsch et Tzameret 2020 ; Forbes, Shpilka, Tzameret et Wigderson 2016 ; Krajíček 2004 (diagonalisation en complexité des preuves) ; Cook et Reckhow 1979. Tous sont cités d'après l'article `[non lus]`.

## Ce que le carnet savait déjà

Requêtes tapées le 11 décembre 2026.
- `rg -i "tzameret"` sur `fiches/` et `laboratoire/02_LITERATURE/` : aucune fiche sur ces travaux. Seules apparaissent des mentions de Hakoniemi, Limaye et Tzameret 2024, de Forbes, Shpilka, Tzameret et Wigderson 2016, et de Pitassi et Tzameret 2016, dans les dossiers des cycles 81, 88 et 91 et dans la [[2 - Constatations du laboratoire/2026-11-29-blocage-partie-multilineaire|fiche de la partie multilinéaire]].
- `rg -i "santhanam"` sur `fiches/` : la magnification (fiches 07 et 25, [[2 - Constatations du laboratoire/2026-12-01-methode-magnification|méthode]]), Gap-MCSP, et la [[2 - Constatations du laboratoire/2026-12-09-que-donne-l-echec-de-la-mesure-quatre-blocages-relus|fiche du 9 décembre]], qui signale le pari à deux issues comme « non lu ».
- `mots_sens.py -k 10`, avec les questions « formules qui disent qu'une borne inférieure n'a pas de preuve courte, diagonalisation, soit tautologie difficile soit non tautologie » et « indémontrabilité des bornes inférieures de circuits dans un système de preuve, barrière de Pich et Santhanam, générateurs de complexité des preuves ». Elles rendent la fiche de fond 09, le [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|blocage du 6 décembre]] (sections « Ce qui manquait » et « Pièces »), la magnification, Williams et MA_EXP.
- Lues : la section T2 du blocage du 6 décembre, et les lignes du dossier des théorèmes de fermeture sur la logique et les preuves.
- **Bilan.** Le carnet connaissait la référence par le dossier du 11 décembre et la barrière de Pich et Santhanam 2019 par résumé seulement. Il ne connaissait ni la dichotomie, ni le rôle de la réflexion, ni le théorème 3.22.

## Relations proposées à l'orchestration

| Cible | Libellé |
|---|---|
| `2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran.md` | précise la transformation T2 : les formules itérées sont un quatrième type de candidat explicite, à côté des générateurs, de la réflexion et des bornes de circuits |
| `2026-12-09-que-donne-l-echec-de-la-mesure-quatre-blocages-relus.md` | établit le pari à deux issues publié en complexité des preuves que la fiche signalait comme non lu |
| `09-complexite-preuves.md` | prolonge la fiche de fond par une dichotomie sur les formules qui parlent de leurs propres preuves |
| `2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante.md` | éclaire le cadre de diagonalisation que Lu, Santhanam et Tzameret rendent inconditionnel |

## Non vérifié

- Le quantificateur exact du théorème 3.22, et les formules des équations 14 à 21 et 29 à 32 : elles sont abîmées dans l'extraction.
- Le degré : la preuve traite des réfutations de degré au plus d(|λ|), avec d(t) = t^ε (p. 22–23), mais l'énoncé 3.22 ne le dit pas. La borne pourrait ne valoir que pour IPS de degré syntaxique au plus taille^ε.
- La remarque de la p. 10, qui dit le résultat « inconditionnel », est en tension avec l'« Assumption 1 » du sens (⇒). Je ne sais pas la réconcilier sans la version SIAM 2025.
- La caractéristique : la VNP-complétude du permanent demande une caractéristique ≠ 2. Il faut probablement q impair.
- La vérification d'une preuve IPS demande la dérandomisation du test d'identité (p. 7). IPS n'est donc pas, sans condition, un système de Cook–Reckhow.

## Sources

- R. Santhanam et I. Tzameret, « Iterated lower bound formulas: a diagonalization-based approach to proof complexity », STOC 2021, ECCC TR21-138, https://eccc.weizmann.ac.il/report/2021/138/ ; copie locale dans `bibliotheque/03-complexite-des-preuves/santhanam-tzameret-2021/` (hors git, SHA-256 46f3597e…26a47b) `[lu]`. Texte extrait par Ghostscript.
- Les références de l'article, citées d'après lui `[non lu]`.

## Pièces

- [Dossier des théorèmes de fermeture](../../../laboratoire/02_LITERATURE/route-blocs-2026-12-11-theoremes-de-fermeture.md), section « Logique et preuves ».
- [[2 - Constatations du laboratoire/2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante|Fiche de Lu, Santhanam et Tzameret]].

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran|Blocage · Pourquoi chaque borne sur la longueur des preuves s’effondre-t-elle dès que le système de preuve gagne un niveau ?]] (précise la transformation T2 : les formules itérées sont un quatrième type de candidat explicite, à côté des générateurs, de la réflexion et des bornes de circuits)
- résout : [[2 - Constatations du laboratoire/2026-12-09-que-donne-l-echec-de-la-mesure-quatre-blocages-relus|Que donne l’échec de la mesure ? Les blocages des quatre routes relus comme des paris à deux issues]] (établit le pari à deux issues publié en complexité des preuves que la fiche signalait comme non lu)
- prolonge : [[1 - Fiches de fond/09-complexite-preuves|Quelle borne sur les preuves suffirait à séparer P et NP ?]] (prolonge la fiche de fond par une dichotomie sur les formules qui parlent de leurs propres preuves)
- éclaire : [[2 - Constatations du laboratoire/2026-12-11-resolution-ac0p-frege-et-bornes-de-profondeur-constante|Résolution · Peut-on montrer sans hypothèse qu'une formule n'est pas facile à prouver, sans savoir si elle est vraie ?]] (éclaire le cadre de diagonalisation que Lu, Santhanam et Tzameret rendent inconditionnel)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-11-resolution-formules-de-borne-inferieure-iterees.md`](../../../fiches/2026-12-11-resolution-formules-de-borne-inferieure-iterees.md)
