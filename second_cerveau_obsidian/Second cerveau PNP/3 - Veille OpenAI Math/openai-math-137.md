---
aliases:
  - "Famille 137 · Simuler un calcul à un ruban en espace de puissance deux cinquièmes"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-137/README.md"
---

# Famille 137 · Simuler un calcul à un ruban en espace de puissance deux cinquièmes

Statut — Appui limité à la lecture du résultat de CYC-0002 et à une obstruction de factorisation de CYC-0036.

Relevé — 2026-11-28

Mots-clés — machine de Turing, ruban inscriptible, mémoire de travail, historique des têtes, comptage sur arbre

Concepts — modele, borne, compression, transfert, decision
Repasse — 2026-12-02, GPT (repasse complète, lot 28)

## Questions et réponses

**Comment retrouver l’état final d’un calcul sur un seul ruban sans garder tout ce qui a été écrit ?** On propose un historique des passages entre blocs. Comme une visite ne modifie qu’un bloc, chacun peut rejouer ses visites pour vérifier l’historique. Le simulateur réutilise la même mémoire au fil des vérifications.

**Quelles hypothèses sur les rubans encadrent la simulation déterministe économe en espace ?** Le modèle fixe un ruban inscriptible, un nombre fixe de têtes en lecture seule et une vitesse d’au plus une case par pas. Le temps disponible pour recommencer des calculs est distinct de l’espace de travail.

**Comment interroger en décision le résultat d’un compteur exact sur arbre ?** La machine lit les bits du compte et accepte dès qu’un bit vaut un. La borne d’espace obtenue par simulation dépend de la largeur et de la taille encodée, sans fournir de gain de temps.

## En mots simples

Un calcul long peut modifier plus de cases qu’on ne souhaite en garder. On coupe le ruban en blocs et on note les passages de la tête d’un bloc à l’autre. Chaque bloc peut alors vérifier ce qui s’est produit chez lui. Refaire certaines vérifications permet de réutiliser la place occupée par les précédentes.

## Ce qui a débloqué

- **Familles** — décomposition, local-global
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Remplacer le stockage du ruban complet par un historique proposé et des vérifications locales rejouables.
- **Sphère d’accueil** — complexité et algorithmes
- **Outil** — Vérifier séparément les visites d’un bloc à partir de la suite proposée de franchissements. — ancrage : « Une fois proposée la suite des états, positions et temps, chaque bloc peut rejouer ses propres visites. »
- **Hypothèse qui rend l’outil applicable** — Une visite ne peut modifier qu’un bloc du ruban inscriptible. — ancrage : « Pendant une visite, la machine modifie un seul bloc. »
- **Forme d’obstacle levé** — Récupérer l’état et le statut d’arrêt sous un plafond de temps avec une mémoire de puissance deux cinquièmes, aux facteurs logarithmiques près. — ancrage : « Sous ces hypothèses, le simulateur retrouve l’état du contrôle fini et indique si la machine s’est arrêtée avant ou au plafond, en $\widetilde O(T^{2/5})$ bits de travail. »
- **Ce que l’outil ne donne pas** — La simulation borne l’espace de travail et laisse le temps d’exécution libre.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat du manuscrit

Une machine effectue au plus $T$ pas. Combien de bits de travail faut-il pour retrouver son état final si l’on peut reprendre le calcul autant de fois que nécessaire ? L’unique manuscrit de la famille fixe une machine déterministe ayant une tête sur un seul ruban inscriptible et un nombre fixe de têtes en lecture seule. Toutes partent d’origines fixes et avancent d’au plus une case par pas. Pour toute entrée publique $x$ et tout plafond binaire $T\geq 2$, une procédure fixe doit pouvoir lire chaque symbole initial à distance au plus $T$ de l’origine correspondante en espace polylogarithmique en $T+2$. Les symboles initiaux sont indépendants du plafond. Sous ces hypothèses, le simulateur retrouve l’état du contrôle fini et indique si la machine s’est arrêtée avant ou au plafond, en $\widetilde O(T^{2/5})$ bits de travail. L’entrée en lecture seule est exclue du coût. La notation masque une puissance fixe de $\log(T+2)$. Le temps de simulation est libre. Si l’accès est garanti à tout plafond et si la machine s’arrête au bout de $t$ pas, des essais à plafonds doublés donnent $\widetilde O((t+2)^{2/5})$ bits sans connaître $t$. [M1, p. 1–2, modèle et théorème 1, p. 13, preuve.] [Manuscrit M1, OpenAI, 25 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Simulating-One-Tape-Time-in-Two-Fifths-Power-Space-September-25-2026/article.pdf)

**Pourquoi deux cinquièmes ?** Un décalage des frontières de blocs de $b$ cases donne au plus $T/b$ franchissements. Pendant une visite, la machine modifie un seul bloc. Une fois proposée la suite des états, positions et temps, chaque bloc peut rejouer ses propres visites. Tous les tests acceptent ensemble exactement la suite correcte. Le lemme 5 évalue cette récurrence en réutilisant les mêmes registres. Une branche récursive conserve au plus une proposition de $k$ visites par époque de $b$ visites. Avec $k=\lceil T^{1/5}\rceil$ et $b=k^2$, la borne devient $\widetilde O(b+(1+T/b^2)k)$. Par exemple, pour $T=2^{20}$, $k=16$, $b=256$ et $Tk/b^2=256$. Le bloc et le terme dominant de pile ont ainsi le même ordre de grandeur. [M1, p. 6, lemme 5, p. 9–12, lemmes 6–9, p. 13, bilan.]

À nombre fixe de rubans inscriptibles, la proposition 11 donne $\widetilde O(\sqrt T)$ bits pour la même question. Convertir préalablement un décideur multiruban de temps $T\geq\max(n,2)$ sur une entrée de longueur $n$ en décideur à un ruban peut porter le majorant de temps à $O(T^2)$. Le théorème 1 donne alors seulement $\widetilde O(T^{4/5})$ dans le temps d’origine. La séparation obtenue ensuite par hiérarchie porte sur un autre langage, celui de l’arrêt en espace borné, complet pour l’espace déterministe linéaire. Sur une entrée de longueur $N$, ce langage échappe au temps $O(N^{5/2-\varepsilon})$ dans le modèle à une tête inscriptible, pour tout $0<\varepsilon<5/2$ fixé. [M1, p. 14, proposition 11, p. 15–16, corollaires 12–13.]

## Ce que les cycles ont établi

CYC-0002 calcule sur un arbre fourni le nombre exact de solutions, puis écrit les tables de tous les nœuds lorsque les parités sont compatibles. Avec $N$ bits d’entrée et $w$ la dimension maximale de l’intersection des deux espaces de formes linéaires de part et d’autre d’une coupure, la preuve mathématique borne le temps par $C4^w(N+1)^e$ sur un nombre fixe de rubans inscriptibles. À l’arrêt, les $n+1$ premiers bits du ruban de sortie codent le compte des solutions sur $n$ variables, poids faible en premier. La certification Lean de toute la machine et de son temps reste ouverte. [Bilan de CYC-0002](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0002.md) · [Modèle et format exacts](../../../laboratoire/06_LEAN/CYC-0002/LECTURE_CIBLE.md)

## Transfert et contre-épreuve

**Lire une réponse de décision.** Sur une entrée valide de CYC-0002, adapter la machine pour conserver la longueur unaire $n$ et, après sa phase de calcul, lire les $n+1$ bits du compte. Elle termine dans l’état OUI dès qu’un de ces bits vaut un, et dans l’état NON sinon. Le surcoût est polynomial en $N$. La proposition 11, avec le plafond correspondant ou par doublement depuis $\max(2,N)$, donne pour ce décideur $\widetilde O(2^w\,\mathrm{poly}(N))$ bits de travail. Sur le témoin du cycle, l’énumération des seize quadruplets $(h,u,v,s)$, avec les clauses $(h\lor u),(h\lor v)$ et $t=1$ pour $t=1\oplus u\oplus v$, retrouve six solutions. Les deux premiers bits du compte sont donc 0 puis 1 et le décideur accepte. Cette déduction donne une borne d’espace pour une question précise. Elle laisse entières l’obligation d’écrire les tables de CYC-0002 et celle de décider SAT en temps polynomial. [Témoin et obligation de sortie](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0002.md)

**Pourquoi les deux attaches ne s’évaluent pas séparément.** Dans CYC-0036, fixer la garde à faux impose l’égalité des deux attaches. Les paires autorisées sont $00,11$. Les deux projections individuelles sont chacune $\{0,1\}$ et leur produit contient aussi $01,10$. Aucun produit de deux tests unaires sur ces attaches ne reconnaît donc la tranche. C’est exactement l’obstruction que M1 donne pour une transition qui lit deux blocs simultanément. Elle explique pourquoi il faut conserver l’information commune aux attaches. Elle ne borne pas le coût d’un autre algorithme qui les traite ensemble. [M1, p. 13, §4.] [CYC-0036, relation des trois ports](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0036.md)

**Verdict.** M1 fournit une borne d’espace pour interroger le résultat multiruban de CYC-0002 et explique un obstacle précis pour CYC-0036. Aucun gain de temps sur les algorithmes locaux ni aucune séparation de P et NP n’en découle.

**Contrôles effectués.** Comparaison du texte paginé et de passages du PDF rendus à 200 ppp aux pages 2, 6 et 12 à 16, vérification des exposants, des modèles et du sens de la non-inclusion. Recalcul des paramètres à $T=2^{20}$, des seize affectations et du produit des projections. L’index de la révision figée classe M1 comme article. Cette lecture individuelle ne comporte ni exécution du simulateur, ni compilation Lean, ni audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages où les auteurs emploient ces travaux. [M1, p. 16–17](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Simulating-One-Tape-Time-in-Two-Fifths-Power-Space-September-25-2026/article.pdf#page=16).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| James Cook et Ian Mertz, *Tree evaluation is in space O(log n·log log n)* | 2024 | M1, p. 2–3. Le partage de registres pour évaluer un arbre est adapté à la récurrence par époques. | à verser |
| Oded Goldreich, *On the Cook–Mertz tree evaluation procedure* | 2024 | M1, p. 2–3. L’interpolation univariée permet de présenter le calcul avec une mémoire globale réutilisable. | à verser |
| Richard E. Ladner et Nancy A. Lynch, *Relativization of questions about log space computability* | 1976 | M1, p. 15. La hiérarchie d’espace permet de tirer du simulateur une exclusion en temps pour un langage d’arrêt en espace borné. | à verser |
| R. Ryan Williams, *Simulating time with square-root space* | 2025 | M1, p. 1 et 14–15. Le manuscrit reprend le passage d’une simulation à une conséquence de hiérarchie. Sa simulation à un ruban reçoit une preuve propre. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-137/README.md`](../../../fiches/openai-math-137/README.md)
