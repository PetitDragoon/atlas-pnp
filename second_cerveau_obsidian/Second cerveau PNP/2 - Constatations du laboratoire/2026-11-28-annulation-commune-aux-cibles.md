---
aliases:
  - "Quelle annulation de signes contraires survit à la réintégration de toutes les cibles ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-annulation-commune-aux-cibles.md"
---

# Quelle annulation de signes contraires survit à la réintégration de toutes les cibles ?

Statut — Borne démontrée et auditée pour le recouvrement des flux. Le solde entier à l’échelle de C-238 reste ouvert.
Relevé — 2026-11-28
Mots-clés — Gap-MCSP, C-238, boule entière, flux entrant, masses signées, variation totale, annulation par cible, mintermes, DAG, arbres en lecture unique, surcoût, taille minimale
Concepts — borne, modele, transfert, meta
Repasse — 2026-12-02, GPT (repasse pilote) ; complément 2026-12-02, GPT (Fournit, Manque)

## Questions et réponses

**Quelle compensation entre contributions de signes contraires reste acquise quand on ajoute les cas encore inconnus ?** Sur chaque cible, on retient la plus petite des masses des deux signes. Ajouter des arrivées peut augmenter cette quantité, et les cibles nouvelles apportent elles aussi une quantité positive ou nulle.

**Comment mesurer le recouvrement des flux entrants sur une cible ?** On prend le minimum des deux masses de signes opposés. En sommant ces minima sur les cibles, on obtient C, qui réduit la variation normalisée de 2C/A.

**Que manque-t-il pour borner le solde de C-238 ?** Le calcul garantit un recouvrement sur les noyaux transportés. La densité des rencontres sur toutes les cibles et le solde du reste à l’échelle de 1/√n restent inconnus.

## En mots simples

Deux contributions opposées peuvent aboutir au même endroit. On compte ce qui se compense à cet endroit avant de passer au suivant. Une compensation ainsi trouvée reste acquise quand on ajoute des arrivées. Les soldes de plusieurs endroits peuvent encore se compenser entre eux. Leur somme sur toute la population reste inconnue.

## Ce qui a débloqué

- **Familles** — combinatoire, invariants
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Additionner les masses appariables sur chaque cible (preuve et calcul exact). — ancrage : « La somme C des minima des deux masses par cible est croissante quand on ajoute des arêtes et des cibles. »
- **Hypothèse qui rend l’outil applicable** — Grouper par cible tout en conservant le signe propre à chaque arête entrante (preuve). — ancrage : « Deux triples distincts peuvent donner deux signes sur une même cible. »
- **Forme d’obstacle levé** — Certifier une perte de variation qui subsiste sur la population entière (preuve). — ancrage : « Le regroupement diminue la variation de 2C/A. »
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

Pour chaque arête du triple I entrant dans G, le signe est celui de −q_I(G). Deux triples distincts peuvent donner deux signes sur une même cible. Poser A=8·binom(n,3)·V avec V le nombre de toutes les tables de taille minimale au plus M en circuits B₂ généraux. La somme C des minima des deux masses par cible est croissante quand on ajoute des arêtes et des cibles. Le regroupement diminue la variation de 2C/A. Les soldes de deux cibles peuvent ensuite se compenser. [[2 - Constatations du laboratoire/2026-11-28-intervalle-collectif-par-restrictions|Ancienne obligation de flux]] · [Preuve](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0052.md)

À n=M=49, les 4 triples internes à des noyaux sur 4 variables donnent, après filtres et retraits, 9216, 29952 et 5376 unités de masse appariée par choix de fond, aux coûts locaux 4, 5 et 6. Leurs nombres de fonds B_r et un codage des circuits minimaux bornent b₄₉=(9216B₄+29952B₅+5376B₆)/A entre 4,71483·10⁻⁴⁹ et 3,42388·10⁻⁶. Ainsi C/A≥b₄₉. Sur toute la population, les masses orientées mesurées font monter la borne P_D−L d’au moins 2,18354·10⁻⁴⁸ et descendre U d’au moins 1,29978·10⁻⁴⁸. Le prix restant est U−p−m pour les masses normalisées p,m de la famille. Le seul U demanderait un recouvrement de 0,4984193485… pour la valeur cible du solde. [Calcul exact](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0052-cibles.txt) · [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0052.md)

Le contrôle intégral sur quatre variables donne C=9216 et A=435968. Au calendrier, pour chaque c≥1, 0<β≤1/4 fixés, à tout n assez grand au rayon M=⌊2^(βn)/(cn)⌋−n−1, 1920 noyaux se transportent contre le partage dans le DAG grâce à une section de type b★. Écrire S pour le nombre de fonctions de taille exactement M−6 sur n−6 variables. La fraction garantie b_n=240(n−3)(n−4)S/V est positive. Son plafond O(n⁻⁴) vient d’une injection à six marques dans la boule entière. La statistique globale J=Σ(P_G−N_G)²/[A(P_G+N_G)], sur les cibles de masse non nulle, donne |X|²≤(D/A)J. L’audit retrouve J=5357/51090 au contrôle à quatre variables. La densité réelle des flux opposés à la même cible et le solde des autres cibles à l’échelle de 1/√n restent inconnus. [[2 - Constatations du laboratoire/2026-11-28-surcout-et-composantes-xor-des-pivots|Surcoût de b★]] · [Audit](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0052-audit.md)

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-intervalle-collectif-par-restrictions|Que peut-on borner sur le solde de toutes les sources restantes à 49 entrées ?]] (mesure la compensation laissée ouverte dans)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-28-surcout-et-composantes-xor-des-pivots|Quelle part de la boule porte les pivots dans une même composante XOR ou dans plusieurs ?]] (utilise le surcoût de)
- précise : [[2 - Constatations du laboratoire/2026-11-28-contre-audit-du-budget-de-c238|Quelle marge reste-t-il pour le solde signé de C-238 après CYC-0048 ?]] (précise le budget global de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-annulation-commune-aux-cibles.md`](../../../fiches/2026-11-28-annulation-commune-aux-cibles.md)
