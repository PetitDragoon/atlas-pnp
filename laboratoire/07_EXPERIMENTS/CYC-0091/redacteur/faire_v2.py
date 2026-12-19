"""CYC-0091, rédacteur : applique à la copie CYC-0091-v2.md les corrections de la réponse à la critique.
Chaque ancre doit apparaître exactement une fois ; sinon le programme s'arrête sans écrire."""
import sys
from pathlib import Path
F = Path(__file__).resolve().parents[3] / "05_PROOFS/DRAFTS/CYC-0091-v2.md"
t = F.read_text()
R = []
def rep(old, new):
    R.append((old, new))

rep("<!-- CYC-0091 · rédacteur (phase 6) · 2026-12-08 · modèle claude-opus-5-5 · contexte neuf · lus : ",
    "<!-- CYC-0091 · rédacteur (phase 6), version 2 après critique · 2026-12-08 · modèle claude-opus-5-5 · v2, lus en plus : 05_PROOFS/CRITICISM/CYC-0091-critique.md, 06_LEAN/CYC-0091/formalisation.md, extraction BGIP p. 13, 14, 16, 17, CYC-0087.md § 2 (définition de K), programmes du contradicteur (noms seulement ; ses valeurs sont recalculées par mes propres programmes) · v1, lus : ")

rep("# CYC-0091 · Démonstration du cycle (rédacteur, phase 6)\n",
"""# CYC-0091 · Démonstration du cycle (rédacteur, phase 6), version 2

**Changements par rapport à la v1** (`CYC-0091.md`, déposée, inchangée), en réponse à la [critique](../CRITICISM/CYC-0091-critique.md) et aux remarques de la [formalisation](../../06_LEAN/CYC-0091/formalisation.md) ; réponse point par point : [CYC-0091-reponse](../CRITICISM/CYC-0091-reponse.md). Aucun résultat démontré ne change de valeur.
1. **O1** : « Questions et réponses », le minorant 5 porte l'hypothèse k ≥ 2 ; G_{1,1} a le degré 4 (§ 3, nouvelle phrase).
2. **O6** : nouveau lemme 0.3 bis (réciproque du lemme de design, par dualité). La proposition 8.1 (⇒) s'en sert ; f(m) = 0 pour m ≤ 2, g(N) = 0 si l'ensemble est vide.
3. **O5** : remarque 4.3, une phrase ajoutée. Le support de K, {z} ∪ colonne, n'induit que l'arête z(m, r) ; l'atteinte des valeurs de K est donc démontrée, et N4 pour K aussi.
4. **Critique § 2.9** : φ_i (théorème 4.4) est défini comme polynôme sur toutes les colorations de son support.
5. **Formaliseur, remarque 2** : § 5.3, seule la famille 𝒵 couvre toutes les arêtes ; les diagonales couvrent les arêtes entre niveaux.
6. **O4 et formaliseur, remarque 3** : proposition 5.3 énoncée avec « il existe μ » ; preuve par le cycle explicite H₀ (n arêtes de base incohérentes, n impair).
7. **Formaliseur, remarque 1** : lemme 6.3 (L2) énoncé avec l'inégalité stricte, prouvé sans la parité de b.
8. **O3** : § 6.3, description de la preuve de BGIP refaite après relecture des p. 13 à 17 (théorème 6 et lemmes 7 à 9, puis lemmes 12 à 14) ; l'`[Inférence]` de la v1 est levée ; énoncé général ajouté.
9. **Critique § 2.1 et § 2.13** : portée du théorème 6.2 (toute quadrangulation) ; § 6.4, caractérisation démontrée de d_NS(Ts₂(G*)) et valeurs calculées par deux programmes (`redacteur/ts_ns.c`, neuf, et celui du contradicteur) ; 20 pour G*_{4,3} (un programme). § 9, point 4, mis à jour.
10. **O2** : proposition 7.2 réparée (le noyau peut permuter les couleurs : on passe par le groupe Γ des permutations de variables, résoluble ; support d'un indice jusqu'à s² ; cas des petits m). § 7.4 : clique de taille ⌊(N − |C|)/s²⌋.
11. Statuts des témoins sur 𝔽₃ et du rejeu de B1 mis à jour avec la contre-épreuve du contradicteur (§ 3, § 8.4). Coût de la v2 ajouté.
""")

rep("On sait maintenant : ≥ 5 sur tout corps de caractéristique ≠ 2 ;",
    "On sait maintenant : ≥ 5 pour k ≥ 2 sur tout corps de caractéristique ≠ 2 (G_{1,1} a le degré 4 sur ℚ et sur 𝔽₃) ;")
rep("C'est une condition nécessaire de la conjecture C, satisfaite. Ce n'est pas un minorant pour la coloration.",
    "C'est une condition nécessaire de la conjecture C, satisfaite. Ce n'est pas un minorant pour la coloration. En NS, le degré de Tseitin sur le dual vaut de 10 à 16 sur quinze petits couples (deux programmes) et 20 pour G*_{4,3} (un programme) : la borne 2·d_Ts est loin d'être fine.")
rep("On démontre qu'un tel système ne peut coïncider avec P(G_{k,r}) que pour un nombre fini de couples (k, r).",
    "On démontre qu'un tel système ne peut coïncider avec P(G_{k,r}) que pour un nombre fini de couples (k, r) avec k ≥ 2.")

rep("Donc L(I_d) = 0, alors que L(1) = λ(∅) = 1. ∎\n",
"""Donc L(I_d) = 0, alors que L(1) = λ(∅) = 1. ∎

**Lemme 0.3 bis (réciproque, v2).** Si 1 ∉ I_d, il existe un λ comme au lemme 0.3. [démontré]

*Preuve.* I_d est un sous-espace de F[x]_{≤d} qui ne contient pas 1 : il existe une forme linéaire L, nulle sur I_d, avec L(1) = 1. On pose λ(α) = L(x_α) pour α propre, |α| ≤ d. Alors λ(∅) = 1. Pour |α| ≤ d − 1 et v hors de dom(α), x_α(X_v − 1) ∈ I_d donne Σ_a L(x_α x_{v,a}) = L(x_α). Si α + (v : a) est propre, x_α x_{v,a} = x_{α+(v:a)}. Sinon, x_α x_{v,a} est un multiple d'un axiome (A), de degré ≤ d, et L le tue : c'est la convention λ = 0 du lemme 0.3. ∎

Les deux lemmes disent ensemble : d_NS^F(G) > d si et seulement si G a un design de degré d sur F.
""")

rep("Ce théorème remplace le « ≥ 5 sur ℚ, niveau 2 » du cycle 87.",
    "Ce théorème remplace le « ≥ 5 sur ℚ, niveau 2 » du cycle 87.\n\n**Contre-épreuve et limite (v2).** Le contradicteur a refait B1 avec un programme indépendant (`contradicteur/designs.py`) : mêmes orbites, mêmes rangs, ppcm 12, et designs sur 𝔽₃ pour un groupe d'ordre 20. [démontré + calcul fini, deux programmes] L'hypothèse k ≥ 2 est nécessaire : d_NS(G_{1,1}) = 4 sur ℚ (fiche du cycle 87, et contradicteur) et sur 𝔽₃ (contradicteur, un programme).")

old43 = "**Remarque 4.3.** La forme K du cycle 87 sur le cycle Γ qui passe par z a la même structure (F4) : un pas impair et t = r + 1 pas de poids 2, sur r + 2 sommets. Le même argument donne ses valeurs : les multiples impairs de 3 de valeur absolue ≤ 2r + 3. [démontré, sur la structure de K admise au niveau 3] Cela démontre pour tout r la remarque 3.2 de A, calculée pour r ≤ 9."
rep(old43, "**Remarque 4.3.** La forme K du cycle 87 (définition « marche de classe et K », avant son lemme 2.3) vit sur U_K = {z} ∪ colonne m, soit r + 2 sommets. C'est la somme des pas d'une marche fermée qui part de z, parcourt la colonne et revient en z : un pas compte ρ, celui de l'arête z(m, r) ; les r + 1 autres comptent −2ρ. **G[U_K] n'a qu'une arête, z(m, r)** : une colonne n'a pas d'arête interne (cycle 87, preuve qui précède cette définition), et z n'est relié qu'au niveau r. Les colorations propres de G[U_K] sont donc celles avec c(m, r) ≠ c(z). En coloriant le long de la marche, toute suite de pas (le pas de l'arête ±1, les autres dans {−1, 0, 1}) qui vérifie la congruence de fermeture se réalise. L'argument du lemme 4.2 donne alors les valeurs exactes de K : les multiples impairs de 3 de valeur absolue ≤ 2r + 3, toutes atteintes. [démontré, sur la définition de K admise au niveau 3] Cela démontre pour tout r la remarque 3.2 de A, calculée pour r ≤ 9. (v2 : la phrase sur G[U_K] manquait ; objection O5. Pour la branche r du théorème A′, seule l'inclusion des valeurs sert.)")

rep("On pose φ_i = [w(D_i) ≡ 2 mod 4], fonction des colorations du support de D_i, et on écrit",
    "On pose φ_i = [w(D_i) ≡ 2 mod 4] sur les colorations propres du support de D_i, et φ_i = 0 sur ses autres colorations (v2). C'est un polynôme de degré ≤ |supp D_i|, somme d'indicatrices x_β. On écrit")

rep("G* est 4-régulier, à N = n(r + 1) sommets et n(2r + 2) arêtes. Deux familles d'arêtes disjointes le couvrent :",
    "G* est 4-régulier, à N = n(r + 1) sommets et n(2r + 2) arêtes. On y utilise deux familles, chacune formée de membres deux à deux disjoints en arêtes. La famille 𝒵 couvre toutes les arêtes ; les diagonales ne couvrent que les arêtes entre niveaux (v2, remarque du formaliseur) :")

rep("**Proposition 5.3.** Soient λ ∈ F^{faces} et μ ∈ F^{arêtes}. Le polynôme Σ_Q λ_Q f_Q + Σ_e μ_e E1(e) est une constante si et seulement si λ est un 2-cycle (∂₂λ = 0, avec les orientations du § 5.1). En caractéristique ≠ 2, cela force λ = 0, et la constante vaut −Σ μ_e = 0. En caractéristique 2, λ = 1 donne la réfutation de la proposition 5.2.",
    "**Proposition 5.3.** Soit λ ∈ F^{faces}. Il existe μ ∈ F^{arêtes} tel que Σ_Q λ_Q f_Q + Σ_e μ_e E1(e) soit une constante si et seulement si λ est un 2-cycle (∂₂λ = 0, avec les orientations du § 5.1). μ est alors déterminé : μ_e = −λ_Q sur une arête cohérente de la face Q, et μ_e = 0 sur une arête incohérente. En caractéristique ≠ 2, cela force λ = 0, donc μ = 0, et la constante est 0. En caractéristique 2, λ = 1 donne la réfutation de la proposition 5.2. (v2 : quantificateur sur μ corrigé, objection O4.)")

rep("- Si car F ≠ 2 : G* est connexe, et il existe un cycle de G* qui traverse un nombre impair d'arêtes incohérentes. Sinon, on pourrait retourner des faces pour tout rendre cohérent, contre le théorème 5.1. Le long de ce cycle, λ₀ = −λ₀, donc λ₀ = 0, puis λ = 0 par connexité. Alors μ_e = −λ_Q = 0 sur les arêtes cohérentes, et 0 sur les autres. ∎",
    "- Si car F ≠ 2 : le cycle H₀ = (F_{0,0}, F_{0,1}, …, F_{0,n−1}) de G* traverse les n arêtes de base, toutes incohérentes (théorème 5.1), et n est impair. Le long de H₀, λ change de signe n fois : λ_{F_{0,0}} = −λ_{F_{0,0}}, donc λ_{F_{0,0}} = 0. Comme λ_{Q′} = ±λ_Q le long de chaque arête de G*, et que G* est connexe, λ = 0. Alors μ = 0. ∎ (v2 : cycle explicite, d'après la remarque 3 du formaliseur.)\n\nContrôle indépendant (contradicteur, `contradicteur/surface.py q1d`) : l'espace des couples (λ, μ) qui donnent une constante a la dimension 1, 0, 0 sur 𝔽₂, 𝔽₃, 𝔽₅ pour (1,1), (2,1), (2,2), (3,3), (4,3).")

rep("- (L2) Si b ≤ min(k, r), alors min(|S|, N − |S|) ≤ N/4. C'est l'énoncé (b) avec **β = 1**.",
    "- (L2) Si b ≤ min(k, r), alors min(|S|, N − |S|) < N/4, inégalité stricte. C'est l'énoncé (b) avec **β = 1**, sous la forme stricte qu'exige la transitivité du § 6.3.")
rep("- b est pair : G* est 4-régulier, et Σ_{v∈S} deg v ≡ b (mod 2).\n",
    "- (Remarque) b est pair, car G* est 4-régulier. La preuve n'en a pas besoin (v2, remarque 1 du formaliseur).\n")
rep("- Pour (L2) : b ≤ min(k, r) ≤ r + 1, b pair, donc b/2 ≤ ⌊k/2⌋. L'autre côté a au plus ⌊k/2⌋(r + 1) ≤ (k/2)(r + 1) < (2k + 1)(r + 1)/4 = N/4 sommets. ∎",
    "- Pour (L2) : b ≤ min(k, r) ≤ r + 1, donc 2·|autre côté| ≤ b(r + 1) ≤ k(r + 1), et 4·|autre côté| ≤ 2k(r + 1) < (2k + 1)(r + 1) = N. ∎")
rep("(L1) et (L2) sont vrais. La plus petite coupe",
    "(L1) et (L2) sont vrais. Le contradicteur a refait le contrôle sur 22 couples (N ≤ 30), avec un dual reconstruit à partir des faces (`contradicteur/coupes.c`) : (L1) et (L2) stricte sont vrais, mêmes b*. La plus petite coupe")

rep("**Structure de la preuve de BGIP** (forme ±1, y_e = (−1)^{t_e}). Les monômes sont des parties d'arêtes. À degré d, on définit une relation sur les monômes signés : (−1)^{b₁} m₁ ≡ (−1)^{b₂} m₂ s'il existe S ⊆ V avec E_{m₁m₂} = E(S) (différence symétrique des supports), |S| < N/2 et c(S) ≡ b₂ − b₁. On construit un opérateur de réduction R de degré d qui envoie chaque monôme sur un représentant de sa classe, et l'on montre que R tue les multiples d'axiomes tout en gardant R(1) ≠ 0.",
    "**Structure de la preuve de BGIP** (forme ±1, y_e = (−1)^{t_e} ; relue p. 13 à 17 pour la v2). Le théorème 6 (p. 13) dit : si une relation d-laurentienne ≡ sur les termes signés de degré ≤ d contient les axiomes (chacun est un binôme t − t′ avec t ≡ t′), et si 1 n'est équivalent à aucune autre unité (ici 1 ≢ −1), il n'y a pas de réfutation PC de degré d. Les lemmes 7 à 9 (p. 13-14) le démontrent par réécriture des combinaisons de binômes, sans propriété du graphe. Le théorème 10 en est un corollaire. On pose (−1)^{b₁} m₁ ≡_d (−1)^{b₂} m₂ s'il existe S ⊆ V avec E_{m₁m₂} = E(S) (différence symétrique des supports), |S| < N/2 et |S| ≡ b₂ − b₁ (p. 16, charge 1 en chaque sommet ; ici c(S) ≡ b₂ − b₁). Le lemme 12 montre que c'est une équivalence ; le lemme 13, qu'elle est d-laurentienne, sans autre propriété du graphe ; le lemme 14, qu'elle contient les axiomes ; la fin de la preuve, que 1 ≢ −1. (v2 : la v1 parlait à tort d'un « opérateur de réduction R » ; objection O3.)")
rep("Cela rend la relation transitive : deux parties de taille ≤ N/4 ont une différence symétrique de taille ≤ N/2, et le petit côté est bien défini.",
    "Cela rend la relation transitive : deux parties de taille < N/4 ont une différence symétrique de taille < N/2.")
rep("1. Le lemme 6.3 (L2) remplace l'expansion : si 2d ≤ min(k, r), toute partie S avec |E(S)| ≤ 2d a un petit côté de taille ≤ N/4.",
    "1. Le lemme 6.3 (L2) remplace l'expansion : si 2d ≤ min(k, r), toute partie S avec |E(S)| ≤ 2d a un côté de moins de N/4 sommets. Si de plus |S| < N/2, ce côté est S lui-même, car l'autre a plus de 3N/4 sommets. Les deux témoins S₁, S₂ de la transitivité ont donc moins de N/4 sommets chacun, et |S₁ Δ S₂| < N/2.")
rep("**Où cela pourrait casser.** Nulle part dans les étapes relues : BGIP n'emploie la caractéristique que pour l'inversibilité de 2 (passage à ±1). La caractéristique 3 n'intervient pas. Je n'ai pas relu les sections de BGIP antérieures à la p. 12, sauf la définition p. 5. `[Inférence]` : ces sections ne contiennent pas d'autre usage de l'expansion, car le théorème 10 et ses lemmes forment la preuve du minorant de Tseitin.",
    "**Où cela pourrait casser.** Nulle part dans les étapes relues. Le théorème 10 vaut, selon la source, sans restriction de caractéristique ; il n'a de contenu qu'en caractéristique ≠ 2, où 1 ≠ −1 et où le passage à ±1 est un changement de variables de degré 1. La caractéristique 3 n'intervient pas. Pour la v2, j'ai relu le théorème 6 et les lemmes 7 à 9 (p. 13-14), puis les lemmes 12 à 14 et la fin du théorème 10 (p. 16-17) : seuls le lemme 12 et la fin du théorème 10 emploient une propriété du graphe. L'`[Inférence]` de la v1 est levée.\n\n**Énoncé général (v2, même preuve).** Soit H un graphe connexe à N ≥ 3 sommets. Si toute coupe de taille ≤ 2d a un côté de moins de N/4 sommets, alors Tseitin₂(H) à charge de total impair n'a pas de réfutation PC de degré d en caractéristique ≠ 2. [démontré] L'expansion n'en est qu'une condition suffisante.")

rep("Sur 𝔽₂, la parité est linéaire et se réfute en degré 1 ; la substitution redonne une réfutation de degré bas, cohérente avec Q1-c.",
    "Sur 𝔽₂, la parité est linéaire et se réfute en degré 1 ; la substitution redonne une réfutation de degré bas, cohérente avec Q1-c.\n\n**Portée (v2, d'après le contradicteur).** La preuve n'emploie que trois couleurs, la caractéristique ≠ 2, et une famille de 4-cycles du graphe qui couvre chaque arête exactement deux fois. Elle vaut donc pour toute quadrangulation d'une surface fermée : d(P(G)) ≤ 2·d(Ts₂(G*, c)), en NS et en PC. Si Σ c est pair, Ts₂ a une solution et la borne est vide. [démontré]")

rep("- Le contrôle de calcul proposé par le dossier d'ingrédient (degré de Ts₂(G*_{4,3}) sur 𝔽₅) n'a pas été fait. Avec c = 0, le témoin d_col(G_{4,3}) = 7 impose seulement d_Ts ≥ 4, ce qui est déjà vrai. [ouvert]",
"""- **Degré NS de Tseitin sur le dual (v2).** En caractéristique ≠ 2, d_NS(Ts₂(G*, c)) = 4 + W, où W est le plus petit seuil t tel qu'une suite de bascules S → S Δ {Q}, chacune avec min(|E(S)|, |E(S Δ {Q})|) ≤ t, mène de ∅ à l'ensemble de toutes les faces. Ce seuil ne dépend ni du corps ni de c (de total impair). [démontré]
  - *Preuve.* En forme ±1 multilinéaire, la réduction modulo y_e² = 1 ne fait pas monter le degré. Une réfutation de degré d existe si et seulement si 1 est dans l'espace engendré par les m·(y_{∂Q} − ε_Q), deg m ≤ d − 4, réduits. Chaque générateur a deux termes, e_A − s·e_{A Δ ∂Q}. L'espace contient e_∅ si et seulement si la composante de ∅ dans le graphe signé (arête entre A et A Δ ∂Q dès que l'un des deux a un degré ≤ d − 4) n'est pas équilibrée. Si elle l'est, le signe sur la composante (0 ailleurs) donne une forme qui tue tous les générateurs et vaut 1 en ∅. Sinon, un cycle déséquilibré donne 2e_∅, et 2 est inversible. Les monômes atteints sont les coupes E(S), avec le signe (−1)^{c(S)} ; E(S) = E(S′) si et seulement si S′ ∈ {S, V ∖ S} (G* connexe). Le déséquilibre équivaut donc à un chemin de ∅ à V, dont la charge totale est impaire. ∎
  - *Valeurs* (`redacteur/ts_ns.c`, `redacteur/sorties/ts_ns.txt`, 15 couples avec N ≤ 25, ≈ 1,3 s) : 10 pour (1, r), r ≤ 7 ; 12 pour (2,1) ; 14 pour (2,2), (2,3), (2,4), (3,1), (4,1), (5,1) ; 16 pour (3,2). Les onze couples communs coïncident avec le programme indépendant du contradicteur (`contradicteur/tseitin.py`). [calculé, deux programmes]
  - Le contradicteur trouve aussi 18 pour (3,3) et (4,2), et **20 pour (4,3)**. [calculé, un seul programme] Mon programme s'arrête à N ≤ 25.
  - Le pont 6.2 ne donne donc que d_col(G_{4,3}) ≤ 40. En NS il est loin d'être fin : à r = 1, d_Ts croît avec k (12, 14, 14, 14) alors que d_col reste 5. Le degré PC de Tseitin n'est pas calculé. [ouvert]
  - Le minorant du théorème 6.4 ne dépasse 4 que pour min(k, r) ≥ 8, soit N ≥ 153 : aucun témoin calculé ne l'éprouve au-delà de 4.""")

rep("K′ (ou W) atteint ±3p dès que 2k + 1 ≥ 3p, et K dès que 2r + 3 ≥ 3p.",
    "K′ (ou W) atteint ±3p dès que 2k + 1 ≥ 3p, et K dès que 2r + 3 ≥ 3p. (v2 : l'atteinte pour K est justifiée à la remarque 4.3 ; objection O5.)")

rep("**Proposition 7.2.** Soit F une famille uniforme (au sens de la définition 1.4) dont les indices sont des uplets de parties de taille ≤ s. Si, pour un univers M avec |M ∖ C| = m ≥ max(5, s + 2), l'instance F_M coïncide avec P(G_{k,r}) comme ensemble de polynômes, après renommage des variables, alors G_{k,r} a au plus un nombre de sommets borné par une fonction de |C| et s. Seul un nombre fini de G_{k,r} sont donc des instances de familles uniformes de ce type.",
    "**Proposition 7.2.** Soit F une famille uniforme (au sens de la définition 1.4) dont les indices sont des uplets d'au plus s parties de taille ≤ s ; le support d'un indice a donc au plus s² éléments. Si, pour un univers M, l'instance F_M coïncide avec P(G_{k,r}), k ≥ 2, comme ensemble de polynômes après renommage des variables, alors le nombre de sommets de G_{k,r} est borné par une fonction de |C| et s. Seul un nombre fini de G_{k,r} (k ≥ 2) sont donc des instances d'une famille uniforme donnée. [démontré]")

old72 = """*Preuve.*
- Sym(M ∖ C) ≅ S_m agit sur les variables et préserve F_M (lemme 1.7).
- Les axiomes (S) sont reconnaissables (les seuls de degré 1, avec un terme constant) : S_m permute les blocs {x_{v,a}}, donc les sommets. Les axiomes (A) sont les produits de deux variables de blocs distincts : S_m préserve les arêtes. On obtient un morphisme S_m → Aut(G_{k,r}).
- Aut(G_{k,r}) est résoluble (lemme 7.1) et S_m ne l'est pas (m ≥ 5). Le noyau est un sous-groupe distingué non trivial : il contient A_m.
- A_m fixe donc chaque variable, donc chaque indice. Si un indice contient un élément a ∈ M ∖ C, on choisit b, c ∈ M ∖ C hors de l'indice (m ≥ s + 2) : le 3-cycle (a b c) déplace l'indice. Contradiction.
- Tous les indices sont donc formés de constantes : il y en a un nombre borné par une fonction de |C| et s. ∎"""
rep(old72, """*Preuve.* Soit m = |M ∖ C|.
- *Si m < max(5, s² + 1).* Le nombre d'indices, donc de variables, est borné par une fonction de |C| et s. Comme P(G) a 3|V(G)| variables, |V(G)| l'est aussi.
- *Sinon.* Soit Γ le groupe des permutations des variables qui préservent P(G) comme ensemble. Sym(M ∖ C) ≅ S_m agit sur les variables et préserve F_M (lemme 1.7) : d'où un morphisme S_m → Γ.
- *Γ est résoluble.* Les axiomes (S) sont reconnaissables (les seuls de degré 1, avec un terme constant) : Γ permute les blocs {x_{v,1}, x_{v,2}, x_{v,3}}, donc les sommets. Les axiomes (A) sont les produits de deux variables de blocs distincts : Γ préserve les arêtes. D'où un morphisme Γ → Aut(G_{k,r}). Son noyau fixe chaque bloc et induit une permutation π_v des couleurs de chaque sommet. L'axiome x_{u,a}x_{v,a} d'une arête uv doit aller sur un axiome (A) : π_u(a) = π_v(a) pour tout a. Donc π_u = π_v sur chaque arête, et une seule π ∈ S₃, puisque G est connexe. Le noyau s'injecte dans S₃. Γ est une extension d'un sous-groupe de Aut(G_{k,r}), qui s'injecte dans D_n (lemme 7.1), par un sous-groupe de S₃ : il est résoluble. (v2 : la v1 envoyait S_m directement dans Aut(G) et oubliait les permutations de couleurs ; objection O2.)
- S_m (m ≥ 5) n'est pas résoluble. Le noyau de S_m → Γ est distingué et non trivial : il contient A_m. A_m fixe donc chaque variable, donc chaque indice.
- Si le support d'un indice contient un élément a ∈ M ∖ C, on choisit b ∈ M ∖ C hors du support (possible car m ≥ s² + 1), et c ∈ M ∖ C distinct de a et de b. Le 3-cycle (a b c) envoie une partie qui contient a sur une partie qui contient b, absente de l'indice : il déplace l'indice. Contradiction.
- Tous les indices sont donc formés de constantes : leur nombre est borné par une fonction de |C| et s. ∎

Le cas k = 1 (z a alors le degré 3, comme le niveau r) n'est pas traité par le lemme 7.1. [ouvert]""")

rep("On en prend ⌊(N − |C|)/s⌋ à supports deux à deux disjoints : une clique K_m.",
    "On en prend ⌊(N − |C|)/s²⌋ à supports deux à deux disjoints (v2 : un support a jusqu'à s² éléments) : une clique K_m.")

rep("- (⇒) f → ∞ : pour chaque d, il existe M avec f(N) > d pour N ≥ M ; et min(N + 1, N) = N.",
    "- (⇒) f → ∞ : pour chaque d, il existe M avec f(N) > d pour N ≥ M ; et min(N + 1, N) = N. Donc d_NS^{𝔽_p}(G_{N+1,N}) > d, et le lemme 0.3 bis donne un design de degré d. (v2 : la réciproque du lemme 0.3 manquait ; objection O6.)")
rep("On pose g(N) = max{d : N₀(d) ≤ N}, fini car d ≤ 4N + 7, et g → ∞.",
    "On pose g(N) = max{d : N₀(d) ≤ N}, et g(N) = 0 si l'ensemble est vide. g(N) est fini car un design de degré d impose d < d_NS ≤ 4N + 7, et g → ∞.")
rep("Donc d_NS^{𝔽_p}(G_{k,r}) ≥ g(m − 2) + 1 =: f(m). ∎",
    "Donc d_NS^{𝔽_p}(G_{k,r}) ≥ g(m − 2) + 1 =: f(m) pour m ≥ 3, et l'on pose f(m) = 0 pour m ≤ 2. ∎")

rep("𝔽₃ : [calculé], `C/lot*.txt`, `A/sorties/G{k}{r}_p3_d5.txt`, `B/sorties/petits_cas.txt` |",
    "𝔽₃ : [calculé], `C/lot*.txt`, `A/sorties/G{k}{r}_p3_d5.txt`, `B/sorties/petits_cas.txt` ; G_{2,1}, G_{2,2}, G_{3,1} sur 𝔽₃ refaits par le contradicteur (`contradicteur/designs.py`) : [calculé, deux programmes] |")

rep("4. **Pont Tseitin** : le degré de Ts₂(G*_{4,3}) sur 𝔽₅ n'est pas calculé. La constante β du lemme de coupe n'est pas optimale (b* ≥ 6 dès k = 1). [ouvert]",
    "4. **Pont Tseitin** : le degré NS de Ts₂(G*) est calculé (§ 6.4 : 10 à 16 sur quinze couples, deux programmes ; 20 pour G*_{4,3}, un programme). Le degré PC ne l'est pas. La constante β du lemme de coupe n'est pas optimale (b* ≥ 6 dès k = 1). La forme « b ≤ 2·min(k, r) ⇒ un côté < N/4 » est vraie sur les 22 couples du contradicteur ; elle doublerait le minorant 6.4. [ouvert]")
rep("7. **Sur ℚ** : d_NS^ℚ(G_{4,3}) ∈ {5, …, 8} seulement. [ouvert]",
    "7. **Sur ℚ** : d_NS^ℚ(G_{4,3}) ∈ {5, …, 8} seulement. [ouvert]\n8. **Non-uniformité pour k = 1** : la proposition 7.2 exige k ≥ 2. [ouvert]")

rep("Sorties dans `redacteur/sorties/`.",
    "Sorties dans `redacteur/sorties/`.\n- **v2** : environ 25 appels d'outils de plus (lecture de la critique, de la formalisation, des p. 13 à 17 de BGIP et de la définition de K au cycle 87). Un seul calcul neuf, `redacteur/ts_ns.c` (15 couples, ≈ 1,3 s). La copie v1 → v2 est faite par `redacteur/faire_v2.py`, qui vérifie que chaque ancre apparaît une seule fois.")

bad = [o[:70] for o, _ in R if t.count(o) != 1]
if bad:
    print("ancres introuvables ou multiples :", *bad, sep="\n  ")
    sys.exit(1)
for o, n in R:
    t = t.replace(o, n)
F.write_text(t)
print(f"{len(R)} remplacements appliqués")
