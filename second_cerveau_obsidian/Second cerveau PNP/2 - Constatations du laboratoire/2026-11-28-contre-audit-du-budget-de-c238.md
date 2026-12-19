---
aliases:
  - "Quelle marge reste-t-il pour le solde signé de C-238 après CYC-0048 ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-contre-audit-du-budget-de-c238.md"
---

# Quelle marge reste-t-il pour le solde signé de C-238 après CYC-0048 ?

Statut — Contre-audit reçu. Conséquences numériques des formules gelées vérifiées en arithmétique entière et rationnelle. C-238 reste ouverte.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, C-238, budget signé, marge, rayon prescrit, dérivée constante, comptage par ombres, appariement, greffe de sélecteur  
Concepts — borne, modele, meta, transfert
Repasse — 2026-12-02, GPT (repasse pilote) ; complément 2026-12-02, GPT (Fournit, Manque)

## Questions et réponses

**Quelle marge reste-t-il pour une somme signée si l’on réserve d’avance le maximum d’une de ses contributions ?** À taille 49, la marge suffisante passe de 0,00308041622 pour la somme complète à 0,00052939581 pour la somme restante. Garder la contribution dans le calcul permet encore une compensation dont le signe est inconnu.

**Quels termes distingue le contre-audit à 49 ?** Le premier budget porte sur P_D+Z_H+Z_U. Le second réserve 1/392 pour H et porte sur P_D+Z_U.

**Que demande encore C-238 aux grandes longueurs ?** Pour chaque choix admis de c et de β, il faut maîtriser le solde à des longueurs arbitrairement grandes. Chaque estimation des contributions doit porter sur une même longueur.

## En mots simples

Plusieurs contributions peuvent se compenser dans une somme. Pour l’une d’elles, on connaît un plafond, mais on ignore sa valeur et son signe. Réserver tout son plafond laisse beaucoup moins de place aux autres contributions. Les garder ensemble donne une marge plus large, à condition de pouvoir estimer leur somme. Le contre-audit chiffre chacune des deux marges.

## Ce qui a débloqué

- **Familles** — décomposition, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Soustraire au demi-seuil le plafond du centre, puis réserver ou non le forfait du secteur séparé (§ Combien coûte la séparation de H à 49 ?). — ancrage : « La réserve représente 59,0404 % de z et 82,8141 % de z−u. »
- **Hypothèse qui rend l’outil applicable** — Employer le même rayon et le même dénominateur pour le centre et les termes du budget (§ Combien coûte la séparation de H à 49 ?). — ancrage : « Toutes les contributions sont divisées par le nombre V de fonctions distinctes de taille au plus M. »
- **Forme d’obstacle levé** — Chiffrer la marge perdue en isolant un secteur dont le signe reste inconnu (tableau des deux marges). — ancrage : « Les deux conditions portent sur des sommes différentes. La réserve représente 59,0404 % de z et 82,8141 % de z−u. »
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que confirme le contre-audit

L’avis reçu porte sur la preuve de SHA-256 `aa0ddf7bce34889232f1798c34f8e7a3d952c2d9277af94e642f53d47338f232`. Il rapporte un énumérateur indépendant pour les coûts quaternaires et la reproduction des six profils, du centre du cycle 43 et des effectifs au contrôle à quatre entrées. Il précise les pièces consultées après le verdict et les éléments repris de vérifications antérieures. Les effectifs de 2 990 greffes par XOR et de 2 766 substitutions du sélecteur sur cinq entrées proviennent de cet avis. La direction a rejoué le programme d’expérience du dépôt et obtenu une sortie identique à l’octet au relevé gelé. Ce rejeu porte sur l’expérience publiée du cycle. [Contre-audit communiqué](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048-contre-audit.md) · [Relevé du dépôt](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0048-ecarts.txt)

Le cas unaire délimite bien la greffe multivariée. Dans le modèle B₂ à sortie sur fil, NON w et NAND(y₁,y₂) coûtent chacun exactement une porte. Pour les noyaux du panel, la dérivée en w de J_b vaut h et dépend des pivots. J_b dépend donc de w et d’au moins une autre variable. L’égalité de coût certifiée à 49 garde son hypothèse. [Preuve, §3](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0048.md)

## Combien coûte la séparation de H à 49 ?

Le demi-seuil est z=0,00432080436. Au rayon M=49, c₄₉ est le centre connu, positif. Une majoration publiée de ce centre est u=0,000001661666+(3/5)(19/9212)+2116·5,71921·10⁻¹⁰+304·1,471·10⁻³⁰. Toutes les contributions sont divisées par le nombre V de fonctions distinctes de taille au plus M.

| Somme sur laquelle doit porter une future estimation en valeur absolue | Marge suffisante exacte à partir de ces plafonds | Valeur approchée |
|---|---:|---:|
| P_D+Z_H+Z_U | z−u | 0,003080416226055012 |
| P_D+Z_U, après réservation du maximum 1/392 pour H | z−u−1/392 | 0,000529395817891746 |

Les décimales du tableau sont arrondies au plus proche. Pour un test suffisant arrondi vers le bas, on peut retenir 0,00308041622 et 0,00052939581. Les deux conditions portent sur des sommes différentes. La réserve représente 59,0404 % de z et 82,8141 % de z−u. Le rapport des deux marges est 5,81874. Une borne directe sur la première somme conserve les compensations éventuelles avec Z_H. Son signe et sa valeur effective restent inconnus. Le prix Π(H) et la masse de H sont eux aussi inconnus.

À budgets égaux ailleurs, le panel déplace les bornes basse et haute de +968λ et −360λ. Avec les bornes d’arrondi extérieur du relevé, chaque déplacement est inférieur à 1,5·10⁻²⁷ en valeur absolue. La contraction de largeur est leur somme en valeur absolue, 1328λ < 1,954·10⁻²⁷. [Formules (2), (5) et (6)](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0048.md)

## À quelles longueurs le calcul publié enlève-t-il une fraction de la boule ?

Fixons c=1 et β=1/k pour k=4 ou 10. Posons A(n)=binom(n,3)+Σ_{j=0}³binom(n,j), q=min(n,⌊log₂(M+3)⌋), a=binom(b,3)/binom(n,3) et E=A(n)+2ᵇ−2^q. Le minorant V≥2^{2^q} donne ε≤min(1,2ᴱ). Pour E<0, le plafond absolu sur la fraction de la boule ayant une dérivée constante au triple fixé est 1−a(1−2ᴱ). Partant de r₀=|R|/V, le plafond vaut r₀−a(r₀−2ᴱ)₊. Le gain affiché ci-dessous est la réduction du plafond 1, exprimée en points de pourcentage de la boule entière. Il ne mesure pas la fraction réellement observée.

| β | Choix de b | Premier n au rayon M≥n | q | b | E | 100a(1−2ᴱ), arrondi |
|---|---|---:|---:|---:|---:|---:|
| 1/4 | q−1 | 107 | 20 | 19 | −121 539 | 0,488198 % |
| 1/4 | libre, 3≤b≤n | 103 | 19 | 17 | −34 157 | 0,384504 % |
| 1/10 | q−1 | 334 | 25 | 24 | −4 412 702 | 0,032888 % |
| 1/10 | libre, 3≤b≤n | 324 | 24 | 22 | −1 297 613 | 0,027420 % |

Pour reproduire les premières longueurs, parcourir les entiers n depuis 4. Le plus grand entier t tel que (nt)^k≤2ⁿ donne M=t−n−1. Écarter M<n et tester E<0. Avec b libre, l’existence d’un choix se décide dès b=3, car E croît en b. Au premier n admissible, le tableau retient le plus grand b tel que 2ᵇ≤2^q−A(n)−1. Aux deux premières longueurs ainsi obtenues, b=q−2. Pour b=q−1, la réduction tend vers β³, soit 1,5625 % ou 0,1 % selon β. Ces calculs concernent l’enveloppe explicite issue du minorant donné de V. [C-355](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-355)

## Obligation qui subsiste

Les pivots répartis ou accompagnés d’une fictive apportent P_D=Σ_D j/(8V)≥0. Cette contribution et |Z_U| admettent les plafonds par masse du §4. Il manque un contrôle de leur somme signée au seuil requis. À 49, le prix des faibles et les budgets des exclus assurent le passage du seuil sur Z au seuil sur le passage entier. Pour chaque c≥1 et 0<β≤1/4 fixés, C-238 exige des longueurs arbitrairement grandes. Avec le forfait faible η, une condition suffisante y est |c_centre+P_D+Z_U|+Π(H)+r_excl+1/p!≤η. Ici r_excl borne les exclusions masquées et tous les termes d’une inégalité concernent la même longueur. L’estimation directe du solde comprenant Z_H demeure également possible. [C-238 et quantificateurs](../../../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-238) · [[2 - Constatations du laboratoire/2026-11-28-ecarts-de-degres-du-reste-cubique|Fiche de CYC-0048]]

## Liaisons

- éprouve : [[2 - Constatations du laboratoire/2026-11-28-ecarts-de-degres-du-reste-cubique|Quand les écarts de degrés entre les deux parités coûtent-ils peu dans la boule entière ?]] (éprouve la borne de population et chiffre les marges de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-contre-audit-du-budget-de-c238.md`](../../../fiches/2026-11-28-contre-audit-du-budget-de-c238.md)
