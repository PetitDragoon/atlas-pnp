# CYC-0093 · Confrontation des trois explorations

Auteur : direction, 8 décembre 2026. Les trois rapports ([A](CYC-0093-A.md), [B](CYC-0093-B.md), [C](CYC-0093-C.md)) ont été ouverts ensemble, après le dépôt du dernier. A avait l’énoncé et la littérature ; B l’énoncé et la carte ; C l’énoncé seul, sans carnet ni réseau. La [seconde recherche](../02_LITERATURE/CYC-0093-recherche-c.md) a été faite avec les mots de C avant ce dépôt.

## Questions et réponses

**Les trois explorations s’accordent-elles ?** Oui. Toutes minorent le rang par un ensemble d’étiquettes sans cycle tiré au hasard, dont la taille moyenne est une somme de probabilités, une par étiquette. Toutes prennent une famille de formules expansives à trois occurrences, montrent qu’une fraction constante des occurrences est éloignée, et constatent que la multiplicité h se simplifie. Toutes montrent qu’une formule à clauses disjointes est facile.

**Qu’apporte chacune que les autres n’ont pas ?** A écrit la déduction complète à partir des deux théorèmes cités, hypothèse par hypothèse, et montre ce que les seules distances propres ne peuvent pas donner. B démontre chaque lemme de la carte avec ses constantes, corrige la majoration (le choix « peuplé » doit être construit) et donne un plancher sans aucune source. C, parti de l’énoncé seul, généralise le lemme de l’ensemble sans cycle, trouve lui aussi une borne sans source par une autre partition aléatoire, et conjecture la forme quadratique que le bibliothécaire a trouvée publiée.

**Quelle piste est retenue pour la démonstration ?** Trois planchers emboîtés, chacun avec ce dont il dépend : un plancher démontré sans source, en n·(log log n)²/log n ; un plancher en n·log log n/√log n qui cite un théorème publié en revue ; un plancher en n·(log log n)^{3/2}/√log n qui cite une prépublication. Avec la majoration en n·(log log n)²/√log n.

## Prémisses communes

1. **Ensemble sans cycle.** Les trois passent par le fait acquis. A et B par un potentiel entier 1-lipschitzien ; C par une forme plus générale (voir « Idée de C »).
2. **Moyenne.** On tire au hasard une fonction des horaires ; le nombre d’étiquettes retenues a pour espérance une somme de probabilités par étiquette ; un tirage atteint la moyenne. Aucune indépendance entre étiquettes n’est requise.
3. **Borne par les distances.** B et C obtiennent la même borne additive, c_X(R) ≥ Σ_u P[marche de dist(a_u, d_u) pas ≥ R], B avec des parties indépendantes (loi Bin(2m, ½) − m), C avec des moitiés équilibrées de l’alphabet.
4. **Le cube binaire recopié.** Les trois le ramènent au cube de dimension k par renumérotation, et en tirent que la fraction décroît en N^{−Θ(t²)}, t = R/Q : aucune fraction constante au-delà de t ≍ 1/√log N.
5. **Expansion.** Un trou spectral du graphe de la formule, joint à l’équilibre des variables, force à chaque position une fraction constante d’occurrences dont la variable n’a pas la lettre de sa clause. D’où Σ dist ≥ c·Q·M et une fraction constante d’occurrences éloignées.
6. **Multiplicité.** |étiquettes éloignées| ≥ (occurrences éloignées)/h, et le nombre de lignes est r·h·c : h disparaît.
7. **Chaîne du plancher.** Le terme de groupes impose r ≥ 2/ε ; le terme de mesures impose alors que la fraction soit ≤ ε² à une constante près, donc un R/Q minimal ; les données de Taylor concluent.
8. **Formule facile.** Clauses sans variable commune : E*_libre = O(log n). Un plancher demande une hypothèse sur la formule.
9. **Majoration.** Le choix où toutes les étiquettes sont peuplées reste disponible : E*_libre ≤ 4·n·(log₂ log₂ n)²/√(log₂ n) + O(log log n).

## Mécanismes distincts

| | Mécanisme | Ce qu’il donne | Qui |
|---|---|---|---|
| M1 | Coupes aléatoires position par position | c_X(R) ≥ Σ_u ρ(dist(a_u, d_u), R) ; ρ ≥ 1/12 dès que dist ≥ 8R² ; queue e^{−R²/(m−R+1)}/(2√m) ; réponse à l’obligation O1 du cycle 89 avec κ = 12 | B (L1 à L6), C (E1, E1′) |
| M2 | Potentiel min(dist(·, Z), R) d’un ensemble nul aléatoire, théorème cité | p·E_s pour R ≤ 16sQ/(C√log N) (Arora 2008) ; κ₀·N^{−(R/(βsQ))²}·E_s pour R ≤ βsQ/2 (Chang 2024) | A (théorème 2), B (formes exactes requises, L10, L12) |
| M3 | Partition aléatoire des N horaires en morceaux de diamètre < sQ, sans source | ¼·N^{−8(R−1)/⌈sQ⌉}·E_s pour R − 1 ≤ ⌈sQ⌉/4 | B (permutation et rayon uniforme, B1 et B2), C (décalages exponentiels, E3) |
| M4 | Ordre uniforme des horaires | c_X(R) ≥ Σ_u 1/(1 + \|B(d_u, R − 1)\|) | C (E2) |
| M5 | Motif interdit par l’inégalité triangulaire | Avec les seules distances propres ≥ 3R − 2 : c_X ≥ √(\|U\|/2) − ¼ ; à distance propre R, des cliques de rang 1 | A (théorème 1) |
| M6 | Expansion | A : laplacien du multigraphe des triangles de clauses, γ₀(n − p)/6 clauses coupées. B : lemme de mélange sur le graphe d’incidence, accord ≤ M(2/r + σ₂/3). C : inégalité de Poincaré coordonnée par coordonnée sur le graphe des variables | A, B, C |
| M7 | Majoration | A : horaires tirés au hasard, Hoeffding, h ≤ 6n/D. B : variables en tourniquet, clauses gloutonnes, h ≤ 18,02·n/D, constante 3,989 | A, B |
| M8 | Sous-code glouton | Au-delà de R ≈ sQ/4 : ½·#{étiquettes dont les deux horaires sont dans un code de distance ≥ R} | B (L12′) |

## Écarts à régler par le rédacteur

1. **Lecture de la question 1.** A lit « ne dépendre que de R et des distances » comme une borne fonction du seul profil des distances propres, et montre ses limites (théorème 1, iv et v). B et C donnent la borne additive. Les deux sont justes et compatibles : la somme est petite quand les distances sont proches de R. Donner la borne additive comme réponse, et les exemples de A comme limite.
2. **Deux tirages pour M1.** C tire des moitiés équilibrées ; B des parties indépendantes, et montre que le tirage équilibré n’améliore pas toujours (r = 2, m = 2, R = 1 : 1/4 contre 5/16). Énoncer les deux bornes ; ne pas affirmer que l’une domine l’autre pour r ≥ 3 (calculé seulement pour m ≤ 30).
3. **Deux preuves de M3.** B : N^{−8(R−1)/⌈sQ⌉}, plage R − 1 ≤ ⌈sQ⌉/4. C : (2N)^{−8(R−1)/(sQ)}, plage R − 1 ≤ sQ/8. En garder une comme preuve principale, vérifier l’autre comme recoupement, et unifier la notation du seuil (⌈sQ⌉ contre sQ).
4. **Trois familles.** A et B : graphe d’incidence biparti (3, 3)-régulier, clauses de trois variables, avec la deuxième valeur singulière comme hypothèse (Brito 2022, énoncé lu par le bibliothécaire). C : clauses de deux variables sur un graphe 3-régulier (Friedman, de mémoire). Prendre la première comme famille principale ; dire que la seconde donne la même conclusion.
5. **Constantes d’expansion.** A : γ₀ = 9 − σ₂², seuil s = γ₀/72, au moins γ₀n/24 occurrences éloignées, pour r ≥ 4. B : θ = 1 − λ₀/3, seuil θ/4, au moins θM/4 occurrences, pour r ≥ 4/θ. Vérifier les deux et choisir.
6. **Majoration.** B a raison : dans le modèle libre, h n’est pas donné, il faut construire les horaires. Les deux constructions (M7) conviennent ; en démontrer une en entier, et vérifier que la preuve du théorème 15 du cycle 89 n’emploie pas 12·D² ≤ M au-delà de ce que la construction fournit.
7. **Forme exacte des théorèmes cités.** B demande une garantie par couple ordonné, à une seule échelle, pour un ensemble de paires arbitraire, et note qu’un énoncé à demandes uniformes ne suffit que pour les produits. Le théorème 3.1 d’Arora 2008 et le théorème 3 de Chang 2024, relus par A, ont cette forme. Reprendre le tableau de vérification de A, sens de la paire compris.
8. **Statut des sources.** Arora 2008 est publié en revue mais n’y donne qu’une esquisse, avec renvoi à Lee 2005 (PDF, non ouvert). Chang 2024 est une prépublication, preuve non lue. Brito 2022 : énoncé lu, preuve non lue. Le dire dans chaque énoncé.
9. **Lecture de l’acquis par C.** C suppose que « ln(D/c) est d’ordre R²/Q » est un encadrement des deux côtés, et que le plancher peuplé vaut pour toute formule. Le premier point est vrai sur ℚ (cycle 89, théorème 12) ; le second est remplacé par la construction de M7.
10. **Termes de l’exposant.** B emploie E ≥ log₂(2Qr) ≥ 2 ; A l’ignore. Base 2|X| + 1 : minorée par 3 par tous. Arrondis de q : y > 3R/Q − 1/n chez A et B. Garder la plage de n explicite pour le plancher sans source (B : n ≥ 32·ln(2n)/(θ·ln ln(2n))).
11. **Base du logarithme** dans Arora 2008 : non précisée par la source ; A la traite par une majoration. Le dire.

## Idée de C

C part de l’énoncé seul et propose quatre choses.

- **Un lemme plus large.** Pour toute fonction ψ des horaires, les étiquettes u telles que dist(a_u, d_u) ≥ R et ψ(a_u) < ψ(y) pour tout horaire y à distance ≤ R − 1 de d_u forment un ensemble sans cycle. Le potentiel lipschitzien en est un cas particulier. Ce lemme permet d’employer un simple rang (un ordre des morceaux d’une partition) à la place d’un potentiel.
- **Une borne sans source par partition aléatoire.** Décalages exponentiels, morceaux de petit diamètre, boule gardée entière avec probabilité e^{−2λρ}, puis ordre aléatoire des morceaux. D’où c_X(R) ≥ ¼·F_s·(2N)^{−8(R−1)/(sQ)}, et un plancher (λ/192)·n·(log₂ log₂ n)²/log₂ n. B obtient la même borne, séparément, par une autre partition.
- **Une borne locale** par ordre uniforme (M4), exacte sur les codes de distance ≥ R.
- **Une conjecture** : la forme quadratique N^{−C((R−1)/(sQ))²}, qui donnerait n·(log log n)^{3/2}/√log n. C’est exactement ce que le bibliothécaire a tiré de Chang 2024, que C ne pouvait pas connaître.

Le bibliothécaire n’avait ni la partition aléatoire ni la borne locale. La seconde recherche retrouve l’outil dans la littérature : la partition de C est celle de Miller 2013, celle de B est le lemme 3.1 de Mendel 2007, preuve comprise. Elle ne retrouve pas leur emploi pour un minrang ou un ensemble sans cycle. Elle précise la conjecture : sous forme de partition, la forme quadratique est fausse sur le cube de Hamming (déduction de l’agent, non relue) ; elle n’existe que sous la forme unilatérale des ensembles nuls aléatoires, celle de Chang 2024. Verdict de la seconde recherche : retrouvée par la bibliographie, pour l’outil seulement.

Usage retenu : le lemme élargi et la borne par partition entrent dans la démonstration.

## Piste retenue pour la démonstration

Le rédacteur démontre, dans cet ordre :

1. **Lemme de l’ensemble sans cycle élargi** (C, E0), et le potentiel comme cas particulier.
2. **Question 1.** La borne additive, avec les deux tirages ; la queue explicite et sa plage ; la monotonie et la forme agrégée ; la forme « 1/12 dès que dist ≥ 8R² » ; la réponse à l’obligation O1 du cycle 89 ; la borne locale M4 ; les limites de A (cliques à distance propre R, borne en racine au-delà de 3R − 2).
3. **Question 2.**
   - (a) sans source : ¼·N^{−8(R−1)/⌈sQ⌉}·E_s, fraction constante jusqu’à R/Q ≍ s/ln N ;
   - (b) avec Arora 2008 [cité, publié] : fraction constante jusqu’à R/Q ≍ s/√log N ;
   - (c) avec Chang 2024 [cité, prépublication] : κ₀·N^{−(R/(βsQ))²}·E_s jusqu’à R/Q = βs/2 ;
   - (d) limites : le cube recopié (l’échelle 1/√log N et la forme N^{−Θ(t²)} sont les bonnes) ; le plafond de la moyenne aveugle ; les exemples de A au-delà de la plage ; le sous-code glouton.
4. **Question 3.** La famille ; le lemme de coupe ; les occurrences éloignées ; trois planchers (sans source, avec constantes ; avec Arora 2008 ; avec Chang 2024), chacun avec sa plage de n et ce dont il dépend ; la majoration par une construction ; la formule facile ; le cas d’un seul horaire de clause.
5. **Question 4.** L’écart restant, d’un facteur √(log log n) au mieux, et sa cause (la taille de l’alphabet imposée par l’équilibre, que les bornes ne voient pas) ; les constantes non chiffrées ; l’écart entre N^{−Θ(t)} et N^{−Θ(t²)} pour ce qui est démontré sans source.

L’expérience rejoue dans un seul programme les contrôles exacts des trois rapports.

## Décision de recherche

**Piste 1 · Plancher sans source (M3, M6, idée de C comprise).**

- *Si cette piste réussit, quelle décision de recherche changerons-nous ?* On saura, sans dépendre d’aucun théorème extérieur, que des horaires libres ne font pas descendre l’exposant sous n·(log log n)²/log n sur des formules expansives. La route « Accélérer 3-SAT » cessera de chercher un gain polynomial dans l’exposant par le choix des horaires.
- *Quel résultat nous ferait prendre une autre direction ?* Une erreur dans le lemme de protection de la partition ou dans le lemme de coupe, ou une famille d’horaires équilibrés dont le rang passe sous la borne sur un petit cas. Il faudrait alors rouvrir la question entière.

**Piste 2 · Plancher en 1/√log n par théorèmes cités (M2).**

- *Si elle réussit ?* La question C-510 est fermée à un facteur √(log log n) ou log log n près, selon la source : la ligne « Accélérer 3-SAT » du tableau dira que le plancher du schéma tient sans étiquettes toutes peuplées, et la route se tournera vers les schémas hors modèle.
- *Quel résultat nous ferait changer ?* Une relecture sur la source (Lee 2005, en PDF) qui montrerait une hypothèse non vérifiée par la distance de Hamming. Il ne resterait que la piste 1, et un gain d’un facteur allant jusqu’à √log n redeviendrait possible : cela ouvrirait un cycle sur la construction d’horaires « en arbre », la seconde question ouverte de C.

**Piste 3 · Borne par les distances et obligation O1 (M1).**

- *Si elle réussit ?* L’obligation O1 du cycle 89 est levée dans sa forme d’origine. Aucune décision de route n’en dépend : le cadrage a montré que cette forme ne décide pas du plancher.
- *Quel résultat nous ferait changer ?* Aucun pour la route. Un contre-exemple à l’identité de la moyenne invaliderait aussi le sondage du cadrage.

**Piste 4 · L’écart restant (taille de l’alphabet).** Non poursuivie dans ce cycle. *Question qui la jugerait* : pour des horaires de variables équilibrés, a-t-on une fraction N^{−O(t²/log r)} ? Si oui, l’ordre du cas peuplé serait exact pour les horaires libres aussi.

Ces réponses ne classent aucune piste par sa proximité avec P contre NP.

## Ce que le carnet savait déjà

Voir le [cadrage du 8 décembre](../../fiches/2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points.md) (quatre recherches par les mots, quatre par le sens) et le [dossier de littérature](../02_LITERATURE/CYC-0093-litterature.md). Le carnet avait la borne par moyenne (sondage du cadrage) et les déductions des dossiers G et H à partir des théorèmes de séparation. Il n’avait ni partition aléatoire, ni lemme de coupe pour les formules à trois occurrences, ni construction du choix peuplé dans le modèle libre. Les requêtes faites avec les mots de C (« partition aléatoire à décalages exponentiels », « décomposition à remplissage », « Caro–Wei ») ne rendent aucune fiche pertinente.
