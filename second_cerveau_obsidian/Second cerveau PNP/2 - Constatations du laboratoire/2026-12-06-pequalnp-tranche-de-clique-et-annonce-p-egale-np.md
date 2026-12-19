---
aliases:
  - "Ce que pequalnp.com apporte le 6 décembre 2026 : tranche de clique, démenti d'une annonce de P = NP, production en série"
origine: "laboratoire"
releve: "2026-12-06"
source: "fiches/2026-12-06-pequalnp-tranche-de-clique-et-annonce-p-egale-np.md"
---

# Ce que pequalnp.com apporte le 6 décembre 2026 : tranche de clique, démenti d'une annonce de P = NP, production en série

Statut — Veille. Énoncés Lean lus dans le dépôt public de pequalnp (version 7a4fb02, relevée le 6 décembre 2026 à 14 h 44 UTC), en lecture seule. Rien n'a été compilé ni exécuté. Les pages du site (actualités, articles A-378 et A-393, page du lemme L-meta-171455) ont été lues le 6 décembre par la direction. Les conséquences notées `[Inférence]` sont de la direction, non auditées.  
Relevé — 2026-12-06  
Mots-clés — pequalnp.com, OpenGoat, fonction tranche, tranche de la clique, circuits monotones, Berkowitz, transfert monotone vers général, annonce de P = NP, 3-coloration, réfutation algébrique, degré non borné, échelle polynomiale, programme qui répond « indécidé », graphe sans triangle, construction de Mycielski, réfutation minimale, principe des tiroirs, clauses de parités, production en série
Concepts — transfert, barriere, verification, meta

## Questions et réponses

**Pequalnp a-t-il fait une avancée notable entre le 4 et le 6 décembre 2026 ?** Non. Le dépôt a reçu 36 742 fichiers Lean produits en série et trois fichiers hors série, qui ne contiennent que des faits classiques ou de l'outillage. Le résultat le plus parlant, le lemme L-meta-171455, formalise un transfert connu depuis Berkowitz (1982). Aucun résultat ne déplace la frontière de P contre NP.

**Que dit le lemme L-meta-171455 ?** Prenons la tranche de la clique : elle vaut 0 sous l arêtes, 1 au-dessus, et la clique de taille k sur exactement l arêtes. Si, pour des fonctions k(v) et l(v), cette tranche demande des circuits monotones (portes ET et OU à deux entrées) de plus de v^c portes pour tout c, à une infinité de tailles v, alors P ≠ NP. Le lemme ne s'appuie que sur les définitions de pequalnp. C'est le transfert de Berkowitz : sur une tranche, une borne monotone vaut borne générale.

**Que vaut l'annonce publique de P = NP que pequalnp a examinée ?** Rien comme preuve. D'après la relecture de pequalnp (article A-393), aucun théorème ne dit P = NP et rien ne définit P ni NP. La méthode réfute la 3-coloration à un degré qui n'est pas borné, et le programme exécuté peut répondre « indécidé ». Pequalnp montre un graphe de 22 sommets sans 3-coloration sur lequel le programme répond « indécidé » deux fois.

## En mots simples

Leur flotte a encore beaucoup pêché : des dizaines de milliers de petits poissons de la même espèce, et trois coquillages ordinaires. La seule prise qui brille est une passerelle déjà connue : si la clique « en tranche » est difficile pour les circuits sans NON, elle l'est pour tous les circuits. La passerelle est solide, mais personne ne sait la traverser.

Le fait du jour est ailleurs. Quelqu'un a crié « terre ! » en annonçant P = NP, et pequalnp a vérifié la carte. Il s'agit d'une échelle : chaque barreau coûte un temps polynomial, mais le nombre de barreaux n'est pas borné. Pequalnp montre un graphe où l'échelle ne suffit pas au barreau prévu.

## Ce qui manquait

- **Familles** — transformation, logique
- **Sphère de départ** — complexité et algorithmes (circuits généraux ; 3-coloration)
- **Sphère d'accueil** — circuits monotones (tranches) ; algèbre des réfutations de bas degré
- **Outil** — Le transfert de Berkowitz (1982) : pour une fonction tranche, la complexité monotone est au plus deux fois la complexité générale plus O(n log² n). Il est formalisé ici pour la tranche de la clique. — ancrage : énoncé Lean `PEqualNP.Outside.L_meta_171455` (version 7a4fb02), page du lemme sur pequalnp.com.
- **Hypothèse qui rend l'outil applicable** — La fonction doit être une tranche : constante sous un niveau et au-dessus, intéressante sur un seul niveau.
- **Forme d'obstacle levé** — Aucun. Le lemme transporte une conjecture ; il n'en démontre aucune.
- **Ce que l'outil ne donne pas** — Une borne monotone superpolynomiale sur une tranche. Les méthodes monotones classiques échouent sur les tranches, et toute tranche a des formules monotones réelles de taille linéaire. Voir la piste 3 de la [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|fiche des quatre pistes]].
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : non analysé (`[Inférence]` le transfert déplace la question vers les circuits monotones d'une tranche, où l'obstacle des formules monotones réelles s'ajoute à la barrière) ; algébrisation : sans objet.

## Résultat

| Arrivée | Énoncé, en mots | Usage possible au carnet |
|---|---|---|
| L-meta-171455 (Outside, prouvé par un contributeur extérieur, contrôlé par Lean le 6 déc. à 10 h 43 UTC) | Borne monotone superpolynomiale sur une tranche de la clique ⇒ P ≠ NP | Formalisation du transfert de Berkowitz, déjà décrit dans la piste 3 de la [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art\|fiche des quatre pistes]]. À rapprocher de L115547, qui fait payer chaque porte NON par la moitié des sommets ([[2 - Constatations du laboratoire/2026-12-04-pequalnp-portes-non-cliques-et-plan-projectif\|fiche du 4 décembre]]), et des [[2 - Constatations du laboratoire/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation\|bornes monotones de la clique]]. |
| L_pcx_213 | Si chaque clause d'une formule F est nécessaire à sa contradiction, toute réfutation par résolution compte au moins 2·\|F\| − 1 lignes | Fait classique : chaque clause sert au moins une fois. Rien de neuf pour la [[1 - Fiches de fond/09-complexite-preuves\|fiche 09]]. |
| L_pcx_726 | Outillage sur le principe des tiroirs à 5 pigeons et 4 trous (affectations partielles « sûres », clauses RUP) | Cas fini, sans portée asymptotique. |
| L_pcx_744 | Outillage pour les clauses de parités (affaiblissement correct, énumération des affectations) | Infrastructure. |
| Production en série | 27 679 fichiers `L_meta`, 8 610 `L_lib`, 339 `L_clb`, 106 `V_meta`, 5 `L_gct`. Un seul commit : « Land 64 proofs (record-first archive) » | Une ligne par gabarit dans le [relevé de veille](../../../laboratoire/02_LITERATURE/veille-pequalnp/2026-12-06-b29e84f-7a4fb02.md). |
| Autres actualités du site (6 déc.) | Un graphe de 979 sommets sans 3-coloration, certificat trouvé sans recherche ; grilles à une diagonale par case décidées par anticipation de profondeur un ou deux ; une borne de requêtes pour un filtre monotone exact ; aucun espace de niveau de dimension 6 pour les matrices 3 × 5 ; des circuits explicites pour compter les uns | Pas locaux, non lus dans le détail. |

## Le démenti d'une annonce de P = NP

Une annonce publique de trois phrases affirmait P = NP. Elle invoquait dix familles NP-complètes résolues par un même solveur polynomial et plus de 22 000 lignes de Lean. Pequalnp l'a d'abord listée sans la lire (article A-378 : 44 fichiers Lean, projet non compilable tel que publié), puis l'a fait lire par des lecteurs sans outils, à questions fixées d'avance (article A-393). Ses constats, tels qu'il les rapporte :

1. Aucun théorème ne dit P = NP : rien ne définit P, NP, une machine ou un vérificateur.
2. Le théorème de complétude dit que tout graphe sans 3-coloration a une réfutation algébrique **à un certain degré**, sans borne sur ce degré.
3. Les bornes polynomiales ne valent qu'à degré fixé. Au degré 4, la complétude n'est prouvée que pour une classe restreinte de graphes.
4. Le programme exécuté répond « pas de solution », « solution » ou « indécidé ». Sur les 5 001 instances de ses auteurs : 3 251 réfutées, 1 070 résolues, 667 laissées indécidées alors qu'elles ont une solution, 13 hors délai.
5. Toutes les instances rapportées ont au plus seize variables environ.
6. Rien ne relie le programme aux objets des théorèmes.
7. Le côté satisfiabilité a la même forme : le solveur est correct quand il répond, mais il peut retomber sur une recherche exhaustive.
8. Les coûts sont des compteurs posés à la main, sans modèle de machine.

Pequalnp a fait tourner le programme des auteurs, sans modification et sans réseau. Il répond juste sur sept graphes d'au plus 19 sommets. Sur un graphe sans triangle de 22 sommets et 42 arêtes, sans 3-coloration, il répond « indécidé » deux fois. Ce graphe part d'un cycle de 7 sommets : chaque sommet reçoit une ombre intérieure, chaque ombre une ombre extérieure, et un dernier sommet est relié aux sept ombres extérieures. La réimplémentation de pequalnp bute au degré 4 et conclut au degré 5. Sur les deux membres essayés de cette famille, le degré nécessaire croît avec la longueur du plus court cycle impair. Pequalnp ne prouve pas que cette croissance continue.

- `[Inférence]` Ce graphe a la forme d'une construction de Mycielski (1955) généralisée, à deux étages d'ombres, appliquée au cycle de 7. Pequalnp ne le nomme pas ainsi.
- `[Inférence]` C'est la même forme d'échec que celle que le carnet a rencontrée avec ses propres compilations : chaque barreau est polynomial, et une famille fait croître le nombre de barreaux. La [[1 - Fiches de fond/09-complexite-preuves|fiche 09]] rappelle pourquoi : exclure tous les systèmes de preuve polynomialement bornés reviendrait à séparer NP et coNP.

## Ce que le carnet savait déjà

- Requêtes par les mots : `rg -i "berkowitz|fonction tranche|slice function"` dans `fiches/` et `laboratoire/02_LITERATURE/`. Elle a rendu la [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|fiche des quatre pistes]] (piste 3, transfert de Berkowitz et ses deux obstacles), la [[2 - Constatations du laboratoire/2026-12-03-resolution-clique-monotone-par-approximation-et-interpolation|fiche de la clique monotone]] et des dossiers sur VP et VNP. Berkowitz (1982) figure déjà à la bibliographie.
- Requête par les mots : `rg -i "A-378|22 000|trois-color"` dans la veille et les fiches de décembre. Rien : le carnet ignorait l'annonce de P = NP.
- Requête par les mots : `rg -il nullstellensatz fiches/`. Seule la [[2 - Constatations du laboratoire/2026-11-29-methode-polynomiale|méthode polynomiale]], sans rapport avec les réfutations de la 3-coloration.
- Mycielski n'avait aucune ligne à la bibliographie.

## Pièces

[Relevé de veille du 6 décembre](../../../laboratoire/02_LITERATURE/veille-pequalnp/2026-12-06-b29e84f-7a4fb02.md) · dépôt public de pequalnp, fichiers `lean/PEqualNP/Outside/L_meta_171455.lean`, `L_pcx_213.lean`, `L_pcx_726.lean`, `L_pcx_744.lean` à la version 7a4fb02 · [page du lemme L-meta-171455](https://pequalnp.com/pnp/lemmas/L-meta-171455) · [article A-378](https://pequalnp.com/article#A-378) · [article A-393](https://pequalnp.com/article#A-393) · [actualités du site](https://pequalnp.com/news)

## Liaisons

- s'appuie sur : [[2 - Constatations du laboratoire/2026-11-29-quatre-pistes-de-transformation-etat-de-l-art|Quelle transformation du problème choisir ? État de l’art de quatre pistes]] (reprend en Lean, pour la tranche de la clique, le transfert de Berkowitz décrit à la piste 3 de)
- prolonge : [[2 - Constatations du laboratoire/2026-12-04-pequalnp-portes-non-cliques-et-plan-projectif|Ce que pequalnp.com apporte le 4 décembre 2026 : portes NON et cliques, plan projectif, somme nulle]] (prolonge le transport des bornes monotones aux circuits généraux, après l'élimination des portes NON de)
- éclaire : [[1 - Fiches de fond/09-complexite-preuves|Quelle borne sur les preuves suffirait à séparer P et NP ?]] (illustre par une réfutation algébrique de degré non borné la frontière entre systèmes de preuve décrite dans)

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître une limite de méthode|Reconnaître une limite de méthode]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Étudier la difficulté de mesurer la complexité|Étudier la difficulté de mesurer la complexité]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-06-pequalnp-tranche-de-clique-et-annonce-p-egale-np.md`](../../../fiches/2026-12-06-pequalnp-tranche-de-clique-et-annonce-p-egale-np.md)
