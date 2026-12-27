import VivianHighIncidenceDescent
namespace VivianPortFlow
open Finset SimpleGraph TheoremC
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

noncomputable def crossInc (G : SimpleGraph V) (H L : Finset V) : ℕ :=
  ∑v∈H,degIn G L v

theorem crossInc_comm (G : SimpleGraph V) (H L : Finset V) : crossInc G H L=crossInc G L H := by
  classical
  unfold crossInc degIn
  calc
    _ = ∑a∈H,∑b∈L,if G.Adj a b then 1 else 0 := by
      apply Finset.sum_congr rfl
      intro a ha
      exact Finset.natCast_card_filter (R:=ℕ) _ _
    _ = ∑b∈L,∑a∈H,if G.Adj a b then 1 else 0 := Finset.sum_comm
    _ = ∑b∈L,∑a∈H,if G.Adj b a then 1 else 0 := by
      apply Finset.sum_congr rfl
      intro b hb
      apply Finset.sum_congr rfl
      intro a ha
      simp only [G.adj_comm a b]
    _ = _ := by
      apply Finset.sum_congr rfl
      intro b hb
      exact Finset.sum_boole (R:=ℕ) _ _

theorem crossInc_erase_left (G : SimpleGraph V) (H L : Finset V) {v : V} (hv : v∈H) :
    crossInc G (H.erase v) L+degIn G L v=crossInc G H L := by
  unfold crossInc
  exact Finset.sum_erase_add _ _ hv

/-- Every physical high-to-low incidence relation in a minimum
counterexample is (4,1)-peelable if the low side has cross-degree at
most three. The bound holds on every pair of subsets, not just globally. -/
theorem minimum_incidence_peeling_bound (G : SimpleGraph V)
    (hNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))
    (hMin : ∀n : Nat,0<n→n<Fintype.card V→∀J : SimpleGraph (Fin n),
      (∀v,3≤J.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen J (2^k))
    (H L : Finset V) (hsep : Disjoint H L)
    (hmax : ∀v∈L,degIn G H v≤3) :
    crossInc G H L≤4*H.card+L.card := by
  classical
  let P := fun n : ℕ=>∀ H L : Finset V,H.card+L.card=n→Disjoint H L→
    (∀v∈L,degIn G H v≤3)→crossInc G H L≤4*H.card+L.card
  have hp : ∀n,P n := by
    intro n
    induction n using Nat.strong_induction_on with
    | ind n ih =>
      intro H L hn hsep hmax
      by_cases hH : H.Nonempty
      · by_cases hL : L.Nonempty
        · have hsmall : H.card<Fintype.card V := by
            obtain ⟨b,hb⟩ := hL
            have hproper : H⊂(Finset.univ : Finset V) := by
              apply Finset.ssubset_iff_subset_ne.mpr
              refine ⟨Finset.subset_univ _,?_⟩
              intro he
              exact Finset.disjoint_left.mp hsep (he.symm ▸ Finset.mem_univ b) hb
            simpa using Finset.card_lt_card hproper
          by_cases hlow : ∃v∈H,degIn G L v≤4
          · obtain ⟨a,ha,hda⟩ := hlow
            have hc := Finset.card_erase_of_mem ha
            have hn' : (H.erase a).card+L.card<n := by
              have := Finset.card_pos.mpr hH
              omega
            have hrest := ih _ hn' (H.erase a) L rfl
              (hsep.mono_left (Finset.erase_subset _ _))
              (fun v hv=>(degIn_mono G (Finset.erase_subset _ _) v).trans (hmax v hv))
            have he := crossInc_erase_left G H L ha
            omega
          · push Not at hlow
            have hl : ∃v∈L,degIn G H v≤1 := by
              by_contra h
              push Not at h
              exact minimum_forbids_five_three_shore G H L hsep hH hsmall
                (fun v hv=>by have := hlow v hv;omega)
                (fun v hv=>⟨by have := h v hv;omega,hmax v hv⟩) hNo hMin
            obtain ⟨b,hb,hdb⟩ := hl
            have hc := Finset.card_erase_of_mem hb
            have hn' : H.card+(L.erase b).card<n := by
              have := Finset.card_pos.mpr hL
              omega
            have hrest := ih _ hn' H (L.erase b) rfl
              (hsep.mono_right (Finset.erase_subset _ _))
              (fun v hv=>hmax v (Finset.mem_of_mem_erase hv))
            have he := crossInc_erase_left G L H hb
            rw [crossInc_comm G (L.erase b) H,crossInc_comm G L H] at he
            omega
        · rw [Finset.not_nonempty_iff_eq_empty.mp hL]
          rw [crossInc_comm]
          simp [crossInc]
      · rw [Finset.not_nonempty_iff_eq_empty.mp hH]
        simp [crossInc]
  exact hp _ H L rfl hsep hmax

#print axioms minimum_incidence_peeling_bound
end VivianPortFlow
