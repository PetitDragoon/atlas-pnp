# CYC-0085 · Erratum à la démonstration v2 (relevé par l'audit)

Direction, 4 décembre 2026. La démonstration v2 (`05_PROOFS/DRAFTS/CYC-0085-v2.md`, SHA-256 5164486ee2663abda3e76e516f30dafebf1d048557c43a613de6e63cd3c54e7d) reste la pièce auditée ; elle n'est pas modifiée. Les corrections ci-dessous, relevées par l'audit (`CYC-0085-audit.md`), s'appliquent à sa lecture. Aucune ne touche une preuve ni un énoncé démontré du théorème 4, des points 1, 2 et 4 du corollaire 5, ni des propositions 6, 7′ et 7″.

1. **Corollaire 5, point 3, dernière phrase, et preuve, point 3 (l. 177 et 183).** Le sens est inversé. Lire : « Du côté où les deux règles **acceptent** plus sous ν que sous l'uniforme (ν(Q accepte) ≥ q_n et ν(K accepte) ≥ k_n), W_Q + W_K > 1/4 s'écrit r_Q + r_K < 7/4 − (q_n + k_n), qui est la condition de C-090. » Dans la preuve, remplacer « Si ν(Q accepte) ≤ q_n et ν(K accepte) ≤ k_n » par « Si ν(Q accepte) ≥ q_n et ν(K accepte) ≥ k_n ». C'est le sens de C-090 et de C-489.
2. **Questions et réponses, question 2 (iii).** Reprendre la réserve du corps du texte : la borne par familles fibre à fibre vaut « à la constante Q·θ_k près ».
3. **Remarque 7″, portée.** Elle vaut pour β < 1, et non seulement pour β < 2/3.

Une version v3 qui intègre ces trois corrections ne sera rédigée que si une reprise de la piste réutilise ces passages ; elle devra alors être auditée de nouveau.
