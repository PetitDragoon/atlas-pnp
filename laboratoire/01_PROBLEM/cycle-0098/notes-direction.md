# CYC-0098 · Notes de la direction (transmises à aucun explorateur)

## Origine

Ouvert le 16 décembre 2026, avec l'accord de l'auteur du carnet. C'est la question Q-b2 de la [fiche de cadrage T2 (b)](../../../fiches/2026-12-15-cadrage-t2b-la-taille-du-principe-du-rang-hors-de-f2.md), après l'étape 0 de lecture (Galesi 2023 et Razborov 2015, lus le 15 décembre). Il fait suite au cycle 96, dont il reprend la conjecture C-559 dans le cas des matrices identité.

**Transformation.** On passe de la complexité des preuves (degré d'une réfutation) à l'algèbre des matrices sur un corps fini. Il s'agit des idéaux déterminantiels et des identités polynomiales des matrices de rang ≤ n en caractéristique p.

## Méthodes pressenties (hors de l'énoncé)

- **Minorant pour p > n.** Le témoin dual de la forme A.1 de Xie 2026 divise par des factorielles (R)_t. Il ne serait licite que si n! est inversible, c'est-à-dire si p > n. Le cycle 96 a déjà noté que la frontière de C-559 coïncide avec cette condition.
- **Majorant pour p ≤ n.** Il faut un certificat qui contourne le déterminant de degré n + 1.
  - Les identités de Newton relient sommes de puissances et fonctions symétriques élémentaires en divisant par k ≤ n + 1. Elles cassent en caractéristique p ≤ n + 1. Des polynômes de bas degré pourraient alors s'annuler sur les matrices de rang ≤ n, comme la quadrique σ₂ de C-555 en caractéristique 2.
  - Piste de la trace. YX est idempotente modulo l'idéal, en degré 4 : YXYX = Y(XY)X. La trace d'un idempotent est son rang modulo p, et tr(XY) = tr(YX) est une identité.
- **Croissance à p fixé.** La table dira s'il y a un palier ou une pente. Le minorant n/2 + 1 du calcul polynomial (Galesi 2023, théorème 3.5) interdit un palier infini. La chute non monotone du cycle 96 (𝔽₃ plus bas que 𝔽₂ pour n = 4) suggère une dépendance en n + 1 modulo p, ou en la valuation p-adique d'un factoriel.
- **Outils repris.**
  - Le solveur exact du cycle 96 : `laboratoire/07_EXPERIMENTS/CYC-0096/experience/ns.py`, `minorant.py` et les programmes en C.
  - Celui du cycle 91 : `ns_cert.c`, `cert_rationnel.py`, `verif_cert.c`.
  - La graduation, qui réduit aux monômes équilibrés.
  - La symétrie GL_n × S_{n+1}.

## Décision de recherche annoncée

1. **Si la frontière « p ≤ n » est démontrée et qu'une loi de croissance est trouvée** : C-559 est établie dans le cas matriciel. La route garde Q-b1 pour la taille, et l'on examine si la loi donne un outil pour WRank_p.
2. **Si la frontière est fausse** (une chute pour p > n, ou aucune chute pour un p ≤ n) : C-559 est réfutée, avec son témoin, et l'on cherche le bon invariant (n + 1 modulo p, valuation).
3. **Si le calcul ne dépasse pas n = 4** : on vise une preuve à p = 3, sans table.

## Plafond

Protocole 3, sans générateurs. Les appels prévus sont : bibliothécaire, C (parti en parallèle, scellé), A, B, seconde recherche si l'idée de C manque, rédacteur, expérimentateur, contradicteur, formaliseur, auditeur. Cela fait 10 appels, pour un plafond de 12.

Le formaliseur est prévu dès l'ouverture, parce que le protocole demande un contrôle Lean ou une lacune documentée.
