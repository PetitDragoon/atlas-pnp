# CYC-0086 · Littérature · Le nombre de circuits minimaux est-il concentré sous ν⁼ₘ, et le recâblage des portes « ET » brasse-t-il le profil ?

Bibliothécaire du cycle, 6 décembre 2026 (Claude Opus 5.5). Phase 2, protocole 2. Lectures : `AGENTS.md`, `.claude/workflow-agentique.md`, `RESEARCH_PROTOCOL.md` (phase 2), `spec.md` du cycle. Je n'ai lu ni `notes-direction.md`, ni `memoire/evaluation/`, ni le travail de l'explorateur C de CYC-0086. Aucun téléchargement de fichier, aucune opération git. Pages web lues : pages HTML publiques (arXiv `abs/`, ar5iv, ePrint IACR, OEIS, pages d'événement), sans donnée du projet dans les requêtes. Je n'ai ouvert aucun lien PDF.

## En bref

- **Aucun antécédent publié ne donne la cible.** Je n'ai trouvé aucun résultat sur la loi de r(F), le nombre de circuits minimaux, sous l'uniforme des fonctions de complexité exacte donnée, ni sur sa dispersion, dans aucun modèle de circuits à partage. Les branches couvertes : complexité des circuits, synthèse logique exacte, théorie algorithmique de l'information, combinatoire des arbres et formules aléatoires, complexité multiplicative, physique statistique des CSP aléatoires, obfuscation par mélange local, cartes génotype-phénotype.
- **Théorème le plus général retenu : le transfert entre modèle planté et modèle aléatoire** (Achlioptas 2008, théorème 6 du § 5.1 et lemme 7 de l'annexe A.2 ; forme forte par contiguïté : Bapst 2017). La traduction est **exacte** :
  - le tirage de référence de l'énoncé (F ~ ν⁼ⱼ, puis Γ uniforme dans R(F)) est le **modèle aléatoire** ;
  - le tirage d'un circuit minimal uniforme parmi tous ceux de taille j est le **modèle planté**, dont la marge en F est ρⱼ ;
  - leur distance en variation totale vaut exactement Λ = TV(ν⁼ⱼ, ρⱼ) ;
  - l'hypothèse de concentration de la source (« |S(G)| ≥ e^(−f(n))·E|S| avec grande probabilité ») devient « r(F) ≥ e^(−f)·r̄ sous ν⁼ⱼ avec probabilité 1 − o(1) ».

  La déduction complète que j'en tire (§ 3) donne trois énoncés élémentaires : l'identité **Λ = E_ν⁼[(1 − r/r̄)₊]** ; l'équivalence **Λ → 0 ⟺ ν⁼(r < (1−ε)r̄) → 0 pour tout ε > 0** ; et le lemme de transfert **ν⁼(A) ≤ ν⁼(r < t·r̄) + ρ(A)/t** pour tout événement A et tout t > 0.
- **Première implication non justifiée.** La source vérifie son hypothèse de concentration par deux propriétés que le cycle n'a pas : un modèle planté **calculable** (σ uniforme, arêtes indépendantes), et une loi produit côté instances. Ici, ni ρⱼ (uniforme sur les circuits *minimaux*, condition globale) ni ν⁼ⱼ ne sont des lois produits. Il manque donc la **queue inférieure de r sous ν⁼ⱼ**. Le lemme de transfert ramène en outre Δₙ à **TV(π₊ρⱼ, U_π)**, la loi du profil sous un circuit minimal uniforme. Le recâblage ne la contrôle pas : il préserve l'uniforme sur *tous* les circuits de taille k, pas sur les circuits minimaux (§ 5).
- **La seule branche où la multiplicité des descriptions minimales est contrôlée** est la complexité de Kolmogorov préfixe. Par le théorème de codage (Shen 2015, théorème 29), x a au plus une constante de descriptions de longueur K(x) (déduction au § 4). L'argument ne passe pas aux circuits : le coût y est un nombre de portes et non une longueur en bits. Une fonction peut avoir 2^(Θ(s)) circuits minimaux sans qu'un circuit plus petit existe. Le défaut de précision est le même que celui de C-488 (log|Eⱼ| connu à O(j) près).
- **Une inférence pour l'issue (b), à instruire par la démonstration** (§ 6, [Inférence du bibliothécaire]). Pour k ≤ n − 1, une fonction de complexité exacte k qui a k + 1 variables essentielles n'a que des circuits minimaux **en arbre, de lecture unique**. Leur nombre se lit alors sur la décomposition canonique en blocs associatifs, ce qui rend r(F) exactement calculable sur cette tranche. Plus généralement, les réassociations de blocs XOR ou « ET » à sortance un donnent r(F) ≥ ∏ (2bᵢ − 3)!!. Si le nombre de tels blocs fluctue d'un facteur qui croît sous ν⁼ₘ, Λₙ → 1.

## 1. Ce que le carnet savait déjà

**État de l'index.** `~/.cache/second-cerveau/pnp/manifeste.json` est daté du 6 décembre à 15 h 56, `memoire/par-sens.md` du 6 décembre à 15 h 55. Les dernières fiches modifiées sont les deux fiches de veille du 6 décembre (pequalnp, rumeur P = BQP), antérieures à la reconstruction. L'index est à jour ; je ne l'ai pas reconstruit.

**Questions posées au carnet.**

1. Combien de circuits minimaux calculent une même fonction, et cette multiplicité est-elle concentrée sous l'uniforme des fonctions de complexité donnée ?
2. Quelle est la loi de la fonction calculée par un circuit tiré au hasard, quand on pondère les fonctions par le nombre de leurs descriptions ?
3. Une opération locale sur une porte d'un circuit, qui conserve la taille, mélange-t-elle les coefficients de degrés deux et trois ?
4. Quelle distance sépare l'uniforme des fonctions de la loi image des circuits aléatoires de taille donnée ?

**Requêtes tapées et ce qu'elles ont rendu.**

| Requête | Rendu utile |
|---|---|
| Sens (`mots_sens.py … -k 10`), question 1 | Concept « Étudier la difficulté de mesurer la complexité » (rang 1), Hirahara 2018 (veille), fiches 50 et 52, Liu–Pass 2020 (veille), fiches 54 et 48, blocage « partie multilinéaire » (§ « la multiplicité sans dérivée »). Rien sur le nombre de circuits minimaux. |
| Sens, question 2 | Liu–Pass 2020 (rang 1, « Les deux expériences aléatoires »), fiche 54, résolution « lemme de commutation par codage », fiches 52 et 36, Hirahara 2018. |
| Sens, question 3 | Veille 339, résolution « parité hors de AC⁰[p] », fiche pequalnp du 28 novembre (« SAT peut déterminer si un circuit dépasse son minimum d'une seule porte »), **fiche du cycle 85** (rang 4), « surcoût et composantes XOR des pivots ». Aucune n'étudie une opération sur les types de portes. |
| Sens, question 4 | Liu–Pass 2020, Hirahara 2018, « marge stricte… support masqué », fiches 52, 54, **fiche du cycle 85**, fiche 48. |
| `memoire.py mots "nombre de circuits minimaux"` | Résolution « clique monotone », « annulation commune aux cibles », familles OpenAI hors sujet. |
| `memoire.py mots "circuits minimaux pondération"` | Aucune fiche avec tous les mots ; proches : fiche du cycle 85, fiche 52, « solde du complément par degré ». |
| `memoire.py mots "compter les circuits"` | Fiche 05 (circuits), fiche 54, fiche 08 (comptage), famille 378 (multiplicité après projection, hors sujet). |
| `memoire.py mots "recâblage porte"` | Fiche 46 « le compteur recâblé » (autre sens : recâblage d'un compteur de parité), fiche du cycle 85. |
| `memoire.py mots "multiplicité descriptions"` | Fiche du cycle 85 ; familles OpenAI 280, 026, 126 hors sujet. |
| `memoire.py sens "Le nombre de circuits minimaux d'une fonction est-il concentré ?"` | Aucune correspondance (la commande compare des mots ; cela ne prouve rien). |
| `rg` « circuits minimaux », « loi des descriptions », « repondér », « nombre de circuits » dans `fiches/` et `laboratoire/` | **Lemme 6 et lemmes 7–8 de `CYC-0084-v2.md`**, exploration B du cycle 85 (§ 3, μⱼ contre ν), v2 du cycle 85 (propositions 16, 17, H_rep), CYC-0084-C (« circuits minimaux sans automorphisme »). |
| `rg` « read-once », « fanout-free », « lecture unique » dans `fiches/` | Rien de pertinent (familles OpenAI, « annulation commune aux cibles »). |
| `rg` « planted », « Achlioptas », « théorème de codage » | Achlioptas 2008 est au registre (BIB-07349, notice seulement) et dans le panorama des algorithmes ; aucune fiche ne l'emploie. Le théorème de codage de Kolmogorov n'apparaît dans aucune fiche. |

**Lus en entier.** Fiche du cycle 85 ; `CYC-0085-confrontation.md` ; `CYC-0085-recherche-c.md` ; `CYC-0085-litterature.md` ; `CYC-0085-C.md` ; dans `CYC-0085-v2.md`, les § 0 à 8 parcourus et en entier les propositions 16 et 17 et la liste des lemmes manquants ; début de `CYC-0085-audit.md` (questions et réponses, tableau des objections) ; C-490, C-488, C-489, C-129, C-130 à C-133 au registre ; fiches 50 et 54 ; veille Liu–Pass 2020 ; dans `CYC-0084-v2.md`, les lemmes 6, 7 et 8 ; exploration B du cycle 85, §§ 1 et 3 ; Jukna 2012, pages 22–23 (lemme 1.12), dans `bibliotheque/.extraits/jukna-2012/`.

**Ce que le carnet sait, pour ce cycle.**

- **Le recâblage par types de portes est une idée du cycle 85, non retrouvée ailleurs.** C l'a proposé (rapport C, « ingrédient manquant »), la seconde recherche ne l'a retrouvé ni dans le carnet ni dans la littérature, et la v2 le range parmi les lemmes manquants avec ses deux obstacles. D'une part H_rep, la concentration de r(F). D'autre part l'atténuation non linéaire : un décalage ΔY d'une porte interne arrive à la sortie sous la forme π(ΔY·Z′), et non π(ΔY).
- **Les cycles qui ont compté des circuits.** CYC-0084 :
  - lemme 6 : dans un circuit minimal, deux portes calculent des fonctions distinctes et aucune ne calcule une source (Shannon 1949, sous la forme du lemme 1.12 de Jukna 2012) ;
  - lemme 7 : log₂|Eₘ| ≤ Lₙ, par le nombre de descriptions 16^m·T^(2m+1) ;
  - lemme 8 : par complétion, chaque F a au moins m! descriptions sans cycle.

  CYC-0015 (fiche 50) : codage topologique et effectifs Θ(m log m) par profil. CYC-0017 (fiche 54) : effectifs par poids.
- **Les cycles qui ont mesuré une pondération par les descriptions.** Exploration B du cycle 85, § 3, et v2, proposition 16. Sous la loi μⱼ des circuits tirés au hasard, μⱼ(∃ variable inessentielle) ≥ 1/8, et la simulation donne ≥ 0,98. Sous ν, la même masse vaut 0,033 à n = 5, j = 6. Le facteur 1/ρⱼ vaut 9,0, 29,6, 152 (j = 4, 5, 6), contre 2,8, 3,4, 4,0 pour l'heuristique des descriptions. La proposition 17 de la v2 donne l'identité de repondération ν_π(y) = λ_π(y)·E_λ[w | π = y]/E_λ[w].
- **Ce que le carnet n'avait pas.**
  - le cadre planté et aléatoire des CSP et son lemme de transfert ;
  - le contrôle de la multiplicité des descriptions minimales par le théorème de codage ;
  - le mélange local de circuits à fonction conservée (Chamon 2025, Canetti 2024) ;
  - les dénombrements de circuits minimaux en synthèse exacte (Lee 2019, Seidler 2022) ;
  - les fonctions de lecture unique (Hayes 1976) ;
  - la complexité multiplicative (Find 2017, Çalık 2019).

## 2. Traduction de la cible, utile pour chercher

Notations : j fixé, E⁼ = E⁼ⱼ, r̄ = (Σ_{F∈E⁼} r(F))/|E⁼|, la moyenne de r sous ν⁼ⱼ.

1. **Densité.** ρⱼ(F)/ν⁼ⱼ(F) = r(F)/r̄. Donc Λ = ½·E_ν⁼|r/r̄ − 1| = E_ν⁼[(1 − r/r̄)₊], puisque E_ν⁼[r/r̄] = 1 (la partie positive et la partie négative de r/r̄ − 1 ont même moyenne).
2. **Borne du χ².** Λ ≤ ½·√(Var_ν⁼(r))/r̄ (Cauchy–Schwarz). Une issue (a) découle d'un second moment E_ν⁼[r²] ≤ (1 + o(1))·r̄². C'est la méthode du second moment, sous la forme qu'elle prend pour les CSP aléatoires.
3. **Queue inférieure.** Λ → 0 si et seulement si ν⁼(r < (1 − ε)r̄) → 0 pour tout ε > 0. Sens direct : Λ ≥ ε·ν⁼(r < (1 − ε)r̄). Réciproque : Λ ≤ ε + ν⁼(r < (1 − ε)r̄). [Déduction du bibliothécaire, élémentaire.]
4. **Autre convention de comptage.** Les portes d'un circuit minimal calculent des fonctions deux à deux distinctes (lemme 6 de CYC-0084). Deux numérotations topologiques d'une même classe donnent donc des programmes distincts, et chaque porte lit deux fils distincts (remarque de l'énoncé). Le nombre de **programmes ordonnés** (portes numérotées dans un ordre topologique, paire de fils ordonnée) de taille s qui calculent F vaut 2^s·Σ_{Γ∈R(F)} e(Γ), où e(Γ) est le nombre d'extensions linéaires du DAG de Γ. Sous cette convention, la loi pondérée devient ρ′(F) ∝ Σ_Γ e(Γ). **La réponse dépend de la convention**, sauf si e(Γ) est concentré : un circuit en chaîne a e = 1, un circuit large en a jusqu'à (s − 1)!. [Déduction du bibliothécaire, à contrôler par l'expérience R3.]
5. **De ν⁼ₘ à ν.** ν est le mélange des ν⁼ⱼ, j ≤ m, de poids |E⁼ⱼ|/|Eₘ|. Par C-488, |Eₘ₋d|/|Eₘ| → 0, donc Δₙ ≤ o(1) + max_{m−d<j≤m} TV(π₊ν⁼ⱼ, U_π). Le Λ de l'énoncé, pris en j = m seulement, ne suffit donc pas pour le transfert : il faut Λ sur toute la fenêtre (m − d, m]. [Inférence du bibliothécaire, convexité de la variation totale.]

## 3. Antécédent retenu : le transfert entre modèle planté et modèle aléatoire

**Sources.**
- D. Achlioptas et A. Coja-Oghlan, « Algorithmic barriers from phase transitions », FOCS 2008, p. 793–802 ; arXiv:0803.2122 (v1 de mars 2008, v2 de mai 2008). Lu sur ar5iv : **théorème 6** (§ 5.1, « Transfer Theorem for Random Graph Coloring »), repris comme théorème 7 en annexe A.1 ; **lemme 7** (annexe A.2).
- V. Bapst, A. Coja-Oghlan et C. Efthymiou, « Planting colourings silently », *Combinatorics, Probability and Computing* 26 (2017), 338–366 ; arXiv:1411.0610. Résumé lu. Concentration de log Z à toute échelle ω(n) au-dessous de la condensation, d'où la **contiguïté** du modèle aléatoire et du modèle planté.

**Énoncé employé** (Achlioptas 2008, théorème 6, d'après ar5iv).
- Hypothèses : d = 2m/n ≤ (2 − ε)k ln k ; f(n) = o(n) ; 𝒟 une propriété de graphes que G(n, m) a avec probabilité 1 − o(1) ; ℰ une propriété des couples (G, σ).
- Conclusion : si, pour n assez grand, Pr_𝒫[(G, σ) ∈ ℰ | G ∈ 𝒟] ≥ 1 − e^(−f(n)), alors Pr_𝒰[(G, σ) ∈ ℰ] = 1 − o(1).
- 𝒰 tire G uniforme, puis σ uniforme parmi ses colorations ; 𝒫 tire σ, puis G compatible.
- L'ingrédient de concentration est le lemme 7 : |S(G)| ≥ e^(−f(n))·E|S(G)| avec grande probabilité.

**Traduction dans le modèle du cycle.**

| Source | Cycle |
|---|---|
| Instance G | Fonction F ∈ E⁼ⱼ |
| Solution σ ∈ S(G) | Circuit minimal Γ ∈ R(F) |
| Modèle aléatoire 𝒰 | Tirage de référence de l'énoncé : F ~ ν⁼ⱼ, puis Γ uniforme dans R(F) |
| Modèle planté 𝒫 (couples uniformes) | Γ uniforme parmi tous les circuits minimaux de taille j ; marge ρⱼ |
| \|S(G)\| et E\|S\| | r(F) et la moyenne r̄ |
| Lemme 7 (concentration inférieure) | ν⁼ⱼ(r < e^(−f)·r̄) = o(1) |
| Contiguïté (Bapst 2017) | Tout événement de ρ-probabilité o(1) a une ν⁼-probabilité o(1) |
| G(n, m) : arêtes indépendantes, 𝒫 explicite | **Aucun équivalent** : ni ν⁼ⱼ ni ρⱼ ne sont des lois produits ; la minimalité est une condition globale |

Les deux lois conditionnelles sachant F sont uniformes sur R(F) des deux côtés. On a donc **TV(𝒰, 𝒫) = TV(ν⁼ⱼ, ρⱼ) = Λ exactement**.

**Déduction complète de la partie abstraite** (elle n'emploie que la définition des deux lois).

- **Lemme de transfert.** Pour tout A ⊆ E⁼ⱼ et tout t > 0 : ν⁼(A) ≤ ν⁼(r < t·r̄) + ρ(A)/t.
  *Preuve.* Sur {r ≥ t·r̄}, 1/|E⁼| ≤ r(F)/(t·r̄·|E⁼|) = ρ(F)/t ; on somme sur A. ∎
- **Corollaire (forme d'Achlioptas 2008).** Si ν⁼(r < e^(−f)·r̄) = o(1), tout événement de ρ-probabilité o(e^(−f)) a une ν⁼-probabilité o(1).
- **Corollaire (profil).** Avec A = π⁻¹(S) et t = 1 − ε : ν⁼_π(S) − U_π(S) ≤ ν⁼(r < (1−ε)r̄) + [TV(π₊ρ, U_π) + ε]/(1 − ε). Le supremum en S donne
  **TV(π₊ν⁼ⱼ, U_π) ≤ inf_ε {ν⁼(r < (1−ε)r̄) + (TV(π₊ρⱼ, U_π) + ε)/(1−ε)}**,
  et la même borne s'obtient directement de TV(π₊ν⁼, π₊ρ) ≤ Λ.
- **Avec le § 2.5.** Δₙ ≤ o(1) + max_{m−d<j≤m} [Λⱼ + TV(π₊ρⱼ, U_π)].

**Première implication non justifiée.**
1. **La queue inférieure de r sous ν⁼ⱼ**, sur la fenêtre j ∈ (m − d, m]. La source l'obtient (lemme 7) par un second moment sur un modèle à arêtes indépendantes, que le cycle n'a pas. Rien dans la littérature examinée ne minore r(F) pour F typique sous l'uniforme des fonctions distinctes.
2. **TV(π₊ρⱼ, U_π)**, la loi du profil sous un circuit minimal uniforme. ρⱼ n'est pas la loi μⱼ des descriptions de CYC-0085 (proposition 16), car les circuits non minimaux en sont exclus. Mais elle n'a pas davantage de description explicite. Aucune source ne la traite.

**Ce que l'antécédent apporte néanmoins.** Il range la question dans un cadre connu, avec son vocabulaire (planté, aléatoire, contiguïté, condensation). Il dit aussi ce qu'on peut espérer : la contiguïté n'exige pas Λ → 0, seulement une queue inférieure à l'échelle e^(−f). Le transfert d'événements rares de ρ vers ν⁼ est donc beaucoup moins coûteux que le transfert de la loi du profil, qui exige Λ → 0 sur la fenêtre. Chez Bapst 2017, la contiguïté cesse à la **condensation**, quand le nombre de solutions est porté par peu d'amas. L'analogue ici serait : r(F) porté par peu de « squelettes » de circuits. C'est une inférence de vocabulaire, pas un théorème transporté.

## 4. Second antécédent : la multiplicité des descriptions minimales en complexité de Kolmogorov

**Source.** A. Shen, « Around Kolmogorov complexity: basic notions and results », arXiv:1504.04955. Lu sur ar5iv : **théorème 25** (§ 33, existence d'une semi-mesure semi-calculable inférieurement maximale m, la probabilité a priori) et **théorème 29** (§ 36, K(x) = −log m(x) + O(1)).

**Déduction** (du bibliothécaire, standard). Soit U la machine préfixe optimale et P(x) = Σ_{U(p)=x} 2^(−|p|). P est une semi-mesure semi-calculable inférieurement, donc P(x) ≤ c·m(x) (théorème 25), et m(x) ≤ c′·2^(−K(x)) (théorème 29). Par conséquent #{p : |p| ≤ K(x) + k, U(p) = x} ≤ c·c′·2^k. **Le nombre de descriptions minimales est borné par une constante**, et la loi « description minimale uniforme » est à densité bornée par rapport à l'uniforme des objets de complexité donnée. J'ai cherché un énoncé publié de ce corollaire. La recherche m'a seulement conduit à Tadaki 2010, qui étudie le nombre de mots de code de U⁻¹(s) pour une machine préfixe optimale (résumé lu) ; je ne l'ai pas trouvé formulé ailleurs.

**Traduction et limite.**
- Ce contrôle vient de ce que le coût **est** la longueur de la description : 2^k descriptions de même longueur donnent une description plus courte de k bits.
- Pour les circuits, le coût est un nombre de portes. Une classe de circuits de taille s se code en environ 2s·log₂ s bits (lemme 7 de CYC-0084 ; Jukna 2012, lemme 1.12). On a seulement r̄ ≤ D_s/|E⁼_s|, où D_s compte les classes de circuits de taille s. Rien n'interdit log r(F) = Θ(s) avec C(F) = s.
- Les comptages connus (Shannon 1949, Lupanov 1958, lemmes 7 et 8 de C-488) laissent log r̄ indéterminé à O(s) près : c'est la même imprécision qui bloque les cycles 84 et 85.
- Les théorèmes de codage en temps borné (Lu 2021, ICALP, résumé lu) comparent une probabilité d'échantillonnage à une complexité probabiliste en bits. Ils ne disent rien du nombre de circuits minimaux.

**Ce que cela donne.** Rien de direct ; une explication de l'écart entre les deux sphères.

## 5. Le brassage : opérations locales à taille conservée

| Référence | Ce qu'elle établit | Traduction, limite |
|---|---|---|
| Chamon 2025 (PNAS 122, e2415913122 ; arXiv:2309.05731, v3 de juillet 2025) | Mélange récursif de sections voisines d'un circuit réversible, **à fonction conservée** ; vu comme une thermalisation, il sature l'« entropie de circuit ». Les auteurs conjecturent que l'ergodicité ne vaut que par secteurs disjoints (**fragmentation**) : des circuits de même taille et même fonction ne se relient pas par un nombre polynomial de coups locaux. Ils soutiennent que la fragmentation est inévitable sauf si NP = coNP (résumé lu). | C'est l'analogue le plus proche d'une chaîne de Markov sur R(F). Elle conserve la fonction, alors que le recâblage la change. La fragmentation conjecturée est un **obstacle** à toute preuve de concentration de r par mélange sur R(F). Rien n'y est démontré au sens du cycle. |
| Canetti 2024 (ePrint 2024/006, TCC 2024 d'après dblp) | Obfuscation par perturbations locales aléatoires à fonction conservée ; hypothèse nouvelle de pseudo-aléa des longs circuits réversibles aléatoires de fonctionnalité connue, appuyée sur la conjecture de Gowers 1996 (résumé lu). | Mélange **conjecturé**, pas démontré. Loi des descriptions, pas uniforme des fonctions. |
| Brodsky 2008 ; Gowers 1996 ; Hoory 2005 | k-indépendance approchée des circuits réversibles aléatoires (déjà au carnet, cycle 85). | Loi des descriptions μ_T, à distance ≥ 1/8 de ν par la porte de sortie (proposition 16 de CYC-0085). |
| Find 2017 (ePrint 2015/1041 ; *Int. J. Information and Coding Theory*, 2017) ; Çalık 2019 (*Cryptography and Communications*, doi:10.1007/s12095-018-0297-2 ; ePrint 2018/002) | Complexité multiplicative (portes ET comptées, XOR gratuits). Formule close du nombre de fonctions de complexité multiplicative 2, par classes d'équivalence affine (Find 2017, résumé lu). Complexité multiplicative des 150 357 classes affines à six variables, par énumération de **topologies de portes ET munies de formes affines** (Çalık 2019, résumé lu). | La paramétrisation « topologie fixe, formes affines libres » est l'usage publié le plus proche de l'orbite d'un circuit sous le recâblage des paramètres (a, b, c). Elle sert à **compter**, pas à mélanger. Dans ce modèle, changer (a, b, c) ne change pas le coût, ce qui en fait l'analogue de la base sans XOR de l'énoncé, mais avec des XOR gratuits. |

**Ce que la littérature ne donne pas, et la première implication manquante pour le brassage.** Le recâblage Γ ↦ Γ_{v,θ} est une action du groupe ((ℤ/2)³)^(#portes ET) sur les circuits de taille k. Elle préserve l'uniforme sur **tous** les circuits de taille k, donc la loi des descriptions. Elle ne préserve pas l'ensemble des circuits **minimaux**, puisque C(F_{v,θ}) peut descendre sous k : elle ne définit donc pas une chaîne sur ⊔R(F) de loi stationnaire ρⱼ. Aucune source ne traite une action de ce type, ni ne relie son orbite à l'uniforme des fonctions distinctes. [Remarques élémentaires du bibliothécaire, à vérifier par la démonstration :]
- θ = (0, 0, 1) ne change que la constante : δ = 0. Donc P(δ ≠ 0) ≤ 6/7 sous le tirage de référence.
- À la sortie, δ = α·π(Z) ⊕ β′·π(Y). D'où dim D(Γ) ≤ 2 si l'on ne recâble que la porte de sortie.
- Pour une porte interne v, F ⊕ F_{v,θ} = ∂_vF·(α·Z_v ⊕ β′·Y_v ⊕ γ), où ∂_vF est la dérivée booléenne de la sortie par rapport à la valeur de v. Cette égalité vaut si l'on recâble v seule.

## 6. Exemples limites, vus de la littérature

- **k ≤ n − 1, fonctions de lecture unique.** [Inférence du bibliothécaire, à démontrer.]
  - Soit F de complexité exacte k avec k + 1 variables essentielles. Un circuit à k portes binaires a 2k emplacements d'entrée. Ils doivent couvrir les k + 1 variables et les k − 1 portes autres que la sortie, chacune lue au moins une fois : 2k exactement. Chaque variable et chaque porte sont donc lues **une seule fois**. Tout circuit minimal de F est une formule de lecture unique.
  - Le nombre de telles formules se lit sur la décomposition canonique des fonctions sans sortance multiple, en blocs associatifs XOR ou « ET ». On s'attend à r(F) = ∏ᵢ (2bᵢ − 3)!!, où bᵢ est l'arité du i-ème bloc maximal : c'est le nombre d'arbres binaires non plans à bᵢ feuilles étiquetées.
  - Le dénombrement des fonctions sans sortance multiple est publié dans la base {ET, OU, NON} (Hayes 1976 ; OEIS A005737). Il ne l'est pas dans B₂, avec XOR, et je n'ai pas trouvé la formule de r(F) imprimée.
  - Si l'inférence tient, log r est une somme sur les blocs et varie d'une fonction à l'autre : Λ resterait loin de 0 sur cette tranche, et R3 le contrôlerait exactement à n = 4 et 5.
- **Régime général : minorant par réassociation.** [Inférence.] Un bloc de b ≥ 3 entrées combinées par des portes XOR, ou par des portes « ET » sans sortance intermédiaire, se réassocie en (2b − 3)!! circuits de même taille et même fonction. Les portes intermédiaires restent distinctes, ce qui donne des classes distinctes. Donc r(F) ≥ ∏ (2bᵢ − 3)!! sur les blocs disjoints d'un circuit minimal fixé. L'issue (b) suivrait si le nombre de tels blocs avait, sous ν⁼ₘ, une dispersion qui tend vers l'infini et qui commande log r. C'est précisément ce que personne ne sait contrôler (§ 3, point 1).
- **Base restreinte aux huit types « ET ».** Le recâblage reste dans la base. Les réassociations de blocs « ET » subsistent ; celles des blocs XOR disparaissent, puisqu'un XOR coûte alors trois portes. La littérature examinée ne distingue pas ce cas, sauf par dualité avec la complexité multiplicative (§ 5).
- **Synthèse exacte, petites longueurs.** Lee 2019 (IWLS 2019, « Enumeration of minimum fanout-free circuit structures ») **compterait** les structures minimales distinctes par classe NPN jusqu'à cinq entrées, avec jusqu'à 523 circuits minimaux pour une classe. Je ne l'ai vu que dans un extrait de résultat de recherche, sans lire le texte (lien PDF), et le modèle semble restreint aux structures sans sortance multiple : **non vérifié**. Seidler 2022 (exposé de Rutgers, résumé lu) produit des circuits minimaux pour toutes les fonctions d'au plus quatre variables, sans dire s'il les compte. Knuth 2011 (TAOCP 4A, § 7.1.2) calcule le coût minimal de toutes les fonctions de quatre et cinq variables par classes NPN. Que ses « empreintes » (premières portes possibles des chaînes minimales) fournissent r(F), je le cite **de mémoire, non vérifié**. Ces sources serviraient de contrôle extérieur à R3, dans des conventions de comptage à préciser.

## 7. Autres références examinées et leurs limites

| Référence | Ce qu'elle établit | Pourquoi elle ne s'applique pas |
|---|---|---|
| Kozik 2008 ; Genitrini 2013 (arXiv:1305.0651, théorème 2.5 attribué à Kozik) ; Genitrini et Mailler 2015 | Arbres ET/OU aléatoires : P_n(f) ~ λ_f/n^(L(f)+1), f fixée, n → ∞ (n est ici le nombre de variables). Le texte précise que Kozik n'a démontré que l'ordre Θ, et seulement dans le modèle binaire plan. | La constante λ_f n'y est **pas** exprimée par le nombre d'arbres minimaux (vérifié sur ar5iv). Loi des descriptions, formules sans partage, régime f fixée. |
| Savický 1990 ; Lefmann 1997 ; Chauvin 2004 | Lois limites des formules aléatoires (déjà au carnet). | Loi des descriptions, n fixé. |
| Dingle 2018 (*Nature Communications* 9, 761) | Biais de simplicité : dans de nombreuses applications entrée-sortie, P(sortie) ≤ 2^(−a·K̃(x) − b), où K̃ approche la complexité (résumé lu). | Majorant de la loi des descriptions par la complexité ; pas de loi de la multiplicité sous l'uniforme des sorties. |
| Raman 2010 (*J. R. Soc. Interface* 8(55), 269–281) | Espace de 10⁴⁵ circuits logiques et 10¹⁹ fonctions : les circuits d'une même fonction forment de grands réseaux neutres ; leur robustesse varie très largement (notice et résumé lus). | Circuits de taille fixe, non minimaux ; mesure empirique. Indique seulement que la taille des préimages est très dispersée. |
| Tadaki 2010 (arXiv:1007.4294) | Nombre de mots de code de U⁻¹(s) pour une machine préfixe optimale (résumé lu). | Kolmogorov ; préimages entières, pas les seules descriptions minimales. |
| Lu 2021 (ICALP 2021, LIPIcs 198, 94:1–94:20) | Premier théorème de codage inconditionnel en complexité de Kolmogorov en temps borné (résumé lu). | Mesure en bits ; rien sur r(F). |
| Hoory 2005 ; Gay 2025 | Mélange des circuits réversibles aléatoires (déjà au carnet). | Loi des descriptions. |
| Jukna 2012, lemme 1.12 ; Shannon 1949 ; Lupanov 1958 | Majorant φ(n, t) ≤ t^t·e^(2t+4n), par le facteur t! des circuits sans automorphisme. | Précision 2^(O(t)) : laisse log r̄ indéterminé. |

## 8. Ingrédient manquant et lectures proposées

**Ingrédient manquant, nommé.** Une **queue inférieure de r(F) sous ν⁼ⱼ**, sur la fenêtre j ∈ (m − d, m] : ν⁼ⱼ(r < (1 − ε)·r̄) → 0 pour l'issue (a), ou ν⁼ⱼ(r < e^(−f)·r̄) → 0 pour un simple transfert d'événements rares. Il faut **aussi** une maîtrise de la loi du profil sous ρⱼ, l'uniforme sur les circuits minimaux. L'analogue de la source, un second moment E_ν⁼[r²]/r̄² → 1, demanderait de compter les **paires** de circuits minimaux d'une même fonction. Aucune source ne le fait. Dans le sens opposé, celui de l'issue (b), la tranche de lecture unique (§ 6) offre un terrain où r(F) est explicite.

**Branches où chercher ensuite** (proposées pour `lectures-necessaires.md`, que je n'ai pas modifié).
- Le **texte** de Lee 2019 et la thèse de doctorat de Seidler, pour des comptages publiés de circuits minimaux par classe NPN et leur convention.
- La décomposition canonique des fonctions de lecture unique dans B₂, avec XOR, et le comptage des formules qui la réalisent : suites de Hayes 1976, littérature des fonctions « read-once ».
- La **condensation** et la **contiguïté** (Bapst 2017 et ses suites), pour un critère de non-concentration utilisable dans le sens (b).
- Le texte de Chamon 2025, pour la définition précise des coups locaux et de la fragmentation.

## Références

Toutes les citations ci-dessous sont marquées par leur degré de vérification.

- Achlioptas 2008 · D. Achlioptas, A. Coja-Oghlan, « Algorithmic barriers from phase transitions », FOCS 2008, p. 793–802 ; arXiv:0803.2122. Déjà au carnet (BIB-07349). Théorème 6 (§ 5.1) et lemme 7 (annexe A.2) lus sur ar5iv le 6 décembre 2026.
- Bapst 2017 · V. Bapst, A. Coja-Oghlan, C. Efthymiou, « Planting colourings silently », *Combinatorics, Probability and Computing* 26 (2017), 338–366 ; arXiv:1411.0610. Page `abs/` lue.
- Brodsky 2008 · déjà au carnet (BIB-07324).
- Canetti 2024 · R. Canetti, C. Chamon, E. Mucciolo, A. Ruckenstein, « Towards general-purpose program obfuscation via local mixing », ePrint IACR, nº 2024/006. Page ePrint lue ; venue TCC 2024 d'après une notice dblp vue en résultat de recherche, non ouverte.
- Chamon 2025 · C. Chamon, A. E. Ruckenstein, E. R. Mucciolo, R. Canetti, « Circuit complexity and functionality: a thermodynamic perspective », *PNAS* 122, e2415913122 (2025) ; arXiv:2309.05731 (v1 de septembre 2023, v3 de juillet 2025). Page `abs/` lue.
- Chauvin 2004 · déjà cité au cycle 85 (ligne d'attente `2026-12-04-cyc85-litterature.csv`).
- Çalık 2019 · Ç. Çalık, M. Sönmez Turan, R. Peralta, « The multiplicative complexity of 6-variable Boolean functions », *Cryptography and Communications*, doi:10.1007/s12095-018-0297-2 ; ePrint 2018/002. Notice et résumé vus par recherche (NIST, ePrint) ; volume, pages et année de revue non vérifiés (2019 de mémoire).
- Dingle 2018 · K. Dingle, C. Q. Camargo, A. A. Louis, « Input–output maps are strongly biased towards simple outputs », *Nature Communications* 9, 761 (2018), doi:10.1038/s41467-018-03101-6. Notice et résumé vus par recherche.
- Find 2017 · M. G. Find, D. Smith-Tone, M. Sönmez Turan, « The number of Boolean functions with multiplicative complexity 2 », ePrint IACR, nº 2015/1041 ; *International Journal of Information and Coding Theory*, 2017 (volume et pages non vérifiés). Page ePrint lue.
- Genitrini 2013 · A. Genitrini, B. Gittenberger, V. Kraus, C. Mailler, « Associative and commutative tree representations for Boolean functions », arXiv:1305.0651 (mai 2013). Théorème 2.5 et la remarque sur Kozik lus sur ar5iv ; lieu de publication non relevé.
- Genitrini et Mailler 2015 · déjà au carnet (BIB-07330).
- Gowers 1996 · déjà au carnet (BIB-07331).
- Hayes 1976 · J. P. Hayes, « Enumeration of fanout-free Boolean functions », *Journal of the ACM* 23(4), 700–709, 1976, doi:10.1145/321978.321988. Référence lue sur la page OEIS A005737 (suite de Hayes, base ET, OU, NON) ; DOI vu en résultat de recherche ; texte non lu.
- Hoory 2005 · déjà au carnet (BIB-07333).
- Jukna 2012 · déjà au carnet (BIB-07005) ; lemme 1.12, p. 23, lu dans `bibliotheque/.extraits/jukna-2012/pages/p0035.txt`.
- Knuth 2011 · déjà au carnet (BIB-07298) ; § 7.1.2 cité de mémoire, non vérifié pour les « empreintes ».
- Kozik 2008 · déjà au carnet (BIB-07334).
- Lee 2019 · S.-Y. Lee (coauteurs non vérifiés), « Enumeration of minimum fanout-free circuit structures », IWLS 2019. Titre et contenu vus seulement dans un extrait de résultat de recherche ; texte non lu ; **non vérifié**.
- Lefmann 1997 · déjà cité au cycle 85 (ligne d'attente du 4 décembre).
- Lu 2021 · Z. Lu, I. C. Oliveira, « An efficient coding theorem via probabilistic representations and its applications », ICALP 2021, LIPIcs 198, 94:1–94:20. Notice et résumé vus par recherche (Dagstuhl, Warwick).
- Lupanov 1958 · déjà au carnet (BIB-07295).
- Raman 2010 · K. Raman, A. Wagner, « The evolvability of programmable hardware », *Journal of the Royal Society Interface* 8(55), 269–281, doi:10.1098/rsif.2010.0212 (en ligne en 2010). Notice et résumé vus par recherche.
- Savický 1990 · déjà au carnet (BIB-07339).
- Seidler 2022 · B. Seidler, « Minimal circuits for Boolean functions of few variables », exposé, Rutgers University, 7 avril 2022. Résumé lu sur la page de l'événement. Thèse de Rutgers (2023) signalée par recherche, non lue.
- Shannon 1949 · déjà au carnet (BIB-07296).
- Shen 2015 · A. Shen, « Around Kolmogorov complexity: basic notions and results », arXiv:1504.04955 (année d'après l'identifiant). Théorèmes 25 (§ 33) et 29 (§ 36) lus sur ar5iv.
- Tadaki 2010 · K. Tadaki, « Properties of optimal prefix-free machines as instantaneous codes », arXiv:1007.4294 ; atelier IEEE de théorie de l'information tenu à Dublin en 2010, d'après les commentaires arXiv. Page `abs/` lue.

**Contrôle bibliographique.** `python3 -B memoire/verifier_bibliographie.py laboratoire/02_LITERATURE/CYC-0086-litterature.md` signalait 21 citations manquantes, dont 3 faux positifs que j'ai reformulés (« Archive 2024 », « Archive 2015 », « Workshop 2010 »). Les 14 travaux absents de `memoire/bibliographie.csv` ont une ligne d'attente dans `memoire/bibliographie-a-integrer/2026-12-06-cyc86-litterature.csv` (ID vide, à importer par la direction). Deux d'entre eux échappent au contrôle automatique : Lu 2021, dont le nom a moins de trois lettres, et Çalık 2019, à cause du ı sans point. Avec `--registre` sur ce fichier : 38 citations repérées, 0 manquante.
