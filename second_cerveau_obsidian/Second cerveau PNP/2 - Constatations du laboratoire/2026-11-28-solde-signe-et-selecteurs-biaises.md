---
aliases:
  - "De combien la compensation de deux orientations resserre-t-elle le passage 49→50 ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-solde-signe-et-selecteurs-biaises.md"
---

# De combien la compensation de deux orientations resserre-t-elle le passage 49→50 ?

Statut — Comptages au repère et annulation exacte par paires. Le solde des autres classes reste ouvert au seuil de C-238.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, circuits booléens généraux, 49 entrées, sélecteur biaisé, classe faible, capacité, compensation, solde signé, composante XOR  
Concepts — borne, modele, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 13)

## Questions et réponses

**Comment resserrer les bornes d’une somme lorsque certaines contributions pourraient être grandes mais que leurs signes peuvent se compenser ?** À quarante-neuf entrées, on calcule le solde effectif des types de sélecteurs étudiés. Pour certains types de capacité positive, les positions vont par paires de même degré et de signes opposés. Leur solde est donc nul, alors que le seul déplacement de ces types entre deux groupes ne réduirait pas l’incertitude totale.

**Quel gain signé donne le panel de sélecteurs au rayon n = M = 49 ?** Si ν est le nombre de classes par type divisé par le volume de la boule, 228 types forts ont une capacité totale de 6 678ν et un solde de +2 116ν. La borne gauche monte de 8 794ν et la droite baisse de 4 562ν.

**Une classe de capacité positive doit-elle déplacer le solde signé ?** Dans le type faible h = 1, les deux positions reliées par h ont mêmes tailles et degrés, mais des signes opposés. Quatre sources de degré un parmi 80 suffisent à donner K = 4 avec solde nul.

## En mots simples

On connaît la contribution maximale de plusieurs groupes sans savoir si elle est atteinte. Dans certains groupes, on peut associer chaque position à une autre qui a le même poids et le signe contraire. Leur contribution totale est alors nulle, même si les positions contribuent séparément. Dans les groupes où le solde est calculé, on peut resserrer les deux bornes de la somme. La compensation dans les grands groupes restants est encore inconnue.

## Ce qui a débloqué

- **Familles** — combinatoire, invariants
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Remplacer la capacité de types déterminés par leur contribution signée effective.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Apparier les deux positions que le sélecteur échange en préservant leur taille et leur degré. — ancrage : « Les deux positions b et b⊕h ont mêmes tailles et mêmes degrés après réduction du sélecteur à un fil. »
- **Hypothèse qui rend l’outil applicable** — Dans le type faible considéré, les positions associées ont des signes opposés et des degrés égaux. — ancrage : « Dans le type faible h = 1, les deux positions reliées par h ont mêmes tailles et degrés, mais des signes opposés. »
- **Forme d’obstacle levé** — Une capacité positive peut masquer une annulation exacte. — ancrage : « Quatre sources de degré un parmi 80 suffisent à donner K = 4 avec solde nul. »
- **Ce que l’outil ne donne pas** — Le calcul détermine l’effet des types traités. Le résidu contient encore des contributions des deux signes.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Résultat fini.** À n=M=49 et p=20, le volume V compte des fonctions distinctes en DAG à portes B₂ avec partage libre. Le centre certifié de CYC-0041 était c₀=424θ+3f/5 et l’erreur E la somme normalisée des capacités fortes restantes. Pour L classes par type et ν=L/V, un panel disjoint de 254 types donne 228 types forts de capacité cumulée 6 678ν et de solde +2 116ν. Sur tout Z la borne gauche remonte donc de 8 794ν et la droite descend de 4 562ν, avant tout gain du secteur à grand bloc. La valeur de ν est comprise entre 6,99601·10⁻¹⁷⁴ et 5,71921·10⁻¹⁰. La comparaison conserve le même budget sur les autres classes. [Bilan et deux extrémités](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0043.md) · [Calcul](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0043-selecteurs.txt)

**Contrôle du filtre.** Huit types faibles de capacité positive représentent ensemble 640ν de la boule. Pour h=1, quatre des 80 sources ont degré un. L’orbite a |ρ|=1/2, K=4, a=1/4 et un solde nul. Les deux positions b et b⊕h ont mêmes tailles et mêmes degrés après réduction du sélecteur à un fil. Elles ont des signes opposés. Déplacer les capacités de la somme forte à la somme faible coûte exactement autant à la réintégration sur le passage entier. Le calcul signé récupère 2ν à chaque extrémité sur ces huit types. Le filtre seul est remis en arbitrage jusqu’à une estimation collective plus fine après réintégration. [Preuve](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0043.md) · [Contre-exemple au gain du simple tri](../../../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md)

**Grand bloc.** À 49, deux familles de Λ classes dans un bloc commun de 18 variables ont C=0 et K≥12, certifiés par douze sources et douze voisins à M+1. Le premier sélecteur donne des classes fortes et le second des classes faibles de capacité positive. Leurs gains par capacités sont au moins 3|ρ|Λ/(2V) par borne sur le budget qui les contient. Au calendrier de C-238, pour tout couple c≥1, 0<β≤1/4 fixé et tous n assez grands, on peut choisir un bloc de ⌊n/4⌋+3 variables. Le choix d’un fond de taille exacte et d’un sélecteur sur chaque support donne au moins binom(n−3,⌊n/4⌋) classes dans chacun des deux régimes. L’échantillon retenu pèse o(n⁻¹ᐟ²). Le résidu comprend des termes positifs de pivots répartis ou à une fictive et les deux signes possibles dans un grand bloc commun. Le poids d’une source forte est jρ(−1)^|b|/(8V). La compensation sur les autres grands blocs reste à déterminer. [Audit](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0043-audit.md) · [[2 - Constatations du laboratoire/2026-11-28-surcout-et-composantes-xor-des-pivots|Sources et bornes antérieures]]

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-28-surcout-et-composantes-xor-des-pivots|Quelle part de la boule porte les pivots dans une même composante XOR ou dans plusieurs ?]] (prolonge le calcul du solde résiduel de)
- éprouve : [[2 - Constatations du laboratoire/2026-11-28-solde-du-complement-par-degre|Comment borner le solde des sources dont les contrôles sont absents ou masqués ?]] (éprouve le seuil de capacité sur le passage de)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-28-masse-et-compensation-des-classes-fortes|Quand les classes qui pèsent encore dans le solde cubique se compensent-elles ?]] (utilise les classes quaternaires et le dénominateur de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-solde-signe-et-selecteurs-biaises.md`](../../../fiches/2026-11-28-solde-signe-et-selecteurs-biaises.md)
