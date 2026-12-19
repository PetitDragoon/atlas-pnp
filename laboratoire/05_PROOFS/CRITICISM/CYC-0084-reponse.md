<!-- CYC-0084, réponse du rédacteur à la critique. 4 décembre 2026, Claude Opus 5.5 (claude-opus-5-5). Démonstration examinée : laboratoire/05_PROOFS/DRAFTS/CYC-0084.md, SHA-256 fb3cd134febf3e42ce35415dec0c1545fbcf591d0c2b350ee300de81e751fabb (dépôt figé, inchangé). Pièces relues pour cette réponse : critique (05_PROOFS/CRITICISM/CYC-0084-critique.md), registre (C-090, C-129, C-133, fiches détaillées), 05_PROOFS/CRITICISM/CYC-0011.md et CYC-0011-reponse.md, fiche du blocage « critère faux à la seule longueur calculée », fiche 48. Recalculs : scripts temoin999.py et t99.py du bloc-notes de session, qui importent experience.py du cycle (arithmétique rationnelle exacte). Pièce non déposée au registre. Aucune opération git. -->

# CYC-0084 · Réponse du rédacteur à la critique

## Questions et réponses

**Les trois objections sont-elles acceptées ?** Oui, toutes les trois. J'ai reproduit l'objection 1 en arithmétique exacte : pour (1, 999/1000), aucune borne du cycle ne décide les longueurs 22 à 29. L'objection 2 est juste sur les pièces de CYC-0011. Le « dépassement de 1/4 » porte sur Bₙ + Rₙ, pas sur une masse de rejet, et une minoration de rejet ne peut jamais réfuter C-090. L'objection 3 demande Ω à la place de Θ.

**La condition de réexamen de la fiche du blocage était-elle mal posée ?** Oui. Elle compare une minoration de la masse de rejet à 1/4, qui est le seuil de Bₙ + Rₙ. Pour ces deux règles, le seuil pertinent est 7/8 sur la masse rejetée en commun, ou 7/4 sur la somme r_Q + r_K. Dans un cas comme dans l'autre, la comparaison ne pouvait que disqualifier les deux règles comme témoins : elle ne pouvait pas décider C-090. La conclusion utile survit pourtant : comme θₙ → 0, la minoration de C-133 devient vide face à tout seuil fixe.

**Que devient l'énoncé de portée ?** Le théorème principal est inchangé. La portée devient la suivante.
- Pour β ≤ 14/15, toute longueur admissible est décidée.
- Pour tout β < 1, toute longueur admissible n ≥ 2/(1−β) est décidée.
- Pour β proche de 1, il reste des longueurs non décidées.
- Pour la plage de C-090 (β ≤ 1/4), tout est couvert, avec des marges énormes.

C-133 cesse de minorer quoi que ce soit d'utile. Savoir si les deux règles témoignent d'un dépassement sur une queue de longueurs reste entièrement ouvert.

## Objection 1 · « Sous 1/4 dès la première longueur admissible pour tout β ∈ (0, 1) » — acceptée

**Vérification.** J'ai recalculé le témoin avec les fonctions de `experience.py`, en arithmétique rationnelle exacte. Pour (1, 999/1000), le premier n admissible est 15. Aucune des cinq bornes ne passe sous −2 pour n = 22 à 29, ce qui confirme la critique exactement. Les cinq bornes sont (Lₙ/N)^p, le point 2, (Λ′/N)^p, le pas renforcé et l'annexe A au meilleur h. Bornes hautes de log₂ θₙ, dans le même ordre :

| n | (Lₙ/N)^p | point 2 | (Λ′/N)^p | pas renforcé | annexe A |
|---:|---:|---:|---:|---:|---:|
| 22 | 185,99 | 202,69 | 9,13 | 18,52 | −0,81 |
| 25 | 243,63 | 262,60 | 5,69 | 11,45 | 4,27 |
| 28 | 309,19 | 330,44 | 1,12 | 2,24 | 0,65 |
| 29 | 332,80 | 354,82 | −0,66 | −1,31 | −1,46 |
| 30 | 357,29 | 380,06 | −2,56 | −5,11 | −3,88 |

Les longueurs 15 à 21 et 30 à 119 sont décidées (contrôle jusqu'à n = 119). Pour (1, 99/100), toutes les longueurs de 15 à 200 = 2/(1−β) sont décidées. Avec l'argument ci-dessous, cela couvre toutes ses longueurs admissibles. Pour (1, 14/15), aucune longueur n'est indécise jusqu'à 39, ce qui est conforme à l'argument général.

**Argument de remplacement (démontré).** Le point 2, avec oₙ ≤ 0 et log₂(2β/c) ≤ 1 + log₂ β pour c ≥ 1, donne

  log₂ θₙ ≤ −p·[(1−β)n − 1 − log₂ β].

- Si β ≤ 1/2, le crochet vaut au moins (1−β)n ≥ n/2. Avec n ≥ 15 (lemme 5), on a log₂ θₙ ≤ −105·15/2 < −787.
- Si β ≤ 14/15, alors n ≥ 15 ≥ 1/(1−β), et le crochet vaut au moins −log₂ β ≥ −log₂(14/15) > 0,099. Donc log₂ θₙ ≤ −10,4.
- Pour tout β < 1 et tout n ≥ 2/(1−β), le crochet vaut au moins 1, donc log₂ θₙ ≤ −p ≤ −105.

**Texte de remplacement.**

*Démonstration, « Questions et réponses », ligne 11, première phrase.* Remplacer « La garantie θₙ(1 − o(1)) de C-133 passe sous 1/4 à toute longueur admissible et tend vers zéro. » par :

> La minoration θₙ(1 − o(1)) que C-133 donne de la masse rejetée tend vers zéro. Elle est donc vide face à tout seuil fixe. Elle est sous 1/4 à toute longueur admissible quand β ≤ 14/15, et à toute longueur admissible n ≥ 2/(1−β) en général. Pour β proche de 1, des longueurs restent non décidées par les bornes du cycle : par exemple 22 à 29 pour (1, 999/1000).

*§ 1, ligne 69.* Remplacer « Dans les cinq cas, le majorant est sous 1/4 dès n₀, et la condition m ≥ d ne se perd plus ensuite. » par :

> Dans les cinq cas, le majorant est sous 1/4 dès n₀, et la condition m ≥ d ne se perd plus ensuite. Ce n'est pas vrai pour tout β < 1. Le point 2 donne log₂ θₙ ≤ −p·[(1−β)n − 1 − log₂ β], et cela décide toute longueur admissible si β ≤ 14/15, puis toute longueur admissible n ≥ 2/(1−β) pour tout β < 1. Pour (1, 999/1000), aucune borne du cycle ne décide n = 22 à 29 (calcul exact, réponse à la critique).

*§ 4, ligne 248 (C-133)* : voir le texte de l'objection 2, qui remplace toute la puce.

## Objection 2 · Le seuil 1/4 ne commande pas les deux règles — acceptée

**Vérification sur les pièces.**
- **C-090** (registre, version 2) : B = d(ν, η) et R = d(η, U) sont des maxima pour des DAG B₂ de taille ≤ nN. La conjecture demande Bₙ + Rₙ ≤ 1/4 sur des longueurs arbitrairement grandes. Le seuil 1/4 porte donc sur **Bₙ + Rₙ**.
- La **fiche 48** le confirme : « un dépassement strict de 1/4 à toute longueur suffisamment grande […] réfuterait le candidat ». Il s'agit du dépassement de Bₙ + Rₙ.
- La critique de CYC-0011 le confirme aussi : « une réfutation exige un couple fixe et un dépassement strict à chaque longueur admissible d'une queue infinie ».
- **C-133** (registre, version 1) est une minoration de la masse rejetée en commun par les deux règles prolongées.
- La **fiche du blocage** écrit : « Les pièces lues ne disent pas si cette masse dépasse 1/4 ». Sa condition de réexamen demande de comparer θₙ(1 − o(1)) à 1/4. Elle transporte donc à une masse de rejet le seuil de Bₙ + Rₙ.

**Le calcul de la critique est juste.** Notons r_Q et r_K les masses rejetées sous ν par la règle quadratique Q et par la règle cubique K.
- Sous η, les coefficients quadratiques sont uniformes et indépendants des degrés supérieurs (C-093). Q ne lit que des coefficients quadratiques, donc Pr_η[Q accepte] = o(1) par la borne d'union de C-133. Ainsi B ≥ (1 − r_Q) − o(1).
- K ne lit que des coefficients cubiques, invariants par le masque. Donc Pr_η[K accepte] = 1 − r_K et Pr_U[K accepte] = o(1). Ainsi R ≥ (1 − r_K) − o(1).
- [Inférence, d'après C-130 et la critique de CYC-0011] Les deux règles tiennent dans le budget nN au régime m ≥ n.

On en tire B + R ≥ 2 − (r_Q + r_K) − o(1). Les deux règles témoignent de Bₙ + Rₙ > 1/4 si r_Q + r_K < 7/4 − o(1). Une masse commune r ≤ min(r_Q, r_K) au-delà de 7/8 + o(1) leur interdit de témoigner, puisqu'alors r_Q + r_K ≥ 2r.

**Réponse nette sur la condition de réexamen.** Elle était **mal posée**, pour deux raisons.
1. **Mauvais seuil.** Pour ces deux règles, le seuil d'une masse commune est 7/8, et celui de r_Q + r_K est 7/4. Le seuil 1/4 appartient à Bₙ + Rₙ.
2. **Mauvais sens.** C-133 minore la masse rejetée. Une minoration de rejet ne peut que montrer que les deux règles échouent ; elle ne peut ni réfuter ni établir C-090. Réfuter C-090 par ces règles demanderait une **majoration** de r_Q + r_K sur une queue de longueurs.

Ce que le cycle établit reste vrai et répond à la seule question décidable de cette fiche. Comme θₙ → 0, la minoration de C-133 devient vide face à **tout** seuil fixe > 0, y compris 1/4 et 7/8. C-133 ne dit donc rien des deux règles aux grandes longueurs. Ma phrase « C-133 ne peut pas témoigner d'un dépassement du seuil » était mal orientée, car C-133 n'aurait jamais pu en témoigner. Je la retire.

**Collision de notation.** Le εₙ du § 4 (le o(1) de C-133) entre en collision avec le εₙ du théorème 2. Je le renomme ζₙ.

**Texte de remplacement.**

*§ 4, ligne 248, toute la puce « C-133 ».* Remplacer par :

> - **C-133.** La masse rejetée en commun par les deux règles prolongées est minorée par θₙ(1 − ζₙ) ≤ θₙ, où ζₙ = o(1) est le terme d'erreur de C-133. Comme θₙ → 0 pour tout c ≥ 1 et tout β ∈ (0, 1), cette minoration devient vide face à tout seuil fixe > 0. Par exemple, elle est ≤ 2^(−411 047) pour tout n ≥ 103 quand (c, β) = (1, 1/4). Pour β = 1 et c = 1, elle est sous 1/4 pour n ∈ [15, 20] et pour tout n ≥ 45 ; la plage 21 à 44 n'est pas décidée. La comparaison demandée par la fiche du blocage (« θₙ(1 − o(1)) contre 1/4 ») est donc tranchée : la minoration est sous 1/4. Mais cette comparaison était mal posée.
>   - Le seuil 1/4 est celui de Bₙ + Rₙ. Pour ces deux règles, B ≥ 1 − r_Q − o(1) et R ≥ 1 − r_K − o(1). Elles témoignent d'un dépassement si r_Q + r_K < 7/4 − o(1), et elles échouent si la masse commune dépasse 7/8 + o(1).
>   - Une minoration du rejet ne peut que disqualifier ces règles, jamais réfuter ni établir C-090.
>
>   Ce que le cycle retire, c'est seulement la possibilité que C-133 dise quoi que ce soit des deux règles aux grandes longueurs. Savoir si elles témoignent d'un dépassement sur une queue de longueurs demande une majoration de r_Q + r_K. Cette question reste entièrement ouverte.

*§ 4, « Ce qui ne tombe pas », puce « Bₙ + Rₙ et C-090 ».* Ajouter à la fin :

> Même non vide, la minoration de C-133 n'aurait pu servir qu'à disqualifier les deux règles comme témoins.

*Pour la fiche du blocage (proposition à la direction, hors de ce dépôt).* Reformuler la condition de réexamen :

> Une majoration de r_Q + r_K sous 7/4, ou une minoration de la masse commune au-delà de 7/8, à toutes les longueurs d'une queue pour un couple fixé.

Noter qu'au cycle 84, la minoration θₙ(1 − o(1)) est devenue vide.

## Objection 3 · Ω et non Θ pour C-129 — acceptée

Aucun minorant de θₙ n'est établi : le Θ est injustifié. Le majorant 1 − θₙ reste strictement inférieur à 1 ; il n'est pas « vide », il devient asymptotiquement sans contenu. La même correction vaut pour C-128.

**Texte de remplacement.**

*§ 4, ligne 249.* Remplacer par :

> - **C-129.** Le majorant 1 − θₙ des deux écarts sur la projection quadratique et cubique vaut au moins 1 − 2^(−Ω(n³)) pour β < 1. Il est donc asymptotiquement sans contenu au-delà de la borne triviale 1, tout en restant strictement inférieur à 1.

*§ 4, ligne 250 (C-128).* Remplacer « devient vide lui aussi » par :

> vaut au moins 1 − 2^(−Ω(n²)) pour β < 1, et devient lui aussi asymptotiquement sans contenu

*« Questions et réponses », ligne 11.* Remplacer « deviennent vides » par « deviennent asymptotiquement sans contenu ».

## Remarque 4 · Hypothèses des lemmes 6 et 8 — acceptée

Le cas s = 0 est immédiat, et le lemme 6 (i) emploie bien la sortie sur fil gratuite, quand la porte supprimée est la sortie. Cette convention fait partie du modèle de l'énoncé, donc la preuve est juste. Elle doit cependant être déclarée.

**Texte de remplacement.**

*Lemme 6, ligne 132.* Ajouter après l'énoncé :

> Si s = 0, F est une source, et le circuit vide la calcule avec sortie sur cette source. La preuve de (i) emploie la sortie sur fil gratuite quand g est la sortie. Sans cette convention, (i) est faux pour F ∈ {0, 1, x₁, …, xₙ}.

*Lemme 8, preuve, phrase « Par le lemme 6 ».* Remplacer par :

> Par le lemme 6 si s ≥ 1, et trivialement si s = 0 (le circuit vide, de sortie la source F), les fonctions de ses n + 2 + s nœuds sont deux à deux distinctes.

## Remarque 5 · Non-vacuité de X chez Petridis — acceptée

Rien n'est à corriger dans la preuve : le contournement par le théorème 1.2 tient. Je déclare la convention, et je signale que la référence de revue n'a pas été vérifiée sur ar5iv.

**Texte de remplacement.**

*Annexe A, ligne 272.* Après « Pour h = 1, |B| ≤ |A + B| ≤ α|A| est immédiat. », ajouter :

> On lit k, l ≥ 0 entiers, avec la convention 0B = {0}, qui est la lecture standard. La référence de revue (*Combinatorica* 32(6), 721–733) est reprise de la bibliographie (BIB-05477). Elle n'est pas affichée sur la page ar5iv.

## Remarque 6 · Constante (ln 2)·β/c marquée — acceptée

**Texte de remplacement.**

*Annexe A, ligne 315.* Remplacer la ligne du tableau par :

> | annexe A, meilleur h | (ln 2)·β/c ≈ 0,693·β/c [Inférence : dépend de ηₙ → 0, non rédigé ; les valeurs numériques de la colonne « meilleur h » sont calculées directement] |

## Remarque 7 · Premier n en forme close — acceptée, avec une précision

La forme proposée est juste, mais il faut que la condition soit monotone. La fonction n ↦ βn − 4·log₂ n croît pour n ≥ 4/(β·ln 2). De plus, q(n) = n³/2 + n + 2 ≤ n³ pour n ≥ 2.

**Texte de remplacement.**

*Lemme 9, à la suite de la ligne 174.* Ajouter :

> **Forme close.** Soit n₂ le plus petit entier n ≥ 4/(β·ln 2) tel que βn ≥ log₂ c + 4·log₂ n. Pour n ≥ n₂, on a 2^(βn) ≥ c·n⁴ ≥ c·n·q(n), donc g(n) ≥ 1 et m ≥ d. La condition se conserve, car n ↦ βn − 4·log₂ n croît sur [4/(β·ln 2), ∞). Avec l'objection 1, θₙ < 1/4 est garanti pour tout n ≥ max(n₂, 2/(1−β)), et pour tout n ≥ n₂ si β ≤ 14/15. Pour (1, 1/4), n₂ = 109 (2^(109/4) ≥ 109⁴) ; le calcul exact donne 103.

## Remarque 8 · Frontière β = 1 et hypothèse c ≥ 1 — acceptée

Le lemme D ne suffit pas pour β = 1 et c < 1, puisque m − d ≈ 2ⁿ/(cn) ≪ n·2ⁿ. La conclusion θₙ = 1 à terme repose alors sur Lupanov 1958, non relu.

**Texte de remplacement.**

*§ 3, « β > 1 », ligne 239, dernière phrase.* Remplacer « La frontière est donc β = 1 : θₙ → 0 pour β ≤ 1 et c ≥ 1, et θₙ = 1 à terme pour β > 1. » par :

> Pour c ≥ 1, la frontière est donc β = 1 : θₙ → 0 pour β ≤ 1, et θₙ = 1 à terme pour β > 1. Pour β = 1 et c < 1, θₙ = 1 à terme [Inférence : Lupanov 1958, borne (1 + O(log n/n))·2ⁿ/n rapportée par Jukna 2012, non relue ; le lemme D ne suffit pas].

## Tableau des hypothèses et du transport

Je n'ai pas d'objection au tableau de la critique. Il précise utilement deux points : le théorème ne dépend d'aucune loi, et le lien avec C-129 et C-133 dépend, lui, de l'uniforme sur Eₘ. Je propose de l'annexer tel quel à la version révisée, comme « Hypothèses employées ».

## Ce qui ne change pas

Les théorèmes 1, 2, A et B, leurs preuves, toutes les constantes et toutes les tables numériques restent inchangés. La critique les a recalculés indépendamment. Le corollaire 3 aussi : n₀ = 103, θ₁₀₃ ≤ 2^(−412 571), θ₁₀₃ ≤ 2^(−455 063) par l'annexe A, et θₙ ≤ 2^(−411 047) pour tout n ≥ 103. La plage de C-090 (β ≤ 1/4) n'est touchée par aucune correction.
