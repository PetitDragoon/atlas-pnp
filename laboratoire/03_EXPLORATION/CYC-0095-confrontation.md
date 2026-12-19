# CYC-0095 · Confrontation des trois explorations

Auteur : direction, 10 décembre 2026. Les trois rapports ([A](CYC-0095-A.md), [B](CYC-0095-B.md), [C](CYC-0095-C.md)) ont été ouverts ensemble, après le dépôt du dernier. A avait l’énoncé et la littérature ; B l’énoncé et la carte ; C l’énoncé seul, sans carnet ni réseau. La [seconde recherche](../02_LITERATURE/CYC-0095-recherche-c.md) a été faite avec les mots de C avant ce dépôt.

## Questions et réponses

**Les trois explorations s’accordent-elles ?** Sur quatre points, oui. La borne d’absorption à d lignes vaut ⌊kR/(k − d)⌋ points. Un plancher en √n se démontre sans source. Le schéma par horaires est un schéma du modèle, avec moins de lignes que le compte du manuscrit. Les planchers des cycles 89 et 93 ne se transportent pas tels quels. Elles divergent sur le point principal : B démontre un plancher en n^{2/3} pour tout schéma, A et C disent ne pas savoir dépasser √n.

**Qu’apporte chacune que les autres n’ont pas ?** B donne le plancher général en n^{2/3}, par une famille d’occurrences tirée au hasard et un comptage du rang par blocs, et douze petits cas certifiés. A montre qu’un modèle affaibli coûte 2^{√n}, ce qui dit quelle information un plancher supérieur doit employer, et calcule exactement une famille d’instances où le modèle fait mieux que le schéma par horaires. C isole la classe des schémas statiques, qui contient le schéma par horaires, et lui donne un plancher en n^{2/3} par un autre mécanisme.

**Quelle piste est retenue pour la démonstration ?** Le plancher général en n^{2/3}, à vérifier en priorité ; l’absorption à plusieurs lignes ; la place du schéma par horaires dans le modèle ; les petits cas ; l’obstacle qui reste entre n^{2/3} et n/√log n.

## Prémisses communes

1. **Chute de rang.** Si une matrice carrée de polynômes a un déterminant non nul et un rang ρ en t, alors (T − t)^{k−ρ} divise son déterminant. Les trois le démontrent directement.
2. **Matrice d’une famille.** Pour k occurrences de variables distinctes, la matrice de leurs coefficients sur ces variables vaut I en 0 ; son déterminant est non nul, de degré ≤ kR.
3. **Rang par blocs.** Les trois obtiennent la même forme, plus fine que celle de la carte : rang N_F(t) ≤ Σ_h min(m_h, d_h + b_h), où m_h compte les variables de la famille dans le groupe h, d_h = dim 𝓡_{t,h}, et b_h les occurrences de la famille dont la clause est affectée à h.
4. **Absorption à d lignes.** Au plus ⌊kR/(k − d)⌋ points ; k = 2, d = 1 redonne les 2R points de la source. Version avec la récupération : un produit de déterminants de familles disjointes généralise le lemme 6.2.
5. **Plancher en √n sans source**, par le lemme 6.2 et la coupe : A (√(cn/2)), B (√(2θn/3) − 1), C (√(θn)/2).
6. **Le schéma par horaires est dans le modèle**, de degré ≤ R − 1, avec ρ_t ≤ Σ_g min(h·c, |S_{t,g}|) ≤ min(r·h·c, n).
7. **Les planchers des cycles 89 et 93 portent sur le compte r·h·c**, pas sur ρ_t : ils ne minorent pas E_DL tels quels.
8. **Des groupes fixes coûtent 2^{Ω(n)}** (A, proposition 19 ; C, E4).
9. **La majoration passe au modèle** : E_DL(F) ≤ 4·n·(log₂ log₂ n)²/√(log₂ n).

## Mécanismes distincts

| | Mécanisme | Ce qu’il donne | Qui |
|---|---|---|---|
| M1 | Famille aléatoire (chaque variable gardée avec probabilité π, une occurrence tirée), rang par blocs, écart moyen absolu d’une somme de variables indépendantes, puis un point où l’ordre de Taylor domine | E_DL(F) ≥ min(⌊n/2⌋, 3θn/128 − 1, θ·n^{2/3}/29,1 − 1) pour tout schéma sur 𝓕(λ₀) | B (théorème 10) |
| M2 | Profil qui arrête M1 : groupes de taille n^{2/3}, √(2s·ln N) lignes par groupe | L’argument par familles aléatoires ne dépasse pas n^{2/3} à des logarithmes près | B (L11) |
| M3 | Modèle affaibli : seuls les coefficients propres sont des polynômes | Toute formule y a un schéma de coût 2^{⌈√n⌉} ; un plancher au-delà de √n doit employer les coefficients croisés | A (proposition 10, théorème 11) |
| M4 | Schémas statiques et lemme de rang des matrices creuses | 2^{Ω((θ²n²)^{1/3})} pour les schémas statiques, dont le schéma par horaires, au sens du modèle | C (E5, E6) |
| M5 | Planchers par classe | Une ligne par groupe : 2^{Ω(θ√(n log n))} ; peu de partages distincts : plancher en fonction de leur nombre | C (E3, E4) |
| M6 | La borne d’absorption est atteinte, par une vraie absorption | Matrices U·diag(A_i)·U⁻¹ ; ⌊kR/(k − d)⌋ points sans perte de variable | A (proposition 4), B (L8) |
| M7 | Instances exactes à un groupe | min max_t ρ_t = ⌈k(Q − R)/Q⌉, contre k pour le schéma par horaires ; motifs d’appartenance variables : minorant atteint sur 68 instances | A (propositions 16, 17) |
| M8 | Douze petites instances, minorant par famille ou certificat dual, majorant par témoin exact | Minimum certifié dix fois, encadré deux fois ; strictement sous le schéma par horaires dans dix cas | B (L18 à L20) |
| M9 | Critère linéaire et dual ; schémas « par perte » ; une ligne somme par groupe | Conditions nécessaires et suffisantes dans ces classes | A (lemme 7, proposition 20), B (L17, lemme P, L22) |
| M10 | Largeur d’arbre linéaire sur 𝓕(λ₀) | tw + 1 ≥ c·n, avec trois constantes différentes | A, B, bibliothécaire |

## Écarts à régler par le rédacteur

1. **Le plancher en n^{2/3} (M1) contre « on ne sait pas dépasser √n » (A, C).** C’est l’écart principal. A et C n’affirment pas que √n est optimal : A montre que les arguments à un point s’arrêtent là, C qu’un comptage moyen de mineurs reste compatible avec √n. Le théorème de B emploie autre chose : les fluctuations, groupe par groupe, du nombre de variables d’une famille aléatoire moins le nombre de ses clauses, et la somme sur tous les points. La direction a relu les huit étapes sans y trouver d’erreur ; ce n’est pas une vérification. Le rédacteur le redémontre en entier, étape par étape, et vérifie en particulier : l’indépendance de X_h et Y_h ; l’identité Σ_h E Z_h = −ρ_t ; la minoration de l’écart moyen ; le choix de π indépendant du point ; les trois cas de la fin et leurs constantes ; l’emploi de Σ_t (q_t + 1) ≥ MR + 1.
2. **Conséquence pour la conception de la section 9 de la source.** B conclut qu’elle est impossible sur 𝓕(λ₀) ; A écrit qu’aucun de ses arguments ne l’exclut ; C conjecture des schémas en 2^{o(n^{2/3})}. Si M1 tient, la conjecture de C est réfutée pour l’ordre √n, et l’obstacle se déplace entre n^{2/3} et n/√log n.
3. **Rang par blocs.** La carte donnait la forme grossière (mauvais + ρ_t(F)). Les trois donnent la forme fine ; B montre que c’est elle qui porte M1. Énoncer la forme fine.
4. **« Absorber ».** A distingue « logée », « absorbée », « absorbée ensemble ». B et C énoncent la borne sur le logement. Reprendre les définitions de A ; dire que la borne vaut pour le logement et compte aussi les pertes de variable.
5. **Constantes du plancher en √n et de la largeur d’arbre.** Trois preuves, trois constantes. En garder une, vérifier les autres comme recoupement. Le plancher en √n n’est plus le résultat principal si M1 tient.
6. **Schémas statiques (M4).** Vérifier la définition de C, que le schéma par horaires la satisfait (y compris quand une variable a deux étiquettes dans une même copie, cas signalé par A et par le bibliothécaire), et la preuve du plancher. Si M1 tient, M4 devient un recoupement sur cette classe.
7. **Le nombre c.** L’énoncé pose c = rang(I − M₀) ; le manuscrit compte des vecteurs de base mesurés, donc c ≥ rang(I − M₀). Le dire, et travailler avec le rang.
8. **Maximum ou somme** dans la question 4 : traiter max_t ρ_t, qui est celui du coût ; donner la somme quand elle est calculée (A la donne).
9. **Petits cas.** A et B ont deux listes d’instances et deux méthodes. Les réunir dans un seul tableau, avec pour chaque instance : minimum certifié ou encadré, valeur du schéma par horaires, et ce qui fait la différence (pertes de variable à des points différents, lignes propres à chaque point).
10. **Ce que les petits cas disent à grande échelle.** Dans la famille de A, le gain est un facteur (Q − R)/Q : il disparaît quand R ≪ Q. Ne pas présenter les petits cas comme l’indice d’un gain asymptotique.
11. **Modèle affaibli (M3) et profil (M2).** Deux façons de dire ce qui arrête un argument. Les énoncer toutes deux : M3 pour les arguments à un point, M2 pour les familles aléatoires.

## Idée de C

C part de l’énoncé seul et propose trois choses que les autres n’ont pas.

- **Les schémas statiques.** Un schéma est statique si le coefficient d’une forme sur une variable prend la même valeur en tous les points où cette variable est hors du groupe de la clause. Le schéma par horaires l’est. Pour un tel schéma, C obtient 2^{Ω((θ²n²)^{1/3})} par un lemme de rang des matrices creuses.
- **Des planchers par classe** : une ligne par groupe, peu de partages distincts.
- **Un dénombrement** qui montre que les comptes de racines de mineurs, pris en moyenne, restent compatibles avec √n pour deux lignes par groupe ; et une conjecture, que des schémas non statiques coûtent 2^{o(n^{2/3})}.

La seconde recherche trouve l’outil de C déjà dans le carnet (lemme 3 de Golovnev 2018, relevé par le dossier H du 8 décembre), pas la classe statique ni son emploi. Verdict : déjà dans le carnet, pour l’outil seulement.

Usage retenu : en partie. Le plancher des schémas statiques entre dans la démonstration comme recoupement indépendant sur la classe qui contient le schéma par horaires, avec les planchers par classe. Le plancher général retenu est celui de B. La conjecture de C sera confrontée au théorème de B.

## Piste retenue pour la démonstration

Le rédacteur démontre, dans cet ordre :

1. **Chute de rang, matrice d’une famille, rang par blocs** (forme fine).
2. **Question 1.** L’inégalité des familles ; la version avec la récupération ; l’absorption à d lignes en ⌊kR/(k − d)⌋ points, avec les définitions de A ; le cas des occurrences d’une même variable ; la borne atteinte par une vraie absorption.
3. **Question 2.** Le plancher en √n sans source (une preuve, les autres en recoupement) ; **le plancher en n^{2/3}** (M1), étape par étape ; ce qui arrête chaque argument (M2, M3) ; les planchers par classe (groupes fixes, une ligne par groupe, schémas statiques) ; la majoration.
4. **Question 3.** Les formes du schéma par horaires en coordonnées de variables ; la condition (3) ; ρ_t et sa comparaison à r·h·c ; pourquoi les planchers acquis ne passent pas ; ce qui vaut à leur place (le plancher général, et celui des schémas statiques).
5. **Question 4.** Le critère linéaire ; la méthode de certification ; le tableau réuni des petits cas.
6. **Question 5.** Ce qui est exclu (la conception en √n, si M1 tient ; les groupes fixes ; une ligne somme par groupe sous condition) ; ce qui reste ouvert : l’intervalle entre n^{2/3} et n·(log log n)²/√log n, et la question de rigidité qui le porte.

L’expérience rejoue dans un seul programme les contrôles exacts des trois rapports.

## Décision de recherche

**Piste 1 · Plancher général en n^{2/3} (M1).**

- *Si cette piste réussit, quelle décision de recherche changerons-nous ?* Le plancher publié de Dias et Lima passe de √n à n^{2/3} sur les formules expansives, et la conception hypothétique de leur section 9 est exclue. La route ne cherchera plus de schéma en 2^{Õ(√n)} dans ce modèle. La question de la route devient : la vraie valeur est-elle n^{2/3} ou n/√log n ?
- *Quel résultat nous ferait prendre une autre direction ?* Une erreur dans la preuve, trouvée par le rédacteur, le contradicteur ou l’auditeur. On reviendrait à √n, et la construction d’un schéma en √n redeviendrait une piste ouverte.

**Piste 2 · Absorption à plusieurs lignes (question 1).**

- *Si elle réussit ?* Le point que les auteurs disaient ouvert est fermé dans sa forme littérale, borne atteinte comprise. Aucune décision de route n’en dépend seule : c’est l’outil de la piste 1.
- *Quel résultat nous ferait changer ?* Un schéma où une famille est logée plus souvent que la borne.

**Piste 3 · Le schéma par horaires dans le modèle (questions 3 et 4).**

- *Si elle réussit ?* Le carnet dira que les planchers des cycles 89 et 93 portent sur le compte de lignes du manuscrit, pas sur le coût du modèle publié, et que dans ce modèle le schéma par horaires a un plancher en n^{2/3} seulement. Les fiches des deux cycles recevront une correction.
- *Quel résultat nous ferait changer ?* Un minorant de ρ_t du schéma par horaires proportionnel à r·h·c : les planchers acquis passeraient alors au modèle.

**Piste 4 · Entre n^{2/3} et n/√log n (question 5).** Non tranchée dans ce cycle. *Question qui la jugerait* : existe-t-il un schéma du modèle qui suit le profil de M2 (groupes de taille n^{2/3}, de l’ordre de √(s·log) lignes par groupe), ou un argument qui emploie que les espaces de mesure sont les mêmes pour toutes les familles ? La première réponse ouvrirait un cycle de construction, donc une piste de gain ; la seconde un cycle de plancher.

Ces réponses ne classent aucune piste par sa proximité avec P contre NP.

## Ce que le carnet savait déjà

Voir le [cadrage du 9 décembre](../../fiches/2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n.md) (quatre recherches par les mots, quatre par le sens) et le [dossier de littérature](../02_LITERATURE/CYC-0095-litterature.md). Le carnet avait l’inégalité de chute de rang sous sa forme grossière, et la croyait limitée à √n. Il n’avait ni le rang par blocs, ni la famille aléatoire, ni la classe des schémas statiques, ni aucun calcul exact de petits cas. Les requêtes faites avec les mots de C (« schéma statique », « Turán rang matrice diagonale non nulle ») ne rendent que le lemme de rang relevé le 8 décembre.
