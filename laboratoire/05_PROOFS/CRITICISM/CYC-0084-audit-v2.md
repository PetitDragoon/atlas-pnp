<!-- CYC-0084, relecture de la version 2 de la démonstration par l'auditeur. 4 décembre 2026, Claude Opus 5.5 (claude-opus-5-5), même contexte que l'audit (CYC-0084-audit.md, SHA-256 a19bd5140b2381329b5daa36c8c06b5bdde41d1a6a9af30782bf897f030db976). Pièces comparées : DRAFTS/CYC-0084.md (v1) fb3cd134febf3e42ce35415dec0c1545fbcf591d0c2b350ee300de81e751fabb, DRAFTS/CYC-0084-v2.md d03e312ef019b8f4a3296a7cd552b10a306ead23ca472f6b0caa9d3f03d3ac6d, CYC-0084-reponse.md 12f5ae02b672e320a4f460379791f3b3df68ad4f9e2ebba43348914e1b9657b7. Méthode : diff ligne à ligne v1 contre v2, puis rapprochement de chaque ajout avec le texte de remplacement de la réponse ou avec la remarque de l'audit. Aucun dépôt, aucune opération git. -->

# CYC-0084 · Relecture de la démonstration, version 2

## Questions et réponses

**La version 2 est-elle conforme ?** Oui. Chaque correction acceptée y figure fidèlement, et rien d'autre n'a changé dans les théorèmes, les constantes ni les tables. Un reste éditorial, non bloquant, est signalé plus bas.

**L'écart signalé dans « Lien avec le tableau du projet » est-il acceptable ?** Oui. L'ancienne phrase disait que le cycle retirait à C-133 « son rôle de témoin possible ». La réponse a admis que C-133 n'aurait jamais pu témoigner d'un dépassement. La nouvelle phrase, « toute portée sur les deux règles aux grandes longueurs », reprend la conclusion acceptée de l'objection 2.

## 1. Empreintes

Elles concordent avec celles annoncées par la direction :
- v1 : fb3cd134…, inchangée ;
- v2 : d03e312e….

## 2. Fidélité des corrections

| Correction | Lieu dans la v2 | Verdict |
|---|---|---|
| Objection 1, « Questions et réponses » | 3ᵉ question | Texte de la réponse, mot pour mot. Seule la fin du paragraphe change : « deviennent vides » devient « deviennent asymptotiquement sans contenu », comme le demande l'objection 3. |
| Objection 1, § 1 | phrase sous la table | mot pour mot |
| Objection 2, puce C-133 | § 4 | mot pour mot, avec ζₙ à la place de εₙ |
| Objection 2, « Bₙ + Rₙ et C-090 » | § 4 | phrase ajoutée mot pour mot |
| Objection 3, C-129 et C-128 | § 4 | mot pour mot ; pour C-128, « devient vide lui aussi » est remplacé comme demandé |
| Remarque 4 | lemme 6 (ajout), lemme 8 (complétion) | mot pour mot |
| Remarque 5 | annexe A, source citée | mot pour mot |
| Remarque 6 | tableau des constantes | mot pour mot |
| Remarque 7 | après le lemme 9 | mot pour mot |
| Remarque 8 | § 3, « β > 1 » | mot pour mot |
| Audit, rangs pour β > 1 | § 3, « β > 1 » | fidèle : rangs de la condition suffisante, et θₙ peut valoir 1 plus tôt |
| Audit, constante β/c | annexe A, nouveau paragraphe | juste, détail ci-dessous |

**Contrôle de la constante β/c.** L'inégalité intermédiaire du théorème B n'emploie ni β = 1 ni c = 1. Elle utilise seulement le lemme 10, m < a et a + 1 ≤ 2ⁿ.

Le calcul de X·(log₂ X + κ), avec X = 2^(βn)/(cn), donne bien (β/c)·2^(βn)·(1 + (κ − log₂(cn))/(βn)). Le terme n + (n+3)·log₂ e devient c·(n + (n+3)·log₂ e)/(β·2^(βn)) une fois factorisé, et o′ₙ → 0.

La conclusion log₂ θₙ ≤ −p·[(1−β)n − log₂(β/c) − log₂(1 + o′ₙ)] découle du théorème 1 et du lemme 8. Le lemme 8 s'applique, car n + m + 2 = a + 1 ≤ 2ⁿ ≤ 2^N.

## 3. Rien d'autre n'a changé

Le diff ne contient que des remplacements et des ajouts aux lieux ci-dessus, plus la section finale « Changements depuis la version 1 », qui les énumère correctement.

Restent identiques à la v1 :
- les énoncés et les preuves des lemmes 1 à 12, des propositions 3 et 3 bis, des théorèmes 1, 2, A et B et des corollaires ;
- les tables du § 1, du lemme 5 et de l'annexe A ;
- les constantes 103, 412 571, 411 047 et 455 063, et la plage 21 à 44.

## 4. Reste éditorial, non bloquant

Au § 3, « β > 1 », le rédacteur a remplacé la phrase « La frontière est donc… » mais a conservé la phrase qui la suivait : « Lupanov 1958 n'est pas nécessaire. » Placée juste après la nouvelle mention de Lupanov 1958 pour β = 1 et c < 1, elle se lit comme une contradiction.

Elle visait le cas β > 1, que le lemme D règle sans Lupanov. Je recommande « Pour β > 1, Lupanov 1958 n'est pas nécessaire. » Aucun énoncé n'en dépend.

## Conclusion

**Conforme.**
- Les corrections acceptées (objections 1 à 3, remarques 4 à 8) et les deux remarques de l'audit sont reprises fidèlement.
- Les théorèmes, les constantes et les tables sont inchangés.
- L'écart signalé est cohérent avec l'objection 2 acceptée.

L'énoncé retenu par l'audit (§ 4 de CYC-0084-audit.md) est celui de cette version 2, au niveau 3. La retouche de la phrase sur Lupanov 1958 est recommandée, mais ne conditionne pas la conformité.
