---
aliases:
  - "Lean vérifie combien de clauses de largeur quatre sont nécessaires sur deux cercles de 3-SAT"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-lean-deux-minima-quaternaires.md"
---

# Lean vérifie combien de clauses de largeur quatre sont nécessaires sur deux cercles de 3-SAT

Statut — Les deux minima universels sont prouvés dans Lean 4.24.0  
Relevé — 2026-11-28  
Mots-clés — 3-SAT, résolution binaire, DAG, restriction, largeur quatre, clauses distinctes, Lean, certificat fini  
Concepts — decision, verification, borne
Repasse — 2026-12-02, GPT (repasse complète, lot 12)

## Questions et réponses

**Comment prouver qu’un nombre précis de clauses à quatre littéraux est indispensable, même si la même clause peut servir plusieurs fois ?** On compte une seule fois chaque clause distincte utilisée pour obtenir la contradiction. Des restrictions imposent une clause de largeur quatre sur chaque ensemble de variables isolé. Dans chacune des deux familles, une preuve vérifiée atteint le nombre ainsi imposé.

**Comment le certificat de fermeture impose-t-il une clause de largeur quatre ?** Après restriction, la table de 186 clauses contient les 33 axiomes du résidu et reste fermée sous les résolutions admises de largeur au plus trois. Le vide en est absent. Une preuve qui aboutit au vide doit donc avoir utilisé quatre variables restées libres.

**Quelles garanties ont été vérifiées dans Lean pour les deux familles ?** Le noyau vérifie les minima de g et de 2k, avec un minorant valable pour toute preuve admissible et une construction qui l’atteint. La connexité et la satisfaisabilité après retrait d’une clause relèvent de la démonstration mathématique auditée.

## En mots simples

Une longue preuve peut employer plusieurs fois la même clause à quatre littéraux. Pour savoir combien de clauses différentes sont indispensables, on isole une partie des variables et on examine ce qu’on peut encore déduire. Si les clauses plus courtes ne produisent jamais la contradiction, il faut une clause portant sur quatre variables encore libres. Les parties isolées ont trop peu de variables en commun pour que la même clause les couvre toutes. Une preuve construite et vérifiée atteint exactement le nombre requis.

## Ce qui a débloqué

- **Familles** — logique, construction
- **Sphère de départ** — logique et preuve
- **Sphère d’accueil** — logique et preuve
- **Outil** — Vérifier sur une table finie la fermeture sous les résolutions de largeur au plus trois et l’absence du vide. — ancrage : « Dans le résidu local, Lean vérifie que la table de 186 clauses contient les 33 axiomes, que toute résolution admissible de largeur au plus trois de deux de ses membres y reste et que le vide en est absent. »
- **Hypothèse qui rend l’outil applicable** — Les variables libres de deux restrictions sont disjointes ou n’ont que le pivot neutre en commun. — ancrage : « Les ensembles libres choisis sont disjoints entre cœurs, ou ont au plus le pivot neutre en commun dans la seconde famille. »
- **Forme d’obstacle levé** — Rendre le coût indépendant des réemplois et des écritures différentes d’une clause. — ancrage : « Le choix d’une autre écriture ou d’un autre nœud pour une même clause ne change donc pas le coût. »
- **Ce que l’outil ne donne pas** — La certification formelle de ce cycle porte sur les deux minima.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

Pour k ≥ 3, un cercle impose k−1 égalités puis une inégalité avec 2k obligations binaires. Dans la première construction, ces obligations se répartissent entre g cœurs selon une surjection. Le minimum de clauses quaternaires distinctes nécessaires est **g**. Dans la seconde, les 2k blocs gardent leurs axes privés et partagent le seul pivot correspondant aux signes −+−+. Le minimum est **2k**. Le noyau accepte pour chaque formule un minorant sur tout DAG et l’existence d’un DAG de coût exactement égal. [Déclarations Lean finales](../../../laboratoire/06_LEAN/CYC-0051/Minima51.lean) · [[2 - Constatations du laboratoire/2026-11-28-partage-interne-et-deductions-quaternaires|Preuve mathématique des deux familles]]

## Une clause compte une fois, même si la preuve s’en sert deux fois

Toutes les lignes sont des axiomes ou des résolvantes exactes de deux lignes strictement antérieures. La largeur maximale de quatre et l’interdiction des tautologies portent sur toute la preuve. La racine désignée porte le vide. Son cône est le plus petit ensemble contenant la racine et les deux parents de chacun de ses nœuds de résolution. Le coût filtre les nœuds de ce cône, garde ceux de largeur quatre, prend leur étiquette canonique puis élimine les étiquettes répétées. Le choix d’une autre écriture ou d’un autre nœud pour une même clause ne change donc pas le coût. [Définition autonome gelée](../../../laboratoire/06_LEAN/CYC-0051/Cible.terme) · [Version lisible du modèle](../../../laboratoire/06_LEAN/CYC-0051/Base51.lean)

## Comment Lean contrôle le minorant

En fixant une partie des variables, une ligne satisfaite disparaît. Dans une ligne survivante, la restriction efface les littéraux fixés faux. Le lemme sur les ancêtres reconstruit une sous-clause réellement dérivable. Cela autorise à reprendre un parent qui a perdu le pivot, sans ajouter de littéraux. Dans le résidu local, Lean vérifie que la table de 186 clauses contient les 33 axiomes, que toute résolution admissible de largeur au plus trois de deux de ses membres y reste et que le vide en est absent. On en déduit que chaque restriction considérée exige une clause quaternaire sur quatre variables restées libres. Les ensembles libres choisis sont disjoints entre cœurs, ou ont au plus le pivot neutre en commun dans la seconde famille. [Restriction du DAG](../../../laboratoire/06_LEAN/CYC-0051/Restriction.lean) · [Certificat de fermeture](../../../laboratoire/06_LEAN/CYC-0051/Obstruction.lean) · [Deux minorants sans hypothèse additionnelle](../../../laboratoire/06_LEAN/CYC-0051/Lower51.lean)

## Comment Lean contrôle que les bornes sont atteintes

Le premier circuit dérive les quatre valeurs d’axes à partir des trente clauses du cœur, avec une seule clause de largeur quatre. Les quatre états imposés permettent d’obtenir chaque obligation, puis deux tours du cercle produisent des unités opposées. Le compilateur traduit cette dérivation en DAG valide et borne le coût défini sur le cône du vide. L’application du minorant à ce même DAG donne l’égalité exacte. [Construction universelle et deux tours](../../../laboratoire/06_LEAN/CYC-0051/Construction.lean) · [Passage au DAG du modèle](../../../laboratoire/06_LEAN/CYC-0051/Compile51.lean)

Le niveau de vérification de la **connexité** et de la **satisfaisabilité après tout retrait d’une clause** demeure celui de la preuve mathématique auditée de CYC-0049. La cible de CYC-0051 formalise exclusivement les deux minima. [Résultats sémantiques de CYC-0049](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0049.md) · [Bilan et reçus](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0051.md)

## Liaisons

- éprouve : [[2 - Constatations du laboratoire/2026-11-28-partage-interne-et-deductions-quaternaires|Quand une déduction à quatre lampes peut servir plusieurs règles]] (certifie dans Lean les deux minima démontrés dans)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-lean-deux-minima-quaternaires.md`](../../../fiches/2026-11-28-lean-deux-minima-quaternaires.md)
