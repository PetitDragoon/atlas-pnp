---
aliases:
  - "Quelle masse ont les sources dont les contrôles forcent de nombreuses incidences ?"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-masse-des-sources-a-controles-multiples.md"
---

# Quelle masse ont les sources dont les contrôles forcent de nombreuses incidences ?

Statut — Contre-exemple au plafond individuel. Borne factorielle sur les sources à contrôles multiples, au rayon exact. C-238 et la contribution des autres sources exceptionnelles restent ouvertes.  
Relevé — 2026-11-28  
Mots-clés — Gap-MCSP, entrées fictives, entrées canalisantes, taille minimale, incidences par source, masse exceptionnelle, solde signé, permutation, couches exactes  
Concepts — borne, modele, meta, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 12)

## Questions et réponses

**Comment borner le poids total des fonctions qui ont beaucoup de passages non appariés parce que plusieurs entrées peuvent imposer la même sortie ?** Le nombre de passages peut dépasser le plafond proposé pour une seule fonction. En codant les différents ordres de ses entrées de contrôle sans changer son coût, on borne la proportion de toutes les fonctions de ce type. La borne décroît comme l’inverse de la factorielle du nombre de contrôles.

**Comment des contrôles multiples empêchent-ils d’apparier certaines incidences de coût M vers M+1 ?** Pour une source F = xyK, où x,y sont des contrôles et w une entrée fictive, toute correction impaire sur ces trois entrées rend w essentielle et coûte plus de M. Les deux basculements en (1,1,0) et (1,1,1) coûtent exactement M+1.

**Quelle borne de masse limite la contribution des sources ayant p contrôles directs ?** Un codage des permutations des contrôles dans la couche exacte donne p! fois le nombre de ces sources au plus égal à V_M−V_(M−1). Leur contribution signée normalisée à triple fixé est alors au plus 1/p! en valeur absolue.

## En mots simples

Certains choix d’une entrée suffisent à fixer la sortie, quelles que soient les autres entrées. Quand plusieurs entrées ont ce pouvoir, une seule fonction peut laisser beaucoup de passages sans partenaire. On peut toutefois ranger ses entrées de contrôle dans différents ordres et retrouver cet ordre ainsi que la fonction à partir du résultat codé. Tous ces résultats tiennent dans la même couche de coût, ce qui limite le nombre de fonctions de ce type. Les fonctions qui dépassent le plafond pour une autre raison restent à prendre en compte.

## Ce qui a débloqué

- **Familles** — construction, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Coder dans la même couche de coût les permutations des premiers contrôles d’une fonction. — ancrage : « Chaque F accompagnée d’une permutation de ses p premiers contrôles se code dans la couche exacte M. »
- **Hypothèse qui rend l’outil applicable** — Des entrées distinctes possèdent chacune une valeur qui impose la même sortie. — ancrage : « Pour n≥4, M≥n et 2≤p≤n−2, K_p comprend toutes les fonctions distinctes de coût exact M ayant p indices distincts dont une valeur force une même sortie. »
- **Forme d’obstacle levé** — Passer du nombre de contrôles d’une source à une borne sur le nombre de sources de ce type dans la couche entière. — ancrage : « Il en résulte p! |K_p|≤V_M−V_{M−1}. »
- **Ce que l’outil ne donne pas** — La classe dénombrée ne couvre qu’un des mécanismes qui peuvent faire dépasser le plafond individuel.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

**La contre-épreuve.** En circuits binaires généraux non uniformes, à partage libre et constantes gratuites, soit F=H·∏_{i∈B}x_i, avec b contrôles, d entrées fictives disjointes et s(H)=M−b≥2. Pour deux contrôles x,y et un fictif w, écrire F=xyK. On a s(F)=M et s(K)=M−2. Toute correction de poids impair sur le triple rend w essentiel. En fixant w, puis x=y=1, on retrouve K ou son complément et on économise trois portes. Les 128 corrections impaires sont ainsi exclues de la couche de coût M. Les deux basculements des sommets (1,1,0) et (1,1,1) coûtent exactement M+1. Chaque face de la source a parité paire, ρ=1. Tout appariement laisse au moins b(b−1)d incidences pour F. [Contre-épreuve indépendante et calcul](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0031-plafond.md)

**Rayons prescrits.** Pour (c,β)=(1,1/4), b=20 et d=9 ou 10 donnent respectivement 3 420 incidences garanties aux coûts 49 et 50 à n=49, et 3 800 aux coûts 104 et 105 à n=52. Le fond a taille exactement 29 ou 84. Pour chaque c≥1, 0<β≤1/4 fixés et tout n assez grand, prendre b=d=⌊n/5⌋. Compter les descriptions sur environ 3n/10 entrées, retourner un bit de table à la fois et compléter par des XOR sur des entrées fraîches donne s(H)=M(n)−b. Le minorant b(b−1)d/q de m(F)/q tend vers 6/125, pour q=binom(n,3). Le plafond 1/(6√k) tend vers zéro. L’identité signée et ∑m(F)=qJ gardent leur validité. [[2 - Constatations du laboratoire/2026-11-28-solde-du-passage-au-rayon-prescrit|Identités de CYC-0027]] · [Expérience](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0031-experience.md)

**Masse des sources.** Pour n≥4, M≥n et 2≤p≤n−2, K_p comprend toutes les fonctions distinctes de coût exact M ayant p indices distincts dont une valeur force une même sortie. Les polarités, les indices et la sortie sont libres. Chaque F accompagnée d’une permutation de ses p premiers contrôles se code dans la couche exacte M. Le code alterne les valeurs forcées et termine sur la valeur forcée d’origine. Les p−1 premiers contrôles sont lisibles. Réinstaller leurs valeurs de sortie communes restaure F, dont le choix canonique fournit le dernier indice même s’il se confondait avec un contrôle du fond. Il en résulte p! |K_p|≤V_M−V_{M−1}. [Démonstration](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0031.md)

**Incidences et signes.** Pour tout système d’appariements maximal en chaque classe haute, K_p contribue au plus 8/p! à J/V_M, car chaque source porte au plus huit adresses par triple. Pour un triple fixé, sa contribution signée pondérée haute a valeur absolue au plus 1/p! avec le dénominateur 8V_M. Dès p≥4, son poids de face moyen est positif ou nul. La présence d’une valeur absorbante sur l’un des contrôles extérieurs au triple rend les huit valeurs constantes. La probabilité que tous ces contrôles laissent passer le fond est au plus 2^{3−p}. Avant appariement, l’invariance de K_p par translation donne la même borne signée pour le solde du passage au minterme imposé. [Confrontation](../../../laboratoire/01_PROBLEM/cycle-0031/confrontation.md) · [Audit](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0031-audit.md)

**Population encore ouverte.** Avec p=20, la contribution de toute la classe est au plus 8/20! à J/V_M aux deux repères. Plus généralement, si le minorant b(b−1)d dépasse le plafond, la source appartient à K_{p_*}, où p_* est le premier j≥2 avec 36kn²j²(j−1)²>q². Leur contribution totale est au plus 8/p_*!, avec p_* de l’ordre de n^{3/4}. Les autres sources de la couche M peuvent dépasser le plafond par un autre mécanisme. Pour le seuil de J/V_M, il reste à comparer leur surplus cumulé au déficit des sources sous le plafond. Pour C-238 on peut viser directement leur somme pondérée avec ses signes. [Bilan et dénominateurs](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0031.md)

**Tests finis.** Le programme vérifie les 128 octets impairs à cinq entrées sur la source xy(z₀⊕z₁). Sur deux familles à six et sept entrées, il déduplique les sources et retrouve les 80 puis 576 messages codés. Les 224 cas de dernier étage ambigu se décodent tous. Les comptages de descriptions et la preuve de remplissage établissent l’existence des grands fonds aux deux repères. [Programme](../../../laboratoire/07_EXPERIMENTS/masse_sources_canalisantes.py) · [Relevé](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0031-masse.txt)

**Portée des translations.** Dans ce modèle x₁ est gratuit, alors que ¬x₁ coûte une porte. La conservation des tailles vaut pour les fonctions dépendant d’au moins deux entrées, et les boules de rayon au moins un sont stables. Cela suffit aux couches exactes M et M+1 et à toute la population K_p. [Objection indépendante](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0031.md) · [Réponse du rédacteur](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0031-reponse.md)

## Liaisons

- réfute : [[2 - Constatations du laboratoire/2026-11-28-solde-du-passage-au-rayon-prescrit|Quelles orientations du passage adjacent restent à contrôler au rayon prescrit ?]] (conserve le double comptage et réfute le plafond par source proposé dans)
- compare : [[2 - Constatations du laboratoire/2026-11-28-masse-relative-et-somme-signee|Quelle part du biais cubique les petites tailles peuvent-elles expliquer ?]] (compare les volumes à taille égale par une injection après restriction, en prolongement de)
- précise : [[2 - Constatations du laboratoire/2026-11-28-orientations-49-50|Dans quel sens traverse-t-on la frontière de 49 à 50 portes ?]] (mesure les exceptions au rayon prescrit des deux repères de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-masse-des-sources-a-controles-multiples.md`](../../../fiches/2026-11-28-masse-des-sources-a-controles-multiples.md)
