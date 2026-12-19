# CYC-0098 · Réponse du rédacteur à la critique

Rédacteur du cycle (`redacteur-cyc98`, modèle claude-opus-5-5), 16 décembre 2026.
- La réponse porte sur la [critique](CYC-0098-critique.md) de la démonstration figée `DRAFTS/CYC-0098.md` (version 1, SHA-256 311e911ed316fad62ab057de36ba73cd88eee1913243016b40555398dc036e19).
- Les corrections sont dans la [version 2](../DRAFTS/CYC-0098-v2.md). La version 1 reste inchangée.
- Lus pour cette réponse : la critique, le rapport d'expérience (`07_EXPERIMENTS/CYC-0098/experience.md`) et les journaux du contradicteur (`07_EXPERIMENTS/CYC-0098/contradicteur/journaux/`). Aucune opération git, aucun téléchargement.

## Questions et réponses

**Les objections changent-elles un énoncé démontré ?** Non. Aucune n'est bloquante, et aucune ne rend faux un énoncé de la version 1. M1 ajoute un fait calculé, D₂(7) = 10, qui rend inexacts cinq passages descriptifs. M2 demande de dire dans l'énoncé principal ce qui repose sur des formes calculées.

**Que devient le trou n + 1 = m·p^T ?** Il reste ouvert (conjecture C1). La chute y est maintenant calculée en trois points, (2, 3), (3, 5) et (2, 7). Le plus petit trou ouvert est (3, 8), avec D₃(8) ∈ [12, 18].

**La frontière vaut-elle avec x² = x ?** Non. Le contradicteur trouve un degré booléen de 4 pour n = 2 sur 𝔽₂, 𝔽₃, 𝔽₅ et 𝔽₇. J'ai refait ce cas avec un programme séparé, et la version 2 le dit au § 8.

## Bilan

| Objection | Décision | Où dans la version 2 |
|---|---|---|
| M1 | acceptée, intégrée | statut, Q&R, (i), prop. 1.3.4, après le cor. 2.6, § 4, § 5.1, § 5.3, § 6, § 8 |
| M2 | acceptée, intégrée | énoncé (iii), § 3.4, tableau des dépendances au § 3.5 |
| m1 | acceptée, intégrée | énoncé (i), prop. 1.3.4 |
| m2 | acceptée, intégrée, et recontrôlée | Q&R, § 8 « Ce qui ne se transporte pas » |
| m3 | acceptée, intégrée | th. 3.3 (énoncé recopié et paramétrage), § 7 |
| m4 | acceptée, corrigée | prop. 5.3 |
| m5 | acceptée, corrigée | lemme 3.1 |
| m6 | acceptée, intégrée | § 2 (pièces du th. 2.2), § 4 |
| m7 | contestée sur le fait, sans correction nécessaire | aucune |

## Majeures

**M1. D₂(7) = 10 n'était pas intégré.** *Acceptée.*
- Le fait est établi hors de mon travail, et par deux vérificateurs écrits séparément :
  - le certificat `experience/d27/cert_n7_e5.std.gz` (5 588 143 termes, degré 10) est vérifié sans le groupe par l'expérimentateur et par le contradicteur, avec la même empreinte b73f7b0a…54759fe5134 ;
  - le témoin `C/temoins/php_n7_p2_e4.txt` est relevé et vérifié par le support, par les deux.
- Je n'ai pas revérifié ces pièces moi-même. La version 2 le dit.
- Les cinq passages signalés sont mis à jour. J'ai aussi corrigé trois passages qui en découlaient : le point 4 de la proposition 1.3, les conjectures C1, C2 et la loi F au § 6, et le tableau du § 5.1, où (2, 7) est marqué « = 10, calculé ».
- Conséquences écrites :
  - C1 tient en un troisième trou, le premier avec T = 3 ;
  - C2 et la loi F y sont confirmées ;
  - D₂(n) ≥ 10 pour tout n ≥ 7, par le lemme 0.3 (a) ;
  - le plus petit trou ouvert devient (3, 8), avec D₃(8) ∈ [12, 18], et l'estimation de taille de l'expérimentateur est reprise.

**M2. L'énoncé (iii) ne disait ni la borne N ≤ 41 ni le recours au calcul.** *Acceptée.*
- L'énoncé principal dit maintenant que la base e₃(5, N) ≥ 4 est calculée pour 6 ≤ N ≤ 41. Elle consiste en 36 formes, chacune vérifiée par deux vérificateurs : le mien et celui du contradicteur.
- Il dit aussi que les minorants 2b₃(n) > 12, le corollaire 3.4 et le § 7 sont assistés par ordinateur, et qu'ils ne reposent pas sur C3.
- Le § 3.4 pose b₃(n) = 3 pour n ≥ 41, car la récurrence, qui ne porte pas N, ne doit pas être prolongée au-delà de la base.
- J'ajoute un point que la critique ne relevait pas : D₃(n) ≥ 18 reste vrai pour tout n ≥ 12 sans prolonger la récurrence.
  - Jusqu'à n = 40, il vient des blocs : 12 ≤ n ≤ 40 donne N = n + 1 ≤ 41.
  - Au-delà, il vient de la monotonie D_p(n − 1) ≤ D_p(n), et aussi de Galesi dès n ≥ 31.
- Le tableau de dépendances de la critique est repris au § 3.5. Je l'ai relu sur les pièces, et je l'ai complété par la ligne D₂(n) ≥ 10.

## Mineures

**m1. « Sa forme ».** *Acceptée.*
- La forme est définie dans (i) : un témoin porté par les monômes admissibles diagonaux, dont la valeur ne dépend que de l'ensemble des termes utilisés.
- L'énoncé dit maintenant que l'absence de tout témoin au degré 2n est démontrée hors des trous. Aux trous, elle n'est démontrée que pour cette forme, et elle est établie par calcul aux trois trous connus.
- La proposition 1.3.4 ajoute qu'aucun résultat ne couvre les témoins diagonaux non symétriques aux trous, puisque la proposition 1.3.3 exige p ∤ N.

**m2. La frontière en booléen.** *Acceptée, et recontrôlée.*
- La version 2 reprend les valeurs du contradicteur au § 8 :
  - n = 2 : 4 sur 𝔽₂ à 𝔽₇ ;
  - n = 3 : 5, 6 et 6 sur 𝔽₂, 𝔽₃ et 𝔽₅.
- `ns_ctrl.py` n'exporte pas de certificat. J'ai donc refait le cas n = 2 avec `redacteur/booleen.py`, écrit sans lire le programme du contradicteur. Il travaille dans l'anneau multilinéaire et re-développe le certificat trouvé.
  - Pour p ∈ {2, 3, 5, 7}, il ne trouve aucun certificat au degré 3, et un certificat de degré 4 dont la somme re-développée vaut 1 (`journaux/booleen.txt`).
  - Sur 𝔽₃, 𝔽₅ et 𝔽₇, on a p > n = 2, et pourtant D = 4 < 6.
- La version 2 nomme les deux étapes qui supposent les variables libres :
  - le théorème 1.2, où x² sort du support ;
  - la proposition 0.2, où le système est homogène.
- Elle dit aussi que seuls le majorant et le minorant de Galesi valent en booléen.

**m3. L'énoncé de Galesi.** *Acceptée.*
- Le théorème 3.3 recopie l'énoncé du théorème 3.5 tel que le dossier de littérature l'a lu sur une copie locale. Il précise le paramétrage :
  - leur r est notre nombre de termes, leur n notre nombre de lignes N, avec r < n ;
  - leur y_{j,k} est notre y_{k,j}.
- Il précise aussi la convention de degré : le degré des lignes PC, majoré par le degré des produits g·f.
- Le théorème vaut donc pour tout N ≥ n + 1. Le § 7 l'utilise désormais à N = 2n.
- Le résultat reste cité, non redémontré.

**m4. Proposition 5.3.** *Acceptée.* La version 2 écrit : « Aucune combinaison linéaire de ces relations, à coefficients constants et sans produit de relations, ne donne s^K·z_∅ = 0 ».

**m5. Lemme 3.1.** *Acceptée.* La version 2 écrit (r_i − r_1)·(S_N)_{e−2}.

**m6. Pièces absentes.** *Acceptée.*
- J'ai vérifié les deux faits.
  - `A/sorties/B_p3_n6` et `B_p5_n7` ne sont pas déposés. L'expérimentateur les a régénérés avec son propre programme et vérifiés.
  - `B/temoins/multi_n2_p5.txt` et `multi_n2_p7.txt` n'existent pas. La case n = 2 sur 𝔽₅ et 𝔽₇ repose sur le théorème 1.2 et sur `A/sorties/K_p5_q2_n2_D4.json` et `K_p7_q2_n2_D4.json`.
- Les deux faits sont dits aux §§ 2 et 4. Aucune valeur n'en dépend, puisque ces cases relèvent d'un théorème.

**m7. Bibliographie.** *Contestée sur le fait.*
- Sombra 1996, Glasby 2016 et Kummer 1852 ont chacun une ligne dans le registre d'attente du cycle, `memoire/bibliographie-a-integrer/2026-12-16-cyc98-recherche-c.csv`. C'est celui que la consigne du rédacteur désigne avec `--registre`.
- Sans ce registre, le contrôle les donne manquants, ce qui explique le constat du contradicteur. Avec les deux registres du cycle, il ne signale aucun manque, ni pour la version 2 ni pour cette réponse.
- Aucune ligne nouvelle n'est donc nécessaire. Leur passage dans `memoire/bibliographie.csv` relève de l'intégration du registre d'attente, que je ne fais pas.

## Ce qui ne change pas

- Les verdicts « juste » de la critique portent sur des énoncés que la version 2 ne modifie pas.
- La conjecture C1 reste ouverte. Le § 5.3 (où chaque piste casse) et ses trois énoncés suffisants sont inchangés.
- La portée reste celle du sous-problème algébrique : le degré du Nullstellensatz de XY = I_{n+1} à variables libres.

## Pièce ajoutée

`laboratoire/07_EXPERIMENTS/CYC-0098/redacteur/booleen.py`, journal `journaux/booleen.txt`. Le calcul prend moins d'une seconde par cas pour n = 2.
