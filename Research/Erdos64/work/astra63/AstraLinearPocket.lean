import AstraCapacity

/-!
For arbitrary disjoint sets U,L the charge of a middle with r incidences
is min(2,r-1), using truncated subtraction. A counterexample minimal in
unrestricted order cannot have total charge greater than 2(|U|-1).
-/
namespace Erdos64.BinaryIncidence
open Finset SimpleGraph TheoremC Vivian262 Vivian263 VivianPortFlow
open scoped Classical
set_option maxHeartbeats 1800000
variable {V : Type*} [Fintype V] [DecidableEq V]

theorem physicalCapacity (G : SimpleGraph V) (U L : Finset V)
    (sep : Disjoint U L) (hit : ∀ b ∈ L, 1 ≤ dIn G U b)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V)) :
    (∑ b ∈ L, min 2 (dIn G U b - 1)) ≤ 2*(U.card-1) := by
  classical
  let rows (b : ↥L) := univ.filter (fun a : ↥U => G.Adj b.val a.val)
  have cnt (b : ↥L) : (rows b).card = dIn G U b.val := by
    apply Finset.card_bij (fun a _ => a.val)
    · intro a ha
      exact mem_filter.mpr ⟨a.property,(mem_filter.mp ha).2⟩
    · intro x _ y _ h
      exact Subtype.ext h
    · intro a ha
      obtain ⟨m,r⟩ := mem_filter.mp ha
      exact ⟨⟨a,m⟩,mem_filter.mpr ⟨mem_univ _,r⟩,rfl⟩
  have trim : ∀ b : ↥L, ∃ N : Finset ↥U, N ⊆ rows b ∧ N.card = min 3 (dIn G U b.val) :=
    fun b => exists_subset_card_eq (by rw [cnt]; exact min_le_right _ _)
  choose N sub hn using trim
  let f : ↥U ↪ V := ⟨Subtype.val,Subtype.val_injective⟩
  let g : ↥L ↪ V := ⟨Subtype.val,Subtype.val_injective⟩
  have hs : ∀ a b, f a ≠ g b :=
    fun a b h => by
      change a.val = b.val at h
      exact Finset.disjoint_left.mp sep a.property (h.symm ▸ b.property)
  have adj : ∀ a b, a ∈ N b → G.Adj (f a) (g b) :=
    fun _ b h => (mem_filter.mp (sub b h)).2.symm
  have hc := capacity G f g hs N adj
    (fun b => (hn b).trans_le (min_le_left _ _)) hNo hMin
  rw [Fintype.card_coe,Fintype.card_coe] at hc
  have eq : ∑ b, (N b).card = (∑ b ∈ L, min 2 (dIn G U b - 1)) + L.card := by
    calc
      _ = ∑ b : ↥L, (min 2 (dIn G U b.val-1)+1) := by
        refine sum_congr rfl ?_
        intro b _
        rw [hn]
        have := hit b.val b.property
        omega
      _ = _ := by
        rw [sum_add_distrib, univ_eq_attach]
        rw [sum_attach L (fun b => min 2 (dIn G U b-1))]
        simp
  omega

theorem paidBound (G : SimpleGraph V) (U : Finset V)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V)) :
    2*(paid G univ U).card ≤ 2*(U.card-1) + (weakContacts G univ U).card := by
  classical
  let L := paid G univ U
  let W := weakContacts G univ U
  have sep : Disjoint U L := by
    refine disjoint_left.mpr ?_
    intro v hu hl
    exact (mem_sdiff.mp (mem_filter.mp hl).1).2 hu
  have h := physicalCapacity G U L sep (fun b hb =>
    le_trans (by decide : 1 ≤ 2) (mem_filter.mp hb).2) hNo hMin
  have hi : (L.filter (fun v => v ∈ W)).card ≤ W.card :=
    card_le_card (fun _ hv => (mem_filter.mp hv).2)
  have charge : 2*L.card ≤ (∑ b ∈ L, min 2 (dIn G U b - 1)) +
          (L.filter (fun v => v ∈ W)).card := by
    calc
      _ = ∑ _a ∈ L, 2 := by simp [Nat.mul_comm]
      _ ≤ ∑ a ∈ L, (min 2 (dIn G U a - 1) + if a ∈ W then 1 else 0) := by
        refine sum_le_sum ?_
        intro a ha
        obtain ⟨outside,lo⟩ := mem_filter.mp ha
        split
        · omega
        · rename_i hw
          have : 3 ≤ dIn G U a := by
            by_contra! lt
            exact hw (mem_filter.mpr ⟨outside,by omega,by omega⟩)
          omega
      _ = _ := by rw [sum_add_distrib,sum_boole (R:=ℕ)]; simp
  change 2*L.card ≤ 2*(U.card-1)+W.card
  omega

#print axioms physicalCapacity
#print axioms paidBound

theorem charge (G : SimpleGraph V) (U : Finset V) (hd : ∀ v, 3 ≤ G.degree v) :
    bDef G (U ∪ paid G univ U) ≤ (weakContacts G univ U).card := by
  have h := optimized_deficit_union G univ U (subset_univ _)
  have z : (∑ u ∈ U, (3 - dIn G univ u)) = 0 := by
    apply sum_eq_zero
    intro u _
    apply Nat.sub_eq_zero_of_le
    unfold dIn
    rw [← SimpleGraph.neighborFinset_eq_filter]
    exact hd u
  simpa only [z,zero_add] using h

theorem weakAtLeastTwo (G : SimpleGraph V) (U : Finset V)
    (hn : U.Nonempty) (hd : ∀ v, 3 ≤ G.degree v)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V))
    (size : 4*U.card-3 < Fintype.card V) :
    2 ≤ (weakContacts G univ U).card := by
  by_contra! few
  let X := U ∪ paid G univ U
  have hx : X.Nonempty := hn.mono subset_union_left
  have hb : bDef G X ≤ 1 := (charge G U hd).trans (by omega)
  obtain ⟨m,hm,b,J,d,f⟩ := small_deficit_comparison G X hx hb hNo
  have hv : X.card ≤ U.card+(paid G univ U).card := card_union_le _ _
  have := paidBound G U hNo hMin
  have hu := card_pos.mpr hn
  exact hMin m hm (by omega) J d f

theorem twoWeak (G : SimpleGraph V) (U : Finset V)
    (hn : U.Nonempty) (hd : ∀ v, 3 ≤ G.degree v)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V))
    (few : (weakContacts G univ U).card ≤ 2)
    (size : 4*U.card ≤ Fintype.card V) :
    let X := U ∪ paid G univ U
    (weakContacts G univ U).card = 2 ∧ X.card ≤ 2*U.card ∧
    (∀ v ∈ X, 2 ≤ dIn G X v) ∧ bDef G X=2 ∧
    (X.filter (fun v => dIn G X v=2)).card=2 := by
  let X := U ∪ paid G univ U
  have hx : X.Nonempty := hn.mono subset_union_left
  have hb : bDef G X ≤ 2 := (charge G U hd).trans few
  have hv : X.card ≤ U.card+(paid G univ U).card := card_union_le _ _
  have := paidBound G U hNo hMin
  have hu := card_pos.mpr hn
  have low := weakAtLeastTwo G U hn hd hNo hMin (by omega)
  exact ⟨by omega,show X.card ≤ 2*U.card by omega,
         minimum_two_deficit_classification G X hx hb hNo hMin (by omega)⟩

#print axioms weakAtLeastTwo
#print axioms twoWeak
end Erdos64.BinaryIncidence
