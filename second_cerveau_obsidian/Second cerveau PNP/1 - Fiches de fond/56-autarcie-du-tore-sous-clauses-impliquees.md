---
aliases:
  - "Retrouver les auxiliaires du tore malgré plusieurs clauses impliquées"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/56-autarcie-du-tore-sous-clauses-impliquees.md"
---

# Retrouver les auxiliaires du tore malgré plusieurs clauses impliquées

Statut — CYC-0025 clos au niveau 3 pour le repérage sur le tore. Démonstration mathématique auditée et expériences reproduites.  
Relevé — 2026-11-28  
Mots-clés — autarcie, parité gardée, propagation unitaire, clause impliquée, sous-clause minimale, tore, noyau d’incidence, 1594 clauses, 1597 clauses  
Concepts — affine, coupure, compression, verification, modele, barriere
Repasse — 2026-12-02, GPT (repasse complète, lot 7)

## Questions et réponses

**Comment retrouver un groupe de variables internes après l’ajout de clauses qui ne changent aucune solution ?** On cherche d’abord quelles parties de ces clauses sont déjà imposées, puis on garde les plus petites parmi celles qui ont été prouvées. Sur les variables du fichier d’origine, les ajouts impliqués de largeur au plus trois laissent le groupe recherché parmi les candidats. Sa vérification porte ensuite sur les occurrences d’origine.

**Comment les sous-clauses minimales permettent-elles de retrouver le tore après deux ajouts impliqués ?** La règle sonde des unités et des paires par propagation jusqu’au point fixe, puis forme la matrice sur les sous-clauses prouvées minimales. Le contrôle signé relit toutes les occurrences d’origine touchées.

**Quelle portée uniforme possède la garantie de récupération du domaine de 25 noms ?** Pour les ajouts impliqués de largeur au plus trois sur les 71 noms historiques, le domaine reste proposé et il est certifié si une autarcie y subsiste. L’introduction de noms frais change cette hypothèse.

## En mots simples

Des clauses qui découlent déjà des autres peuvent cacher le groupe recherché sans changer les solutions. On essaye de rendre faux un ou deux termes d’une clause et on regarde si cela force une contradiction. On garde les parties les plus petites dont on a ainsi prouvé qu’elles doivent être vraies. Elles permettent de proposer un groupe, que l’on vérifie ensuite sur les clauses telles qu’elles ont été écrites. Quand on introduit de nouvelles variables, une contradiction peut échapper à ces essais et le groupe peut rester caché.

## Ce qui a débloqué

- **Familles** — logique, algébrisation
- **Sphère de départ** — logique et preuve
- **Transformation** — Construire la matrice de recherche sur les sous-clauses prouvées minimales, puis certifier le candidat sur les clauses brutes.
- **Sphère d’accueil** — algèbre
- **Outil** — Sonder les unités et les paires jusqu’à stabilisation, puis former la matrice des sous-clauses minimales. — ancrage : « La règle sonde des unités et des paires par propagation jusqu’au point fixe, puis forme la matrice sur les sous-clauses prouvées minimales. »
- **Hypothèse qui rend l’outil applicable** — Pour la garantie uniforme, les clauses ajoutées sont impliquées, de largeur au plus trois et écrites sur les variables historiques. — ancrage : « Sur les 71 noms historiques, **toute** augmentation par des clauses impliquées de largeur au plus trois laisse le domaine de 25 noms parmi les candidats. »
- **Forme d’obstacle levé** — Il fallait isoler un groupe dont chaque occurrence touchée puisse encore être vérifiée après deux ajouts. — ancrage : « Sur le fichier de 1 594 clauses, seul le groupe de 25 noms passe le contrôle signé de toutes ses 252 occurrences. »
- **Ce que l’outil ne donne pas** — Sur le témoin à variables fraîches, la conséquence à deux termes échappe à la sonde, alors que le groupe fourni reste certifiable.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Dans le tore entièrement ternaire, deux clauses impliquées suffisaient à cacher les 25 auxiliaires à la recherche par omission d’un support. La nouvelle règle sonde si un littéral, ou une paire de littéraux d’une clause, peut être faux sans provoquer de conflit par propagation. Elle réutilise les conséquences prouvées jusqu’au point fixe. Dans chaque clause, elle garde les sous-clauses prouvées minimales pour l’inclusion, puis cherche un domaine sur leur matrice d’incidence. Sur le fichier de 1 594 clauses, seul le groupe de 25 noms passe le contrôle signé de toutes ses 252 occurrences. [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0025.md) · [Témoin positif](../../../laboratoire/07_EXPERIMENTS/CYC-0025/tore-1594.cnf)

Le détecteur reçoit le DIMACS entier. Pour proposer un domaine, il normalise les clauses en éliminant les tautologies et les répétitions, puis construit la matrice sur la vue des sous-clauses minimales. Pour certifier le domaine, il revient aux occurrences signées d’origine, doublons compris, et vérifie sur chacune des occurrences touchées un littéral rendu vrai par le domaine lui-même. Le bord, les noms attendus, les ajouts et leur nombre servent au contrôle expérimental. Avec n noms actifs et m clauses normalisées, il y a au plus s = 2n + 3m sondes distinctes et au plus s(s + 1) tests de propagation. L’élimination de Gauss et la vérification signée par 2-SAT sont également polynomiales. [Démonstration, sections 2 et 3](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0025.md)

L’ancienne version de cette expérience conservait toutes les paires prouvées. En poussant cette règle au point fixe, elle ajoutait des paires comportant un littéral déjà forcé et un seul auxiliaire. La matrice atteignait le rang maximal jusque sur le tore initial, bien que chaque conséquence soit correcte. Avec les sous-clauses minimales, les unités 4 et 7 absorbent ces paires. Pour chacune des 2⁷⁵ sous-familles d’un catalogue explicite de 75 ajouts impliqués, la matrice garde les mêmes lignes et l’autarcie couvre exactement 250 occurrences plus le nombre d’ajouts. [Preuve de l’encadrement](../../../laboratoire/07_EXPERIMENTS/CYC-0025/experience.md) · [Données](../../../laboratoire/07_EXPERIMENTS/CYC-0025/famille.json)

À 1 596 clauses, quatre clauses sur des noms frais imposent a = b si p est faux et a ≠ b si q est faux. Le détecteur retrouve les 25 auxiliaires et certifie 250 retraits. La formule implique donc p ∨ q. Ajouter la seule clause (p ∨ q ∨ h), où h est l’un des auxiliaires, conserve les modèles. Pourtant, sous p = q = faux, les quatre binaires incompatibles n’ont aucune unité à propager et h peut être vrai. La sonde manque p ∨ q. La ternaire reste dans la matrice et rencontre le domaine en un seul nom. Son indicatrice sort du noyau et le rang passe de 70 à 71. Sur ce fichier de 1 597 clauses, fournir le domaine permet encore de certifier 251 retraits. Dans les six cas de la campagne, les seize affectations du bord ont été vérifiées avant et après retrait, en présentation canonique et sous deux renommages signés. Le bloc conserve 12 mots et le fichier entier 4. [Témoin adverse](../../../laboratoire/07_EXPERIMENTS/CYC-0025/tore-1597.cnf) · [Mesures](../../../laboratoire/07_EXPERIMENTS/CYC-0025/campagne.json) · [Audit](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0025-audit.md)

La distinction entre les 71 noms anciens et les quatre noms frais a une preuve. Sur les 71 noms historiques, **toute** augmentation par des clauses impliquées de largeur au plus trois laisse le domaine de 25 noms parmi les candidats. Le vérificateur le certifie dès qu’il possède encore une autarcie. Les 4 232 sondes sur les 46 autres noms couvrent toutes leurs unités et toutes leurs paires signées. Deux couches du tore empêchent ensuite que la classe des 25 se scinde. Un ajout impliqué seulement par le fichier entier peut modifier le bloc où on décide de le placer. La parité locale historique est conservée dans les essais et lorsque le bloc implique lui-même les ajouts qui lui sont affectés. [Preuve sur l’alphabet fixe](../../../laboratoire/07_EXPERIMENTS/CYC-0025/alphabet.md) · [Certificat fini](../../../laboratoire/07_EXPERIMENTS/CYC-0025/alphabet.json)

## Liaisons

- résout : [[1 - Fiches de fond/55-masquer-les-binaires-du-tore|Retrouver les 25 auxiliaires du tore après avoir masqué les clauses binaires]] (récupère les deux supports distincts qui bloquaient)
- précise : [[2 - Constatations du laboratoire/2026-11-28-parite-deux-clauses-impliquees|Deux clauses impliquées éprouvent la reconnaissance de la parité]] (précise l’effet des conséquences redondantes déjà observé dans)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/56-autarcie-du-tore-sous-clauses-impliquees.md`](../../../fiches/56-autarcie-du-tore-sous-clauses-impliquees.md)
