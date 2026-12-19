# CYC-0096 · Notes de la direction (transmises à aucun explorateur)

## Origine

Ouvert le 11 décembre 2026 avec l'accord de l'auteur du carnet (« Oui, ouvre le cycle »). C'est la question (a) de la [fiche de cadrage T2](../../../fiches/2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans.md), corrigée après l'étape 0 (section « Corrections après l'étape 0 », point 6). Transformation : passer de la complexité des preuves à la géométrie algébrique des tenseurs. Le degré d'une réfutation du Nullstellensatz devient une question sur l'idéal des variétés sécantes.

## Ce que la direction sait et que l'énoncé ne dit pas

- **Annonce de Xie 2026, lue sur la version HTML v1, le 11 décembre.**
  - **Minorant (lemme A.1).** Témoin dual explicite L, défini sur les monômes de degré ≤ n(R+1) − 1. Il donne δ_R(T) ≥ n(R+1), soit 3n pour R = 2, et il vaut pour tout T insatisfaisable. Point à éprouver : L divise par des factorielles (R)_t ; on ne sait pas si cela reste licite sur 𝔽_p pour p petit.
  - **Majorant, cas A (lemme A.2).** Si un aplatissement a un mineur (R+1) × (R+1) non nul, alors −det T₀ = Σ c_J F_J, avec deg c_J ≤ nR.
  - **Majorant, cas B.** Si tous les aplatissements sont de rang ≤ 2, la preuve s'appuie sur trois étapes :
    - la classification de la clôture tangentielle de la variété de Segre (Landsberg–Manivel, Raicu, Ballico–Bernardi), importée sans preuve ;
    - une projection vers W₃ et un lemme de « transfert équilibré », qui donne δ(T) ≤ (n/k) δ(S) ;
    - un certificat explicite de degré 9 pour W₃ (lemme A.4, table 9, 19 lignes), vérifié par programme non montré.
  - **Fragilités pressenties.** Le transfert (n/k) δ(S) quand k ne divise pas n ; l'import de la classification ; le passage de ℂ à 𝔽_p.
  - **Provenance.** Le travail est attribué à « OpenAI's GPT-6.0 Astra », l'auteur se portant responsable de la présentation. Aucune relecture par des pairs.
  - **Théorème 5.2.** Pour N nilpotent non nul de taille m × m, 3m + 3 ≤ δ_m(I_m, N) ≤ 3m + 6.
- **Kunisky et Yu 2026** (fiche du 11 décembre sur le degré SoS des principes du rang). Pour d = 2 et r = 2, le degré exact vaut 6 = 3d. Le majorant est un certificat du Nullstellensatz. Le minorant L_q symétrise les colonnes, et il ressemble au lemme A.1. L'ordre 2 de l'énoncé est donc réglé sur ℝ, et sur 𝔽_p pour p > 2, d'après l'inférence du lecteur.
- **Conséquence pour la question 2.** Si Xie a raison, le degré ne voit pas le rang limite. W_d (rang limite 2) et S (rang limite 3) ont le même degré 3d. Le cycle sert alors surtout à vérifier l'annonce, en particulier sur 𝔽_p. Si elle est vraie, la piste « le degré voit le rang limite » se ferme. Il faudra alors passer à la taille, au calcul polynomial ou aux codages booléens.
- **Outil repris de CYC-0091.** Le solveur exact du Nullstellensatz modulo p et le relèvement rationnel par le théorème chinois (`laboratoire/07_EXPERIMENTS/CYC-0091/experience/ns_cert.c`, `cert_rationnel.py`, `verif_cert.c`), à adapter aux équations multilinéaires.

## Décision de recherche annoncée

1. **Si Xie est confirmé** sur ℚ et 𝔽_p : la question (a) du cadrage se ferme par un théorème connu, vérifié de façon indépendante. La route bascule vers (b1) et (b2), la taille en caractéristique impaire.
2. **Si Xie est réfuté**, ou s'il échoue sur 𝔽_p pour de petits p : le degré dépend du corps. On étudie alors ce que voit le degré modulo p.
3. **Ce qui ferait changer de direction.** Une preuve que le degré ne dépend que de d sur tout corps de caractéristique ≠ 2, 3.

## Plafond

Protocole 3, en version courte, sans générateurs : bibliothécaire, A, B, C, seconde recherche, rédacteur, expérimentateur, contradicteur, auditeur. Plafond : 12 appels d'agents.
