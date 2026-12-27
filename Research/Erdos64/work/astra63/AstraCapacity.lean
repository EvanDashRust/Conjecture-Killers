import AstraSelectPairs

/-!
At an order minimum of the unrestricted problem a nonempty selected
branch graph on at most half the host sites may have one exceptional
branch. A leaf can be pruned before applying the wedge comparison.
-/
namespace Erdos64.BinaryIncidence
open Finset SimpleGraph TheoremC Vivian262 Vivian263 VivianPortFlow
open scoped Classical
set_option maxHeartbeats 1800000

variable {A B V : Type*} [Fintype A] [Fintype B] [Fintype V]
  [DecidableEq A] [DecidableEq B] [DecidableEq V]

omit [DecidableEq B] [DecidableEq V] in
theorem singleExceptionImpossible (G : SimpleGraph V) (f : A ↪ V) (g : B ↪ V)
    (sep : ∀ a b, f a ≠ g b) (R : A → B → Prop) (p : A)
    (adj : ∀ a b, R a b → G.Adj (f a) (g b))
    (mid : ∀ b, middleInc R b = 2)
    (pos : Nonempty B)
    (deg : ∀ a, a ≠ p → branchInc R a ≠ 0 → 3 ≤ branchInc R a)
    (size : 2*Fintype.card A ≤ Fintype.card V)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V)) : False := by
  classical
  let K := pairGraph R
  have h4 : ¬HasSimpleCycleOfLen G 4 := fun h => hNo ⟨2,by decide,h⟩
  have : Nonempty V := ⟨f p⟩
  have lift := pairSubdivision R G f g sep adj mid
  have clean : NoDyadic K := by
    rintro ⟨k,hk,h⟩
    exact hNo ⟨k+1,by omega,lift.lift_dyadic h⟩
  let S := univ.filter (fun a => branchInc R a ≠ 0)
  have activeContact : ∀ a b, R a b → a ∈ S := by
    intro a b h
    apply mem_filter.mpr
    refine ⟨mem_univ _,?_⟩
    rw [branchInc_eq_card]
    exact (card_pos.mpr ⟨b,mem_filter.mpr ⟨mem_univ _,h⟩⟩).ne'
  have nonempty : S.Nonempty := by
    obtain ⟨b⟩ := pos
    have h := mid b
    rw [middleInc_eq_card] at h
    obtain ⟨a,ha⟩ := card_pos.mp ((by decide : 0<2).trans_eq h.symm)
    exact ⟨a,activeContact a b (mem_filter.mp ha).2⟩
  have bound (a : A) : branchInc R a ≤ dIn K S a := by
    have h : branchInc R a ≤ K.degree a := pairGraph_degree_ge R G f g sep h4 adj mid a
    have he : K.degree a = dIn K S a := by
      rw [← K.card_neighborFinset_eq_degree]
      unfold dIn
      congr 1
      ext b
      rw [K.mem_neighborFinset,mem_filter]
      refine ⟨fun h => ⟨?_,h⟩, fun h => h.2⟩
      obtain ⟨_,c,_,bc⟩ := h
      exact activeContact b c bc
    exact h.trans he.le
  have full (a : A) (ha : a ∈ S) (ne : a ≠ p) : 3 ≤ dIn K S a :=
    (deg a ne (mem_filter.mp ha).2).trans (bound a)
  have small : 2*S.card-1 < Fintype.card V := by
    have h := card_le_univ S
    have := card_pos.mpr nonempty
    omega
  have close : ∀ X : Finset A, X ⊆ S → X.Nonempty → bDef K X ≤ 1 → False := by
    intro X sub hn hb
    obtain ⟨n,hn0,hn1,J,hJ,hN⟩ := small_deficit_comparison K X hn hb clean
    have := card_le_card sub
    exact hMin n hn0 (by omega) J hJ hN
  by_cases hp : p ∈ S
  · have he : bDef K S = 3-dIn K S p := by
      unfold bDef
      exact sum_eq_single p (fun a h g => Nat.sub_eq_zero_of_le (full a h g))
        (fun h => (h hp).elim)
    have hd := bound p
    have hn := (mem_filter.mp hp).2
    by_cases low : dIn K S p ≤ 1
    · obtain ⟨hx,hb⟩ := leaf_prune_deficit K S hp (by omega) low
      exact close _ (erase_subset _ _) hx hb
    · exact close S (fun _ h => h) nonempty (by omega)
  · apply close S (fun _ h => h) nonempty
    unfold bDef
    have hz : ∑ a ∈ S, (3-dIn K S a) = 0 :=
      Finset.sum_eq_zero fun a ha => Nat.sub_eq_zero_of_le
        (full a ha (fun he => hp (he ▸ ha)))
    exact hz.le.trans (by decide)

#print axioms singleExceptionImpossible

/- There is no ratio hypothesis on the sizes of the two classes.
If the degree budget fails, the middle class is already large enough. -/
omit [DecidableEq V] in
theorem capacity (G : SimpleGraph V) (f : A ↪ V) (g : B ↪ V)
    (sep : ∀ a b, f a ≠ g b) (N : B → Finset A)
    (adj : ∀ a b, a ∈ N b → G.Adj (f a) (g b))
    (cap : ∀ b, (N b).card ≤ 3)
    (hNo : NoDyadic G) (hMin : NoSmaller (Fintype.card V)) :
    (∑ b, (N b).card) ≤ Fintype.card B + 2*(Fintype.card A - 1) := by
  classical
  by_contra! excess
  have ab : Fintype.card A ≤ Fintype.card B := by
    have sum := Finset.sum_le_card_nsmul univ (fun b => (N b).card) 3 (fun b _ => cap b)
    simp only [card_univ,smul_eq_mul] at sum
    omega
  have total : Fintype.card A + Fintype.card B ≤ Fintype.card V := by
    let e : A ⊕ B → V := Sum.elim f g
    have he : Function.Injective e := by
      rintro (a|b) (x|y) h
      · exact congrArg Sum.inl (f.injective h)
      · exact (sep a y h).elim
      · exact (sep x b h.symm).elim
      · exact congrArg Sum.inr (g.injective h)
    simpa using Fintype.card_le_of_injective e he
  have pos : 0 < Fintype.card A := by
    have le := Finset.sum_le_card_nsmul univ (fun b => (N b).card)
      (Fintype.card A) (fun b _ => card_le_univ _)
    by_contra! h
    have az : Fintype.card A = 0 := by omega
    simp only [az,smul_eq_mul,mul_zero] at le
    omega
  obtain ⟨p⟩ := Fintype.card_pos_iff.mp pos
  obtain ⟨L,T,hL,r,mid,deg⟩ := selectPairs N p cap excess
  let g' : ↥L ↪ V := ⟨fun b => g b.val,fun _ _ h => Subtype.ext (g.injective h)⟩
  have hp : Nonempty ↥L := by
    obtain ⟨b,hb⟩ := hL
    exact ⟨⟨b,hb⟩⟩
  exact singleExceptionImpossible G f g' (fun a b => sep a b.val) T p
    (fun a b h => adj a b.val (r a b h)) mid hp deg (by omega) hNo hMin

#print axioms capacity
end Erdos64.BinaryIncidence
