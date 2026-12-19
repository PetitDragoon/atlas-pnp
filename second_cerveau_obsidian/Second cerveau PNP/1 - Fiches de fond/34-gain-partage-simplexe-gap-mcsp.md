---
aliases:
  - "Quel gain donnent plusieurs tables OUI aux paramètres de magnification ?"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/34-gain-partage-simplexe-gap-mcsp.md"
---

# Quel gain donnent plusieurs tables OUI aux paramètres de magnification ?

Statut — Résultat reproduit et audité au niveau 3, CYC-0007  
Relevé — 2026-11-27  
Mots-clés — Gap-MCSP, partage des portes, simplexe affine, indicatrice d’adresse, gain additif, magnification  
Concepts — modele, borne, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 6)

## Questions et réponses

**Comment plusieurs tables que le circuit doit accepter peuvent-elles relever le nombre minimal de portes nécessaires ?** Les tables acceptées sont réparties selon les valeurs de fils choisis. Les groupes qui contiennent une table imposée sont disjoints et occupent chacun un volume minimal dans l’ensemble autorisé. À volume total fixé, le nombre minimal de groupes relève la borne d’environ le logarithme de ce nombre.

**Comment les fibres disjointes d’un DAG améliorent-elles la borne obtenue avec une seule table OUI ?** Choisir un fil par porte non affine donne un code. Chaque fibre occupée par les ancres contient au moins 2^max(0,N−q−1) tables autorisées. Il y a au moins κ fibres, d’où un gain d’environ log₂ κ à M fixé.

**Le nombre de fibres occupées du séparateur est-il toujours minimal ?** Le second circuit étudié donne trois fibres occupées pour une partition admissible minimale de deux blocs. Le nombre de fibres dépend du choix des fils et du circuit.

## En mots simples

Un circuit doit accepter plusieurs tables données et dispose de peu de place pour en accepter d’autres. En regardant certains fils, on range les tables acceptées dans des groupes disjoints. Un circuit qui utilise peu de portes non affines laisse beaucoup de tables dans chaque groupe occupé. Plus les tables imposées occupent de groupes, plus cette contrainte oblige le circuit à employer de telles portes.

## Ce qui a débloqué

- **Familles** — combinatoire, algébrisation
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Regrouper les tables par les valeurs de fils choisis et comparer le volume des groupes occupés au nombre total de tables autorisées.
- **Sphère d’accueil** — algèbre
- **Outil** — Les valeurs d’un fil choisi à chaque porte non affine donnent le code de la table. — ancrage : « Les valeurs réelles des fils choisis donnent le code de chaque table. »
- **Hypothèse qui rend l’outil applicable** — Les fibres occupées sont disjointes et toutes comprises dans l’ensemble de taille M. — ancrage : « Les fibres occupées par Y sont disjointes et incluses dans les M tables de complexité intérieure au plus b. »
- **Forme d’obstacle levé** — Le volume total disponible doit contenir au moins un volume minimal par groupe occupé. — ancrage : « En désignant par L leur nombre et par κ le minimum de blocs admissibles, on obtient à la fois κ ≤ L ≤ 2ᵛ et L·2^max(0,N−q−1) ≤ M. »
- **Ce que l’outil ne donne pas** — La borne obtenue reste au plus égale au nombre de bits de la table moins un.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

Pour un DAG correct et un ensemble non vide Y d’ancres OUI, on choisit à chaque porte non affine un fil qui est constant sur Y si la porte en admet un. Les valeurs réelles des fils choisis donnent le code de chaque table. Chaque fibre acceptante non vide est l’ensemble des solutions d’au plus q+1 équations affines. Les fibres occupées par Y sont disjointes et incluses dans les M tables de complexité intérieure au plus b. En désignant par L leur nombre et par κ le minimum de blocs admissibles, on obtient à la fois κ ≤ L ≤ 2ᵛ et L·2^max(0,N−q−1) ≤ M. Ici q compte les portes non affines distinctes et v celles dont les deux entrées varient sur Y. Une porte de ce dernier type peut toujours être réutilisée pour toutes les ancres. [Énoncé complet](../../../laboratoire/01_PROBLEM/cycle-0007/spec.md) · [Preuve par les fibres](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0007.md) · [[1 - Fiches de fond/33-partitions-affines-tables-oui|Fiche d’ouverture]]

**Comparaison au même M.** Le niveau de la borne sur q passe de B(1) à B(κ), avec B(k)=max(0,N−1−⌊log₂(M/k)⌋). La différence est à moins d’une unité de log₂ κ. À n=2 avec a=b=0, le minorant passe de 1 à 2, l’optimum déjà confirmé séparément en CYC-0005. À n=3 avec a=0 et b=1, il passe de 2 à 3. Le circuit historique a six portes non affines et une seule dont les deux entrées varient sur les cinq OUI. [[1 - Fiches de fond/30-certificats-affines-gap-mcsp|Borne ponctuelle]] · [Rejeu des sept DAG](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0007-experience.md)

**Simplexe de tables faciles.** Fixons c ≥ 1 et 0 < β < 1 aux seuils a=⌊2^(βn)/(cn)⌋ et b=⌊2^(βn)⌋. Pour tout n assez grand, la table nulle et les N tables à un seul bit 1 forment un ensemble S d’ancres OUI affinement indépendantes. Une indicatrice d’adresse coûte au plus n−1 portes. Un bloc admissible contient au plus 1+⌊log₂ M⌋ sommets par indépendance affine. Inversement, une somme de r indicatrices coûte au plus rn−1 portes, car leurs supports sont disjoints. On peut donc grouper ⌊(b+1)/n⌋ indicatrices par bloc. Avec log₂ M=O(n2^(βn)), ces deux observations donnent log₂ κᵦ(S)=(1−β)n+O(log n) et le même gain additif sur B(1). La constante de β est fixée avant le passage à la limite. [Corollaire et arrondis](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0007.md)

**Limite.** B(κ) ≤ N−1 pour tout Y admissible. Le résultat améliore une borne sur les circuits généraux d’un nombre de portes d’ordre log₂ N pour S. La prémisse superlinéaire de magnification reste ouverte. [Bilan du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0007.md) · [Théorème 1.4 d’Oliveira, Pich et Santhanam](https://theoryofcomputing.org/articles/v017a011/v017a011.pdf)

**Deux variantes réfutées.** Sur la promesse exacte n=2, a=b=0, remplacer q par v dans le facteur de volume imposerait 8 ≤ 4 au circuit à deux produits. Dans un autre circuit du contradicteur, les trois sorties des produits sont constantes sur les quatre OUI alors que κ=2. Remplacer v par le nombre de portes dont la sortie varie imposerait 2 ≤ 1. Les huit codes du second circuit ont été vérifiés sur les seize tables. [Formules, données et rejeu](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0007-contradiction.md)

Le second circuit donne aussi L=3 alors que κ=2. L dépend du circuit et des fils choisis, tandis que κ dépend seulement de Y et du seuil b. À n=3, a=b=2, une seconde énumération par l’auditeur confirme κ=2 sur le simplexe de neuf sommets et fournit les deux blocs ainsi qu’un NON excluant un bloc unique. [Audit et témoins](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0007-audit.md) · [Réfutation de l’égalité universelle](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-065)

## Liaisons

- résout : [[1 - Fiches de fond/33-partitions-affines-tables-oui|Quelles portes ont leurs deux entrées variables sur les tables OUI ?]] (démontre le lemme de partage soumis dans)
- précise : [[1 - Fiches de fond/30-certificats-affines-gap-mcsp|Une borne presque linéaire pour les portes non affines de Gap-MCSP]] (quantifie aux mêmes paramètres le gain additif sur la borne de volume de)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/34-gain-partage-simplexe-gap-mcsp.md`](../../../fiches/34-gain-partage-simplexe-gap-mcsp.md)
