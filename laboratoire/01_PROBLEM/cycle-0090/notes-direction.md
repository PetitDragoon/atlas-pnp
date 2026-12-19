# CYC-0090 · Notes de la direction (transmises à aucun explorateur)

## Origine

Route « Recombiner les blocs SAT à états partagés ». Fiche de cadrage : [blocage de la route](../../../fiches/2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct.md), transformation « tenseur de clause et rang de stabilisateur ». Antériorité au 7 décembre 2026 : le cas binaire est publié (Laakkonen 2022b, éq. 6.32 à 6.35 ; Koch 2023) ; le cas ternaire n'est couvert par aucune des trois sources lues (Laakkonen 2022b, Koch 2023 en partie, Codsi 2022).

## Déclaration de piste

`pilotage.py piste CYC-0090 --nouvelle --direction egalite --portee locale --methode-de CYC-0002 "inclusion-exclusion sur clauses mixtes (fiche 17), relue comme décomposition de rang deux d'un tenseur de clause ; transformation de la fiche 2026-12-06-blocage-recombiner-les-blocs-ecart-avec-le-direct" --critere-arret "Arrêter si la littérature couvre déjà R(3,2), ou si R(3,2) = 4 est établi et qu'aucun regroupement plus grand n'a de mécanisme nommé ; réexaminer si R(3,2) ≤ 3."`

## Méthodes pressenties (hors énoncé ; A les reçoit par la littérature, B par la carte)

1. **Espace symétrique.** C₃^{⊗2} est dans le carré symétrique de l'espace engendré par 1 et d. Calcul à la main du lead, non relu : les seuls termes élémentaires de ce carré symétrique sont 1 ⊗ 1 et d ⊗ d. Une écriture à trois termes devrait donc sortir de cet espace.
2. **Lien avec CCZ.** C₃ = ½(1 + (−1)^d), et (−1)^d est l'état CCZ à translation près. Étendue de stabilisateur de CCZ : 16/9, multiplicative jusqu'à trois qubits (Bravyi 2019) ; elle ne borne que le rang approché.
3. **Passage par les étoiles.** C₃(x, y, z) = Σ_a (−1)^a (1 − xa)(1 − ya)(1 − za) : trois tenseurs de clause binaire partageant une variable. La décomposition publiée de trois étoiles coûte cinq termes : pas de gain par cette voie.
4. **Recherche automatique.** Recuit simulé sur les états stabilisateurs (Bravyi 2016, annexe A) ; test d'annulation de paires de termes (Laakkonen 2022b, § 6.2.2). Elles donnent des majorations, jamais des minorations.
5. **Recherche exhaustive.** Il y a 315 057 600 états stabilisateurs sur six qubits (2⁶ · 3 · 5 · 9 · 17 · 33 · 65) ; bien moins de termes réels. Réduire par le groupe des applications affines qui fixent 0 sur chaque bloc et par l'échange des blocs. Programme à écrire par le laboratoire ; aucun code tiers exécuté.
6. **Bornes inférieures de rang.** Peleg 2022, Lovitz 2022 : linéaires seulement, mais leurs techniques peuvent trancher un petit cas.
7. **Risques.** Confondre rang exact et rang approché ; oublier les phases i^ℓ ; annoncer une minoration à partir d'un recuit qui échoue ; sous SETH, aucun (2 − ε)^m pour le #SAT de largeur non bornée (Jain 2026), donc un gain n'est attendu qu'à largeur bornée.

## Plafond et priorité

Neuf appels (bibliothécaire, C, A, B, seconde recherche, démonstration et expérience, critique, formalisation, audit), soit 1,1 à 1,2 million de tokens d'après CYC-0080. Motif : question finie, réponse reconnaissable. Niveau visé : 3 ; niveau 4 si la réponse est une identité courte.

## Accord

Cycle ouvert le 7 décembre 2026 sur accord direct de l'auteur du carnet (« Oui, ouvre le cycle »), après lecture des mémoires Laakkonen 2022b et Codsi 2022.
