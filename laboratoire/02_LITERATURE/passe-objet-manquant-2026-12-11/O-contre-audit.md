# Passe ciblée sur l'objet manquant · O, le contre-auditeur : preuves complètes du prolongement masqué et erreur optimale en boîte noire

Statut — Remise de l'agent O (contre-auditeur indépendant, Claude Fable 5.2, contexte neuf), audit mené du 11 au 15 décembre 2026 et versé au carnet le 15 décembre 2026 sur décision de l'auteur du carnet. Le verdict mathématique a été arrêté avant toute lecture du carnet ; la confrontation est venue ensuite. Lus en entier après le verdict : [GB-exploration.md](GB-exploration.md), [GC-sans-carnet.md](GC-sans-carnet.md), [M-contradicteur.md](M-contradicteur.md), [L-contre-les-trois-lois.md](L-contre-les-trois-lois.md), [N-anteriorite.md](N-anteriorite.md), la [fiche de la passe](../../../fiches/2026-12-11-objet-manquant-garder-il-existe-c-est-additionner-sans-cumuler.md) et la [famille 284](../../../fiches/openai-math-284/README.md). Non lus pendant l'audit : `notes-direction.md` et `GA-bibliotheque.md`. Preuves d'un seul lecteur à la remise. Consolidé depuis par le cycle CYC-0097, clos au niveau 3 le 15 décembre 2026 : sept phrases de ce rapport ont été corrigées d'après son audit, et les énoncés audités sont au registre (C-560 à C-569) ; voir la [fiche du cycle 97](../../../fiches/2026-12-15-cycle-97-le-prolongement-masque-reste-muet-borne-affinee-et-restitution-exacte.md). Résultat local sur des lectures du calcul dans un semi-anneau idempotent, pas sur P contre NP.  
Relevé — 2026-12-15  
Mots-clés — contre-audit, semi-anneau idempotent, prolongement masqué, masque des termes croisés, témoins visibles, famille irrédondante, largeur d'un demi-treillis, scission, préfixes, simulation exacte, boîte noire, erreur optimale, union maximale, jeu de couverture, minimax, décision, restitution d'un témoin, épreuve interactive, complétude, sûreté, 3-SAT, extraction de témoin, plats affines, mot manquant  
Concepts — barriere, oracles, borne, verification, decision, recherche

## Questions et réponses

**Le théorème sur H et G_a tient-il, et que démontre-t-il au juste ?** Il tient. C'est une impossibilité en boîte noire : une évaluation hors du cube ne voit qu'un petit nombre de témoins, au plus la largeur additive du semi-anneau. Il ne fonde aucune sûreté et ne dit rien d'un vérificateur qui lit le circuit.

**Combien d'évaluations faut-il pour distinguer la fonction nulle d'une fonction à un seul témoin, et avec quelle erreur ?** Si les points autorisés sont stables par l'échange des deux rails, l'erreur optimale vaut exactement (N − C_q)/(2N − C_q), où C_q est la taille de la plus grande réunion de q ensembles de témoins visibles. Sans cette symétrie, C_q ne suffit pas.

**Qu'est-ce qui a changé dans le verdict au fil de l'audit ?** Un seul point : l'extraction d'une affectation satisfaisante ne demande pas une chaîne. La scission d'une somme suffit, dans tout semi-anneau idempotent muni d'un test d'égalité.

## Ce que le carnet savait déjà

L'ordre de travail est celui d'un contre-audit : verdict d'abord, carnet ensuite.

- **Lecture après verdict (11 décembre 2026).** Les cinq rapports de la passe et sa fiche. Ils contenaient la proposition M (un seul gagnant par chaîne, borne K/C(n, n/2)), le lemme d'antichaîne de G-B C4 et de G-C 2.2 pour les treillis distributifs, l'énoncé C3 de G-B pour 𝔹^k, et la réserve de M sur la proposition T (« la sûreté tropicale n'est pas démontrée »).
- **Lecture après verdict (12 décembre 2026).** La [famille 284](../../../fiches/openai-math-284/README.md), section sur CYC-0013 : borne par couplage du coût de décision du mot manquant, q ≥ N/2 à erreur 1/3.
- **Requêtes par le sens du 15 décembre 2026** (`mots_sens.py -k 10`, index du 15 décembre 2026 à 21 h 26) :
  - « erreur optimale pour distinguer la fonction nulle d'un témoin unique avec q requêtes en boîte noire » : la famille 284, le [blocage du témoin choisi par oracle](../../../fiches/2026-11-29-blocage-temoin-choisi-par-oracle.md) (lu : il porte sur le choix d'un témoin canonique, sans rapport avec le compte des requêtes), la famille 004, la veille CIKP 2008.
  - « valeur exacte d'un jeu de couverture, union de q ensembles, principe minimax de Yao » : des fiches de veille sans rapport direct. Par les mots, la famille 284 seule cite Yao 1977.
  - « épreuve interactive en boîte noire, région exacte complétude et sûreté, le prouveur n'apporte rien » : la famille 284, la [résolution d'IP = PSPACE](../../../fiches/2026-12-01-resolution-ip-pspace-par-l-arithmetisation.md), la [fiche du masque](../../../fiches/2026-12-15-le-masque-rend-le-prolongement-idempotent-muet.md) (étage 3).
  - « restituer le témoin plutôt que décider, coût en requêtes » : la veille CIKP 2008, la famille 284, le blocage du témoin choisi par oracle.
- **Bilan.** Le carnet avait la borne de décision à erreur 1/3 pour une lecture mot par mot (famille 284) et la borne qβ/2ⁿ (fiche du masque, points 7 et 8). Il n'avait ni la courbe entière de l'erreur, ni la condition de symétrie, ni la minoration de la restitution, ni la région exacte (c, s).

## 1. Cadre et notations

- S est un semi-anneau commutatif, 0 ≠ 1, à addition idempotente. On écrit x ≤ y pour x ⊕ y = y.
- Une famille est irrédondante si aucun de ses éléments n'est ≤ la somme des autres. β(S) est la taille maximale d'une telle famille (la largeur du demi-treillis additif).
- Entrées à deux rails Z_{i,0}, Z_{i,1}, pour i = 1..n. Pour a ∈ {0,1}ⁿ : u_a = ⊗ᵢ Z_{i,aᵢ}.
- Masque : H = ⊕_{a≠b} u_a ⊗ u_b.
- Prolongement masqué de f : {0,1}ⁿ → {0,1} : f̂ = H ⊕ ⊕_{f(a)=1} u_a². G_a = f̂ pour f = δ_a.
- Témoins visibles en z ∈ S²ⁿ : A(z) = {a : G_a(z) ≠ H(z)} = {a : u_a(z)² ≰ H(z)}.
- Point cohérent w : Z_{i,c} = [wᵢ = c]. N = 2ⁿ.

## 2. Lemmes d'ordre

- **L1 (monotonie).** x ≤ y ⇒ wx ≤ wy. *Preuve.* w(x ⊕ y) = wx ⊕ wy = wy.
- **L2 (scission).** x ⊕ y ≤ h si et seulement si x ≤ h et y ≤ h. *Preuve.* Si x ⊕ y ⊕ h = h, alors x ⊕ h = x ⊕ (x ⊕ y ⊕ h) = h. La réciproque est immédiate. Par récurrence, cela vaut pour toute somme finie.
- **L3 (carré d'une somme).** Pour un ensemble E d'indices, (⊕_{a∈E} u_a)² = ⊕_{a∈E} u_a² ⊕ ⊕_{a≠b∈E} u_a u_b, et la seconde somme est ≤ H.

## 3. Le théorème sur H et G_a, avec ses preuves

**Théorème 1.**
1. En tout point cohérent w, f̂(w) = f(w). Donc ⊕_w H(w) = 0 et ⊕_w G_a(w) = 1. f̂ est homogène de degré 2n, de degré individuel ≤ 2, et H a un circuit de 7n − 5 portes pour n ≥ 2.
2. **Localisation.** Pour tout z : f̂(z) = H(z) ⊕ ⊕_{a∈A(z), f(a)=1} u_a(z)².
3. **Borne.** |A(z)| ≤ ν(S) ≤ β(S) (ν défini comme au cycle CYC-0097 : taille maximale d'une famille dont aucun carré n'est sous la somme des produits croisés) : 1 pour une chaîne, K si K morphismes vers des chaînes séparent S, ⌊log₂|S|⌋ si S est fini.
4. **Optimalité.** Dans 𝔹^K avec K ≤ 2ⁿ, |A(z)| = K est atteint.
5. **Préfixes.** Pour un préfixe p, soit U_p la somme des u_a qui prolongent p. Alors U_p(z)² ≰ H(z) si et seulement si A(z) contient un prolongement de p. A(z) se calcule en au plus 1 + 2n|A(z)| tests d'égalité, sans requête à f.
6. **Simulation.** Le calcul exact de f̂(z) par requêtes à f coûte |A(z)| requêtes au pire cas déterministe, ni plus ni moins.
7. **3-SAT.** Avec un bit par occurrence, P_F = ⊕_{a∈A_F} u_a, Q_F = ⊕_{b∈B_F} u_b et G_F = H ⊕ P_F ⊗ Q_F : G_F = f̂ pour f l'indicatrice de A_F ∩ B_F. Donc G_F ≡ H si et seulement si F est insatisfaisable, et tout point z où ils diffèrent certifie la satisfaisabilité.
8. **Extraction.** D'un tel point z, on tire une affectation satisfaisante en O(r + m) opérations de S, par les circuits factorisés (commutativité), et exactement v tests d'égalité (v variables qui ont au moins une occurrence).

**Preuves.**

*1.* En w cohérent, u_a(w) = [a = w], donc H(w) = 0 et f̂(w) = f(w). Posons sᵢ = Z_{i,0} ⊕ Z_{i,1}, Tᵢ = sᵢ², Dᵢ = Z_{i,0} ⊗ Z_{i,1}. Le produit D_j ⊗ ⊗_{i≠j} Tᵢ est la somme des u_a u_b avec a_j ≠ b_j, et en sommant sur j on obtient H. La récurrence E_k = E_{k−1} ⊗ T_k ⊕ P_{k−1} ⊗ D_k, avec P_k = ⊗_{i≤k} Tᵢ, coûte 3n portes locales, n − 2 produits pour les P_k et 3(n − 1) portes pour les E_k.

*2.* Si a ∉ A(z), le terme u_a(z)² est ≤ H(z), donc absorbé.

*3.* Soit a ∈ A(z), et supposons u_a ≤ ⊕_{b∈A(z)∖{a}} u_b. Par L1, u_a² ≤ ⊕_b u_a u_b ≤ H, contradiction. La famille (u_a)_{a∈A(z)} est donc irrédondante. Dans une chaîne, deux éléments sont comparables, d'où β = 1. Pour K morphismes séparants, chacun désigne au plus un a. Si S est fini, les 2^{|A(z)|} sous-sommes des u_a sont deux à deux distinctes : si deux sous-sommes coïncidaient avec a dans l'une et pas dans l'autre, u_a serait ≤ une somme d'autres éléments.

*4.* Prendre K points w¹..w^K du cube, coordonnée par coordonnée de 𝔹^K. Alors f̂(z) = (f(w¹), …, f(w^K)).

*5.* Par L3 appliqué aux prolongements de p, U_p² ⊕ H = H ⊕ ⊕_a u_a². Par L2, cette somme vaut H si et seulement si chaque u_a² est ≤ H. Chaque nœud vivant de l'arbre des préfixes contient un élément de A(z), d'où au plus |A(z)| nœuds vivants par niveau.

*6.* Borne supérieure : le point 2. Borne inférieure : pour toute partie non vide T de A(z), H ⊕ ⊕_{a∈T} u_a² ≥ G_a(z) > H(z). La valeur pour f nulle sur A(z) diffère donc de toutes les autres. Un algorithme exact qui, sur cette entrée, n'interroge pas un a ∈ A(z) se trompe quand on bascule f(a).

*7.* P_F ⊗ Q_F = ⊕_{a∈A_F, b∈B_F} u_a u_b. Les termes a ≠ b sont des termes de H. Il reste les u_a² pour a ∈ A_F ∩ B_F. Si F est insatisfaisable, l'identité est formelle. Si a satisfait F, G_F(a) = 1 ≠ 0 = H(a). P_F est un produit, sur les variables, de (toutes les occurrences à 0) ⊕ (toutes à 1). Q_F est un produit, sur les clauses, d'au plus 7 monômes. Les tailles sont en O(r).

*8.* Pour une variable x, P_F = P⁰ ⊕ P¹ selon la valeur de x. Si P_F(z) ⊗ Q_F(z) ≰ H(z), alors par distributivité et L2, P⁰Q ≰ H ou P¹Q ≰ H. Après les v variables, P est réduit à un u_a, a ∈ A_F, avec u_a ⊗ Q_F ≰ H. Or u_a ⊗ Q_F = ⊕_{b∈B_F} u_a u_b, et tous les termes b ≠ a sont dans H. Donc a ∈ B_F. On teste la branche 0 ; si elle est absorbée, la branche 1 est vivante sans test. Hypothèses utilisées : idempotence, distributivité, test d'égalité exact ; la commutativité pour le coût, qui passe par les circuits factorisés de P_F. ∎

**Limites exactes du théorème 1.**
- Si β(S) est infini, aucune borne. Dans les fonctions booléennes en forme canonique, avec z_{i,b} = « xᵢ = b », une évaluation voit les 2ⁿ témoins avec des valeurs de taille O(n).
- La borne « L bits » exige que tout le sous-demi-treillis engendré par les u_a(z) ait des noms canoniques de longueur ≤ L.
- β(S) n'est pas toujours atteint : 𝔹[ε₁..ε_K]/(εᵢε_j) a β = K + 1 et |A(z)| ≤ 1.
- La valeur f̂(z) ne détermine pas toujours f sur A(z) : dans les plats affines de 𝔽₃², n = 1, deux points distincts p, q donnent H ⊕ u₀² = H ⊕ u₁² (la droite qui les porte).
- Les points 2, 5 et 6 valent pour f̂ seul. Ils tombent sans le masque (z = (1, 1) partout lit « il existe » sur tout le cube), sans les carrés (dans max-plus, z ≡ −1 fait voir les 2ⁿ indices), et pour un prolongement polynomial quelconque.

## 4. L'erreur optimale à q évaluations

**Cadre.** Un algorithme, adaptatif et aléatoire, évalue f̂ en au plus q points d'un ensemble 𝒵 ⊆ S²ⁿ de points autorisés. Il doit répondre « nul » si f ≡ 0 et « non nul » si f = δ_a. L'erreur est le maximum, sur ces N + 1 entrées, de la probabilité de se tromper.

**Définitions.**
- C_q est la taille maximale d'une réunion A(z₁) ∪ … ∪ A(z_q), z_j ∈ 𝒵.
- κ_q est le maximum, sur les lois λ portant sur de telles réunions U, de min_a Pr_λ[a ∈ U]. Ce maximum est atteint : il n'y a qu'un nombre fini de parties du cube.

**Théorème 2.**
1. L'erreur optimale vaut ε\*(q) = (1 − κ_q)/(2 − κ_q).
2. κ_q ≤ C_q/N, avec égalité si 𝒵 est stable par l'échange des deux rails de chaque coordonnée. Alors ε\*(q) = (N − C_q)/(2N − C_q).
3. Sans hypothèse sur 𝒵, la formule en C_q donne l'erreur optimale quand le témoin est tiré uniformément (erreur moyenne sur a).
4. C_q ≤ min(N, q·max_z |A(z)|) ≤ min(N, qβ(S)). C_q = min(N, q) dans une chaîne et min(N, qK) dans 𝔹^K.

**Preuve.**

*Forme canonique.* Sur f ≡ 0, toute réponse vaut H(z), qui se calcule sans requête. Un algorithme déterministe D y suit donc un chemin fixe z₁, …, z_q ; soit U_D la réunion des A(z_j) et o_D sa réponse. Sur δ_a avec a ∉ U_D, chaque réponse vaut encore H(z_j), par récurrence sur le chemin : D suit le même chemin et rend o_D.

*Minoration.* Un algorithme aléatoire est une loi sur les D. Soit p = Pr[o_D = « non nul »], qui est son erreur sur f ≡ 0, et ε son erreur au pire cas. Pour tout a, l'erreur sur δ_a est au moins Pr[o_D = « nul » et a ∉ U_D] = (1 − p)(1 − Pr[a ∈ U_D | « nul »]). La loi de U_D sachant « nul » porte sur des réunions de q ensembles, donc un témoin a n'y est couvert qu'avec probabilité ≤ κ_q. D'où ε ≥ (1 − p)(1 − κ_q) ≥ (1 − ε)(1 − κ_q), soit ε ≥ (1 − κ_q)/(2 − κ_q).

*Stratégie.* Tirer une famille de q points selon une loi optimale pour κ_q. Répondre « non nul » dès qu'une réponse diffère de H(z_j). Sinon répondre « non nul » avec probabilité p = (1 − κ_q)/(2 − κ_q). L'erreur vaut p sur f ≡ 0 et au plus (1 − p)(1 − κ_q) = p sur δ_a.

*Symétrie.* Soit σ_e l'échange de Z_{i,0} et Z_{i,1} pour les i du support de e. Alors u_a(σ_e z) = u_{a⊕e}(z) et H(σ_e z) = H(z), donc A(σ_e z) = A(z) ⊕ e. Toujours Σ_a Pr[a ∈ U] = E|U| ≤ C_q, d'où κ_q ≤ C_q/N. Si 𝒵 est stable par les σ_e, on translate une réunion maximale par un e uniforme : chaque témoin est couvert avec probabilité C_q/N.

*Point 3.* Avec a uniforme, l'erreur moyenne est au moins (1 − p)(1 − E|U|/N) ≥ (1 − p)(1 − C_q/N), et une famille maximale fixe l'atteint.

*Point 4.* Chaîne et 𝔹^K : prendre des points du cube, coordonnée par coordonnée. ∎

**Remarques.**
- L'adaptativité n'apporte rien. L'aléa est indispensable : sans lui, l'erreur vaut 0 ou 1.
- La promesse « exactement un témoin » est inutile. f̂(z) ≠ H(z) dès qu'un témoin de f est dans A(z), donc le témoin unique est le pire cas de « f ≡ 0 contre f ≢ 0 ».
- La borne q ≥ (1 − 2ε)·2ⁿ/β de la [fiche du masque](../../../fiches/2026-12-15-le-masque-rend-le-prolongement-idempotent-muet.md) (point 7) reste juste. Elle n'est pas optimale : la valeur exacte s'écrit C_q ≥ N(1 − 2ε)/(1 − ε), et la borne remplace C_q par qβ en perdant le facteur 1/(1 − ε).

## 5. Décider n'est pas restituer

**Cadre.** L'algorithme doit rendre « aucun » sur f ≡ 0 et rendre a sur δ_a.

**Proposition 3.**
1. L'erreur est au moins (N − C_q)/(N + 1), sans hypothèse sur 𝒵.
2. Cette valeur est atteinte si 𝒵 est stable par l'échange des rails et si, en chaque point utilisé, a ↦ H(z) ⊕ u_a(z)² est injective sur A(z). C'est le cas quand des morphismes qui respectent ⊕ et ⊗, vers des chaînes, séparent S. Sans injectivité, sous la symétrie, la valeur est L_q (CYC-0097).
3. Sans l'injectivité, C_q ne suffit pas.

**Preuve.** *1.* Pour D déterministe, D ne réussit sur δ_a avec a ∉ U_D que si o_D = a. Donc le nombre de a où D réussit est ≤ |U_D| + [o_D ≠ « aucun »]. En espérance : N(1 − ε) ≤ C_q + ε. *2.* Translater une famille maximale par e uniforme ; lire le témoin sur une réponse ≠ H ; sinon rendre « aucun » avec probabilité 1 − p, et un a uniforme hors de U avec probabilité p = (N − C_q)/(N + 1). Le succès sur δ_a vaut (C_q + p)/N. Injectivité sous morphismes séparants : si a ≠ b sont dans A(z), un morphisme φ sépare G_a(z) de H(z) ; a y est le seul gagnant strict, donc φ(G_b(z)) = φ(H(z)) ≠ φ(G_a(z)). *3.* Contre-exemple ci-dessous. ∎

**Contre-exemple (plats affines de 𝔽₃, n = 1, q = 1).** Le semi-anneau a cinq éléments : le vide, les trois points, la droite ; la somme est l'enveloppe affine de la réunion, le produit la somme de Minkowski. En z = (p, q) avec p ≠ q, A(z) = {0, 1} mais les deux témoins rendent la droite. La décision a une erreur 0 (C₁ = N = 2). La restitution a une erreur 1/3 : un point qui voit les deux témoins ne dit pas lequel, et un point qui n'en voit qu'un vaut C₁ = 1.

**Requêtes contre construction.** Les théorèmes comptent les évaluations. S'y ajoutent, sans requête : le calcul de chaque H(z_j) (7n − 5 opérations), la translation (n bits aléatoires), la lecture du témoin par les préfixes (O(n(1 + |A(z)|)) opérations), et la recherche d'une famille de q points réalisant C_q. Cette recherche est immédiate dans une chaîne ou dans 𝔹^K ; aucune méthode efficace n'est établie ici en général.

## 6. Version interactive en boîte noire

**Cadre.** Un vérificateur accède à g ∈ {H} ∪ {G_a} par au plus q évaluations en des points de 𝒵, et dialogue avec un prouveur. L'affirmation est « ⊕_w g(w) = 0 ». La complétude est c si un prouveur fait accepter g = H avec probabilité ≥ c. L'erreur de sûreté est s si, pour tout a et tout prouveur, g = G_a est accepté avec probabilité ≤ s.

**Proposition 4.** Les couples réalisables sont exactement ceux qui vérifient s ≥ c·(1 − κ_q), soit s ≥ c·(1 − C_q/N) sous la symétrie des rails. Le nombre de tours n'y change rien, et le prouveur n'apporte rien.

**Preuve.** *Nécessité.* Le prouveur honnête pour H est une fonction de la transcription, indépendante de a. Les tirages du vérificateur étant fixés, le dialogue sur g = H suit un chemin fixe, de réunion U. Sur G_a avec a ∉ U, la vue est la même, donc la décision aussi. En conditionnant par l'acceptation sur H, un témoin n'est couvert qu'avec probabilité ≤ κ_q : il est accepté avec probabilité ≥ c(1 − κ_q). *Suffisance.* Sans prouveur : tirer une famille optimale, rejeter si une réponse diffère de H, accepter sinon avec probabilité c. ∎

**Ce qui est optimal et ce qui ne l'est pas.**
- Optimal : la région (c, s) de la proposition 4, et l'erreur du théorème 2.
- Seulement une borne : tout énoncé où qβ remplace C_q, dont s ≥ c − qβ/2ⁿ.
- Hors de portée : un vérificateur qui lit le circuit. Le pas « la vue ne dépend pas de a » tombe, et IP contient coNP en quittant S pour un corps (Lund, Fortnow, Karloff et Nisan 1992).
- Trivial : l'affirmation inverse « il existe un témoin » (c = 1, s = 0, une évaluation au point envoyé par le prouveur).

## 7. Confrontation

**Avec la passe du 11 décembre.**

| Résultat du carnet | Ce que l'audit en dit |
|---|---|
| Proposition M (K/C(n, n/2), famille Thr_k) | Même mécanisme. Rapportée au nombre de variables, M est plus forte (2^N/√N contre 2^{N/2} pour N entrées). Le gain du masque est ailleurs : sommes 0 et 1, tout S idempotent. |
| G-B C4 et fin de G-C 2.2 (\|S\| ≥ 2^N, treillis distributifs) | Généralisés à tout semi-anneau idempotent, sans sup-irréductibles (théorème 1, point 3). |
| G-B C3 (𝔹^k, prouveur nul) | Généralisé, et l'objection de M sur le point (1, 1) est levée : H absorbe les points incohérents. |
| G-B T, réserve de M | Levée en boîte noire seulement (proposition 4). |
| Contre-exemple de M à la conjecture 2.4, théorèmes A et E, lemmes de L | Intacts, non concernés. |
| Troisième porte de la fiche du 11 décembre | À reformuler : un S à opérations et égalité polynomiales qui distingue G_F de H avec probabilité 1/poly donne une recherche aléatoire polynomiale pour SAT ; réciproquement P = NP en fournit un. |

**Avec la famille 284.**
- Même mécanisme : couplage de l'exécution sur le support intact avec celle sur une omission. C'est le théorème 2 avec C_q = q.
- Accord chiffré : (N − q)/(2N − q) ≤ 1/3 équivaut à q ≥ N/2. Le contrôle à six mots sur douze (462 échantillons sur 924, erreur 1/3) est rejoué.
- Précision : à cinq mots, la stratégie de la fiche (répondre « intact » avec probabilité 2/3) donne 7/18. L'optimum est 7/19, en répondant « intact » avec probabilité 12/19. La fiche ne prétend pas que 7/18 est optimal.
- Non audité ici : l'inférence quantique de la famille 284.

**Évolution du verdict.**
- Retiré : « l'extraction demande une chaîne ». La chaîne ne sert qu'à l'unicité du témoin et à sa lecture directe.
- Retiré : l'appréciation « 2ⁿ contre C(n, n/2) est un gain ».
- Aucune affirmation mathématique n'a changé après lecture du carnet.

## 8. Contre-exemples à des généralisations abusives

| Généralisation | Contre-exemple (n = 1, q = 1) |
|---|---|
| « C_q caractérise l'erreur quels que soient les points autorisés » | Un seul point autorisé, le sommet 0 du cube : C₁ = 1, la formule donnerait 1/3, mais δ₁ est indiscernable de la fonction nulle et l'erreur vaut 1/2. |
| « Une évaluation vaut une lecture » | 𝔹², z = ((1,0), (0,1)) : erreur 0, contre 1/3 pour une lecture. |
| « On peut remplacer C_q par qβ » | Losange 𝔹[ε]/(ε²) : β = 2 mais C₁ = 1, erreur 1/3 et non 0. |
| « Décider et restituer ont la même valeur » | Plats affines de 𝔽₃ : 0 pour la décision, 1/3 pour la restitution. |

## 9. Recalculs

Tous les calculs ont été faits en mémoire, par des scripts Python passés en ligne de commande et non conservés. Ils éprouvent de petits cas et ne démontrent rien.

- **Témoins visibles** (n = 2 à 4, 600 à 3 000 tirages par cas) : max |A(z)| = 1 dans max-plus, min-plus, max-min, Łukasiewicz tronqué et 𝔹 ; au plus K dans 𝔹³ et 𝔹⁵ ; au plus 2 dans 𝒫(ℤ₅), 𝒫(ℤ₇) ; au plus 3 dans 𝔹[x, y]/(degré ≥ 3). Le circuit de H coïncide avec la définition partout.
- **Points extrêmes** : |A(z)| = K exactement dans 𝔹^K pour K = 1, 2, 3 et 2ⁿ, n = 2 à 4.
- **Pointeur strict** dans max-plus : A(z) = {a} si et seulement si z_{i,aᵢ} > z_{i,1−aᵢ} pour tout i ; 0 écart sur 4 000 tirages.
- **3-SAT** : identité formelle sur 11 formules dégénérées et 376 formules aléatoires (r ≤ 7) ; caractérisation tropicale sur 9 720 évaluations, puis 2 100 sur des instances jusqu'à 720 occurrences ; 0 écart.
- **Extraction par scission** : 3 875 évaluations distinguantes sur sept semi-anneaux, dont 𝔹³ × max-plus et 𝒫(ℤ₇) ; toutes rendent une affectation satisfaisante.
- **Préfixes et simulation** : 10 800 essais sur neuf semi-anneaux ; 0 écart avec l'énumération brute ; non-injectivité observée dans les plats affines (249 cas sur 1 200) et dans 𝒫(ℤ₇) (52), jamais dans les produits de chaînes.
- **Réunions maximales**, par énumération de tous les points, n = 1 et 2 :

| Semi-anneau | max \|A(z)\| | C₁, C₂, C₃ (N = 4) | ε\* pour q = 1, 2, 3 |
|---|---|---|---|
| chaîne à 3 éléments (max, min) | 1 | 1, 2, 3 | 3/7, 1/3, 1/5 |
| 𝔹² | 2 | 2, 4, 4 | 1/3, 0, 0 |
| losange 𝔹[ε]/(ε²) | 1 | 1, 2, 3 | 3/7, 1/3, 1/5 |
| plats affines de 𝔽₃ | 2 | 2, 4, 4 | 1/3, 0, 0 |
| 𝒫(ℤ₃) | 2 | 2, 4, 4 | 1/3, 0, 0 |

Les cinq familles {A(z)} sont stables par translation. La valeur du jeu κ_q n'a pas été recalculée par programme linéaire, faute de solveur : elle repose sur la preuve. Recalculée depuis par trois programmes indépendants (CYC-0097) : conforme.

## Limites

- **Un seul lecteur.** Les théorèmes 1 et 2 et les propositions 3 et 4 n'ont eu ni contradicteur ni formalisation.
- **Antériorité non établie par cet audit.** Recherche sur résumés et notices seulement, aucun PDF ouvert par O. La [fiche du masque](../../../fiches/2026-12-15-le-masque-rend-le-prolongement-idempotent-muet.md) porte le bilan d'antériorité, avec les textes lus depuis. Pour le théorème 2, l'argument est celui de l'aiguille et du minimax (Yao 1977), et la borne relative est celle de Fortnow et Sipser 1988 : la valeur exacte en C_q n'a été cherchée dans aucune source.
- **Pire cas seulement.** Le théorème 2 ne dit rien d'une loi fixée sur f autre que le témoin uniforme.
- **Coût de construction.** Trouver q points réalisant C_q n'est pas chiffré hors des chaînes et de 𝔹^K.
- **Biais.** Modèle de la même famille que les agents de la passe. Les notations et le découpage en « témoins visibles » sont ceux du contre-audit ; la fiche du masque les a repris.
- **Registre.** Rien n'est inscrit : le registre est en ajout seul et rattache chaque affirmation à un cycle.

## Sources

- Fortnow et Sipser 1988, *Are there interactive protocols for co-NP languages?*, Information Processing Letters 28(5), p. 249-251 : notice seulement pour cet audit.
- Yao 1977, *Probabilistic computations: toward a unified measure of complexity* : cité par la famille 284 ; non rouvert.
- Lund, Fortnow, Karloff et Nisan 1992, *Algebraic methods for interactive proof systems* : cité pour IP ⊇ coNP ; non rouvert.
- Bloniarz, Hunt et Rosenkrantz 1984, doi:10.1145/1634.1639 : notice seulement pour cet audit ; lu en texte intégral par la direction (fiche du masque).
- Grigoriev et Podolskii 2020, arXiv:1706.00080 : résumé seulement.
