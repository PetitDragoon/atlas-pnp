# Critères de validation

| Contrôle | Question de l’auditeur | Pièce à retrouver |
|---|---|---|
| Source | Le théorème cité existe-t-il dans cette version, sous ces hypothèses ? | Article original, numéro du résultat, ou preuve autonome. |
| Logique | Chaque implication conserve-t-elle ses quantificateurs et son sens ? | Démonstration relisible, dépendances et étapes critiques. |
| Hypothèses | Quel est le modèle, la taille de l’entrée, le domaine et le pire cas ? | Énoncé initial gelé et relevé des hypothèses ajoutées. |
| Contre-exemple | Les cas dégénérés et les représentations alternatives ont-ils été attaqués ? | Critique indépendante, témoin minimal, code ou raisonnement reproductible. |
| Formalisation | Quelle version de Lean a réellement accepté quel énoncé et avec quels axiomes ? | Source, déclaration visée, sortie de compilation et audit des dépendances. |
| Correspondance | La proposition Lean exprime-t-elle tous les quantificateurs, hypothèses et conclusions de l’énoncé en français ? | Cible gelée, empreinte SHA-256 et comparaison motivée par l’auditeur. |

Comparer également le type Lean à l’énoncé mathématique en langage courant. Une preuve formelle d’un énoncé plus faible reçoit une fiche et une portée propres. Un contre-exemple ne réfute que la proposition dont il satisfait les hypothèses.

Pour toute nouvelle promotion au niveau 4, figer le texte d’une proposition Lean autonome pendant les phases 1 à 5, avant la démonstration, avec `python3 -B laboratoire/labo.py figer-cible CYCLE AUTEUR FICHIER`. En phase 7, `controler-lean` vérifie la déclaration nommée, les axiomes utilisés et l’adéquation du type de cette déclaration à la cible compilée séparément. Le reçu relie la source, le noyau et la cible par leurs empreintes. En phase 8, la ligne `Correspondance — OK.` du rapport d’audit doit contenir le SHA-256 de la cible relue et expliquer le rapprochement avec l’énoncé. Documenter notamment l’ordre des quantificateurs, le domaine, les cas limites et les éventuelles bornes de coût. Le noyau vérifie le texte formel. L’auditeur examine séparément si la traduction a omis une hypothèse ou une partie de la conclusion.

Une cible absente ou une correspondance non établie laisse disponibles les niveaux 0 à 3 selon ce qui est effectivement démontré. L’[archive historique de CYC-0001](../05_PROOFS/VERIFIED/CYC-0001/audit.md) conserve sa preuve et son audit d’origine. Une révision de son résultat demande un nouveau cycle audité.

| Niveau | Portée |
|---|---|
| 0 | Intuition consignée. |
| 1 | Piste argumentée. |
| 2 | Démonstration partielle et obligations ouvertes nommées. |
| 3 | Démonstration complète en langage mathématique, avec revue et portée précisées. |
| 4 | Démonstration correspondante formalisée et vérifiée, journal disponible et audit d’adéquation effectué. |

Le niveau s’applique à l’énoncé du cycle. Une expérience finie peut prouver un fait fini si l’exhaustivité est établie. La généralisation à toute taille demande un argument supplémentaire. Les révisions d’un résultat validé se font dans un autre cycle. L’archive est vérifiable par empreinte et la base garde les instantanés. Un propriétaire qui possède tout le disque conserve la possibilité matérielle de modifier le dispositif ; une attestation extérieure demande une copie indépendante.

### Consigner une relecture

Après une relecture, relever dans `python3 -B laboratoire/affirmations.py historique ID` la révision et le SHA-256 de la pièce examinée. La commande suivante enregistre la conclusion et conserve une copie figée du compte rendu. Le compte rendu peut aussi être un dépôt désigné par `depot:CYCLE/TYPE`.

```text
python3 -B laboratoire/affirmations.py relire ID@REVISION SHA256 ORIGINE AUTEUR "Conclusion du relecteur" chemin/compte-rendu.md
```

L’origine déclarée admet `interne`, `autre-famille` (autre famille de modèles), `humain` et `non-renseignee`. La commande `historique ID` rattache chaque avis à la version examinée et affiche les empreintes de la preuve et du compte rendu. Une pièce locale archivée se relit avec `lire-piece SHA256`. La qualification et le niveau suivent leurs procédures de décision respectives. Une déclaration d’origine renseigne sur l’auteur indiqué et ne constitue pas une authentification.

Pour un dépôt manuel, `labo.py deposer`, `figer-cible` et `controler-lean` acceptent `--session ID` et `--modele-rapporte MODELE` lorsque l’auteur dispose de ces indications. `python3 -B laboratoire/labo.py provenance CYCLE TYPE` affiche l’auteur du dépôt et les valeurs renseignées. Pour un dépôt du lanceur, la réservation rattache le reçu aux empreintes du paquet et au modèle demandé. Le lanceur relève l’identifiant de session et le champ de modèle communiqués par le client. Une valeur absente ou ambiguë figure comme `null`. Le registre refuse une même session explicitement indiquée pour deux rôles soumis à séparation. Lorsque l’identifiant manque, la distinction des sessions reste à établir.

Pour un ancien reçu, `liaison` vaut `journal-consecutif` lorsque l’événement suivant clôt une réservation antérieure du même cycle et du même poste, avec la même signature que le dépôt. Le reçu doit correspondre à l’empreinte conservée. Toute autre clôture de la réservation ou tout autre succès pour ce poste rend le lien ambigu. La consultation rapproche ces métadonnées en lecture seule.

Après le cycle, relever les pistes proposées, les cas réfutés, les preuves contrôlées et les erreurs mises au jour. Pour la diversité, comparer les mécanismes des trois réponses et nommer ceux qui se recoupent. Conserver le budget autorisé, les appels réservés, les échecs et les consommations rapportées. Inscrire une mesure inconnue lorsqu’une réservation reste sans issue ou que le fournisseur omet une valeur. Une durée ou un nombre d’intervenants ne mesure pas un coût monétaire. Le [banc de quatre épreuves](../07_EXPERIMENTS/benchmark/README.md) mesure séparément les verdicts et les certificats fournis par un agent sur ces cas finis.
