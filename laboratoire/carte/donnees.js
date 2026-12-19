window.CARTE = {
  "cycles": [
    {
      "id": 1,
      "titre": "Le double comptage",
      "titreOfficiel": "Recette du laboratoire : inclusion-exclusion sur une liste finie",
      "question": "Si l’on compte séparément les éléments d’une liste qui vérifient deux conditions, comment retrouver le nombre de ceux qui vérifient au moins une condition ?",
      "resultat": "On additionne les deux comptes, puis on retire les occurrences qui vérifient les deux conditions. Lean vérifie l’identité pour toute liste finie, doublons compris.",
      "limite": "Cette première épreuve valide la chaîne de vérification sur une identité classique de comptage. Le coût de résolution de SAT reste ouvert.",
      "critereArret": "",
      "parents": [],
      "liens": {},
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0001.md",
      "axe": "socle",
      "direction": "transversal",
      "niveau": 4,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "L’identité classique sur positions a franchi les cinq contrôles et l’audit d’adéquation. Lancer les prochaines recherches selon ce protocole lorsque leur cycle sera ouvert.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "source-lean",
        "journal-lean",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 2,
      "titre": "Compter par morceaux",
      "titreOfficiel": "Clauses et parités sur un arbre de décomposition donné",
      "question": "Si l’on sait dans quel ordre réunir les groupes de clauses, peut-on compter exactement les solutions, même en présence de contraintes de parité ?",
      "resultat": "Chaque groupe garde les comptes compatibles avec sa frontière. En réunissant les groupes de l’arbre fourni, on obtient le total en temps 4 puissance w fois un polynôme, où w mesure la plus grande dimension commune de part et d’autre d’une coupure.",
      "limite": "Une large frontière peut faire exploser les tables. La méthode suppose aussi que l’arbre est fourni.",
      "critereArret": "",
      "parents": [
        1
      ],
      "liens": {
        "1": {
          "type": "methode",
          "libelle": "L’inclusion-exclusion fournit un contrôle indépendant de 202 cases des tables de comptage."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0002.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Preuve mathématique revue du comptage exact sur entrée explicite avec arbre fourni en C·4^w·(N+1)^e transitions. Sept théorèmes locaux Lean vérifiés. La preuve formelle de bout en bout reste ouverte. Pour la décision de SAT, étudier la compression des états.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-c",
        "exploration-b",
        "confrontation",
        "cible-lean",
        "demonstration",
        "experience",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 3,
      "titre": "La clique à témoins privés",
      "titreOfficiel": "P ≠ NP · largeur des tables de clauses sur la clique à variables privées",
      "question": "Un meilleur ordre de fusion suffit-il à réduire les tables lorsqu’une clause relie chaque paire de variables et possède aussi sa propre variable privée ?",
      "resultat": "Quel que soit l’arbre, une fusion doit écrire une liste de longueur exponentielle si elle note chaque réglage possible séparément. Pourtant, on peut compter toutes les solutions de cette famille en temps polynomial.",
      "limite": "La borne concerne l’écriture d’un enregistrement par réglage. Une formule compacte ou un autre algorithme peut éviter cette liste.",
      "critereArret": "",
      "parents": [
        2
      ],
      "liens": {
        "2": {
          "type": "suite",
          "libelle": "La clique à variables privées met à l’épreuve les tables du compteur sur tous les arbres."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0003.md",
      "axe": "sat",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Lemme complet sur la famille promise, avec uniformité explicitée dans la réponse aux objections. Revue indépendante et expériences conformes. Conserver le témoin pour comparer les représentations. Le passage à SAT général reste ouvert.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "experience",
        "demonstration",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 4,
      "titre": "Comprimer une frontière",
      "titreOfficiel": "P = NP · taille et coût de fusion des supports SAT comprimés",
      "question": "Peut-on garder une description courte de tous les réglages d’un groupe de clauses qui pourront encore servir à la fusion suivante ?",
      "resultat": "Avec au plus deux littéraux par clause, les descriptions et leurs fusions restent de taille et de coût polynomiaux sur tout arbre. Pour un même exemple à trois littéraux, changer l’ordre des fusions permet aussi d’éviter un diagramme de décision immense.",
      "limite": "Même si les deux diagrammes de départ sont petits, oublier les variables devenues internes peut produire un diagramme de taille supérieure à tout polynôme.",
      "critereArret": "",
      "parents": [
        2
      ],
      "liens": {
        "2": {
          "type": "suite",
          "libelle": "Les tables de comptage deviennent des descriptions des seuls réglages qui peuvent être prolongés."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0004.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Sur tout arbre les supports binaires et les supports conditionnés par un petit transversal ont quatre coûts polynomiaux. Une projection ROBDD sur un nœud précis exige une sortie superpolynomiale pour tout ordre. Une construction explicite sur les mêmes clauses évite ce nœud avec un arbre de largeur logarithmique. Poursuivre le choix de la représentation et de l’arbre. Les bornes générales sur SAT restent ouvertes.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "experience",
        "demonstration",
        "formalisation",
        "source-lean",
        "journal-lean",
        "critique",
        "audit"
      ]
    },
    {
      "id": 5,
      "titre": "Le coût des portes",
      "titreOfficiel": "Gap-MCSP · nombre de portes non affines de tout séparateur général",
      "question": "Combien de portes faut-il pour distinguer les tables qu’un petit circuit peut calculer de celles qui exigent un grand circuit ?",
      "resultat": "Sur les seuils étudiés, tout circuit correct doit employer presque autant de portes non affines que la table a de bits. Ces portes permettent des opérations comme ET, au-delà des parités et de leurs compléments.",
      "limite": "Le résultat approche une porte par bit. La piste qui relie cette borne à P contre NP exige de dépasser le seuil linéaire selon une puissance fixe.",
      "critereArret": "",
      "parents": [],
      "liens": {},
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0005.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Conserver la preuve du certificat et de la borne N−o(N). Le rang ponctuel plafonne à N−1. Poursuivre la piste de séparation exige une mesure globale sensible au partage des portes ou un autre argument superlinéaire. La prémisse de magnification reste ouverte.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 6,
      "titre": "Choisir les fusions",
      "titreOfficiel": "P = NP · choix polynomial de l’arbre de fusion et du format à partir des clauses",
      "question": "Peut-on lire les clauses et choisir automatiquement l’ordre des fusions ainsi que la façon de représenter leurs résultats ?",
      "resultat": "Le sélecteur construit son plan en temps polynomial. Sur les deux familles de référence, la clique binaire et le compteur qui sélectionne un bit, le calcul entier reste polynomial.",
      "limite": "Sur une autre famille bâtie avec des parités, tout arbre produit une frontière dont les réglages possibles sont trop nombreux pour être listés en temps polynomial.",
      "critereArret": "",
      "parents": [
        4
      ],
      "liens": {
        "4": {
          "type": "suite",
          "libelle": "Le sélecteur choisit l’arbre et la représentation que le compteur du cycle 4 recevait séparément."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0006.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Choix du plan polynomial sur les clauses, fusion exacte polynomiale sur les deux familles positives. Les parités privées forcent une table de 2^(n−1) clés sur le plan retenu et au moins 2^ceil(2n/3) clés à une coupure de tout arbre. Poursuivre les représentations symboliques de supports non constants.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "source-lean",
        "journal-lean",
        "critique",
        "audit"
      ]
    },
    {
      "id": 7,
      "titre": "Des portes mises en commun",
      "titreOfficiel": "P ≠ NP · Gap-MCSP · partage des portes et partitions affines de plusieurs tables OUI",
      "question": "Observer plusieurs tables faciles à la fois permet-il de mieux compter les portes qu’un circuit utilise pour les reconnaître ?",
      "resultat": "Une famille explicite de tables acceptées relève la borne du cycle 5 d’une quantité de l’ordre du logarithme du nombre de bits de la table. Le calcul tient compte des portes qui peuvent servir à plusieurs tables.",
      "limite": "Le gain s’ajoute à la borne précédente. Le seuil superlinéaire nécessaire à la piste de magnification reste hors d’atteinte.",
      "critereArret": "",
      "parents": [
        5
      ],
      "liens": {
        "5": {
          "type": "suite",
          "libelle": "Comparer plusieurs tables acceptées relève la borne sur le nombre de portes non affines."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0007.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Conserver les inégalités et le corollaire du simplexe au niveau 3. Le gain additif d’ordre log N ne franchit pas le plafond linéaire. Une poursuite vers la magnification exige une autre mesure ou un argument de taille totale au-delà du volume des fibres.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "experience",
        "demonstration",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 8,
      "titre": "Un intervalle de triplets",
      "titreOfficiel": "P = NP · reconnaître et comprimer des supports non constants aux fusions",
      "question": "Comment résumer les réglages possibles d’une frontière lorsque certains sont autorisés et d’autres interdits ?",
      "resultat": "Sur la famille contenant tous les triplets positifs, le programme fusionne les groupes sans énumérer leurs réglages. Sur l’arbre qui bloquait le cycle 6, un seul intervalle de triplets suffit à chaque frontière non constante.",
      "limite": "Une famille de clauses avec négations impose un nombre exponentiel de clauses si l’on veut décrire directement les variables visibles de la frontière.",
      "critereArret": "",
      "parents": [
        6
      ],
      "liens": {
        "6": {
          "type": "suite",
          "libelle": "Un intervalle décrit les réglages qui étaient trop nombreux pour être listés sur l’arbre choisi."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0008.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Compression locale polynomiale sur succès et classificateur partiel avec témoins. Les triplets complets admettent une plage par support sur le même plan. La parité gardée exige une CNF exponentielle des seules coordonnées, tout en admettant une description par diagramme ou un autre ordre de fusion. Poursuivre la reconnaissance locale de contraintes signées structurées.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "source-lean",
        "journal-lean",
        "critique",
        "audit"
      ]
    },
    {
      "id": 9,
      "titre": "Sous un masque affine",
      "titreOfficiel": "P ≠ NP · Gap-MCSP · distinguer des distributions de tables par des circuits de taille totale superlinéaire",
      "question": "Si l’on brouille la sortie d’un petit circuit en lui ajoutant une parité aléatoire et éventuellement une constante, sa table ressemble-t-elle à une table tirée au hasard ?",
      "resultat": "À 44 variables, un test qui utilise sept portes de parité distingue les deux distributions. L’écart entre ses probabilités d’acceptation est de un demi.",
      "limite": "Cet exemple tranche une taille précise. Il reste possible que le masque soit efficace à des tailles arbitrairement grandes.",
      "critereArret": "",
      "parents": [
        7
      ],
      "liens": {
        "7": {
          "type": "suite",
          "libelle": "Le plafond du comptage de portes motive un nouveau test sur des tables masquées."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0009.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 2,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Bilan partiel audité. Identités de lois et transports de budget démontrés, optimum local reproduit dans les deux calibrations, contre-exemple admissible à n=44. La question restante porte sur des longueurs favorables arbitrairement grandes pour tout couple de paramètres fixé. Le seuil de magnification demeure hors de portée du budget nN.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "experience",
        "demonstration",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 10,
      "titre": "Détecter la parité",
      "titreOfficiel": "P = NP · détecter la parité avant la projection des fusions",
      "question": "Peut-on repérer qu’un interrupteur active une règle de parité avant que la fusion des clauses ne devienne trop coûteuse ?",
      "resultat": "En lisant les clauses avant de fusionner, le programme résume le bloc qui bloquait le cycle 8 en deux possibilités. Selon l’interrupteur, les autres bits sont libres ou doivent avoir une parité paire.",
      "limite": "Deux autres façons d’écrire la même contrainte font échouer le détecteur. La présence d’une règle courte ne garantit donc pas qu’il saura la retrouver.",
      "critereArret": "",
      "parents": [
        8,
        6
      ],
      "liens": {
        "8": {
          "type": "suite",
          "libelle": "Le détecteur attaque la parité gardée qui exigeait une longue liste de clauses."
        },
        "6": {
          "type": "methode",
          "libelle": "Le sélecteur fournit l’arbre sur lequel le détecteur cherche les parités."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0010.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Deux équations avant la fusion sur toute la chaîne gardée. Encodages adverses et réduction coNP audités. Examiner la substitution des égalités avant condensation sur des fragments certifiables.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "source-lean",
        "journal-lean",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 11,
      "titre": "Un deuxième masque",
      "titreOfficiel": "P ≠ NP · Gap-MCSP · avantage des circuits sur le quotient affine avant et après un masque quadratique",
      "question": "Après avoir retiré la partie affine d’une table, que cache un second masque aléatoire qui combine les variables par paires ?",
      "resultat": "À 49 variables et pour des circuits d’au plus 49 portes produisant les tables, deux tests distinguent presque parfaitement les étapes successives du masquage. L’un compare les tables avant et après le second masque, l’autre les tables masquées au hasard uniforme.",
      "limite": "Cette quasi-certitude est établie à une taille donnée. La répartition des profils aux grandes tailles reste inconnue.",
      "critereArret": "",
      "parents": [
        9
      ],
      "liens": {
        "9": {
          "type": "suite",
          "libelle": "Après le masque affine, un deuxième masque modifie les termes à deux variables."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0011.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 2,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Dépassement local de la somme à n=49, minorants des projections et couplages aux grandes longueurs démontrés. Les masses des profils pondérés de Eₘ et le contrôle des autres circuits sur une même suite de longueurs restent à établir.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "experience",
        "demonstration",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 12,
      "titre": "Retrouver les fils copiés",
      "titreOfficiel": "P = NP · substituer les copies certifiées avant la détection de parité",
      "question": "Si un montage cache une parité derrière des fils copiés, peut-on reconnaître les copies et retrouver la règle ?",
      "resultat": "En certifiant que certains fils sont égaux ou opposés, puis en les remplaçant, le détecteur retrouve la parité sur toute la famille à fils copiés du cycle 10.",
      "limite": "Un autre montage de 74 clauses encode la même règle avec des portes OU et ET. Il échappe au détecteur car aucune paire de fils distincts n’y est toujours égale ou opposée.",
      "critereArret": "",
      "parents": [
        10,
        6
      ],
      "liens": {
        "10": {
          "type": "suite",
          "libelle": "Le détecteur retrouve la parité masquée par les fils copiés du cycle 10."
        },
        "6": {
          "type": "methode",
          "libelle": "L’arbre de clauses fixe la frontière à préserver lors du remplacement des copies."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0012.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Quotient privé exact et polynomial; réussite sur le bloc de ports copiés et refus sur une chaîne OU/ET sans copies sémantiques. Étudier les relations de petits sous-circuits.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-c",
        "exploration-b",
        "confrontation",
        "demonstration",
        "experience",
        "source-lean",
        "journal-lean",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 13,
      "titre": "Le réglage disparu",
      "titreOfficiel": "P = NP · retrouver une parité gardée et localiser une solution de bord absente en 3-CNF",
      "question": "Quand une parité dépend d’un interrupteur inconnu, peut-on retrouver cet interrupteur et repérer le seul réglage qui manque ?",
      "resultat": "À partir du bloc et des fils visibles fournis, les comptes repèrent l’interrupteur, puis une comparaison exacte retrouve le réglage manquant. Les 42 essais vont jusqu’à 129 fils visibles.",
      "limite": "Il faut pouvoir construire le diagramme des réglages visibles. Sur d’autres familles, les étapes de construction peuvent demander une place exponentielle.",
      "critereArret": "",
      "parents": [
        12
      ],
      "liens": {
        "12": {
          "type": "suite",
          "libelle": "Le bloc dont les portes échappaient au détecteur sert à retrouver la garde à partir des réglages visibles."
        }
      },
      "filiationDocumentee": true,
      "source": "fiches/44-tomographie-parite-et-mot-manquant.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Avis indépendant favorable : reconnaissance exacte d’une parité gardée à une omission près, campagne reproduite. La maîtrise du coût de projection sur d’autres familles reste ouverte.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 14,
      "titre": "Plusieurs portes, une parité",
      "titreOfficiel": "P = NP · reconnaître les parités calculées par plusieurs portes à partir des clauses",
      "question": "Peut-on reconnaître une parité quand plusieurs portes OU et ET la calculent ensemble ?",
      "resultat": "En isolant un petit groupe de fils internes et en testant les huit réglages de ses trois fils extérieurs, le programme reconnaît la parité. Il traite ainsi les 74 clauses qui lui résistaient au cycle 12.",
      "limite": "Deux variables privées supplémentaires suffisent à empêcher cette recherche sur un montage de 117 clauses. La relation visible reste la même.",
      "critereArret": "",
      "parents": [
        12,
        13,
        6
      ],
      "liens": {
        "12": {
          "type": "suite",
          "libelle": "Le détecteur regroupe les portes OU et ET du témoin à 74 clauses."
        },
        "13": {
          "type": "methode",
          "libelle": "Le montage recâblé sert à tester la reconnaissance d’une parité quand l’entrée et la sortie changent de rôle."
        },
        "6": {
          "type": "methode",
          "libelle": "L’arbre du sélecteur fixe le bord où tester la relation calculée par plusieurs portes."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0014.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Chaîne OU/ET reconnue à toute longueur et témoin de 117 clauses reproduit. La recherche polynomiale d’autarcies privées avant projection mérite un cycle distinct.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-b",
        "exploration-a",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "source-lean",
        "journal-lean",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 15,
      "titre": "Dénombrer les profils",
      "titreOfficiel": "P ≠ NP · Gap-MCSP · masses des profils quadratiques et cubiques par comptage des orbites",
      "question": "Combien de fonctions de petit circuit présentent une combinaison donnée de coefficients à deux ou trois variables ?",
      "resultat": "Pour chaque profil étudié, le nombre de fonctions distinctes qui le réalisent est encadré à grande taille. Si m est le budget de portes, le logarithme de ce nombre est de l’ordre de m log m, avec des bornes valables pour tous les profils.",
      "limite": "Ces encadrements laissent une grande marge sur les proportions. La fréquence relative de chaque profil, nécessaire pour juger l’effet du masque, reste ouverte.",
      "critereArret": "",
      "parents": [
        11
      ],
      "liens": {
        "11": {
          "type": "suite",
          "libelle": "Le comptage des fonctions par profil examine les fréquences dont dépend l’effet du masque."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0015.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 2,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "La preuve sur papier, le témoin distinct, les expériences et l’audit établissent les sous-résultats locaux et asymptotiques sur les effectifs. La conjecture normalisée reste ouverte. Poursuivre sur les excédents relatifs de la boule entière.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "experience",
        "demonstration",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 16,
      "titre": "La flèche forcée",
      "titreOfficiel": "Glace Ih idéale · détecter la disparition des prolongements après observation de liaisons",
      "question": "Dans un réseau de glace où chaque oxygène doit recevoir deux flèches, une observation supplémentaire peut-elle rendre tous les états impossibles ?",
      "resultat": "Un calcul de flot décide si les flèches déjà lues peuvent être complétées. Dans un réseau de 3 456 sites, il montre avant la 263ᵉ lecture qu’une liaison n’a plus qu’un sens possible.",
      "limite": "Les tests locaux à un seul passage manquent certaines impossibilités. Les mesures portent sur cinq tailles d’un réseau idéal dont la géométrie est connue.",
      "critereArret": "",
      "parents": [],
      "liens": {},
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0016-audit.md",
      "axe": "glace",
      "direction": "transversal",
      "niveau": 2,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Jalon expérimental atteint, vérifié indépendamment sur cinq tailles. La fréquence à de nouvelles tailles et les effets de mesures bruitées restent ouverts.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 17,
      "titre": "Comparer deux empreintes",
      "titreOfficiel": "P ≠ NP · Gap-MCSP · borner les collisions du profil cubique des fonctions distinctes",
      "question": "À quelle fréquence deux fonctions de petit circuit, tirées indépendamment, ont-elles la même empreinte sur les coefficients qui combinent trois variables ?",
      "resultat": "À 52 variables et avec au plus 104 portes, chaque mot complet de 50 coefficients cubiques apparaît pour plus de deux puissance 293 fonctions distinctes. Le calcul donne aussi des bornes pour les groupes classés par nombre de coefficients égaux à un.",
      "limite": "Une empreinte peut être très fréquente en nombre absolu et rester rare en proportion. La probabilité que deux tirages aient la même empreinte demeure ouverte.",
      "critereArret": "",
      "parents": [
        15
      ],
      "liens": {
        "15": {
          "type": "suite",
          "libelle": "Les effectifs de chaque profil servent à étudier la fréquence des rencontres entre deux tirages."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 2,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "C-169 reste ouverte. Les identités, les comptages par couche, les contre-épreuves et le régime de budget sous-linéaire sont contrôlés par un contradicteur, le formaliseur et un auditeur distincts.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 18,
      "titre": "Deux lampes équilibrées",
      "titreOfficiel": "Deux lampes équilibrées · décider si elles peuvent s’allumer ensemble",
      "question": "Si deux lampes sont chacune allumées dans la moitié des états possibles d’un montage, peut-on décider efficacement si elles s’allument parfois ensemble ?",
      "resultat": "Toute formule à trois littéraux par clause peut être transformée en un tel montage. Le nombre d’états où les deux lampes s’allument ensemble est exactement le nombre de solutions de la formule.",
      "limite": "Un algorithme polynomial qui lirait les clauses et déciderait cette coïncidence dans tous les montages promis résoudrait P contre NP dans le sens P = NP. Son existence reste ouverte.",
      "critereArret": "",
      "parents": [
        10
      ],
      "liens": {
        "10": {
          "type": "suite",
          "libelle": "Le test sur deux fils devient une question de décision sur deux sorties toujours équilibrées."
        }
      },
      "filiationDocumentee": true,
      "source": "fiches/2026-11-28-deux-lampes-equilibrees.md",
      "axe": "lampes",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Équivalence du problème promis et de P=NP démontrée, auditée au niveau 3 ; Lean contrôle le décompte, la porte finale et le témoin. Le décideur général reste ouvert.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "source-lean",
        "journal-lean",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 19,
      "titre": "Écarter les clauses privées",
      "titreOfficiel": "P = NP · effacer les autarcies privées avant de reconnaître la parité aux fusions",
      "question": "Peut-on simplifier le montage en repérant des fils internes dont un seul réglage suffit à satisfaire toutes les clauses qu’ils touchent ?",
      "resultat": "Sur les 117 clauses du cycle 14, fixer deux fils internes permet d’en retirer vingt en conservant exactement les réglages visibles. Le détecteur retrouve alors la parité.",
      "limite": "Dans certaines familles, il faut régler ensemble un nombre de fils qui grandit avec le montage. Une recherche limitée aux petits groupes finit par les manquer.",
      "critereArret": "",
      "parents": [
        14,
        6
      ],
      "liens": {
        "14": {
          "type": "suite",
          "libelle": "Retirer les clauses satisfaites par deux fils privés répare le témoin à 117 clauses."
        },
        "6": {
          "type": "methode",
          "libelle": "Le retrait garde les réglages possibles à la frontière fournie par l’arbre de clauses."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0019.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Les retraits certifiés sont polynomiaux. Le domaine caché manque à la détection sur la grille même avec une ancre. Examiner comment plusieurs couches peuvent déterminer ensemble un domaine privé.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "source-lean",
        "journal-lean",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 20,
      "titre": "Flèches forcées",
      "titreOfficiel": "Glace Ih · propagation locale à stabilisation et premier témoin de coupure global",
      "question": "En répétant les déductions autour de chaque site de glace, voit-on toujours quand les flèches restantes deviennent impossibles à orienter ?",
      "resultat": "Avec le contrôle des tranches, la propagation retrouve les 75 incompatibilités du premier banc. Sur un réseau de 16 sites, quatre observations laissent 16 configurations possibles, mais une cinquième peut les éliminer toutes sans déclencher d’alerte locale.",
      "limite": "Il faut examiner le bord d’une autre région du réseau pour expliquer cette cinquième observation.",
      "critereArret": "",
      "parents": [
        16
      ],
      "liens": {
        "16": {
          "type": "suite",
          "libelle": "Les mêmes observations de liaisons sont rejouées en propageant les contraintes jusqu’à stabilisation."
        }
      },
      "filiationDocumentee": true,
      "source": "fiches/2026-11-28-glace-apres-propagation.md",
      "axe": "glace",
      "direction": "transversal",
      "niveau": 2,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Rejeu des 75 extinctions, comptage exact 16/16/0, coupure contrôlée et audit indépendant. La première séparation concerne le bilan testé.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 21,
      "titre": "Auxiliaires du tore",
      "titreOfficiel": "P = NP · retrouver les auxiliaires du tore après masquage des clauses binaires",
      "question": "Peut-on retrouver les 25 variables auxiliaires du tore quand on efface l’indice qui les distinguait dans les clauses à deux variables ?",
      "resultat": "Sur deux versions masquées du fichier, les équations de parité retrouvent les 25 noms. Une vérification sur les clauses d’origine autorise alors 250 ou 275 retraits, selon la version.",
      "limite": "Deux clauses redondantes qui touchent des groupes différents suffisent à cacher ces noms, même si le retrait reste valable.",
      "critereArret": "",
      "parents": [
        19
      ],
      "liens": {
        "19": {
          "type": "suite",
          "libelle": "Le tore à 25 auxiliaires est repris en masquant les clauses qui permettaient de les repérer."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0021.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Les deux masques du tore conservent la parité et permettent un retrait certifié après découverte globale. C-213 à C-216 délimitent la règle et son échec sous deux clauses impliquées de supports distincts.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "source-lean",
        "journal-lean",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 22,
      "titre": "Fréquence du terme cubique",
      "titreOfficiel": "P ≠ NP · Gap-MCSP · biais d’un coefficient cubique dans la boule entière de circuits généraux",
      "question": "Parmi les fonctions calculables avec un budget de portes donné, un même terme à trois variables apparaît-il environ une fois sur deux ?",
      "resultat": "Les fonctions qui utilisent très peu de portes occupent une fraction négligeable de l’ensemble. À 52 entrées, celles qui exigent au plus 12 portes représentent moins d’une part sur 2¹⁸⁰ de celles calculables avec 104 portes ou moins.",
      "limite": "Il reste à mesurer l’écart entre les deux fréquences sur les fonctions qui utilisent l’essentiel du budget.",
      "critereArret": "",
      "parents": [
        17
      ],
      "liens": {
        "17": {
          "type": "suite",
          "libelle": "L’étude du profil cubique se concentre sur la fréquence d’un seul de ses coefficients."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0022.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 2,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Clôture du cycle au niveau 2 sur C-208. Résultats de volume au rayon exact, appariements et identités signées vérifiés sur leurs domaines. Le rang un de C-169 demeure ouvert. L’estimation du solde des tailles dominantes justifie la poursuite de la piste.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 23,
      "titre": "La quatrième coupe",
      "titreOfficiel": "Glace de période deux · seuil minimal des lectures et quatrième coupe de Q4",
      "question": "Combien de liaisons faut-il observer, dans le plus petit réseau de glace étudié, pour tromper les contrôles locaux et les six tranches ?",
      "resultat": "Cinq observations sont nécessaires. Les 112 cas manqués à cette taille obligent tous cinq flèches à traverser dans le même sens un bord qui ne peut en laisser sortir que quatre.",
      "limite": "Le classement exhaustif porte sur la période deux et sur cinq observations au plus.",
      "critereArret": "",
      "parents": [
        20
      ],
      "liens": {
        "20": {
          "type": "suite",
          "libelle": "Le contre-exemple de période deux devient une recherche exhaustive du minimum de lectures."
        }
      },
      "filiationDocumentee": true,
      "source": "fiches/2026-11-28-glace-quatrieme-coupe.md",
      "axe": "glace",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Preuve mathématique et expérience exhaustive auditées sur le réseau de période 2 et les prescriptions de zéro à cinq lectures.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-c",
        "exploration-b",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 24,
      "titre": "Deux lampes à fixer",
      "titreOfficiel": "Deux lampes · reconnaître un raccourci automatique pour les triplets signés du cercle et éprouver ses limites",
      "question": "Peut-on choisir deux lampes du cercle pour que les suivantes se décident en ne gardant que deux voisines à la fois ?",
      "resultat": "Le programme reconnaît cette possibilité et décide les formules de cette classe. Il résout ainsi le cercle qui dépassait le budget du solveur précédent.",
      "limite": "Une règle reliant les lampes 1, 4 et 7 suffit à faire échouer la recherche de coupure sur dix lampes, malgré 101 réglages possibles.",
      "critereArret": "",
      "parents": [
        18
      ],
      "liens": {
        "18": {
          "type": "suite",
          "libelle": "Le solveur issu du montage à deux sorties cherche une coupure pour traiter le cercle qui le bloquait."
        }
      },
      "filiationDocumentee": true,
      "source": "fiches/2026-11-28-deux-voisins-apres-coupure.md",
      "axe": "lampes",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "La preuve et les bancs établissent la décision polynomiale sur la classe, avec un témoin précis hors de la garantie. Le problème général reste ouvert.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "experience",
        "demonstration",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 25,
      "titre": "Clauses redondantes du tore",
      "titreOfficiel": "P = NP · retrouver une autarcie du tore malgré plusieurs clauses impliquées",
      "question": "Comment retrouver les variables auxiliaires quand plusieurs règles déjà imposées sont réécrites sous forme de clauses supplémentaires ?",
      "resultat": "Sur les 71 noms du tore étudié, garder les plus petites sous-clauses déduites permet de retrouver les 25 auxiliaires après tout ajout redondant de largeur au plus trois.",
      "limite": "Quatre noms nouveaux cachent une incompatibilité à la propagation et font échouer la découverte, alors que 251 clauses restent retirables.",
      "critereArret": "",
      "parents": [
        21
      ],
      "liens": {
        "21": {
          "type": "suite",
          "libelle": "Le détecteur cherche les auxiliaires après l’ajout des clauses redondantes qui les masquaient."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0025.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "C-223 à C-227. Découverte globale assurée pour tous les ajouts impliqués de largeur au plus trois sur les 71 noms historiques, et certificats sur les occurrences brutes. Limite explicite sur une extension conservatrice à quatre noms frais.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "source-lean",
        "journal-lean",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 26,
      "titre": "Huit flèches impossibles",
      "titreOfficiel": "Glace Ih · obstruction locale de taille bornée pour toutes les périodes paires assez grandes",
      "question": "Les filtres locaux de la glace manquent-ils encore des contradictions quand la taille du réseau augmente ?",
      "resultat": "À toute période paire à partir de quatre, huit lectures imposent huit sorties sur le bord d’une région qui compte quatorze liaisons. Seules sept sorties sont possibles, alors que tous les filtres testés acceptent les lectures.",
      "limite": "Huit est une borne supérieure. Le minimum aux grandes périodes reste à établir.",
      "critereArret": "",
      "parents": [
        23
      ],
      "liens": {
        "23": {
          "type": "suite",
          "libelle": "L’obstruction par une coupe est recherchée sur des réseaux de glace de période croissante."
        }
      },
      "filiationDocumentee": true,
      "source": "fiches/2026-11-28-glace-huit-lectures-toutes-periodes.md",
      "axe": "glace",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Objectif atteint. Le même motif de huit lectures fonctionne pour toute période paire dès quatre, y compris face à la quatrième coupe et à ses fibres. Le minimum de la période quatre reste ouvert.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 27,
      "titre": "Une porte de plus",
      "titreOfficiel": "P ≠ NP · Gap-MCSP · orientations du passage entre les tailles minimales M et M+1",
      "question": "Quand une modification fait passer le coût minimal d’une fonction de M à M + 1 portes, un sens de changement de son coefficient cubique domine-t-il ?",
      "resultat": "Une identité compte la différence entre les deux sens sur tout le passage. Elle permet de borner la contribution des groupes dont les parités varient assez entre les faces de leur table.",
      "limite": "Le poids des autres groupes et la compensation de leurs signes restent à établir au budget de portes demandé.",
      "critereArret": "",
      "parents": [
        22
      ],
      "liens": {
        "22": {
          "type": "suite",
          "libelle": "Les changements du coefficient cubique sont comptés entre deux budgets de portes consécutifs."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0027.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 2,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Clôture après audit au niveau 2. Les deux minima, les décomptes finis, l’identité du passage entier et son découpage à faible corrélation sont établis sur leurs domaines. La prochaine question porte sur les incidences résiduelles signées au même M(n).",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "experience",
        "demonstration",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 28,
      "titre": "Contradiction entre deux gardes",
      "titreOfficiel": "P = NP · sondes par résidu binaire et découverte du tore sous deux systèmes gardés",
      "question": "Peut-on retrouver le tore lorsque deux règles conditionnelles utilisent un nombre quelconque de nouvelles variables ?",
      "resultat": "Si, après fixation des deux gardes, les clauses à deux variables révèlent la contradiction, la méthode retrouve les 25 auxiliaires. Avec la clause qui relie les gardes au tore, elle certifie 251 retraits.",
      "limite": "Dans une formule de 1 605 clauses, deux parités à trois variables cachent la contradiction aux tests binaires.",
      "critereArret": "",
      "parents": [
        25,
        21
      ],
      "liens": {
        "25": {
          "type": "suite",
          "libelle": "Un test sur les clauses binaires révèle la contradiction qui empêchait de retrouver le tore."
        },
        "21": {
          "type": "methode",
          "libelle": "Le tore masqué de 1 592 clauses sert de base aux tests des deux gardes."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0028.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Garantie locale sur toute paire de 2-CNF gardées, découverte de H au point fixe et 251 occurrences certifiées. Le témoin à deux XOR fixe la limite des résidus binaires.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "cible-lean",
        "confrontation",
        "demonstration",
        "experience",
        "source-lean",
        "journal-lean",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 29,
      "titre": "Le cercle caché",
      "titreOfficiel": "3-SAT · retrouver une règle collective et résoudre la jointure du cercle signé",
      "question": "Comment retrouver l’ordre de lampes présentées en vrac et vérifier en même temps les règles qui relient des points éloignés du cercle ?",
      "resultat": "Avec t clauses supplémentaires, la recherche du cercle et la décision coûtent ensemble au plus 2ᵗ fois un polynôme en la taille du fichier. La méthode résout le témoin à dix lampes du cycle précédent.",
      "limite": "Avec un nombre libre de clauses supplémentaires, le cercle peut représenter toute instance de 3-SAT, même quand son ordre est fourni.",
      "critereArret": "",
      "parents": [
        24
      ],
      "liens": {
        "24": {
          "type": "suite",
          "libelle": "Le cercle à dix lampes et sa clause transversale deviennent le premier test d’un nouveau solveur."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0029.md",
      "axe": "lampes",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Preuve mathématique et contrôle expérimental audités sur la famille annoncée. La difficulté générale de la jointure reste équivalente à 3-SAT. Réserves CLI et vérificateur autonome documentées.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-c",
        "exploration-a",
        "exploration-b",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 30,
      "titre": "Directions du tore",
      "titreOfficiel": "P = NP · découvrir les tores croissants sous deux systèmes binaires gardés",
      "question": "Le détecteur retrouve-t-il le même bloc quand le tore et les contraintes qui le cachent grandissent ensemble ?",
      "resultat": "Il le retrouve sur la famille construite. Lorsque les pas sont libres, les directions conservées doivent engendrer les deux dimensions du tore pour réunir tous les auxiliaires.",
      "limite": "Des pas parallèles laissent le détecteur initial avec des lignes séparées. Une variante conserve toutes les couches et répare ce cas dans la famille étudiée.",
      "critereArret": "",
      "parents": [
        28,
        19,
        21,
        12
      ],
      "liens": {
        "28": {
          "type": "suite",
          "libelle": "Le même détecteur est éprouvé quand le tore et les deux systèmes gardés grandissent ensemble."
        },
        "19": {
          "type": "methode",
          "libelle": "Le générateur construit les tores à plusieurs directions."
        },
        "21": {
          "type": "methode",
          "libelle": "Le masque transforme les clauses binaires en ternaires avant l’ajout des gardes."
        },
        "12": {
          "type": "methode",
          "libelle": "La chaîne de portes OU et ET fournit les entrées des couches du tore."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Preuve uniforme pour le générateur et critère exact des directions dans la famille écrite. Le témoin parallèle sépare découverte et vérification. La variante retrouve H pour toute attribution et les fractions de retrait sont bornées optimalement.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "cible-lean",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "source-lean",
        "journal-lean",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 31,
      "titre": "Entrées qui forcent tout",
      "titreOfficiel": "P ≠ NP · Gap-MCSP · masse des sources exceptionnelles du passage adjacent au rayon prescrit",
      "question": "Quelques fonctions exceptionnelles peuvent-elles, à elles seules, peser trop lourd dans le comptage des passages de M à M + 1 portes ?",
      "resultat": "Une fonction peut dépasser le plafond individuel proposé. Pourtant la contribution cumulée des fonctions ayant au moins p entrées capables de forcer la sortie est bornée, après normalisation, par 8/p!.",
      "limite": "Cette estimation laisse ouverte la contribution des fonctions ayant moins de p entrées de ce type.",
      "critereArret": "",
      "parents": [
        27
      ],
      "liens": {
        "27": {
          "type": "suite",
          "libelle": "Les fonctions aux entrées qui forcent la sortie éprouvent la borne proposée pour chaque fonction."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0031.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Lemme de population démontré et audité, témoins individuels certifiés à toute longueur assez grande. Réorienter les recherches futures sur les sources exceptionnelles restantes ou leur contribution pondérée directe. C-238 ouverte.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 32,
      "titre": "Le trio décisif",
      "titreOfficiel": "3-SAT sur un cercle signé : certifier les recouvrements par un comptage auxiliaire",
      "question": "Sur un cercle de lampes, suffit-il de savoir combien de réglages chaque paire de règles élimine en commun ?",
      "resultat": "Sur six lampes, les mêmes comptes pour chaque règle et chaque paire sont compatibles avec zéro solution ou avec une solution. Un seul comptage portant sur trois règles distingue ces deux cas.",
      "limite": "Le cercle est donné dans l’ordre. Des groupes de quatre règles qui se recouvrent peuvent échapper à la méthode par trios.",
      "critereArret": "",
      "parents": [
        29,
        1
      ],
      "liens": {
        "29": {
          "type": "suite",
          "libelle": "Sur le même cercle signé, l’ordre est désormais fourni pour étudier les recouvrements des clauses."
        },
        "1": {
          "type": "methode",
          "libelle": "L’inclusion-exclusion corrige les doubles comptes, ici jusqu’aux intersections de trois règles."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0032.md",
      "axe": "lampes",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Résultat audité sur le cercle fourni. Les paires seules échouent ; la sélection des triangles donne un comptage exact en absence de clique à quatre. Réexaminer les cas denses en mesurant les intersections multiples pertinentes.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-c",
        "exploration-b",
        "exploration-a",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 33,
      "titre": "Retirer avant de décider",
      "titreOfficiel": "P = NP · décision de parité au bord, comptage signé et retrait structurel",
      "question": "Le travail pour repérer et retirer des clauses inutiles est-il compensé lorsqu’on teste beaucoup de réglages sur un même fichier ?",
      "resultat": "Sur le cycle de parité à douze ports, les 4 096 réponses sont les mêmes. Le retrait structurel ramène le nombre total de visites d’arcs du solveur de 12 230 656 à 393 216.",
      "limite": "Le repérage demande une préparation. Le gain dépend du nombre de questions posées et du solveur choisi.",
      "critereArret": "",
      "parents": [
        30,
        21,
        19
      ],
      "liens": {
        "30": {
          "type": "suite",
          "libelle": "Le dernier tore sert à comparer deux façons de repérer les clauses à retirer."
        },
        "21": {
          "type": "methode",
          "libelle": "Le vérificateur relit les occurrences d’origine avant d’autoriser chaque retrait."
        },
        "19": {
          "type": "methode",
          "libelle": "Le solveur de clauses binaires sert à comparer le travail avant et après retrait."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0033.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Le volet en taille des tores est clos. Sur les cycles XOR avec un nombre impair de paires privées, le retrait structurel réduit le travail de décision du même solveur pour les mots OUI et NON. Le coût total diminue pour un nombre suffisant de requêtes.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "cible-lean",
        "exploration-a",
        "exploration-c",
        "exploration-b",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "source-lean",
        "journal-lean",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 34,
      "titre": "Neuf degrés de basculement",
      "titreOfficiel": "P ≠ NP · Gap-MCSP · solde signé du complément par degré de basculement",
      "question": "Comment compter les passages vers une porte supplémentaire une fois écartées les fonctions qui ont de nombreuses entrées capables de forcer leur sortie ?",
      "resultat": "Pour trois entrées choisies, on classe les fonctions selon le nombre de réglages qui provoquent le passage, de zéro à huit. Cette répartition donne une formule exacte pour le solde et une borne pour certains contrôles masqués.",
      "limite": "Les groupes qui échouent au critère de compensation restent à mesurer pour borner le solde total.",
      "critereArret": "",
      "parents": [
        31
      ],
      "liens": {
        "31": {
          "type": "suite",
          "libelle": "Après retrait des fonctions qui ont de nombreux contrôles directs, les autres sont classées par nombre de basculements."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0034.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Lemme local établi pour les neuf degrés, le volume des contrôles masqués et la borne avec reste signé explicite. C-238 requiert encore un encadrement du reste Z à des longueurs arbitrairement grandes de chaque couple fixé.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "experience",
        "demonstration",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 35,
      "titre": "Deux lampes communes",
      "titreOfficiel": "Cercle signé avec des cliques de quatre : choisir les groupes à interroger et compter exactement",
      "question": "Quand quatre règles ou davantage peuvent échouer ensemble, peut-on choisir quels groupes compter sans essayer chaque quadruplet ?",
      "resultat": "Vingt clauses qui partagent deux lampes et leurs signes se traitent en trois comptages. Une autre règle de comptage traite les 56 trios formés sur huit lampes.",
      "limite": "Pour huit clauses sur des lampes disjointes, le calcul de repli conserve encore 256 combinaisons.",
      "critereArret": "",
      "parents": [
        32
      ],
      "liens": {
        "32": {
          "type": "suite",
          "libelle": "Le calcul par trios est repris lorsque quatre règles peuvent échouer ensemble."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0035.md",
      "axe": "lampes",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Regroupement et quota exacts audités avec économies mesurées ; la procédure de repli garde un développement exponentiel sur les triplets disjoints.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 36,
      "titre": "Deux attaches au cycle",
      "titreOfficiel": "P = NP · tomographie du support d’un cycle à deux égalités et coût des huit réglages",
      "question": "Peut-on découvrir comment la garde agit sur les deux attaches de l’anneau sans essayer séparément chacun des huit réglages ?",
      "resultat": "Les deux méthodes trouvent que les attaches doivent être égales lorsque la garde est fausse et sont libres lorsqu’elle est vraie. Elles donnent les mêmes 4 096 réponses sur le fichier à douze ports.",
      "limite": "La lecture par tranches économise des opérations pendant la préparation. Les décisions suivantes ont le même coût dans les deux méthodes.",
      "critereArret": "",
      "parents": [
        33,
        13
      ],
      "liens": {
        "33": {
          "type": "suite",
          "libelle": "Deux attaches sont ajoutées à l’anneau de parité pour mesurer ce qu’elles imposent aux ports."
        },
        "13": {
          "type": "methode",
          "libelle": "La tomographie examine les réglages visibles après fixation de la garde."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0036.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Le certificat binaire reproduit les 867 retraits sans bord. La tomographie des deux tranches découvre la relation à trois ports. Le gain sur les huit réglages porte sur la préparation et les deux procédures complètes ont le même ordre.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "source-lean",
        "journal-lean",
        "audit"
      ]
    },
    {
      "id": 37,
      "titre": "Blocs de lampes disjoints",
      "titreOfficiel": "Blocs disjoints sur le cercle : remplacer les 2^t termes et éprouver le recâblage",
      "question": "Quand chaque règle supplémentaire porte sur trois lampes que les autres règles n’utilisent pas, comment trouver un réglage et compter les solutions ?",
      "resultat": "Un couplage attribue un bloc de lampes distinct à chaque règle et construit un réglage en temps polynomial, quel que soit le câblage disjoint. Les calculs de comptage couvrent trois dispositions reconnues sur 48 lampes.",
      "limite": "Un comptage rapide et exact pour tout câblage disjoint reste ouvert. Deux réglages des ports peuvent avoir des nombres différents de prolongements.",
      "critereArret": "",
      "parents": [
        35
      ],
      "liens": {
        "35": {
          "type": "suite",
          "libelle": "Les clauses disjointes qui exigeaient 256 combinaisons servent à chercher un calcul plus court."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md",
      "axe": "lampes",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Obstacle des 256 clés levé pour le témoin et deux recâblages reconnus. Toute famille disjointe admet une solution construite par Hall. Le comptage pour tout recâblage reste ouvert dans ce cycle.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 38,
      "titre": "Copies hors du bloc",
      "titreOfficiel": "P = NP · découverte par composantes privées avec copies extérieures et projection exacte par résolution",
      "question": "Comment retrouver l’anneau du cycle précédent lorsqu’une variable extérieure est copiée, puis calculer ce que le bloc autorise à ses attaches ?",
      "resultat": "Les agents retrouvent l’anneau et réutilisent la méthode de résolution du cycle 4. Ils remplacent ses 871 clauses par deux règles. Les 4 096 réglages testés gardent tous la même réponse.",
      "limite": "Si une nouvelle égalité rattache l’intérieur de l’anneau à une variable du contexte, les deux groupes fusionnent. Le détecteur ne reconnaît plus l’anneau.",
      "critereArret": "",
      "parents": [
        36,
        4
      ],
      "liens": {
        "36": {
          "type": "suite",
          "libelle": "L’anneau et ses deux attaches sont repris après l’ajout de copies extérieures."
        },
        "4": {
          "type": "methode",
          "libelle": "La résolution élimine les variables internes des clauses binaires pour ne garder que la relation aux attaches."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0038.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Bloc unique pour toute extension binaire extérieure du cycle. Les deux projections concordent sur le bloc intact. La résolution de la fiche 28 couvre aussi le maillon retiré. Les coûts de découverte et de projection et les limites de désignation sont établis.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "source-lean",
        "journal-lean",
        "critique",
        "audit"
      ]
    },
    {
      "id": 39,
      "titre": "Quand les signes se compensent",
      "titreOfficiel": "P ≠ NP · Gap-MCSP · masse et compensation des classes résiduelles du passage adjacent",
      "question": "Quand une modification fait passer une fonction de 49 à 50 portes, quelle part des contributions positives et négatives s’annule ?",
      "resultat": "À 49 entrées, 12 types de groupes contribuent négativement et 60 positivement dans l’ensemble étudié. Leur solde est positif et le cycle borne le poids de cet ensemble parmi les fonctions du budget fixé.",
      "limite": "Le solde des groupes restants demeure inconnu.",
      "critereArret": "",
      "parents": [
        34
      ],
      "liens": {
        "34": {
          "type": "suite",
          "libelle": "Les groupes restés sans borne sont examinés pour mesurer leur poids et la compensation de leurs signes."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0039.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Preuves locales et recensement des signes validés. Il reste à chiffrer le poids ou le solde des classes fortes au-delà des populations certifiées à des longueurs arbitrairement grandes pour chaque couple fixé.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 40,
      "titre": "Les fils partagés",
      "titreOfficiel": "P = NP · découvrir les états partagés et préserver les décisions conditionnelles",
      "question": "Lorsqu’un fil relie un bloc de clauses à son voisin, quelles valeurs faut-il garder pour pouvoir remplacer le bloc ?",
      "resultat": "Conserver les fils communs préserve la réponse pour chaque réglage de ces fils et des ports. Sur l’anneau à douze ports, chacune des deux liaisons laisse passer 1 536 réglages à elle seule. Ensemble, elles n’en laissent passer que 1 024.",
      "limite": "Le test qui détermine exactement les fils indispensables porte sur les blocs à clauses binaires, éventuellement après fixation d’une garde.",
      "critereArret": "",
      "parents": [
        38,
        36,
        4
      ],
      "liens": {
        "38": {
          "type": "suite",
          "libelle": "Les liaisons qui faisaient échouer la détection deviennent des états partagés à conserver."
        },
        "36": {
          "type": "methode",
          "libelle": "L’anneau à deux attaches sert à vérifier les réponses avec et sans liaison supplémentaire."
        },
        "4": {
          "type": "methode",
          "libelle": "La projection par résolution résume les clauses binaires en gardant les variables partagées."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Frontière découverte depuis le DIMACS et substitution à états fixés. Les liaisons isolées sont neutres publiquement et différentes conditionnellement. Deux représentations symboliques exactes sur les familles démontrées.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "source-lean",
        "journal-lean",
        "critique",
        "audit"
      ]
    },
    {
      "id": 41,
      "titre": "Trois variables dans un circuit",
      "titreOfficiel": "P ≠ NP · Gap-MCSP · surcoût des octets et composantes XOR des pivots",
      "question": "Combien de portes faut-il ajouter pour modifier une table sur trois variables, et comment leur répartition entre les composantes de parité influe-t-elle sur le comptage ?",
      "resultat": "Dans chacun des 96 cas laissés ouverts, la modification impose deux portes de plus que le coût minimal de la fonction de départ. Le cycle borne aussi la proportion de fonctions où au moins une des trois variables appartient à une petite composante de parité.",
      "limite": "La contribution des fonctions restantes au solde entre les deux sens de changement reste à borner.",
      "critereArret": "",
      "parents": [
        39
      ],
      "liens": {
        "39": {
          "type": "suite",
          "libelle": "Le cycle détermine le coût des 96 modifications que le comptage précédent laissait ouvertes."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0041.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Surcoût et 96 incidences audités, petits blocs traités quel que soit le fond. Poursuivre le contrôle des masses pondérées sur les grands blocs communs et les répartitions au rayon prescrit.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 42,
      "titre": "Le permanent dans la glace",
      "titreOfficiel": "Glace Ih pondérée et projection du permanent général par trois binômes",
      "question": "Peut-on choisir des poids pour les états de chaque site de glace afin que la somme sur toutes les orientations redonne le permanent d’une matrice quelconque ?",
      "resultat": "Trois états autorisés au plus par site suffisent pour représenter le permanent. Chaque permutation correspond à une orientation complète du tore. Avec au plus deux états par site, cette représentation est impossible dès que la matrice a trois lignes.",
      "limite": "Les poids peuvent varier d’un site à l’autre. Un complément audité situe le minimum de sites à trois états entre m(m−2) et 2m(m−2) pour une matrice d’ordre m ≥ 3, même avec des poids signés. Le minimum exact reste ouvert.",
      "critereArret": "",
      "parents": [
        26
      ],
      "liens": {
        "26": {
          "type": "suite",
          "libelle": "Après le comptage des orientations par un permanent d’incidence, le cycle demande si la glace pondérée peut représenter tout permanent."
        }
      },
      "filiationDocumentee": true,
      "source": "fiches/2026-11-28-glace-borne-quadratique-sites-ternaires.md",
      "axe": "glace",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Question tranchée sur le tore Ih pondéré. Trois états suffisent et sont optimaux dès m=3. La densité minimale de sites ternaires reste à déterminer dans le cas monotone.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 43,
      "titre": "Quels signes se compensent au passage de 49 à 50 portes ?",
      "titreOfficiel": "P ≠ NP · Gap-MCSP · solde entier et capacité des classes faibles à 49 entrées",
      "question": "À 49 entrées, de combien peut-on resserrer les bornes sur le solde des modifications qui font passer un circuit de 49 à 50 portes ?",
      "resultat": "Le calcul des contributions signées de nouvelles classes resserre les deux bornes sur le passage entier. Dans huit types de classes, des termes opposés s’annulent exactement alors que leur borne en valeur absolue était positive.",
      "limite": "Le simple tri en classes faibles et fortes laisse l’intervalle total inchangé. La contribution des autres grands blocs et celle des trois variables réparties entre plusieurs blocs restent à borner.",
      "critereArret": "Si une classe locale ne change aucune extrémité sur le passage entier, remettre le filtre seul en arbitrage.",
      "parents": [
        41,
        34
      ],
      "liens": {
        "41": {
          "type": "suite",
          "libelle": "Le cycle reprend l’intervalle obtenu à 49 entrées et calcule le solde de classes dont seule une borne était connue."
        },
        "34": {
          "type": "methode",
          "libelle": "Le nombre de basculements de chaque fonction et le signe de sa contribution servent à comparer les deux bornes sur la même population."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0043.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Conserver l’annulation à grand bloc et le calcul signé. Remettre le tri seul en arbitrage faute de gain sur le passage entier. Niveau 3 pour la démonstration lue avec sa rectification de connexité.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 44,
      "titre": "Une condition pour fermer le cercle",
      "titreOfficiel": "P = NP · assembler les relations des blocs et décider les mots publics",
      "question": "Comment décider si les blocs acceptent les mêmes états partagés pour un mot public donné ?",
      "resultat": "Lorsque leurs relations se donnent par des clauses de largeur au plus deux, les blocs se décident ensemble par 2-SAT. Sur le cercle à 156 états partagés, les deux compilations retrouvent une parité sur douze ports, avec 2 048 mots admis sur 4 096.",
      "limite": "Sur cette famille de cercles XOR, la compilation directe atteint la même borne de coût que la projection des blocs, préparation comprise. La comparaison s’arrête sur cette famille. Une relation ternaire peut perdre un NON si on la projette sur ses paires.",
      "critereArret": "",
      "parents": [
        40,
        33
      ],
      "liens": {
        "40": {
          "type": "suite",
          "libelle": "Le cycle assemble les projections exactes en conservant les états communs découverts au cycle 40."
        },
        "33": {
          "type": "methode",
          "libelle": "Le solveur 2-SAT sur le fichier restreint est la référence par mot."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0044.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Recollement exact des relations en 2-CNF, compilation de parité amortie sur la famille. La compilation directe des quartets atteint la même borne. Clore la piste du cercle XOR comme source de gain propre aux interfaces.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "source-lean",
        "journal-lean",
        "audit"
      ]
    },
    {
      "id": 45,
      "titre": "Une clause de largeur quatre par règle cachée",
      "titreOfficiel": "Quigley v1 : minimum de clauses de largeur quatre sur une famille connexe",
      "question": "Dans une réfutation par résolution de largeur au plus quatre, combien de clauses distinctes de quatre littéraux faut-il pour établir la contradiction du cercle de Quigley à k liaisons ?",
      "resultat": "Pour tout k ≥ 3, le minimum est exactement 2k. Une règle de sélection le réalise sur les clauses anonymes. La reconstruction systématique en emploie 34k.",
      "limite": "La preuve suppose les blocs privés de cette famille et la résolution binaire sans affaiblissement. Le minimum reste à déterminer lorsque les variables libres des blocs se recouvrent.",
      "critereArret": "",
      "parents": [],
      "liens": {},
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0045.md",
      "axe": "sat",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Minimum un sur le cube et exactement 2k sur la famille connexe pour tout k ≥ 3. Certificats vérifiés et reconnaissance sur clauses anonymes.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-b",
        "exploration-c",
        "exploration-a",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 46,
      "titre": "Huit lectures sont nécessaires en période quatre",
      "titreOfficiel": "Glace Ih de période 4 · minimum de lectures après propagation et quatre coupes",
      "question": "Sur le réseau de glace de période quatre, combien de liaisons faut-il orienter pour rendre tout prolongement impossible tout en passant la propagation et les contrôles de coupe ?",
      "resultat": "Le minimum est huit. Toute prescription d’au plus sept lectures qui passe la propagation jusqu’à stabilisation se prolonge sur le réseau entier. Le témoin à huit passe aussi les douze tranches et la coupe de parité, mais impose huit sorties sur un bord qui n’en autorise que sept.",
      "limite": "Le témoin se transporte à toute période paire à partir de quatre. La preuve du minimum porte sur la seule période quatre.",
      "critereArret": "Arrêter lorsque la première taille est prouvée, ou décrire exactement une classe non couverte si la réduction échoue.",
      "parents": [
        26
      ],
      "liens": {
        "26": {
          "type": "suite",
          "libelle": "Le témoin transportable à huit lectures donnait un plafond. Le cycle établit que sept lectures ne suffisent jamais en période quatre."
        }
      },
      "filiationDocumentee": true,
      "source": "fiches/2026-11-28-glace-minimum-huit-periode-quatre.md",
      "axe": "glace",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Question du cycle résolue. Minimum huit en période quatre, preuve en langage mathématique et contre-examen interne. La minimalité en période supérieure constitue une question distincte.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 47,
      "titre": "Réduire un arbre de clauses à sa frontière",
      "titreOfficiel": "P = NP · éliminer les variables intérieures de bouquets d’arbres de clauses",
      "question": "La projection des variables intérieures fournit-elle un gain que le traitement direct du même fichier ne sait pas retrouver ?",
      "resultat": "Sur toute la famille, compter les incidences privées retrouve la même relation que la résolution des feuilles, au même ordre de coût, préparation et décisions comprises. Avec 558 variables intérieures, les deux voies produisent neuf clauses et acceptent les mêmes 144 mots sur 1 024.",
      "limite": "La piste des bouquets d’arbres est arrêtée. Chaque variable intérieure y apparaît deux fois avec des signes opposés et chaque arbre porte au plus deux ports distincts. La borne linéaire de la projection dépend de cette dernière restriction.",
      "critereArret": "Arrêter la piste des arbres si la compilation directe retrouve la même relation publique à coût égal, préparation comprise.",
      "parents": [
        44,
        4
      ],
      "liens": {
        "44": {
          "type": "suite",
          "libelle": "Après la clôture des cercles XOR, les deux méthodes obtiennent les mêmes droits de préparation dès l’ouverture."
        },
        "4": {
          "type": "methode",
          "libelle": "L’élimination d’un pivot par résolution conserve la projection existentielle."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0047.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "abandonner",
      "motifDecision": "Arrêt de la piste comparative T(r,h) comme convenu. La projection et la compilation directe produisent la même relation au même ordre de coût, à toute taille, découverte et lots compris.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "source-lean",
        "journal-lean",
        "critique",
        "audit"
      ]
    },
    {
      "id": 48,
      "titre": "Le coût des écarts entre les deux parités",
      "titreOfficiel": "P ≠ NP · Gap-MCSP · écarts de degrés sur le reste du passage adjacent",
      "question": "Pour un triple de variables fixé, peut-on borner collectivement les écarts qui subsistent lorsqu’on apparie les nombres de basculements des deux parités ?",
      "resultat": "Dans un même bloc à dérivée triple constante, si deux monômes de degré au moins quatre omettent chacun une variable différente du bloc, le secteur entier pèse au plus 1/392 des fonctions du budget à 49 entrées et 1/442 à 52. Ces fractions bornent aussi sa contribution en valeur absolue.",
      "limite": "Le solde signé des autres blocs et sa compensation avec la contribution des pivots répartis restent ouverts. La borne visée par C-238 sur l’ensemble des classes reste à démontrer.",
      "critereArret": "Réarbitrer si les écarts pondérés réécrivent la capacité antérieure sans borne nouvelle sur leur distribution.",
      "parents": [
        43
      ],
      "liens": {
        "43": {
          "type": "suite",
          "libelle": "Le cycle reprend les classes restant dans l’intervalle du cycle 43 et compare leurs degrés de basculement à chacun des huit seuils."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0048.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Conserver la borne collective et réserver le prochain test au solde P_D+Z_U. C-238 reste ouverte.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 49,
      "titre": "Suite de CYC-0045 · partager les coordonnées et les pivots de scission de plusieurs blocs",
      "titreOfficiel": "Suite de CYC-0045 · partager les coordonnées et les pivots de scission de plusieurs blocs",
      "question": "Chercher le minimum de clauses distinctes de largeur quatre dans les ancêtres du vide, sur toute réfutation DAG de résolution binaire exacte sans affaiblissement ni tautologies, largeur globale ≤4.",
      "resultat": "Le gain de 2k à g est démontré sous partage d’un cœur. Un pivot neutre partagé maintient le minimum 2k. Arrêt au critère fixé.",
      "limite": "Les chevauchements arbitraires des supports de quatre noms ou plus ne sont pas classés.",
      "critereArret": "Arrêter dès que sont établies les hypothèses donnant la mutualisation, son coût et la limite des chevauchements non traités.",
      "parents": [
        45
      ],
      "liens": {
        "45": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0045 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0049.md",
      "axe": "socle",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "abandonner",
      "motifDecision": "Arrêt de l’exploration au jalon demandé, en conservant les deux théorèmes audités. Minima exacts g et 2k, clauses indispensables et coûts établis. Les chevauchements arbitraires restent ouverts.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "experience",
        "demonstration",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 50,
      "titre": "P ≠ NP · intervalle du solde signé collectif après CYC-0048",
      "titreOfficiel": "P ≠ NP · intervalle du solde signé collectif après CYC-0048",
      "question": "Étudier les fonctions booléennes distinctes en DAG B₂ non uniformes de portes binaires arbitraires à partage et profondeur libres, constantes gratuites, sortie sur fil.",
      "resultat": "Intervalle évalué sur toutes les fortes après réintégration et déficit sur toute la couche exacte à grande longueur.",
      "limite": "Le solde entier est encadré au repère 49 ; la compensation du poids positif avec les signes négatifs aux mêmes cibles reste inconnue au seuil de C-238.",
      "critereArret": "Clore les panels isolés si le complément conserve le même budget.",
      "parents": [
        48
      ],
      "liens": {
        "48": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0048 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0050.md",
      "axe": "socle",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Clore le calcul par panels isolés et poursuivre le contrôle des flux signés vers les cibles de coût exact M+1. C-238 demeure ouverte.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 51,
      "titre": "Lean local · minima des deux familles de cercles de CYC-0049",
      "titreOfficiel": "Lean local · minima des deux familles de cercles de CYC-0049",
      "question": "CYC-0051 local ; seuls les deux cercles de la démonstration de CYC-0049.",
      "resultat": "Le noyau vérifie les deux minima exacts et le type correspond à la cible autonome antérieure à la démonstration.",
      "limite": "Aucune obligation Lean ouverte sur les deux minima de ces familles.",
      "critereArret": "Clore avec les deux minima Lean ou identifier précisément la frontière des termes réellement compilés.",
      "parents": [
        49
      ],
      "liens": {
        "49": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0049 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0051.md",
      "axe": "lampes",
      "direction": "transversal",
      "niveau": 4,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Mandat local atteint. Les deux minima universels et leurs deux directions sont certifiés par Circle51.deuxMinima ; audit de correspondance favorable. Les deux propriétés annexes restent au niveau de CYC-0049.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "cible-lean",
        "confrontation",
        "demonstration",
        "experience",
        "source-lean",
        "journal-lean",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 52,
      "titre": "P ≠ NP · annulation des arêtes sur toutes les cibles du reste signé",
      "titreOfficiel": "P ≠ NP · annulation des arêtes sur toutes les cibles du reste signé",
      "question": "CYC-0052 · Combien de poids opposé arrive à la même cible ?",
      "resultat": "Le recouvrement intérieur à la même cible, jusque-là sans minorant positif, est borné strictement sur la population entière à 49 et à tout n assez grand du vrai calendrier.",
      "limite": "Le chevauchement filtré est positif. Son ampleur et le solde du flux restant à l’échelle de C-238 restent inconnus.",
      "critereArret": "Réorienter si aucun minorant ou aucune estimation des cibles restantes ne permet de conclure sur le coût global.",
      "parents": [
        50
      ],
      "liens": {
        "50": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0050 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0052.md",
      "axe": "socle",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Résultats de recouvrement et d’encadrement démontrés en langage mathématique et rejoués. Clore l’énumération locale ; poursuivre uniquement sur une estimation de masse du flux résiduel entier, sous le même dénominateur. C-238 reste ouverte.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 53,
      "titre": "Glace Ih · longueur minimale des retournements entre les deux orientations de la fiche 131",
      "titreOfficiel": "Glace Ih · longueur minimale des retournements entre les deux orientations de la fiche 131",
      "question": "Déterminer le coût minimum de P à Q avec tout détour autorisé.",
      "resultat": "Seuil 2n démontré pour les deux orientations, n² mouvements optimaux à ce plafond. Le témoin de colonne quitte les 65 536 mots en période quatre.",
      "limite": "Un seuil est obtenu pour cette paire du réseau Ih. Le moindre plafond reliant toute la fibre reste entre 2n et 2n³. La ligne Accélérer 3-SAT du carnet porte sur une autre obligation.",
      "critereArret": "Seuil exact de la paire pour toute période paire ou premier contre-exemple reproductible.",
      "parents": [
        16
      ],
      "liens": {
        "16": {
          "type": "methode",
          "libelle": "Retournement des cycles dirigés de liaisons cachées."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0053-audit.md",
      "axe": "glace",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Résultat local clos au seuil exact pour toute période paire n ≥ 2. Arrêt au jalon demandé, après vérification indépendante et audit de la preuve française.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-b",
        "exploration-c",
        "exploration-a",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 54,
      "titre": "Extension locale de CYC-0049 · deux minima quaternaires sur toute base 2-CNF minimale par suppression",
      "titreOfficiel": "Extension locale de CYC-0049 · deux minima quaternaires sur toute base 2-CNF minimale par suppression",
      "question": "Établir les deux minima g et m et la minimalité des encodages, contrôler sur un exemple hors cercle l’ensemble des retraits, préciser la portée exacte des résultats Lean 0051.",
      "resultat": "Les deux minima et la minimalité par retrait passent du cercle à toute 2-CNF minimale, y compris les unités et le vide encodé. Jalon atteint.",
      "limite": "La découverte en DIMACS anonyme et la longueur minimale demandent des garanties distinctes, hors du mandat clos.",
      "critereArret": "Clore dès que les deux minima généraux et les retraits sur un exemple hors cercle sont vérifiés.",
      "parents": [
        49,
        51
      ],
      "liens": {
        "49": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0049 à l’ouverture."
        },
        "51": {
          "type": "methode",
          "libelle": "Lemmes de restriction, coût, obstruction et construction locale Lean."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0054.md",
      "axe": "socle",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Théorème accepté sous ses hypothèses après audit indépendant. Cycle clos au jalon demandé, sans nouvelle exploration. Le niveau 4 de CYC-0051 porte sur les cercles.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "experience",
        "demonstration",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 55,
      "titre": "P ≠ NP · masse des cibles à signe unique et déséquilibre pondéré du flux entier",
      "titreOfficiel": "P ≠ NP · masse des cibles à signe unique et déséquilibre pondéré du flux entier",
      "question": "CYC-0055 · Le second moment contrôle-t-il le reste entier ?",
      "resultat": "L’unilatéralité est mesurée intégralement à quatre ; l’une des signatures est exclue sur toute la couche cible 50, et l’ensemble d’une construction négative avec ses arêtes non énumérées est plafonné.",
      "limite": "À 49 chaque cible de taille 50 offre au moins 47 directions de signe entrant négatif avant admission. Le poids du flux effectivement retenu sur de telles directions, la masse unilatérale globale et le seuil de J restent à déterminer.",
      "critereArret": "Clore le calcul de J si la masse du complément demeure ouverte et la borne insuffisante.",
      "parents": [
        52
      ],
      "liens": {
        "52": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0052 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0055.md",
      "axe": "socle",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "abandonner",
      "motifDecision": "Clôture de l’estimation de J par accumulation de familles locales. Les résultats démontrés et certifiés restent valides. L’estimation signée entre cibles et le passage entier de C-238 demeurent ouverts.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 56,
      "titre": "Glace Ih · connexité de toute la fibre de période quatre au plafond huit",
      "titreOfficiel": "Glace Ih · connexité de toute la fibre de période quatre au plafond huit",
      "question": "Décider si toute orientation compatible rejoint une même référence.",
      "resultat": "Toute la famille à colonnes constantes et tous les états de poids 1 et 15 rejoignent P. Le témoin supplémentaire porte le minimum de taille de sa composante à 293 189 511 188 490. Aucun verdict de connexité globale.",
      "limite": "Les états aux positions mixtes de poids 2 à 14 doivent encore rejoindre P ou fournir un certificat de séparation. La décision de 3-SAT de la ligne Accélérer 3-SAT reste distincte.",
      "critereArret": "Premier certificat de séparation ou preuve de connexité de toute la fibre de période 4. Si le budget est atteint, isoler les obligations restantes.",
      "parents": [
        53
      ],
      "liens": {
        "53": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0053 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0056-audit.md",
      "axe": "glace",
      "direction": "transversal",
      "niveau": 2,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Question globale ouverte au terme du cycle. Les sous-familles couvertes et la borne stricte sont démontrées et auditées. Le réglage arbitraire d’une interface à frontières fixes ne passe pas aux poids intermédiaires.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 57,
      "titre": "P = NP · décision générale à partir de l’interpolation de comptage de largeur trois",
      "titreOfficiel": "P = NP · décision générale à partir de l’interpolation de comptage de largeur trois",
      "question": "CYC-0057 · Quelle précision faut-il pour décider avec le compteur de zéros communs ?",
      "resultat": "Gain de précision et arrêts décisionnels démontrés. L’obstruction à la précision sous-linéaire exclusive est démontrée sur une famille de présentations strictes.",
      "limite": "Accélérer 3-SAT : la précision adaptative conserve le même ordre dans la borne pour toute densité.",
      "critereArret": "Gain général démontré, collision du résumé, ou lemme unique dont le gain global est justifié.",
      "parents": [],
      "liens": {},
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0057.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Cycle clos. Une précision décroissante à partir du dernier minimum exact conserve la décision générale. Un plafond sous-linéaire de résidus seuls échoue sur deux 3-CNF strictes. Aucun gain d’ordre établi dans l’exposant complet.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-b",
        "exploration-a",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "source-lean",
        "journal-lean",
        "critique",
        "audit"
      ]
    },
    {
      "id": 58,
      "titre": "P = NP · sélectionner un contrôle contractant sans noter toutes les listes",
      "titreOfficiel": "P = NP · sélectionner un contrôle contractant sans noter toutes les listes",
      "question": "Chercher une sélection déterministe de coût inférieur, à facteur 3/4 ou toute constante strictement inférieure à un.",
      "resultat": "La sélection de tout tour est polynomiale en appels et la garantie suit les préfixes effectivement produits.",
      "limite": "Accélérer 3-SAT : le nombre de requêtes est réduit sur toutes les feuilles, les coûts de l’interpolation et du découpage demeurent.",
      "critereArret": "Contraction constructive sur chaque propre préfixe et économie quantifiée, ou obstruction ciblée.",
      "parents": [
        57
      ],
      "liens": {
        "57": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0057 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0058.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Jalon acquis et cycle clos. Sélection déterministe à nombre polynomial de requêtes par tour, contraction 11/16 ou 1/2, sans amélioration établie de l’ordre de l’exposant global.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "source-lean",
        "journal-lean",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 59,
      "titre": "Glace Ih · progression du désaccord entre interfaces de période quatre",
      "titreOfficiel": "Glace Ih · progression du désaccord entre interfaces de période quatre",
      "question": "Chercher à relier tout état complet réalisable de D positif à un état de D strictement moindre.",
      "resultat": "Le témoin de poids huit impose simultanément les bornes inférieures quatre pas et pic six. Le second témoin distingue longueur minimale et hauteur minimale.",
      "limite": "La descente avec détours libres depuis tout état à interfaces distinctes reste ouverte. Les témoins descendent.",
      "critereArret": "Règle prouvée sur tous les états restant à traiter, séparation certifiée ou contre-exemple sur une orientation complète qui délimite exactement la règle de progression éprouvée.",
      "parents": [
        56
      ],
      "liens": {
        "56": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0056 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0059-audit.md",
      "axe": "glace",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Arrêt au contre-exemple prévu. Niveau 3 pour les bornes locales de hauteur et de distance et leur réalisation sur le témoin. La question universelle avec détours arbitraires demeure ouverte. Aucun cycle supplémentaire lancé.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "experience",
        "demonstration",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 60,
      "titre": "Cercle caché et comptage exact du DIMACS sous une paire signée commune · suite de CYC-0029 et CYC-0035",
      "titreOfficiel": "Cercle caché et comptage exact du DIMACS sous une paire signée commune · suite de CYC-0029 et CYC-0035",
      "question": "CYC-0060.",
      "resultat": "Décomposition stricte reconnue intégralement en temps polynomial sans branchement, reste compté en trois transferts. Témoin anonyme et retrait littéral vérifiés.",
      "limite": "Le comptage sur les cercles à transversales arbitraires ne reçoit pas cette garantie.",
      "critereArret": "Garantie depuis le DIMACS entier ou contre-exemple, avec variante dissidente éprouvée.",
      "parents": [
        29,
        35
      ],
      "liens": {
        "29": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0029 à l’ouverture."
        },
        "35": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0035 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0060.md",
      "axe": "lampes",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Théorème mathématique audité et vérifié sur les DIMACS. Clôture au jalon de la famille annoncée ; aucune suite ouverte.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-c",
        "exploration-b",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 61,
      "titre": "P ≠ NP · transfert de C-090 entre longueurs et localité du séparateur de Gap-MCSP",
      "titreOfficiel": "P ≠ NP · transfert de C-090 entre longueurs et localité du séparateur de Gap-MCSP",
      "question": "CYC-0061 · Jusqu’où porte C-090 ?",
      "resultat": "La restriction atteint conditionnellement le seuil de magnification pour tous les petits paramètres cibles avec le même exposant.",
      "limite": "Au tableau des circuits généraux, le manque de transfert de taille est levé. L’indiscernabilité de la loi masquée pour les DAG ordinaires reste entièrement ouverte.",
      "critereArret": "Transfert vérifié ou première obligation précise de budget ou de localité.",
      "parents": [
        11
      ],
      "liens": {
        "11": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0011 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0061.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Jalon du transfert atteint et audité. La prémisse Rₙ pour les lecteurs ordinaires demeure ouverte. C-238 reste suspendue.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-b",
        "exploration-c",
        "exploration-a",
        "confrontation",
        "experience",
        "demonstration",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 62,
      "titre": "Transfert comptage SAT → circuits · dictionnaire et plafond de la borne pour E^NP",
      "titreOfficiel": "Transfert comptage SAT → circuits · dictionnaire et plafond de la borne pour E^NP",
      "question": "Ce cycle demande la forme générale de ce transfert : pour un solveur de temps T quelconque, quelle borne de circuits obtient-on, sous quelles conditions sur T, et quel maillon de l’argument limite la borne, la classe du langage et l’ensemble des longueurs ?",
      "resultat": "Théorème général de transfert démontré, critiqué, corrigé et audité : la borne pour E^NP est l’inverse du temps du solveur au budget 2^n. Résultat conditionnel et local.",
      "limite": "Prouver des bornes de circuits booléens : le transfert solveur → borne est une inversion du temps. Dépasser n·√(log n) demande un solveur plus rapide que celui du manuscrit ; n^(1+ε) demande 2^(V^(1/(1+ε))). Restent ouverts la classe E^NP, due au seul choix du témoin par oracle, et la borne à toute longueur. Aucun contenu sans solveur en 2^(cV) avec c < 1/6.",
      "critereArret": "Arrêter la série si le théorème général ne dépasse pas l’ordre n·√(log n) sans solveur strictement plus rapide que celui du manuscrit et si aucun des trois goulots (classe E^NP, infinité de longueurs, densité bornée) n’admet de voie pour être levé. Réexaminer si une implication de la démonstration du corollaire 1.4 se révèle inversée ou non justifiée.",
      "parents": [],
      "liens": {},
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0062.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "corriger",
      "motifDecision": "Implication conditionnelle démontrée et auditée sans erreur. Correction de rédaction demandée par l’audit : preuve en une pièce, seuil de non-trivialité 2n−1 dans l’énoncé, portée exacte du goulot des longueurs. Elle ouvre le cycle suivant sur le goulot de la classe.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-b",
        "exploration-a",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 63,
      "titre": "P ≠ NP · marge stricte de C-411 et lecteurs ordinaires couvrant le support masqué",
      "titreOfficiel": "P ≠ NP · marge stricte de C-411 et lecteurs ordinaires couvrant le support masqué",
      "question": "Fixer la constante universelle c (10 dans la preuve du théorème 1.4 d’Oliveira, Pich et Santhanam) et, pour chaque β>0 assez petit (on peut travailler dans 0<β≤1/4), fixer γ=β/2.",
      "resultat": "La maille donne une équivalence exacte avec une couverture intégrale. Les deux sous-modèles passent le seuil et les hypothèses conditionnelles ont des effets opposés.",
      "limite": "Pour les lecteurs ordinaires capables de couvrir tout le support, aucune bonne suite du calendrier n’est établie sans hypothèse.",
      "critereArret": "Démontrer la marge stricte ou décrire une inégalité précise sur le reste et la tester avec C-412.",
      "parents": [
        61
      ],
      "liens": {
        "61": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0061 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0063.md",
      "axe": "socle",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Clôture au jalon de délimitation audité. C-414 reste conjecturale. Une suite viserait une vraie couverture ordinaire ou sa densité minimale et ne relance pas C-238.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-c",
        "exploration-a",
        "exploration-b",
        "confrontation",
        "experience",
        "demonstration",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 64,
      "titre": "Glace Ih · couverture de toutes les orientations de poids huit et de profil 0000 0401 0000 0401",
      "titreOfficiel": "Glace Ih · couverture de toutes les orientations de poids huit et de profil 0000 0401 0000 0401",
      "question": "Déterminer si chaque orientation complète de cette famille rejoint la référence P.",
      "resultat": "Toutes les orientations initiales visées sont reliées à P et le pic optimal jusqu’aux masques égaux est déterminé pour chacune.",
      "limite": "Aucun départ restant pour le profil fixé au poids huit. La connexité de la fibre générale en période quatre demeure ouverte.",
      "critereArret": "Couverture de toute la famille, séparation certifiée ou classes restantes identifiées.",
      "parents": [
        59
      ],
      "liens": {
        "59": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0059 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0064-audit.md",
      "axe": "glace",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Jalon atteint et clos. OUI pour chaque orientation du profil au poids initial huit. Le minimum du pic avant le premier alignement vaut six. Les autres profils restent hors du verdict.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-b",
        "exploration-c",
        "exploration-a",
        "confrontation",
        "experience",
        "demonstration",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 65,
      "titre": "P = NP · disjonction et recouvrement dans la sparsification initiale des 3-CNF",
      "titreOfficiel": "P = NP · disjonction et recouvrement dans la sparsification initiale des 3-CNF",
      "question": "Étudier uniquement le découpage initial de toute 3-CNF sur ses n variables déclarées.",
      "resultat": "Même récurrence et ordre du nombre de feuilles atteint sur les deux arbres pour une famille NON de largeur trois.",
      "limite": "Accélérer 3-SAT : même borne globale sur l’ensemble des 3-CNF, le coût maximal du traitement aval subsiste.",
      "critereArret": "Séparer l’économie imputable au recouvrement du réglage commun aux deux arbres ; clore après comparaison complète.",
      "parents": [
        58
      ],
      "liens": {
        "58": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0058 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0065.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "abandonner",
      "motifDecision": "Clôture au niveau 3 de la piste de suppression des gardes. Le recouvrement est correct et son pire cas atteint le même ordre de visites ; aucun gain de borne totale établi.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-c",
        "exploration-b",
        "confrontation",
        "demonstration",
        "experience",
        "source-lean",
        "journal-lean",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 66,
      "titre": "Transfert solveur → circuits · choisir le témoin sans oracle et descendre sous E^NP",
      "titreOfficiel": "Transfert solveur → circuits · choisir le témoin sans oracle et descendre sous E^NP",
      "question": "CYC-0066 · Choisir le témoin sans oracle : quelle classe sous E^NP ?",
      "resultat": "Chaque classe visée reçoit un verdict démontré et relu : transfert sous une hypothèse nommée pour E, NE et NE ∩ coNE. Aucune descente sans hypothèse supplémentaire ; le reste sur l’obstacle entier est inchangé. La série s’arrête selon son critère.",
      "limite": "Prouver des bornes de circuits booléens : sous E^NP, chaque transfert trouvé demande une hypothèse au moins aussi dure que NP ≠ EXP (D₆) ou de statut inconnu (H_s, H_c). Aucune impossibilité n’est démontrée. Restent ouverts une source hors de NTIME(2^(6n)) à peu de témoins désignables, et le goulot des longueurs, non attaqué.",
      "critereArret": "Arrêter la série si aucune classe strictement sous E^NP n’admet de transfert sans hypothèse supplémentaire et si l’hypothèse manquante se réduit à un problème ouvert connu : écrire alors la fiche de blocage et clore l’axe. Réexaminer si une source établit déjà le résultat.",
      "parents": [
        62
      ],
      "liens": {
        "62": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0062 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0066.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "corriger",
      "motifDecision": "Transferts conditionnels démontrés et audités sans erreur invalidante ; niveau 1 pour les témoins faciles. Corrections de portée demandées par l’audit portées au bilan. La série s’arrête : chaque descente sous E^NP demande une hypothèse ouverte.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-b",
        "exploration-a",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 67,
      "titre": "Transfert solveur → circuits · borne à toute longueur ou écart entre longueurs difficiles",
      "titreOfficiel": "Transfert solveur → circuits · borne à toute longueur ou écart entre longueurs difficiles",
      "question": "CYC-0067 · La borne de transfert peut-elle valoir à toute longueur ?",
      "resultat": "L’écart entre longueurs difficiles est borné sans hypothèse supplémentaire : une dans tout intervalle [N, N·2^N], à la borne entière. Écart polynomial et borne à toute longueur demandent un plafond, un solveur très rapide ou une hypothèse ouverte. Dernier cycle de l’axe.",
      "limite": "Prouver des bornes de circuits booléens : le transfert solveur → circuits donne une longueur difficile dans tout intervalle exponentiel, pas à toute longueur. La borne entière à toute longueur demande une source de NE en désaccord presque partout avec toute machine non déterministe plus rapide ; aucune impossibilité n’est démontrée. L’axe du solveur SAT à la borne de circuits est clos après trois cycles.",
      "critereArret": "Dernier cycle de l’axe. Clore l’axe après son bilan, quel que soit le résultat. Réexaminer seulement si une source établit une borne à toute longueur ou un écart polynomial par une méthode que le cycle n’a pas vue.",
      "parents": [
        62
      ],
      "liens": {
        "62": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0062 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0067.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Résultats sur l’écart et sur la borne à toute longueur démontrés et audités sans théorème invalidé ; corrections de libellés portées au bilan. Dernier cycle de l’axe : la borne entière à toute longueur se réduit à une hypothèse ouverte sur la source.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-b",
        "exploration-a",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 68,
      "titre": "P ≠ NP · détecteurs unilatéraux sur faces, densité de rejet et propriétés constructives de tables",
      "titreOfficiel": "P ≠ NP · détecteurs unilatéraux sur faces, densité de rejet et propriétés constructives de tables",
      "question": "Fixer c=10, 0<β≤1/4 puis γ=β/2 avant n.",
      "resultat": "Ordre optimal de la densité des boules sûres et transport entre exposants sur la queue.",
      "limite": "Le coût d’un lecteur de table acceptant chaque producteur au seuil imposé et rejetant assez reste ouvert.",
      "critereArret": "Détecteur ordinaire réalisable ou diagnostic quantifié sur un candidat publié, au-delà de la seule amplification.",
      "parents": [
        63
      ],
      "liens": {
        "63": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0063 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0068.md",
      "axe": "socle",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Clore le diagnostic audité. Poursuite éventuelle par un prédicat collectif non sphérique au budget complet.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-b",
        "exploration-c",
        "exploration-a",
        "confrontation",
        "experience",
        "demonstration",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 69,
      "titre": "P = NP · existence et annulations dans la contraction tensorielle directe à densité cinq",
      "titreOfficiel": "P = NP · existence et annulations dans la contraction tensorielle directe à densité cinq",
      "question": "Toute 3-CNF de largeur au plus trois à v variables déclarées et m≤5v clauses.",
      "resultat": "Un véritable centre actif est non nul même sur NON ; deux étages ont des supports identiques mais des comptes de décision différents. Un paramètre de polarités autorise une économie avant déformation.",
      "limite": "Accélérer 3-SAT sur la promesse m≤5v : la borne par contraction directe reste 2^{O(v/√log v)}.",
      "critereArret": "Prouver une économie complète ou identifier un témoin et les données indispensables à la déformation.",
      "parents": [
        65,
        62
      ],
      "liens": {
        "65": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0065 à l’ouverture."
        },
        "62": {
          "type": "methode",
          "libelle": "interprétation du temps de décision pour la promesse C-427"
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0069.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "abandonner",
      "motifDecision": "Jalon atteint : le test de présence dans la contraction déformée est réfuté. La décision par orientations est établie sous paramètre et la borne de toute la classe reste inchangée.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-b",
        "exploration-a",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "source-lean",
        "journal-lean",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 70,
      "titre": "Glace Ih · couverture des 720 profils de désaccord quatre au poids initial huit",
      "titreOfficiel": "Glace Ih · couverture des 720 profils de désaccord quatre au poids initial huit",
      "question": "Déterminer si chaque départ rejoint P, ou produire une séparation vérifiée sous tous les mouvements.",
      "resultat": "OUI pour les 720 profils. Les 879 114 997 664 000 orientations rejoignent P.",
      "limite": "Aucun départ ouvert au désaccord quatre et au poids huit. La connexité des autres secteurs mixtes et la hauteur optimale pour ces 720 profils restent ouvertes.",
      "critereArret": "Verdict sur 720 profils ou reliquat défini après essai des mouvements supplémentaires.",
      "parents": [
        64
      ],
      "liens": {
        "64": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0064 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0070-audit.md",
      "axe": "glace",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Verdict OUI. Couverture de chaque orientation pour les 720 profils au poids initial huit et désaccord quatre. Arrêt au verdict, sans recherche d’optimalité en hauteur.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-b",
        "exploration-a",
        "exploration-c",
        "confrontation",
        "experience",
        "demonstration",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 71,
      "titre": "Glace Ih · simulation exacte des décagones dirigés sous la lecture 0",
      "titreOfficiel": "Glace Ih · simulation exacte des décagones dirigés sous la lecture 0",
      "question": "Pour tout décagone simple caché dirigé dans cet état, peut-on passer à l’état obtenu en retournant ses dix liaisons et seulement elles, par des retournements de cycles simples cachés de longueur au plus huit, dirigés dans l’état courant ?",
      "resultat": "Théorème sur toute la fibre marquée de période quatre. Double vérification indépendante et chemin constructif retournant exactement chaque cycle caché dirigé.",
      "limite": "La connexité en période quatre avec la lecture 0 de A vers B est établie. La hauteur optimale au poids huit reste en attente.",
      "critereArret": "Simulation universelle ou obstruction précise à la méthode, réalisée sur le graphe étiqueté.",
      "parents": [
        56
      ],
      "liens": {
        "56": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0056 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0071-audit.md",
      "axe": "glace",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Objectif atteint pour les 5 166 décagones et toute orientation compatible. En période quatre, toute la fibre rejoint P et tout cycle simple caché dirigé peut être retourné exactement. Preuve par corde et preuve universelle par normalisation distinctes ; addendum 859339b3cd30c1d955d3c89c2a2e1f72a4d0eb8218e15a579ec5797a3d3c7acb, critiqué et audité. Hauteur optimale laissée en attente.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-c",
        "exploration-b",
        "exploration-a",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 72,
      "titre": "Symétries des contraintes · classer par polymorphismes les contraintes et gabarits du carnet",
      "titreOfficiel": "Symétries des contraintes · classer par polymorphismes les contraintes et gabarits du carnet",
      "question": "Ce cycle demande : que dit ce théorème de chaque type de contrainte et de chaque gabarit du carnet, où le carnet a-t-il réussi **malgré** un verdict NP-complet, et grâce à quoi ?",
      "resultat": "Carte des symétries du carnet établie et recalculée : neuf gabarits sur treize sont NP-complets comme langages et n’ont été résolus que par la structure. Résidu de deux questions. Pas de nouveauté pour le domaine hors résidu éventuel.",
      "limite": "Recombiner les blocs SAT à états partagés : les facilités du carnet viennent de la structure des instances, pas des symétries du langage. Restent ouverts dans les documents le comptage sur le cercle à supports disjoints (CYC-0037) et l’origine du minimum de 2k clauses en résolution (CYC-0045).",
      "critereArret": "Arrêter la série si le résidu R5 est vide, c’est-à-dire si tout ce que le carnet a résolu s’explique par le langage, une notion connue de structure ou une promesse déjà classée, et si la bibliographie montre que les petits gabarits à promesse ouverts sont hors de portée du calcul. Réexaminer si un résultat du carnet échappe aux trois explications.",
      "parents": [],
      "liens": {},
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0072.md",
      "axe": "socle",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Tables de symétries démontrées et recalculées sans divergence ; critère de la glace signée éprouvé par force brute. Dictionnaire des structures au niveau 2, sources à contrôler. Résidu de deux questions à instruire par la bibliographie.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-b",
        "exploration-c",
        "exploration-a",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 73,
      "titre": "Symétries des contraintes · le comptage sur le cercle à supports disjoints est-il #P-complet ?",
      "titreOfficiel": "Symétries des contraintes · le comptage sur le cercle à supports disjoints est-il #P-complet ?",
      "question": "CYC-0073 · Compter sur le cercle à supports disjoints : polynomial ou #P-complet ?",
      "resultat": "La question ouverte de CYC-0037 est tranchée : compter les mots du cercle à supports disjoints est #P-complet pour un câblage quelconque, par réduction de #3-SAT avec interpolation. Démontré, corrigé, éprouvé par le calcul et audité. Priorité bibliographique indéterminée.",
      "limite": "Recombiner les blocs SAT à états partagés : sur le cercle à supports disjoints, trouver un modèle est polynomial mais les compter est #P-complet en général ; la piste du comptage par recollement s’arrête là hors largeur bornée. Reste ouvert le comptage pour les incidences planaires.",
      "critereArret": "Arrêter si la réduction échoue à l’écart zéro ou à l’interpolation sans réparation, ou si une source publie déjà ce résultat pour cette famille. Réexaminer la frontière si un câblage planaire se révèle difficile.",
      "parents": [
        72,
        37
      ],
      "liens": {
        "72": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0072 à l’ouverture."
        },
        "37": {
          "type": "methode",
          "libelle": "matrice de transfert du cercle et couplage des clauses à supports disjoints"
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0073.md",
      "axe": "lampes",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Théorème de #P-complétude démontré, corrigé par la critique, éprouvé sur cinq formules en entiers exacts et audité sans erreur. Attributions et priorité bibliographique non contrôlées ; cas planaire ouvert.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-b",
        "exploration-a",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 74,
      "titre": "Symétries des contraintes · le comptage sur le cercle reste-t-il #P-complet quand l’incidence est planaire ?",
      "titreOfficiel": "Symétries des contraintes · le comptage sur le cercle reste-t-il #P-complet quand l’incidence est planaire ?",
      "question": "CYC-0074 · Compter sur le cercle quand les clauses ne se croisent pas : polynomial ou #P-complet ?",
      "resultat": "Le cas planaire laissé ouvert par CYC-0073 est tranché : compter les mots du cercle reste #P-complet quand le graphe d’incidence complet est planaire, donc aussi sur deux pages. Démontré, critiqué, éprouvé par le calcul sur onze sources et audité sans erreur. Priorité bibliographique indéterminée.",
      "limite": "Sur le cercle à supports disjoints, ni le type de contrainte, ni l’absence de croisement ne rendent le comptage facile ; seule une structure proche d’une page (h petit, ou blocs locaux) le fait. Restent non exécutés le contour automatique et le routage global ; références et antériorité non relues.",
      "critereArret": "Arrêter si le passage à la forme à deux faces ne conserve pas le compte sans réparation, si un cercle interrogé viole la promesse planaire, ou si une source publie déjà ce résultat pour cette famille. Réexaminer la frontière si un paramètre du second côté rend le comptage polynomial.",
      "parents": [
        73,
        37
      ],
      "liens": {
        "73": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0073 à l’ouverture."
        },
        "37": {
          "type": "methode",
          "libelle": "matrice de transfert du cercle, reprise pour l’interpolation vers l’écart formel zéro"
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0074.md",
      "axe": "lampes",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Théorème de #P-complétude sous incidence planaire démontré, critiqué, éprouvé sur onze sources en entiers exacts et audité sans erreur. Contour automatique et routage global non exécutés ; attributions et priorité bibliographique non contrôlées.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-c",
        "exploration-a",
        "exploration-b",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 75,
      "titre": "Glace Ih · mobilité au plafond douze dans toute la fibre de période six",
      "titreOfficiel": "Glace Ih · mobilité au plafond douze dans toute la fibre de période six",
      "question": "Existe-t-il une orientation complète de reseau(6) à deux entrées et deux sorties sur chacun de ses 432 sites, avec sa liaison 0 de A vers B, sans cycle simple dirigé caché de longueur au plus douze ?",
      "resultat": "Toute la fibre est mobile sous le plafond douze ; P atteint ce plafond. Trace intégrale et certificat compressé vérifiés.",
      "limite": "La mobilité locale est tranchée. La connexité de la fibre de période six au plafond douze reste indéterminée ; aucune obligation du tableau général P contre NP n’est déplacée.",
      "critereArret": "Etat bloqué vérifié indépendamment ou mobilité universelle certifiée.",
      "parents": [
        71,
        53
      ],
      "liens": {
        "71": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0071 à l’ouverture."
        },
        "53": {
          "type": "methode",
          "libelle": "Plus courts retours dans le graphe caché et contrôle de P."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0075-audit.md",
      "axe": "glace",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Jalon de mobilité atteint et audité. Aucun état bloqué au plafond douze. P établit l’optimalité du plafond pour un premier pas. Arrêt sans étude de la connexité.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-c",
        "exploration-b",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 76,
      "titre": "Révision documentaire de CYC-0071 · plafond de la fibre et qualification de C-453@2",
      "titreOfficiel": "Révision documentaire de CYC-0071 · plafond de la fibre et qualification de C-453@2",
      "question": "Vérifier les seules corrections C-450@2 et C-453@2.",
      "resultat": "Vérification des résumés et des deux bornes de C-453@2. Les deux corrections sont documentaires.",
      "limite": "Mise au point documentaire sur CYC-0071. Le tableau des obstacles scientifiques reste inchangé.",
      "critereArret": "Requalification relue, résumé, renvoi et empreinte vérifiés.",
      "parents": [
        71,
        53
      ],
      "liens": {
        "71": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0071 à l’ouverture."
        },
        "53": {
          "type": "methode",
          "libelle": "Borne inférieure pour P et Q avec la même lecture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/README.md",
      "axe": "socle",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "corriger",
      "motifDecision": "Autoriser les révisions C-450@2 et C-453@2 sur les deux pièces auditées et le rattachement de l’avis distinct au raccord exact. Jalon documentaire.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-c",
        "exploration-b",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 77,
      "titre": "Glace Ih · connexité de la fibre de période six au plafond douze",
      "titreOfficiel": "Glace Ih · connexité de la fibre de période six au plafond douze",
      "question": "Pour toute orientation de reseau(6) ayant deux entrées et deux sorties à chaque site et le bit 0 de A vers B, existe-t-il un trajet jusqu’à P (types 0,1 vers B) retournant des cycles simples cachés de longueur au plus douze dirigés dans l’état courant ?",
      "resultat": "Toute la fibre de période six reste ouverte au plafond douze. Les deux familles uniformes et la boule de rayon 23 rejoignent P. Le seuil entier pair appartient à [12,192].",
      "limite": "Modèle de glace local. Le raccord de toutes les classes aux deux types mixtes reste ouvert. Aucun effet établi sur P contre NP.",
      "critereArret": "Verdict audité ou division explicite du reste et limite démontrée de la méthode proposée.",
      "parents": [
        71,
        53
      ],
      "liens": {
        "71": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0071 à l’ouverture."
        },
        "53": {
          "type": "methode",
          "libelle": "Seuil inférieur pour les deux références."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0077-audit.md",
      "axe": "glace",
      "direction": "transversal",
      "niveau": 2,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Raccords et borne générale vérifiés. Il manque un chemin depuis chaque classe restante aux poids intermédiaires ou une composante séparée sous les 55 857 supports.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-b",
        "exploration-c",
        "exploration-a",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 78,
      "titre": "Symétries des contraintes · PCSP(R, NAE₄) avec R = {0001, 0010, 0100, 1000, 0011} : polynomial ou NP-dur ?",
      "titreOfficiel": "Symétries des contraintes · PCSP(R, NAE₄) avec R = {0001, 0010, 0100, 1000, 0011} : polynomial ou NP-dur ?",
      "question": "CYC-0078 · PCSP(R, NAE₄) avec R = {0001, 0010, 0100, 1000, 0011} : polynomial ou NP-dur ?",
      "resultat": "Le couple à promesse (R, NAE₄), R = {0001, 0010, 0100, 1000, 0011}, reçoit une preuve de NP-dureté : tout polymorphisme normalisé a un ensemble d’une ou deux coordonnées dont la mise à 1 force la sortie, d’où un choix borné compatible avec les mineurs et une réduction de Label Cover. Démontré, critiqué, éprouvé par le calcul et audité sans erreur. L’énoncé externe de dureté de Label Cover est lu par le bibliothécaire, pas par l’audit. Antériorité non établie.",
      "limite": "Aucun blocage sur le couple lui-même. Restent hors du cycle : la lecture du mémoire de Daoud pour situer le couple et les cas voisins, un lecteur extérieur pour l’antériorité, et la complexité des sous-relations strictes de R.",
      "critereArret": "Arrêter si une classification publiée tranche le couple exact : donner alors la déduction complète. Arrêter la voie de dureté si un contre-exemple fait tomber le forçage par deux uns sans propriété de remplacement, ou si sa preuve à toute arité n’aboutit pas après critique : consigner le lemme partiel et la première implication manquante. Réexaminer si un algorithme correct sur les deux côtés de la promesse apparaît.",
      "parents": [
        72
      ],
      "liens": {
        "72": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0072 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0078.md",
      "axe": "socle",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Preuve de NP-dureté de PCSP(R, NAE₄) démontrée, critiquée, éprouvée par énumération jusqu’à l’arité 9 et auditée sans erreur. Énoncé externe de Label Cover lu par le bibliothécaire seulement ; antériorité non établie ; aucune formalisation.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 79,
      "titre": "Symétries des contraintes · formaliser en Lean le lemme de forçage de (R, NAE₄)",
      "titreOfficiel": "Symétries des contraintes · formaliser en Lean le lemme de forçage de (R, NAE₄)",
      "question": "Ce cycle demande : ce lemme, tel qu’énoncé ci-dessous, est-il accepté par le noyau de Lean 4 sous une proposition figée avant la démonstration ?",
      "resultat": "Le lemme de forçage de (R, NAE₄) est accepté par le noyau de Lean 4.24.0 contre une proposition figée avant la démonstration, avec les seuls axiomes propext, Classical.choice et Quot.sound ; l’audit atteste la correspondance avec l’énoncé en français. Niveau 4 pour ce lemme seul ; le reste de la preuve de NP-dureté de CYC-0078 demeure au niveau 3.",
      "limite": "Aucun sur le lemme. Ne sont pas formalisés : la borne sur les ensembles forçants disjoints, le choix compatible avec les mineurs, la réduction depuis Label Cover, les théorèmes externes. L’antériorité reste inconnue, le mémoire de Daoud étant inaccessible.",
      "critereArret": "Arrêter si le noyau Lean accepte la preuve contre la cible figée et si l’audit atteste la correspondance. Arrêter aussi si la cible se révèle mal posée : consigner alors l’écart et rouvrir un cycle avec une cible corrigée, sans modifier celle-ci. Si la preuve Lean n’aboutit pas, conserver le niveau 3 du lemme et nommer l’obstacle de formalisation.",
      "parents": [
        78
      ],
      "liens": {
        "78": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0078 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0079.md",
      "axe": "socle",
      "direction": "transversal",
      "niveau": 4,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Preuve Lean du lemme de forçage acceptée par le contrôle officiel contre la cible figée, axiomes admis seulement ; audit indépendant : six attestations et correspondance établie avec l’énoncé. Le niveau 4 porte sur ce lemme seul.",
      "depots": [
        "spec",
        "cible-lean",
        "litterature",
        "carte",
        "exploration-b",
        "exploration-a",
        "exploration-c",
        "confrontation",
        "demonstration",
        "experience",
        "source-lean",
        "journal-lean",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 80,
      "titre": "Forme logique · grilles de parités sans ordre : à quel niveau de Weisfeiler–Leman sépare-t-on la grille sans solution de sa jumelle ?",
      "titreOfficiel": "Forme logique · grilles de parités sans ordre : à quel niveau de Weisfeiler–Leman sépare-t-on la grille sans solution de sa jumelle ?",
      "question": "CYC-0080 · Grilles de parités sans ordre : à quel niveau de Weisfeiler–Leman sépare-t-on la grille sans solution de sa jumelle ?",
      "resultat": "Seuil exact établi au niveau 3 pour le codage sans étiquettes : le premier niveau de Weisfeiler–Leman qui sépare les jumeaux est la largeur arborescente du graphe. Limite : le théorème central retrouve la littérature et ne borne que les procédés qui ignorent les noms ; rien sur P contre NP.",
      "limite": "Forme logique : ne produit des preuves d'absence que contre des procédés sans ordre ; l'obstacle P contre NP reste inchangé.",
      "critereArret": "Arrêt si un théorème publié donne l'énoncé entier pour le codage retenu (le cycle se limite alors à la traduction et à l'expérience) ou si chaque codage rend la charge lisible dès le premier niveau.",
      "parents": [
        32,
        38
      ],
      "liens": {
        "32": {
          "type": "methode",
          "libelle": "reprend la paire de formules jumelles comme modèle de paire indiscernable"
        },
        "38": {
          "type": "methode",
          "libelle": "reprend les anneaux de parités comme objets sans ordre"
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0080.md",
      "axe": "sat",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Audit indépendant : niveau 3 pour le seuil tw(G) dans le codage B (graphes simples connexes) et pour les énoncés démontrés dans le cycle. Les trois corrections de statut demandées par l'audit (variante (i) sous la prémisse H pour structures, seuil tw(G^s) pour les multigraphes, lecture de la ligne « cercle par tous les éléments » du tableau d'expérience) sont portées au registre et au bilan. Le théorème central retrouve Neuen, Roberson et Cai–Fürer–Immerman ; aucune conséquence sur P contre NP.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-c",
        "exploration-a",
        "exploration-b",
        "confrontation",
        "experience",
        "demonstration",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 81,
      "titre": "Passage au booléen · rejeu à degré D(n) : jusqu'où la diagonalisation de la preuve d'OpenAI de VP ≠ VNP tolère-t-elle le degré ?",
      "titreOfficiel": "Passage au booléen · rejeu à degré D(n) : jusqu'où la diagonalisation de la preuve d'OpenAI de VP ≠ VNP tolère-t-elle le degré ?",
      "question": "CYC-0081 · Rejeu à degré D(n) : jusqu’où la diagonalisation de la preuve d’OpenAI de VP ≠ VNP tolère-t-elle le degré ?",
      "resultat": "Bilan provisoire. Question figée mal posée : par l'homogénéisation de Strassen, le degré du circuit est sans effet sur la borne d'OpenAI (C-494). Cycle arrêté en phase 2, sans exploration ni audit. Suite : cycle neuf au protocole 2 sur les informations du circuit supposé que consulte la branche diagonalisation de VP ≠ VNP.",
      "limite": "Importer une séparation algébrique : l'obstacle est l'idéal du cube, pas le degré ; reste ouvert un argument qui lise les valeurs sur {0,1}ⁿ et la structure du circuit.",
      "critereArret": "Arrêt si le texte ne permet pas d'isoler le rôle du degré dans les budgets, ou si le seuil D*(n) reste polynomial : la voie du rejeu ne s'approche alors pas du régime booléen.",
      "parents": [
        80
      ],
      "liens": {
        "80": {
          "type": "methode",
          "libelle": "reprend le workflow complet et la lecture des preuves de VP ≠ VNP"
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/01_PROBLEM/cycle-0081/spec.md",
      "axe": "sat",
      "direction": "separation",
      "niveau": null,
      "phase": 2,
      "clos": false,
      "decision": "",
      "motifDecision": "",
      "depots": [
        "spec",
        "litterature"
      ]
    },
    {
      "id": 82,
      "titre": "Symétries des contraintes · cas nº 16 : ses symétries vérifient-elles les hypothèses du lemme de préservation de l'influence de Banakh et Michno ?",
      "titreOfficiel": "Symétries des contraintes · cas nº 16 : ses symétries vérifient-elles les hypothèses du lemme de préservation de l'influence de Banakh et Michno ?",
      "question": "CYC-0082 · Cas nº 16 : les symétries vérifient-elles les hypothèses du lemme de préservation de l'influence de Banakh et Michno ?",
      "resultat": "Implication démontrée et auditée : une borne uniforme de l'influence totale des symétries suffit à la NP-dureté du cas nº 16 sous Rich 2-to-1 ; la constante 97/32 est réfutée (393/128 à l'arité 9) ; C2 reste ouverte. Suite : existe-t-il une suite de symétries d'influence totale non bornée ? Sinon viser (H1) et (H3) séparément. Énoncés finaux : 05_PROOFS/CRITICISM/CYC-0082-reponse.md.",
      "limite": "Point d'appui qui grandit (cas nº 16) : réduit, pour la méthode par l'influence uniforme, à la seule conjecture C2 ; cas non classé. Aucune ligne du tableau « Où la recherche bute » ne change.",
      "critereArret": "R4 démontré ou mis en défaut à toute arité, ou R1 établit que la littérature classe déjà le cas nº 16 ; plafond du cycle 1,3 million de tokens",
      "parents": [
        78
      ],
      "liens": {
        "78": {
          "type": "methode",
          "libelle": "critère des symétries d'un problème à promesse, remplacé ici par le lemme 3.6 de Banakh et Michno (fiche de transformation : laboratoire/02_LITERATURE/schema-transportable/jets/08-point-d-appui.md)"
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0082.md",
      "axe": "socle",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Théorème 9 (C2 ⇒ condition 2-à-1 aléatoire ⇒ NP-dureté du cas nº 16 sous Rich 2-to-1) et énoncés locaux démontrés, vérifiés par le contradicteur GPT et l'audit ; forme forte de C2 (K = 97/32) réfutée par F_{6,1} (arité 9, I = 393/128) ; question du cycle au niveau 2, C2 ouverte. Corrections de statut et énoncés finaux : 05_PROOFS/CRITICISM/CYC-0082-reponse.md.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-c",
        "exploration-b",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 83,
      "titre": "Symétries des contraintes · cas nº 16 : existe-t-il une symétrie cyclique, pliée et idempotente, à une arité impaire au moins 9 ?",
      "titreOfficiel": "Symétries des contraintes · cas nº 16 : existe-t-il une symétrie cyclique, pliée et idempotente, à une arité impaire au moins 9 ?",
      "question": "CYC-0083 · Cas nº 16 : existe-t-il une symétrie cyclique, pliée et idempotente, à une arité impaire au moins 9 ?",
      "resultat": "Absence démontrée et formalisée à toute arité impaire ≥ 9 : critère d'arrêt atteint. Énoncé final et corrections : 05_PROOFS/VERIFIED/CYC-0083 et 05_PROOFS/CRITICISM/CYC-0083-reponse.md. Suite sur le cas nº 16 : la borne C2 ou la condition 2-à-1 directement ; éprouver le procédé des colliers sur un autre couple du carnet.",
      "limite": "Point d'appui qui grandit (cas nº 16) : la voie de contre-exemple cyclique à la méthode de Banakh et Michno est fermée à toute arité ; C2, la condition 2-à-1 et la dureté restent ouvertes. Aucune ligne du tableau « Où la recherche bute » ne change.",
      "critereArret": "absence démontrée pour tout n impair ≥ 9, ou symétrie cyclique contrôlée à une arité impaire ≥ 25 ; réexaminer si deux explorations sur trois ne trouvent ni argument uniforme ni régularité exploitable ; plafond 1,5 million de tokens",
      "parents": [
        82
      ],
      "liens": {
        "82": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0082 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0083.md",
      "axe": "socle",
      "direction": "transversal",
      "niveau": 4,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Théorème démontré et formalisé : pour tout n impair ≥ 9, aucune symétrie de (A, OU₅) n'est pliée, idempotente et cyclique. Preuve écrite sans solveur (fermeture par union disjointe, forçage de la majorité sur les arcs, chaîne finale sur des ensembles à deux plages), critiquée (aucune objection bloquante, deux formulations corrigées dans 05_PROOFS/CRITICISM/CYC-0083-reponse.md), formalisée en Lean 4.24.0 (Cyc83.absence contre la cible figée c1715df8…, axiomes standard) et auditée (six contrôles OK). Trois mécanismes indépendants (A, B, C) et des certificats LRAT jusqu'à 251. Ferme la voie de contre-exemple cyclique de la proposition 6 du cycle 82 ; la condition 2-à-1, C2 et la dureté restent ouvertes.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-c",
        "exploration-b",
        "recherche-c",
        "confrontation",
        "cible-lean",
        "experience",
        "demonstration",
        "source-lean",
        "journal-lean",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 84,
      "titre": "Passage au cube · la masse θₙ = |Eₘ₋d|/|Eₘ| du critère de CYC-0011 tend-elle vers zéro ?",
      "titreOfficiel": "Passage au cube · la masse θₙ = |Eₘ₋d|/|Eₘ| du critère de CYC-0011 tend-elle vers zéro ?",
      "question": "CYC-0084 · La masse θₙ = |Eₘ₋d|/|Eₘ| du critère de CYC-0011 tend-elle vers zéro ?",
      "resultat": "θₙ → 0 démontré avec constantes (niveau 3) ; la condition de réexamen du blocage était mal posée. Suite : majorer la masse réellement rejetée r_Q + r_K sous ν, ou borner κ.",
      "limite": "Critère faux à la seule longueur calculée (longueur 49) : la voie par C-133 est close ; reste à majorer r_Q + r_K, ou à minorer κ.",
      "critereArret": "Piste ouverte par une transformation (comptage de tables calculables ramené à une isopérimétrie dans le cube des tables), retrouvée par le test des corbeaux (fiches/2026-12-04-corbeaux-les-manques-des-blocages-face-au-catalogue.md). Arrêter si l'on exhibe un minorant de θₙ qui ne tend pas vers zéro, ou si le majorant démontré exige une hypothèse que le modèle de CYC-0011 ne vérifie pas ; réexaminer si le résultat ne décide pas la comparaison de θₙ(1 − o(1)) à 1/4.",
      "parents": [
        11
      ],
      "liens": {
        "11": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0011 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0084-audit.md",
      "axe": "socle",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Niveau 3 audité (C-488) ; voie par C-133 close (C-489) ; la piste se poursuit sur la masse réellement rejetée.",
      "depots": [
        "spec",
        "litterature",
        "exploration-c",
        "carte",
        "exploration-b",
        "exploration-a",
        "recherche-c",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 85,
      "titre": "Équirépartition · le profil des coefficients de degrés deux et trois d'une fonction tirée dans Eₘ est-il proche de l'uniforme ?",
      "titreOfficiel": "Équirépartition · le profil des coefficients de degrés deux et trois d'une fonction tirée dans Eₘ est-il proche de l'uniforme ?",
      "question": "CYC-0085 · Le profil des coefficients de degrés deux et trois d'une fonction tirée dans Eₘ est-il proche de l'uniforme ?",
      "resultat": "Le critère de témoignage des deux règles devient une condition sur la distance du profil (Δ⁽²⁾ + Δ⁽³⁾ > 1/4), elle-même majorée par l'instabilité de Eₘ sous l'addition d'une forme aléatoire ; R2 reste ouvert.",
      "limite": "Critère faux à la seule longueur calculée (longueur 49) : la condition de réexamen se précise ; Q et K ne témoignent que si Δₙ⁽²⁾ + Δₙ⁽³⁾ > 1/4 sur une queue, donc si Eₘ est instable sous l'addition d'une forme de degrés 2 et 3 (η₂₃(Eₘ) < 7/8). Même ingrédient manquant que les cycles 15, 17, 22 et 27.",
      "critereArret": "Piste ouverte par une transformation : la loi du profil des coefficients de degrés 2 et 3 sous ν devient une question de petit biais des parités de F sur la boule de Hamming de rayon 3 (analyse de Fourier sur le cube) ; notes-direction de CYC-0085. Arrêter si aucune des issues (a), (b), (c) n'est atteinte après la confrontation, en nommant l'ingrédient manquant ; réexaminer le blocage de la longueur 49 si r_Q + r_K < 7/4 sur une queue, le clore pour Q et K si r_Q, r_K → 1.",
      "parents": [
        84,
        17
      ],
      "liens": {
        "84": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0084 à l’ouverture."
        },
        "17": {
          "type": "methode",
          "libelle": "invariance de Eₘ par translation des entrées et loi d'un profil de coefficients sur toute la boule (fiche 54)"
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0085-audit.md",
      "axe": "socle",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Résultat partiel audité au niveau 3 (C-490) : Δₙ ≤ 1 − η₂₃(Eₘ), Bₙ ≤ 1 − η(Eₘ), seuil Δ⁽²⁾ + Δ⁽³⁾ > 1/4 pour que Q et K témoignent, et trois impossibilités de méthode ; R2 non décidé (niveau 2). La piste attend un ingrédient propre aux circuits (M1 : stabilité de Eₘ par addition d'une forme de degrés 2 et 3 ; M2 : ρₙ = o(1/n)).",
      "depots": [
        "spec",
        "litterature",
        "exploration-c",
        "carte",
        "exploration-b",
        "exploration-a",
        "recherche-c",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 86,
      "titre": "Recâblage des portes · le nombre de circuits minimaux est-il concentré sous ν, et le recâblage des portes « ET » brasse-t-il le profil ?",
      "titreOfficiel": "Recâblage des portes · le nombre de circuits minimaux est-il concentré sous ν, et le recâblage des portes « ET » brasse-t-il le profil ?",
      "question": "CYC-0086 · Le nombre de circuits minimaux est-il concentré sous ν, et le recâblage des portes de type « ET » brasse-t-il le profil ?",
      "resultat": "Résultat partiel audité au niveau 3 (C-491) : r n'est pas concentré à niveau fixé (Λ₂ = 96/475, Λₖ → Λ_RO > 0, C-492 réfute l'issue (a)) ; le recâblage brasse le profil avec probabilité c_k > 0 mais un modèle jouet montre qu'il ne décide pas Δₙ → 0 ; le test de densité sur S₃ (théorème D) borne η₂₃ et retourne la question du cycle 85 (conjecture H, C-493). Suite : tester H à n = 7 à 10 sous une approximation de ν⁼ₖ avant d'ouvrir un cycle 87.",
      "limite": "Prouver des bornes de circuits booléens (critère faux à la seule longueur calculée, longueur 49, C-090) : inchangé sur le fond ; la condition de réexamen se précise, et sous la conjecture H (Δₙ → 1) Q et K pourraient témoigner, ce qui renverse le pronostic du cycle 85.",
      "critereArret": "Piste ouverte par une transformation (fiche 2026-12-04-le-profil-sous-la-boule-et-la-stabilite-par-formes) : la loi ν sur les fonctions devient une mesure sur les circuits minimaux munie de l'action du recâblage des portes « ET » proposé par l'explorateur C du cycle 85 (sphère des chaînes de Markov et des couplages) ; notes-direction de CYC-0086. Fermer le recâblage comme voie vers Δₙ → 0 si Λₙ → 1 est démontré et qu'aucune repondération explicite ne donne une mesure invariante de marge proche de ν ; réexaminer la question de CYC-0085 si une majoration de Δₙ par des quantités de recâblage est démontrée.",
      "parents": [
        85
      ],
      "liens": {
        "85": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0085 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0086-audit.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Résultat partiel audité au niveau 3 (C-491, C-492 réfutée, conjecture H en C-493) : r non concentré à niveau fixé, recâblage réduit à une question de stabilité de E⁼ⱼ sans gain démontré sur C-490, test de densité sur S₃ qui retourne la question du cycle 85 ; la question au niveau m reste au niveau 2. Suite : tester H à n = 7 à 10.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-c",
        "exploration-a",
        "exploration-b",
        "recherche-c",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 87,
      "titre": "Degré de réfutation de la 3-coloration · le degré du Nullstellensatz croît-il sans borne sur les graphes de Mycielski généralisés des cycles impairs ?",
      "titreOfficiel": "Degré de réfutation de la 3-coloration · le degré du Nullstellensatz croît-il sans borne sur les graphes de Mycielski généralisés des cycles impairs ?",
      "question": "CYC-0087 · Le degré d'une réfutation algébrique de la 3-coloration croît-il sans borne sur les graphes de Mycielski généralisés des cycles impairs ?",
      "resultat": "Sur 𝔽₂, la croissance demandée n'a pas lieu : degré 3 pour tous k, r (pour l'essentiel corollaire de De Loera et coauteurs 2010, théorème 2.1, et de Youngs 1996 ; majorant vérifié en Lean, niveau 4). Le résultat propre est sur ℚ : 5 ≤ d_NS ≤ min(2k+4, r+5) (minorant par monotonie, niveau 2), ≤ 4r+7 sur tout corps ; croissance au plus linéaire, non démontrée. Décision 1 — si L(d) est démontré : ouvrir un cycle sur le calcul polynomial puis la taille, et garder T3 sur ℚ comme outil de minoration (séparation des caractéristiques 0 et 2 sur une même famille), sans prétendre battre Lauria–Nordström 2017. Décision 2 — on abandonne la voie sur ℚ si l'on exhibe des réfutations de degré borné pour tous les G_{k,r} (D_r borné), ou si un calcul exact sur ℚ ramène G_{4,3} au degré 5 avec un troisième mécanisme qui se généralise en r. Suite : chercher un design de degré croissant sur ℚ à dénominateurs pairs (pseudo-mesures signées : Tseitin modulo p, Potts sur surfaces non orientables, comptage modulo q), et une version 2 de la démonstration (monotonie, nouveauté reformulée).",
      "limite": "Montrer qu'une réfutation est longue (échelle sans borne) : levée pour cette famille sur 𝔽₂ ; sur ℚ, réduite à D_r → ∞, lemme L(d) ouvert ; G_{4,3} ≥ 6 modulo deux premiers seulement.",
      "critereArret": "Piste ouverte par la transformation T3 de la fiche 2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran : le degré d'une réfutation algébrique est ramené à une propriété locale du graphe (voisinages coloriables) face à une obstruction topologique globale. Fermer T3 pour ce codage si des réfutations du Nullstellensatz de degré borné existent pour tout k sur un corps ; réexaminer le calcul polynomial puis la taille si la minoration n'est obtenue que pour le Nullstellensatz.",
      "parents": [
        32
      ],
      "liens": {
        "32": {
          "type": "methode",
          "libelle": "Calcul exact du degré minimal d'un certificat (laboratoire/07_EXPERIMENTS/certificats/degre.py), repris pour le Nullstellensatz de la 3-coloration ; transformation citée : fiche 2026-12-06-blocage-une-borne-qui-tombe-quand-le-systeme-monte-d-un-cran (T3, topologie et coloration locale)"
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0087-audit.md",
      "axe": "sat",
      "direction": "separation",
      "niveau": 4,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Majorant d_NS^{𝔽₂}(G_{k,r}) ≤ 3 vérifié en Lean (cible bb8d8f68…, audit six contrôles OK) ; théorème 1 et bornes sur ℚ au niveau 3 ; L(d) ouvert ; version 2 de la démonstration à faire (monotonie, nouveauté reformulée). Commande proposée par le lead de la route preuves, lancée par l'orchestration sur accord de l'auteur (« Oui, ouvre-le », 7 décembre 2026). Suite : cadrage T1 (fiches/2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles.md).",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-c",
        "exploration-b",
        "exploration-a",
        "cible-lean",
        "recherche-c",
        "confrontation",
        "demonstration",
        "experience",
        "source-lean",
        "journal-lean",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 88,
      "titre": "Passage au booléen · branche de rejeu de VP ≠ VNP (OpenAI) : quelles informations du circuit supposé lit-elle, et tiennent-elles quand le circuit n'est juste que sur le cube ?",
      "titreOfficiel": "Passage au booléen · branche de rejeu de VP ≠ VNP (OpenAI) : quelles informations du circuit supposé lit-elle, et tiennent-elles quand le circuit n'est juste que sur le cube ?",
      "question": "CYC-0088 · Branche de rejeu de VP ≠ VNP (OpenAI) : quelles informations du circuit supposé lit-elle, et tiennent-elles quand le circuit n'est juste que sur le cube ?",
      "resultat": "Lecture complète de la branche de rejeu (niveau 3, C-495) : elle ne lit le circuit qu'en structure, à l'identification, qui casse pour les circuits justes seulement sur le cube dès le degré n + 1 ; le passage au booléen par cette branche est fermé (C-498). Limite : la vérité du théorème pour les circuits fonctionnels reste ouverte ; l'échelle visée (⊕P ⊄ P/poly, donc PSPACE ⊄ P/poly) n'est pas atteinte, et jamais P ≠ NP. Réorientation : une mesure définie sur les fonctions du cube, contrôlée porte par porte, ou la branche sans raccourcissement ; suivre en parallèle C-496 (Frobenius, caractéristique fixe) et C-497 (Q4).",
      "limite": "Importer une séparation algébrique : l'ingrédient manquant se précise — une conversion fonctionnel → défaut nul de coût ≤ 2^(n^σ) pour f_n, ou un traitement par lots de r évaluations booléennes en Õ(rn) ; sinon une mesure invariante modulo (x² − x)",
      "critereArret": "Si la première étape qui lit le circuit supposé casse pour les circuits fonctionnels et que les suivantes ne le lisent qu'à travers elle, la branche de rejeu est fermée pour le passage au booléen ; la route passe à une mesure définie sur les fonctions du cube (fiche 2026-12-06-blocage-lire-une-separation-algebrique-sur-les-bits, transformation T1).",
      "parents": [
        81
      ],
      "liens": {
        "81": {
          "type": "methode",
          "libelle": "dossier de sources du rejeu d'OpenAI et lien Strassen–Bürgisser"
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0088-audit.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Résultat local audité au niveau 3 (C-495) : la branche d'étirement d'OpenAI ne lit le circuit supposé qu'à l'étape d'identification, en structure (cases du motif de la composante de degré n, l. 743) ; lecture juste ssi défaut de repliement nul (degré formel ≤ n), cassure dès le degré n + 1 avec témoins sur tout corps (lemmes A, B et témoins en Lean). La branche ne s'applique pas aux circuits fonctionnels (C-498, cause lemme-manquant) : le critère d'arrêt de la piste est atteint. Deux suites : l'ouverture Frobenius en caractéristique fixe (C-496, conjecture, niveau 1–2) et la question Q4 (C-497, ouverte). La route passe à une mesure définie sur les fonctions du cube.",
      "depots": [
        "spec",
        "exploration-c",
        "litterature",
        "carte",
        "exploration-b",
        "exploration-a",
        "recherche-c",
        "confrontation",
        "demonstration",
        "experience",
        "source-lean",
        "journal-lean",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 89,
      "titre": "Mesures partagées · quel est le plus petit rang de I − M quand M est portée par les paires d'horaires proches, et quel plancher en découle pour l'exposant du comptage par interpolation ?",
      "titreOfficiel": "Mesures partagées · quel est le plus petit rang de I − M quand M est portée par les paires d'horaires proches, et quel plancher en découle pour l'exposant du comptage par interpolation ?",
      "question": "CYC-0089 · Quel est le plus petit rang de I − M quand M est portée par les paires d’horaires proches, et quel plancher en découle pour l’exposant du comptage par interpolation ?",
      "resultat": "Obligation fermée : dans le modèle à étiquettes toutes peuplées, l'exposant n·(log log n)²/√log n du comptage par interpolation est optimal à une constante près, quelle que soit la matrice admissible (C-504 à C-506, audit accepté avec réserves, niveau 3). La décision annoncée à la confrontation change bien : la route « Accélérer 3-SAT » ne cherchera plus de gain d'ordre en changeant la matrice ou le polynôme de ce schéma ; la suite se limite aux étiquettes partielles (C-510, ouverte) ou aux schémas hors modèle.",
      "limite": "Ligne « Accélérer 3-SAT » : la cause du √log n est démontrée pour la voie par interpolation dans son modèle (écart-type binomial, étiquettes peuplées). La garantie polynomiale reste hors d'atteinte ; l'ordre de l'exposant général est inchangé. Reste ouvert : des horaires qui ne peuplent pas toutes les étiquettes (C-510), et les schémas hors modèle (contraction).",
      "critereArret": "Piste ouverte par la transformation T2 de la fiche 2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant. Arrêter si l'antériorité (annexe C de Dias 2026, sections 4 et 5 de Majdoddin 2026, exposés d'O'Donnell 2026 et de Kintali 2026) contient déjà l'encadrement du rang ; ou si la borne inférieure tombe à l'audit et qu'aucun autre mécanisme n'est nommé.",
      "parents": [
        57
      ],
      "liens": {
        "57": {
          "type": "methode",
          "libelle": "Lecture du compteur par interpolation du manuscrit d'octobre. Transformation T2 de la fiche 2026-12-07-blocage-accelerer-3-sat-l-ecart-type-qui-fixe-l-exposant : le nombre de mesures partagées est lu comme un minrang (codage d'index)."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0089-audit.md",
      "axe": "socle",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Niveau 3 pour les questions 1 et 2 (audit accepté avec réserves ; six réserves mineures consignées dans l'errata de la version 2), niveau 2 pour la question 3, rendue comme résultat partiel avec l'obligation ouverte C-510. Aucune cible Lean figée : niveau 4 exclu. Nouveauté sous réserve de quatre sources en PDF seulement, non lues. La route se poursuit sur la question des étiquettes partielles ou hors du modèle.",
      "depots": [
        "spec",
        "exploration-c",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "recherche-c",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 90,
      "titre": "Rang de produit des tenseurs de clause · deux clauses à trois littéraux s'écrivent-elles en moins de quatre termes sommables ?",
      "titreOfficiel": "Rang de produit des tenseurs de clause · deux clauses à trois littéraux s'écrivent-elles en moins de quatre termes sommables ?",
      "question": "CYC-0090 · Deux clauses à trois littéraux s'écrivent-elles en moins de quatre termes sommables ?",
      "resultat": "Obligation fermée : R(3, 2) = 4. Deux clauses sans variable commune dont l'une a trois littéraux ou plus exigent exactement quatre termes élémentaires (C-515), par deux preuves indépendantes, expérience indépendante, critique sans objection bloquante et audit au niveau 3. La décision annoncée à la confrontation a bien changé : la porte ouverte par la fiche de cadrage se ferme en largeur trois au niveau des paires disjointes (C-517 réfutée), le critère d'arrêt de la piste est atteint. Question de réorientation, non engagée : R(C₂ ⊗ C₂ ⊗ C₃) vaut-il 6 ? Une écriture en cinq termes réfuterait le doublement (C-518) et rouvrirait la largeur trois.",
      "limite": "Ligne « Recombiner les blocs SAT à états partagés » : la route reste arrêtée. La transformation « tenseur de clause et rang de stabilisateur » donne un gain publié en largeur deux et aucun gain par paires disjointes en largeur trois ; restent ouverts les groupes de trois clauses ou plus (5 ≤ R(3, 3) ≤ 8) et l'hypothèse de doublement (C-518).",
      "critereArret": "Arrêter si la littérature couvre déjà R(3,2), ou si R(3,2) = 4 est établi et qu'aucun regroupement plus grand n'a de mécanisme nommé ; réexaminer si R(3,2) ≤ 3.",
      "parents": [
        2
      ],
      "liens": {
        "2": {
          "type": "methode",
          "libelle": "inclusion-exclusion sur clauses mixtes (fiche 17), relue comme décomposition de rang deux d'un tenseur de clause ; transformation de la fiche 2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct"
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0090.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Résultat local validé au niveau 3 par l'audit (recommandation : poursuivre). Texte validé : la démonstration déposée complétée par les corrections de la version corrigée non figée laboratoire/05_PROOFS/DRAFTS/CYC-0090-v2.md (SHA-256 95bc0fdfe338eff706e9ac53e04d071ff8ac7a9bd74eeaee03421974c3956b68) et la réponse de l'auteur laboratoire/05_PROOFS/CRITICISM/CYC-0090-reponse.md (SHA-256 bda999063f00b8493759ec07a6dd7e5e8c279081ed9d56fe675d00cb53bd3959) ; l'objection O1 est consignée comme correction mineure, la seconde preuve de la version déposée établissant déjà le résultat. Piste arrêtée selon son critère : R(3, 2) = 4, aucun mécanisme nommé pour un regroupement plus grand. Affirmations C-515 à C-518.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-c",
        "exploration-a",
        "exploration-b",
        "recherche-c",
        "confrontation",
        "demonstration",
        "experience",
        "source-lean",
        "journal-lean",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 91,
      "titre": "Degré de réfutation modulo p · le degré du Nullstellensatz de la 3-coloration des graphes de Mycielski généralisés croît-il sans borne sur 𝔽_p, pour une infinité de premiers p ?",
      "titreOfficiel": "Degré de réfutation modulo p · le degré du Nullstellensatz de la 3-coloration des graphes de Mycielski généralisés croît-il sans borne sur 𝔽_p, pour une infinité de premiers p ?",
      "question": "CYC-0091 · Le degré d'une réfutation du Nullstellensatz de la 3-coloration des graphes de Mycielski généralisés croît-il sans borne sur 𝔽_p, pour une infinité de premiers p ?",
      "resultat": "Critère de l'ouverture : issue (a) atteinte au sens strict (C-523 : P(G_{k,r}) n'est pas uniforme au sens de Krajíček 2000 ; C-526 réfutée, cause lemme manquant), issues (b) et (c) non atteintes ; T1 se ferme sur cette famille. Le cycle laisse un pont vers Tseitin démontré (C-519), un minorant de Tseitin linéaire en min(k, r), 𝔽₃ compris (C-520), des bornes et une structure de surface pour toute la famille (C-521), des témoins à maille impaire 9 (C-522) et la réduction exacte de la question 1 à L_𝒫(d) (C-525). Reste : question 1 ouverte ; conjecture C (C-527) avec deux témoins à g = 9 ; d^ℚ(G_{4,3}), d^{𝔽₃}(G_{4,3}) et d(G_{4,4}) non établis. Question de réorientation, non engagée et à décider avec l'auteur, sur la piste 1 (maille impaire) : G_{4,4} au degré 7 ; le lemme D_p par l'angle « dépendance finie » de la route des preuves ; G_{4,3} au degré 6 sur 𝔽₃.",
      "limite": "Ligne « Montrer qu'une réfutation est longue » : inchangée. Sur cette famille, les majorants sont linéaires en min(k, r) et les minorants restent constants (5, puis 7 sur deux témoins) ; le pont vers Tseitin ne donne qu'un majorant de la coloration.",
      "critereArret": "Piste ouverte par la transformation T1 de la fiche 2026-12-07-cadrage-t1-une-seule-structure-pour-toutes-les-tailles (une seule structure pour toutes les tailles : structures pseudofinies, critère d'Euler de Krajíček 2000), reprenant les solveurs exacts de CYC-0087. Arrêter T1 sur cette famille si (a) la famille n'entre dans aucun cadre uniforme publié ni dans une famille plus riche qui la contient, ou (c) une obstruction de comptage interdit toute structure d'Euler modulo p impair ; garder le théorème local et ne pas ouvrir l'étape Frege si (b) la croissance obtenue n'est que logarithmique ; réexaminer si Riis 2026 (section 11) ou une source publiée tranche le degré de cette famille.",
      "parents": [
        87
      ],
      "liens": {
        "87": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0087 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0091-audit.md",
      "axe": "sat",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Résultats locaux validés au niveau 3 par l'audit (recommandation : poursuivre ; SHA-256 93181753…5b30). Texte validé : la démonstration déposée complétée par la version corrigée non figée laboratoire/05_PROOFS/DRAFTS/CYC-0091-v2.md (SHA-256 eddc2c32e1f40ef98de30edd94d0284822382abc5a1d7260a538517788331e7b), la réponse laboratoire/05_PROOFS/CRITICISM/CYC-0091-reponse.md (SHA-256 b614184ba22835b32dacb8df4e28d9741a84cf9ee2dd9cca3139178eb95b59d5) et l'errata de la section 6 de l'audit ; certificat entier de degré 7 de G_{4,3} (expérience, sorties/cert_G43_Q_d7.txt). Corrections mineures, sans cycle de révision. Piste T1 close sur cette famille selon l'issue (a) de son critère, au sens strict (C-523, C-526) ; issues (b) et (c) non atteintes. Affirmations C-519 à C-527 ; C-501 portée au niveau 3 (version 2).",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-b",
        "exploration-a",
        "exploration-c",
        "recherche-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "source-lean",
        "journal-lean",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 92,
      "titre": "CLIQUE à négations limitées · comparaison à paramètres identiques entre A-380 et Kardeş",
      "titreOfficiel": "CLIQUE à négations limitées · comparaison à paramètres identiques entre A-380 et Kardeş",
      "question": "Quelle borne de taille donnent respectivement A-380 de pequalnp.com (unités L-clb-470 et L-clb-477) et le rapport TR26-354 de Gülce Kardeş pour le même problème de décision ?",
      "resultat": "Comparaison à triplets identiques obtenue, attribution révisée après transport de 394. Jalon de veille atteint.",
      "limite": "Circuits généraux : le déficit croît comme log log v ; le régime de déficit constant reste ouvert.",
      "critereArret": "Arrêter après avoir décidé les transports aux triplets communs, ou localisé leur première inégalité manquante, et borné la revendication de nouveauté.",
      "parents": [],
      "liens": {},
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0092.md",
      "axe": "socle",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "abandonner",
      "motifDecision": "Arrêt de cette comparaison au jalon demandé, résultats locaux et attributions conservés dans C-512 à C-514. Réexamen sur une preuve publique nouvelle ou un changement du déficit en régime borné.",
      "depots": [
        "spec",
        "exploration-c",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "recherche-c",
        "confrontation",
        "experience",
        "demonstration",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 93,
      "titre": "Horaires libres · le plancher du comptage par interpolation tient-il quand les étiquettes ne sont pas toutes peuplées ?",
      "titreOfficiel": "Horaires libres · le plancher du comptage par interpolation tient-il quand les étiquettes ne sont pas toutes peuplées ?",
      "question": "CYC-0093 · Horaires libres : le plancher du comptage par interpolation tient-il quand les étiquettes ne sont pas toutes peuplées ?",
      "resultat": "Obligation fermée à un facteur log log n près : sans exiger que toutes les étiquettes soient peuplées, le schéma par interpolation garde un plancher sur les formules expansives. Sans aucun théorème extérieur : n·(log log n)²/log n, constantes explicites (C-529, C-532). À partir d'un théorème publié cité (Arora 2008) : n·log log n/√log n (C-530, C-533). Majoration 4·n·(log log n)²/√log n pour toute formule (C-534). Audit accepté avec réserves, niveau 3. La décision annoncée à la confrontation change bien : la route « Accélérer 3-SAT » cesse de chercher un gain par le choix des horaires dans ce schéma ; la suite se tourne vers les schémas hors modèle, après un nouveau cadrage présenté à l'auteur.",
      "limite": "Ligne « Accélérer 3-SAT » : la seconde contrainte du blocage (étiquettes toutes peuplées) n'était pas nécessaire au plancher ; le nombre d'horaires distincts joue le rôle du nombre de points. La garantie polynomiale reste hors d'atteinte par ce schéma. Reste ouvert : l'écart d'un facteur log log n (C-537) et les schémas hors modèle (contraction, fusions à trois groupes).",
      "critereArret": "Piste ouverte par la transformation U1 de la fiche 2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points. Arrêter si la relecture sur la source montre que le théorème de structure cité ne s'applique pas à la distance de Hamming normalisée et qu'aucun autre mécanisme ne donne une borne en log N ; ou si la borne par moyenne tombe à l'audit.",
      "parents": [
        89,
        57
      ],
      "liens": {
        "89": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0089 à l’ouverture."
        },
        "57": {
          "type": "methode",
          "libelle": "Lecture du compteur par interpolation du manuscrit d'octobre (CYC-0057). Transformation U1 de la fiche 2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points : les horaires sont lus comme les points d'une métrique de type négatif, et un ensemble d'étiquettes sans arc comme deux parties éloignées."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0093-audit.md",
      "axe": "socle",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Niveau 3 (audit accepté avec réserves N1 à N4, aucune ne demande de nouvelle version ; errata à côté de la version 2). Démontré : la borne additive, la borne sans source par partition aléatoire, le plancher n·(log log n)²/log n sur les formules expansives, la majoration ; démontré à partir d'un théorème publié cité (Arora 2008) : le plancher n·log log n/√log n. Conditionnel à une prépublication (Chang 2024) et hors niveau : n·(log log n)^{3/2}/√log n. Niveau 4 exclu : aucune cible Lean figée. La piste se poursuit hors du schéma par interpolation.",
      "depots": [
        "spec",
        "exploration-c",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "recherche-c",
        "confrontation",
        "demonstration",
        "experience",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 94,
      "titre": "Degré formel au-delà de n · la borne d'étirement de VP ≠ VNP (OpenAI) tient-elle pour les circuits justes sur le cube de degré formel D > n, sur un corps de caractéristique fixe ?",
      "titreOfficiel": "Degré formel au-delà de n · la borne d'étirement de VP ≠ VNP (OpenAI) tient-elle pour les circuits justes sur le cube de degré formel D > n, sur un corps de caractéristique fixe ?",
      "question": "CYC-0094 · Degré formel au-delà de n : la borne d'étirement de VP ≠ VNP (OpenAI) tient-elle pour les circuits justes sur le cube de degré formel D > n, sur un corps de caractéristique fixe ?",
      "resultat": "Cible D = 2n et cible haute n^(1+ε) atteintes, au-delà de l'état initial ; décision annoncée à la confrontation tenue : seuil n non intrinsèque, série close, route en veille avec deux ingrédients nommés",
      "limite": "Lire une séparation algébrique sur les bits : le seuil n du cycle 88 n'était pas propre à la preuve ; il se relève jusqu'à n^(1+ε), ε < 2τ/3 ≤ 6,7·10^-8, seule la longueur chargée (l. 1074–1078) limite. Le degré formel non borné reste ouvert (C-498). Route en veille : réouverture si un traitement par lots à coût indépendant du degré formel, ou une réduction de degré bon marché sur le cube, apparaît.",
      "critereArret": "Une occurrence de n dans les §§ 3–9 qui ne se relâche pas au-delà de la fenêtre additive n + o(n^σ/log n), ou une ligne où le rejeu à arbres de D feuilles casse : on arrête, on inscrit la cause et la route passe en veille",
      "parents": [
        88
      ],
      "liens": {
        "88": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0088 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0094-audit.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Résultat local audité au niveau 3 (conforme avec réserves non bloquantes A1–A7) : la borne d'étirement d'OpenAI s'étend aux circuits justes sur le cube, à constantes dans F_p, de degré formel ≤ n^(1+ε), ε < 2τ/3, sous H1p, L et (E) ; trois explorations concordantes (idée de C retenue), 12 objections acceptées en v2, Lean pour la partie algébrique (pliage tronqué, lemme B, témoins), expérience exacte rejouée. Poursuivre : série close, route en veille avec deux ingrédients nommés.",
      "depots": [
        "spec",
        "exploration-c",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "recherche-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "source-lean",
        "journal-lean",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 95,
      "titre": "Schémas à produit de clauses · absorption à plusieurs lignes de mesure, et écart entre √n et n/√log n dans le modèle de Dias et Lima",
      "titreOfficiel": "Schémas à produit de clauses · absorption à plusieurs lignes de mesure, et écart entre √n et n/√log n dans le modèle de Dias et Lima",
      "question": "Avec le modèle défini plus bas : 1.",
      "resultat": "Dans le modèle publié des schémas à produit de clauses (Dias et Lima), coût de type produit : l'absorption à plusieurs lignes de mesure, que les auteurs disaient ouverte, est bornée par ⌊kR/(k − d)⌋ points (C-538) ; le plancher sur les formules expansives 𝓕(λ₀) passe de l'ordre √n à 2^{θ·n^{2/3}/29,1 − 1} (C-539), ce qui exclut la conception en √n envisagée par la source (C-540, C-545). Le schéma par horaires est un schéma statique du modèle, avec moins de lignes que le compte du manuscrit : les planchers des cycles 89 et 93 portent sur ce compte, pas sur le coût du modèle (C-542, C-546). Audit accepté avec réserves, niveau 3. La décision annoncée à la confrontation change bien : la route ne cherche plus de schéma en 2^{√n} dans ce modèle ; la question devient la valeur entre n^{2/3} et n/√log n (C-547).",
      "limite": "Ligne « Accélérer 3-SAT » : dans le modèle publié le plus large de la voie par interpolation, le coût sur les formules expansives est entre 2^{Ω(n^{2/3})} et 2^{O(n(log log n)²/√log n)}, type produit. La garantie polynomiale reste hors d'atteinte par cette voie. Reste ouvert : la valeur dans cet intervalle (C-547), le type programmation dynamique, la 3-CNF aléatoire de la source, et la voie par contraction.",
      "critereArret": "Piste ouverte par les transformations X1 et X2 de la fiche 2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n. Arrêter si l'antériorité contient déjà l'absorption à plusieurs lignes et un plancher général au-delà de racine de n ; ou si l'inégalité de chute de rang tombe à l'audit.",
      "parents": [
        93,
        89
      ],
      "liens": {
        "93": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0093 à l’ouverture."
        },
        "89": {
          "type": "methode",
          "libelle": "Minrang d'un graphe d'horaires et ensemble sans cycle (CYC-0089). Transformations X1 et X2 de la fiche 2026-12-09-blocage-hors-des-horaires-le-modele-general-n-a-qu-un-plancher-en-racine-de-n : les formes de remplacement sont lues comme une matrice de polynômes qui vaut l'identité en zéro (chute de rang, forme de Smith), et l'existence d'un schéma comme l'absence d'un certificat dual (codes de Reed–Solomon)."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0095-audit.md",
      "axe": "sat",
      "direction": "egalite",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Niveau 3 (audit accepté avec réserves N1 à N4, aucune ne touche une preuve ; errata à côté de la version 2). Démontré, pour le coût de type produit et sur 𝓕(λ₀) : l'absorption à plusieurs lignes, le plancher en n^{2/3} pour tout schéma à produit de clauses, les planchers par classe, la place du schéma par horaires dans le modèle ; petits cas certifiés par calcul exact. Question 5 au niveau 2 : obstacle nommé, intervalle ouvert entre n^{2/3} et n/√log n. Niveau 4 exclu : aucune cible Lean figée. La piste se poursuit sur cet intervalle ou sur la contraction, après un nouveau cadrage.",
      "depots": [
        "spec",
        "exploration-c",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "recherche-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 96,
      "titre": "Degré de décomposition tensorielle · le degré du Nullstellensatz des équations de décomposition en deux termes vaut-il 3d pour tout tenseur d'ordre d de rang > 2, et voit-il le rang limite ?",
      "titreOfficiel": "Degré de décomposition tensorielle · le degré du Nullstellensatz des équations de décomposition en deux termes vaut-il 3d pour tout tenseur d'ordre d de rang > 2, et voit-il le rang limite ?",
      "question": "CYC-0096 · Le degré du Nullstellensatz des équations de décomposition en deux termes vaut-il 3d pour tout tenseur d'ordre d de rang > 2, et voit-il le rang limite ?",
      "resultat": "Le critère d'arrêt de l'ouverture est atteint : D_F(T) = 3d est établi sur ℚ et sur F_p impair pour tous les témoins (W_d et S au même degré), et sur tout corps pour tout tenseur de rang > 2 ; la piste « le degré voit le rang limite » se ferme pour deux termes. Pièce : audit déposé du cycle.",
      "limite": "Ligne « Montrer qu'une réfutation est longue » : inchangée ; un degré constant en d ne donne aucune borne de longueur. La question (a) du cadrage T2 est close ; restent (b1) et (b2), la taille en caractéristique impaire.",
      "critereArret": "Piste ouverte par la transformation T2 de la fiche 2026-12-11-cadrage-t2-une-famille-difficile-pour-tous-les-crans (question (a) : degré du Nullstellensatz des décompositions tensorielles contre rang limite). Fermer la piste « le degré voit le rang limite » si D_F(T) = 3d est établi sur Q et sur F_p pour tous les témoins (W_d et S au même degré) ; garder le théorème et réorienter la route vers les questions (b1) et (b2) du cadrage (taille en caractéristique impaire). Poursuivre si le degré dépend du corps ou du tenseur. Réexaminer si une relecture publiée de Xie 2026 tranche.",
      "parents": [
        91
      ],
      "liens": {
        "91": {
          "type": "methode",
          "libelle": "solveur exact du Nullstellensatz modulo p et relèvement rationnel par restes chinois, adaptés aux équations multilinéaires de décomposition"
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0096-audit.md",
      "axe": "sat",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Théorème exact validé au niveau 3 (C-551 à C-557, relus par l'audit sur la v2 SHA-256 f6a28fd1…20a0 avec l'errata de l'audit) : D = 3d si car F ≠ 2, D = 2d si car F = 2, pour tout tenseur de rang > 2 ; le degré ne voit pas le rang limite. Le théorème 5.1 de Xie 2026 (sur ℂ) est reproduit sans import de caractéristique 0 ; seule l'extension de 3d à F₂ posée par l'énoncé figé est réfutée (C-558). Poursuivre la route des preuves vers les questions (b1) et (b2) du cadrage T2 (taille en caractéristique impaire) ; conjecture C-559 pour r ≥ 3 en réserve.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-c",
        "exploration-a",
        "exploration-b",
        "recherche-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "source-lean",
        "journal-lean",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 97,
      "titre": "Prolongement idempotent masqué · que voit une évaluation hors du cube, et quelle est l'erreur optimale à q évaluations en boîte noire ?",
      "titreOfficiel": "Prolongement idempotent masqué · que voit une évaluation hors du cube, et quelle est l'erreur optimale à q évaluations en boîte noire ?",
      "question": "CYC-0097 · Que voit une évaluation hors du cube d'un prolongement idempotent masqué, et quelle est l'erreur optimale à q évaluations en boîte noire ?",
      "resultat": "La décision annoncée à la confrontation est tenue : les deux résultats obtenus hors cycle sont confirmés par trois explorations, une démonstration, une critique sans objection bloquante et un audit avec rejeu exact ; ils entrent au registre dans leur rédaction auditée, et la piste se clôt comme outil local. Le cycle apporte en plus un invariant plus fin que la largeur, sa non-atteinte, et la valeur exacte de la restitution sous symétrie.",
      "limite": "Aucune ligne du tableau « Où la recherche bute » ne change. Le résultat précise la barrière d'algébrisation du côté idempotent : sans soustraction, un prolongement masqué n'amplifie rien en boîte noire. Il ne dit rien d'un vérificateur qui lit le circuit.",
      "critereArret": "Clore la piste comme outil local dès que les deux énoncés sont audités. La réexaminer si un semi-anneau idempotent donne plus d'indices distingués que la largeur additive, ou si une stratégie bat (N − C_q)/(2N − C_q) sous la symétrie des rails. Reclasser en résultat reproduit si l'antériorité montre les énoncés publiés tels quels.",
      "parents": [
        13
      ],
      "liens": {
        "13": {
          "type": "methode",
          "libelle": "limite de l'observation mot par mot, étendue par couplage au cas où une évaluation voit plusieurs témoins"
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0097-audit.md",
      "axe": "socle",
      "direction": "transversal",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Théorème local validé au niveau 3 (C-560 à C-569, relues par l'audit sur la version 2, SHA-256 a940d057…1cfa, avec les errata E1 et E2 de l'audit) : une évaluation du prolongement masqué dans un semi-anneau commutatif idempotent distingue au plus ν(S) ≤ β(S) ≤ log₂|S| indices et se simule par autant de requêtes ; l'erreur optimale de décision à q évaluations vaut (1 − κ_q)/(2 − κ_q), soit (N − C_q)/(2N − C_q) sous la symétrie des rails ; valeur exacte de la restitution sous symétrie ; région s ≥ c(1 − κ_q) ; identité et extraction pour 3-SAT. Trois énoncés réfutés (C-562, C-568, C-569). Niveau 4 exclu : aucune cible Lean figée. Antériorité non établie, aucun PDF ouvert. Comme annoncé à l'ouverture, la piste « prolongement idempotent en boîte noire » se clôt comme outil local et ne reçoit plus de cycle ; la recherche se poursuit sur l'objet manquant tel que reformulé par la passe du 11 décembre, hors du cadre de la boîte noire.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-c",
        "exploration-b",
        "exploration-a",
        "recherche-c",
        "confrontation",
        "experience",
        "demonstration",
        "source-lean",
        "journal-lean",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 98,
      "titre": "Degré du principe du rang sur F_p · le degré du Nullstellensatz de XY = I_{n+1} à variables libres sur F_p chute-t-il sous 2(n+1) exactement quand p ≤ n, et comment croît-il à p fixé ?",
      "titreOfficiel": "Degré du principe du rang sur F_p · le degré du Nullstellensatz de XY = I_{n+1} à variables libres sur F_p chute-t-il sous 2(n+1) exactement quand p ≤ n, et comment croît-il à p fixé ?",
      "question": "CYC-0098 · Le degré du Nullstellensatz de XY = I_{n+1} sur 𝔽_p chute-t-il sous 2(n + 1) exactement quand p ≤ n, et comment croît-il à p fixé ?",
      "resultat": "Le critère d'arrêt de l'ouverture est presque atteint : la frontière exacte du degré du principe du rang est p > n, et la chute pour p ≤ n est démontrée sauf aux n + 1 = m·p^T, où elle est vérifiée en trois points (conjecture C1). Pièce : depot:CYC-0098/audit.",
      "limite": "Ligne « Montrer qu'une réfutation est longue » : inchangée ; un degré linéaire en n ne donne qu'une taille exponentielle en n pour le calcul polynomial, déjà connue par Galesi 2023. La question Q-b2 du cadrage T2 (b) est presque close ; restent C1 aux n + 1 = m·p^T et la taille (b1).",
      "critereArret": "Piste ouverte par la question Q-b2 de la fiche fiches/2026-12-15-cadrage-t2b-la-taille-du-principe-du-rang-hors-de-f2.md. Arrêt ou réexamen si la table exacte (n ≤ 5 sur F_3) et une preuve de chaque sens de la frontière « p ≤ n » sont obtenues, ou si le calcul ne dépasse pas n = 4 et qu'aucune preuve générale n'aboutit.",
      "parents": [
        96,
        91
      ],
      "liens": {
        "96": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0096 à l’ouverture."
        },
        "91": {
          "type": "methode",
          "libelle": "relèvement rationnel par restes chinois et vérificateur exact de certificats du Nullstellensatz, appliqués à XY = I_{n+1}"
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/05_PROOFS/CRITICISM/CYC-0098-audit.md",
      "axe": "sat",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "poursuivre",
      "motifDecision": "Théorème validé au niveau 3 (C-570 à C-575, relus par l'audit sur la v2 SHA-256 9e7c9d61…e1e3 avec les errata E1 et E2) : D = 2(n + 1) sur ℚ et pour p > n ; chute D_p(n) ≤ 2·tête_p(n + 1) pour p ≤ n hors des n + 1 = m·p^T (retenue de Lucas) ; encadrement à p fixé ; table exacte n ≤ 6 et D₂(7) = 10. Q-b2 reçoit une réponse partielle : la chute aux trous reste la conjecture C1 (C-576), vérifiée en (2, 3), (3, 5), (2, 7), plus petit cas ouvert (3, 8). Poursuivre la route des preuves : C1 en (3, 8), lecture de Beame et Riis 1998 pour la nouveauté de la retenue, puis la taille (b1).",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-c",
        "exploration-b",
        "recherche-c",
        "confrontation",
        "demonstration",
        "experience",
        "critique",
        "source-lean",
        "journal-lean",
        "formalisation",
        "audit"
      ]
    },
    {
      "id": 99,
      "titre": "Quelles négations peut-on effacer malgré le partage ?",
      "titreOfficiel": "Permissions de SAT · quelles justifications communes des lectures négatives suffisent à simuler un DAG par un circuit monotone ?",
      "question": "Quand quelques valeurs d’un même témoin justifient plusieurs lectures négatives, combien de portes monotones suffisent pour décider SAT ?",
      "resultat": "Une copie du circuit par couleur du graphe des conflits suffit. Justifier ensemble les négations marquées d’une trace par t coordonnées donne au plus 2^t binom(n,t) couleurs.",
      "limite": "Sur 3-XOR-SAT, une justification par lecture ou un contrôle limité aux deux fils des ET échoue. Pour 3-SAT général, aucune borne suffisante sur le nombre de couleurs n’est établie.",
      "critereArret": "Arrêt après preuve quantifiée et test affine ou dès réfutation de la simulation. Aucune relance par variation des paramètres.",
      "parents": [],
      "liens": {},
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/campagne-2026-12-19/retour-astra-3.md",
      "axe": "circuits",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "abandonner",
      "motifDecision": "Arrêt de la généralisation locale sur le contre-exemple affine C-582@1. Conserver la simulation C-580@1 et ses limites C-581@1, C-583@1, C-584@1. Aucun nouveau cycle.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-c",
        "exploration-a",
        "exploration-b",
        "recherche-c",
        "confrontation",
        "experience",
        "demonstration",
        "formalisation",
        "critique",
        "audit"
      ]
    },
    {
      "id": 100,
      "titre": "Demi-clique · que conservent les partitions ordonnées à coût borné sur les graphes incomparables ?",
      "titreOfficiel": "Demi-clique · que conservent les partitions ordonnées à coût borné sur les graphes incomparables ?",
      "question": "Quelles contraintes cette transformation impose-t-elle entre graphes incomparables ?",
      "resultat": "La compression donne une contrainte commune aux deux familles. Le critère de séparation échoue. Arrêt après obstruction générale, sans nouveau cycle.",
      "limite": "Bornes de circuits booléens. Aucun gain d’ordre du déficit, toujours Θ(log log v). Reste à exclure tout exposant polynomial pour une famille NP sans restriction de NON.",
      "critereArret": "Question nouvelle de représentation. Arrêt après obstruction générale au critère explicite ou première lacune. Seuls une telle obstruction ou un changement d’ordre du déficit justifient examen.",
      "parents": [
        92
      ],
      "liens": {
        "92": {
          "type": "suite",
          "libelle": "La direction a déclaré la poursuite de CYC-0092 à l’ouverture."
        }
      },
      "filiationDocumentee": true,
      "source": "laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0100.md",
      "axe": "socle",
      "direction": "separation",
      "niveau": 3,
      "phase": 8,
      "clos": true,
      "decision": "abandonner",
      "motifDecision": "Arrêt du seul critère de comptage. Conserver la compression avec la réponse auditée et la variante entière. Réexaminer si une contrainte globale sur une fibre résiste au contrôle facile. Aucune suite engagée.",
      "depots": [
        "spec",
        "litterature",
        "carte",
        "exploration-a",
        "exploration-b",
        "exploration-c",
        "recherche-c",
        "confrontation",
        "experience",
        "demonstration",
        "critique",
        "formalisation",
        "audit"
      ]
    }
  ],
  "actualise": "2026-12-19"
};
