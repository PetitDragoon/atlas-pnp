# CYC-0096 · Carte des obligations

## Questions et réponses

**Que faut-il prouver pour trancher la question 1 ?** Il faut un minorant D_F(T) ≥ 3d valable pour tout T insatisfaisable, et un majorant D_F(T) ≤ 3d. Le majorant se scinde en deux cas : un aplatissement de rang ≥ 3, ou tous les aplatissements de rang ≤ 2.

**Où la caractéristique peut-elle compter ?** À trois endroits : le minorant, s'il divise par des factorielles ; le rang des témoins, qui peut baisser en petite caractéristique ; la classification des tenseurs de rang limite ≤ 2, établie sur ℂ.

**Quel calcul départage le plus vite ?** Le degré exact de W₃ et de S, au format 2 × 2 × 3, sur 𝔽₃, 𝔽₅, 𝔽₇ et un grand premier, avec un certificat exact et un témoin dual exact.

## Ce que le carnet savait déjà

- Le dépôt `litterature` du bibliothécaire (empreinte 9a62cb2e…1344) a interrogé le carnet par le sens avec quatre requêtes (degré du Nullstellensatz et rang des tenseurs ; rang limite et variétés sécantes ; principe du rang faible ; certificat modulo p et relèvement sur ℚ) et par les mots (« Nullstellensatz rang tenseur », « rang limite », « xie 2026 », « tenseur W »). Elles ont rendu trois fiches du 11 décembre (Kunisky et Yu ; cadrage T2 ; Garlík et coauteurs), le dossier T de la route 3-SAT (rang de bord, état W) et les outils de CYC-0091.
- **Acquis du carnet.** Le cas d = 2 (degré 6, certificat déterminantiel et forme L_q de Kunisky et Yu) et le résumé de Xie 2026.
- **Acquis du dépôt de littérature, à contrôler par les explorateurs.**
  - Sur ℚ, la cible D = 3d se déduit de Xie 2026 (lemmes A.1 à A.5) et de deux théorèmes publiés en caractéristique 0 (Landsberg et Manivel 2004 ; Ballico et Bernardi 2013).
  - Le certificat de W en degré 9 est à coefficients entiers. Il a été recalculé exactement.
  - Le minorant de Xie divise par (R)_t : il ne vaut que pour p > R.
- **Réutilisable de CYC-0091.** L'élimination journalisée, le relèvement par le théorème chinois et la vérification terme à terme. Le reste est écrit pour le codage booléen.

## Obligations

| Lemme | Énoncé | Dépend de | Difficulté | Test qui le réfuterait |
|---|---|---|---|---|
| L0 · Réduction de corps | Pour T à coefficients dans F, D_F(T) = D_K(T) pour toute extension K/F (le système linéaire du certificat est à coefficients dans F). En particulier D_ℚ = D_ℂ pour T rationnel. | aucun | facile | aucun (algèbre linéaire) |
| L1 · Minorant général | D_F(T) ≥ 3d pour tout T de rang > 2 sur F̄, par un témoin dual défini sur les monômes de degré ≤ 3d − 1. | L0 | moyenne ; dépend de car F si le témoin divise | témoin calculé sur 𝔽₃ ou 𝔽₅ : un certificat de degré < 3d pour un témoin |
| L2 · Majorant, aplatissement de rang ≥ 3 | Si un aplatissement de T a un mineur 3 × 3 non nul, un certificat de degré 3d existe (développement du mineur dans les équations). | aucun | facile à moyenne | calcul exact : I₃ (d = 2), S et ⟨3⟩ (d = 3) |
| L3 · Classification en caractéristique p | Sur 𝔽̄_p, un tenseur de rang > 2 dont tous les aplatissements sont de rang ≤ 2 admet une contraction linéaire vers W₃ (ou est dans la variété tangentielle). Démontré seulement en caractéristique 0 (Landsberg et Manivel 2004). Pour d = 3, une déduction par les faisceaux de matrices 2 × 2 est proposée en toute caractéristique. **Pour d ≥ 4, ouvert : c'est le maillon manquant principal.** | L5 ; classement des faisceaux | difficile pour d ≥ 4 | un tenseur d'ordre 4 sur 𝔽_p à aplatissements de rang ≤ 2, de rang > 2, sans contraction vers W₃ ; recherche exhaustive sur 𝔽₂, 𝔽₃ au format 2⁴ |
| L4 · Majorant tangentiel | Pour T de la forme de L3, un certificat de degré 3d existe : réduction à W₃, puis transfert vers l'ordre d. | L3, certificat de W₃ | difficile (transfert quand 3 ne divise pas d) | degré exact de W₄ (attendu 12) ; W₃ complété (2 × 2 × 3) |
| L5 · Rang des témoins | Le rang et le rang limite de chaque témoin, sur ℚ̄ et sur 𝔽̄_p, p ∈ {3, 5, 7}. | aucun | facile à moyenne | décomposition explicite en 2 termes sur 𝔽̄_p |
| L6 · Rang limite (question 2) | À format égal, D_F(W₃ complété) = D_F(S). Si L1 et L4 tiennent, le degré ne voit pas le rang limite. | L1, L2, L4 | conséquence | valeurs différentes au format 2 × 2 × 3 |
| L8 · Caractéristique 2 (et p ≤ R) | Sur 𝔽₂ le minorant de A.1 tombe ; les certificats entiers restent. Pour chaque témoin, D_{𝔽₂}(T) ∈ [d+?, 3d], à calculer exactement : vaut-il 3d, 2d, autre ? Même question pour R = 3 et p = 3. | calcul | moyenne | un certificat de degré < 3d sur 𝔽₂ |
| L9 · Le faisceau nilpotent (question 4) | Pour R = m et N nilpotent, Xie n'a que 3m + 3 ≤ δ_m(I_m, N) ≤ 3m + 6. C'est le seul endroit où le rang limite (m, contre un rang m + 1) pourrait marquer le degré. | A.1, A.2 | difficile | une valeur > 3m + 3 sur un N nilpotent non de Jordan simple |
| L7 · Petits cas exacts | Valeurs exactes pour tous les témoins, avec certificat et témoin dual. | outils | calcul | une valeur ≠ 3d |

## Ordre recommandé

L0 et L5, puis L7 sur I₃ et W₃ pour étalonner, sur ℚ et sur 𝔽_p. Ensuite L1, en surveillant la caractéristique, puis L2. L3 pour d ≥ 4 et L8 portent la nouveauté possible du cycle. L9 est facultatif.
