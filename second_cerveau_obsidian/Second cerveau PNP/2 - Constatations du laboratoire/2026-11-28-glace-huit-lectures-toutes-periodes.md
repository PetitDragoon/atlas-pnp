---
aliases:
  - "Huit lectures de glace incompatibles à toutes les périodes paires dès quatre"
origine: "laboratoire"
releve: "2026-11-28"
source: "fiches/2026-11-28-glace-huit-lectures-toutes-periodes.md"
---

# Huit lectures de glace incompatibles à toutes les périodes paires dès quatre

Statut — Construction uniforme de CYC-0026 sur le réseau périodique de glace Ih idéale du laboratoire.  
Relevé — 2026-11-28  
Mots-clés — glace Ih, constante uniforme, propagation locale, tranches, quatrième coupe, coupure, flot entier  
Concepts — modele, decision, coupure, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 12)

## Questions et réponses

**Comment imposer quelques flèches qui respectent tous les contrôles locaux mais rendent impossible l’équilibre du réseau entier, même quand il grandit ?** On choisit une région dont la frontière garde quatorze liaisons à toute période paire dès quatre. Huit sorties y sont imposées alors que l’équilibre en autorise sept. Leurs extrémités sont distinctes et les contrôles par tranches les acceptent.

**Si on agrandit le réseau de glace, le même motif de huit flèches reste-t-il impossible ?** Oui, pour toute période paire dès quatre. La région de huit sites conserve quatorze liaisons de bord. Huit sorties prescrites dépassent les sept possibles, alors que la propagation au point fixe, les tranches historiques et la quatrième coupe acceptent le motif.

**Retirer une flèche du motif suffit-il à prouver que huit est le minimum en période quatre ?** CYC-0026 obtient un prolongement après chacun des huit retraits, ce qui établit la minimalité par inclusion de ce motif. CYC-0046 établit ensuite que toute prescription d’au plus sept lectures acceptée par la propagation en période quatre se prolonge. La borne inférieure pour les périodes paires supérieures reste ouverte. [[2 - Constatations du laboratoire/2026-11-28-glace-minimum-huit-periode-quatre|Minimum en période quatre]]

## En mots simples

Chaque site doit recevoir autant de flèches qu’il en envoie. Il en va donc de même pour une région entière, puisque chaque flèche intérieure sort d’un site de la région et entre dans un autre site de cette même région. Sur les quatorze liaisons qui traversent la frontière choisie, sept seulement peuvent sortir. On peut pourtant imposer huit sorties sans que deux des flèches touchent le même site. La région garde cette forme quand le réseau grandit.

## Ce qui a débloqué

- **Familles** — construction, combinatoire
- **Sphère de départ** — physique mathématique
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Compter les liaisons du bord de la région formée par les trois chemins. — ancrage : « Chaque site de R ayant quatre voisins, le bord de R compte 4 × 8 − 2 × 9 = **14 liaisons**. »
- **Hypothèse qui rend l’outil applicable** — Les positions nécessaires aux trois chemins restent distinctes aux périodes considérées. — ancrage : « Les positions horizontales 0, 1, 2 et les couches −1, 0, 1, 2 gardent les distinctions requises modulo n. »
- **Forme d’obstacle levé** — Huit sorties franchissent un bord qui ne peut en admettre que sept, malgré l’accord des contrôles. — ancrage : « Huit sorties prescrites dépassent les sept possibles, alors que la propagation au point fixe, les tranches historiques et la quatrième coupe acceptent le motif. »
- **Ce que l’outil ne donne pas** — Le témoin donne un plafond de huit aux périodes supérieures à quatre.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**K = 8 et n₀ = 4 conviennent.** Pour chaque période paire n ≥ 4, les huit lectures ci-dessous passent la propagation à stabilisation, les 3n bilans des tranches historiques et la quatrième coupe. Elles ne se prolongent en aucune orientation équilibrée. La même région de huit sites donne le certificat pour toutes ces tailles. La borne de huit est une borne supérieure. Le minimum établi en période 2 reste de cinq lectures, avec 112 erreurs de taille minimale. [[2 - Constatations du laboratoire/2026-11-28-glace-quatrieme-coupe|Résultat de période 2]]

## Le motif sur le réseau de période 4

Les trois chemins **10–11–42–43**, **10–9–40–43** et **10–3–34–43** ont les mêmes extrémités. Leur union est la région R = {3, 9, 10, 11, 34, 40, 42, 43}. Dans la numérotation du programme, imposer

```text
4=0, 16=0, 23=1, 25=0, 68=1, 80=1, 85=1, 151=0.
```

Ces huit flèches sortent toutes de R. Les chemins contiennent exactement neuf liaisons internes. Chaque site de R ayant quatre voisins, le bord de R compte 4 × 8 − 2 × 9 = **14 liaisons**. Toute orientation équilibrée doit donc y faire entrer et sortir sept flèches. Les huit sorties imposées laissent six liaisons libres, numérotées 9, 34, 38, 69, 82 et 86. Même toutes entrantes, elles laisseraient un excédent de deux sorties. Le flot refuse. Les huit lectures touchent seize sites distincts. Aucun site ne déclenche la règle locale, et les douze tranches historiques passent leur test.

En retirant tour à tour chacune des huit lectures, le flot rend huit témoins positifs dont toutes les orientations ont été vérifiées. Ce contrôle établit l'irréductibilité de **ce jeu de lectures en période 4**. La recherche du minimum parmi tous les jeux de lectures en période 4 reste ouverte.

## Les mêmes huit lectures pour toute période paire n ≥ 4

Notons Aᵢ(q) et Bᵢ(q) les deux types de sites de la couche i, en position horizontale q = (x,y), indices pris modulo n. Posons c = (1,1), u = A₀(c) et v = B₁(c). Les trois chemins sont

```text
u — B₀(q) — A₁(q) — v      pour q dans {(1,1), (0,1), (1,0)}.
```

Imposer u → B₋₁(c) et v → A₂(c). Pour chacune des trois lignes suivantes, imposer aussi B₀(q) → A₀(t) et A₁(q) → B₁(t).

| q | t |
|---|---|
| (1,1) | (2,1) |
| (0,1) | (0,1) |
| (1,0) | (1,0) |

Dans la couche paire 0, les trois voisins horizontaux de u sont précisément les B₀(q) choisis. Dans la couche impaire 1, les trois voisins horizontaux de v sont précisément les A₁(q). Entre ces couches, chaque B₀(q) est relié à A₁(q). Dans R, la seule autre paire verticale envisageable entre les deux pôles ne constitue pas une arête dès que n ≥ 4. Ces incidences donnent exactement les trois chemins annoncés. Les positions horizontales 0, 1, 2 et les couches −1, 0, 1, 2 gardent les distinctions requises modulo n. Les cibles extérieures sont distinctes. L'alternance des couches se referme parce que n est pair. Les neuf liaisons internes et les seize extrémités des lectures sont ainsi préservées quand n grandit.

Une tranche fixant x, y ou k contient 2n² sites, chacun incident à une seule arête qui sort de la tranche. Son bord compte donc 2n² liaisons, avec n² places dans chaque sens. Dès n = 4, huit prescriptions au total sont trop peu pour déséquilibrer une telle tranche. La propagation n'a ajouté aucune flèche.

## Quatrième coupe et quatrième famille de tranches

Avec s = 0 en A et s = 1 en B, la coupe binaire naturelle sépare les sites selon **h = (x+y+k+s) mod 2**. Cette parité est bien définie sur le tore de période paire et redonne la coupe de CYC-0023 à n = 2. Seule la liaison A–B intérieure à chaque cellule change h. Le bord compte donc n³ liaisons. Pour le côté h = 1, quatre flèches imposées entrent, aucune ne sort et n³−4 liaisons restent libres. En période 4, ce sont quatre entrées pour 60 libres. **La quatrième coupe accepte le motif.**

On peut même affiner h en une coordonnée à n valeurs, **j = x+y+((k+s) mod 2) modulo n**. Une liaison intracellulaire change j d'une unité en valeur absolue modulo n. Une liaison horizontale décalée compense son déplacement en x ou y par le changement de parité locale. Une liaison verticale conserve x et y et change k et s ensemble. Les niveaux j constant ont chacun 2n² liaisons de bord, si bien que leurs n bilans passent eux aussi.

## Suite

- **Renvoi ajouté le 2 décembre 2026 par la direction, sur remarque de GPT pendant la repasse complète (lot 12).** Le paragraphe du motif en période 4 laisse ouverte « la recherche du minimum parmi tous les jeux de lectures en période 4 ». Elle est faite depuis : huit est le minimum en période quatre, car toute prescription d'au plus sept lectures qui passe la propagation admet une orientation complète (CYC-0046 ; fiche [[2 - Constatations du laboratoire/2026-11-28-glace-minimum-huit-periode-quatre|En période quatre, huit lectures sont le minimum]]). La deuxième question de cette fiche le disait déjà. Le paragraphe d'origine reste écrit tel quel, comme trace.

## Reproduction

Le programme utilise le générateur historique, la fermeture à stabilisation et le flot exact. Il recompte directement les frontières et rend les masques vérifiés pour les périodes 4, 6, 8, 12 et 16. Le passage à toutes les périodes paires n ≥ 4 découle des incidences locales et des tailles de frontière démontrées ci-dessus. [Démonstration détaillée](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0026.md) · [Mesures](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0026-glace.json) · [Programme](../../../experiences/glace_motif_transportable.py)

```sh
python3 -B experiences/glace_motif_transportable.py
```

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-glace-quatrieme-coupe|Les 112 erreurs minimales de la glace de période 2]] (précise par une obstruction uniforme, qui lui échappe, la portée de la quatrième coupe étudiée dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/2026-11-28-glace-huit-lectures-toutes-periodes.md`](../../../fiches/2026-11-28-glace-huit-lectures-toutes-periodes.md)
