# CYC-0084 · Littérature · La masse θₙ = |Eₘ₋d|/|Eₘ| tend-elle vers zéro ?

Bibliothécaire du cycle, 4 décembre 2026. Phase 2, protocole 2. Lectures : `AGENTS.md`, `.claude/workflow-agentique.md`, `RESEARCH_PROTOCOL.md`, `spec.md` du cycle. Les notes de la direction, `memoire/evaluation/` et le travail de l'explorateur C n'ont pas été lus.

## En bref

- **Antécédent direct.** Chow 2011, proposition 2, rapportée par Jukna 2012 (remarque 1.20, éq. (1.8), p. 30). Quand on ajoute O(n) portes, le nombre de fonctions calculables est multiplié par une constante K > 1, pour toute taille t ≤ 2ⁿ⁻²/n. Le mécanisme : modifier une valeur de la table coûte O(n) portes, et l'on applique une inégalité isopérimétrique discrète du cube {0,1}^N. Ce résultat suffit à montrer que θₙ → 0, mais ses constantes ne sont pas données.
- **Théorème général retenu pour les constantes.** C'est l'inégalité isopérimétrique des arêtes du cube, sous la forme vérifiée d'O'Donnell 2014, théorème 2.39 ; elle remonte à Harper 1964, Bernstein 1967 et Hart 1976. Avec le coût exact d'une modification dans B₂ (n portes) et le comptage des descriptions de DAG déjà employé au cycle 11, on obtient une déduction complète :

  **θₙ ≤ (Lₙ/N)^binom(n,2)**, avec **Lₙ = (2m+1)·log₂(a+1) + 4m**, dès que m ≥ d et Lₙ ≤ N − 1.

  Pour 0 < β < 1, on a log₂ θₙ ≤ −binom(n,2)·[(1−β)n − log₂(2β/c) − o(1)]. Pour c = 1 et β = 1/4, la borne vaut dès la première longueur admissible n = 103, où θ₁₀₃ ≤ 2^(−412 571).
- **Ce qui reste à faire.** L'équipe de démonstration doit relire et auditer cette déduction. Sa seule source extérieure est le théorème 2.39, et sa seule étape non triviale est la traduction en nombre d'arêtes (§ 3). Le cas β = 1 avec 1 ≤ c < 2 n'est pas tranché par le comptage grossier (§ 4).

## 1. Ce que le carnet savait déjà

**État de l'index.** L'index par le sens (`~/.cache/second-cerveau/pnp/manifeste.json`, 3 déc. 19 h 36) était plus ancien que deux fiches modifiées le 4 décembre, dont celle des corbeaux. J'ai lancé `second_cerveau_obsidian/mettre_a_jour.sh`. La commande s'est terminée avec le code 0 : 9 351 fragments, index daté du 4 déc. à 00 h 54.

**Questions posées au carnet.**

1. La part des fonctions calculables avec j − k portes, parmi celles calculables avec j portes, tend-elle vers zéro ?
2. Combien de fonctions booléennes ont un circuit de taille au plus s (comptage des circuits) ?
3. L'inégalité isopérimétrique des arêtes de l'hypercube s'applique-t-elle à un ensemble de tables de vérité ?
4. La masse rejetée garantie par C-133 dépasse-t-elle le seuil 1/4 de C-090 ?

**Requêtes tapées et ce qu'elles ont rendu.**

| Requête | Rendu utile |
|---|---|
| `memoire.py mots "critère longueur calculée"` | La fiche des corbeaux du 4 décembre, les blocages « somme signée » et « plafond sous le seuil de magnification », la fiche des orientations 49-50, la famille 379. |
| `rg -l -i "seule longueur calculée"`, puis `ls fiches \| grep blocage` | La fiche du blocage `2026-11-28-blocage-critere-faux-a-la-seule-longueur-calculee.md` et la fiche des corbeaux. |
| `memoire.py mots "isopérimétrique"` | Les corbeaux, puis des familles OpenAI de géométrie (354, 349, 028), sans rapport avec le sujet. |
| `rg -l -i "harper\|isopérim\|edge-isoperimetric"` | `lectures-necessaires.md` (ligne 62) note que Harper 1964, Bernstein 1967 et Hart 1976 sont « l'ingrédient décisif du corbeau de la longueur 49 », absents de la bibliothèque. Le brouillon et la formalisation de CYC-0082 citent O'Donnell 2014, mais pour le théorème KKL (p. 267), pas pour le théorème 2.39. |
| Par le sens, question 1 | Fiches 50, 52 et 48 (profils et masses), orientations 49-50, fiche 36, familles OpenAI 077, 148, 359 et 083. Aucune ne borne le rapport. |
| Par le sens, question 2 | `DominicBreuker-p_versus_np` (« Ce que le comptage de Shannon fournit »), fiche 05-circuits, fiche de veille `veille-hirahara-2018`. Elles donnent le comptage de Shannon, pas la croissance d'un niveau au suivant. |
| Par le sens, question 3 | Fiche 03-preuves-naturelles, la même fiche de veille, famille 171 (« résultat sur l'hypercube »), détecteur unilatéral des boules. Aucune n'applique l'isopérimétrie aux Eⱼ. |
| Par le sens, question 4 | La fiche du blocage en premier rang (mots 1, sens 1), puis le plafond sous le seuil de magnification, le déséquilibre pondéré, la fiche 48 et la marge stricte. |

**Lus en entier ou dans les passages concernés.**

- La fiche du blocage. Elle donne l'estimation non vérifiée du contre-auditeur (« θ tend très vite vers zéro ») et la condition de réexamen : comparer θₙ(1 − o(1)) à 1/4.
- La fiche des corbeaux. Elle esquisse l'argument N·|Eₘ₋d| ≤ |Eₘ|·log₂|Eₘ| et la conclusion θₙ = O(2^(−(1−β)n)) : coût cn d'une modification (Jukna 2012, p. 43), au plus s^(3s) circuits (Arora 2009, p. 123), inégalité des arêtes du cube. Rien n'est rédigé ni audité.
- Le registre : C-090, C-124, C-128, C-129 et C-133.
- Le bilan de CYC-0011. Section « Ce que l'on sait pour m croissant » : « La valeur asymptotique utile du rapport reste inconnue ».
- `CYC-0011-contradiction.md` (masses des profils) et `CYC-0011-reponse.md` (minoration par translation). La réponse utilise déjà le comptage des descriptions log₂|E_b| ≤ (2b+1)·log₂(n+b+2) + 4b, que je reprends.
- La fiche 48, en tête.

**Conclusion.** Le carnet avait la question, l'enjeu et une esquisse issue d'un corbeau, avec un exposant 1 sur le rapport. Il n'avait ni la source vérifiée de l'inégalité, ni l'itération qui donne l'exposant binom(n,2), ni les constantes, ni l'antécédent de Chow.

## 2. Antécédent retenu

### 2a. Le résultat qui commande directement la quantité : Chow 2011

**Source.** T. Y. Chow, « Almost-natural proofs », *J. Comput. Syst. Sci.* 77(4), 728–737, 2011. Version arXiv : 0805.1385, v3 de mars 2009. Une version de conférence a paru à FOCS 2008. J'ai lu la page ar5iv d'arXiv:0805.1385 et la notice de la bibliographie de Jukna 2012, p. 608 du PDF.

**Résultat.** Proposition 2 : si γ(n) ≤ 2ⁿ⁻²/n et si γ dépasse n·log n, alors pour tout d fixé ψ(n, γ(n)) ≥ n^d · ψ(n, γ(n)/2) pour n assez grand. Ici ψ(n, g) est le nombre de fonctions à n variables calculables avec au plus g portes à deux entrées.

**Mécanisme interne** (Jukna 2012, remarque 1.20, éq. (1.8), p. 30 du livre, `bibliotheque/.extraits/jukna-2012/pages/p0042.txt`). Il existe des constantes c et K > 1 telles que φ(n, t + cn) ≥ K·φ(n, t) pour tout t ≤ 2ⁿ⁻²/n et tout n assez grand. Soit A l'ensemble des tables calculables avec au plus t portes. Une inégalité isopérimétrique de sommets montre que la frontière extérieure δ(A) est grande devant A : si Σ_{i≤k} binom(N,i) ≤ |A| < Σ_{i≤k+1} binom(N,i), alors |δ(A)| ≥ binom(N,k+1), d'après Bezrukov 1994. Ensuite, cn portes suffisent pour atteindre δ(A).

**Hypothèses et traduction dans le cycle.**

| Hypothèse de Chow | Dans le cycle |
|---|---|
| Circuits de portes à deux entrées | Base B₂, constantes gratuites : même famille, et les constantes ne font qu'agrandir chaque Eⱼ. |
| t ≤ 2ⁿ⁻²/n | t ≤ m < 2^(βn)/(cn), donc vrai pour β < 1 et n assez grand. |
| « cn » portes ajoutées | Le coût exact dans B₂ est n portes (lemme A ci-dessous). |
| n assez grand, K non explicite | Ne permet pas de donner le premier n ni le majorant numérique demandé par R2. |

**Conséquence.** On obtient θₙ = |Eₘ₋d|/|Eₘ| ≤ K^(−⌊d/(c'n)⌋) → 0. C'est qualitatif : K et le rang ne sont pas fournis. D'où le recours au § 2b.

### 2b. Le théorème le plus général employé : l'inégalité isopérimétrique des arêtes du cube

**Forme vérifiée.** R. O'Donnell, *Analysis of Boolean Functions*, Cambridge University Press (édition de 2014), version d'auteur arXiv:2105.10386. Théorème 2.39, § 2.3 « Total influence », lu sur la page ar5iv de 2105.10386 :

> pour f : {−1,1}^N → {−1,1} et α = min{Pr[f = 1], Pr[f = −1]}, on a 2α·log(1/α) ≤ I[f].

Le texte précise que la borne est optimale pour α de la forme 2^(−i). Un calcul sur un sous-cube de codimension i donne exactement I = 2α·i, ce qui fixe la base du logarithme à 2.

**Origine historique.** Harper 1964, Bernstein 1967, Hart 1976. Pour Hart 1976, la notice et le résumé ont été lus sur la page de l'auteur : il s'agit de trouver k sommets du cube qui portent le plus grand nombre d'arêtes. Pour Harper 1964, la notice a été vérifiée par recherche. La forme « toute partie S porte au plus (|S|/2)·log₂|S| arêtes, pour tout S » vient de ces sources, **de mémoire, non vérifiée sur leur texte**. La déduction ci-dessous n'en a pas besoin : elle n'utilise que le théorème 2.39 et l'hypothèse |S| ≤ 2^(N−1).

## 3. Traduction et déduction de la cible

**Notations.** N = 2ⁿ. On identifie chaque fonction F à sa table, un sommet du cube Q_N = {0,1}^N. Deux tables sont voisines si elles diffèrent en une seule entrée x₀. Pour S ⊆ {0,1}^N, ∂S désigne l'ensemble des arêtes de Q_N qui ont exactement une extrémité dans S.

**Lemme 0 (traduction du théorème 2.39).** Si |S| ≤ 2^(N−1), alors |∂S| ≥ |S|·(N − log₂|S|).

*Preuve.* Posons f = −1 sur S et +1 ailleurs, de sorte que α = |S|/2^N. Pour chaque coordonnée i, l'ensemble des x tels que f(x) ≠ f(x^⊕i) compte deux fois plus de points que ∂S n'a d'arêtes dans la direction i. Donc I[f] = 2|∂S|/2^N. Le théorème 2.39 donne 2|∂S|/2^N ≥ 2·(|S|/2^N)·log₂(2^N/|S|), d'où l'énoncé. ∎

**Lemme A (modifier une valeur coûte n portes dans B₂).** Pour n ≥ 2, tout j ≥ 0, F ∈ Eⱼ et x₀ ∈ {0,1}ⁿ, on a F ⊕ 1_{x₀} ∈ Eⱼ₊ₙ.

*Preuve.* Écrivons 1_{x₀} = ℓ₁ ∧ … ∧ ℓₙ, où ℓᵢ vaut xᵢ ou ¬xᵢ. La porte (u, v) ↦ (u⊕a) ∧ (v⊕b) appartient à B₂, donc n − 1 portes calculent le minterme : les négations sont absorbées. Une porte XOR supplémentaire le combine avec le nœud de sortie de F, que ce nœud soit une porte, une entrée ou une constante. Total : n portes. ∎

C'est la version exacte du « cn » de Jukna 2012, p. 31 du livre : la constante vaut c = 1 dans notre modèle.

**Proposition 1.** Pour tout j ≥ n tel que |Eⱼ| ≤ 2^(N−1) :

  N·|Eⱼ₋ₙ| ≤ |Eⱼ|·log₂|Eⱼ|.

*Preuve.* Par le lemme A, chaque F ∈ Eⱼ₋ₙ a ses N voisins dans Eⱼ ; elle n'est donc l'extrémité d'aucune arête de ∂Eⱼ. On en tire |∂Eⱼ| ≤ N·(|Eⱼ| − |Eⱼ₋ₙ|). Le lemme 0 donne |∂Eⱼ| ≥ |Eⱼ|·(N − log₂|Eⱼ|). On compare les deux inégalités. ∎

**Proposition 2 (itération).** On a d = 2·binom(n,2) + 3·binom(n,3) = n²(n−1)/2 = n·p, avec p = binom(n,2) ; le quotient d/n est donc exactement p. Si m ≥ d et |Eₘ| ≤ 2^(N−1), on applique la proposition 1 aux p valeurs j = m, m−n, …, m−(p−1)n. Toutes ces valeurs sont ≥ n, et la suite (Eⱼ) croît avec j. On obtient :

  θₙ = |Eₘ₋d|/|Eₘ| = ∏_{i=1}^{p} |E_{m−in}|/|E_{m−(i−1)n}| ≤ (log₂|Eₘ|/N)^p.

**Comptage (B₂, constantes gratuites).** Il y a n + 2 sources. On complète tout circuit à exactement m portes par des portes inutilisées. Chaque porte choisit l'une des 16 fonctions et deux entrées parmi au plus n + 2 + m = a + 1 nœuds ; la sortie est l'un de ces nœuds. Donc

  log₂|Eₘ| ≤ Lₙ := (2m+1)·log₂(a+1) + 4m.

C'est la forme employée dans `CYC-0011-reponse.md` pour b = 4870 ; Arora 2009 (théorème 6.15, « au plus s^(3s) circuits ») et Jukna 2012 (lemme 1.12, base {∧,∨,¬}) en donnent des variantes.

**Énoncé obtenu.** Pour n ≥ 2, si m ≥ d et Lₙ ≤ N − 1, alors **θₙ ≤ (Lₙ/N)^binom(n,2)**.

**Asymptotique, pour 0 < β < 1 et c ≥ 1.** On utilise a ≤ 2^(βn)/(cn), m < a et log₂ a ≤ βn − log₂(cn). Pour cn ≥ 4, on obtient Lₙ ≤ 2β·2^(βn)/c + O(βn), d'où

  log₂ θₙ ≤ −binom(n,2)·[(1−β)n − log₂(2β/c) − o(1)] → −∞.

**Valeurs calculées** (script de contrôle exécuté pour ce dépôt, non versé au cycle) :

| (c, β) | premier n où m ≥ d | log₂ du majorant à ce n |
|---|---|---|
| (1, 1/4) | 103 (m = 547 775, d = 541 059) | −412 571 |
| (1, 1/2) | 41 | −17 023 |
| (1, 3/4) | 23 | −1 366 |
| (1, 0,9) | 17 | −146 |
| (10, 1/4) | 120 | −676 762 |
| (1000, 1/4) | 152 | −1 442 576 |

Pour ces couples, m ≥ d reste vrai sans trou après le premier n, contrôlé jusqu'aux longueurs calculables en flottants.

**Ce que cela décide pour R4.** C-133 garantit une masse de rejet commune d'au moins θₙ(1 − o(1)) ≤ θₙ. Pour c = 1 et β = 1/4, cette garantie est inférieure à 2^(−412 571) dès n = 103, donc très inférieure à 1/4. Plus généralement, pour tout β < 1 et tout c ≥ 1, elle tend vers zéro. C-133 ne peut donc pas servir de témoin d'un dépassement de 1/4. Cela ne dit rien de Bₙ + Rₙ : c'est hors du périmètre du cycle. Le majorant 1 − θ de C-129 devient trivial, à 1 − 2^(−Ω(n³)) près.

## 4. Exemples limites

- **β proche de 1, avec β < 1.** Le majorant tend encore vers zéro, mais il ne s'applique que plus tard. Pour c = 1 et β = 0,99, la condition m ≥ d vaut dès n = 15, mais Lₙ/N > 1 à cette longueur ; le majorant ne passe sous 1/4 qu'à n = 92 (log₂ ≈ −33).
- **β = 1.** On a Lₙ/N → 2/c. Pour c ≥ 2, le majorant tend vers zéro : par exemple, à c = 2, Lₙ/N = 1 − Θ(log n/n), donc le majorant vaut 2^(−Θ(n log n)), sous 1/4 dès n = 16. Pour 1 ≤ c < 2, le comptage grossier ne conclut pas.
  *Raffinement non vérifié, à confier à la démonstration.* On peut diviser par m! le nombre de descriptions de circuits dont les portes calculent des fonctions deux à deux distinctes, comme dans la preuve du lemme 1.12 de Jukna 2012, à adapter à B₂ avec sortie explicite. On aurait alors Lₙ/N → 1/c, avec un terme correctif négatif en −log₂(cn)/n, ce qui suffirait aussi pour c ≥ 1 à β = 1. À établir.
- **β > 1.** Pour n assez grand, m − d dépasse (1 + αₙ)·2ⁿ/n. Jukna 2012, théorème 1.15, d'après Lupanov 1958, établit cette borne pour la base {∧,∨,¬}, qui est comprise dans B₂. Alors Eₘ₋d = Eₘ = toutes les fonctions, et θₙ = 1 : il n'y a pas de limite nulle, et la condition |Eₘ| ≤ 2^(N−1) tombe.
- **c très grand, β fixé.** Le majorant s'améliore d'un facteur 1/c sur le rapport, mais la première longueur admissible recule (n₀ ≈ (log₂ c + 4 log₂ n − 1)/β, puisque d ≈ n³/2) : n = 152 pour c = 1000 et β = 1/4.

## 5. Autres références examinées et leurs limites

- **Jukna 2012, théorème 1.19** (hiérarchie Circuit[t] ⊊ Circuit[4t]). Il ne donne que φ(n, 4t) ≥ φ(n, t) + 1 : inutile pour un rapport.
- **Jukna 2012, lemme 1.12 ; Arora 2009, théorème 6.15 ; Shannon 1949.** Ils majorent |Eₘ| mais ne disent rien seuls du rapport. Ils servent au comptage du § 3.
- **Bezrukov 1994** (inégalité de sommets de type Harper), utilisée par Chow. Elle donnerait un facteur un peu meilleur, ≈ N·log N/log|A| au lieu de N/log|A|. Inutile ici : l'inégalité des arêtes suffit. Je ne l'ai pas lue (référence relevée chez Jukna, p. 606 du PDF).
- **Translations par les polynômes de degrés 2 et 3** (C-128, C-129). Elles injectent Eₘ₋d dans Eₘ une par une, mais leurs images se recouvrent ; à elles seules, elles ne majorent pas θ. L'isopérimétrie remplace ce chemin.

## 6. Points à contrôler par les phases suivantes

1. Lire le théorème 2.39 dans le PDF d'O'Donnell 2014 et confirmer la base 2. Je ne l'ai lu que sur la page ar5iv, et la base est déduite de l'optimalité annoncée.
2. Auditer le lemme A : n − 1 portes pour le minterme et 1 pour le XOR, y compris quand la sortie de F est une source.
3. Auditer le comptage Lₙ, en particulier la complétion à exactement m portes et le choix de la sortie.
4. Proposition pour l'expérience R3 : aux longueurs n = 2, 3, 4, contrôler pour chaque j l'inclusion Eⱼ ⊕ {e_x} ⊆ Eⱼ₊ₙ et l'inégalité N·|Eⱼ₋ₙ| ≤ |Eⱼ|·log₂|Eⱼ| quand |Eⱼ| ≤ 2^(N−1).

## Références

- Arora 2009 · S. Arora, B. Barak, *Computational Complexity: A Modern Approach*, CUP. Théorème 6.15, lu dans `bibliotheque/.extraits/arora-2009/pages/p0123.txt`.
- Bernstein 1967 · A. J. Bernstein, « Maximally connected arrays on the n-cube », *SIAM J. Appl. Math.* 15(6), 1485–1489. De mémoire, non vérifié sur le texte.
- Bezrukov 1994 · S. L. Bezrukov, « Isoperimetric problems in discrete spaces », *Extremal Problems for Finite Sets*, Bolyai Soc. Math. Stud. 3, 59–91. Notice lue chez Jukna, p. 606 du PDF ; texte non lu.
- Chow 2011 · T. Y. Chow, « Almost-natural proofs », *J. Comput. Syst. Sci.* 77(4), 728–737. arXiv:0805.1385 ; proposition 2 lue sur ar5iv. Le DOI relevé dans une notice secondaire manque à la ligne BIB-07072 ; à contrôler avant de l'y ajouter.
- Harper 1964 · L. H. Harper, « Optimal assignments of numbers to vertices », *J. SIAM* 12, 131–135. Notice vérifiée par recherche ; texte non lu.
- Hart 1976 · S. Hart, « A note on the edges of the n-cube », *Discrete Math.* 14(2), 157–163. Notice et résumé lus sur la page de l'auteur.
- Jukna 2012 · S. Jukna, *Boolean Function Complexity*, Springer. Lemme 1.12, théorèmes 1.14, 1.15 et 1.19, remarque 1.20 (p. 23–31 du livre), lus dans les extraits.
- Lupanov 1958 · O. B. Lupanov, « A method of circuit synthesis », *Izvestiya VUZ Radiofizika* 1, 120–140. Notice lue chez Jukna, p. 617 du PDF ; texte non lu.
- O'Donnell 2014 · R. O'Donnell, *Analysis of Boolean Functions*, CUP. arXiv:2105.10386 ; théorème 2.39 lu sur la page ar5iv.
- Shannon 1949 · C. E. Shannon, « The synthesis of two-terminal switching circuits », *Bell System Technical Journal* 28, 59–98. Notice lue chez Jukna, p. 623 du PDF ; texte non lu.
