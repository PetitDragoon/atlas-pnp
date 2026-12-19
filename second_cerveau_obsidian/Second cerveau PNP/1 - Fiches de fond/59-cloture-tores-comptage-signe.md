---
aliases:
  - "Clôture des tores par le comptage des occurrences signées"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/59-cloture-tores-comptage-signe.md"
---

# Clôture des tores par le comptage des occurrences signées

Statut — Extension en taille close le 28 novembre 2026 dans CYC-0033, audité au niveau 3. CYC-0030 reste acquis dans son domaine.  
Relevé — 2026-11-28  
Mots-clés — tore, clôture, occurrences positives et négatives, minimum des occurrences, autarcie, pas parallèles, clause impliquée, protection du bord  
Concepts — coupure, verification, modele, barriere
Repasse — 2026-12-02, GPT (repasse complète, lot 7)

## Questions et réponses

**Comment repérer des variables que l’on peut fixer ensemble sans changer les choix admis sur les variables visibles ?** On compte séparément les apparitions de chaque variable avec chaque signe et on retient le plus petit des deux nombres. Parmi les variables de même score, on essaie les groupes reliés par des clauses et on vérifie toutes les occurrences qu’ils touchent. Pour conserver le verdict sur les variables visibles, on écarte les groupes qui en contiennent une.

**Comment le comptage signé brut retrouve-t-il le tore à pas parallèles après ajout d’une clause impliquée ?** Le score d’un nom est le minimum de ses occurrences positives et négatives. Ajouter x₄ ∨ h₁₁ conserve les scores pertinents et les sept composantes. Le domaine de 121 noms certifie désormais 1 212 occurrences.

**Pourquoi faut-il protéger les ports publics lorsqu’on retire les autarcies détectées ?** Sur ce tore, les retraits autorisés conservent quatre mots de bord. Autoriser un retrait qui traverse le bord en ferait accepter huit et changerait la question de décision.

## En mots simples

Pour chaque variable, on compte séparément ses apparitions sous chaque signe et on retient le plus petit des deux nombres. On réunit les variables qui ont le même score et que des clauses relient entre elles. Pour chaque groupe, on vérifie si ses propres valeurs suffisent à satisfaire toutes les clauses qui le mentionnent. Sur la grille étudiée, une clause supplémentaire change certains comptes sans séparer le groupe recherché. Si on laisse aussi retirer une variable visible, on peut accepter des choix auparavant impossibles.

## Ce qui a débloqué

- **Familles** — combinatoire, décomposition
- **Sphère de départ** — logique et preuve
- **Transformation** — Passer des occurrences signées aux composantes de variables ayant le même score, puis vérifier les affectations sur les occurrences brutes.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Former le graphe de cooccurrence à chaque score et essayer chacune de ses composantes. — ancrage : « Pour chaque score, relier les noms qui coexistent dans une clause et prendre toutes les composantes connexes, singletons compris. »
- **Hypothèse qui rend l’outil applicable** — Le retrait doit protéger les ports sur lesquels on demande le verdict. — ancrage : « La recherche d'une autarcie sur un fichier et la décision d'une relation sur ses ports demandent donc d'identifier explicitement les ports à préserver. »
- **Forme d’obstacle levé** — Il fallait retrouver le groupe malgré une clause supplémentaire qui fait échouer le repérage structurel. — ancrage : « Les sept composantes de comptage persistent et H certifie 1 212 occurrences au lieu de 1 211. »
- **Ce que l’outil ne donne pas** — Un retrait traversant la frontière change les décisions, même s’il est autorisé lorsqu’on ne demande que l’existence d’une solution du fichier.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Compter dans le DIMACS brut les occurrences positives et négatives de chaque nom. Affecter au nom le plus petit des deux compteurs. Pour chaque score, relier les noms qui coexistent dans une clause et prendre toutes les composantes connexes, singletons compris. Pour chaque composante, chercher une affectation signée satisfaisant à elle seule toutes les occurrences brutes touchées et relire leurs indices. Le comptage retrouve le domaine du tore dans les vingt présentations archivées de CYC-0030. Ce constat concerne les fichiers rejoués. [Implémentation](../../../laboratoire/07_EXPERIMENTS/CYC-0033/comptage.py) · [Mesures](../../../laboratoire/07_EXPERIMENTS/CYC-0033/reference_tore.json)

Sur le tore à pas parallèles, les 121 noms du domaine ont score 10. Ajouter x₄ ∨ h₁₁ à la suite du fichier de 9 884 clauses fait passer le nom 11 de (11 positives, 10 négatives) à (12,10) et le nom 4 de (253,0) à (254,0). Le fichier d'origine implique déjà x₄. Les sept composantes de comptage persistent et H certifie 1 212 occurrences au lieu de 1 211. Dans la méthode structurelle de CYC-0030, la nouvelle ligne du noyau rattache la coordonnée 11 à celle de 4, déjà nulle. Sur 9 885 clauses, aucun domaine n'est proposé et H fourni reste certifié. [DIMACS augmenté](../../../laboratoire/07_EXPERIMENTS/CYC-0033/tore-9885.cnf) · [Explication et tests signés](../../../laboratoire/07_EXPERIMENTS/CYC-0033/reference_tore.md)

Le comptage donne aussi un domaine contenant le port 4 et un domaine de deux gardes. Avec les quatre ports publics protégés, l'union des retraits autorisés est de 1 219 occurrences avant l'ajout et de 1 220 après. Les deux résidus gardent les quatre mots 0111, 1011, 1101 et 1111. Autoriser un retrait traversant le bord en ferait accepter huit. La recherche d'une autarcie sur un fichier et la décision d'une relation sur ses ports demandent donc d'identifier explicitement les ports à préserver. La série d'expériences de croissance des tores est close. [Bilan du nouveau jalon de décision](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0033.md)

## Liaisons

- prolonge : [[1 - Fiches de fond/58-tores-croissants-et-directions|Retrouver un tore de p² variables sous deux systèmes gardés croissants]] (clôt l’extension en taille étudiée dans)

## Liens Obsidian

- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Fiche d'origine, qui fait foi : [`fiches/59-cloture-tores-comptage-signe.md`](../../../fiches/59-cloture-tores-comptage-signe.md)
