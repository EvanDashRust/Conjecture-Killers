import VivianPrivateContactDichotomy
import AstraFourThree

/-!
Counting shared middle vertices at an order minimum. The two chosen
contacts can be different for each middle. There is no upper bound on
the original number of contacts.
-/
namespace Erdos64
open Finset SimpleGraph TheoremC VivianPortFlow
open scoped Classical

variable {V : Type*} [Fintype V] [DecidableEq V]
variable (G : SimpleGraph V)
    (hNo : ¬ ∃ k : ℕ, 2 ≤ k ∧ HasSimpleCycleOfLen G (2^k))
    (hMin : ∀ n : ℕ, 0 < n → n < Fintype.card V → ∀ J : SimpleGraph (Fin n),
      (∀ v, 3 ≤ J.degree v) → ∃ k : ℕ, 2 ≤ k ∧ HasSimpleCycleOfLen J (2^k))

include hNo hMin

theorem twoChoices (S L : Finset V) (sep : Disjoint S L)
    (large : ∀ b ∈ L, 2 ≤ degIn G S b) :
    L.card ≤ 2*S.card-3 := by
  classical
  induction S using Finset.strongInductionOn generalizing L with
  | _ S ih =>
    by_cases hn : L.Nonempty
    case neg => simp [Finset.not_nonempty_iff_eq_empty.mp hn]
    obtain ⟨b₀,hb₀⟩ := hn
    have hs : 2 ≤ S.card := (large b₀ hb₀).trans (Finset.card_filter_le _ _)
    have smaller : S.card < Fintype.card V := by
      have : S ⊂ (univ : Finset V) :=
        (ssubset_iff_of_subset (subset_univ _)).mpr
          ⟨b₀, mem_univ _, fun h => disjoint_left.mp sep h hb₀⟩
      simpa using card_lt_card this
    let R : ↥S → ↥L → Prop := fun a b => G.Adj a.val b.val
    have contact : ∀ b : ↥L, 2 ≤ (univ.filter (fun a : ↥S => R a b)).card := by
      intro b
      have h := large b.val b.property
      rw [← adjacent_subtype_count] at h
      convert h using 1
      congr 1
      ext a
      simp [R,adj_comm]
    have dis : ∀ a : ↥S, ∀ b : ↥L, a.val ≠ b.val := by
      intro a b h
      exact disjoint_left.mp sep a.property (h ▸ b.property)
    let f : ↥S ↪ V := ⟨Subtype.val,Subtype.val_injective⟩
    let g : ↥L ↪ V := ⟨Subtype.val,Subtype.val_injective⟩
    by_cases two : S.card=2
    · have all : ∀ (a : ↥S) (b : ↥L), R a b := by
        intro a b
        have eq : univ.filter (fun x : ↥S => R x b) = univ :=
          eq_of_subset_of_card_le (filter_subset _ _) (by simpa [two] using contact b)
        have h : a ∈ univ.filter (fun x : ↥S => R x b) := by rw [eq]; simp
        exact (mem_filter.mp h).2
      have h4 : ¬HasSimpleCycleOfLen G 4 := fun h => hNo ⟨2,by decide,h⟩
      obtain ⟨x,hx,y,hy,ne⟩ := one_lt_card.mp (show 1<S.card by omega)
      let a : ↥S := ⟨x,hx⟩
      let a' : ↥S := ⟨y,hy⟩
      have u : L.card ≤ 1 := by
        apply card_le_one.mpr
        intro p hp q hq
        exact congrArg Subtype.val (pair_middle_unique R G f g dis h4
          (fun _ _ h => h) a a' ⟨p,hp⟩ ⟨q,hq⟩
          (fun h => ne (congrArg Subtype.val h)) (all _ _) (all _ _) (all _ _) (all _ _))
      omega
    have pairs : ∀ b : ↥L, ∃ J : Finset ↥S, J ⊆ univ.filter (fun a : ↥S => R a b) ∧
        J.card = 2 := fun b => Finset.exists_subset_card_eq (contact b)
    choose J sub cnt using pairs
    let T : ↥S → ↥L → Prop := fun a b => a ∈ J b
    have adj : ∀ a b, T a b → G.Adj (f a) (g b) := by
      intro a b hab
      exact (mem_filter.mp (sub b hab)).2
    have mid : ∀ b, (univ.filter (fun a => T a b)).card = 2 := by
      intro b
      have h : (univ.filter (fun a => T a b)) = J b := by ext; simp only [mem_filter,mem_univ,true_and]; rfl
      rw [h]; exact cnt b
    have sparse : ∃ a : ↥S, (univ.filter (T a)).card ≤ 2 := by
      by_contra! he
      have hM : ∀ b, middleInc T b = 2 := by
        intro b
        rw [middleInc_eq_card]; exact mid b
      have hD : ∀ a, 3 ≤ branchInc T a := by
        intro a
        rw [branchInc_eq_card]; exact he a
      exact minimum_forbids_pair_system G f g dis T adj hM
        hD (by simpa using (show 0<S.card by omega))
        (by simpa using smaller) hNo hMin
    obtain ⟨a,h⟩ := sparse
    let U := S.erase a.val
    let W := L.filter (fun b => ∀ hb : b ∈ L, ¬T a ⟨b,hb⟩)
    have hw : W ⊆ L := Finset.filter_subset _ _
    have sep' : Disjoint U W := sep.mono (erase_subset _ _) hw
    have deg : ∀ b ∈ W, 2 ≤ degIn G U b := by
      intro b hb
      let r : ↥L := ⟨b,hw hb⟩
      have gone : ¬ T a r := (mem_filter.mp hb).2 r.property
      have le : (univ.filter (fun x => T x r)).card ≤
          (U.filter (fun x => G.Adj b x)).card := by
        apply Finset.card_le_card_of_injOn (fun x => x.val)
        · intro x hx
          have hxr := (mem_filter.mp hx).2
          have ne : x.val ≠ a.val := by
            intro eq
            have xx : x=a := Subtype.ext eq
            exact gone (xx ▸ hxr)
          exact mem_filter.mpr ⟨mem_erase.mpr ⟨ne,x.property⟩,(adj x r hxr).symm⟩
        · exact fun x _ y _ eq => Subtype.ext eq
      exact (mid r).symm.le.trans le
    have cardW : W.card + (univ.filter (T a)).card = L.card := by
      have eq : W.card = (univ.filter (fun b : ↥L => ¬T a b)).card := by
        apply Finset.card_bij (fun b hb => (⟨b,hw hb⟩ : ↥L))
        · intro b hb
          exact mem_filter.mpr ⟨mem_univ _,(mem_filter.mp hb).2 (hw hb)⟩
        · intro x _ y _ eq
          exact congrArg Subtype.val eq
        · intro b hb
          exact ⟨b.val,mem_filter.mpr ⟨b.property,fun _ => (mem_filter.mp hb).2⟩,rfl⟩
      rw [eq,add_comm,card_filter_add_card_filter_not]
      simp
    have recBound := ih U (erase_ssubset a.property) W sep' deg
    have cardU : U.card = S.card-1 := card_erase_of_mem a.property
    omega


theorem sharedAtCore (W : Finset V) :
    (sharedHighContacts G W).card ≤ 2*(highCore G W).card-3 := by
  apply twoChoices G hNo hMin
  · refine disjoint_left.mpr ?_
    intro v hi hl
    have u := (mem_filter.mp hi).2
    have v3 := (mem_filter.mp (mem_filter.mp hl).1).2.1
    omega
  · intro b hb
    exact (mem_filter.mp hb).2

#print axioms sharedAtCore

#print axioms twoChoices


omit hNo hMin in
theorem internalSharedBudget :
    ∃ n₀ : ℕ, ∀ {U : Type*} [Fintype U] [DecidableEq U]
      (J : SimpleGraph U) (W : Finset U), n₀ ≤ W.card → MinimalCore J W →
      2222 < Fintype.card U →
      (¬ ∃ k : ℕ, 2 ≤ k ∧ HasSimpleCycleOfLen J (2^k)) →
      (∀ n : ℕ, 0 < n → n < Fintype.card U → ∀ K : SimpleGraph (Fin n),
        (∀ v, 3 ≤ K.degree v) → ∃ k : ℕ, 2 ≤ k ∧ HasSimpleCycleOfLen K (2^k)) →
      (W.card:ℝ)/2 <
       (highCore (subG J W) W).card + (4:ℝ)^cubicDeepRadius *
        ((privateHighContacts (subG J W) W).card +
         ((2*(highCore (subG J W) W).card-3 : ℕ) : ℝ)) := by
  obtain ⟨n,h⟩ := eventual_internal_high_incidence
  refine ⟨n,?_⟩
  intro U _ _ J W size core large no cmp
  let D := subG J W
  have free : ¬ ∃ k : ℕ, 2 ≤ k ∧ HasSimpleCycleOfLen D (2^k) := by
    rintro ⟨k,hk,v,p,cyc,len⟩
    exact no ⟨k,hk,v,p.mapLe (subG_le J W),cyc.mapLe _,by simpa using len⟩
  have lt := (h J W size core large no cmp).1
  have cnt := high_contacts_partition D W
  have bound := sharedAtCore D free cmp W
  have hle : ((highContacts D W).card:ℝ) ≤ (privateHighContacts D W).card +
       ((2*(highCore D W).card-3 : ℕ) : ℝ) := by
    exact_mod_cast (show (highContacts D W).card ≤ (privateHighContacts D W).card +
      (2*(highCore D W).card-3) by omega)
  exact lt_of_lt_of_le lt (add_le_add le_rfl (mul_le_mul_of_nonneg_left hle (by positivity)))

#print axioms internalSharedBudget
end Erdos64
