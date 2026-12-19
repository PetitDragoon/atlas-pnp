---
aliases:
  - "Quel degré de certificat faut-il sur un cercle de lampes, et croît-il avec sa taille ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-le-degre-du-certificat-croit-avec-le-cercle.md"
---

# Quel degré de certificat faut-il sur un cercle de lampes, et croît-il avec sa taille ?

Statut — Reconnaissance de la direction, hors cycle : un critère démontré à la main, une construction calculée aux degrés 1 à 3, une variante calculée aux degrés 1 à 4, des mesures sur des formules cherchées ou tirées au hasard. Rien n’est audité ni inscrit au registre des affirmations.  
Relevé — 2026-11-29  
Mots-clés — certificat quadratique, résidu, degré, cercle de lampes, inclusion-exclusion, Gallot–Kounias, Linial–Nisan, complexité des preuves, 3-SAT, borne inférieure  
Concepts — borne, verification, comptage, decision, barriere
Repasse — 2026-12-02, GPT (repasse complète, lot 14)

## Questions et réponses

**Combien de règles faut-il regarder ensemble pour certifier qu’aucune affectation ne les satisfait toutes ?** Pour chaque degré fixé, la construction donne une formule sans solution qui échappe au certificat de ce degré. Dans cette famille, le nombre de règles à regarder ensemble croît au moins linéairement avec le nombre de variables. Le raisonnement général n’a pas été audité.

**Le degré nécessaire croît-il avec la taille du cercle ?** Oui, d’après cette reconnaissance. Pour tout d, une formule sans solution sur un cercle de 9d + 3 lampes au plus échappe au degré d. Le degré nécessaire dépasse donc le neuvième du nombre de lampes, à une constante près.

**Est-ce une preuve que ces formules sont difficiles ?** Non. Les formules construites sont faciles pour d’autres méthodes. Le résultat mesure la faiblesse de ce certificat, pas la difficulté du problème.

## En mots simples

Un certificat cherche à exclure toute solution en comptant les affectations qui enfreignent certains groupes de règles. On limite le nombre de règles qu’il peut regarder ensemble. On construit alors une formule sans solution et on y choisit un groupe de règles. Chaque manière d’en enfreindre une partie non vide, sans enfreindre aucune autre règle, se produit assez souvent pour que le certificat échoue. Plus on autorise de règles dans un groupe, plus la construction demande de variables. Ces mêmes formules restent faciles à résoudre par un autre procédé.

## Ce qui a débloqué

- **Familles** — construction, combinatoire
- **Sphère de départ** — logique et preuve
- **Transformation** — Minorer le résidu du certificat à partir du nombre d’affectations qui réalisent exactement chaque motif de violations.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Minorer le résidu par l’inverse de la somme des inverses des effectifs des motifs de violations. — ancrage : « L’inégalité de Cauchy–Schwarz donne alors : somme des μ_R·e(R)² ≥ 1 / (somme des 1/μ_R). Ces termes font partie de la somme qui définit Q_d. »
- **Hypothèse qui rend l’outil applicable** — Chaque choix non vide de sélecteurs doit avoir assez de réalisations qui n’enfreignent que les règles correspondantes. — ancrage : « Pour chaque choix non vide de sélecteurs, les lampes libres donnent au moins 2^(d+1) réglages qui enfreignent exactement les règles correspondantes. »
- **Forme d’obstacle levé** — Il fallait faire échouer chaque degré fixé sur une formule sans solution dont la taille reste contrôlée. — ancrage : « Pour tout d, une formule sans solution sur un cercle de 9d + 3 lampes au plus échappe au degré d. »
- **Ce que l’outil ne donne pas** — La variante sans variable imposée au sens de la fiche a été calculée aux degrés un à quatre seulement.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Le certificat

Sur un cercle de n lampes, trois voisines ne sont jamais toutes égales. Une règle interdit un motif sur trois lampes quelconques. Pour un réglage ω, X_i(ω) vaut 1 s’il enfreint la règle i. Au degré d, on choisit une combinaison g des produits d’au plus d indicatrices. Chaque produit s’annule sur toute solution, donc

Q_d = minimum sur g de la somme, sur tous les réglages, de (1 − g(ω))²

est au moins égal au nombre de solutions. Le degré 1 est la borne de Gallot et Kounias citée au cycle 32.

## Le critère

Soit T un groupe de d + 1 règles d’une formule. Pour chaque partie non vide R de T, notons μ_R le nombre de réglages qui enfreignent **exactement** les règles de R, et aucune autre règle de la formule. Alors

Q_d ≥ 1 / (somme des 1/μ_R).

Si cette somme ne dépasse pas un, le degré d ne certifie rien, que la formule ait une solution ou non.

**Démonstration.** Sur un réglage qui enfreint exactement R, g vaut h(R), la somme des coefficients des parties non vides de R de taille au plus d. Le coefficient de T entier est absent, puisque T compte d + 1 règles. La somme alternée des h(R), avec le signe (−1)^|R|, est donc nulle. En posant e(R) = 1 − h(R), la somme alternée des e(R) sur les parties non vides vaut −1. L’inégalité de Cauchy–Schwarz donne alors : somme des μ_R·e(R)² ≥ 1 / (somme des 1/μ_R). Ces termes font partie de la somme qui définit Q_d.

## La construction

Le cercle répète le motif « x, allumée, éteinte ». Aucune suite de trois voisines n’est alors uniforme, quelle que soit la lampe x.

- Les lampes « allumée » et « éteinte » sont imposées par quatre règles chacune.
- Parmi les lampes x : d + 1 **sélecteurs**, d + 1 lampes **libres**, et d − 2 lampes de chaîne quand d ≥ 3.
- La règle t_i est enfreinte quand le sélecteur i est allumé. Les t_i forment le groupe T.
- Une chaîne de règles exige qu’au moins un sélecteur soit allumé.

Un réglage qui respecte les règles imposées et la chaîne allume au moins un sélecteur : il enfreint une règle de T. La formule n’a donc aucune solution. Pour chaque choix non vide de sélecteurs, les lampes libres donnent au moins 2^(d+1) réglages qui enfreignent exactement les règles correspondantes. La somme du critère vaut au plus (2^(d+1) − 1)/2^(d+1), donc Q_d > 1.

## Mesures

| Degré d | Lampes | Réglages | Règles | Borne du critère | Q_d mesuré |
|---:|---:|---:|---:|---|---|
| 1 | 12 | 324 | 35 | Q₁ ≥ 4/3 | 31,39 (exact) |
| 2 | 18 | 5 780 | 52 | Q₂ ≥ 8/7 | 3,56 (flottant) |
| 3 | 27 | 439 206 | 78 | Q₃ ≥ 32/21 | non mesuré |

Sur les petits cercles, une recherche locale donne de pires formules bien plus tôt que la construction. Degré requis de la pire formule trouvée : 2 à six et sept lampes, **3 à huit lampes**, **4 à douze et treize lampes**. Ces valeurs sont des minorants. [Relevé complet](../../../laboratoire/07_EXPERIMENTS/certificats/resultats.txt) · [calcul du résidu](../../../laboratoire/07_EXPERIMENTS/certificats/degre.py) · [construction](../../../laboratoire/07_EXPERIMENTS/certificats/construction.py)

Le programme redonne d’abord le cycle 32 : sur le témoin U, Q₁ = 34/21, le résidu enrichi vaut 22/37 et le degré 2 suffit.

## Sans lampe imposée

La construction impose des lampes par quatre règles. Pour écarter cet artefact, on dit qu’une lampe est **imposée** quand au plus quatre règles de la formule ne lui laissent qu’une valeur.

**Formules tirées au hasard.** On tire des règles jusqu’à n’avoir plus de solution, puis on retire les règles superflues. Presque toutes ces formules sont sans lampe imposée dès douze lampes.

| Lampes | Formules sans lampe imposée | Degré requis moyen | Répartition | Règles enfreintes ensemble, au plus |
|---:|---:|---:|---|---:|
| 8 | 90 | 2,00 | toutes 2 | 3,3 |
| 10 | 165 | 2,22 | 128 à 2, 37 à 3 | 3,8 |
| 12 | 188 | 3,00 | toutes 3 | 4,7 |
| 14 | 191 | 3,14 | 164 à 3, 27 à 4 | 5,6 |
| 16 | 148 | 3,97 | 5 à 3, 143 à 4 | 6,3 |
| 18 | 60 | 4,02 | 59 à 4, 1 à 5 | 7,5 |

Le degré requis gagne environ un cran toutes les cinq lampes. Il reste deux à trois crans sous le nombre de règles qu’un même réglage peut enfreindre : le certificat fait mieux que l’inclusion-exclusion complète, sans cesser de croître.

**Pires formules sans lampe imposée.** La recherche en trouve une de degré 3 dès huit lampes, et les pires formules à douze et treize lampes (degré 4) n’ont aucune lampe imposée.

**Variante de la construction.** Chaque bloc compte un sélecteur, trois lampes et une lampe libre ; six règles disent « le sélecteur allumé entraîne le motif interdit ». Aucune lampe n’est imposée d’avance. Le critère est rempli, par le calcul, aux degrés 1 à 4, sur 10, 15, 21 et 27 lampes. À 15 lampes, le degré 3 échoue aussi (Q₃ ≈ 2,11). `[Inférence]` : cette variante donnerait une croissance d’environ un sixième du nombre de lampes, mais sa validité pour tout d n’est pas démontrée.

**Réserve sur la définition.** « Imposée par quatre règles au plus » est un seuil de convention. Dans la variante, sept règles suffisent à imposer un sélecteur. Toute formule sans solution finit par imposer quelque chose quand on autorise assez de règles.

## Antériorité

Pour des ensembles quelconques, la question est classique. Linial et Nisan montrent que connaître les intersections de K ensembles au plus, parmi n, ne donne la taille de la réunion qu’à un facteur près tant que K reste sous la racine de n. Kahn, Linial et Samorodnitsky donnent l’erreur optimale pour chaque K. [Linial et Nisan, *Approximate inclusion-exclusion*, Combinatorica, 1990](https://link.springer.com/doi/10.1007/BF02128670) · [Kahn, Linial et Samorodnitsky, *Inclusion-exclusion: exact and approximate*, Combinatorica, 1996](https://link.springer.com/doi/10.1007/BF01271266). Seuls les résumés ont été lus.

`[Inférence]` : le critère ci-dessus est sans doute connu sous une autre forme. Ce que cette fiche ajoute se limite au certificat du carnet et à sa réalisation par des règles à trois lampes sur un cercle. Aucune recherche d’antériorité approfondie n’a été faite.

## Ce que cela change

- Le pont « certificats duaux vers la complexité des preuves » de la [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|fiche des preuves d’absence]] reçoit sa réponse : le degré croît, au moins linéairement.
- Un certificat de degré borné ne peut donc pas décider toutes les formules du cercle. C’est une borne inférieure sans hypothèse, mais contre une seule méthode.
- Les formules construites contiennent des lampes imposées : une simple propagation les résout. Mais la croissance se retrouve sur des formules tirées au hasard, sans lampe imposée : elle tient au certificat, pas au dispositif de la construction.
- Question suivante : relier le degré requis à une mesure connue de difficulté, par exemple la largeur des preuves par résolution. Les formules construites ont une petite largeur et un grand degré ; l’inverse existe-t-il ?

## Limites

- Le critère et la construction n’ont été relus par personne. La direction les a écrits et vérifiés par le calcul aux degrés 1, 2 et 3 seulement.
- Pour d ≥ 4, la construction repose sur le raisonnement, sans calcul.
- Les mesures par recherche locale sont des minorants : elles ne donnent pas le degré exact nécessaire à chaque taille.
- La valeur de Q₂ à 18 lampes et toutes les mesures de la section « Sans lampe imposée » viennent de calculs en nombres flottants.
- Les formules tirées au hasard proviennent d’une seule graine, et de 60 à 200 tirages par taille.
- Le résultat porte sur le cercle d’ordre fourni et sur ce certificat. Il ne dit rien d’un autre système de preuve ni de P contre NP.

## Provenance

Rédaction, critère, construction et calculs : Claude (direction), le 29 novembre 2026. La question vient de la lecture de la veille par un contexte Claude Opus 5.5 ([lot 3](../../../laboratoire/02_LITERATURE/preuves-d-absence/lot3.md)). Une relecture par une autre famille de modèles reste à faire.

## Autres questions

**De quel certificat parle-t-on ?** De celui du [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|cycle 32]]. On compte, sur tous les réglages du cercle, combien enfreignent chaque règle, chaque paire de règles, chaque trio. Un calcul de moindres carrés en tire un nombre, le résidu, qui majore le nombre de solutions. Un résidu strictement inférieur à un prouve qu’il n’y a aucune solution.

**Qu’appelle-t-on son degré ?** Le nombre de règles que l’on s’autorise à regarder ensemble. Au degré d, le calcul reste rapide tant que d est fixé.

**Est-ce un artefact des formules construites ?** Non. Sur des formules tirées au hasard, sans lampe imposée, le degré requis monte aussi : 2 à huit lampes, 3 à douze, 4 à seize et dix-huit.

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-28-cercle-et-trio-de-regles|Le trio qui distingue deux cercles de six lampes]] (prolonge le certificat quadratique par des produits de règles de degré quelconque, introduit dans)
- résout : [[2 - Constatations du laboratoire/2026-11-29-prouver-une-absence|Comment prouve-t-on qu’une chose n’existe pas ?]] (résout la question du degré de certificat posée par le pont des certificats duaux de)
- précise : [[1 - Fiches de fond/09-complexite-preuves|Quelle borne sur les preuves suffirait à séparer P et NP ?]] (précise une borne inférieure de degré pour un système de preuve particulier, au sens de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-le-degre-du-certificat-croit-avec-le-cercle.md`](../../../fiches/2026-11-29-le-degre-du-certificat-croit-avec-le-cercle.md)
