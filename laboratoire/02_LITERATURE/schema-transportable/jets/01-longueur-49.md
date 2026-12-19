# Schéma transportable · Le critère faux à la seule longueur calculée (repère 49)

Fiche de blocage traitée : `fiches/2026-11-28-blocage-critere-faux-a-la-seule-longueur-calculee.md`. Schéma : celui de la résolution de Riemann par relèvements thêta itérés (`fiches/2026-12-01-resolution-riemann-par-releves-theta-iteres.md`). Document de travail, non indexé.

## Questions et réponses

**Dans quel cadre restreint sait-on déjà que des tables faciles ressemblent à des tables au hasard pour tout petit test ?** Pour les circuits de profondeur constante (AC⁰), les formules et certains programmes de branchement. On y construit des générateurs pseudo-aléatoires dont chaque sortie est une table facile. C’est le cas modèle, l’analogue des corps finis.

**Quelle preuve de ce cas modèle a des ingrédients transportables ?** Celle qui passe par l’indépendance bornée. Un masque polynomial aléatoire de degré d rend la table masquée (2^(d+1) − 1)-indépendante, quelle que soit la fonction facile, comme la puissance de Frobenius donne gratuitement des zéros multiples. Le second ingrédient, « l’indépendance bornée trompe la classe », est propre à AC⁰. `[Inférence]`

**Où ce transport casse-t-il ?** Un circuit de taille nN calcule toute la forme normale algébrique de la table (transformée de Möbius). Il lit donc les coefficients de degré supérieur à d, que le masque ne touche pas. Le point de blocage nommé est le pseudo-aléa de la partie de haut degré de la forme normale d’une fonction facile. La rupture apparaît déjà pour AC⁰[⊕]. `[Inférence]`

## Le blocage en deux lignes

C-090 demande, pour chaque couple (c, β) fixé, des longueurs arbitrairement grandes où Bₙ + Rₙ ≤ 1/4. Au repère n = m = 49, les deux maxima valent presque 1 (C-124). La cause est la rigidité du régime m = n : un circuit qui dépend de ses 49 variables avec 49 portes n’a qu’une réutilisation en excès (fiche 42). [lu]

## A · Routes abandonnées

1. **Preuves naturelles** (Razborov et Rudich 1997). Une propriété des tables, facile à tester et fréquente, ne peut pas exclure P/poly si de bons générateurs pseudo-aléatoires existent (fiche 03) [lu]. C’est une impossibilité conditionnelle. Le critère est l’énoncé inverse : des tables faciles résistent à tout test de taille nN. Loff, Sherif, Talebanfard et Ugazio (arXiv 2606.12631, juin 2026) donnent une version sans hypothèse pour les preuves AC⁰-naturelles contre la profondeur d [résumé seulement].
2. **Techniques locales** (Chen et al., ITCS 2020). Les techniques connues survivent aux portes-oracles de faible arité, et les problèmes magnifiables ont de petits circuits à oracles (veille de localité) [lu]. Il s’agit d’une impossibilité démontrée pour cette famille de techniques. Dans le carnet, C-412 est réfutée : la borne de C-090 ne tient plus avec des portes-oracles (CYC-0061) [lu]. `[Inférence]` Une preuve de C-090 doit donc utiliser une propriété des portes ordinaires.
3. **Générateurs tirés d’une fonction difficile** (Nisan et Wigderson 1994) [de mémoire]. Route circulaire : il faut déjà une borne du même ordre. CYC-0063 obtient la marge stricte sous l’existence de fonctions pseudo-aléatoires, hypothèse qui entraîne déjà P ≠ NP [lu]. Route conditionnelle.
4. **Maillons inférieurs du carnet** (C-145, C-169, C-208, C-238). Ce sont des conditions nécessaires : elles peuvent réfuter C-090, jamais le prouver (fiche du plafond) [lu]. C-088 et C-126, qui demandent le critère à chaque longueur, sont réfutées. CYC-0015 conclut par « Portée et abandon » (fiche 48). La tentative est arrêtée.
5. **Infiniment souvent ou presque partout.** Le blocage de la borne à toute longueur a la même forme : la diagonalisation retardée ne donne la difficulté que de loin en loin (CYC-0067) [lu]. C-090 est « infiniment souvent », sa réfutation serait « presque partout ». Arrêtée faute d’outil.
6. **Générateurs contre AC⁰[p].** D’après Golovnev, Ilango, Impagliazzo, Kabanets, Kolokolova et Tal (ICALP 2019), on ne connaît pas de générateurs assez forts contre AC⁰[p]. Les auteurs passent donc par un autre mécanisme [résumé seulement]. La route est arrêtée faute d’outil, pas impossible.

## B · Cas modèles déjà résolus

| Cadre | Résultat | Source |
|---|---|---|
| AC⁰ | MCSP hors de AC⁰, borne superpolynomiale | Allender et al., SICOMP 2006 [résumé seulement, par Cheraghchi et al.] |
| AC⁰, CNF et DNF, formules | Générateurs « locaux », dont chaque sortie est une table de petite complexité : bornes superpolynomiales pour AC⁰, 2^(N^(1−o(1))) en profondeur deux, N^(3−o(1)) pour les formules de De Morgan | Cheraghchi, Kabanets, Lu, Myrisiotis, ICALP 2019, ECCC TR19-022 [résumé seulement] |
| AC⁰ de profondeur d | Générateur de Trevisan et Xue rendu local : ses sorties sont faciles et trompent AC⁰ sans hypothèse | Loff et al. 2026 [résumé seulement] |
| AC⁰[p] | exp(N^(0,49/d)), par le problème de la pièce biaisée et non par un générateur | Golovnev et al. 2019 [résumé seulement] |
| Lecteurs de degré e ou de profondeur affine d (carnet) | Densité d’au moins 2^(−e) ou 2^(−max(0, d−h)) pour toute couverture du support | CYC-0063, fiche « marge stricte » [lu] |
| Petite taille (carnet) | n = 3, m = 2 : le seuil 1/4 tient pour tout test | fiche 36 [lu], hors régime m ≥ n |

Même forme d’obstacle levée : une loi portée par des tables faciles trompe une classe de tests. Les formules (Hirahara et Santhanam 2017) et les programmes de branchement suivent le même schéma [résumé seulement]. Meilleur cas modèle : AC⁰, résolu par plusieurs mécanismes et portant directement sur Gap-MCSP.

## C · Preuve transportable

La fiche de blocage note un degré de liberté non exploité : le transfert n’utilise que le fait que la loi est portée par la partie OUI [lu]. `[Inférence]` On peut donc remplacer le masque affine ou quadratique par un masque polynomial aléatoire de degré d, si son coût tient dans a − m. Un polynôme de degré d coûte de l’ordre de d·nᵈ portes. Pour le quadratique, le carnet donne 2·binom(n, 2) (CYC-0011) [lu].

**Ingrédients de la preuve par indépendance bornée (cas AC⁰), et leur analogue général.**

| Ingrédient (AC⁰) | Analogue pour les DAG de taille nN | Où il casse |
|---|---|---|
| 1. Masque H de degré d : T = F ⊕ H est (2^(d+1) − 1)-indépendante, car le dual de Reed–Muller RM(d, n) a pour distance minimale 2^(d+1) [de mémoire]. Vérifié dans le carnet pour d = 1 : parité uniforme sauf sur les plats pairs (fiche 36) [lu]. | Identique, pour toute classe de tests. C’est l’analogue des coefficients en puissances p^μ-ièmes. | Ne casse pas. |
| 2. Coût du masque : pour une indépendance k = n^(O(profondeur)), il faut d = O(profondeur · log n), soit un coût 2^(O(log² n)), très inférieur à m = 2^(βn)/(cn). `[Inférence]` | Le masque peut aller jusqu’à un degré d’environ βn/log n avant d’épuiser m. `[Inférence]` | Ne casse pas. |
| 3. « Une loi k-indépendante trompe la classe » : Braverman (ECCC TR09-011, 2009), indépendance (log(s/ε))^(O(d²)), améliorée par Tal en (log(s/ε))^(O(d)) [résumé seulement]. La preuve repose sur des approximations par polynômes de petit degré, propres à AC⁰. | Faux pour les DAG : une porte XOR sur les 2^(d+1) points d’un sous-cube de dimension d + 1 lit un coefficient de degré d + 1 de F, inchangé par le masque. La transformée de Möbius rapide donne tous les coefficients en n·2^(n−1) XOR, soit au plus nN [de mémoire]. Le quotient de CYC-0011 est déjà écrit dans ces coordonnées t_S (brouillon CYC-0011) [lu]. | **Casse ici.** C’est l’analogue de la cohomologie de Deligne : un outil propre au cadre restreint. |
| 4. Les coefficients de degré > d de F ne servent pas : AC⁰ ne les voit pas. | Il faut que la partie de haut degré de la forme normale d’une fonction facile tirée uniformément soit pseudo-aléatoire contre les tests de taille nN appliqués après Möbius. Pour d = 2, c’est exactement Rₙ. C-411 dit qu’une hypothèse sur Rₙ seule suffit au transfert [lu]. | Le point de blocage est ici. |

**Point de blocage nommé.** Pour une fonction facile, le pseudo-aléa des coefficients de degré supérieur au masque, contre un lecteur qui dispose de la transformée de Möbius. `[Inférence]` La première classe où il apparaît est AC⁰[⊕], car une seule porte de parité y lit un coefficient de haut degré. C’est aussi la classe où, d’après Golovnev et al., la route des générateurs s’arrête [résumé seulement]. Au repère 49, le test cubique de CYC-0011 lit précisément ces coefficients (parités de cubes à trois directions) [lu].

Les autres preuves transportent moins : Loff et al. passent par le lemme de commutation [résumé seulement] ; Golovnev et al. utilisent que AC⁰[p] ne calcule pas la majorité, qu’un DAG calcule en O(N) portes [de mémoire].

## D · Propositions

L’ordre suit le coût estimé et la disponibilité des outils, du moins cher au plus cher. Il ne suit aucune proximité supposée avec P contre NP.

**D1 · Décider θₙ face à 1/4 (condition de réexamen de la fiche).** Il s’agit de borner |E_(m−d)|/|E_m| pour d = 2·binom(n, 2) + 3·binom(n, 3), à (c, β) fixé. Le contre-auditeur estime que ce rapport tend vite vers zéro, sans l’avoir vérifié [lu]. La question est de dire si C-133 peut réfuter C-090, ou si cette voie est close.
- Familles : combinatoire, compacité et limite. Départ : complexité et algorithmes. Accueil : combinatoire et graphes (énumération des fonctions de taille de circuit au plus m). Outil : comptage de Shannon et minorations du nombre de fonctions distinctes [de mémoire].
- Barrières : relativisation, preuves naturelles et algébrisation non analysées (aucune source lue). Outils classiques, cycle court.

**D2 · Le critère restreint aux lecteurs AC⁰, avec un masque de degré O(log n).** Démontrer, à toute longueur assez grande, Bₙ + Rₙ ≤ 1/4 quand le lecteur est AC⁰ de profondeur fixe et de taille nN, en remplaçant le masque quadratique par un masque de degré d = O(profondeur · log n). C’est la reprise du cas modèle par une preuve dont l’ingrédient 1 se transporte. Le résultat sur Gap-MCSP contre AC⁰ est déjà connu ; l’apport est le mécanisme et la mesure exacte du degré de masque nécessaire. `[Inférence]`
- Familles : transformation, probabilités. Départ : complexité et algorithmes. Accueil : information (codes de Reed–Muller, distance duale) et analyse (indépendance bornée, approximation polynomiale). Outil : théorème de Braverman, version de Tal.
- Barrières : preuves naturelles **soumis** (Loff et al. 2026 : les bornes fondées sur le lemme de commutation sont AC⁰-naturelles [résumé seulement]) ; relativisation et algébrisation non analysées.

**D3 · Le point de blocage dans la première classe où il apparaît : AC⁰[⊕] après Möbius.** Pour F tirée uniformément dans E_m, avec m ≫ n, les coefficients de degré d + 1 à 2d sont-ils indiscernables de bits uniformes pour un lecteur AC⁰[⊕] de taille nN ? `[Inférence]` Une réponse positive donnerait le premier cas restreint où l’ingrédient 4 est démontré. Une réponse négative transporterait le test cubique de 49 à une famille infinie de longueurs. La question attaque directement le point de blocage, comme les relèvements thêta attaquent la multiplicité.
- Familles : transformation, algébrisation. Départ : complexité et algorithmes. Accueil : algèbre (forme normale algébrique sur le corps à deux éléments, polynômes de petit degré) et analyse (Fourier d’ordre supérieur). Outil : approximation de Razborov et Smolensky par polynômes de petit degré [de mémoire], réduction au problème de la pièce biaisée de Golovnev et al. [résumé seulement].
- Barrières : preuves naturelles **soumis** pour les bornes de Razborov et Smolensky, que Razborov et Rudich classent parmi les preuves naturelles [de mémoire] ; relativisation et algébrisation non analysées. Coût élevé : aucun générateur adapté n’est connu.

**À vérifier** : les énoncés exacts (résumés seuls lus) ; la distance duale de RM(d, n) et le coût d’un masque de degré d ; sa compatibilité avec les seuils a et b du théorème 1.4.

## Ce que le carnet savait déjà

- `memoire.py mots "petite taille grandes longueurs extrapolation"` : aucune fiche avec tous les mots ; proches : la fiche de blocage, la fiche 42, la veille de localité, la veille Hirahara 2018 (lues, les deux veilles en partie).
- `memoire.py sens "Comment transporter un contre-exemple observé à une petite taille vers toutes les grandes tailles ?"` : liste peu discriminante (fiches 05, 13, 15, 17 à 20…), rien retenu.
- `mots_sens.py` sur les tables faciles masquées et les petits circuits : fiches 03 et 48, veille Hirahara (lues). Sur les générateurs inconditionnels contre une classe restreinte : fiche 03, méthode de magnification, **marge stricte** (CYC-0063), lues. Sur le transport d’une taille à l’autre (compacité, limite) : la fiche de blocage, la méthode polynomiale, le **blocage de la borne à toute longueur** (lu).
- Lus aussi : fiche 36, blocage du plafond, bilan CYC-0011, restriction entre longueurs (CYC-0061), détecteur unilatéral (CYC-0068), registre (C-088 à C-133, C-145, C-410 à C-415), familles de méthodes, carte des barrières.
- **Le carnet savait** : l’échec à 49 tient au régime m = n ; C-133 garantit une masse rejetée θₙ(1 − o(1)) ; C-090 ne survit pas aux portes-oracles (C-412) ; les lecteurs de petit degré ou de petite profondeur affine sont bornés sans condition ; la loi est libre dans la partie OUI.
- **Il ignorait** : les générateurs locaux pour MCSP contre AC⁰, les formules et AC⁰[p] ; l’indépendance bornée de Braverman ; la barrière naturelle sans hypothèse de 2026 ; le lien entre distance duale de Reed–Muller et masque.

Liens : [ECCC TR19-022](https://eccc.weizmann.ac.il/report/2019/022/) · [ECCC TR19-018](https://eccc.weizmann.ac.il/report/2019/018/) · [ECCC TR09-011](https://eccc.weizmann.ac.il/report/2009/011) · [arXiv 2606.12631](https://arxiv.org/abs/2606.12631).
