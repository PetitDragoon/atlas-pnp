---
aliases:
  - "Famille 110 · Déplacer des serveurs en ligne et vérifier la fermeture d’un cycle de parité"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-110/README.md"
---

# Famille 110 · Déplacer des serveurs en ligne et vérifier la fermeture d’un cycle de parité

Statut — Appui ciblé à une étape déjà établie de CYC-0033.  
Relevé — 2026-11-28  
Mots-clés — serveurs en ligne, rapport compétitif, flot de transitions, état initial, parité  
Concepts — borne, uniforme, decision, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 26)

## Questions et réponses

**Comment borner la distance parcourue par des serveurs qui découvrent les demandes une à une ?** Une politique aléatoire garantit en moyenne un coût au plus proportionnel au carré du logarithme du nombre de serveurs fois le coût optimal, à une constante additive près. Sur une métrique finie rationnelle, le second manuscrit réalise cet ordre de garantie avec un travail polynomial par requête.

**Comment un flot initialisé sur un état privé vérifie-t-il la fermeture d’un cycle XOR ?** On fixe le bit initial à zéro. Chaque un du mot de bord échange les deux états, chaque zéro les laisse en place. La masse revient au bit initial exactement quand le nombre de uns est pair.

**Quel faux positif apparaît si l’on exige seulement des marges initiales et finales identiques ?** La marge (1/2,1/2) est inchangée par tout échange. Sur les douze ports, ce contrôle accepte à tort les 2 048 mots impairs, alors qu’aucun chemin individuel ne se referme.

## En mots simples

Un serveur doit se déplacer avant de savoir où aura lieu la prochaine demande. Pour juger de ses déplacements, on les compare à ceux de serveurs qui connaissent toute la suite. On découpe l’espace à plusieurs échelles et on répartit les serveurs entre les branches d’un arbre. Quand les distances sont rationnelles et les points en nombre fini, on peut aussi calculer les probabilités à employer. Le coût des premières demandes peut alors être absorbé dans une constante très grande.

## Ce qui a débloqué

- **Familles** — décomposition, probabilités
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — M1 traite les déplacements dans une hiérarchie de partitions. Sur une métrique finie rationnelle, M2 remplace la politique d’existence par un flot rationnel à horizon fini, puis arrondit les probabilités (§§ 2 et 4).
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Partitionner l’espace puis répartir les serveurs dans un arbre. — ancrage : « Un facteur logarithmique vient des partitions de l’espace et l’autre de la répartition des serveurs sur un arbre. »
- **Hypothèse qui rend l’outil applicable** — La suite des requêtes est fixée indépendamment des choix aléatoires de la politique. — ancrage : « La même politique vaut pour toute suite finie $\sigma$ fixée indépendamment de ses tirages, quelle que soit sa longueur. »
- **Forme d’obstacle levé** — Contrôler le coût des déplacements malgré l’absence d’information sur les demandes futures. — ancrage : « Une politique aléatoire garantit en moyenne un coût au plus proportionnel au carré du logarithme du nombre de serveurs fois le coût optimal, à une constante additive près. »
- **Ce que l’outil ne donne pas** — Le passage à une politique calculable sur une métrique finie rationnelle peut repousser très loin la mise en service de la table.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que montrent les deux manuscrits

**M1 · Le coût des déplacements.** À chaque requête, il faut envoyer un des $k$ serveurs au point demandé, sans connaître les requêtes suivantes. Le coût est la distance totale parcourue. L’optimum hors ligne, noté $\mathrm{OPT}$, part des mêmes positions et connaît toute la suite. Il existe une constante absolue $C$ telle que, pour tout entier $k\ge 2$, tout espace métrique d’au moins $k+1$ points et tout départ étiqueté $s$, on peut choisir une politique aléatoire et une constante finie $B\ge 0$ vérifiant

$$\mathbb E[\mathrm{coût}(\sigma)]\le C\bigl(\log(k+1)\bigr)^2\,\mathrm{OPT}(\sigma)+B.$$

La même politique vaut pour toute suite finie $\sigma$ fixée indépendamment de ses tirages, quelle que soit sa longueur. L’espace peut être infini ou non borné. Des positions initiales distinctes permettent de prendre $B=0$. Dans le cas général, $B$ peut dépendre de l’espace, de $k$ et de $s$. Un facteur logarithmique vient des partitions de l’espace et l’autre de la répartition des serveurs sur un arbre. La borne inférieure de même ordre citée par les auteurs porte sur certaines métriques défavorables. La construction de M1 ne donne pas de garantie d’efficacité de calcul. [M1, p. 2, théorème 1.1, et p. 3–5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squared-logarithmic-randomized-k-server-on-arbitrary-metrics-September-24-2026/Squared-logarithmic-randomized-k-server-on-arbitrary-metrics-September-24-2026.pdf)

**M2 · Le coût du calcul.** Sur $n\ge3$ points à distances rationnelles, avec $2\le k<n$ et des répétitions permises dans $s$, un algorithme uniforme réalise le même ordre de compétitivité avec des bits aléatoires équitables. Si $L$ est la longueur totale du codage binaire de $(n,k,d,s)$, un même polynôme $p$ borne la préparation par $p(L)$ et le travail supplémentaire à la requête $t$ par $p(L+\lceil\log_2(t+1)\rceil)$ opérations sur les bits, pour chaque état accessible. M1 garantit, depuis un départ auxiliaire distinct, la faisabilité d’un système linéaire à horizon fini. M2 en calcule une solution rationnelle puis arrondit les probabilités pour les tirer avec des bits. Pendant la construction de la table, un serveur fixe peut traiter un très long préfixe. Si le constructeur prend $T_P$ transitions, la table entre en service à la requête $2^{T_P}-1$. Le coût initial entre dans le terme additif, dont seule la finitude est garantie. [M2, p. 1, théorème 1.1, p. 4–7, proposition 2.3, et p. 14–16, proposition 4.2 et conclusion](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-computation-of-the-squared-logarithmic-k-server-bound-September-24-2026/Uniform-computation-of-the-squared-logarithmic-k-server-bound-September-24-2026.pdf)

## Le départ fixé dans le cycle de parité

**Fait du laboratoire.** Dans CYC-0033, le mot de bord fixe les bits $x_1,\ldots,x_n$. Sur le cœur du fichier, les états privés vérifient $y_{i+1}=y_i\mathbin{\mathrm{XOR}}x_i$, avec retour à $y_1$ au dernier pas. Les couples privés ajoutés admettent tous la valeur zéro, quel que soit le mot. L’existence d’un prolongement équivaut donc à la fermeture du cœur. [Énoncé gelé](../../../laboratoire/01_PROBLEM/cycle-0033/spec.md) · [Rapport de CYC-0033](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0033.md)

**Inférence de transfert.** Les équations (5)–(7) de M2, p. 5, fixent toute la masse sur la configuration initiale et la transportent uniquement le long des transitions autorisées. Pour un mot de bord donné, remplaçons la configuration des serveurs par un bit privé. On peut fixer $y_1=0$ car inverser tous les $y_i$ conserve chaque équation XOR. La masse initiale des deux états est alors $(1,0)$. Un bit $x_i=0$ laisse les deux coordonnées en place et un bit $x_i=1$ les échange. La condition locale de fermeture exige le retour à $(1,0)$. Le chemin existe exactement quand le nombre d’échanges est pair. Le calcul lit chaque bit une fois dès que les transitions sont connues.

**Épreuve contraire.** Si l’on impose seulement l’égalité des distributions aux deux bouts, sans fixer le départ, $(1/2,1/2)$ revient à lui-même après tout échange. Pour le mot à douze ports commençant par un seul 1 suivi de onze 0, cette distribution se referme alors que les deux chemins individuels changent de bit. Sur le DIMACS original de 915 clauses, j’ai comparé le calcul ancré à la routine directe du laboratoire pour chacun des 4 096 mots. Les verdicts coïncident mot par mot, avec 2 048 OUI et 2 048 NON. Le test sans ancrage accepte à tort les 2 048 mots impairs. L’empreinte de la suite ordonnée des réponses ancrées concorde avec l’archive. [Fichier testé](../../../laboratoire/07_EXPERIMENTS/CYC-0033/cycle-12.cnf) · [Routine directe](../../../laboratoire/07_EXPERIMENTS/CYC-0033/decision.py) · [Résultats archivés](../../../laboratoire/07_EXPERIMENTS/CYC-0033/amortissement.json)

**Verdict.** Le flot initialisé de M2 explique comment certifier la fermeture du cycle XOR et pourquoi une simple égalité de marges peut accepter un mot impossible. Cet appui suppose la relation XOR et l’ordre du cycle connus. La découverte de cette structure dans les clauses, le gain de temps du prétraitement et la décision de SAT général demeurent hors de sa portée.

**Contrôles de lecture.** Révision des deux originaux du 24 septembre 2026, `3344da59991ed94f9ba711217b29c1d760badfa6`. Lecture ciblée du texte paginé, notamment M1 p. 2–5 et 67–69, M2 p. 1–8 et 14–16. Comparaison visuelle à 200 ppp de M1 p. 2 et M2 p. 1, 5 et 14. La contre-lecture a porté sur l’indépendance des requêtes, le terme additif, les deux conventions de logarithme et l’ancrage du flot. L’index fourni ne répertorie aucun des deux titres en Lean. Le rejeu local porte sur le cycle de parité. La démonstration complète de compétitivité n’a fait l’objet ni d’une reproduction locale ni d’un audit indépendant pour cette fiche.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages où chacun emploie ces travaux. [M1, p. 69–71](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Squared-logarithmic-randomized-k-server-on-arbitrary-metrics-September-24-2026/Squared-logarithmic-randomized-k-server-on-arbitrary-metrics-September-24-2026.pdf#page=69) · [M2, p. 16](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-computation-of-the-squared-logarithmic-k-server-bound-September-24-2026/Uniform-computation-of-the-squared-logarithmic-k-server-bound-September-24-2026.pdf#page=16)

Les 23 travaux et leurs passages d’emploi figurent dans la [liste complète](../../../laboratoire/02_LITERATURE/serveurs-en-ligne-travaux-anterieurs.md). Les étapes décisives sont reprises ici.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Bansal et al., *A polylogarithmic-competitive algorithm for the k-server problem* | 2015 | M1, réf. 1, p. 56 · Arrondit les effectifs de sous-arbres en contrôlant les déplacements. M1 adapte l’arrondi aux effectifs parentaux corrélés. | à verser |
| Karamata, *Sur une inégalité relative aux fonctions convexes* | 1932 | M1, réf. 17, p. 12 · Argument de majoration convexe pour la superadditivité des fonctions de rang. | à verser |
| Kelley, *General Topology* | 1955 | M1, réf. 19, p. 68 · Théorème de compacité du produit des simplexes de politiques sur toutes les histoires. | à verser |
| Lee, *Fusible HSTs and the randomized k-server conjecture* | 2018 | M1, réf. 24, p. 3, 39 · Protection des boules lourdes et entretien des réseaux séparés. Le théorème général retiré de ce travail ne sert pas à la preuve. | à verser |
| Dantzig et Eaves, *Fourier–Motzkin Elimination and Its Dual* | 1973 | M2, réf. 3, p. 6 · Élimine les variables d’un système linéaire rationnel et permet de reconstruire une solution. | à verser |
| Mömke, *A Competitive Ratio Approximation Scheme for the k-Server Problem in Fixed Finite Metrics* | 2013 | M2, réf. 8, p. 2 et 5 · Réduction aux suites bornées et description linéaire d’une stratégie à horizon fini. | à verser |
| OpenAI, *Squared-logarithmic randomized k-server on arbitrary metrics* | 2026 | M2, réf. 9, p. 4–5 · Le théorème de M1 au départ distinct donne la faisabilité du système linéaire avec terme additif nul. | [[3 - Veille OpenAI Math/openai-math-110\|Fiche du carnet]] |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-110/README.md`](../../../fiches/openai-math-110/README.md)
