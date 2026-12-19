---
aliases:
  - "Que reste-t-il du biais cubique après appariement des fonctions ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-biais-cubique-et-paires.md"
---

# Que reste-t-il du biais cubique après appariement des fonctions ?

Statut — Conjecture ouverte pour le calendrier. Identité d’appariement et minorant par couplages proposés pour la confrontation. Contrôle fini exhaustif reproduit.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, biais cubique, poids cubique, frontière signée, appariement, déséquilibre, fonctions distinctes  
Concepts — borne, modele, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 11)

## Questions et réponses

**Comment mesurer l’excès d’une valeur d’un coefficient sur l’autre quand on ne compte que les fonctions sous un budget donné ?** Ajouter le même terme cubique échange les deux valeurs du coefficient. Quand les deux fonctions restent dans le budget, leurs contributions s’annulent. L’écart vient donc entièrement des fonctions dont la partenaire dépasse le budget.

**Comment l’ajout du monôme x₁x₂x₃ réduit-il le biais cubique à un solde de frontière ?** L’addition par XOR est une involution qui inverse le coefficient cubique. Une paire entièrement dans la boule apporte un zéro et un un. Seules les fonctions dont le partenaire sort de la boule peuvent contribuer au déséquilibre.

**Pourquoi les plus de 2³⁴² paires garanties à n = 52 et m = 104 ne règlent-elles pas le seuil de biais ?** Cette borne est un effectif absolu. Il manque la proportion de ces paires parmi toutes les fonctions distinctes de la boule et le solde signé du complément.

## En mots simples

On classe les fonctions en deux groupes selon la valeur d’un coefficient. Chaque fonction a une partenaire dans l’autre groupe, mais celle-ci peut dépasser le budget autorisé. Quand toutes deux respectent le budget, elles comptent autant de chaque côté. Pour mesurer l’écart, il suffit donc de comparer les fonctions restées seules de chaque côté. Le nombre de paires déjà trouvées ne dit pas quelle fraction du total elles couvrent.

## Ce qui a débloqué

- **Familles** — transformation, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Remplacer le comptage des deux valeurs du coefficient dans toute la boule par celui des partenaires manquantes à sa frontière.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Apparier par l’ajout du monôme cubique, qui échange les deux valeurs du coefficient. — ancrage : « L’addition par XOR est une involution qui inverse le coefficient cubique. »
- **Hypothèse qui rend l’outil applicable** — Une paire ne s’annule dans le comptage que si ses deux fonctions appartiennent à la boule. — ancrage : « Une paire entièrement dans la boule apporte un zéro et un un. »
- **Forme d’obstacle levé** — Isoler la partie de la population qui détermine effectivement l’excès d’un signe. — ancrage : « Seules les fonctions dont le partenaire sort de la boule peuvent contribuer au déséquilibre. »
- **Ce que l’outil ne donne pas** — Le nombre de paires construites donne un effectif absolu. La conjecture exige un contrôle relatif à des longueurs arbitrairement grandes.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Question.** Dans la boule Eₘ(n) de fonctions distinctes calculables par au plus m portes binaires générales, F est uniforme et t(F) est le coefficient de x₁x₂x₃. Pour tout c≥1 et 0<β≤1/4 fixés, existe-t-il des n arbitrairement grands tels que |Pr[t=1]−1/2|≤1/(8√k), où k=⌊(n−2)/2⌋ et m=⌊2^(βn)/(cn)⌋−n−1≥n ? Par permutation des entrées, Pr[t=1]=E[J]/(n−2) pour le poids cubique complet J du cycle précédent. Une violation à toute longueur recevable assez grande d’un même couple réfuterait C-169. Un résultat positif satisferait sa condition de rang un. Les autres contributions à la collision restent à estimer aux mêmes longueurs. [Énoncé gelé](../../../laboratoire/01_PROBLEM/cycle-0022/spec.md) · [[1 - Fiches de fond/54-loi-du-poids-cubique-dans-la-boule|Loi du poids de CYC-0017]]

**Identité de frontière.** Soit T(F)=F⊕x₁x₂x₃. T est une involution sans point fixe sur l’ensemble des fonctions et t(T(F))=1−t(F). Notons P le nombre de paires non ordonnées entièrement dans Eₘ(n) et Uᵢ le nombre de fonctions de bit i de la boule dont le partenaire est à l’extérieur. Chaque paire complète donne un élément de chaque signe, donc Aᵢ=P+Uᵢ et A=A₀+A₁. Le critère gelé est exactement 16k(U₀−U₁)²≤A². À m≥3, toute fonction non appariée a une taille minimale au moins m−2, car deux ET et un XOR suffisent à ajouter le monôme. Le déséquilibre entre les deux signes sur ces fonctions reste à contrôler.

**Contrôle exhaustif hors calendrier.** À n=m=4, pour l’ordre des entrées x₁+2x₂+4x₃+8x₄, t se lit par la parité des huit bits bas, et T applique le masque 0x8080. L’énumérateur construit les fils de tous les DAG à quatre portes et déduplique les fonctions. On trouve P=3 022, U₀=5 338, U₁=2 242, soit 13 624 fonctions en tout. Le seuil autorise |U₀−U₁|≤3 406. La différence vaut 3 096 et la somme 7 580. Ce témoin réfute la réciproque du critère suffisant par la taille totale de la frontière à budget fini. Pour réexaminer cette majoration comme stratégie asymptotique, il faudrait une borne spécifique à la suite (n,m(n)) de la conjecture. [Programme à rejouer](../../../laboratoire/07_EXPERIMENTS/biais_cubique_frontiere.py) · [Effectifs par budget](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-frontiere.txt) · [Énumérateur du laboratoire](../../../laboratoire/07_EXPERIMENTS/classes_additives_profils.py)

**Paires garanties au budget du calendrier.** Reprenons la famille de couplages de CYC-0017 pour ℓ=n−2, n≥4 et m≥n. Une fois le couplage D fixé, la différence seconde h s’écrit q_D(z)+w·z+d, où q_D est la somme des produits des variables couplées. Chaque w et chaque constante d sont disponibles au coût établi, car la constante libre absorbe celle de la translation. La fonction est F=g(x₂,z)+x₁(a+x₂h). Remplacer w par w⊕e₁ en maintenant d, a, D et g fixes ajoute exactement x₁x₂x₃. Cela vaut aussi lorsque z₁ est le sommet libre d’un couplage impair. La famille construite est ainsi fermée par T. CYC-0017 a compté H=4Mℓ|Eₘ₋ₙ(n−1)| fonctions par mot complet, où Mℓ est le nombre de couplages maximums. Les mots dont le premier bit vaut zéro donnent 2^(ℓ−1)H paires complètes distinctes dans la boule entière. [Construction et preuve d’injectivité](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0017.md)

À n=52, m=104, chacune des 2⁴⁹ valeurs des autres bits fournit au moins 4·49!!·104·∑ᵣ₌₀²⁶ binom(1275,r) paires. Le produit total dépasse 2³⁴². Le calcul entier reprend la minoration des fonds à 51 entrées. La proportion de ces paires dans la population et le déséquilibre des fonctions restantes sont inconnus. Le seuil à cette longueur est 19/40≤Pr[t=1]≤21/40. [Calcul du minorant](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0022-frontiere.txt) · [Audit du décompte des fonds](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017-audit.md)

## Liaisons

- précise : [[1 - Fiches de fond/54-loi-du-poids-cubique-dans-la-boule|Quelle loi suit le poids cubique dans toute la boule de circuits ?]] (isole le premier biais et apparie les fonctions de la famille de couplages de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-biais-cubique-et-paires.md`](../../../fiches/2026-11-28-biais-cubique-et-paires.md)
