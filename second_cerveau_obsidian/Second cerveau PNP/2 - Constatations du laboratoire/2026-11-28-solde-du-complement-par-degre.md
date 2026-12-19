---
aliases:
  - "Comment borner le solde des sources dont les contrôles sont absents ou masqués ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-solde-du-complement-par-degre.md"
---

# Comment borner le solde des sources dont les contrôles sont absents ou masqués ?

Statut — Stratification du complément, contre-épreuve de la greffe et bornes locales au rayon prescrit. C-238 ouverte sur le résidu signé.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, complément, contrôles masqués, produit greffé par XOR, degré brut de basculement, poids de face, dénominateur, places de parité  
Concepts — borne, modele, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 13)

## Questions et réponses

**Comment borner un écart entre deux sommes quand on connaît les nombres de sorties possibles mais qu’on ignore quels signes leur sont associés ?** Dans chaque classe, on compte combien de positions atteignent chaque seuil de degré. On calcule alors le plus grand écart possible en répartissant ces degrés entre les deux signes. Cela borne la contribution de certaines classes et laisse une somme signée sur les autres.

**Comment les degrés de sortie vers M+1 interviennent-ils dans le solde des sources à moins de p contrôles ?** Au triple fixé, j compte les mintermes qui augmentent la taille d’une porte. Par stabilité de chaque strate sous translation, son solde normalisé vaut j fois la somme des parités signées moyennes de ses faces, divisée par 8V_M.

**Que perd-on en ne conservant que l’histogramme des degrés d’une classe résiduelle ?** L’histogramme laisse libre la répartition des degrés entre 128 octets pairs et 128 impairs. Si Hₜ compte les octets de degré au moins t, la somme des min(Hₜ,256−Hₜ) pour t de 1 à 8 donne l’écart maximal compatible avec cette seule information.

## En mots simples

On sait combien de changements sont possibles à chaque position, mais on a perdu le signe attaché à chacun de ces nombres. Pour mesurer cette perte, on range les positions selon le nombre de changements possibles. À chaque seuil, on regarde combien de positions pourraient contribuer au déséquilibre entre les deux signes. Ce calcul donne le plus grand écart compatible avec les nombres connus. Il reste à mesurer la contribution réelle des classes pour lesquelles cet écart pourrait être grand.

## Ce qui a débloqué

- **Familles** — décomposition, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Remplacer la répartition inconnue des signes par son déséquilibre maximal à histogramme fixé, puis conserver le reste avec son signe.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Sommer sur les seuils de degré le plus petit des deux effectifs, au-dessus du seuil ou en dessous. — ancrage : « Si Hₜ compte les octets de degré au moins t, la somme des min(Hₜ,256−Hₜ) pour t de 1 à 8 donne l’écart maximal compatible avec cette seule information. »
- **Hypothèse qui rend l’outil applicable** — L’histogramme est donné mais l’attribution des degrés aux deux groupes de même effectif est libre. — ancrage : « L’histogramme laisse libre la répartition des degrés entre 128 octets pairs et 128 impairs. »
- **Forme d’obstacle levé** — Seules les classes dont l’incertitude pondérée est trop grande restent dans le solde à déterminer. — ancrage : « En prenant η=1/(48√k), k=⌊(n−2)/2⌋, les classes où |ρ_O|K_O≤8ηN_O, avec N_O l’effectif de R, contribuent ensemble en valeur absolue au plus η. »
- **Ce que l’outil ne donne pas** — Les seuils suffisants sont connus aux deux repères. La somme résiduelle qui doit les respecter n’y est pas évaluée.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Population et signes.** Dans les circuits binaires généraux à partage libre, S_M est la couche exacte et V_M le volume entier de fonctions distinctes. Pour n≥4, M≥n et 2≤p≤n−2, D=S_M privé de K_p comprend toutes les sources à moins de p contrôles directs. Au triple fixé I, j est le nombre des huit mintermes qui mènent à une fonction de coût M+1, et w la parité signée moyenne sur les faces. Chacune des neuf strates brutes D_j est stable par translation. Son solde observé en 111, divisé par V_M, est j∑_{D_j}w/(8V_M). À n=M=4, K₂ est vide et V₄=13 624. Les neuf numérateurs par minterme sont (0,−72,−32,72,504,480,216,0,144). Leur somme vaut 1 312. Pour les seules sources sans contrôle, le total est 1 296. [Recompte](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0034-reperes.md) · [[2 - Constatations du laboratoire/2026-11-28-solde-du-passage-au-rayon-prescrit|Identité d’origine]]

**Greffe sans contrôle.** Ajouter par XOR le produit de deux entrées fraîches rend les deux blocs de la source indépendants et conserve une variation après chaque fixation individuelle. Toute correction sur l’ancien triple coûte exactement deux portes de plus en présence de la greffe dès que l’ancien résidu est multivarié. Les deux partenaires certifiés coûtent M+1, les 128 corrections impaires restent exclues du coût M. Ainsi 3 420 incidences à (49,49) et 3 800 à (52,104) survivent à tout appariement. Pour chaque c≥1 et 0<β≤1/4 fixés, elles existent en densité individuelle au moins 6/125+o(1) sur les triples à toute longueur assez grande, M=⌊2^{βn}/(cn)⌋−n−1. Un témoin de forte incidence peut donc être dans D pour tout p admissible. [Preuve et paramètres](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0034-greffe.md) · [[2 - Constatations du laboratoire/2026-11-28-masse-des-sources-a-controles-multiples|Contre-épreuve précédente]]

**Population bornée au rayon exact.** U est l’ensemble des F=A(Y)⊕h(X)m_P à supports disjoints, avec A non constante, h non nulle et m_P produit de p littéraux. Toutes les autres composantes du masque A sont arbitraires. Fixer p−1 contrôles et substituer une chaîne alternée au pivot conservé encode p!/2 ordres sans augmenter la taille minimale M. Pour un ensemble P communiqué, les sections de la fonction permettent le décodage. Le coût de l’information sur P est au plus binom(n,p) antécédents par image. Ainsi |U|/V_M≤λr, λ=|S_M|/V_M et r=min(1,2 binom(n,p)/p!). Le solde conserve sa pondération. Pour u=|U|/V_M, μ=∑_U j/(8V_M), q₀=binom(n−p,3)/binom(n,3) et ε=2^{1−max(0,p−3)}, il appartient après normalisation à [max(−μ,(1−ε)μ−(2−ε)q₀u), μ]. À p=20, r vaut environ 0,0000232459 et 0,000103576 aux deux repères. Pour p=⌊n/5⌋, r=o(n⁻ᴬ) pour toute constante A>0. [Preuve](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0034.md) · [Confrontation](../../../laboratoire/01_PROBLEM/cycle-0034/confrontation.md)

**Somme inconnue et incertitude.** Pour R=D privé de U, chaque classe O dispose de 128 octets pairs et 128 impairs. Si H_t octets de R ont degré au moins t, le plus grand écart compatible avec le seul histogramme est K_O=∑_{t=1}⁸min(H_t,256−H_t). Il faut le pondérer par |ρ_O|/(8V_M). Les sommes déjà signées se conservent avant toute valeur absolue. En prenant η=1/(48√k), k=⌊(n−2)/2⌋, les classes où |ρ_O|K_O≤8ηN_O, avec N_O l’effectif de R, contribuent ensemble en valeur absolue au plus η. Le reste signé Z porte sur les autres classes. Pour p≥4, le solde de la couche entière, divisé par V_M, est dans [Z−η−r,Z+η+r+1/p!]. À p=20 il suffirait de prouver |Z|≤0,00432080436 au premier repère et |Z|≤0,00406309107 au second. Leurs valeurs réelles demeurent inconnues. Le contrôle à quatre entrées affecte 4 728 sources de solde nul à la première partie et les 5 896 autres portent tout le solde. [Expérience](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0034-degres.txt) · [Audit](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0034-audit.md) · [Bilan](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0034.md)

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-11-28-masse-des-sources-a-controles-multiples|Quelle masse ont les sources dont les contrôles forcent de nombreuses incidences ?]] (traite, en détectant les contrôles masqués par un bloc XOR, le complément de)
- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-28-solde-du-passage-au-rayon-prescrit|Quelles orientations du passage adjacent restent à contrôler au rayon prescrit ?]] (utilise, en stratifiant les huit mintermes, les 128 places de chaque parité de)
- résout : [[2 - Constatations du laboratoire/2026-11-28-orientations-49-50|Dans quel sens traverse-t-on la frontière de 49 à 50 portes ?]] (retrouve le solde des noyaux et en sépare les signes par degré dans)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-solde-du-complement-par-degre.md`](../../../fiches/2026-11-28-solde-du-complement-par-degre.md)
