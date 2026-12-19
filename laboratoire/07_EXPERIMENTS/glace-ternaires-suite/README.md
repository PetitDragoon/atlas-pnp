# Relecture de la question quantitative de CYC-0042

Le mandat porte sur le nombre de sites ternaires après projection. CYC-0042 a déjà établi que trois états par site suffisent et que deux sont insuffisants dès l’ordre trois. La nouvelle question impose le même modèle de poids, le polynôme générique et ses coefficients. [Énoncé commun](spec.md) · [Fiche de synthèse](../../../fiches/2026-11-28-glace-borne-quadratique-sites-ternaires.md)

Les trois recherches ont démarré dans des contextes séparés avec des rapports scellés avant confrontation. [A](a.md) a éprouvé un réseau de permutations et ses multiplicités, [B](b.md) a cherché une obstruction sans limite sur les sites binaires, [C](c.md) a recompté les états des tables historiques. Les trois s’accordent sur la dimension affine et l’irréductibilité. Cette convergence repose sur le même mécanisme mathématique et la même famille de modèles. L’essai de routage et le recomptage sur les couches apportent des vérifications distinctes.

La preuve a ensuite été soumise à un [contradicteur](critique.md), à un [contrôle de formalisation mathématique](formel.md), puis à un [audit](../../05_PROOFS/CRITICISM/glace-borne-sites-ternaires-audit.md) distinct. En réponse aux objections, la version soumise à l’audit précise les masques aux sites A et B, l’unicité du prolongement et les cas aux ordres 1 et 2. Le manuscrit est un complément daté à la question du cycle clos. [Preuve relue](../../05_PROOFS/DRAFTS/glace-borne-sites-ternaires.md)

La priorité a été donnée à une minoration insensible aux signes et à un majorant vérifiable sur l’implantation existante. Six missions directes ont été distribuées, trois pour les recherches et trois pour la critique, la formalisation et l’audit. Aucun appel n’a été réservé par le lanceur. Le coût monétaire et les jetons ne sont pas mesurés. La borne concerne le modèle de projection de la glace pondérée.

```sh
python3 -B experiences/glace_borne_sites_ternaires.py
```

Le calcul compare les coefficients monôme par monôme pour les ordres 1 à 6 et sonde les états physiques individuellement jusqu’à l’ordre 4. Le second calcul relit les mêmes coefficients sur une boucle dont les poids produisent des annulations. [Mesures](../RESULTS/glace-borne-sites-ternaires.json)
