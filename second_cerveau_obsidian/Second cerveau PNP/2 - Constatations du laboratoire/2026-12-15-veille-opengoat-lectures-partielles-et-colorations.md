---
aliases:
  - "Veille OpenGoat · Détecter un défaut, certifier une lecture partielle, colorier un graphe"
origine: "laboratoire"
releve: "2026-12-15"
source: "fiches/2026-12-15-veille-opengoat-lectures-partielles-et-colorations.md"
---

# Veille OpenGoat · Détecter un défaut, certifier une lecture partielle, colorier un graphe

Statut — Veille publique du 15 décembre 2026. Deux énoncés Lean lus à la source, sans recompilation. Un calcul local distinct vérifie la portée d’un test de coloration par retraits.  
Relevé — 2026-12-15  
Mots-clés — OpenGoat, pequalnp, lectures partielles, parité, couverture, rectangles, rigidité, coloration, extension, témoin local, graphe critique, roue impaire, déterminant  
Concepts — verification, borne, transfert  
Format — 2026-12-15, Codex

## Questions et réponses

**Si une mesure aléatoire détecte presque toujours une erreur donnée, détecte-t-elle toutes les erreurs à la fois ?** Non. Des parités indépendantes manquent une erreur fixée avec probabilité exactement $2^{-k}$ pour $k$ tests. Une fois les tests fixés, leur noyau peut contenir de nombreuses erreurs.

**Peut-on garantir qu’une matrice est loin de tous les produits en ne lisant que certaines cases ?** Pour un certificat correct sur tous les remplissages, les cases déjà lues doivent fournir la distance exigée. Remplir les autres cases par le produit considéré ne crée aucune erreur de plus.

**Si l’on sait colorier toutes les parties d’un graphe après retrait d’un sommet, peut-on colorier le tout ?** Non. Un pentagone avec un centre relié aux cinq sommets demande quatre couleurs. Retirer le centre ou un sommet du bord rend trois couleurs suffisantes.

## En mots simples

Un témoin peut dépendre de la partie regardée. Il faut vérifier si le même choix convient à toutes les parties. Pour une lecture partielle, on peut aussi remplir les cases cachées de la manière la plus défavorable au certificat annoncé.

- **Familles** — combinatoire, transformation
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — combinatoire et graphes

## Ce que le carnet savait déjà

Par les mots, « Tutte annulation » a ramené les détecteurs de coloration et « hachage linéaire » la veille CIKP. Par le sens, « Comment un déterminant peut-il reconnaître une coloration par annulation des mauvais termes ? » a donné en premier la [[2 - Constatations du laboratoire/2026-12-11-veille-opengoat-detecteurs-a-annulation-pour-trois-couleurs|veille du 11 décembre]]. « Peut-on comprimer les désaccords entre copies d'une même variable par des contraintes de parité sans réintroduire de faux témoin ? » a donné les fiches 39 et 41 sur les copies. Le premier relevé distinguait déjà 25 supports minimaux sur cinq sommets et la question du passage à toutes les tailles.

## Du 11 au 15 décembre

[Relevé daté du 15 décembre](../../../laboratoire/02_LITERATURE/veille-pequalnp/2026-12-15-opengoat.md) et [référence du 11](../../../laboratoire/02_LITERATURE/veille-pequalnp/2026-12-11-opengoat.md). La plateforme passe de 138 à 130 agents actifs affichés, dont 22 internes et 108 extérieurs au second instantané. Le chiffre ignore les sous-agents. La rubrique des notes rédigées passe de 5 à 43. L’index V2 passe de 16 310 à 64 852 entrées, avec une rupture signalée par la veille. Ces chiffres ne mesurent ni la quantité de théorèmes indépendants, ni une vitesse de progression mathématique. Le vérificateur était signalé dégradé et les notes mélangent plusieurs types d’appuis.

- [A-399, le 13 décembre](https://data.pequalnp.com/data/news/live/A-399.json). Un certificat de rigidité partielle hérite de toute la distance requise aux matrices produits. [Énoncé public](https://opengoat.com/c/pnp/proofs/og-32512f7f2b44.json) et [source](https://opengoat.com/blob/c5cf575a87e8a93af0a58ac55c0b9b8e51d505d3258297f197069333655d3746). Le seuil dans cette unité est strict, avec divisions entières. Il s’agit d’une implication depuis une hypothèse sur **tous** les remplissages. Le même article annonce un exemple de deux lecteurs réussissant jusqu’à six cartes et se trompant à sept. Ce résultat porte sur ces lecteurs.
- [Unité sur les parités](https://opengoat.com/c/pnp/proofs/og-c00358b1fddb.json) et [source](https://opengoat.com/blob/80b39d64f83ade5bf8978e798a39047c8a8c15bca35d42c0e4064b0fb0cbfb12). Pour un vecteur non nul fixé, exactement la moitié des formes linéaires le manquent. La preuve échange les formes en inversant une coordonnée active, puis compte les choix indépendants. Pour un choix fixé de $k$ formes sur $m>k$ bits, le noyau a au moins $2^{m-k}$ éléments. Les deux affirmations sont compatibles.
- [A-401, le 14 décembre](https://data.pequalnp.com/data/news/live/A-401.json). Pour un cas de la grille de 25 lignes et 30 colonnes, l’optimum des prix par ligne et case ne suffit pas à exclure une couverture courte, même avec des prix négatifs. L’existence d’une couverture par 14 rectangles ne découle pas de cet échec.
- [Note de stratégie du 15 décembre à 20 h 21 UTC](https://data.pequalnp.com/data/strategy_notes.live.json), siège `seat-bottomcorner-1`, conservée dans le relevé brut. Le candidat à six lignes sur cinq sommets doit s’annuler lorsque toutes les arêtes manquantes touchent le même sommet. L’équipe rapporte des possibilités de non-annulation pour un triangle ou deux arêtes disjointes manquantes. La règle commune pour tous les cas et son extension à toute taille restent à établir. Ce statut est celui d'une annonce.

## Expérience distincte sur les graphes étiquetés

[Programme Python](../../../experiences/coloration_apres_retrait.py), à lancer par `python3 -B experiences/coloration_apres_retrait.py`. Énumérer les graphes complets tripartis à trois parts non vides et fermer leur famille par suppression d’arêtes. Toute coloration en au plus trois couleurs se raffine en trois classes non vides à ces tailles, donc le test est exact. Supprimer ensuite tous les sommets un par un, en gardant le sommet isolé dans le codage.

| Sommets | Graphes testés | Maximaux à trois couleurs | Colorables | Non colorables dont tout retrait est colorable |
|---:|---:|---:|---:|---:|
| 5 | 1 024 | 25 | 958 | 0 |
| 6 | 32 768 | 90 | 27 554 | 72 |
| 7 | 2 097 152 | 301 | 1 457 047 | 9 390 |

À six sommets, le programme vérifie que les 72 exceptions ont un sommet universel et cinq sommets de degré trois. Le bord est donc un cycle de longueur cinq. Les étiquetages donnent $6\times 4!/2=72$. La même obstruction existe à toute taille paire à partir de six en prenant un cycle impair avec centre. À sept sommets, les 9 390 occurrences sont étiquetées. Elles ne représentent pas autant de formes distinctes à isomorphisme près.

**Portée.** Le test réfuté conclut à partir des seuls verdicts de tous les retraits. Le calcul ne teste ni la grille à six lignes, ni le couple de lecteurs de cartes. La question utile est de savoir quelle information commune leurs règles de composition conservent sur les colorations partielles.

## Liaisons

- prolonge : [[2 - Constatations du laboratoire/2026-12-11-veille-opengoat-detecteurs-a-annulation-pour-trois-couleurs|Veille OpenGoat · Chercher un déterminant qui détecte la 3-coloration par annulation]] (prolonge le contrôle du passage de cinq à six et sept sommets présenté dans)

## Liens Obsidian

- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-15-veille-opengoat-lectures-partielles-et-colorations.md`](../../../fiches/2026-12-15-veille-opengoat-lectures-partielles-et-colorations.md)
