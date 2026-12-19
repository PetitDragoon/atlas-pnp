---
aliases:
  - "Famille 275 · Ce que l’énergie de Coulomb encode, et comment reconstruire les états d’un chemin"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-275/README.md"
---

# Famille 275 · Ce que l’énergie de Coulomb encode, et comment reconstruire les états d’un chemin

Statut — Appui local à CYC-0044 pour reconstruire les états d’une chaîne de différences. La difficulté du problème électronique porte sur un autre problème de décision.

Relevé — 2026-11-28

Mots-clés — énergie électronique, dureté QMA, charges nucléaires, différences sur un chemin, fermeture de parité

Concepts — promesse, decision, affine, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 41)

## Questions et réponses

**Comment garantir qu’une configuration électronique oubliée dans un modèle simplifié ne fera pas tomber l’énergie sous le seuil prévu ?** La réduction doit contrôler l’énergie sur tous les états du continu, y compris ceux qui utilisent les modes écartés. Elle pénalise ces modes et borne leur interaction avec ceux qui ont été retenus. L’erreur sur l’énergie demeure ainsi compatible avec l’écart entre les deux réponses promises.

**Les grandes charges nucléaires binaires sont-elles nécessaires à la difficulté QMA de l’énergie coulombienne ?** Un second manuscrit conserve la difficulté QMA avec des noyaux tous de charge unitaire, à positions rationnelles distinctes, et des électrons fermioniques à spin dans le continu.

**Comment reconstruire les états d’un segment du cycle 44 à partir des différences de bits ?** Après choix du premier état, chaque état suivant est obtenu en cumulant les différences modulo deux. Ce calcul suppose le segment identifié, puis les fermetures doivent encore être vérifiées.

## En mots simples

On veut représenter un problème de décision par l’énergie la plus basse d’un système d’électrons. Garder quelques modes simplifie le calcul, mais un état oublié pourrait avoir une énergie encore plus basse. Il faut donc montrer ce qu’il en coûte d’occuper un mode écarté et combien on peut gagner en le mélangeant aux autres. Ces deux estimations encadrent l’énergie réelle assez étroitement pour conserver la réponse. La construction fonctionne même avec des noyaux portant tous la même charge unitaire.

## Ce qui a débloqué

- **Familles** — réduction, construction
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Coder un modèle fini de spins dans des modes électroniques et contrôler l’énergie sur leur complément.
- **Sphère d’accueil** — physique mathématique
- **Outil** — Pénalisation du complément et estimation de son couplage aux modes choisis. — ancrage : « La borne inférieure résulte d’une pénalité positive sur les modes omis et d’une majoration de leur couplage aux modes retenus. »
- **Hypothèse qui rend l’outil applicable** — Les instances à charges unitaires ont un nombre polynomial de noyaux et d’électrons et un écart de décision minoré. — ancrage : « La réduction produit un nombre polynomial de noyaux et d’électrons, des rationnels de longueur polynomiale et $b-a\ge1$. »
- **Forme d’obstacle levé** — Préserver la réponse négative même si un état du continu utilise des modes omis. — ancrage : « Un état oublié pourrait passer sous le seuil. »
- **Ce que l’outil ne donne pas** — La dureté prouvée laisse ouverte l’existence d’une procédure de vérification quantique pour le problème électronique lui-même.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Une question d’énergie sur tous les états électroniques

On fixe des noyaux dans l’espace à trois dimensions. Jusqu’où l’énergie des électrons peut-elle descendre, si l’on autorise toutes les fonctions d’onde compatibles avec leur antisymétrie, dans tous les secteurs de spin ? On note cette borne inférieure $E_0$, même si aucun état ne l’atteint. Deux seuils rationnels $a<b$ distinguent les réponses OUI ($E_0\le a$) et NON ($E_0\ge b$). Les entrées promises excluent l’intervalle ouvert entre les deux. L’écart $b-a$ mesure la précision de la décision. La distance entre deux niveaux d’énergie de la molécule est une autre grandeur. L’énergie ici est celle des électrons, avec attraction des noyaux et répulsion entre électrons. Les noyaux étant fixes, leur répulsion mutuelle est omise par convention. [M1, p. 1–2, §1.1 et tableau 1] [M2, p. 2, équation (H) et tableau 1].

**M1, charges entières écrites en binaire.** Les données sont les positions rationnelles distinctes d’au moins un noyau, leurs charges entières strictement positives, le nombre $N\ge1$ d’électrons en unaire et les deux seuils. Soit $L$ la longueur totale de cet encodage. Pour la promesse $b-a\ge L^{-1}$, tout problème de QMA (vérification quantique polynomiale avec témoin quantique de taille polynomiale) se réduit à cette décision par une transformation classique déterministe en temps polynomial qui préserve OUI et NON. Les instances construites ont même $b-a\ge1$. Des charges exponentielles en valeur restent descriptibles avec un nombre polynomial de bits. M1 les utilise pour régler le passage d’un électron entre des puits éloignés, en contrôlant l’erreur relative de ce passage. [M1, p. 2, théorème 1.1, p. 3–4, §1.3, p. 32–33, proposition 4.8, et p. 46, (6.11)–(6.13)]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Continuum-Coulomb-hardness-with-binary-nuclear-charges-September-24-2026/Continuum-Coulomb-hardness-with-binary-nuclear-charges-September-24-2026.pdf)

**M2, chaque charge vaut un.** Avec les mêmes conventions de position, d’électrons et de seuils, la difficulté QMA subsiste sur cette restriction. La réduction produit un nombre polynomial de noyaux et d’électrons, des rationnels de longueur polynomiale et $b-a\ge1$. Décomposer une charge exponentielle de M1 en autant de noyaux aurait déjà un coût d’écriture exponentiel. M2 repart du problème de spins de Heisenberg sur une grille carrée. Il construit une densité de charge positive ou nulle, puis la remplace par des points de masse égale qui deviennent des charges unitaires après changement d’échelle. Le théorème de M2 implique la difficulté de la classe plus large de M1. Les deux constructions ont des preuves distinctes. L’appartenance du problème électronique à QMA reste ouverte dans ces articles. [M2, p. 2, théorème 1, p. 3–4, stratégie et source, p. 14–15, §6 et proposition 4, et p. 21, §8.4] [M1, p. 3, §1.2]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/QMA-hardness-of-continuum-Coulomb-energy-with-unit-nuclear-charges-September-24-2026/QMA-hardness-of-continuum-Coulomb-energy-with-unit-nuclear-charges-September-24-2026.pdf)

Une difficulté commune est de conserver la réponse NON. Restreindre la recherche à quelques modes électroniques donne une borne **supérieure** sur l’énergie la plus basse. Un état oublié pourrait passer sous le seuil. Dans les unités dilatées et décalées de M2, $E_\Pi$ désigne le minimum sur les modes retenus. Pour les instances construites avec $N=m$ électrons, où $m$ est le nombre de sites du modèle fini, et une échelle polynomiale $\lambda$ suffisamment grande, la proposition 5 borne l’infimum complet entre $E_\Pi-p(n,D)\lambda^{-4/3}$ et $E_\Pi$. Ici $p$ est un polynôme dans les paramètres de construction. La borne inférieure résulte d’une pénalité positive sur les modes omis et d’une majoration de leur couplage aux modes retenus. Elle vaut pour tout état antisymétrique normalisé du domaine de la forme. [M2, p. 17, proposition 5, (8)] [M1, p. 39–40, lemme 5.4 pour la construction à charges binaires].

## Le geste qui se transpose au cycle 44

**Dans M1.** Pour les contacts de sa géométrie à $m$ sites, le lemme 2.5 prescrit arbitrairement une variation réelle $d_{ij}$ de longueur **au premier ordre**. Il construit des déplacements $s_i$ tels que $u_{ij}\cdot(s_j-s_i)=d_{ij}$ pour toute arête de contact de vecteur unitaire $u_{ij}$, avec $\max_i|s_i|\le6m\max_{ij}|d_{ij}|$ lorsque l’ensemble des contacts est non vide. Une étape de la preuve fixe la première coordonnée axiale d’un chemin à zéro, puis ajoute la différence de chaque arête pour obtenir la coordonnée suivante. Les couplages entre les autres coordonnées sont traités séparément dans cette géométrie. [M1, p. 9–10, lemme 2.5 et (2.9)–(2.11)].

**Dans le laboratoire.** Une fois le mot public $w$ fixé, les segments reconnus donnent des équations $z_u\oplus z_v=\lambda_e(w)$, où les $z$ sont les bits partagés et $\lambda_e(w)$ le bit inscrit sur l’arête. Les agents choisissent une racine par arbre, propagent les valeurs, puis vérifient chaque arête hors de la forêt. Le cycle démontre également dans quelles familles les équations sont disponibles à partir des clauses. [Preuve de CYC-0044, §2–4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0044.md) · [Bilan du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0044.md)

**Transfert et essai.** Sur un chemin, la récurrence de M1 résout une équation de différences en prenant les sommes partielles. Son écriture sur les bits remplace l’addition réelle par l’addition modulo deux. Le bit initial et les étiquettes fournissent ainsi un témoin explicite pour toutes les équations du chemin. Quand le chemin se referme, il faut retrouver le bit initial. Dans le petit cercle du laboratoire ($r=2$, $d=1$), écrivons le mot dans l’ordre $(u_0,v_0,u_1,v_1)$. Le mot 0101 donne les quatre étiquettes $(1,0,1,0)$ et les états successifs $(0,1,1,0)$ ferment le tour. Le mot 0001 donne $(0,0,1,0)$ et ramènerait la racine de 0 à 1. L’énumération des 16 mots et des 16 affectations d’états par mot retrouve huit OUI à deux témoins et huit NON sans témoin. La géométrie de M1 autorise ses variations indépendantes parce que les accumulations scalaires se font sur des chemins disjoints. Supprimer le contrôle des arêtes hors forêt dans le cycle 44 ferait accepter 0001.

**Verdict.** Le cumul des différences dans M1 justifie à nouveau l’étape de reconstruction sur un chemin déjà identifié de CYC-0044. Le contrôle des fermetures, la découverte des segments dans les clauses et leur coût gardent leurs justifications propres au laboratoire. Les deux théorèmes de dureté électronique ne tranchent pas P contre NP.

**Portée des contrôles.** Lecture ciblée des passages paginés cités dans les deux manuscrits, inspection sur les rendus des pages 2 et 9 de M1 et 2 et 17 de M2. La contre-lecture a porté sur le sens des deux bornes d’énergie, les quantificateurs des théorèmes et la fermeture du chemin. Le calcul exhaustif ci-dessus contrôle 256 couples mot–états sur les relations d’interface. Les réductions moléculaires et le programme de découverte des clauses n’ont pas été réexécutés. L’index officiel fourni ne répertorie aucune déclaration Lean pour ces deux titres. La lecture et le calcul sont dus à un seul lecteur, sans audit indépendant de cette fiche.

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages d’emploi des manuscrits [M1 (références p. 46)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Continuum-Coulomb-hardness-with-binary-nuclear-charges-September-24-2026/Continuum-Coulomb-hardness-with-binary-nuclear-charges-September-24-2026.pdf#page=46), [M2 (références p. 21)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/QMA-hardness-of-continuum-Coulomb-energy-with-unit-nuclear-charges-September-24-2026/QMA-hardness-of-continuum-Coulomb-energy-with-unit-nuclear-charges-September-24-2026.pdf#page=21).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| J. M. Melenk et I. Babuška, *The partition of unity finite element method: Basic theory and applications* | 1996 | Approximation polynomiale locale assemblée par une partition de l’unité. M1, p. 4, 18 (réf. 7). | à verser |
| P. W. Anderson, *New approach to the theory of superexchange interactions* | 1959 | Échange de spins effectif obtenu par double occupation virtuelle. M2, p. 3, 9 (réf. And59). Voir aussi M1, p. 10. | à verser |
| Sergey Bravyi, David P. DiVincenzo et Daniel Loss, *Schrieffer–Wolff transformation for quantum many-body systems* | 2011 | Élimination des états de haute énergie au second ordre. M2, p. 4 (réf. BDL11). Voir aussi M1, p. 4–5. | à verser |
| Toby S. Cubitt, Ashley Montanaro et Stephen Piddock, *Universal quantum Hamiltonians* | 2018 | Problème de départ difficile sur la grille à couplages de taille polynomiale. M2, p. 3–4 (réf. CMP19). Voir aussi M1, p. 5, qui renvoie aussi à la version longue de 2019. | à verser |
| Bernard Dacorogna et Jürgen Moser, *On a partial differential equation involving the Jacobian determinant* | 1990 | Transport d’une densité par un champ dont on contrôle le jacobien. M2, p. 14 (réf. DM90). | à verser |
| Jürgen Moser, *On the volume elements on a manifold* | 1965 | Déformation continue des densités avant le placement des charges égales. M2, p. 14 (réf. Mos65). | à verser |
| Stephen Piddock et Ashley Montanaro, *The complexity of antiferromagnetic interactions and 2D lattices* | 2017 | Réalisation de couplages de signe prescrit par des paires médiatrices. M2, p. 3–4 (réf. PM17). Voir aussi M1, p. 6. | à verser |
| Barry Simon, *Semiclassical analysis of low lying eigenvalues. I. Non-degenerate minima: asymptotic expansions* | 1983 | Localisation spatiale de la forme et contrôle du coût des dérivées. M2, p. 12 (réf. Sim83). Voir aussi M1, p. 37. | à verser |
| Gerald Teschl, *Mathematical Methods in Quantum Mechanics: With Applications to Schrödinger Operators* | 2009 | Représentation par une forme fermée et caractérisation variationnelle de l’infimum. M2, p. 2 (réf. Tes09). Voir aussi M1, p. 14 pour le domaine de l’opérateur. | à verser |
| Norbert Schuch et Frank Verstraete, *Computational complexity of interacting electrons and fundamental limitations of density functional theory* | 2009 | Voie de réduction par un modèle d’électrons sur réseau et comparaison avec les modes complémentaires, reprise avec des potentiels coulombiens. M1, p. 2–3 (réf. 13). | à verser |

## Liens Obsidian

- Concept : [[Concepts/Délimiter les cas OUI, NON et hors promesse|Délimiter les cas OUI, NON et hors promesse]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-275/README.md`](../../../fiches/openai-math-275/README.md)
