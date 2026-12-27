import VivianTripleThinning
namespace VivianPortFlow
open Finset SimpleGraph TheoremC
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {A B V : Type*} [Fintype A] [Fintype B] [Fintype V]

/-- A minimum counterexample cannot contain any incidence system satisfying
the physical pair-thinning criterion. The doubled cycle survives every
choice because each middle is used for just one compressed edge. -/
theorem minimum_forces_capacity_deficiency (G : SimpleGraph V) (f : A↪V) (g : B↪V)
    (hsep : ∀a b,f a≠g b) (R : A→B→Prop)
    (hR : ∀a b,R a b→G.Adj (f a) (g b))
    (hmid : ∀b,2≤middleInc R b∧middleInc R b≤3)
    (hdeg : ∀a,3≤branchInc R a)
    (hpos : 0<Fintype.card A) (hsmall : Fintype.card A<Fintype.card V)
    (hNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))
    (hMin : ∀n : Nat,0<n→n<Fintype.card V→∀J : SimpleGraph (Fin n),
      (∀v,3≤J.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen J (2^k)) :
    ∃s : Finset {b : B // middleInc R b=3},
      (∑a∈tripleNeighborhood R s,(branchInc R a-3))<s.card := by
  classical
  by_contra h
  push Not at h
  obtain ⟨R',hSub,hpair,hd⟩ := triple_thinning_of_hall R hmid hdeg h
  exact minimum_forbids_pair_system G f g hsep R' (fun a b hh=>hR a b (hSub a b hh))
    hpair hd hpos hsmall hNo hMin

theorem tripleInc_le_branchInc (R : A→B→Prop) (a : A) :
    tripleInc R a≤branchInc R a :=
  Finset.card_le_card (fun _ hb=>Finset.mem_filter.mpr ⟨Finset.mem_univ _,(Finset.mem_filter.mp hb).2.1⟩)

/-- The failed capacity condition localizes a genuine dense triple
incidence pocket; its branch-side average total degree is below 4.5.
No averaging over the entire graph is needed. -/
theorem deficient_neighborhood_degree_bound (R : A→B→Prop)
    (hdeg : ∀a,3≤branchInc R a)
    (s : Finset {b : B // middleInc R b=3})
    (hdef : (∑a∈tripleNeighborhood R s,(branchInc R a-3))<s.card) :
    2*(∑a∈tripleNeighborhood R s,branchInc R a) <
      9*(tripleNeighborhood R s).card := by
  let T := tripleNeighborhood R s
  have hcount := triple_incidence_count R s
  have ht : (∑a∈T,tripleInc R a)≤∑a∈T,branchInc R a :=
    Finset.sum_le_sum (fun a _=>tripleInc_le_branchInc R a)
  have hsum : (∑a∈T,(branchInc R a-3))+3*T.card=∑a∈T,branchInc R a := by
    calc _ = ∑a∈T,(branchInc R a-3)+∑_a∈T,3 := by simp [Nat.mul_comm]
      _ = ∑a∈T,((branchInc R a-3)+3) := (Finset.sum_add_distrib).symm
      _ = _ := Finset.sum_congr rfl (fun a _=>Nat.sub_add_cancel (hdeg a))
  change (∑a∈T,(branchInc R a-3))<s.card at hdef
  change 3*s.card≤∑a∈T,tripleInc R a at hcount
  change 2*(∑a∈T,branchInc R a)<9*T.card
  omega

/-- For branch minimum degree four, the localized neighborhood of every
failed capacity budget contains a strict majority of degree-four branches.
Thus degree five and higher alone cannot sustain the carrier. -/
theorem deficient_neighborhood_majority_four (R : A→B→Prop)
    (hdeg : ∀a,4≤branchInc R a)
    (s : Finset {b : B // middleInc R b=3})
    (hdef : (∑a∈tripleNeighborhood R s,(branchInc R a-3))<s.card) :
    (tripleNeighborhood R s).card <
      2*((tripleNeighborhood R s).filter (fun a=>branchInc R a=4)).card := by
  classical
  let T := tripleNeighborhood R s
  let X := T.filter (fun a=>branchInc R a=4)
  let Y := T.filter (fun a=>branchInc R a≠4)
  have h := deficient_neighborhood_degree_bound R (fun a=>(by have := hdeg a;omega)) s hdef
  have hsum : 4*T.card+Y.card≤∑a∈T,branchInc R a := by
    calc
      _ = ∑a∈T,(4+if branchInc R a≠4 then 1 else 0) := by
        rw [Finset.sum_add_distrib,Finset.sum_boole (R:=ℕ)]
        simp [Y,Nat.mul_comm]
      _ ≤ _ := Finset.sum_le_sum (fun a _=>by split_ifs <;> have := hdeg a <;> omega)
  have hpart : X.card+Y.card=T.card := Finset.card_filter_add_card_filter_not (s:=T) (p:=fun a=>branchInc R a=4)
  change 2*(∑a∈T,branchInc R a)<9*T.card at h
  change T.card<2*X.card
  omega

/-- Equivalent explicit high-degree exclusion, as a stand-alone result. -/
theorem minimum_forbids_five_three_incidence (G : SimpleGraph V) (f : A↪V) (g : B↪V)
    (hsep : ∀a b,f a≠g b) (R : A→B→Prop)
    (hR : ∀a b,R a b→G.Adj (f a) (g b))
    (hmid : ∀b,2≤middleInc R b∧middleInc R b≤3)
    (hdeg : ∀a,5≤branchInc R a)
    (hpos : 0<Fintype.card A) (hsmall : Fintype.card A<Fintype.card V)
    (hNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))
    (hMin : ∀n : Nat,0<n→n<Fintype.card V→∀J : SimpleGraph (Fin n),
      (∀v,3≤J.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen J (2^k)) : False := by
  obtain ⟨R',hSub,hpair,hd⟩ := triple_thinning_five R hmid hdeg
  exact minimum_forbids_pair_system G f g hsep R' (fun a b hh=>hR a b (hSub a b hh))
    hpair hd hpos hsmall hNo hMin

#print axioms minimum_forces_capacity_deficiency
#print axioms deficient_neighborhood_majority_four
#print axioms minimum_forbids_five_three_incidence
end VivianPortFlow

namespace VivianPortFlow
open Finset SimpleGraph TheoremC
open scoped Classical BigOperators
variable {A B V : Type*} [Fintype A] [Fintype B] [Fintype V]

/-- The deficit pocket has a strict combined excess-degree and external
incidence budget: twice excess over degree four plus the number of edges
from its branch vertices to all middles not in the deficient subset is
strictly below the number of its branch vertices. -/
theorem deficient_neighborhood_boundary (R : A→B→Prop)
    (hdeg : ∀a,4≤branchInc R a)
    (s : Finset {b : B // middleInc R b=3})
    (hdef : (∑a∈tripleNeighborhood R s,(branchInc R a-3))<s.card) :
    2*(∑a∈tripleNeighborhood R s,(branchInc R a-4)) +
      ((∑a∈tripleNeighborhood R s,branchInc R a)-3*s.card) <
      (tripleNeighborhood R s).card := by
  let T := tripleNeighborhood R s
  have hcount := triple_incidence_count R s
  have ht : (∑a∈T,tripleInc R a)≤∑a∈T,branchInc R a :=
    Finset.sum_le_sum (fun a _=>tripleInc_le_branchInc R a)
  have hsum3 : (∑a∈T,(branchInc R a-3))+3*T.card=∑a∈T,branchInc R a := by
    calc _ = ∑a∈T,(branchInc R a-3)+∑_a∈T,3 := by simp [Nat.mul_comm]
      _ = ∑a∈T,((branchInc R a-3)+3) := (Finset.sum_add_distrib).symm
      _ = _ := Finset.sum_congr rfl (fun a _=>Nat.sub_add_cancel (by have := hdeg a;omega))
  have hsum4 : (∑a∈T,(branchInc R a-4))+4*T.card=∑a∈T,branchInc R a := by
    calc _ = ∑a∈T,(branchInc R a-4)+∑_a∈T,4 := by simp [Nat.mul_comm]
      _ = ∑a∈T,((branchInc R a-4)+4) := (Finset.sum_add_distrib).symm
      _ = _ := Finset.sum_congr rfl (fun a _=>Nat.sub_add_cancel (hdeg a))
  change (∑a∈T,(branchInc R a-3))<s.card at hdef
  change 3*s.card≤∑a∈T,tripleInc R a at hcount
  change 2*(∑a∈T,(branchInc R a-4))+((∑a∈T,branchInc R a)-3*s.card)<T.card
  omega

section ActualGraph
variable [DecidableEq V]

theorem adjacent_subtype_count (G : SimpleGraph V) (W : Finset V) (v : V) :
    (Finset.univ.filter (fun w:W=>G.Adj v w.val)).card = degIn G W v := by
  classical
  unfold degIn
  apply Finset.card_bij (fun w _=>w.val)
  · intro w hw
    exact Finset.mem_filter.mpr ⟨w.property,(Finset.mem_filter.mp hw).2⟩
  · intro w hw w' hw' h
    exact Subtype.ext h
  · intro x hx
    exact ⟨⟨x,(Finset.mem_filter.mp hx).1⟩,Finset.mem_filter.mpr ⟨Finset.mem_univ _,(Finset.mem_filter.mp hx).2⟩,rfl⟩

/-- Fully physical high-side and low-side set form, restricting edges to the
actual cross-incidences. Extra edges in either side or outside are harmless. -/
theorem minimum_forbids_five_three_shore (G : SimpleGraph V) (H L : Finset V)
    (hsep : Disjoint H L) (hH : H.Nonempty)
    (hsmall : H.card<Fintype.card V)
    (hHdeg : ∀v∈H,5≤degIn G L v)
    (hLdeg : ∀v∈L,2≤degIn G H v∧degIn G H v≤3)
    (hNo : ¬∃k : Nat,2≤k∧HasSimpleCycleOfLen G (2^k))
    (hMin : ∀n : Nat,0<n→n<Fintype.card V→∀J : SimpleGraph (Fin n),
      (∀v,3≤J.degree v)→∃k : Nat,2≤k∧HasSimpleCycleOfLen J (2^k)) : False := by
  let R : H→L→Prop := fun a b=>G.Adj a.val b.val
  have hsep' : ∀a:H,∀b:L,a.val≠b.val := by
    intro a b h
    exact Finset.disjoint_left.mp hsep a.property (h ▸ b.property)
  have hdeg : ∀a:H,5≤branchInc R a := by
    intro a
    have hh := adjacent_subtype_count G L a.val
    unfold branchInc
    rw [hh]
    exact hHdeg a.val a.property
  have hmid : ∀b:L,2≤middleInc R b∧middleInc R b≤3 := by
    intro b
    have he : middleInc R b=degIn G H b.val := by
      unfold middleInc
      rw [←adjacent_subtype_count G H b.val]
      congr 1
      ext a
      simp [R,adj_comm]
    rw [he]
    exact hLdeg b.val b.property
  exact minimum_forbids_five_three_incidence G
    ⟨Subtype.val,Subtype.val_injective⟩ ⟨Subtype.val,Subtype.val_injective⟩
    hsep' R (fun _ _ h=>h) hmid hdeg (by simpa using Finset.card_pos.mpr hH)
    (by simpa using hsmall) hNo hMin

end ActualGraph
#print axioms deficient_neighborhood_boundary
#print axioms minimum_forbids_five_three_shore
end VivianPortFlow
