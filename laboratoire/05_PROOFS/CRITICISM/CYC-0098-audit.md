# CYC-0098 · Audit

Auditeur du cycle (`auditeur-cyc98`, contexte neuf, modèle claude-opus-5-5), 16 décembre 2026. Rôle distinct du rédacteur, du contradicteur, de l'expérimentateur et du formaliseur.
- **Lus en entier** : l'[énoncé figé](../../01_PROBLEM/cycle-0098/spec.md), la [méthode de travail](../../00_GOVERNANCE/RESEARCH_PROTOCOL.md) (parties utiles), les [règles d'évaluation](../../00_GOVERNANCE/QUALITY_GATES.md), la [v2](../DRAFTS/CYC-0098-v2.md), la [critique](CYC-0098-critique.md), la [réponse](CYC-0098-reponse.md), le [rapport d'expérience](../../07_EXPERIMENTS/CYC-0098/experience.md), la [formalisation](../../06_LEAN/CYC-0098/formalisation.md), la [confrontation](../../03_EXPLORATION/CYC-0098-confrontation.md), la carte des obligations et les notes de la direction (lues ici pour évaluer l'écart de procédure, après la confrontation).
- **Lus en partie** : la [v1](../DRAFTS/CYC-0098.md) (par différence avec la v2), les deux dossiers de littérature ([littérature](../../02_LITERATURE/CYC-0098-litterature.md), [seconde recherche](../../02_LITERATURE/CYC-0098-recherche-c.md)), les en-têtes des rapports A, B et C.
- **Empreintes vérifiées** à l'ouverture :
  - v2 `CYC-0098-v2.md` : `9e7c9d61401ea2523bbd786a609259df986db71fab9d623f920796e52fe4d1e3`, conforme ;
  - réponse `CYC-0098-reponse.md` : `78ed45f0cadfa5868e4f02ba88e8b81963d7d16f51cdd4980968d6214010afd3`, conforme ;
  - v1 déposée : `311e911ed316fad62ab057de36ba73cd88eee1913243016b40555398dc036e19`, conforme au journal (dépôt n° 3158).
- Rejeux et programmes de l'audit dans `laboratoire/07_EXPERIMENTS/CYC-0098/audit/`. Aucune opération git, aucun téléchargement, aucune écriture dans `memoire/bibliographie.csv` ni dans `memoire/relations.json`.

## Questions et réponses

**La v2 tient-elle ?** Oui. J'ai relu toutes les preuves de la v2 et refait les étapes critiques : la réduction homogène, la monotonie, le témoin multilinéaire, les discriminants mixtes, la retenue de Lucas, Cayley–Hamilton, l'adjointe, le relèvement des pigeons et le morphisme par blocs. Je n'ai trouvé aucune erreur. Les rejeux confirment toutes les pièces examinées : le rejeu court de l'expérience (116 contrôles conformes), les certificats et témoins clés, D₂(7) = 10, les 36 formes de base et la compilation Lean. Je propose le **niveau 3** pour le théorème principal de la v2, avec deux errata de rédaction.

**Qu'est-ce qui est démontré pour tout n, et qu'est-ce qui n'est que fini ?** Sont démontrés pour tout n et tout N ≥ n + 1 : la frontière haute, la chute hors des n + 1 = m·p^T, le minorant 2p et l'encadrement à p fixé. Sont des faits finis, établis par calcul exhaustif : la table n ≤ 6, D₂(7) = 10 et les 36 formes (6 ≤ N ≤ 41). Les valeurs D₃(7) = 12 et D₃(12..16) = 18 en dépendent. Lean ne contrôle que des instances. La chute aux n + 1 = m·p^T reste une conjecture (C1).

**Quelles faiblesses de procédure ?** Le bibliothécaire a ouvert les notes de la direction. Son dossier, lu par A, reprend trois thèmes de ces notes, dont « Lucas, valuation de n!, ou n + 1 modulo p ». Le mécanisme central de A ne compte donc pas comme une découverte indépendante, sans que sa validité soit en cause. Une seule famille de modèles a tenu tous les rôles. Le plafond de 12 appels a empêché une relecture de la v2 par le contradicteur et un regard d'une autre famille.

## Ce que le carnet savait déjà

Requêtes du 16 décembre 2026, depuis la racine. L'index par le sens date du 16 décembre, 9 h 41.
- Par les mots, `memoire.py mots "audit témoin support exhaustif"` : une seule fiche, la famille 317, sans rapport.
- Par le sens (`mots_sens.py -k 10`), « audit d'un résultat assisté par ordinateur : témoin dual vérifié par le support, certificat calculé, niveau 3 ». Résultats :
  - le concept « Contrôler un témoin ou une preuve » ;
  - la fiche du cycle 96, dont vient la conjecture C-559 ;
  - la fiche de fond 18 (audit formel), la séparation des copies du degré, deux fiches de fond sur les parités masquées ;
  - les familles de veille 242, 249, 157 et 323.

  Aucune ne donne de règle d'audit propre aux certificats calculés au-delà de QUALITY_GATES : « une expérience finie peut prouver un fait fini si l'exhaustivité est établie ». C'est la règle appliquée ici.
- Les dossiers du cycle tiennent lieu d'état de l'art (§ 8). Je ne refais pas leurs requêtes.

## 1. Rejeux de l'auditeur

Tout tourne en moins de 30 minutes par calcul. Les journaux sont dans `audit/`.

| Rejeu | Outil | Résultat | Durée |
|---|---|---|---|
| `experience/rejouer.sh`, mode court, sur une copie (outils aux empreintes de `experience/journaux/outils.sha256`, liens vers A, B, C) | outils de l'expérimentateur | code 0 ; **116 contrôles, 116 conformes**, 43 aussi en brut, **mêmes empreintes et mêmes verdicts** que `experience/journaux/table.jsonl` ; trois contrôles négatifs rejetés ; neuf certificats de Lucas régénérés et vérifiés (jusqu'à 1 410 339 termes) ; Jordan 1 600 cas, 0 désaccord ; solveur réduit revalidé sur n = 3 à 7 | 460 s (`rejeu/rejouer_court.log`) |
| D₃(5) ≤ 8 : `A/sorties/D3_n5_cert8.json` (05b6865c…) | `A/verif_cert.py`, puis **mon vérificateur** `audit/verif_auditeur.py` | 10 211 termes, deg(g·f) = 8, somme 1 : VÉRIFIÉ deux fois | < 1 s |
| D₃(5) > 6 : `A/sorties/D3_n5_temoin6.json` (404a6c85…) | `A/verif_dual.py`, mon vérificateur, `A/brute.c` | support 1 194, 2 068 couples, 0 échec ; **brut** sur 635 376 monômes (114 367 680 produits), 0 échec ; valeur faussée : 5 échecs | 2 s |
| D₅(5) ≤ 10 : **certificat de la retenue de Lucas régénéré**, `A/cert_B.py 5 5` | mon vérificateur et `A/verif_cert.py` | régénéré **octet pour octet identique** au dépôt (af926dcf…) ; 40 603 termes, degré 10, somme 1 | 1 s |
| D₅(5) > 8 : témoin K₄ régénéré, `A/kunisky.py 5 4 5 8` | mon vérificateur | identique au dépôt ; support 6 480, 10 368 couples, 0 échec, L(1) = 4 | < 1 s |
| D₂(6) ≤ 8 : Lucas régénéré, `cert_B.py 2 6` | mon vérificateur | identique au dépôt ; 42 205 termes, degré 8 | < 1 s |
| Aussi : D₂(3) ≤ 6, D₃(4) ≤ 6, D₂(3) > 4, D₃(6) > 8 (témoin de A, support 47 877) | mon vérificateur | tous VÉRIFIÉS | < 5 s |
| Contrôles négatifs de mon vérificateur (coefficient changé, degré annoncé 6, valeur de témoin changée, témoin annoncé au degré 8) | mon vérificateur | les quatre REJETÉS | — |
| **D₂(7) ≤ 10** : `experience/d27/cert_n7_e5.std.gz` décompressé | `contradicteur/vcert_ctr.c` et `experience/vcert.c`, recompilés | empreinte **b73f7b0a…54759fe5134** retrouvée ; 5 588 143 termes, 16 909 474 monômes, somme 1, deg g ≤ 8 : VÉRIFIÉ par les deux | 10 s + 9 s |
| **D₂(7) ≥ 10** : forme `C/temoins/php_n7_p2_e4.txt` | **mon vérificateur** `audit/verif_php_auditeur.py` | 144 648 relations, 0 échec, ℓ(r₁⁴) = 1 | < 2 s |
| **Les 36 formes de base** e₃(5, N) ≥ 4, 6 ≤ N ≤ 41 | mon vérificateur, autre représentation que les deux vérificateurs déposés (monômes en multiensembles, cible développée par produits) | **36 sur 36** : 0 échec, ℓ(r₁³) = 1. Nombres de relations identiques à ceux du rédacteur (1 950 à 680 600). Une valeur changée : 9 échecs | 24 s |
| Forme régénérée : `redacteur/php16.c 5 8 3 3` | trois vérificateurs (le mien, `verif_php.py`, `ctrl_php.py`) | valide pour les trois | < 1 s |
| Contrôle croisé de D₃(7) ≥ 12 : `php_n7_m8_p3_e5` | mon vérificateur | 1 408 456 relations, 0 échec, ℓ(r₁⁵) = 2 | 7 s |
| Formes de C (2, 3), (2, 4), (3, 5), (3, 6) | mon vérificateur | valides | < 1 s |
| Encadrements du § 3.6 | `audit/bornes_auditeur.py`, écrit ici | les deux tableaux (p = 3 et p = 5, n ≤ 20) coïncident case par case, loi F comprise ; b₃(5..16) = 4, 5, 6, 6, 6, 7, 8, 9, 9, 9, 9, 9 | < 1 s |
| Booléen, n = 2 | `redacteur/booleen.py` | aucun certificat au degré 3 ; certificat re-développé au degré 4, sur 𝔽₂, 𝔽₃, 𝔽₅, 𝔽₇ | < 5 s |
| **Lean** : la commande de `formalisation.md`, sur une copie des quatre sources | noyau `.outils/lean-4.24.0-darwin_aarch64/bin/lean` (SHA-256 9544be23…b437, version 4.24.0, commit 797c613e) | empreintes des sources conformes (1352c7db…, b0df0698…, 6be31588…, 6affee7d…) ; 0 interdit ; **code 0 pour les quatre** ; sortie limitée aux `#print axioms` (31, 34, 8, 54 lignes) ; axiomes au plus `propext`, `Classical.choice`, `Quot.sound` | 39 s, 93 s, 38 s, 45 s |
| Données de Lean | script de comparaison | les blocs `gP2n2`, `gP3n3`, `gP3n4` de `Chute.lean` sont identiques, terme à terme, à `A/sorties/B_p2_n2.json`, `B_p3_n3.json`, `B_p3_n4.json` | < 1 s |

**Limites de ces rejeux.**
- Mes vérificateurs sont neufs. Leur algorithme de contrôle par le support reste celui des pièces : on engendre les couples depuis le support. Ils ne sont donc pas indépendants dans leur principe. Le contrôle brut de D₃(5) > 6 et celui de l'expérimentateur pour D₅(5) > 8 couvrent ce point sur deux cases.
- Je n'ai relancé ni le mode long de l'expérience ni la recherche de D₂(7) par le groupe. J'ai vérifié le certificat déposé, ce qui suffit au fait fini.
- Les pièces converties du rejeu (814 Mo) ont été retirées après contrôle, et leurs empreintes sont gardées (`rejeu/pieces_audit.sha256`). Elles sont régénérables.

## 2. Les objections du contradicteur face aux expériences

| Objection | Traitée dans la v2 ? | Ce que disent les expériences | Ce que l'audit en conclut |
|---|---|---|---|
| **M1** D₂(7) = 10 non intégré | Oui : Q&R, (i), prop. 1.3.4, après le cor. 2.6, § 4, § 5.1, § 5.3, § 6, § 8. J'ai contrôlé les cinq passages signalés par différence avec la v1. | **Confirmée** : `experience.md` § 4 (certificat et témoin vérifiés, calcul refait deux fois, mêmes empreintes) ; vérifiée aussi par `vcert_ctr` | Confirmée par mon rejeu des deux vérificateurs et de la forme de C. D₂(7) = 10 est un fait fini établi. D₂(n) ≥ 10 pour n ≥ 7 s'en déduit par le lemme 0.3 (a). |
| **M2** borne N ≤ 41 et recours au calcul absents de (iii) | Oui : (iii), § 3.4 (b₃(n) = 3 pour n ≥ 41), tableau des dépendances au § 3.5 | L'expérience (§ 3) **démentait** les minorants de C (e₃(10) ≥ 7, e₃(11) ≥ 8, e₃(12) ≥ 9), faute de bases à N lignes. Sa version stricte ne donnait que D₃(n) ≥ 12 pour 8 ≤ n ≤ 16. | L'écart vise C et non la v2. Les 36 formes fournissent les bases à N lignes, que j'ai revérifiées. Les conclusions de `experience.md` § 3 sur e₃(10..12) sont donc **dépassées**, sans être fausses au vu de leurs données. Aucune valeur de la v2 ne dépend de C3. |
| **m1** « sa forme » | Oui : définie dans (i) ; prop. 1.3.4 | Contrôle de A sur trois points (pas de témoin multilinéaire au-delà de 2p) | Correct. La portée de la prop. 1.3.2 (témoins diagonaux symétriques) et de la prop. 1.3.3 (p ∤ N) est exacte. |
| **m2** frontière en booléen | Oui : Q&R, § 8 | `ns_ctrl.py` (contradicteur) et `booleen.py` (rédacteur) : 4 pour n = 2 sur 𝔽₂ à 𝔽₇ ; 5, 6, 6 pour n = 3 | Le majorant booléen 4 < 6 pour n = 2 et p ≥ 3 est établi par certificat re-développé, et rejoué ici. Les « aucun certificat » viennent d'éliminations sans témoin exporté, et les valeurs n = 3 de `ns_ctrl.py` seul. Erratum E2. |
| **m3** énoncé de Galesi | Oui : th. 3.3 (citation et paramétrage) | — | Le paramétrage est cohérent : leur r est notre n, leur n est notre N > r, et leur y est notre y transposé. Le passage du degré PC au degré du Nullstellensatz est juste. L'énoncé n'est lu que dans le dossier de littérature, sur copie locale : non relu par l'audit. |
| **m4** prop. 5.3 | Oui | — | Correct. |
| **m5** lemme 3.1 | Oui | — | Correct, et relu en détail (cas i = j et i ≠ j). |
| **m6** pièces absentes | Oui : § 2 et § 4 | L'expérience a régénéré `B_p3_n6` et `B_p5_n7` avec son propre `lucas.py`. | Confirmé par mon rejeu : les neuf certificats de Lucas, dont ces deux-là, sont régénérés et vérifiés. |
| **m7** bibliographie | Contestée | — | **La contestation est fondée.** Avec les registres d'attente `2026-12-16-cyc98-litterature.csv` et `…-recherche-c.csv`, `verifier_bibliographie.py` ne signale aucun manque pour la v2 et la réponse. Sans eux, il en signale trois : Sombra 1996, Glasby 2016, Kummer 1852. Leur intégration au registre maître reste à faire par la direction. |

Aucune expérience ne dément un énoncé de la v2.

## 3. Statut proposé, énoncé par énoncé

Liste : **établi** (démontré, ou fait fini contrôlé de façon exhaustive), **candidat** (argument ou calcul sans pièce exhaustive exportée), **conjecture**.

| Énoncé de la v2 | Statut | Portée et réserves |
|---|---|---|
| Lemme 0.1 (seule la caractéristique compte) | établi | tout n, N |
| Prop. 0.2 (D = 2e ; témoins ↔ formes) | établi | variables libres (homogénéité) |
| Lemme 0.3 (a), (b), (c) (monotonies) | établi | sur tout corps |
| Th. 1.1 (certificat déterminantiel) | établi | tout corps, tout N ≥ n + 1 ; développé pour n ≤ 6 |
| Th. 1.2 (témoin multilinéaire, n! inversible) | établi | tout n, tout N ≥ n + 1 ; entier sur ℚ |
| Prop. 1.3, points 1 à 3 | établi | point 2 : témoins diagonaux symétriques seulement ; point 3 : p ∤ N |
| Prop. 1.3.4 | établi hors des trous | aux trous : calcul aux trois trous (2, 3), (3, 5), (2, 7) |
| Cor. 1.4 (D_p(n) ≥ 2p pour n ≥ p − 1 ; frontière p > n et ℚ) | établi | tout N |
| Lemme 2.1 (discriminants mixtes) | établi | relu, et contrôlé numériquement par trois programmes |
| **Th. 2.2 (retenue de Lucas)** | **établi** | tout n, tout N ≥ n + 1, p premier, 1 ≤ c < p^T ; relu en entier |
| Th. 2.3 (Cayley–Hamilton), rem. 2.4 | établi | N = n + 1 |
| Cor. 2.5 (D_p(n) = 2p pour p − 1 ≤ n ≤ 2p − 2), cor. 2.6 | établi | — |
| **Énoncé (i)** | établi | avec la réserve des trous, que l'énoncé dit |
| **Énoncé (ii)** et l'équivalence « D = 2(n + 1) ⇔ car 0 ou car > n » | établi hors des n + 1 = m·p^T | la question 2 de l'énoncé figé ne reçoit qu'une **réponse partielle** |
| Lemme 3.1 (pigeons → R) | établi | — |
| Th. 3.2 (borne par blocs) | établi | même N dans les trois anneaux, sur un corps |
| § 3.4 bases e₃(5, N) ≥ 4, 6 ≤ N ≤ 41 | établi (fait fini) | 36 formes, trois vérificateurs dont celui de l'audit |
| Récurrence b_p, avec b₃(n) = 3 pour n ≥ 41 | établi | valable pour n + 1 ≤ N ≤ 41 si p = 3, tout N si p = 5 |
| **Énoncé (iii) / th. 3.3** | établi | le terme 2⌈(n + 2)/4⌉ repose sur Galesi 2023, th. 3.5, **cité** ; pour p = 3, les termes 2b₃(n) > 12 sont **assistés par ordinateur** |
| Cor. 3.4 : D₃(7) = 12 ; D₃(n) = 18 pour 12 ≤ n ≤ 16 | établi | assisté par ordinateur (formes) ; D₃(7) a deux preuves |
| D₃(n) ≥ 18 pour tout n ≥ 12 ; D₂(n) ≥ 10 pour tout n ≥ 7 | établi | tout n, à partir de bases finies, par la monotonie (et Galesi dès n ≥ 31) |
| Table du § 4 (n ≤ 6, p ∈ {2, 3, 5, 7}, ℚ) | établi (faits finis) | certificats développés et témoins contrôlés (support ou brut) ; erratum E1 sur les minorants calculés |
| D₂(7) = 10 | établi (fait fini) | certificat vérifié sans le groupe par deux vérificateurs, rejoué ; témoin par la forme de C et le lemme 3.1 |
| Prop. 5.1 (adjointe), prop. 5.2 | établi | N = n + 1 ; prop. 5.2 pour m ≥ 2 |
| Prop. 5.3 | établi | combinaisons linéaires à coefficients constants seulement |
| § 5.3, « ce qui suffirait » (a), (b), (c) ⇒ C1 | établi (les implications) | relues : (a) par la remarque sur N − 1, (c) par la prop. 5.1 |
| § 7 : D(I_{2n}) = 2(n + 1) si car 0 ou > n ; D(I_{2n}) ≤ D_p(n) ; ≥ max(2p, Galesi) | établi | Galesi cité |
| § 7 : D(I_{2n}) = D₃(n) pour n ∈ {1, …, 7} ∪ {12, …, 16} | établi | assisté par ordinateur (bases jusqu'à N = 32) |
| § 7 : égalités calculées D(I_{2n}) = D(I_{n+1}) (B, C) sans témoin exporté | candidat | les cas à témoin exporté (A : I₈ sur 𝔽₂, I₁₀ sur 𝔽₃) sont établis |
| § 8 : C-559 pour d = 2, sens « seulement si » ; sens « si » hors des r + 1 = m·p^T ; réduction à diag(I_ρ, 0) | établi | d = 2 seulement |
| § 8 : transport à A de rang ≥ n + 1, à N > n + 1, à 𝔽_q | établi pour les énoncés démontrés | les minorants **calculés** aux trous ne se transportent pas (dit) |
| § 8 : degrés booléens (tableau) | candidat ; le majorant 4 < 6 pour n = 2 et p ≥ 3 est établi | erratum E2 |
| C1, C2, loi F, égalité e_p = e_PHP, C3 | conjecture | la loi F reproduit toutes les valeurs connues ; C2 entraîne C1 |

## 4. Démontré pour tout n, ou vérifié sur une plage finie

- **Pour tout n et tout N ≥ n + 1** : th. 1.1, 1.2, 2.2 ; cor. 1.4, 2.5, 2.6 ; lemme 3.1 ; th. 3.2 ; la forme générale de (iii) ; prop. 5.1 à 5.3. Th. 2.3 pour N = n + 1.
- **Pour tout n, à partir d'une base finie** : D₃(n) ≥ 18 (n ≥ 12) et D₂(n) ≥ 10 (n ≥ 7), par la monotonie.
- **Sur une plage finie, par calcul exhaustif** :
  - les 36 formes (6 ≤ N ≤ 41) et leurs conséquences, b₃(n) pour n ≤ 40 ;
  - la table n ≤ 6 ;
  - D₂(7) = 10 ;
  - D₃(7) = 12 par la seconde voie, la forme `php_n7_m8_p3_e5`.
- **Valeurs seulement calculées, sans pièce exhaustive** : les valeurs booléennes pour n = 3 ; les tests C3 de B, C et de l'expérimentateur ; l'absence de certificat aux crans inférieurs donnée par les solveurs réduits. Elles sont « candidates ». Aucune n'est utilisée pour décider.
- **Lean** : seulement des instances.
  - D₂(2) ≤ 4, D₃(3) ≤ 6, D₃(4) ≤ 6 (certificats de A) ; deux certificats de Cayley–Hamilton (B).
  - L'identité de Cayley–Hamilton pour n = 2 et 3, sur ℤ.
  - Le cœur arithmétique de la retenue pour p ∈ {2, 3, 5, 7} et N ≤ 127.
  - D_ℚ(2) ≥ 6 sous forme entière (passage de ℚ à ℤ admis).

  La v2 ne dépend d'aucun de ces fichiers : le théorème de Lucas pour tout N est classique (Lucas 1878), et la v2 le cite.

## 5. Formalisation

- **Compilation** : rejouée, conforme au § 1.
- **Correspondance** — sans objet pour le niveau 4 : aucune cible n'est figée, et le cycle ne visait pas ce niveau.
- **Relecture des énoncés.** J'ai relu `Certificat`, `eqn`/`eqns`, `chute_F3_n4_degre6`, `retenue_lucas` et `minorant_Q_n2`.
  - Les équations sont construites à partir de la définition de l'énoncé, sans axiome booléen.
  - Le degré compté est celui des produits g·f, comme dans l'énoncé.
  - `retenue_lucas` porte exactement les hypothèses de la preuve du th. 2.2 (S = ∅, puis 1 ≤ |S| ≤ c), sur la plage finie.
  - `minorant_Q_n2` exclut tout g de degré ≤ 3, donc tout certificat de degré ≤ 5 : c'est D_ℚ(2) ≥ 6.
- **Lacune**, documentée par le formaliseur (§ 3.1) et confirmée : rien de général n'est formalisé, ni la prop. 0.2, ni le lemme 2.1, ni le th. 2.2 comme identité, ni les minorants sur 𝔽_p.
- Le formaliseur a lu la v1. Les changements de la v2 ne touchent aucune des pièces formalisées.

## 6. Faiblesses de procédure

1. **Le bibliothécaire a ouvert les notes de la direction.** Son dossier le signale (« Statut »), et la confrontation aussi.
   - J'ai rapproché les notes du dossier. Trois thèmes des « méthodes pressenties » s'y retrouvent :
     - la condition n! inversible du témoin, que Kunisky 2026 justifie de toute façon ;
     - les identités de Newton et de trace en caractéristique p (troisième Q&R du dossier) ;
     - la ligne « Aucune source ne suggère de forme : Lucas, valuation de n!, ou n + 1 modulo p ». Elle reprend la piste « n + 1 modulo p, valuation p-adique d'un factoriel » des notes, et y ajoute Lucas.
   - A a lu ce dossier, et son mécanisme central est la retenue de Lucas sur e_K(XY) polarisé. Le dossier dit n'en tirer « aucune affirmation » : c'est exact à la lettre, puisque la phrase est négative. Mais l'indication a circulé.
   - **Conséquence.** La retenue de A ne peut pas compter comme une découverte indépendante des notes. Sa preuve est complète et contrôlée : la validité n'est pas en cause.
   - **Ce qui limite le biais.** C, scellé et sans littérature, a trouvé seul une structure en base p (la loi F), Cayley–Hamilton et le témoin n!. B, avec la carte seule, a trouvé le témoin multilinéaire et Cayley–Hamilton. Pour la mesure de diversité :
     - le déterminant et le témoin n! sont des prémisses communes ;
     - les mécanismes distincts sont la retenue (A), Cayley–Hamilton (B et C, deux fois indépendamment) et la nilpotence, les blocs et la loi F (C).
2. **Une seule famille de modèles.** Le journal porte `claude-opus-5-5` pour tous les dépôts, et la v2, la réponse et cet audit viennent du même modèle.
   - Les rédacteurs, les vérificateurs (`vcert`, `vcert_ctr`, `verif_php`, `ctrl_php`, les miens) et le formaliseur partagent donc une même famille. Un biais commun ne peut pas être exclu, par exemple sur la convention de degré ou sur l'argument de complétude du support.
   - Ce qui l'atténue : les contrôles exhaustifs sont mécaniques ; le brut et le support donnent les mêmes échecs sur les contrôles négatifs ; le noyau Lean contrôle trois certificats ; enfin, la retenue de A est rejouée par un programme écrit d'après l'énoncé (`experience/lucas.py`).
   - La méthode de travail demande un regard humain ou d'une autre famille sur un résultat prometteur. La retenue de Lucas et D₂(7) = 10 en relèvent. **Je recommande** une relecture « autre-famille » ou humaine avant tout usage de ces résultats hors du carnet, et l'origine `interne` pour les relectures de ce cycle.
3. **Le plafond de 12 appels.**
   - Les notes prévoyaient 10 appels. Le journal compte neuf rôles déposants (bibliothécaire, A, C, B, seconde recherche, rédacteur, expérimentateur, contradicteur, formaliseur). S'y ajoutent la passe du rédacteur pour la v2 et cet audit : **environ 11 appels**. Le chiffre exact n'est pas vérifiable, car les dépôts sont manuels, sans réservation.
   - La consommation en tokens n'est pas mesurée : **mesure inconnue**.
   - Conséquences du plafond :
     - la v2 n'a pas été relue par le contradicteur, et cet audit en tient lieu (différence v1 → v2 contrôlée : elle se limite aux points de la réponse) ;
     - aucune seconde famille n'est intervenue ;
     - D₃(8) n'a pas été tenté (≈ 2,6·10¹⁰ monômes) ;
     - aucune mobilisation n'a été demandée.
4. **La v2 et la réponse ne sont pas déposées.** Seules leurs empreintes, données au § 0, les rattachent à cet audit. Je recommande de les déposer, pour que le registre porte la version auditée.
5. **Bibliographie.** Sombra 1996, Glasby 2016 et Kummer 1852 ne sont qu'aux registres d'attente du cycle. Glasby 2016 manque aussi pour `experience.md`. L'intégration au registre maître reste à faire.

## 7. Nouveauté (d'après les deux dossiers seulement)

Je ne me prononce pas au-delà de ce que disent les deux dossiers.
- **Frontière haute (i).** Le dossier de littérature la donne comme une **déduction complète** de Kunisky 2026, proposition 4.1 (et de Xie 2026, lemme A.1), avec le certificat déterminantiel. Elle n'est donc pas présentée comme nouvelle.
- **Réduction D = 2e.** Retrouvée comme principe général (Sombra 1996, § 4). Son application à XY = sI n'est pas retrouvée.
- **Formule des blocs.** Retrouvée exactement : c'est la plus grande part de Jordan de Glasby 2016, lemme 9 (c). Le morphisme qui la transporte au degré n'est pas retrouvé.
- **Retenue de Lucas pour XY = I** (borne 2·m·p^T). Non retrouvée. Le dossier signale un voisin, un degré gouverné par une puissance de p pour les tiroirs surjectifs (Beame 1998), **vu en extrait seulement**, et demande le PDF en premier.
- **Identité de Cayley–Hamilton n·s^{n−1}·YX = (n + 1)·s^n·I et chute pour p | n.** Ingrédients classiques, identité non retrouvée.
- **Loi F, égalité avec les pigeons.** Non retrouvées.
- **D₂(7) = 10, D₃(7) = 12, D₃(12..16) = 18.** Les dossiers ne les mentionnent pas : elles leur sont postérieures.

## 8. Niveau proposé, texte validé et errata

**Niveau proposé : 3**, pour le théorème principal de la v2, (i) à (iii), avec la table du § 4 et D₂(7) = 10.
- La démonstration est complète en langage mathématique, revue par le contradicteur (sur la v1) et par cet audit (sur la v2).
- Sa portée est précisée : variables libres ; d = 2 ; un terme de (iii) cité (Galesi 2023) ; des parties assistées par ordinateur, contrôlées de façon exhaustive.
- Pour la question 2 de l'énoncé figé, c'est une réponse **partielle** : la chute aux n + 1 = m·p^T reste la conjecture C1, calculée en trois points seulement.
- **Pas de niveau 4** : aucune cible n'est figée, et Lean ne couvre que des instances.
- C1, C2, la loi F, l'égalité avec les pigeons et C3 restent des conjectures.
- **Portée.** C'est un résultat sur un sous-problème algébrique, le degré du Nullstellensatz des principes de rang matriciels à variables libres. Ce n'est pas un résultat sur P contre NP.

**Texte validé** : la v2, `laboratoire/05_PROOFS/DRAFTS/CYC-0098-v2.md`, SHA-256 `9e7c9d61401ea2523bbd786a609259df986db71fab9d623f920796e52fe4d1e3`, avec la réponse (`78ed45f0…afd3`) et les deux errata ci-dessous. Les errata ne changent aucune valeur ni aucune preuve. La v1 (`311e911e…6e19`) est remplacée par la v2.

**Errata de la v2**

- **E1 (§ 4, après la table).**
  - *Au lieu de* : « Les cases en gras sont les trois seules dont le majorant demande un certificat calculé. Toutes les autres relèvent des théorèmes. »
  - *Lire* : « Les cases en gras sont les trois seules dont le majorant demande un certificat calculé ; pour toutes les autres, le majorant relève des théorèmes. Les minorants de D₂(3), D₂(4), D₂(5), D₂(6), D₃(5) et D₃(6) reposent en revanche sur des témoins ou des formes calculés, contrôlés de façon exhaustive : aucun théorème du texte ne donne D₂(3) ≥ 6 ni D₂(4) ≥ 8, puisque 2p, Galesi et les blocs n'y donnent que 4. »
  - Ajouter au tableau du § 3.5 une ligne « D₂(3) ≥ 6, D₂(4..6) ≥ 8 : faits finis calculés, sans rapport avec les 36 formes ».
- **E2 (Questions et réponses, première réponse ; § 8, « Ce qui ne se transporte pas »).**
  - *Au lieu de* : « avec les axiomes booléens x² = x, la frontière disparaît ».
  - *Lire* : « avec les axiomes booléens x² = x, la frontière telle qu'énoncée ne tient plus. Un certificat booléen re-développé de degré 4 existe pour n = 2 sur 𝔽₃, 𝔽₅ et 𝔽₇, où p > n. Les autres valeurs du tableau, et l'absence de certificat aux crans inférieurs, viennent d'éliminations sans témoin exporté. »

## 9. Pièces de l'audit et rejeu

Dossier `laboratoire/07_EXPERIMENTS/CYC-0098/audit/`, empreintes dans `outils_audit.sha256` :
- `verif_auditeur.py` (057167950f15d40e) : certificats et témoins au format de A ;
- `verif_php_auditeur.py` (fec785b4b40150ec) : formes du lemme 3.1 ;
- `bornes_auditeur.py` (9376e69aff2ac84e) : encadrements du § 3.6.

Journaux :
- `rejeu/rejouer_court.log`, `rejeu/experience/journaux/table.jsonl`, `rejeu/pieces_audit.sha256` ;
- `cles/*.log`, dont `d27.log`, `php36_auditeur.log` et `verif_auditeur.log` ;
- `lean/compilation.log` et `lean/*.out`.

Depuis `laboratoire/07_EXPERIMENTS/CYC-0098/` :
- `python3 -I audit/verif_auditeur.py cert A/sorties/D3_n5_cert8.json`, puis `tem A/sorties/D3_n5_temoin6.json` ;
- `for N in $(seq 6 41); do python3 -I audit/verif_php_auditeur.py redacteur/temoins/php_n5_m${N}_p3_e3.txt[.gz] 5 $N 3 3; done` ;
- `python3 -I audit/bornes_auditeur.py`.

**Coûts mesurés** (temps de mur, machine partagée) : rejeu court 460 s ; Lean 215 s ; D₂(7) 20 s ; formes 31 s ; le reste moins d'une minute. Total : environ 13 minutes de calcul, aucun calcul arrêté.

## Références

| Clé | Usage ici |
|---|---|
| Galesi 2023 | théorème 3.5, terme cité de (iii) ; non relu par l'audit |
| Kunisky 2026 | proposition 4.1 et § 4.1, d'après le dossier de littérature |
| Xie 2026 | lemme A.1, d'après le dossier de littérature |
| Lucas 1878 | congruence des binomiaux, utilisée au th. 2.2 |
| Sombra 1996 | principe D = 2e, d'après la seconde recherche |
| Glasby 2016 | lemme 9 (c), d'après la seconde recherche |
| Beame 1998 | voisin signalé par la seconde recherche, vu en extrait |
