---
aliases:
  - "Famille 128 · Un mot commun de longueur au plus double du minimum"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-128/README.md"
---

# Famille 128 · Un mot commun de longueur au plus double du minimum

Statut — Prépublication. Appui ciblé au critère des flèches forcées de CYC-0016.  
Relevé — 2026-11-28  
Mots-clés — superchaîne commune, occurrences, mots périodiques, circuit eulérien, orientation forcée  
Concepts — borne, recherche, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 27)

## Questions et réponses

**Comment écrire un texte qui contient tous les mots demandés sans trop dépasser la longueur du texte le plus court possible ?** Les répétitions à l’intérieur des mots imposent des nombres minimaux d’occurrences, donc un premier budget de lettres. Le manuscrit construit des parcours fermés, puis les relie en dépensant au plus ce budget une seconde fois.

**Quel facteur garantit l’algorithme de superchaîne commune pour des occurrences contiguës ?** La longueur de la superchaîne construite est au plus deux fois la longueur minimale. Les mots doivent apparaître chacun d’un seul tenant.

**Comment la décomposition d’un graphe équilibré en marches fermées caractérise-t-elle une flèche modifiable ?** Dans une orientation compatible, la liaison cachée de q vers t est retournable exactement si d’autres flèches cachées offrent un chemin orienté de t vers q.

## En mots simples

Deux mots peuvent partager des lettres dans le texte final, mais chacun doit y apparaître d’un seul tenant. Les répétitions obligent certaines lettres à revenir plusieurs fois, même dans le texte le plus court. On construit d’abord plusieurs parcours dont le coût compte ces lettres obligatoires. En choisissant où raccorder les parcours, on dépense au plus autant de lettres une seconde fois.

## Ce qui a débloqué

- **Familles** — construction, approximation
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Représenter les sous-mots par les sommets d’un graphe et les occurrences forcées par des multiplicités, puis raccorder les parcours périodiques dans un budget de lettres.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Un budget égal à la période de chaque couche et un choix de rotation paient les raccordements. — ancrage : « Sur un cycle de raccordements, le choix d’une rotation lexicographique maximale fournit un point de contact assez court pour que le budget libéré paie son aller-retour au mot vide. »
- **Hypothèse qui rend l’outil applicable** — Les mots finis sont donnés explicitement et doivent figurer chacun dans un segment contigu du résultat. — ancrage : « Pour toute collection finie $S$ de mots finis fournis explicitement, l’algorithme déterministe construit un mot $T$ contenant chaque élément de $S$ comme sous-chaîne contiguë. »
- **Forme d’obstacle levé** — Il fallait couvrir le coût de la jonction des parcours sans dépasser le premier budget. — ancrage : « Le coût ajouté est au plus $W$. »
- **Ce que l’outil ne donne pas** — La possibilité de retourner une flèche s’éprouve seulement une fois obtenue une première orientation compatible.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Synthèse générale

Étant donnés plusieurs mots, on cherche à les faire tous apparaître dans un seul texte, chacun d’un seul tenant. Par exemple, `aba` et `bab` se logent dans `abab`. La longueur minimale vaut quatre, car un texte de trois lettres ne peut contenir deux mots distincts de trois lettres. L’unique manuscrit de la famille donne un algorithme qui garantit, sur toute entrée, une longueur au plus égale au double du minimum. Pour le laboratoire, c’est un argument intermédiaire qui se transpose exactement. Il explique comment un cycle de flèches permet de changer un réglage tout en conservant les quotas à chaque site.

## Résultat et preuve du manuscrit

**M1.** Pour toute collection finie $S$ de mots finis fournis explicitement, l’algorithme déterministe construit un mot $T$ contenant chaque élément de $S$ comme sous-chaîne contiguë. Si $\mathrm{OPT}(S)$ est la longueur minimale possible, alors $|T|\leq 2\,\mathrm{OPT}(S)$. Le temps est polynomial en la longueur binaire totale de l’entrée, délimiteurs et étiquettes des symboles compris. Les longueurs des mots, elles, se comptent en symboles. On peut supprimer les doublons, les mots vides et les mots contenus dans un autre. Si rien ne reste, la sortie est le mot vide. Le facteur deux vaut pour l’algorithme construit dans M1. La règle gloutonne classique qui fusionne la paire de chevauchement maximal dispose d’une analyse distincte. [M1, p. 1, théorème 1.1 et p. 3, §2] [Manuscrit d’OpenAI du 24 septembre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Polynomial-Time-2-Approximation-for-Shortest-Common-Superstring-September-24-2026/paper.pdf)

La preuve construit d’abord un entier $m(s)$ pour chaque sous-mot contigu non vide des entrées. Tout texte admissible contient au moins $m(s)$ occurrences de $s$, chevauchements compris. Une règle supplémentaire exploite les répétitions périodiques. Dans le cas du seul mot `aaaa`, elle donne respectivement 4, 3, 2 et 1 pour les mots de longueur 1 à 4, alors que les seules contraintes d’extension autoriseraient quatre comptes égaux à 1. La somme $W$ des comptes à une lettre minore donc la longueur optimale. [M1, p. 4, règle (2.6) et lemme 2.1, puis p. 5, exemple après le lemme 2.2]

Les sommets du graphe sont des sous-mots. Ajouter une lettre à droite coûte un, supprimer celle de gauche coûte zéro. Les comptes fixent les multiplicités des arcs de sorte qu’en chaque sommet il entre autant d’arcs qu’il en sort. Le graphe contient tous les mots exigés et coûte déjà $W$. Ses marches fermées se réorganisent en couches, chacune parcourant une période minimale. La difficulté est de raccorder ces couches au mot vide. Chacune reçoit pour budget la longueur de sa période. Sur un cycle de raccordements, le choix d’une rotation lexicographique maximale fournit un point de contact assez court pour que le budget libéré paie son aller-retour au mot vide. Le coût ajouté est au plus $W$. Un circuit eulérien parcourt alors chaque arc une fois. Les lettres ajoutées écrivent un texte contenant tous les mots exigés, de longueur au plus $2W\leq 2\,\mathrm{OPT}(S)$. [M1, p. 5, lemme 2.2 et §3.1, p. 6, lemme 3.2, p. 16–17, théorème 6.3, p. 18, §7]

## Le certificat du cycle 16

**Fait du laboratoire.** Dans le graphe de glace connu, deux flèches doivent entrer à chaque site. On fixe une orientation complète compatible avec les lectures déjà faites. Si une liaison encore cachée pointe de $q$ vers $t$, son sens peut changer exactement quand il existe un chemin de retour de $t$ vers $q$ composé d’autres flèches cachées, suivies dans leur sens. Le cycle 16 établit déjà cette équivalence. [Démonstration du critère](../../../laboratoire/01_PROBLEM/cycle-0016/reponse.md) · [Audit du cycle 16](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0016-audit.md)

**Inférence de transfert.** L’objet commun est le graphe orienté équilibré que M1 décompose en marches fermées [M1, p. 5, §3.1 et p. 18, §7]. Pour l’obtenir dans le laboratoire, on retient les liaisons sur lesquelles deux orientations compatibles diffèrent et on les oriente comme dans la première. À chaque site, les entrées perdues compensent exactement les entrées gagnées. Toute liaison de ce sous-graphe appartient donc à un cycle orienté de liaisons cachées. Réciproquement, inverser un tel cycle conserve chaque quota et chaque lecture. Cet argument justifie le test de retour, une fois un premier prolongement connu. Le facteur deux et le budget de raccordement de M1 sont propres aux mots. Le calcul du premier prolongement appartient au solveur de flot du laboratoire.

**Contrôle sur le témoin.** J’ai régénéré les 262 premières lectures sur 3 456 sites, période 12 et graine 20262337. Pour la liaison 6429 orientée dans le sens 0, la recherche de retour atteint seulement les sites 2927, 3214 et 3215. Imposer le sens 1 donnerait cinq sorties observées, aucune entrée observée et trois liaisons libres sur leur bord. Même toutes entrantes, elles laissent un déficit de deux. Dans le même témoin, un chemin de retour existe pour la liaison 0. J’ai inversé les six arêtes du cycle correspondant et vérifié les 262 lectures et les deux entrées de chaque site. Deux appels au flot, chacun avec le sens opposé imposé sur la liaison testée, ont confirmé respectivement le refus et l’acceptation. [Génération du réseau et contrôles du cycle](../../../experiences/essai_glace.py)

**Verdict.** La décomposition en cycles de M1 appuie l’étape exacte qui distingue une liaison forcée d’une liaison réversible dans CYC-0016. Elle ne change ni le niveau du cycle ni le statut de P contre NP.

**Portée de la relecture.** Lecture du texte paginé des 19 pages, contre-lecture des quantificateurs, des sens d’inégalité et du passage de l’équilibre à la connexité. Les pages PDF 4, 5, 17 et 18 ont aussi été examinées en image à 200 dpi. L’index officiel `formalization.yaml` associe au problème la déclaration `OAI.Superstring.main` dans `OAI/Computability/Superstring/Main.lean`. Le catalogue indique un statut de revue global `unchecked`. Cette lecture ne fournit pas de reçu de compilation spécifique, et je n’ai pas compilé le développement Lean. Le test local porte sur les flèches. L’algorithme complet sur les mots n’a pas été exécuté. La contre-lecture a été effectuée par le même lecteur.

## Travaux antérieurs employés

Liste établie d’après les notices bibliographiques et leurs renvois dans le texte de [M1, bibliographie p. PDF 19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Polynomial-Time-2-Approximation-for-Shortest-Common-Superstring-September-24-2026/paper.pdf#page=19).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Alexander Golovnev, Alexander S. Kulikov et Ivan Mihajlin, *[Solving SCS for bounded length strings in fewer than 2ⁿ steps](https://doi.org/10.1016/j.ipl.2014.03.004)* | 2014 | Le graphe hiérarchique relie des mots qui diffèrent par l’ajout ou la suppression d’une lettre (M1, §3.1). | à verser |
| Alexander Golovnev, Alexander S. Kulikov, Alexander Logunov, Ivan Mihajlin et Maksim Nikolaev, *[Collapsing superstring conjecture](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2019.26)* | 2019 | La représentation sur tous les sous-mots permet de passer du graphe équilibré à une marche couvrant les mots requis (M1, §§1 et 3.1). | à verser |
| Dany Breslauer, Tao Jiang et Zhigen Jiang, *[Rotations of periodic strings and short superstrings](https://doi.org/10.1006/jagm.1997.0861)* | 1997 | Les rotations de mots périodiques sont le précédent de la comparaison des chevauchements (M1, §3.4). | à verser |
| Marcin Mucha, *[Lyndon words and short superstrings](https://doi.org/10.1137/1.9781611973105.69)* | 2013 | Les rotations primitives lexicographiquement extrêmes inspirent le choix du point de raccordement (M1, §3.4). | à verser |
| N. J. Fine et H. S. Wilf, *[Uniqueness theorems for periodic functions](https://doi.org/10.1090/S0002-9939-1965-0174934-9)* | 1965 | La borne d’accord entre deux textes périodiques contrôle la longueur d’un contact (M1, lemme 3.4). | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-128/README.md`](../../../fiches/openai-math-128/README.md)
