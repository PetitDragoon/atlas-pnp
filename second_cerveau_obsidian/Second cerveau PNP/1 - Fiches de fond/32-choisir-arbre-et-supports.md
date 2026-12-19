---
aliases:
  - "Choisir l’arbre des clauses et éprouver le choix du format de SAT"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/32-choisir-arbre-et-supports.md"
---

# Choisir l’arbre des clauses et éprouver le choix du format de SAT

Statut — Règle constructive et obstruction de représentation, CYC-0006  
Relevé — 2026-11-27  
Mots-clés — arbre de fusion, ordre d’élimination, largeur arborescente, résolution, Krom, 3-CNF, parités privées, séparateur équilibré, table dense  
Concepts — decision, modele, compression, uniforme, borne
Repasse — 2026-12-02, GPT (repasse complète, lot 5)

## Questions et réponses

**Comment choisir quels groupes de clauses réunir quand l’entrée donne seulement les clauses et que la taille des tables dépend de ce choix ?** Pour des clauses binaires, un arbre en peigne suffit avec des supports décrits par d’autres clauses binaires. Dans le cas général, on construit un arbre à partir d’un ordre d’élimination des variables. Le calcul par tables est polynomial pour les largeurs logarithmiques couvertes par le seuil de la règle.

**Comment choisir un arbre de fusion à partir des seules clauses SAT ?** La règle construit un peigne avec projection par résolution pour les clauses binaires. Dans le cas général, elle part d’un ordre d’élimination de degré minimum sur le graphe primal et peut chercher des séparateurs sur les variables marquées.

**Pourquoi un support universel peut-il rester peu coûteux même sur un arbre de grande largeur ?** Un drapeau et les coordonnées suffisent à le décrire. Pour les parités testées à 128 variables, ce choix maintient le pic à huit cellules par table. Les triplets positifs donnent ensuite un support non constant.

## En mots simples

On reçoit les clauses sans indication sur l’ordre dans lequel il faut les réunir. Quand elles ont au plus deux littéraux, on peut les ajouter une à une et décrire par de courtes clauses les choix encore possibles. Dans le cas général, on regarde quelles variables figurent ensemble pour choisir les regroupements. La place nécessaire dépend aussi de la façon d’enregistrer les choix. Quand ils sont tous permis, une seule indication peut tenir lieu d’une table entière.

## Ce qui a débloqué

- **Familles** — construction, décomposition
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Construire l’arbre à partir des clauses, en utilisant le graphe des variables pour choisir les regroupements dans le cas général.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Former un arbre de groupes de clauses à partir d’un ordre d’élimination sur le graphe des variables. — ancrage : « Sinon, elle construit un ordre par élimination de degré minimum dans le graphe des variables, puis un arbre binaire de groupes de clauses. »
- **Hypothèse qui rend l’outil applicable** — La garantie polynomiale par tables suppose une largeur logarithmique dont la constante est couverte par le seuil de recherche. — ancrage : « Pour un graphe de largeur arborescente O(log N) avec la constante couverte par son seuil, le choix et le calcul des supports par tables sont polynomiaux. »
- **Forme d’obstacle levé** — Il fallait construire les regroupements à partir des clauses, même quand aucun arbre n’accompagne l’entrée. — ancrage : « Comment choisir un arbre de fusion à partir des seules clauses SAT ? »
- **Ce que l’outil ne donne pas** — Le drapeau qui abrège un support universel sur la famille à parités privées ne décrit plus les choix permis quand certains sont interdits. Les clauses positives sur les triplets font apparaître ce cas.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

La règle prend les clauses seules. Si elles sont binaires, elle construit un peigne et résume les états prolongeables par résolution en 2-CNF. Sinon, elle construit un ordre par élimination de degré minimum dans le graphe des variables, puis un arbre binaire de groupes de clauses. Elle peut chercher un meilleur ordre par séparateurs sur au plus O(log N) variables marquées. Pour un graphe de largeur arborescente O(log N) avec la constante couverte par son seuil, le choix et le calcul des supports par tables sont polynomiaux. Un ordre déjà calculé fournit un certificat de largeur qu’un test peu coûteux permet de réutiliser. [Règle figée](../../../laboratoire/01_PROBLEM/cycle-0006/regle.md) · [Choix et comparaison des deux politiques d’arrêt](../../../laboratoire/07_EXPERIMENTS/CYC-0006/experience.md)

La clique positive à 40 variables produit un support d’au plus 38 clauses dans les essais. Le compteur-multiplexeur se traite à partir de ses clauses parce que son graphe primal a une décomposition de largeur logarithmique. Les mesures montrent la différence entre existence d’une borne polynomiale et taille des calculs réalisables. Sous trois présentations des clauses du compteur à 16 entrées, la plus grande table matérialisée comporte 131 072 à 262 144 cellules. [Données, seuils et commandes de reproduction](../../../laboratoire/07_EXPERIMENTS/CYC-0006/campagnes.md)

Pour éprouver le format choisi, introduisons une variable privée yᵢⱼ pour chaque paire de bits publics et imposons yᵢⱼ = xᵢ XOR xⱼ par quatre clauses ternaires. Toute affectation des bits publics possède un unique prolongement. Dans l’arbre effectivement produit, le premier groupe qui élimine un bit public a n−1 bits publics en frontière et ses 2^(n−1) clés sont toutes acceptées. Plus généralement, les sous-arbres d’occurrence des n variables publiques s’intersectent deux à deux. Leur intersection contient un nœud interne de degré au plus trois, donc l’une des coupures voisines partage au moins ⌈2n/3⌉ variables publiques. Cette coupure possède au moins 2^⌈2n/3⌉ clés positives, même si des variables privées appartiennent aussi à son bord. Cette obstruction vaut pour tout arbre conservant les feuilles d’origine dès que les clés sont représentées individuellement. [Preuve](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0006.md) · [Prolongement des affectations dans Lean](../../../laboratoire/06_LEAN/CYC-0006/formalisation.md)

Le même arbre des parités peut être exécuté efficacement en représentant un support universel par un drapeau avec ses coordonnées. À n = 128, le calcul complet sur deux présentations garde un pic de huit cellules par table. Les ternaires positives sur tous les triplets produisent un sous-problème sur un nombre linéaire de variables dont le support est non constant. [Expérience sur les deux familles](../../../laboratoire/07_EXPERIMENTS/CYC-0006/support_universel.py)

## Liaisons

- s'appuie sur : [[1 - Fiches de fond/28-supports-sat-par-resolution|Comprimer les états prolongeables de SAT par résolution binaire]] (applique, à partir des clauses, le format binaire de)
- résout : [[1 - Fiches de fond/29-fusion-projection-diagrammes-sat|Pourquoi l’oubli de six bits peut faire grossir un diagramme de SAT]] (retrouve un ordre certifié en partant des seules clauses du compteur étudié dans)
- prolonge : [[1 - Fiches de fond/23-largeur-clique-privee|Combien de clés faut-il écrire, même avec le meilleur arbre de clauses ?]] (étend à une famille de contraintes ternaires signées l’obstruction aux clés explicites de)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/32-choisir-arbre-et-supports.md`](../../../fiches/32-choisir-arbre-et-supports.md)
