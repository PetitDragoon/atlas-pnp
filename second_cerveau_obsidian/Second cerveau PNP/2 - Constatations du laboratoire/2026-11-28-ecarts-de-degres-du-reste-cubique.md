---
aliases:
  - "Quand les écarts de degrés entre les deux parités coûtent-ils peu dans la boule entière ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-ecarts-de-degres-du-reste-cubique.md"
---

# Quand les écarts de degrés entre les deux parités coûtent-ils peu dans la boule entière ?

Statut — Borne collective sur un secteur de monômes, prix minimal d’appariement et obstruction mesurée au repère 49. Le prix ou le solde du complément reste ouvert au seuil C-238.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, degrés de basculement, appariement, translation impaire, parités, dérivée triple, monômes, ombre, composantes XOR, C-238  
Concepts — borne, modele, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 11)

## Questions et réponses

**Comment mesurer l’écart entre deux groupes quand leurs tailles sont égales mais que leurs éléments n’ont pas tous le même nombre de voisins ?** On compte dans chaque groupe les positions qui atteignent chacun des huit seuils de degré. La somme des écarts absolus entre ces effectifs donne le prix minimal d’un appariement libre. Si on conserve les signes des mêmes écarts, leur somme donne le solde brut.

**Quand deux grands monômes bornent-ils la part des triples à retenir ?** Dans un bloc commun, les ensembles de variables omises par les deux monômes doivent être disjoints et de taille au plus d. Un triple admissible pour le poids de module un doit rencontrer chacun de ces ensembles. Le double comptage borne la proportion par 6d²/[n(n−1)] avant filtrage.

**Que reste-t-il à estimer au repère de 49 entrées ?** Réserver 1/392 au secteur certifié laisse un seuil de 0,000529395 pour le module du solde indiqué. Il reste à prendre ensemble le complément et la contribution positive des pivots répartis.

## En mots simples

On veut apparier deux listes en rapprochant les éléments qui ont autant de voisins. Pour chaque seuil, on compte les éléments qui ont au moins ce nombre de voisins de chaque côté. Les différences de ces comptes donnent le coût minimal si l’on est libre de choisir les partenaires. Dans une partie de la population, seules peuvent contribuer les sélections de trois positions qui rencontrent deux petits ensembles disjoints. Compter ces sélections borne la contribution de cette partie, tandis que le solde de tous les autres éléments reste à mesurer.

## Ce qui a débloqué

- **Familles** — combinatoire, optimisation
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Remplacer la comparaison des degrés un à un par huit écarts d’effectifs, puis compter les triples qui peuvent contribuer sur un secteur de monômes.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Calculer le prix minimal en additionnant les écarts absolus aux seuils de degré. — ancrage : « Le prix minimal du meilleur appariement libre est W=∑|p_t−q_t|, le solde brut C=∑(p_t−q_t). »
- **Hypothèse qui rend l’outil applicable** — Pour borner le secteur, disposer de deux monômes de grand degré omettant de petits ensembles disjoints. — ancrage : « Dans un bloc commun possédant deux monômes de degré ≥4 à ensembles de variables omises disjoints de taille ≤d, les pivots doivent toucher ces deux ensembles. »
- **Forme d’obstacle levé** — Écarter les triples contenus dans un monôme de degré au moins quatre lorsqu’on compte les poids de module un. — ancrage : « À triple fixé, un poids |ρ|=1 interdit tout monôme de degré au moins quatre contenant le triple. »
- **Ce que l’outil ne donne pas** — La borne collective ne porte que sur le secteur certifié. Les mesures du bloc étudié à 49 entrées laissent ouvert le solde du complément.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Huit écarts par classe.** Dans le cube des 256 octets, p_t et q_t sont les nombres de positions de degré au moins t, sur les côtés pair et impair. Le prix minimal du meilleur appariement libre est W=∑|p_t−q_t|, le solde brut C=∑(p_t−q_t). Les classes du masque contribuent |ρ|W/(8V) au prix et ρC/(8V) au solde, V comptant les fonctions de taille au plus M. Les sources réparties et à une fictive ont un terme positif j/(8V), celles à deux fictives ou davantage un degré nul. [Preuve](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0048.md) · [[2 - Constatations du laboratoire/2026-11-28-solde-signe-et-selecteurs-biaises|Point de départ]]

**Population contrôlée.** À triple fixé, un poids |ρ|=1 interdit tout monôme de degré au moins quatre contenant le triple. Dans un bloc commun possédant deux monômes de degré ≥4 à ensembles de variables omises disjoints de taille ≤d, les pivots doivent toucher ces deux ensembles. Double compter les triples sur les fonctions avant filtrage donne ≤6d²/[n(n−1)] de la boule entière. Ce même plafond vaut pour le prix masqué. Il donne 1/392 à 49 et 1/442 à 52 pour d=1 et o(n⁻¹ᐟ²) lorsque d=o(n^{3/4}). Une estimation par les ombres de Kruskal–Katona donne aussi ≤1−β³+o(1) pour l’ensemble des poids de module un à grande longueur, y compris les répartis. Le produit de clauses OU disjointes peut avoir une dérivée non constante de biais arbitrairement proche de un au rayon effectif. [Bilan et quantificateurs](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048.md) · [Forme de Lovász, preuve de Keevash](https://people.maths.ox.ac.uk/keevash/papers/kk-journal.pdf)

**Contrôle réel à 49.** Dans un bloc de 17 variables, la différence h=23 donne C=W=T=K=208 pour le prix libre W, le prix T de la meilleure translation impaire et la capacité K. Pour h=111 on obtient −8, 8, 40 et 72. Le panel compte 8 432λ de la boule, λ étant la multiplicité d’un type divisée par V. Son prix libre est 328λ et son solde 304λ, contre 664λ par capacité. La borne par prix sur toutes les fortes restantes de CYC-0043 gagne au moins 336λ. Le modèle abstrait en damier sature même le plafond par masse. Les étiquettes du damier relèvent d’une relaxation. [Relevé](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0048-ecarts.txt) · [Audit](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048-audit.md)

**Point de reprise.** À 49, un contrôle |P_D+Z_U|≤0,000529395 après les retraits suffit à la marge historique si on réserve 1/392 au secteur certifié. La capacité effective du complément U, les annulations entre ses classes et le solde positif des pivots répartis aux mêmes longueurs restent à chiffrer. [C-238](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-238)

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-28-solde-signe-et-selecteurs-biaises|De combien la compensation de deux orientations resserre-t-elle le passage 49→50 ?]] (prolonge l’appariement des degrés de)
- précise : [[2 - Constatations du laboratoire/2026-11-28-surcout-et-composantes-xor-des-pivots|Quelle part de la boule porte les pivots dans une même composante XOR ou dans plusieurs ?]] (borne une population des composantes étudiées dans)
- précise : [[2 - Constatations du laboratoire/2026-11-28-solde-du-complement-par-degre|Comment borner le solde des sources dont les contrôles sont absents ou masqués ?]] (précise le coût par marges établi dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-ecarts-de-degres-du-reste-cubique.md`](../../../fiches/2026-11-28-ecarts-de-degres-du-reste-cubique.md)
