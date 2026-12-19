<!-- CYC-0084, contradicteur. 4 décembre 2026, Claude Opus 5.5 (claude-opus-5-5), contexte neuf, distinct du rédacteur, des explorateurs, du bibliothécaire et de la direction. Pièces lues : énoncé (01_PROBLEM/cycle-0084/spec.md), démonstration (05_PROOFS/DRAFTS/CYC-0084.md), énoncé de CYC-0011, critique et réponse de CYC-0011 (05_PROOFS/CRITICISM/CYC-0011.md, CYC-0011-reponse.md), registre pour C-090, C-128, C-129, C-133 ; page ar5iv d'arXiv:1101.3507 (Petridis 2012, énoncés 1.1, 1.2, 1.3 et proposition 2.1). Non lus : explorations A, B, C, carte et confrontation de CYC-0084, dossier de littérature, seconde recherche, 07_EXPERIMENTS (expérience du cycle et son rapport), notes-direction.md, memoire/evaluation/, fiche du blocage citée par l'énoncé, dossier Médias. Aucune opération git. Programmes du contradicteur (bibliothèque standard) dans le bloc-notes de session : bornes.py, fenetre.py, beta_sup.py, petits.py. -->

# CYC-0084 · Rapport du contradicteur

## Questions et réponses

**La démonstration tient-elle ?** Oui pour le cœur. Les théorèmes 1 et 2, les lemmes 1 à 12, le théorème A et le théorème B sont justes. Je n'ai trouvé ni implication inversée, ni erreur de constante, ni lemme faux. J'ai recalculé indépendamment tous les nombres des tables, et ils concordent.

**Qu'est-ce qui est en trop ?** La portée. Le document affirme que la borne passe sous 1/4 dès la première longueur admissible, pour tout c ≥ 1 et tout β ∈ (0, 1). C'est démontré pour β ≤ 14/15, pas au-delà. Pour (c, β) = (1, 999/1000), aucune des cinq bornes du cycle ne décide les longueurs 22 à 29, qui sont pourtant admissibles. Le seuil 1/4 n'est pas non plus celui qui commande la conclusion sur les deux règles de C-133. Ces deux points sont à corriger. Aucun n'est bloquant.

**Qu'est-ce qui se transporte ?** θₙ → 0 se transporte à toute base complète finie, sans constantes gratuites, sans sortie sur fil, et à tout écart d tel que d/n → ∞. Il ne se transporte ni à une base monotone, ni à un écart d < n. La loi uniforme sur Eₘ ne sert pas au théorème. Elle sert seulement au lien avec C-129 et C-133.

## Ce que j'ai contrôlé, et comment

- **Lecture ligne à ligne.** Lemme 1 : récurrence, identité d'entropie, H(x) ≥ 2x sur [0, ½], cas s₁ = 0. Lemme 2 : portes à littéraux de B₂, n − 1 portes pour le minterme et un XOR, valable quand la sortie est une source. Propositions 3 et 3 bis : comptage des degrés et des arêtes du bord. Lemme 4 : d = n²(n−1)/2 = n·p. Théorème 1 : bornes des indices, j ≥ m − d + n ≥ n, et monotonie Eⱼ ⊆ Eₘ. Lemme 6 : l'argument d'acyclicité couvre aussi le cas w = g, c'est-à-dire h → g. Lemme 8 : la complétion reste dans W, les m! étiquetages donnent des descriptions distinctes, et des fonctions distinctes ont des descriptions disjointes. Lemme 9 : q(n+1)/q(n) ≤ (1 + 1/n)³, puis le seuil n*. Théorème 2, point 2. Théorème B : chaque majoration terme à terme. Lemmes 11 et 12 : le rapport τₖ₊₁/τₖ ≥ 1 équivaut bien à k + 1 ≤ H, puisque H < N. Corollaires A1 et A2.
- **Source extérieure.** Sur la page ar5iv d'arXiv:1101.3507 (Petridis 2012), le théorème 1.1 vaut dans un groupe abélien, pour A et B finis avec |A + B| ≤ α|A|. Il conclut à l'existence de X ⊆ A avec |X + hB| ≤ α^h·|X|. Le théorème 1.2 donne |kB − lB| ≤ α^(k+l)·|A| pourvu que k + l > 1. L'annexe A cite ces énoncés fidèlement (voir l'objection 5).
- **Recalcul indépendant** (`bornes.py`, `fenetre.py`, `beta_sup.py`). a est calculé en entiers exacts, par dichotomie sur (a·c·n)^q ≤ 2^(pn) avec β = p/q. Les majorants de log₂ θ sont en double précision. Pour (1, 1/4), (1, 1/2), (1, 3/4), (1, 9/10) et (1000, 1/4), je retrouve n₀, m, d et n₁, ainsi que les colonnes « (Lₙ/N)^p », « point 2 » et « meilleur h » au dixième près : −412 571,2, −412 218,2, −455 063,3 (h = 16) à n = 103. Je retrouve aussi l'inégalité entière du corollaire 3, 16·2¹⁰³ ≥ (103·(103³ + 210))⁴. Pour β = 1 et c = 1, sur n = 15 à 50, la plage non décidée est exactement 21 à 44. Pour β > 1, les premiers rangs sont 44, 144 et 93, sans trou jusqu'à n = 344.
- **Petites longueurs** (`petits.py`, code distinct de celui du cycle, que je n'ai pas lu). |Eⱼ| est exhaustif pour n = 2 et tout j, et pour n = 3 jusqu'à j = 3. On trouve [4, 16, 16, …] et [5, 38, 152, 232]. Les effectifs 38 et 152 concordent avec les calibrations de CYC-0011. Sur ce domaine, les lemmes 1, 2 et 8, la proposition 3 et le théorème 1 (n = 2, m ≥ d = 2) n'échouent jamais. Ce contrôle est peu informatif : à ces tailles, la borne du théorème 1 vaut 1. Le régime où elle mord, log₂|Eₘ| ≪ N, commence bien au-delà de toute énumération.

## Objections

### 1. La borne passe sous 1/4 « dès la première longueur admissible pour tout (c, β) » : non démontré pour β proche de 1 — à corriger

**Lieu.** Les « Questions et réponses » : « La garantie θₙ(1 − o(1)) de C-133 passe sous 1/4 à toute longueur admissible ». Le § 4, « Ce qui tombe », C-133 : « passe sous 1/4 dès la première longueur admissible et tend vers zéro, pour tout c ≥ 1 et tout β ∈ (0, 1) ».

**Argument.** Le théorème 2 donne θₙ → 0 pour chaque couple, ce qui est juste. Il ne donne pas θₙ < 1/4 à chaque longueur admissible. La table du § 1 ne couvre que cinq couples, tous avec β ≤ 9/10. Voici un témoin, calculé en flottants avec une marge de plusieurs bits ; la seule approximation est le balayage de h par pas d'au plus h*/300. Pour (c, β) = (1, 999/1000), toutes les longueurs n ≥ 15 sont admissibles, mais aucune des cinq bornes du document ne donne log₂ θₙ < −2 pour n = 22 à 29. Les cinq bornes sont (Lₙ/N)^p, la forme du point 2, (Λ′/N)^p, le pas renforcé (Λ′/(2N − Λ′))^p et l'annexe A au meilleur h.

| n | m | d | (Lₙ/N)^p | point 2 | (Λ′/N)^p | pas renforcé | annexe A |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 22 | 187 741 | 5 082 | +186,0 | +202,7 | +9,1 | +18,5 | −0,8 |
| 25 | 1 319 093 | 7 500 | +243,6 | +262,6 | +5,7 | +11,4 | +4,3 |
| 28 | 9 402 680 | 10 584 | +309,2 | +330,4 | +1,1 | +2,2 | +0,7 |
| 29 | 18 144 344 | 11 774 | +332,8 | +354,8 | −0,7 | −1,3 | −1,5 |

(majorants de log₂ θₙ ; le seuil 1/4 correspond à −2.) À β = 1, la plage non décidée est 21 à 44, et le document le dit. Quand β tend vers 1, la plage non décidée doit se rapprocher de celle-là. La phrase générale est donc fausse en tant qu'énoncé démontré. Sur θₙ lui-même, on ne sait rien : seules les bornes échouent.

**Ce qui est démontré à la place.** C'est le point 2 avec o_n ≤ 0 et log₂(2β/c) ≤ 1 + log₂ β :
- si β ≤ 1/2, log₂ θₙ ≤ −p(1−β)n ≤ −787 à toute longueur admissible ;
- si β ≤ 14/15 et n ≥ 1/(1−β), le crochet du point 2 est au moins −log₂ β ≥ 0,099, donc log₂ θₙ ≤ −10. Or n ≥ 15 ≥ 1/(1−β) dès que β ≤ 14/15 : toute longueur admissible est décidée ;
- pour tout β < 1, toute longueur admissible n ≥ 2/(1−β) est décidée, avec log₂ θₙ ≤ −p ≤ −105.

La plage C-090 (β ≤ 1/4) est donc entièrement couverte, avec des marges énormes. C'est elle qui compte pour la portée.

**Ce qui la lèverait.** Remplacer les deux phrases par l'énoncé ci-dessus : toute longueur admissible pour β ≤ 14/15, toute longueur admissible n ≥ 2/(1−β) en général. Mentionner la plage non décidée pour β proche de 1, par exemple 22 à 29 pour (1, 999/1000), et la faire contrôler par l'expérience.

### 2. Le seuil 1/4 n'est pas celui qui commande les deux règles de C-133 — à corriger

**Lieu.** Le § 4, « Ce qui tombe », C-133 : « La condition de réexamen […] est remplie, avec une réponse négative : C-133 ne peut pas témoigner d'un dépassement du seuil ». Le même passage écrit la garantie θₙ(1 − εₙ), alors que εₙ désigne déjà une autre quantité au théorème 2.

**Argument.** Notons Q la règle quadratique et K la règle cubique prolongées, et r_Q, r_K leurs masses de rejet sous ν. D'après C-133, sous les profils uniformes chaque règle accepte avec probabilité o(1). Sous η, les coefficients quadratiques sont uniformes et indépendants (critique de CYC-0011), donc Pr_η[Q] = o(1). K est invariante par le masque, donc Pr_η[K] = 1 − r_K. On en tire B ≥ 1 − r_Q − o(1) et R ≥ 1 − r_K − o(1). Ces deux règles témoignent de Bₙ + Rₙ > 1/4 dès que r_Q + r_K < 7/4 − o(1). Elles échouent à coup sûr dès que la masse rejetée en commun dépasse 7/8 + o(1). La comparaison « masse commune contre 1/4 » ne décide donc rien sur ces deux règles. Les seuils pertinents sont 7/8, pour la masse commune minorée par C-133, et 7/4, pour la somme r_Q + r_K. Surtout, une minoration de rejet ne peut jamais servir à réfuter C-090 : il faudrait majorer r_Q + r_K sur une queue de longueurs. Comme θₙ → 0, la conclusion du document survit pour tout seuil fixe > 0. Seule la justification et le sens de « dépassement » sont à reprendre.

**Ce qui la lèverait.** Écrire que la minoration θₙ(1 − o(1)) devient vide face à tout seuil fixe, en particulier face aux seuils 1/4 et 7/8. Rappeler que, même non vide, elle n'aurait pu qu'affaiblir les deux règles, jamais réfuter C-090. Renommer le o(1) de C-133 pour éviter la collision avec εₙ.

### 3. « 1 − 2^(−Θ(n³)) » pour C-129 suppose un minorant de θₙ que le document n'a pas — à corriger

**Lieu.** Le § 4, C-129 : « Le majorant 1 − θₙ […] vaut 1 − 2^(−Θ(n³)) pour β < 1 : il est vide ».

**Argument.** Le Θ exige θₙ ≥ 2^(−O(n³)). Le document dit lui-même, plus bas, qu'aucun minorant n'est établi. On sait seulement log₂(1/θₙ) ≤ log₂|Eₘ| ≤ Lₙ = 2^(βn + O(log n)). De plus, 1 − θₙ < 1 strictement : le majorant n'est pas vide, il devient asymptotiquement trivial.

**Ce qui la lèverait.** Écrire « au moins 1 − 2^(−Ω(n³)), donc asymptotiquement sans contenu au-delà de la borne triviale 1 ».

### 4. Hypothèses implicites du lemme 6 et du lemme 8 — remarque

- Le lemme 8 invoque le lemme 6 pour tout s = C(F) ≤ m, mais le lemme 6 suppose s ≥ 1. Le cas s = 0 (F source) est immédiat, puisque les sources sont deux à deux distinctes. Il faut le dire.
- Le lemme 6 (i) rebranche la sortie sur une source quand la porte g est la sortie. Il emploie donc la **sortie sur fil gratuite**. Sans cette convention, il est faux pour F ∈ {0, 1, x₁, …, xₙ}, dont un circuit minimal a une porte calculant une source. Le lemme 8 se répare au prix d'un facteur négligeable. À déclarer dans la liste des hypothèses employées.

### 5. Annexe A : la non-vacuité de X — remarque

Sur ar5iv, l'énoncé du théorème 1.1 de Petridis 2012 ne dit pas que X est non vide. Pris à la lettre, il est vide de sens, puisque X = ∅ le vérifie. Le document le voit et passe par le théorème 1.2 avec k = h ≥ 2 et l = 0. Ce choix suppose la convention 0B = {0}. L'énoncé lu fixe seulement k + l > 1, sans préciser k, l ≥ 0 entiers. C'est la lecture standard, et le contournement est correct. Le cas h = 1 est traité à part, et c'est juste. La référence de revue (*Combinatorica* 32(6), 721–733) n'apparaît pas sur la page ar5iv : je ne l'ai pas vérifiée.

### 6. Le rang des constantes de l'annexe A repose sur une inférence — remarque

La constante (ln 2)·β/c du « meilleur h » s'appuie sur l'expression de ηₙ, marquée [Inférence]. Le tableau « Constantes comparées » la range pourtant au même niveau que les constantes démontrées. Il faut la marquer [Inférence] dans le tableau, ou rédiger ηₙ. Les valeurs numériques de la colonne « meilleur h » ne sont pas en cause : elles sont calculées directement.

### 7. Premier n sous forme close — remarque

R2 demande « le premier n à partir duquel il s'applique ». Le document le calcule pour cinq couples et donne un critère implicite (lemme 9). Une forme close suffisante découle du lemme 9 : comme n³/2 + n + 2 ≤ n³ pour n ≥ 2, on a m ≥ d pour tout n ≥ max(n*, n₂), où n₂ est le plus petit entier avec βn₂ ≥ log₂ c + 4·log₂ n₂. Combinée à l'objection 1, elle donne le premier n où θₙ < 1/4 est garanti, pour tout couple.

### 8. Frontière β = 1 et hypothèse c ≥ 1 — remarque

« La frontière est donc β = 1 » n'est vrai qu'avec c ≥ 1. Pour β = 1 et c < 1, m − d ≈ 2ⁿ/(cn) dépasse à terme la borne de Lupanov 1958, (1 + O(log n/n))·2ⁿ/n, donc θₙ = 1 à terme. [Inférence : la borne est rapportée par Jukna 2012, et je ne l'ai pas relue.] Hors énoncé, mais la phrase doit garder sa qualification.

## Hypothèses de la construction : usage, retrait, transport

| Hypothèse | Utilisée où | Retrait éprouvé | Ce qui se transporte |
|---|---|---|---|
| Base B₂ complète (seize portes binaires) | Lemme 2 : ET à littéraux et XOR, à une porte chacun ; lemme 7 : facteur 16 ; lemme 8 : W stable par ∧ et ⊕ ⇒ tout | **Autre base complète finie** 𝔅, par exemple {∧, ∨, ¬} avec négations comptées, ou {NAND} : changer une valeur coûte au plus κ_𝔅·n portes (minterme et XOR simulés à coût constant), et la clôture des sources reste l'ensemble de toutes les fonctions | **Se transporte** : θₙ ≤ (log₂|Eₘ|/N)^⌊d/(κ_𝔅 n)⌋ et le comptage avec \|𝔅\| au lieu de 16, d'où log₂ θₙ ≤ −Ω(n³) pour β < 1. Constantes et premier n à refaire. |
| | | **Base monotone** {∧, ∨} | **Ne se transporte pas.** Eⱼ ne contient que des fonctions monotones, et le lemme 2 est faux : changer une valeur sort en général de la classe. La proposition 3 tombe. C-129 elle-même n'a plus de sens, car on ne peut pas ajouter un monôme par XOR. Étape ouverte : il faudrait une isopérimétrie dans le treillis des fonctions monotones. |
| Constantes 0 et 1 gratuites | Lemmes 7 et 8 : T = n + 2 + m ; lemme 8 : 0, 1 ∈ W | Constantes payantes ou absentes | **Se transporte.** Le lemme 2 n'en use pas. Dans B₂, les constantes s'obtiennent d'une porte, et la clôture de {x₁, …, xₙ} par B₂ contient déjà tout. T change de 2. |
| Sortie sur fil gratuite | E₀ ; lemme 6 (i), quand la sortie est la porte supprimée (objection 4) | Sortie obligatoirement sur une porte | **Se transporte.** Le lemme 2 et le théorème 1 sont intacts, et Eⱼ ne bouge que d'une porte sur les n + 2 sources. Le lemme 6 demande la correction de l'objection 4. |
| d = 2p + 3·binom(n,3) | Uniquement par d = n·p (lemme 4), qui fixe le nombre de pas | **Écart d quelconque** | **Se transporte sous la forme** θ(d) ≤ (log₂|Eₘ|/N)^⌊d/n⌋, par monotonie de Eⱼ. Donc θ → 0 dès que d ≥ n pour β < 1, et plus vite si d/n → ∞. **Pour d < n, rien** : étape ouverte. Chow 2011 annonce un facteur constant par O(n) portes, mais sans constante explicite, d'après le document. Pour C-128 (d = 2p), on obtient l'exposant n − 1, comme le dit le document. |
| Écart à coût exact n par point | Lemme 2 (coût du minterme et du XOR) | Coût n − 1 mesuré aux petites longueurs | Améliore seulement l'exposant, ⌊d/(n−1)⌋ ≥ p. Rien d'essentiel. |
| Loi uniforme sur les fonctions distinctes de Eₘ | **Aucune part** dans les théorèmes 1, 2, A et B : θₙ est un rapport de cardinaux | **Autre loi**, par exemple pondérée par le nombre de circuits de taille m | Le théorème sur θₙ **se transporte tel quel**, puisqu'il ne dépend d'aucune loi. Le **lien avec C-129 et C-133 ne se transporte pas** : la domination par injection des translations donne alors une autre constante, un rapport de nombres de descriptions de tailles m − d et m, que θₙ ne commande pas. Étape non écrite. |
| c ≥ 1, β ∈ (0, 1) | Lemme 5 (n ≥ 15) ; o_n ≤ 0 (cn ≥ 8) | c ∈ (0, 1) ; β = 1 ; β > 1 | c < 1, β < 1 : **se transporte**, θₙ → 0. Le théorème 1 n'en dépend pas, o_n → 0, et seuls le premier n et le signe de o_n aux petits n changent. β = 1 : théorème B, seulement si c ≥ 1. β = 1 et c < 1 : θₙ = 1 à terme (objection 8, inférence). β > 1 : θₙ = 1 à terme (lemme D, recalculé). |
| Seuil 1/4 de la portée | § 4, C-133 | Seuils 7/8 et 7/4 (objection 2) | La conclusion « garantie vide » **se transporte à tout seuil fixe > 0**, puisque θₙ → 0. |

## Verdict

Les théorèmes 1 et 2 sont **validés** : θₙ ≤ (log₂|Eₘ|/N)^binom(n,2) ≤ (Lₙ/N)^binom(n,2), et θₙ → 0 pour tout c ≥ 1 et tout β ∈ (0, 1). Je valide aussi leurs constantes, le corollaire 3 (n₀ = 103, θ₁₀₃ ≤ 2^(−412 571), et θₙ ≤ 2^(−411 047) pour tout n ≥ 103), le théorème A et ses valeurs numériques, et le théorème B avec la plage non décidée 21 à 44. Je n'ai trouvé aucun lemme faux, aucune constante erronée, aucune implication inversée.

Il y a trois corrections à faire avant l'audit, toutes dans la portée. (1) Restreindre « sous 1/4 dès la première longueur admissible » à β ≤ 14/15, ou à n ≥ 2/(1−β), avec le témoin (1, 999/1000) aux longueurs 22 à 29. (2) Remplacer le seuil 1/4 par l'argument valable pour tout seuil, et préciser le sens « minoration de rejet ». (3) Remplacer Θ par Ω pour C-129. La plage de C-090 (β ≤ 1/4) n'est pas touchée par ces corrections. Le niveau 3 me paraît atteignable après ces corrections et l'audit.
