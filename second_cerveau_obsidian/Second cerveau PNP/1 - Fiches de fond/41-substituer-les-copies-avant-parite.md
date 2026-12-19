---
aliases:
  - "Substituer les copies privées avant de retrouver la parité"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/41-substituer-les-copies-avant-parite.md"
---

# Substituer les copies privées avant de retrouver la parité

Statut — Preuve mathématique et expériences reproductibles de CYC-0012  
Relevé — 2026-11-27  
Mots-clés — SAT, ports copiés, substitution, parité gardée, équivalences signées, profils affines, portes OU et ET, projection existentielle, 3-CNF  
Concepts — affine, compression, coupure, verification, modele, barriere, decision
Repasse — 2026-12-02, GPT (repasse complète, lot 6)

## Questions et réponses

**Comment simplifier un bloc de clauses qui répète une même valeur sur plusieurs fils tout en gardant la réponse pour chaque choix des variables visibles ?** Les équations reconnues permettent de trouver des variables qui prennent toujours la même valeur ou des valeurs opposées. On ne remplace que les copies privées. Sur la chaîne étudiée, les équations de parité redeviennent alors lisibles.

**Pourquoi ne substitue-t-on que les copies privées après élimination de Gauss ?** Deux formes ayant les mêmes coefficients libres sont égales ou opposées selon leur constante. Substituer les copies privées raccourcit le bloc tout en gardant le verdict pour chaque affectation des noms visibles d’origine.

**Quelle réalisation de XOR déjoue la substitution des variables égales ou opposées ?** Un câblage de la parité gardée avec portes OU, ET et une entrée niée admet la même projection sans aucune paire de variables distinctes toujours égales ou opposées dans le bloc.

## En mots simples

Plusieurs fils d’un montage peuvent toujours porter la même valeur ou des valeurs opposées. Quand les équations le garantissent, un seul fil peut tenir lieu d’une copie à l’intérieur du montage. Les fils visibles gardent chacun leur nom pour que chaque choix imposé de l’extérieur conserve sa réponse. Sur la chaîne étudiée, ces remplacements font réapparaître la règle de parité. Un autre câblage donne la même règle sans offrir de telles copies.

## Ce qui a débloqué

- **Familles** — algébrisation, transformation
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Écrire les valeurs des variables en fonction des paramètres libres pour reconnaître les copies privées et les remplacer.
- **Sphère d’accueil** — algèbre
- **Outil** — Comparer les coefficients libres et les termes constants pour repérer les copies égales ou opposées. — ancrage : « Deux formes ayant les mêmes coefficients libres sont égales ou opposées selon leur constante. »
- **Hypothèse qui rend l’outil applicable** — La garantie sur la chaîne suppose des copies privées aux signes cohérents et compensés aux occurrences. — ancrage : « La garantie vaut pour des arbres privés de copies à signes cohérents, dont les occurrences sont réparties entre les nœuds avec les signes compensés. »
- **Forme d’obstacle levé** — La simplification du bloc conserve la réponse attachée à chaque affectation visible d’origine. — ancrage : « Substituer les copies privées raccourcit le bloc tout en gardant le verdict pour chaque affectation des noms visibles d’origine. »
- **Ce que l’outil ne donne pas** — Un câblage de la même parité peut ne comporter aucune paire de variables substituables.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Sur le bord d’un nœud de clauses, deux variables qui ont les mêmes coefficients dans les paramètres libres d’un système XOR reconnu ont des valeurs égales ou opposées, selon le terme constant. Le compilateur substitue seulement les variables privées. Les noms visibles restent distincts pour que chaque affectation du bord initial garde sa réponse exacte. Le prétraitement alterne substitution, retrait d’équations dotées d’un témoin privé exclusif et projection de paires de sélecteurs à quatre occurrences communes, avec au plus trois autres noms. Chaque tour productif élimine un nom privé actif au moins. [Règle](../../../laboratoire/01_PROBLEM/cycle-0012/regle.md) · [Preuve](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0012.md)

La chaîne de parité gardée aux ports copiés, qui faisait refuser CYC-0010, se projette au bloc distingué en deux conditions alternatives. La garde est vraie, ou les données ont une parité paire. À 32 données, 124 substitutions et 124 condensations restituent 31 équations XOR à partir des 745 clauses du bloc. La garantie vaut pour des arbres privés de copies à signes cohérents, dont les occurrences sont réparties entre les nœuds avec les signes compensés. [Mesures et coûts](../../../laboratoire/07_EXPERIMENTS/CYC-0012/experience.md)

Deux 3-CNF distinguent une égalité cachée d’une parité sans égalité à substituer. Scinder chaque implication d’une copie en deux ternaires dissimule l’égalité. Les réunir par absorption restaure les dix cas testés. Un circuit qui réalise XOR par OU, ET et une entrée niée conserve la même parité gardée sans aucune paire de variables distinctes égales ou opposées dans tous les modèles du bloc. La règle refuse sur ce second exemple pour tout n≥3. Son plus petit cas testé possède 74 clauses, dont 19 dans le bloc. [Premier contre-exemple et réparation](../../../laboratoire/07_EXPERIMENTS/CYC-0012/copies_cachees.md) · [Second contre-exemple et preuve](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0012.md)

## Liaisons

- résout : [[1 - Fiches de fond/39-detection-parite-masquee|Détecter une parité avant la fusion et comprendre un refus]] (retrouve les portes de parité en substituant les copies qui bloquaient)
- compare : [[1 - Fiches de fond/35-compression-non-constante-aux-fusions|Reconnaître et comprimer un support non constant pendant une fusion]] (rapproche, par le même bord conservé, la substitution des copies de la compression étudiée dans)
- prolonge : [[1 - Fiches de fond/15-controles-representation|Deux formules qui changent de taille quand on change de représentation]] (prolonge par deux présentations du même support les contrôles de)

## Liens Obsidian

- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/41-substituer-les-copies-avant-parite.md`](../../../fiches/41-substituer-les-copies-avant-parite.md)
