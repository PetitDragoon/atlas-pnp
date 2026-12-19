# Contrôles de la fiche sur khanukov/p-np2

Lecture du 27 novembre 2026. La copie de `main` examinée a pour identifiant `88f8c84eb0026a2f991640a7cc45c337ee2251c0`. Les références de la fiche sont attachées à cet instantané. [Fiche de lecture](README.md) · [Révision du 9 novembre](https://github.com/khanukov/p-np2/tree/88f8c84eb0026a2f991640a7cc45c337ee2251c0)

## Une formule presque quadratique dans pnp4

**[Article]** Le théorème 2 de Cheraghchi, Kabanets, Lu et Myrisiotis donne une borne de taille pour les formules sur base arbitraire et les programmes de branchement qui décident MCSP sur des tables de longueur $N$. La borne publiée est $N^2 / 2^{O(\sqrt{\log N})}$. Avec $N=2^n$, elle s’écrit $2^{2n-O(\sqrt n)}$. La correction dans l’exposant est soustraite à $2n$. [ICALP 2019, théorème 2, p. 39:2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol132-icalp2019/LIPIcs.ICALP.2019.39/LIPIcs.ICALP.2019.39.pdf#page=2)

**[Dépôt]** Dans la définition Lean `cklmFormulaTheorem2LowerEnvelope`, l’exposant est un **quotient entier**. Pour $c=1$, la fonction vaut $E(1,n)=2^{\lfloor n/2^{\lfloor\sqrt n\rfloor}\rfloor}$. Le champ `EventuallyAtLeastCKLMFormulaTheorem2LowerEnvelope` demande qu’il existe $c,n_0$ tels que la borne proposée soit au moins $E(c,n)$ pour tout $n\ge n_0$. [Commentaire, définition et quantificateurs](https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/pnp4/Pnp4/AlgorithmsToLowerBounds/MCSP_Formula_Theorem2Quantitative.lean#L7-L33)

**[Calcul de la fiche]** À $n=64$, l’exposant est $\lfloor64/256\rfloor=0$ et $E(1,64)=1$. Cela persiste pour tout $n\ge36$. En effet, si $t=\lfloor\sqrt n\rfloor\ge6$, alors $n<(t+1)^2\le2^t$. La dernière inégalité part de $49\le64$ et se propage par $(t+2)^2\le2(t+1)^2$. L’exposant entier reste donc nul. La fonction constante `sizeBound(n) = 1` satisfait le champ avec $c=1$ et $n_0=36$. Ce champ seul perd la croissance du théorème publié. Le module exige d’autres hypothèses pour obtenir ses résultats sur MCSP. Ce constat porte sur le champ quantitatif de cette voie secondaire. Un réexamen demanderait de comparer la croissance d’une définition révisée à celle du théorème 2. [Champ de croissance](https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/pnp4/Pnp4/AlgorithmsToLowerBounds/MCSP_Formula_Theorem2Quantitative.lean#L21-L45) · [Contrat de la voie secondaire](https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/pnp4/Pnp4/AlgorithmsToLowerBounds/MCSP_Formula_Theorem2Quantitative.lean#L94-L110) · [Définition distincte de R](https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/ConditionalSeparation/OpenProblem.lean#L12-L19)

## Vérifications locales et reproduction

| Contrôle exécuté | Résultat et portée |
| --- | --- |
| Révision Git | La référence distante de `main` et le `HEAD` de la copie locale ont donné le même identifiant complet. |
| Intégrité du paquet autonome | `verify-core` a rendu l’empreinte de source `5f833d26620edc0404130be1ac445da0cb9f6a89599af1894fca94faf543c9a3`. Une seconde lecture a comparé tailles et SHA-256 pour les 1 062 entrées de `PROVENANCE.json` et les 1 180 entrées de `PACKAGE_FILES.json`. Les inventaires se recouvrent. |
| Tests du vérificateur | Les 12 tests de `test_workbench.py` ont réussi avec Python 3.14.8. Ils exercent notamment le modèle de tentative et la génération des contrôles de type. Le paquet Lean complet n’a pas été recompilé localement. |
| Recalcul du profil CKLM | Une évaluation avec la racine carrée entière de Python a donné 2 à $n=35$ et 1 à chaque entier de 36 à 65 536 pour $c=1$. L’argument ci-dessus couvre toutes les longueurs suivantes. |

Depuis le répertoire `conditional_separation/` d’une copie à la révision indiquée, les deux commandes suivantes reproduisent le contrôle de provenance et le lot de tests Python. [Vérificateur du paquet](https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/tools/workbench.py#L231-L275) · [Tests exécutés](https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/conditional_separation/tests/test_workbench.py#L1-L89)

```sh
python3 -B tools/workbench.py verify-core --core .
python3 -B -m unittest discover -s tests -p 'test_workbench.py'
```

## Ce que GitHub Actions a effectivement exécuté

| Exécution sur la révision étudiée | Résultat affiché |
| --- | --- |
| CI principale, 9 novembre | Compilation de `PnP3` et `Pnp4`, tests et script d’audit réussis. [Tâche et étapes](https://github.com/khanukov/p-np2/actions/runs/42569943786/job/129004755907) · [Cibles de compilation](https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/.github/workflows/ci.yml#L44-L61) |
| Second flux CI, 9 novembre | Arrêt à la récupération du cache Mathlib. [Tâche et étapes](https://github.com/khanukov/p-np2/actions/runs/42569943691/job/129004755777) |
| Pilote idée-vers-Lean, 9 novembre | Échec de l’étape groupant la compilation du noyau requis et les épreuves du pilote. Le détail des étapes suffit seulement à localiser cet échec au sein du flux. [Tâche et étapes](https://github.com/khanukov/p-np2/actions/runs/42569943728/job/129004755948) |
| Audit nocturne, 27 novembre | Récupération du cache réussie, puis échec du contrôle en mode `UNCONDITIONAL=1`. La seule couleur de ce contrôle ne tranche aucune question mathématique. [Tâche et étapes](https://github.com/khanukov/p-np2/actions/runs/45993399275/job/140486645098) · [Commande de l’audit](https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/.github/workflows/nightly-unconditional.yml#L25-L29) |

Le rapport d’expérience du pilote est versionné dans le dépôt. Il rattache ses mesures au commit de base `360e252` et à trois énoncés d’essai. Il documente une expérience distincte de l’exécution GitHub du 9 novembre sur `88f8c84`. [Révision et objectifs de l’expérience](https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/research/idea_lean_pilot/MEASUREMENTS.json#L2-L21)

## Portée de la lecture Puissance 3

La méthode a été adaptée à une fiche de dépôt. Les unités de lecture sont les déclarations Lean, les passages de documentation et les reçus d’exécution. Une première passe a suivi l’argument du dépôt. En parallèle, une extraction indépendante a relevé les types, les quantificateurs et les bornes sans consulter la fiche. Une contre-lecture a ensuite confronté le texte rédigé aux déclarations. Le contrôle du profil CKLM ci-dessus rapproche aussi la définition de sa source publiée.

La contre-lecture a vérifié 35 points. Deux corrections concernent la piste `pnp3`. Le support d’une formule recense les variables écrites dans l’arbre. Ainsi, $x\land\neg x$ contient $x$ bien que sa valeur soit toujours fausse. La variante à paramètres fixés reste ouverte prise isolément. Son association avec la condition précise `uniformProvenance` entraîne une contradiction déjà démontrée dans le dépôt. [Définition du support](https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/pnp3/Complexity/Interfaces.lean#L98-L104) · [Réfutation de la conjonction](https://github.com/khanukov/p-np2/blob/88f8c84eb0026a2f991640a7cc45c337ee2251c0/pnp3/Tests/FormulaSupportBoundsFalsifiabilityProbe.lean#L522-L550)

Le périmètre couvre la voie autonome, deux voies historiques, les compléments `lengthwise_search` et `solver_to_dag`, ainsi que l’expérience du pilote. Les répertoires d’archives, la totalité des lemmes importés et les performances de l’orchestrateur restent hors de cette fiche. Les relectures ont été menées par des agents de la même famille de modèles. Il s’agit d’une revue documentaire et arithmétique, sans certification externe du développement Lean.
