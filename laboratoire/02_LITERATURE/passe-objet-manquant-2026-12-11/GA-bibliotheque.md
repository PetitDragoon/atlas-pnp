# Passe sur l'objet manquant · G-A, bibliothèque : ce qui existe déjà

Statut — Rapport du bibliothécaire G-A, 11 décembre 2026, passe ciblée ouverte après l'[inventaire des transformations globales](../../../fiches/2026-12-09-inventaire-des-transformations-globales-trois-lois-du-vide.md). Travail sur pages de résumé, notices et pages HTML : aucun PDF n'a été ouvert ni téléchargé. Chaque résultat porte son statut de lecture. Les rapprochements de G-A sont marqués `[Inférence]`. Aucune piste n'est classée par sa proximité supposée avec P contre NP.
Relevé — 2026-12-11
Mots-clés — relativisation, vérification locale, algébrisation, relativisation affine, arithmétisation, somme contre quantificateur existentiel, semi-anneau, NP[S], machine de Turing sur semi-anneau, langages de feuilles, OptP, déquantification de Maslov, semi-anneau tropical, élimination des quantificateurs, ∃ℝ, o-minimalité, Nullstellensatz tropical, jeux à paiement moyen, caractéristique un, 𝔽₁, Beals–Thakur, produit de Cauchy, Mod_p P

## Questions et réponses

**Toutes les techniques connues qui ne relativisent pas passent-elles par des sommes ?** Non, mais presque. Deux familles n'arithmétisent pas : la vérification locale d'Arora, Impagliazzo et Vazirani, qui est un « pour tout » sur de petites fenêtres du tableau de Cook–Levin, et les séparations combinatoires du type TIME(n) ≠ NTIME(n). Leur non-relativisation dépend du mode d'accès à l'oracle (Fortnow 1994, théorème 5.5). Tous les autres résultats non relativisants recensés, y compris l'étape non relativisante de la méthode de Williams, passent par les preuves interactives ou le PCP, donc par une somme vérifiée.

**Le cadre des semi-anneaux met-il NP, #P et ⊕P dans une même construction ?** Oui, c'est publié. Kostolányi (arXiv 2312.10810, section 4) écrit NP = NP[𝔹], #P = NP[ℕ], ⊕P = NP[𝔽₂], MOD_kP par ℤ/kℤ, GapP = NP[ℤ] et OptP par un semi-anneau max-plus. Changer de semi-anneau change donc la classe, et le passage idempotent du comptage (ℕ) au maximum (max-plus) mène à OptP, qui reste du côté de NP (Krentel 1988). Aucun de ces travaux ne traite de la relativisation.

**La question de Beals et Thakur sur le produit en temps polynomial a-t-elle reçu une réponse publiée ?** Aucune n'a été trouvée. Le seul travail retrouvé qui reprend leur classification (Firicel 2010) mesure une autre complexité, celle des sous-mots, et juge le produit de Cauchy « a more difficult problem ». Le lemme du contradicteur F (le produit garde P si et seulement si Mod_q P = P) n'a pas d'antécédent trouvé, ce qui ne veut pas dire qu'il est nouveau.

## Ce que le carnet savait déjà

Recherche par le sens, `mots_sens.py --index ~/.cache/second-cerveau/pnp -k 10`, six questions :
- « Quelles techniques non relativisantes ne passent pas par l'arithmétisation et les sommes ? » : l'inventaire du 9 décembre, les résolutions IP = PSPACE et MA_EXP ⊄ P/poly, la [méthode de vérification locale](../../../fiches/2026-12-01-methode-verification-locale.md), la fiche 04 sur l'algébrisation.
- « Semi-anneau booléen, entiers et 𝔽₂ : NP, #P et ⊕P comme une même construction » : des familles de la veille OpenAI sans rapport direct (047, 058, 195), les [douze formes de P contre NP](../../../fiches/2026-11-29-formes-de-p-contre-np.md), l'état de l'art des problèmes à promesse booléens. Aucune fiche sur les classes paramétrées par un semi-anneau.
- « Élimination des quantificateurs, corps réels clos, existentielle théorie des réels et complexité » : l'inventaire (section « Ce qui reste à faire »), la fiche Riemann, la résolution des arbres algébriques par les composantes connexes. Aucune fiche sur ∃ℝ ni sur l'élimination des quantificateurs.
- « Déquantification de Maslov, semi-anneau tropical, limite à température nulle d'un compte » : l'inventaire seulement, puis des familles de la veille sans rapport.
- « Vérification locale du tableau de Cook–Levin et relativisation » : la méthode de vérification locale, les résolutions IP = PSPACE et PCP.
- « Produit de Cauchy de séries formelles sur un corps fini et Mod_q P, Beals Thakur » : les sources des fiches Riemann et Stepanov–Bombieri, l'inventaire. Rien d'autre.

Recherche par les mots, `memoire.py mots` : « tropical » ne rend rien ; « Maslov », « existentielle des réels » et « Beals » ne rendent que l'inventaire ; « semi-anneau », « Tarski », « o-minimal », « corps à un élément » et « provenance » ne rendent que des fiches sans rapport, où le mot apparaît en passant ; « Mod_q » rend la résolution de la parité hors de AC⁰[p] et le blocage « lire une séparation algébrique sur les bits ».

Lus en entier : la fiche de l'inventaire ; la [carte des transformations et des barrières](../transformations-et-barrieres/2026-12-01-carte.md) ; la méthode de vérification locale ; la [lecture des PDF du 11 décembre](../inventaire-transformations-globales-2026-12-09/lecture-pdf-2026-12-11.md) ; les notes de la direction de cette passe. Lu en partie : [barrières retournées](../barrieres-retournees.md), sections 1 et 3 et la synthèse.

Ce que le carnet établissait :
- la vérification locale ne relativise pas avec la bande de requête, et relativise avec un accès par pointeurs (Fortnow 1994, théorème 5.5, lu par le carnet) ;
- l'algébrisation couvre IP = PSPACE, MIP = NEXP et MA_EXP ⊄ P/poly ; la lecture axiomatique d'Impagliazzo, Kabanets et Kolokolova et la relativisation affine d'Aydinlioğlu et Bach étaient notées en résumé ;
- Aaronson et Wigderson se disent « comparativement silencieux » sur les techniques non relativisantes qui n'arithmétisent pas (§ 9, lu par le carnet) ;
- Beals et Thakur : clôture des classes d'espace par somme, produit et inverse, question ouverte sur les classes de temps.

Le carnet n'avait rien sur les classes définies sur un semi-anneau, la déquantification, la géométrie tropicale, ∃ℝ, l'o-minimalité ou 𝔽₁ dans un cadre de complexité.

## Bloc 1 · Les techniques qui ne relativisent pas, et leur nature

**1.1 · La vérification locale (Arora, Impagliazzo et Vazirani).** Ils proposent un axiome, le « principe de vérification locale », qui, ajouté à leurs axiomes relativisants, implique les nouveaux résultats non relativisants. Par Cook–Levin, NP est la classe des langages qu'un vérifieur universel décide en temps logarithmique ; avec une bande de requête, ce vérifieur ne peut pas interroger l'oracle sur des mots de longueur polynomiale.
- Source : manuscrit « Relativizing versus Nonrelativizing Techniques: The Role of Local Checkability », version en ligne [PDF](https://people.eecs.berkeley.edu/~vazirani/pubs/relativizing.pdf). Statut : PDF non ouvert dans cette passe ; contenu repris du résumé lu par le carnet le 3 décembre et des notices du moteur de recherche.
- Fortnow, « The Role of Relativization in Complexity Theory », *Bull. EATCS* 1994 : avec un accès par pointeurs, NPᴬ = PFCHKᴬ(log n) pour tout A (théorème 5.5), et l'explication se déplace vers les propriétés algébriques. Statut : lu par le carnet (fiche de méthode), non relu ici.
- Impagliazzo, Kabanets et Kolokolova précisent la portée de cet axiome : il « restricts the oracle power to NP cap co-NP » ([page Dagstuhl](https://drops.dagstuhl.de/entities/document/10.4230/DagSemProc.09421.3), résumé lu).
- `[Inférence]` C'est la seule lecture non relativisante de la structure locale d'un calcul trouvée dont la forme logique est un « pour tout » sur des fenêtres, et non une somme. Aucun texte lu ne dit si P contre NP est indépendant de cet axiome. Le résultat d'indépendance publié porte sur l'axiome arithmétique (1.3).

**1.2 · L'algébrisation (Aaronson et Wigderson).** Une simulation reçoit, en plus de l'oracle, son prolongement de bas degré sur un corps ou un anneau fini. Les résultats non relativisants fondés sur l'arithmétisation (IP = PSPACE, MIP = NEXP) algébrisent ; P contre NP et NEXP contre P/poly exigent des techniques non algébrisantes.
- Source : ECCC TR08-005, [résumé](https://eccc.weizmann.ac.il/report/2008/005) ; STOC 2008 ; *ACM TOCT* 1(1), 2009. Statut : résumé lu ; sections 9 à 11 lues par le carnet le 3 décembre.
- Formule du résumé : « all known non-relativizing results based on arithmetization ».

**1.3 · L'approche axiomatique (Impagliazzo, Kabanets et Kolokolova).** Ils ajoutent à la théorie relativisante d'Arora, Impagliazzo et Vazirani un axiome de vérifiabilité arithmétique : tout langage de NP a un vérifieur qui est un polynôme de bas degré, efficacement calculable, sur les entiers.
- Ce qui s'en déduit : IP = PSPACE, MA_EXP ⊄ P/poly, la plupart des effondrements et séparations algébrisants.
- Ce qui ne s'en déduit pas : P contre NP, NP contre BPP ; l'axiome ne suffit pas non plus pour NEXP = MIP.
- L'axiome tient relativement à des oracles arbitrairement puissants, car les oracles algébriques de Fortnow le satisfont.
- Source : STOC 2009, p. 695–705 ; *Dagstuhl Seminar Proceedings* 09421, 2010, [page](https://drops.dagstuhl.de/entities/document/10.4230/DagSemProc.09421.3). Statut : résumé lu ; la page des auteurs à Simon Fraser n'a pas répondu.

**1.4 · La relativisation affine (Aydinlioğlu et Bach).** Un oracle affine est l'image de la chaîne caractéristique d'un langage par un code correcteur. Tout énoncé qu'Aaronson et Wigderson déclarent algébrisant relativise affinement, avec une preuve affinement relativisante. Les énoncés non algébrisants n'ont pas de telle preuve dans le modèle classique. Le cadre traite NEXP contre P/poly, où l'approche axiomatique échoue.
- Source : ECCC TR16-040, révision 3, [résumé](https://eccc.weizmann.ac.il/report/2016/040) ; *ACM TOCT* 10(1), 2018, d'après une citation tierce. Statut : résumé lu.

**1.5 · Des codes à la place des polynômes (Meir).** IP = PSPACE se démontre avec des codes correcteurs généraux et leurs produits tensoriels, au lieu de polynômes de bas degré.
- Source : ECCC TR10-137, [résumé](https://eccc.weizmann.ac.il/report/2010/137) ; *SIAM J. Comput.* 42(1), 2013, p. 380–403. Statut : résumé lu. Le résumé ne dit pas si la preuve garde une structure de somme.
- `[Inférence]` Remplacer les polynômes par des codes ne sort pas du monde des codes, que la relativisation affine (1.4) couvre précisément.

**1.6 · L'étape non relativisante de la méthode de Williams.** Vyas et Williams écrivent que les preuves connues du passage « algorithme SAT rapide ⇒ borne de circuits » ne relativisent pas parce qu'elles emploient les preuves interactives et le PCP. Ils construisent des oracles où les hypothèses algorithmiques génériques tiennent et où les conclusions échouent : CAPP dans P avec EXP^NP à petits circuits, ou SAT en temps « demi-exponentiel » avec EXP à petits circuits.
- Source : ITCS 2023, LIPIcs 251, 99:1–99:26, doi:10.4230/LIPIcs.ITCS.2023.99, [page](https://drops.dagstuhl.de/opus/volltexte/2023/17602/). Statut : résumé lu.
- `[Inférence]` La seule borne de circuits que le carnet donne comme échappant aux trois barrières (NEXP ⊄ ACC⁰) tire donc sa non-relativisation d'une étape arithmétisée. Sa partie propre, l'algorithme pour ACC, passe par les représentations polynomiales de Yao et de Beigel–Tarui, qui sont aussi des sommes (de mémoire, non vérifiée dans cette passe).

**1.7 · Les séparations combinatoires.** TIME(n) ≠ NTIME(n) (Paul, Pippenger, Szemerédi et Trotter 1983) et TIME(f) ≠ SPACE(f) (Hopcroft, Paul et Valiant 1977) sont cités comme non relativisants sans arithmétisation. Leur statut dépend du mécanisme d'accès à l'oracle. Statut : de mémoire pour les articles ; le carnet les tient d'Aaronson et Wigderson, § 9.

**1.8 · Les autres revues.** Allender, « Oracles versus proof techniques that do not relativize », SIGAL 1990, LNCS, p. 39–52 : bilan des techniques non relativisantes de l'époque, et défense de l'information que donnent les oracles. Statut : notice seulement. Garcia, arXiv 2601.09702 (janvier 2026), affirme une « semi-relativisation » qui séparerait P et NP sans relativiser. Statut : résumé lu ; texte d'un seul auteur, non relu ni évalué, et de nature à faire une annonce. Il n'entre dans aucune conclusion.

**1.9 · Caractériser ce qui relativise, pour des classes « à quantificateur ».** Le théorème de Bovet, Crescenzi et Silvestri, et indépendamment de Vereshchagin, relie l'inclusion de deux classes définies par langages de feuilles relativement à tout oracle (inclusion « robuste ») à une réduction en temps polylogarithmique entre les langages de feuilles.
- NP est la classe du langage de feuilles « au moins un 1 », ⊕P celle de « nombre impair de 1 ».
- Sources : Bovet, Crescenzi et Silvestri, *TCS* 104, 1992, p. 263–283, doi:10.1016/0304-3975(92)90125-Y (notice seulement) ; Vereshchagin, *Izv. RAN Ser. Mat.* 57(2), 1993, p. 51–90, trad. *Izvestiya Math.* 42, 1994, p. 261–298, [notice](https://www.mathnet.ru/eng/im878), dont le résumé dit trouver « all relativizable inclusions » entre de nombreuses classes ; énoncé du théorème lu dans le résumé de Glaßer, Travers et Wagner, ECCC TR05-035, qui en donne l'analogue non équilibré ([page](https://eccc.weizmann.ac.il/report/2005/035)).
- `[Inférence]` C'est la caractérisation la plus nette trouvée de ce qui relativise : pour ces classes, une inclusion vaut sous tout oracle exactement quand une réduction locale, en temps polylogarithmique, existe entre les « agrégateurs » des feuilles. Changer seulement d'agrégateur, OU, somme modulo 2 ou maximum, laisse donc dans un monde où tout se décide par oracle.

**Réponse au bloc 1.** Les techniques non relativisantes connues ne passent pas toutes par des sommes : la vérification locale et les séparations combinatoires n'en utilisent pas. Mais celles qui produisent des théorèmes forts (IP = PSPACE, MIP = NEXP, PCP, MA_EXP ⊄ P/poly, l'étape interactive de Williams) passent toutes par l'arithmétisation ou par des codes que la relativisation affine couvre. Aucune caractérisation générale de « ce qui rend une technique non relativisante » n'a été trouvée au-delà des axiomatiques d'Arora, Impagliazzo et Vazirani et d'Impagliazzo, Kabanets et Kolokolova, et du théorème des langages de feuilles.

## Bloc 2 · Les semi-anneaux et les classes de complexité

**2.1 · NP[S] (Kostolányi).** NP[S] est la classe des séries calculées en temps polynomial par des machines de Turing pondérées sur le semi-anneau S. Correspondances, section 4 :
- NP = NP[𝔹] (exemple 4.2) ; #P = NP[ℕ] (4.3) ; ⊕P = NP[𝔽₂] (4.4) ; MOD_kP par les supports sur ℤ/kℤ (4.5) ; GapP = NP[ℤ] (4.6) ;
- les langages flous par ([0,1], max, t-norme) (4.7) ; NPMV par le semi-anneau des langages finis (4.8) ;
- OptP par un semi-anneau max-plus de mots binaires (4.10), et OptP[O(log n)] par ℕ_max (4.11).
- Résultats : une version pondérée de SAT est complète pour NP[S] quand S est finiment engendré ; FP[S] est défini comme analogue de P.
- Source : P. Kostolányi, arXiv 2312.10810, v2 du 17 août 2024, [HTML](https://arxiv.org/html/2312.10810v2). Statut : lu en partie (sections 1 à 7 du HTML ; la fin non lue). La relativisation, le théorème de Toda et la déquantification n'y apparaissent pas.

**2.2 · Machines de Turing sur semi-anneau (Eiter et Kiesel).** Elles résolvent des problèmes de somme de produits sur un semi-anneau R traité en boîte noire, et définissent NP(R). Selon le semi-anneau, NP(R) est au moins aussi dur que NP ou que Mod_pP, et en général peu probablement dans FPSPACE(poly) ; pour de larges sous-classes de semi-anneaux, il se réduit à NP, Mod_pP et #P.
- Sources : *JAIR* 77, 2023, p. 207–293, doi:10.1613/jair.1.13970, [page](https://jair.org/index.php/jair/article/view/13970) ; version courte AAAI 2021, vol. 35(7), p. 6304–6311. Statut : résumé lu (notices).

**2.3 · Théorème de Fagin sur semi-anneau.** Badia, Droste, Eiter, Kiesel, Noguera et Paul améliorent le modèle d'Eiter et Kiesel et montrent que NP∞(R), pour R commutatif, est exactement ce que définit une logique existentielle du second ordre pondérée, à prédicats annotés dans R ; ils réparent des résultats erronés du travail antérieur. Badia, Droste, Noguera et Paul caractérisent NP[S], FP[S], FPLOG[S], FPSPACE[S] par des logiques pondérées, versions pondérées de Fagin, Immerman–Vardi et Abiteboul–Vianu–Vardi ; le théorème de type Fagin vaut sans ordre quand S est idempotent et commutatif.
- Sources : arXiv 2507.18375 (v2, avril 2026), [résumé](https://arxiv.org/abs/2507.18375) ; arXiv 2404.17784 (avril 2024), [résumé](https://arxiv.org/abs/2404.17784). Statut : résumés lus.

**2.4 · NP sur un semi-anneau, au sens de Blum, Shub et Smale.** Barlag et huit coauteurs caractérisent ce NP par la logique existentielle du second ordre sous la sémantique de Grädel et Tannen. La satisfiabilité propositionnelle en sémantique de semi-anneau y est complète, et la théorie existentielle du premier ordre du semi-anneau est complète pour la partie booléenne de ce NP.
- Source : arXiv 2509.26214 (septembre 2025), [résumé](https://arxiv.org/abs/2509.26214). Statut : résumé lu.
- `[Inférence]` Ce dernier énoncé est l'analogue sur un semi-anneau quelconque de « ∃ℝ pour les réels » (bloc 3.1).

**2.5 · Provenance (Green, Karvounarakis et Tannen).** Bases incomplètes, probabilistes, sémantique des sacs et provenance « why » relèvent d'un même cadre de relations annotées dans un semi-anneau commutatif ; les polynômes à coefficients entiers ℕ[X] donnent la provenance la plus générale ; extension à datalog par séries formelles.
- Source : PODS 2007, p. 31–40, doi:10.1145/1265530.1265535. Statut : résumé lu (notices). La sémantique de Grädel et Tannen pour la logique du premier ordre (arXiv 1712.01980) est citée de mémoire, non vérifiée.

**2.6 · Langages de feuilles.** Voir 1.9. La classe est fixée par un langage sur la chaîne des feuilles de l'arbre de calcul. Wagner, « Leaf Language Classes », MCU 2004, LNCS 3354, p. 60–81, doi:10.1007/978-3-540-31834-7_5 (notice seulement, par Wikipédia). Beigel et Gill, *TCS* 103, 1992 : Mod_{p^k}P = Mod_pP pour p premier (énoncé lu dans une notice secondaire, théorème non relu).

**Réponse au bloc 2.** NP, #P et ⊕P sont bien une même construction sur 𝔹, ℕ et 𝔽₂ ; c'est publié et systématisé depuis 2021 (Eiter et Kiesel, Kostolányi, Badia et coauteurs, Barlag et coauteurs). Le semi-anneau max-plus donne OptP. Aucun de ces travaux ne pose de question de relativisation ni ne compare ce que chaque semi-anneau « voit » d'un oracle.

## Bloc 3 · Les branches où « il existe » est natif

### 3.1 · Élimination des quantificateurs, corps réels clos, ∃ℝ

- **Tarski–Seidenberg et Collins.** Décidabilité de la théorie des corps réels clos par élimination des quantificateurs (Tarski 1951) ; décomposition cylindrique algébrique (Collins 1975). De mémoire, non vérifiées.
- **Borne inférieure.** Davenport et Heintz : l'élimination des quantificateurs réelle peut exiger un espace, donc un temps, doublement exponentiel, et ce comportement est intrinsèque. *J. Symb. Comput.* 5(1–2), 1988, p. 29–35, doi:10.1016/S0747-7171(88)80004-X. Statut : résumé lu (notice).
- **Algorithmes.** Grigoriev et Vorobjov, systèmes d'inégalités polynomiales en temps sous-exponentiel, *J. Symb. Comput.* 5, 1988, p. 37–64 (notice seulement). Heintz, Roy et Solernó, élimination doublement exponentielle en le nombre de variables et très parallélisable, *Bull. SMF* 118(1), 1990, p. 101–126, doi:10.24033/bsmf.2138, [Numdam](https://www.numdam.org/item/BSMF_1990__118_1_101_0) (résumé lu). Basu, Pollack et Roy séparent coût algébrique (degrés) et coût combinatoire (nombre de polynômes), *JACM* 43(6), 1996, p. 1002–1045, doi:10.1145/235809.235813 (résumé lu).
- **La classe ∃ℝ.** Problèmes qui se réduisent à la théorie existentielle des réels. NP ⊆ ∃ℝ ⊆ PSPACE, la seconde inclusion par Canny (STOC 1988), aucune n'étant connue stricte. Schaefer et Štefankovič montrent la robustesse de la définition (inégalités strictes), *Theory Comput. Syst.* 60, 2017, [PDF non ouvert](https://www.cs.rochester.edu/users/faculty/stefanko/Publications-new/J35.pdf). Compendium : Schaefer, Cardinal et Miltzow, arXiv 2407.18006. Statut : notices et résumés.
- **∃ℝ relativise des deux côtés.** Meer et Wurm donnent des oracles qui séparent NP de ∃ℝ et d'autres qui ne les séparent pas, à la manière de Baker, Gill et Solovay ; ils prouvent aussi un théorème de Ladner et une caractérisation descriptive de ∃ℝ. CiE 2025, LNCS 15764, p. 305–320, [arXiv 2502.00680](https://arxiv.org/abs/2502.00680). Statut : résumé lu.
- **Modèle de Blum, Shub et Smale.** Emerson, *TCS* 133(1), 1994, p. 15–22, doi:10.1016/0304-3975(94)00068-9 : relativisations de P = NP sur les réels et les anneaux ordonnés (notice seulement, contenu non vu). Gaßner construit des oracles qui rendent P et NP égaux ou distincts dans le modèle de Blum, Shub et Smale (mentionnée par le moteur, non vue ; de mémoire pour la référence). Chapuis et Koiran, *APAL* 99, 1999, p. 1–49 : P-saturation et P-stabilité ; une structure o-minimale qui élimine les quantificateurs est A-saturée au niveau non uniforme (résumé lu).
- `[Inférence]` Passer de NP à « il existe un réel » ne sort pas de la relativisation : Meer et Wurm l'établissent pour NP contre ∃ℝ. La piste « corps réels clos » de la direction rencontre donc la loi 2 de l'inventaire dans sa forme la plus directe.

### 3.2 · O-minimalité et complexité

- **O-minimalité « nette ».** Binyamini, Novikov et Zak attachent à chaque ensemble définissable un format et un degré, analogues de la dimension et du degré algébrique ; une décomposition cellulaire nette n'est pas connue en général ; ils obtiennent une réduction suffisante pour les bornes de Betti. arXiv 2209.10972. Statut : résumé et extraits seulement ; auteurs relevés sur les extraits.
- **Dimension VC.** Karpinski et Macintyre, bornes polynomiales sur la dimension VC des réseaux sigmoïdes et pfaffiens, sans passer par l'o-minimalité. *JCSS* 54(1), 1997, p. 169–176 (référence de mémoire ; contenu d'après les extraits).
- Chapuis et Koiran (3.1) relient o-minimalité et saturation dans le modèle de Blum, Shub et Smale.
- `[Inférence]` L'o-minimalité sert en complexité par des bornes de comptage topologique (Betti, cellules, dimension VC), c'est-à-dire encore des nombres. Aucun travail trouvé n'en tire une borne contre des calculs booléens uniformes.

### 3.3 · Analyse idempotente et déquantification de Maslov

- **Définition.** Pour h > 0, sur ℝ ∪ {−∞}, u ⊕_h v = h·ln(e^{u/h} + e^{v/h}) et la multiplication est l'addition ; l'application x ↦ h·ln x identifie ce semi-anneau à ℝ₊. Quand h → 0, ⊕_h tend vers max et l'on obtient ℝ_max.
- Litvinov signale aussi que des problèmes d'intervalles de l'algèbre linéaire idempotente sont polynomiaux, alors que leurs analogues classiques sont en général NP-difficiles (§ 13), et propose des algorithmes « universels » indépendants du semi-anneau (§ 12).
- Source : G. L. Litvinov, arXiv math/0507014, [HTML](https://ar5iv.labs.arxiv.org/html/math/0507014), § 2, 12, 13 ; annoncé au *Journal of Mathematical Sciences*. Statut : lu en partie. Version courte : arXiv math/0501038, *Contemp. Math.* 377, 2005 (notice).
- **Ce qui existe en complexité.** OptP est NP[max-plus] (Kostolányi, ex. 4.10). Krentel a défini OptP : TSP, sac à dos et programmation linéaire 0-1 y sont complets ; MAX-SAT est complet pour OptP[O(log n)] ; toute fonction de FP^NP est une fonction de OptP suivie d'un calcul polynomial. *JCSS* 36(3), 1988, p. 490–509, doi:10.1016/0022-0000(88)90039-6. Statut : notices et citations secondaires.
- `[Inférence]` Les deux faits réunis disent : la limite à température nulle d'un comptage de témoins pondérés (#P sur ℕ, ou ses poids exponentiels) est un problème d'optimisation de OptP, calculable avec un oracle NP. La déquantification ramène bien du côté de NP, pas de ⊕P. Ce rapprochement n'a été trouvé écrit nulle part.

### 3.4 · Géométrie tropicale et complexité

- **Circuits tropicaux.** Portes (min, +) ou (max, +) ; la plupart des programmes dynamiques sont des circuits tropicaux. Hiérarchie de puissance : booléen monotone ≤ tropical ≤ arithmétique monotone. Jukna, *Theory Comput. Syst.* 57(1), 2015, p. 160–194, doi:10.1007/s00224-014-9574-4, [arXiv 1406.3065](https://arxiv.org/abs/1406.3065). Statut : résumé lu. Jerrum et Snir (*JACM* 1982) : le permanent exige des circuits monotones exponentiels, y compris sur le semi-anneau tropical (d'après une citation secondaire relevée par le moteur ; de mémoire pour la référence).
- **VP et VNP sur min-plus.** Komarath, Mittal et Sarma définissent un analogue de VNP par des « min-sommes » sur l'hypercube à valeurs {∞, 0}, isomorphe au semi-anneau booléen.
  - Théorème 1 : si le nombre de variables complémentées est ω(log n), VP ≠ VNP ; s'il est O(log n), VP = VNP.
  - Le permanent et les cycles hamiltoniens sont dans cette classe, et le permanent n'est pas complet sur ℝ₊ par projections (d'après Grochow).
  - Les min-sommes sur des ABP de largeur 2 suffisent à engendrer la classe.
  - ICALP 2026, LIPIcs 374, 132, doi:10.4230/LIPIcs.ICALP.2026.132, [page](https://drops.dagstuhl.de/storage/00lipics/lipics-vol374-icalp2026/html/LIPIcs.ICALP.2026.132/LIPIcs.ICALP.2026.132.html). Statut : page HTML lue.
  - `[Inférence]` C'est un « il existe » algébrique natif (le min sur des bits ∞/0), mais dans un modèle monotone où les séparations sont déjà connues : il éclaire, il ne transporte pas la classe P.
- **Nullstellensatz tropical.** Grigoriev et Podolskii : version duale effective, la version directe échouant déjà en une variable ; borne de l'ordre de la somme des degrés sur ℝ ; version primaire aussi. *Discrete Comput. Geom.* 59(3), 2018, p. 507–552, doi:10.1007/s00454-018-9966-3, [arXiv 1409.6215](https://arxiv.org/abs/1409.6215). Statut : résumé lu.
- **Polyèdres tropicaux et jeux.** Akian, Gaubert et Guterman : les problèmes de décision de la convexité tropicale se réduisent à des jeux à paiement moyen ; le rang tropical égale le nombre maximal de lignes tropicalement indépendantes. *IJAC* 22(1), 2012, [arXiv 0912.2462](https://arxiv.org/abs/0912.2462). Allamigeon, Gaubert et Katz : décider si une inégalité tropicale découle d'une famille finie équivaut en temps polynomial à résoudre un jeu à paiement moyen, [arXiv 1004.2778](https://arxiv.org/abs/1004.2778). Statut : résumés lus.
- `[Inférence]` Les jeux à paiement moyen sont dans NP ∩ coNP (de mémoire, non vérifié ici). La géométrie tropicale mène donc à des problèmes « existentiels et universels à la fois », pas à NP-complet.

### 3.5 · La caractéristique un et 𝔽₁

- Connes et Consani relient la caractéristique un à l'analyse idempotente et à la géométrie tropicale, et adaptent la construction de Witt en caractéristique un ; ils y voient un lien avec l'entropie et la thermodynamique. arXiv 0911.3537, actes d'un colloque Jami de mars 2009. Statut : résumé lu.
- Dans « Geometry of the Arithmetic Site », le semi-corps booléen 𝔹 = {0, 1} est le plus petit semi-corps de caractéristique un ; *Adv. Math.* 291, 2016, arXiv 1502.05580. Dans « Homological algebra in characteristic one », les semi-modules sur 𝔹 jouent le rôle des groupes abéliens ; *Higher Structures* 3(1), 2019, p. 155–247. Statut : extraits du moteur seulement.
- **Lien avec le calcul.** Aucun travail trouvé. Wikipédia mentionne un lien suggéré entre 𝔽₁ et la conjecture des jeux uniques, par un billet de Kalai du 10 janvier 2018 (billet non vu). Lipton et Regan (blog, 23 août 2012) parlent de « mysticisme » utile, sans proposition formelle ; la seule idée concrète est de traiter ℤ_m comme un corps contre ACC⁰. Statut : billet de Lipton lu.
- `[Inférence]` Le semi-corps 𝔹, base de la caractéristique un, est exactement le semi-anneau de NP = NP[𝔹] (bloc 2). Ce rapprochement n'est écrit dans aucune source trouvée.

### 3.6 · Du comptage à la décision par une limite

- Littérature de complexité : Stockmeyer (comptage approché avec un oracle NP), Valiant et Vazirani (réduction probabiliste de NP à l'unicité, donc à ⊕P), Toda (PH ⊆ P^#P). De mémoire, non vérifiés dans cette passe ; le carnet cite déjà Toda 1991.
- Krentel (3.3) et Kostolányi (2.1) donnent le côté « limite idempotente » : max-plus, donc OptP.
- En physique, le régime à température nulle d'une fonction de partition d'Ising est l'état fondamental, et l'algèbre tropicale le rend accessible (résumé d'un article de 2022 relevé par le moteur ; auteurs non relevés, donc rien n'en est retenu ici).
- Aucun travail trouvé ne définit une classe de complexité par une limite h → 0 d'un comptage, ni ne pose la question de la relativisation pour une telle limite.

## Bloc 4 · Contrôle d'antériorité du lemme de Beals et Thakur

**Énoncé contrôlé.** Le produit de Cauchy de deux séries formelles sur 𝔽_q dont le N-ième coefficient se calcule en temps polynomial en log N reste-t-il dans cette classe si et seulement si Mod_q P = P ?

**Ce qui a été trouvé.**
- Beals et Thakur, IMRN 1998, no 15 : clôture des classes d'espace (DSPACE, NSPACE, S(n) ≥ n) par somme, produit et inverse ; question ouverte sur les classes de temps. Lu par la direction le 11 décembre ; [PDF non ouvert](https://www.sas.rochester.edu/mth/sites/dinesh-thakur/bealsthakur.pdf) dans cette passe.
- Firicel, arXiv 1001.2548 (2010) : reprend la classification de Beals et Thakur, mais sa classe 𝒫 est celle des séries de complexité de sous-mots polynomiale, pas de temps polynomial. Elle prouve la clôture par somme, produit de Hadamard, dérivée et opérateur de Cartier, et renvoie le produit de Cauchy à une dernière section de remarques. Statut : lu en partie (HTML, sections 1 à 4 ; section 5 non lue).
- Bostan, Caruso, Christol et Dumas : pour une série algébrique sur un corps fini, le N-ième coefficient se calcule en un nombre d'opérations linéaire en log N. *Open Book Series* 2, 2019, p. 119–135, [arXiv 1806.06543](https://arxiv.org/abs/1806.06543). Statut : résumé lu. Avec le théorème de Christol (de mémoire) et la stabilité des séries algébriques par produit, `[Inférence]` le produit reste dans la classe pour la sous-classe des séries algébriques. Cela n'entre pas en conflit avec le lemme, qui porte sur des séries générales.
- Datta et Pratap, arXiv 1112.4295 : bits des nombres algébriques réels, dans la hiérarchie de comptage quand la position est donnée en binaire. Le résumé ne cite pas Beals et Thakur et ne traite pas des séries sur un corps fini.
- Beigel et Gill : Mod_{p^k}P = Mod_pP pour p premier (notice secondaire).

**Verdict.** Aucune réponse publiée à la question de Beals et Thakur sur les classes de temps n'a été trouvée, et aucun énoncé de la forme « produit de Cauchy dans P ⟺ Mod_q P = P ». « Non trouvé » ne veut pas dire « nouveau » : la recherche des citations de Beals et Thakur n'a rendu qu'un seul travail (Firicel), faute d'index de citations accessible.

**Deux remarques pour le contradicteur.** `[Inférence]`
- Pour q = p^k, une somme dans 𝔽_q se calcule coordonnée par coordonnée dans 𝔽_p. La condition naturelle paraît donc être Mod_p P = P, avec p la caractéristique. Avec Beigel et Gill, cela coïncide avec Mod_q P au sens de ℤ/qℤ ; l'énoncé du lemme gagnerait à préciser lequel des deux il vise.
- Le lemme est l'analogue modulaire d'un fait folklorique, de mémoire et non vérifié : FP est clos par sommation exponentielle si et seulement si FP = #P. Cela renforce l'idée qu'il est « immédiat une fois posé ». L'antériorité exacte reste à trouver dans les cours sur les classes de comptage.

## Vérification des pistes de la direction

| Piste de la direction | Ce que dit la littérature trouvée |
|---|---|
| Élimination des quantificateurs en théorie des modèles | Algorithmes doublement exponentiels et borne inférieure du même ordre (3.1). Aucun usage trouvé contre les barrières. |
| Semi-anneaux idempotents, déquantification de Maslov | Le cadre existe (2.1, 3.3). Le passage idempotent de #P donne OptP, du côté de NP. Classes définies par des machines, donc relativisables `[Inférence]`. |
| Corps réels clos | ∃ℝ relativise des deux côtés face à NP (Meer et Wurm 2025). |
| Circuits tropicaux comme modèle monotone restreint | Confirmé (Jukna 2015). VP ≠ VNP sur min-plus selon le nombre de variables complémentées (Komarath, Mittal et Sarma 2026). |

## Ce qui manque dans la littérature

Questions de la passe sans réponse publiée trouvée :
1. **Une lecture locale, non relativisante et existentielle, qui aboutisse à un théorème fort.** La vérification locale est locale, non relativisante dans le modèle à bande de requête et non sommatoire. Mais aucun texte trouvé ne la fait aboutir dans une branche à théorème fort, ni ne dit si P contre NP est indépendant de l'axiome. Requêtes : « non-relativizing techniques other than arithmetization », « non-relativizing proof without arithmetization existential quantifier », « local checkability relativizing nonrelativizing ».
2. **Un théorème d'impossibilité** du type « toute technique non relativisante et non algébrisante doit compter ». Rien trouvé. Les axiomatiques donnent des indépendances (P contre NP n'est pas prouvable depuis la vérifiabilité arithmétique), pas une classification des techniques.
3. **La relativisation des classes NP[S]** et la comparaison de ce que chaque semi-anneau voit d'un oracle. Rien trouvé : Kostolányi n'en parle pas, et Eiter et Kiesel, d'après leur résumé, non plus. Le théorème des langages de feuilles (1.9) en est le plus proche. Requêtes : « semiring Turing machines complexity classes », « leaf languages relativized inclusion ».
4. **Une preuve interactive ou une somme-vérification sur un semi-anneau idempotent.** Rien trouvé ; l'idempotence a + a = a casse les arguments de comptage du sum-check. Requête : « tropical arithmetization max-plus interactive proof sum-check over semiring idempotent sumcheck ».
5. **La déquantification de Maslov appliquée à des classes de complexité** (limite h → 0 de #P vers OptP, ou d'une preuve interactive). Rien trouvé. Requêtes : « zero-temperature limit partition function counting to optimization complexity tropicalization #P OptP log-sum-exp semiring », puis la lecture de Litvinov.
6. **𝔽₁ et le calcul.** Rien au-delà de suggestions de blog. Requête : « field with one element F_1 computational complexity P vs NP computation characteristic one ».
7. **L'o-minimalité contre des calculs booléens uniformes.** Rien trouvé au-delà des bornes de dimension VC et de la saturation dans le modèle de Blum, Shub et Smale. Requêtes : « o-minimality computational complexity lower bounds VC dimension », « Chapuis Koiran saturation stability ».
8. **Le lemme de Beals et Thakur** (bloc 4). Requêtes : « Beals and Thakur Laurent series complexity », « Beals Thakur Laurent series finite field complexity classes product time polynomial time coefficients citing », « Mod_p P closure product of power series over finite field polynomial-time computable coefficients binary index ».

## Limites

- Aucun PDF ouvert. Arora, Impagliazzo et Vazirani, Impagliazzo, Kabanets et Kolokolova, Aaronson et Wigderson, Meir, Eiter et Kiesel, Emerson, Schaefer et Štefankovič n'ont été vus que par leur résumé ou leur notice. Les numéros de théorèmes cités viennent des pages HTML lues (Kostolányi, Komarath et coauteurs, Litvinov, Firicel) ou du carnet.
- La page des auteurs d'Impagliazzo, Kabanets et Kolokolova (Simon Fraser) n'a pas répondu ; la page Dagstuhl l'a remplacée.
- Le théorème de Bovet, Crescenzi, Silvestri et Vereshchagin n'est connu ici que par le résumé de Glaßer, Travers et Wagner et par la notice de Vereshchagin ; l'énoncé exact (cas équilibré, type de réduction) est à relire.
- Le moteur de recherche est un outil de restitution : plusieurs résumés sont reformulés par lui, et les citations de moins de quinze mots ont été prises sur les pages ouvertes.
- La recherche des travaux qui citent Beals et Thakur n'a pas eu d'index de citations (Google Scholar, MathSciNet) : le verdict du bloc 4 est fragile.
- Les rapprochements `[Inférence]` (1.6, 1.9, 3.1, 3.3, 3.5, bloc 4) sont de G-A et n'ont pas été soumis à un contradicteur.
- Plusieurs références classiques sont citées de mémoire et marquées comme telles : Tarski, Collins, Canny (contenu par citation), Jerrum et Snir, Valiant 1979, Christol, Toda, Valiant et Vazirani, Stockmeyer, Blum–Shub–Smale, Gaßner, Grädel et Tannen, Paul–Pippenger–Szemerédi–Trotter, Hopcroft–Paul–Valiant.
- Tous les documents lus datent d'avant le 11 décembre 2026. Pour les résultats de 2026, le carnet fait foi.

## Provenance et coût

Environ 75 appels d'outils : 10 commandes dans le carnet, 35 recherches web, 24 lectures de pages, 1 chargement d'outils, l'écriture de deux fichiers et un contrôle. Coût en tokens non mesuré par l'agent.

Registre des travaux cités : `memoire/bibliographie-a-integrer/2026-12-11-passe-ga.csv`.
