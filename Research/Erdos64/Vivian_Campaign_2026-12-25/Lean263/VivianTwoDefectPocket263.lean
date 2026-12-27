import VivianPocketDescent263
namespace Vivian263
open Finset SimpleGraph Vivian262
open scoped Classical BigOperators
set_option maxRecDepth 12000
set_option maxHeartbeats 3000000
variable {V : Type*} [Fintype V] [DecidableEq V]

theorem dIn_erase (G : SimpleGraph V) (X : Finset V) {a : V} (ha : a∈X) (v : V) :
    dIn G (X.erase a) v=dIn G X v-(if G.Adj v a then 1 else 0) := by
  classical
  unfold dIn
  have he : (X.erase a).filter (fun x=>G.Adj v x)=(X.filter (fun x=>G.Adj v x)).erase a := by
    ext x
    simp only [Finset.mem_filter,Finset.mem_erase]
    tauto
  rw [he]
  by_cases h:G.Adj v a
  · rw [Finset.card_erase_of_mem (Finset.mem_filter.mpr ⟨ha,h⟩)]
    simp [h]
  · have hn : a∉X.filter (fun x=>G.Adj v x) := fun h'=>h (Finset.mem_filter.mp h').2
    rw [Finset.erase_eq_of_notMem hn]
    simp [h]

theorem low_term_le_deficit (G : SimpleGraph V) (X : Finset V) {v : V} (hv : v∈X) :
    3-dIn G X v≤bDef G X :=
  Finset.single_le_sum (f:=fun u=>3-dIn G X u) (fun u _=>Nat.zero_le _) hv

/-- A deficit-two shore with a leaf can discard the leaf to produce
a deficit-at-most-one shore. The actual physical degree loss is
charged to at most one neighbor, not to a vertex-cut surrogate. -/
theorem leaf_prune_deficit (G : SimpleGraph V) (X : Finset V) {a : V} (ha : a∈X)
    (hb : bDef G X≤2) (hda : dIn G X a≤1) :
    (X.erase a).Nonempty∧bDef G (X.erase a)≤1 := by
  classical
  have hcharge := low_term_le_deficit G X ha
  have hpos : 0<dIn G X a := by omega
  obtain ⟨w,hw⟩ := Finset.card_pos.mp hpos
  obtain ⟨hw,hav⟩ := Finset.mem_filter.mp hw
  refine ⟨⟨w,Finset.mem_erase.mpr ⟨hav.ne.symm,hw⟩⟩,?_⟩
  have hOld : ∑v∈X.erase a,(3-dIn G X v)=0 := by
    have hs := Finset.sum_erase_add (s:=X) (f:=fun v=>3-dIn G X v) ha
    unfold bDef at hb
    omega
  have hd : ∀v∈X.erase a,3≤dIn G X v := by
    intro v hv
    have hh := Finset.single_le_sum (s:=X.erase a) (f:=fun w=>3-dIn G X w) (fun _ _=>Nat.zero_le _) hv
    omega
  have hsum : bDef G (X.erase a)≤(∑v∈X.erase a,if G.Adj v a then (1:Nat) else 0) := by
    unfold bDef
    apply Finset.sum_le_sum
    intro v hv
    rw [dIn_erase G X ha]
    have := hd v hv
    split_ifs <;> omega
  have he : (∑v∈X.erase a,if G.Adj v a then (1:Nat) else 0)=dIn G X a := by
    have hc : (X.erase a).filter (fun v=>G.Adj v a)=X.filter (fun v=>G.Adj a v) := by
      ext v
      simp only [Finset.mem_filter,Finset.mem_erase]
      exact ⟨fun ⟨⟨hne,hx⟩,hadj⟩=>⟨hx,hadj.symm⟩,fun ⟨hx,hadj⟩=>⟨⟨hadj.ne.symm,hx⟩,hadj.symm⟩⟩
    unfold dIn
    rw [Finset.sum_boole (R:=Nat),hc]
    rfl
  rw [he] at hsum
  exact hsum.trans hda

/-- Below the sharp doubling size, an actual minimal counterexample
can have a nonempty deficit-at-most-two induced set only if it has
exactly two bivalent vertices. In particular no leaf loophole. -/
theorem minimum_two_deficit_classification (G : SimpleGraph V) (X : Finset V)
    (hx : X.Nonempty) (hb : bDef G X≤2)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V))
    (hsize : 2*X.card-1<Fintype.card V) :
    (∀v∈X,2≤dIn G X v)∧bDef G X=2∧
      (X.filter (fun v=>dIn G X v=2)).card=2 := by
  classical
  have hmin2 : ∀v∈X,2≤dIn G X v := by
    intro v hv
    by_contra h
    obtain ⟨hn,hb'⟩ := leaf_prune_deficit G X hv hb (by omega)
    obtain ⟨n,hn0,hnB,J,hJ,hJNo⟩ := small_deficit_comparison G (X.erase v) hn hb' hNo
    have he := Finset.card_erase_of_mem hv
    exact hMin n hn0 (by omega) J hJ hJNo
  have hb2 : bDef G X=2 := by
    by_contra h
    obtain ⟨n,hn0,hnB,J,hJ,hJNo⟩ := small_deficit_comparison G X hx (by omega) hNo
    exact hMin n hn0 (by omega) J hJ hJNo
  refine ⟨hmin2,hb2,?_⟩
  have he : bDef G X=(X.filter (fun v=>dIn G X v=2)).card := by
    unfold bDef
    calc _ = ∑v∈X,if dIn G X v=2 then (1:Nat) else 0 := by
          apply Finset.sum_congr rfl
          intro v hv
          have := hmin2 v hv
          split_ifs <;> omega
      _ = _ := Finset.sum_boole (R:=Nat) _ _
  exact he.symm.trans hb2

/-- When there are at most two weak exterior labels and the
quadratic contact closure is below the comparison order, its
entire deficit is two distinct bivalent sites. -/
theorem minimum_two_weak_pocket (G : SimpleGraph V) (U : Finset V)
    (hU : U.Nonempty) (hd : ∀v,3≤G.degree v) (hNo : NoDyadic G)
    (hMin : NoSmaller (Fintype.card V))
    (hweak : (weakContacts G Finset.univ U).card≤2)
    (hsize : 2*(U.card+(Nat.choose U.card 2+4)/3)-1<Fintype.card V) :
    let X := U∪paid G Finset.univ U
    (weakContacts G Finset.univ U).card=2∧
    (∀v∈X,2≤dIn G X v)∧bDef G X=2∧(X.filter (fun v=>dIn G X v=2)).card=2 := by
  classical
  let X := U∪paid G Finset.univ U
  have h4 : ¬∃v : V,∃p : G.Walk v v,p.IsCycle∧p.length=4 := fun h=>hNo ⟨2,by decide,h⟩
  have hFull : ∀v∈U,3≤dIn G Finset.univ v := by
    intro v hv
    unfold dIn
    rw [←SimpleGraph.neighborFinset_eq_filter]
    exact hd v
  have hB := optimized_deficit_union G Finset.univ U (Finset.subset_univ _)
  have hzero : (∑v∈U,(3-dIn G Finset.univ v))=0 := by
    apply Finset.sum_eq_zero
    intro v hv
    have := hFull v hv
    omega
  rw [hzero,zero_add] at hB
  have hcharge := paid_weighted_size_bound G Finset.univ U h4
  have hxSize := Finset.card_union_le U (paid G Finset.univ U)
  have hPC : (paid G Finset.univ U).card≤(Nat.choose U.card 2+4)/3 := by omega
  have hh : 2*X.card-1<Fintype.card V := by
    change (U∪paid G Finset.univ U).card≤U.card+(paid G Finset.univ U).card at hxSize
    change 2*(U∪paid G Finset.univ U).card-1<Fintype.card V
    omega
  have hX : X.Nonempty := hU.mono Finset.subset_union_left
  have hResult := minimum_two_deficit_classification G X hX (hB.trans hweak) hNo hMin hh
  change bDef G X≤(weakContacts G Finset.univ U).card at hB
  exact ⟨by have := hResult.2.1;omega,hResult⟩

#print axioms leaf_prune_deficit
#print axioms minimum_two_deficit_classification
#print axioms minimum_two_weak_pocket
end Vivian263

namespace Vivian263
open Finset SimpleGraph Vivian262
open scoped Classical BigOperators
variable {V : Type*} [Fintype V] [DecidableEq V]

/-- The last order comparison in the principal modular end-block
argument. Once two physical deficit-one blocks have been obtained,
their overlap at at most one site suffices; no residue matching
hypothesis is needed at this stage. -/
theorem two_small_deficit_shores (G : SimpleGraph V) (X Y W : Finset V)
    (hx : X.Nonempty) (hy : Y.Nonempty) (hXW : X⊆W) (hYW : Y⊆W)
    (hinter : (X∩Y).card≤1) (hX : bDef G X≤1) (hY : bDef G Y≤1)
    (hNo : NoDyadic G) :
    ∃ n : Nat,0<n∧n≤W.card∧n≤2*min X.card Y.card-1∧
      ∃J : SimpleGraph (Fin n),(∀v,3≤J.degree v)∧NoDyadic J := by
  have hUnion := Finset.card_le_card (Finset.union_subset hXW hYW)
  have hAdd := Finset.card_union_add_card_inter X Y
  have hsum : X.card+Y.card≤W.card+1 := by omega
  by_cases h:X.card≤Y.card
  · obtain ⟨n,hn,hb,J,hJ,hJN⟩ := small_deficit_comparison G X hx hX hNo
    refine ⟨n,hn,by omega,by simpa [min_eq_left h] using hb,J,hJ,hJN⟩
  · obtain ⟨n,hn,hb,J,hJ,hJN⟩ := small_deficit_comparison G Y hy hY hNo
    refine ⟨n,hn,by omega,by simpa [min_eq_right (show Y.card≤X.card by omega)] using hb,J,hJ,hJN⟩

#print axioms two_small_deficit_shores
end Vivian263
