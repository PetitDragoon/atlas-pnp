import Std

namespace Cyc57.Fenetre

/-- Fenêtre fermée d'entiers naturels. Sa borne gauche est tronquée à zéro. -/
def dansFenetre (U B N : Nat) : Prop := U - B ≤ N ∧ N ≤ U

/-- Reconstruit le compte à partir du total précédent U et du résidu r modulo M. -/
def decode (U M r : Nat) : Nat := U - ((U - r) % M)

theorem reconstruction {U B M N : Nat}
    (hN : dansFenetre U B N) (hM : B < M) :
    decode U M (N % M) = N := by
  obtain ⟨bas, haut⟩ := hN
  have hgap : U - N < M := by omega
  have hdiv := Nat.mod_add_div N M
  have hdiff : U - N % M = (U - N) + M * (N / M) := by omega
  unfold decode
  rw [hdiff, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hgap]
  omega

theorem unicite {U B M X Y : Nat} (hX : dansFenetre U B X)
    (hY : dansFenetre U B Y) (hM : B < M) (hres : X % M = Y % M) :
    X = Y := by
  calc
    X = decode U M (X % M) := (reconstruction hX hM).symm
    _ = decode U M (Y % M) := congrArg (decode U M) hres
    _ = Y := reconstruction hY hM

theorem collision_aux_extremites {M : Nat} (positif : 0 < M) :
    dansFenetre M M 0 ∧ dansFenetre M M M ∧ 0 % M = M % M ∧ 0 ≠ M := by
  simp [dansFenetre, Nat.ne_of_lt positif]

/-- Chaque contrôle candidat conserve les C modèles et au plus les U survivants. -/
theorem fenetre_candidat {U C D B N : Nat} (total : U = C + D)
    (budget : D ≤ B) (conserve : C ≤ N) (filtre : N ≤ U) :
    dansFenetre U (min U B) N := by
  refine ⟨?_, filtre⟩
  rw [Nat.min_def]
  split <;> omega

/-- Sur une largeur positive, log₂(W) + 1 est la longueur binaire de W. -/
theorem reconstruction_binaire {U C D B N : Nat} (total : U = C + D)
    (budget : D ≤ B) (conserve : C ≤ N) (filtre : N ≤ U) :
    let M := 2 ^ ((min U B).log2 + 1)
    decode U M (N % M) = N :=
  reconstruction (fenetre_candidat total budget conserve filtre) Nat.lt_log2_self

theorem largeur_nulle {U B N : Nat} (hN : dansFenetre U (min U B) N)
    (nulle : min U B = 0) : N = U := by
  obtain ⟨bas, haut⟩ := hN
  omega

theorem arret_zero {U C D : Nat} (total : U = C + D) (nul : U = 0) :
    C = 0 := by omega

theorem arret_positif {U C D B : Nat} (total : U = C + D)
    (budget : D ≤ B) (seuil : B < U) : 0 < C := by omega

/-- Dans la branche qui continue, le représentant canonique donne le compte entier. -/
theorem residu_direct {U N : Nat} (filtre : N ≤ U) :
    N % 2 ^ (U.log2 + 1) = N :=
  Nat.mod_eq_of_lt (Nat.lt_of_le_of_lt filtre Nat.lt_log2_self)

end Cyc57.Fenetre

#print axioms Cyc57.Fenetre.reconstruction
#print axioms Cyc57.Fenetre.unicite
#print axioms Cyc57.Fenetre.collision_aux_extremites
#print axioms Cyc57.Fenetre.fenetre_candidat
#print axioms Cyc57.Fenetre.reconstruction_binaire
#print axioms Cyc57.Fenetre.largeur_nulle
#print axioms Cyc57.Fenetre.arret_zero
#print axioms Cyc57.Fenetre.arret_positif
#print axioms Cyc57.Fenetre.residu_direct
