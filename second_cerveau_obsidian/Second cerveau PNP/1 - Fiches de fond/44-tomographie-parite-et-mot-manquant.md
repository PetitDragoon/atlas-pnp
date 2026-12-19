---
aliases:
  - "Retrouver la garde d’une parité et le mot qui manque"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/44-tomographie-parite-et-mot-manquant.md"
---

# Retrouver la garde d’une parité et le mot qui manque

Statut — Démonstration mathématique sur le modèle de parité gardée et mesures reproductibles de CYC-0013.  
Relevé — 2026-11-28  
Mots-clés — tomographie discrète, garde, parité, solution manquante, comptage projeté, ROBDD, marges, omission, variable privée  
Concepts — affine, decision, compression, coupure, verification, modele
Repasse — 2026-12-02, GPT (repasse pilote) ; complément 2026-12-02, GPT (Fournit, Manque)

## Questions et réponses

**Comment retrouver la variable qui commande une contrainte quand une seule combinaison autorisée a disparu ?** L’omission déplace d’une unité le déséquilibre de chaque variable. Avec au moins trois données, une seule variable conserve un écart supérieur à un. Une fois son rôle connu, la comparaison avec le modèle intact localise la combinaison absente.

**Comment retrouver la garde d’une parité quand un mot manque dans une branche ?** Avec au moins trois données, la garde est le seul bit dont le déséquilibre entre ses deux valeurs dépasse un après l’omission. Le signe identifie la branche active, puis un chemin de désaccord dans les diagrammes localise le mot.

**Pourquoi l’enveloppe affine ou des requêtes sur des mots isolés peuvent-elles manquer l’omission ?** Retirer 0000 du bloc de 19 clauses laisse l’enveloppe affine de sa branche intacte. Pour certifier un modèle intact avec pour seul accès la prolongeabilité d’un mot, il faudrait interroger chaque mot autorisé.

## En mots simples

Une variable commande une règle qui porte sur toutes les autres. Quand la règle est active, seule la moitié des combinaisons convient. Même si une combinaison manque, les deux valeurs de la commande ont encore des effectifs assez différents pour la reconnaître. On compare ensuite les combinaisons observées à celles que la règle autorise. Le premier désaccord indique laquelle remettre, et on vérifie que cette réparation suffit.

## Ce qui a débloqué

- **Familles** — combinatoire, construction
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Compter les marges sur le support projeté, puis parcourir un désaccord entre deux diagrammes (§ Résultat). — ancrage : « S’il manque un mot, un chemin de désaccord le retrouve. »
- **Hypothèse qui rend l’outil applicable** — Le bord est fourni et une omission au plus affecte le modèle gardé à trois données ou davantage (§ Résultat). — ancrage : « Une seule omission déplace d’une unité la différence des effectifs pour chaque bit. »
- **Forme d’obstacle levé** — Retrouver la commande puis l’omission, même quand les relations affines restent les mêmes (§ Résultat). — ancrage : « La garde reste l’unique bit dont le déséquilibre dépasse un. »
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Le bloc historique de 19 clauses cache la règle suivante. Le bit 4 à zéro impose une parité paire aux bits 1, 2 et 3. À un, il les laisse libres. La fiche 43 retrouvait ce rôle en essayant toutes les affectations du bloc. Le nouveau détecteur reçoit les clauses et le bord. Il projette existentiellement les variables privées et compte les mots visibles dans un diagramme binaire partagé. Sur la variante amputée, il retrouve le mot 0000, dont le retrait laisse pourtant intacte l’enveloppe affine de la branche. [[1 - Fiches de fond/43-cristallographie-tomographie-et-sat|Point de départ]] · [Entrée historique](../../../laboratoire/07_EXPERIMENTS/CYC-0012/contre-exemple-3-donnees.cnf)

**Pourquoi la garde reste visible.** Avec n ≥ 3 bits de données, la branche libre admet 2ⁿ mots, la branche de parité en admet 2ⁿ⁻¹. Chaque donnée individuelle vaut aussi souvent zéro que un dans la relation entière. Une seule omission déplace d’une unité la différence des effectifs pour chaque bit. La garde reste l’unique bit dont le déséquilibre dépasse un. Son signe identifie la valeur activante. Le second contrôle construit les deux modèles de parité possibles et les compare au support observé. S’il manque un mot, un chemin de désaccord le retrouve. Remettre ce mot doit rendre les diagrammes identiques. Un intrus ou une autre omission empêche cette égalité. [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0013.md)

**Ce qui a été mesuré.** Les 42 essais portent sur 3, 4, 8, 16, 32, 64 et 128 données, avec une garde et des variables internes. À chaque taille, les deux présentations d’un bloc intact, d’un trou sur la branche active et d’un trou sur la branche libre donnent les témoins attendus. Une présentation mélange et complémente les noms. À 128 données et une garde, le plus grand diagramme projeté a 383 nœuds accessibles. La plus grande allocation cumulée est de 64 247 nœuds. Un oracle indépendant contrôle 3 464 mots du bord aux petites tailles et sur les contrôles supplémentaires. Sur trois ports au total, un même petit support peut correspondre à trois gardes différentes. [Mesures, contrôles et reproduction](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0013-experience.md) · [Données détaillées](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0013-mesures.json)

**Limite de la méthode.** Les clauses et le bord désigné sont fournis. Avec la seule possibilité de demander si un mot précis a une extension, certifier un modèle intact demanderait de vérifier chacun de ses mots autorisés. Le gain observé vient de la représentation partagée des clauses projetées. Sur d’autres familles, les diagrammes intermédiaires peuvent devenir exponentiels. Le lemme Lean porte sur l’équivalence entre réparation exacte et omission unique. [Projection symbolique](../../../experiences/projection_tomographique.py) · [Reconnaissance](../../../experiences/tomographie_parite.py) · [Portée du contrôle formel](../../../laboratoire/01_PROBLEM/cycle-0013/formalisation.md)

## Liaisons

- remplace : [[1 - Fiches de fond/43-cristallographie-tomographie-et-sat|Ce que la cristallographie et la tomographie permettent de tester sur SAT]] (remplace l’énumération du petit témoin de tomographie proposé dans)
- résout : [[1 - Fiches de fond/41-substituer-les-copies-avant-parite|Substituer les copies privées avant de retrouver la parité]] (retrouve la garde du bloc dont les portes OU et ET faisaient refuser le détecteur de)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Fiche d'origine, qui fait foi : [`fiches/44-tomographie-parite-et-mot-manquant.md`](../../../fiches/44-tomographie-parite-et-mot-manquant.md)
