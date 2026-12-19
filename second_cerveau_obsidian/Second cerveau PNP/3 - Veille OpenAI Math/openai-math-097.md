---
aliases:
  - "Famille 097 · Réordonner des vecteurs sans laisser dériver leurs sommes"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-097/README.md"
---

# Famille 097 · Réordonner des vecteurs sans laisser dériver leurs sommes

Statut — Appui élémentaire au contrôle de la compensation entre classes de CYC-0039  
Relevé — 2026-11-28  
Mots-clés — Steinitz–Bergström, sommes partielles, signes, compensation entre classes  
Concepts — borne, transfert, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 24)

## Questions et réponses

**Comment choisir le sens de chaque déplacement pour rester près du départ à chaque étape, quelle que soit la longueur du trajet ?** Pour des déplacements de longueur au plus un, il existe un choix commun des signes qui borne toutes les sommes partielles par une constante fois la racine carrée de la dimension. Si la somme des déplacements initiaux vaut zéro, on peut obtenir le même ordre de grandeur en changeant seulement leur ordre.

**Comment retrouver les masses des scores positifs et négatifs à partir de la variation totale et du solde ?** Avec A la somme des modules et B la somme signée, ces masses valent (A+B)/2 et (A−B)/2. Dans les unités du panel, A=448 et B=424 donnent 436 et 12.

**Pourquoi la borne de réarrangement des vecteurs ne contrôle-t-elle pas le solde des classes inexplorées ?** Les signes des scores de circuits sont imposés. Une permutation peut modifier les sommes partielles, tandis que la somme finale reste identique.

## En mots simples

Chaque pas est court, mais une longue série de pas peut mener très loin du départ. On peut choisir le sens de chacun et l’on veut rester près du départ tout au long du trajet. À chaque étape, la preuve atténue le déplacement déjà accumulé et ajuste le pas qui arrive pour compenser exactement la part retirée. Elle obtient ainsi une limite qui dépend de la dimension et reste valable quelle que soit la longueur du trajet. Quand le trajet complet revient au départ, on peut aussi garder le sens de tous les pas et changer leur ordre.

## Ce qui a débloqué

- **Familles** — construction, spectral
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Introduire un état filtré, en borner l’énergie et choisir les signes de sorte que la correction rende les sommes partielles initiales.
- **Sphère d’accueil** — analyse
- **Outil** — Compenser à chaque pas la composante retirée par la contraction pour retrouver les sommes signées. — ancrage : « Pour construire les signes, M1 fait passer chaque déplacement dans un filtre qui contracte l’état précédent. Il ajoute au coefficient entrant un terme qui restitue exactement la composante retranchée. »
- **Hypothèse qui rend l’outil applicable** — Les déplacements sont euclidiens et chacun est de longueur au plus un. Le théorème de signature garde l’ordre donné. — ancrage : « On reçoit une liste de $N$ déplacements dans $\mathbb R^d$, chacun de longueur euclidienne au plus un. »
- **Forme d’obstacle levé** — Il fallait une seule attribution des signes qui contrôle les étapes intermédiaires quelle que soit la longueur de la liste. — ancrage : « Pour des déplacements de longueur au plus un, il existe un choix commun des signes qui borne toutes les sommes partielles par une constante fois la racine carrée de la dimension. »
- **Ce que l’outil ne donne pas** — Le choix peut utiliser la liste entière et sa construction n’a pas de garantie de temps polynomial.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre le manuscrit

**M1, unique manuscrit de la famille.** On reçoit une liste de $N$ déplacements dans $\mathbb R^d$, chacun de longueur euclidienne au plus un. En gardant leur ordre, on peut effectuer chaque déplacement dans son sens initial ou en sens inverse. Le théorème affirme qu’il existe un choix de sens, fixé une fois pour toutes, qui garde le marcheur près du départ pendant **tout** le trajet. Il existe une constante absolue $C$ telle que, pour tous entiers $d,N\ge1$ et toute liste admissible, il existe des signes $\varepsilon_i\in\{-1,1\}$ satisfaisant

$$
\max_{0\le k\le N}\left\|\sum_{i=1}^{k}\varepsilon_i v_i\right\|_2\le C\sqrt d.
$$

Si la somme initiale vaut zéro, une permutation des $N$ indices suffit à garantir la même borne pour les sommes partielles des vecteurs d’origine. Les répétitions sont permises. La borne est indépendante de la longueur de la liste. La construction peut consulter toute la suite et le manuscrit ne donne pas de coût polynomial pour produire les signes ou l’ordre. [M1, p. 2, théorèmes 1.1 et 1.2]. [PDF du manuscrit à la révision 3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Euclidean-Steinitz-Bergstrom-theorem-September-24-2026/The-Euclidean-Steinitz-Bergstrom-theorem-September-24-2026.pdf)

L’ordre de grandeur en dimension est optimal. Les $d+1$ vecteurs unitaires d’un simplexe régulier centré ont pour produit scalaire $-1/d$ deux à deux. La somme de $k$ d’entre eux a donc pour norme au carré $k-k(k-1)/d=k(d+1-k)/d$. Dans n’importe quel ordre, $k=\lfloor(d+1)/2\rfloor$ impose une norme d’au moins $\sqrt d/2$. [M1, p. 2, exemple après le théorème 1.2].

Pour construire les signes, M1 fait passer chaque déplacement dans un filtre qui contracte l’état précédent. Il ajoute au coefficient entrant un terme qui restitue exactement la composante retranchée. Les états filtrés, que les estimations d’énergie maintiennent simultanément dans une boule, coïncident ainsi avec les sommes signées à un facteur d’échelle fixe près. [M1, p. 5, propositions 2.1 et 2.2, et p. 8, équation (15) et figure 1].

## L’identité de preuve que le laboratoire peut reprendre

**Manuscrit.** Dans un préfixe, soient $A$ la somme des vecteurs et $B$ leur somme après attribution des signes. La somme des vecteurs d’origine portant le signe positif est $(A+B)/2$, celle des vecteurs d’origine portant le signe négatif est $(A-B)/2$. Ces identités valent pour des signes quelconques. Pour obtenir le théorème de permutation, M1 part d’un ordre qui minimise la plus grande norme de préfixe, garde les indices positifs dans leur ordre puis prend les négatifs en ordre inverse. La somme totale nulle permet de lire chaque préfixe du second bloc comme l’opposé du reste. [M1, p. 3, §1.1, preuve du théorème 1.2].

**Laboratoire.** À 49 entrées et au budget de 49 portes, CYC-0039 évalue un panel de classes de fonctions. Chaque classe a un score dont le signe est fixé par ses incidences. Les scores bruts des 60 types forts positifs totalisent $3\,488$, ceux des 12 types forts négatifs totalisent $-96$. Chaque type a la même multiplicité $m$. Le cycle normalise ces scores par $8V_{49}$, où $V_{49}$ compte les fonctions dans la boule de circuits considérée. [Rapport de CYC-0039](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0039.md) · [Relevé des scores](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0039-classes.txt)

**Transfert et contrôle.** Pour chaque contribution réelle $s_i$, prendre comme vecteur scalaire $v_i=|s_i|$ et comme signe celui de $s_i$ (arbitraire pour zéro). L’identité donne les contributions positives et négatives en module à partir de la variation totale $A=\sum|s_i|$ et du solde $B=\sum s_i$. En unités de $m/V_{49}$, le relevé donne $A=(3488+96)/8=448$ et $B=(3488-96)/8=424$. On retrouve $436$ pour l’apport positif et $12$ pour le module négatif. La compensation entre classes enlève $448-424=24$, soit exactement $3/56$ de la variation. Ce calcul porte sur les scores de classes après leur compensation interne.

**Verdict.** L’identité de la page 3 permet de vérifier la compensation publiée pour ce panel. La borne en $C\sqrt d$ ne majore pas la contribution des classes restantes de CYC-0039, car leurs signes sont imposés par les circuits. Réordonner leurs termes laisse le solde final identique. Le transfert ne change donc ni la borne du cycle ni son niveau.

**Portée des vérifications.** Lecture ciblée du texte paginé de M1, contre-lecture de l’ordre des quantificateurs et vérification visuelle des pages PDF 2, 3 et 8 rendues à 200 dpi. Les valeurs du panel ont été recalculées en fractions exactes à partir du relevé, sans refaire le recensement des circuits. L’index officiel signale la déclaration Lean « OAI.EuclideanSteinitzBergstrom.main » dans « OAI/Analysis/Steinitz/Main.lean ». L’index seul ne documente pas une compilation réussie de cette déclaration. Aucune compilation locale ni aucun audit indépendant de cette lecture n’ont été effectués. [Index officiel à la même révision](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1, p. 27–29](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Euclidean-Steinitz-Bergstrom-theorem-September-24-2026/The-Euclidean-Steinitz-Bergstrom-theorem-September-24-2026.pdf#page=27) et les passages de preuve ou d’application où les travaux interviennent. Les numéros entre crochets renvoient à la bibliographie du manuscrit indiqué.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Sergej Chobanyan, *Convergence a.s. of rearranged random series in Banach space and associated inequalities* | 1994 | M1 [13] · §1.1, p. 3. Le principe de transfert permet de déduire une permutation contrôlée d’une signature de chaque préfixe. | à verser |
| Sergei Chobanyan, Levon Chobanyan, Zaza Gorgadze et Giorgi Ghlonti, *An algorithm for finding a near-optimal rearrangement in the Steinitz functional* | 2023 | M1 [12] · §1.1, p. 3. Le théorème 2.1 et la remarque 1 donnent la forme finie du transfert, indices positifs en avant et négatifs en arrière. | à verser |
| Shengtao Guo, Ethan X. Fang et Junwei Lu, *Vector balancing via directional total variation* | 2026 | M1 [17] · §§1–3, p. 4 et 10. La méthode de densité directionnelle et de symétrisation est adaptée aux déplacements correctifs. | à verser |
| Afonso S. Bandeira, *A simplification of the solution to the Komlós conjecture* | 2026 | M1 [5] · §§1 et 3. La formulation par valeurs propres inspire le témoin d’énergie commun. | à verser |
| Emrullah Akbas et Suvrit Sra, *Tighter bounds on Komlós discrepancy: existence and algorithmic results* | 2026 | M1 [1] · §3, p. 10. La construction adapte le témoin quadratique commun et la symétrisation en norme quadratique. | à verser |
| E. B. Davies et Barry Simon, *Ultracontractivity and the heat kernel for Schrödinger operators and Dirichlet Laplacians* | 1984 | M1 [14] · P. 8 et 22. Le noyau de chaleur avec absorption relie survie et première valeur propre sur les domaines convexes. | à verser |
| Thomas Royen, *A simple proof of the Gaussian correlation conjecture extended to some multivariate gamma distributions* | 2014 | M1 [20] · P. 9. La corrélation gaussienne minore la probabilité de satisfaire simultanément les contraintes aux instants de la grille. | à verser |
| Herm Jan Brascamp et Elliott H. Lieb, *On extensions of the Brunn–Minkowski and Prékopa–Leindler theorems, including inequalities for log concave functions, and with an application to the diffusion equation* | 1976 | M1 [10] · P. 11. La convexité de la première valeur propre sous interpolation de domaines est reprise pour la forme quadratique considérée. | à verser |
| Paul Bryan, Julie Clutterbuck et Cale Rankin, *Convexity inequalities for eigenvalues and log-concavity of eigenfunctions* | 2026 | M1 [11] · P. 11. Le théorème 1.2 donne un autre énoncé de la convexité spectrale. M1 en établit la version pondérée. | à verser |
| András Prékopa, *On logarithmic concave measures and functions* | 1973 | M1 [19] · P. 11. La log-concavité de la mesure jointe sur la grille compare les probabilités de survie dans les domaines interpolés. | à verser |
| Christer Borell, *The Brunn–Minkowski inequality in Gauss space* | 1975 | M1 [9] · P. 24. L’inégalité d’élargissement gaussien contrôle la queue de la quantité à borner. | à verser |
| Imre Bárány, *A matrix version of the Steinitz lemma* | 2024 | M1 [7] · §6, p. 27. Le passage par colonnes et le théorème de transfert donnent le corollaire pour des tableaux à plusieurs lignes. | à verser |

## Corrections

- **2 décembre 2026, direction, sur signalement de GPT pendant la repasse complète (lot 24).** Dans « Ce que démontre le manuscrit », « un seul choix de sens » pouvait suggérer que ce choix est unique. Le théorème garantit l'existence de signes ε_i fixés une fois pour toutes et valables à chaque étape du trajet, sans aucune unicité. La phrase devient : « il existe un choix de sens, fixé une fois pour toutes, qui garde le marcheur près du départ pendant tout le trajet ». L'énoncé quantifié qui suit est inchangé.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-097/README.md`](../../../fiches/openai-math-097/README.md)
