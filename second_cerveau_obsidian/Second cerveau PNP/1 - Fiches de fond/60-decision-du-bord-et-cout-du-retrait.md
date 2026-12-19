---
aliases:
  - "Mesurer le gain d'un retrait sur la décision d'un mot du bord"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/60-decision-du-bord-et-cout-du-retrait.md"
---

# Mesurer le gain d'un retrait sur la décision d'un mot du bord

Statut — CYC-0033 clos le 28 novembre 2026 au niveau 3, pour le théorème local et la comparaison sur un solveur de décision commun.  
Relevé — 2026-11-28  
Mots-clés — décision finale, mot du bord, parité, cycle XOR, 2-SAT, Kosaraju, amortissement, comptage signé, certificat d’autarcie  
Concepts — affine, coupure, compression, verification, modele
Repasse — 2026-12-02, GPT (repasse complète, lot 7)

## Questions et réponses

**Quand vaut-il la peine de retirer des clauses avant de décider de nombreux mots sur le même fichier ?** Sur le cycle étudié, une affectation constante permet de retirer les clauses des paires privées une fois pour toutes. Si le nombre de paires croît comme le carré de la longueur du mot, le même solveur passe d’un coût quadratique à un coût linéaire par requête. Le coût total doit aussi inclure la préparation.

**Comment amortir le retrait d’un cycle de paires privées lors de requêtes SAT sur un même bord ?** Le noyau d’incidence isole les 2k noms et le certificat signé supprime 3k occurrences. Pour k = 2n²+1, le Kosaraju résiduel visite 8n arcs par mot et son coût passe de quadratique à linéaire.

**Quel contrôle empêche d’attribuer au noyau d’incidence un avantage exclusif sur le cas de 915 clauses ?** Regrouper tous les noms présents dans une binaire certifie les mêmes 867 retraits et laisse les mêmes 48 clauses XOR. Un solveur lisant directement la parité décide aussi chaque mot en temps linéaire.

## En mots simples

On pose de nombreuses questions au même fichier en changeant seulement les valeurs visibles. Une partie des clauses peut être satisfaite une fois pour toutes en fixant des variables internes. Après ce retrait, le solveur parcourt moins de liens à chaque question, quelle que soit la réponse. Il faut assez de questions pour amortir le travail initial. Sur cette famille, lire directement la parité du mot donne déjà une décision en temps linéaire.

## Ce qui a débloqué

- **Familles** — algébrisation, décomposition
- **Sphère de départ** — logique et preuve
- **Transformation** — Repérer les paires privées avant les requêtes et comparer les parcours du même solveur sur la formule entière et sur le résidu.
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Utiliser le noyau d’incidence pour isoler les paires et un certificat signé pour autoriser le retrait. — ancrage : « Le noyau d’incidence isole les 2k noms et le certificat signé supprime 3k occurrences. »
- **Hypothèse qui rend l’outil applicable** — Une affectation constante des variables ajoutées doit satisfaire toutes les occurrences qui les mentionnent. — ancrage : « La famille comporte 4n+3k occurrences, et l'affectation constante des 2k nouveaux noms satisfait les 3k occurrences qui les touchent. »
- **Forme d’obstacle levé** — Il fallait réduire le travail répété pour chaque mot, à solveur fixé, quand le nombre de paires est quadratique. — ancrage : « Avec k=2n²+1, le coût par requête passe de Θ(n²) à Θ(n). »
- **Ce que l’outil ne donne pas** — Le coût mesuré par requête porte sur le verdict. Restituer toutes les valeurs demande un travail de sortie supplémentaire.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Un cycle de n états privés y exige y_(i+1)=y_i XOR x_i pour les n bits du bord. Un mot se prolonge si et seulement si sa parité est paire. Attacher k paires privées a_j=b_j, k impair, par les ternaires x₁ ∨ ¬a_j ∨ a_(j+1). La famille comporte 4n+3k occurrences, et l'affectation constante des 2k nouveaux noms satisfait les 3k occurrences qui les touchent. [Énoncé avant campagne](../../../laboratoire/01_PROBLEM/cycle-0033/spec.md) · [Démonstration mathématique](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0033.md)

Le minimum des occurrences positives et négatives vaut 2 sur a_j et 1 sur b_j. Le comptage sépare ainsi chaque paire d'égaux. La composante des a contient en outre le port x₁ ; chaque b isolé reçoit deux unités opposées. Les quatre restrictions d'une arête du cycle sur ses deux états sont elles aussi incompatibles. Aucun retrait n'est admis. Dans la matrice d'incidence, l'égalité impose la même coordonnée sur a_j et b_j. Les k ternaires gardées forment un circuit impair : leur somme annule la coordonnée de x₁ et impose la même coordonnée sur toutes les paires. Leur indicatrice dans le noyau isole alors leur domaine. Le certificat signé permet d'enlever les 3k occurrences avant les requêtes.

Après fixation du mot, les trois voies exécutent le même Kosaraju sur toute la 2-CNF résiduelle. Pour la voie directe et le comptage, les deux parcours visitent en tout 8n+8k arcs lorsque x₁=1 et 8n+12k lorsque x₁=0. La structure demande 8n visites dans les deux cas, pour chaque OUI comme pour chaque NON. Avec k=2n²+1, le coût par requête passe de Θ(n²) à Θ(n). Une préparation bornée par O((n+k)³) suffit à garantir un gain d'ordre sur le coût cumulé dès que Q/n⁴ tend vers l'infini. Un solveur exploitant directement la parité visible décide déjà en Θ(n). [Solveur instrumenté](../../../laboratoire/07_EXPERIMENTS/CYC-0033/decision.py) · [Mesures par requête](../../../laboratoire/07_EXPERIMENTS/CYC-0033/comparaison.json)

À n=12 et k=289, les 4 096 mots distincts du même fichier donnent 2 048 OUI et 2 048 NON. Les visites réelles sur le lot passent de 12 230 656 en direct et par comptage à 393 216 après retrait structurel. Lecture du fichier et préparation comprises, les temps CPU médians sur trois rotations sont respectivement 5,07 s, 5,17 s et 1,71 s sur la machine du laboratoire. Une demande de restitution explicite d'un modèle entier aurait un coût de sortie supplémentaire. [DIMACS](../../../laboratoire/07_EXPERIMENTS/CYC-0033/cycle-12.cnf) · [Durées des neuf passages](../../../laboratoire/07_EXPERIMENTS/CYC-0033/amortissement.json) · [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0033.md)

**Référence ajoutée le 28 novembre 2026, CYC-0036.** Sur le même DIMACS de 915 clauses, réunir les 578 noms présents dans au moins une binaire et fournir ce seul groupe au certificat sur les occurrences brutes donne les 867 mêmes retraits, sans connaître le bord. Cette règle fournit donc également le résidu de 48 clauses et le coût final par mot mesuré après le retrait structurel de CYC-0033. L’échec du comptage signé décrit ci-dessus concerne le regroupement par minimum des deux compteurs. [[1 - Fiches de fond/61-binaires-et-tomographie-du-cycle-attache|Fiche 61 et contrôle signé]]

## Liaisons

- compare : [[1 - Fiches de fond/59-cloture-tores-comptage-signe|Clôture des tores par le comptage des occurrences signées]] (compare son gain sur la décision avec le détecteur par comptage de)
- s'appuie sur : [[1 - Fiches de fond/58-tores-croissants-et-directions|Retrouver un tore de p² variables sous deux systèmes gardés croissants]] (réemploie pour une décision au bord la méthode structurelle de)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/60-decision-du-bord-et-cout-du-retrait.md`](../../../fiches/60-decision-du-bord-et-cout-du-retrait.md)
