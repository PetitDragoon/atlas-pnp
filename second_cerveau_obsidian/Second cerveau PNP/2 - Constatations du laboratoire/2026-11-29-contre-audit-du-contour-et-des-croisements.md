---
aliases:
  - "Le routage et le contour du cycle 74 passent-ils le contrôle depuis une formule brute ?"
origine: "laboratoire"
releve: "2026-11-29"
source: "fiches/2026-11-29-contre-audit-du-contour-et-des-croisements.md"
---

# Le routage et le contour du cycle 74 passent-ils le contrôle depuis une formule brute ?

Statut — Contre-audit expérimental et relecture de C-462@1, enregistrés le 29 novembre 2026.  
Relevé — 2026-11-29  
Mots-clés — contour, planarisation, croisement, incidence planaire, arbre, promesse, interpolation, comptage exact, ordre des copies  
Concepts — comptage, transfert, verification, recollement
Repasse — 2026-12-02, GPT (repasse complète, lot 13)

## Questions et réponses

**Comment vérifier qu’un calcul a respecté l’interdiction des croisements alors qu’il peut donner le bon nombre de solutions même si des fils se croisent ?** Il faut contrôler le dessin de chaque instance en plus du nombre obtenu. Dans l’essai où l’ordre des copies est modifié, les quatre points d’attache alternent et le dessin sans croisement devient impossible. Les soixante-treize requêtes fautives donnent pourtant toujours le bon compte final.

**Le contour automatique et le comptage ont-ils été vérifiés sur la même formule non planaire ?** Oui. Une formule de trois clauses, d’incidence complète bipartite à trois sommets de chaque côté, donne un croisement obligatoire, 101 copies et 1 671 cercles planaires. Son nombre de modèles est cinq. La fermeture, les supports privés et le plongement complet sont vérifiés à chaque requête. [Verdict figé](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0074-contre-audit-verdict-1.md)

**Où se voit le premier défaut si les copies parallèles sont mal ordonnées ?** À 240 positions, les ports 94, 100, 208 et 220 alternent sur un même rail. Les deux clauses et le rail opposé donnent un mineur complet à cinq sommets. Les 73 requêtes mutées sont non planaires et l’extraction redonne pourtant les six modèles. [Sortie du rejeu](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0074-contre-audit-sortie.txt)

## En mots simples

Un comptage peut tomber juste même si le réseau construit en chemin ne respecte pas la disposition demandée. Pour le voir, on change l’ordre des attaches et on vérifie de nouveau le réseau entier. Les attaches alternent alors le long du même bord et les liaisons ne peuvent plus toutes être dessinées sans se croiser. Le nombre final reste pourtant le même. Vérifier la disposition à chaque étape permet de repérer ce défaut.

## Objet du contre-audit

Le contrôle porte sur le dessin du graphe complet de chaque requête et sur la conservation du compte après extraction.

- Familles : géométrisation, combinatoire · sphère de départ : complexité et algorithmes · sphère visée : combinatoire et graphes

## Comparaison après le premier verdict

La pièce autonome a été figée dans la relecture de C-462@1, avec l’empreinte SHA-256 `a9f0efe602b1e27ca95dc61e75e656c0d844b5ef2e798bfb98e5b6c4d63edc1e`, avant la consultation du rapport d’audit existant. Le contexte connaissait le bilan public et l’énoncé corrigé.

Les deux avis concordent sur la transmission parcimonieuse, la contraction et l’extraction. L’audit antérieur avait vérifié les quatre entrées du croisement et cinq extractions en entiers complets. Il avait lu l’argument de routage, dérivé un contour à la main et contrôlé la promesse par le critère de parité et d’ordre. Il signalait un exemple au compte nul dont le mauvais ordre détruisait la planéité. Le nouveau rejeu construit le plongement global et le contour, fournit aussi un témoin fautif à six modèles et contrôle l’incidence complète à toutes les requêtes. Il utilise des représentations distinctes pour le générateur, le vérificateur d’Euler, le lecteur du flux unaire et le compteur. Ces programmes ont été écrits dans le même contexte de contre-audit. [Audit initial](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0074-audit.md) · [Banc reproductible](../../../laboratoire/07_EXPERIMENTS/CYC-0074/contre_audit.py)

Pour la grande source, le premier compte de cercle a été développé intégralement. Pour les 1 671 termes, les résidus modulo 219 602 déterminent exactement le résultat grâce à la borne indépendante de 131 072 sur le compte extrait. Les quatre autres séries ont été interpolées intégralement dans les entiers. Le routage auxiliaire à cinq croisements atteint le premier cercle. La preuve à toute taille repose sur les invariants du rapport. L’examen du 73 dans son ensemble, la formalisation Lean et la priorité bibliographique restent distincts de ce contrôle.

La correction éditoriale du bilan précise que supprimer peu de clauses est une condition suffisante. La première version reste disponible pour la provenance. [Bilan corrigé](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0074.md) · [Version initiale](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0074-v1.md)

## Liaisons

- éprouve : [[2 - Constatations du laboratoire/2026-11-29-compter-sur-le-cercle-sans-croisement|Compter les mots du cercle devient-il facile quand les clauses ne se croisent pas ?]] (éprouve le routage, le contour et l’extraction depuis une formule non planaire de)

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Décider la compatibilité de plusieurs relations sur des états partagés|Décider la compatibilité de plusieurs relations sur des états partagés]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-29-contre-audit-du-contour-et-des-croisements.md`](../../../fiches/2026-11-29-contre-audit-du-contour-et-des-croisements.md)
