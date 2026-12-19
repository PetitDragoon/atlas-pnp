---
aliases:
  - "Retrouver trois ports par les binaires et projeter la relation du cycle attaché"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/61-binaires-et-tomographie-du-cycle-attache.md"
---

# Retrouver trois ports par les binaires et projeter la relation du cycle attaché

Statut — CYC-0036 clos au niveau 3 le 28 novembre 2026, projection exacte de la famille attachée et coût mesuré.  
Relevé — 2026-11-28  
Mots-clés — tomographie du support, noms présents dans les binaires, huit réglages, interface de trois ports, égalité gardée, autarcie, coût total, parité  
Concepts — decision, coupure, compression, verification, affine
Repasse — 2026-12-02, GPT (repasse complète, lot 7)

## Questions et réponses

**Comment isoler la partie interne d’une formule quand certaines variables visibles apparaissent dans les mêmes clauses à deux termes ?** On écarte les variables publiques du groupe repéré dans ces clauses, puis on relève toutes les occurrences qui touchent les variables internes restantes. Dans le fichier à deux attaches, elles rencontrent exactement trois variables publiques. Quand la première est fausse, les deux autres doivent être égales.

**Comment localiser le bloc attaché quand les binaires d’égalité englobent deux ports publics ?** Sur les 919 occurrences, on écarte les ports publics du groupe des noms apparaissant dans une binaire. Les occurrences incidentes aux privés restants isolent un bloc de 871 clauses qui touche exactement trois ports.

**Comment vérifier l’effet de la projection locale sur les mots du cycle entier ?** On impose aussi la parité paire du cycle. Sur douze ports, 1 536 des 4 096 mots se prolongent et 2 560 sont rejetés. Sur trois ports, les deux mots localement interdits avaient déjà une parité impaire.

## En mots simples

Une contrainte interne impose parfois une condition sur les valeurs visibles. Pour savoir lesquelles sont concernées, on part des variables présentes dans les clauses à deux termes et on met de côté les variables publiques. Les clauses des variables restantes indiquent les trois valeurs publiques à examiner. Quand la première est fausse, les deux autres doivent coïncider. Pour accepter un mot entier, il faut encore vérifier la parité imposée par le reste du cycle.

## Ce qui a débloqué

- **Familles** — décomposition, logique
- **Sphère de départ** — logique et preuve
- **Transformation** — Localiser les occurrences incidentes aux privés, puis remplacer le bloc attaché par les conditions qu’il impose à ses trois ports.
- **Sphère d’accueil** — logique et preuve
- **Outil** — Exclure les noms publics du premier groupe et reprendre les occurrences incidentes à ses privés. — ancrage : « Pour localiser le bloc, on écarte les noms publics de ce premier ensemble, puis on relève toutes les occurrences incidentes aux privés restants. »
- **Hypothèse qui rend l’outil applicable** — Le groupe initial contient deux ports publics que le repérage doit écarter dans le fichier à deux attaches. — ancrage : « Le repérage binaire brut englobe maintenant deux ports publics. »
- **Forme d’obstacle levé** — Il fallait identifier les variables visibles réellement touchées par les occurrences du bloc. — ancrage : « Les 871 occurrences ainsi isolées rencontrent exactement x₁,x₂,x₃. »
- **Ce que l’outil ne donne pas** — Le test local laisse à vérifier la condition du cycle entier.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Sur le fichier de 915 clauses de CYC-0033, les noms présents dans au moins une clause binaire sont exactement les 578 privés des 289 couples. Un unique appel du vérificateur historique sur les occurrences brutes certifie les 867 indices touchés, sans fournir les ports. Il subsiste les 48 clauses XOR. Cette autre référence complète la comparaison au comptage des signes par variable. [[1 - Fiches de fond/60-decision-du-bord-et-cout-du-retrait|Fiche 60]] · [Vérificateur historique](../../../laboratoire/07_EXPERIMENTS/CYC-0021/incidence.py) · [Nouvelle référence exécutable](../../../laboratoire/07_EXPERIMENTS/CYC-0036/interface.py)

Ajouter les égalités a₁=x₂ et a₂=x₃ donne 919 occurrences. Le repérage binaire brut englobe maintenant deux ports publics. Pour localiser le bloc, on écarte les noms publics de ce premier ensemble, puis on relève toutes les occurrences incidentes aux privés restants. Les 871 occurrences ainsi isolées rencontrent exactement x₁,x₂,x₃. Le premier est présent dans chaque ternaire locale. La projection du bloc sur ces ports est x₁ ∨ (x₂=x₃). Pour x₁=0, le cycle d’implications force les deux valeurs attachées à coïncider. Pour x₁=1, les couples des deux attaches peuvent recevoir des valeurs indépendantes. Seuls les triplets 001 et 010 sont interdits. Chacun des trois ports change la réponse sur au moins un réglage des deux autres. [DIMACS à deux attaches](../../../laboratoire/07_EXPERIMENTS/CYC-0036/cycle-12-deux-egalites.cnf) · [Projection et substitution](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0036.md)

Les huit décisions 2-SAT sur ce bloc et les deux projections par tranches donnent les mêmes deux clauses. Sur le mot complet, le solveur exige la parité paire en plus de la relation des trois ports. À trois ports, les deux mots interdits localement sont déjà de parité impaire. À douze ports, les 4 096 mots se répartissent en 1 536 OUI et 2 560 NON. Pour la famille de n ports et k couples privés, les deux préparations coûtent Θ(n+k) et appliquent ensuite le même résidu en Θ(n) par mot. Le gain possible sur les huit réglages tient donc à la préparation. [Mesures par phase](../../../laboratoire/07_EXPERIMENTS/CYC-0036/phases.json) · [Bilan et temps totaux](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0036.md) · [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Tomographie du support de CYC-0013]]

## Liaisons

- prolonge : [[1 - Fiches de fond/60-decision-du-bord-et-cout-du-retrait|Mesurer le gain d'un retrait sur la décision d'un mot du bord]] (ajoute une référence binaire à la comparaison de)
- s'appuie sur : [[1 - Fiches de fond/44-tomographie-parite-et-mot-manquant|Retrouver la garde d’une parité et le mot qui manque]] (réemploie la projection du support sur un bloc cette fois localisé depuis le fichier de)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Fiche d'origine, qui fait foi : [`fiches/61-binaires-et-tomographie-du-cycle-attache.md`](../../../fiches/61-binaires-et-tomographie-du-cycle-attache.md)
