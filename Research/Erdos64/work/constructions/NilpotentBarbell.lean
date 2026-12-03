import Mathlib.GroupTheory.Nilpotent
import Mathlib.GroupTheory.OrderOfElement
import Mathlib.Order.CompactlyGenerated.Basic

namespace NilpotentBarbell
open Subgroup
variable {G : Type*} [Group G] [Group.IsNilpotent G]

def returns (t u : G) : Subgroup G := closure {t,u*t*u⁻¹}

/-- A cyclic factor distinguishes consecutive conjugate copies of the first circuit. -/
theorem normal_separator {t u : G} (gen : closure ({t,u} : Set G)=⊤) (nc : ¬Commute t u) :
    ∃ M : Subgroup G, IsCoatom M ∧ M.Normal ∧ t∈M ∧ u∉M ∧ returns t u ≤ M := by
  -- The two chosen generators make top compact, even for an infinite deck.
  have compact : IsCompactElement (⊤ : Subgroup G) := by
    apply (CompleteLattice.isCompactElement_iff_le_of_directed_sSup_le (Subgroup G) _).mpr
    intro S hS directed full
    obtain ⟨T,hT,ht⟩ := (mem_sSup_of_directedOn hS directed).mp (full (mem_top t))
    obtain ⟨U,hU,hu⟩ := (mem_sSup_of_directedOn hS directed).mp (full (mem_top u))
    obtain ⟨M,hM,hTM,hUM⟩ := directed T hT U hU
    refine ⟨M,hM,?_⟩
    rw [← gen,closure_le]
    intro x hx
    rcases (by simpa using hx : x=t ∨ x=u) with rfl|rfl
    · exact hTM ht
    · exact hUM hu
  let _ := CompleteLattice.coatomic_of_top_compact compact
  have small : zpowers t ≠ ⊤ := by
    intro h
    have hu : u∈zpowers t := h ▸ mem_top _
    obtain ⟨i,hi⟩ := mem_zpowers_iff.mp hu
    exact nc (hi ▸ Commute.self_zpow t i)
  obtain ⟨M,hmax,hle⟩ := (eq_top_or_exists_le_coatom (zpowers t)).resolve_left small
  have hn : M.Normal := Subgroup.NormalizerCondition.normal_of_coatom M
    (Group.normalizerCondition_of_isNilpotent) hmax
  have ht : t∈M := hle (mem_zpowers t)
  have hu : u∉M := by
    intro hu
    have hgen : closure ({t,u} : Set G) ≤ M := by
      rw [closure_le]
      intro x hx; rcases (by simpa using hx : x=t ∨ x=u) with rfl|rfl <;> assumption
    rw [gen] at hgen
    exact hmax.1 (top_unique hgen)
  refine ⟨M,hmax,hn,ht,hu,?_⟩
  change closure _ ≤ _
  rw [closure_le]
  intro x hx
  rcases (by simpa using hx : x=t ∨ x=u*t*u⁻¹) with rfl|rfl
  · exact ht
  · exact hn.conj_mem t ht u

theorem smaller_return_group [Finite G] {t u : G} (gen : closure ({t,u} : Set G)=⊤) (nc : ¬Commute t u) :
    returns t u < ⊤ ∧ Nat.card (returns t u) < Nat.card G := by
  obtain ⟨M,hmax,_,_,hn,hle⟩ := normal_separator gen nc
  have notmem : u∉returns t u := fun h => hn (hle h)
  refine ⟨lt_of_le_of_lt hle (lt_top_iff_ne_top.mpr hmax.1),?_⟩
  classical
  let _ := Fintype.ofFinite G
  let _ := Fintype.ofFinite (returns t u)
  rw [Nat.card_eq_fintype_card,Nat.card_eq_fintype_card]
  exact Fintype.card_lt_of_injective_of_notMem (b:=u) Subtype.val Subtype.val_injective
    (by rintro ⟨v,hv⟩; exact notmem ((congrArg (fun a : G => a ∈ returns t u) hv).mp v.property))

theorem cyclic_quotient {t u : G} (gen : closure ({t,u} : Set G)=⊤) (nc : ¬Commute t u) :
    ∃ (M : Subgroup G) (_ : M.Normal),
      QuotientGroup.mk' M t=1 ∧ QuotientGroup.mk' M u≠1 ∧
        zpowers (QuotientGroup.mk' M u)=⊤ ∧ returns t u ≤ M := by
  obtain ⟨M,_,hn,ht,hu,hle⟩ := normal_separator gen nc
  let _ := hn
  let f := QuotientGroup.mk' M
  have ft : f t=1 := (QuotientGroup.eq_one_iff t).mpr ht
  have fu : f u≠1 := fun h => hu ((QuotientGroup.eq_one_iff u).mp h)
  refine ⟨M,hn,ft,fu,?_,hle⟩
  let T := (zpowers (f u)).comap f
  have hT : closure ({t,u} : Set G) ≤ T := by
    rw [closure_le]
    intro x hx
    change f x ∈ zpowers (f u)
    rcases (by simpa using hx : x=t ∨ x=u) with rfl|rfl
    · rw [ft]; exact one_mem _
    · exact mem_zpowers _
  rw [gen] at hT
  apply top_unique
  intro x _
  obtain ⟨y,rfl⟩ := QuotientGroup.mk'_surjective M x
  exact hT (mem_top y)

/-- Ambient formulation for arbitrary noncommuting elements, without assuming
that they generate the ambient deck. -/
theorem smaller_in_ambient {t u : G} (nc : ¬Commute t u) :
    returns t u < closure ({t,u} : Set G) := by
  let H : Subgroup G := closure ({t,u} : Set G)
  let x : H := ⟨t, subset_closure (by simp)⟩
  let y : H := ⟨u, subset_closure (by simp)⟩
  have original : (closure ({x,y} : Set H)).map H.subtype = H := by
    rw [MonoidHom.map_closure, Set.image_pair]; rfl
  have full : closure ({x,y} : Set H) = ⊤ := by
    apply (Subgroup.map_injective H.subtype_injective)
    rw [← MonoidHom.range_eq_map, H.range_subtype]
    exact original
  have noncomm : ¬Commute x y := fun h => nc (congrArg Subtype.val h.eq)
  obtain ⟨M,hmax,_,_,_,hle⟩ := normal_separator full noncomm
  have smaller := lt_of_le_of_lt hle (lt_top_iff_ne_top.mpr hmax.1)
  have lift := (Subgroup.map_lt_map_iff_of_injective H.subtype_injective).2 smaller
  rw [← MonoidHom.range_eq_map, H.range_subtype] at lift
  unfold returns at lift ⊢
  rw [MonoidHom.map_closure,Set.image_pair] at lift
  exact lift

def conjugateLaps (t : G) : ℕ → G → G
  | 0, u => u
  | n+1, u => conjugateLaps t n (u*t*u⁻¹)

/-- The exact iteration produced by the second barbell construction eventually
hits the commuting case, in the original ambient group. -/
theorem terminates [Finite G] (t u : G) : ∃ n : ℕ, Commute t (conjugateLaps t n u) := by
  generalize hs : closure ({t,u} : Set G) = S
  induction S using WellFoundedLT.induction generalizing u with
  | ind S ih =>
    by_cases hc : Commute t u
    · exact ⟨0,hc⟩
    · have hlt : returns t u < S := hs ▸ smaller_in_ambient hc
      obtain ⟨n,h⟩ := ih (returns t u) hlt (u*t*u⁻¹) rfl
      exact ⟨n+1,h⟩

open scoped commutatorElement

omit [Group.IsNilpotent G] in
private theorem laps_succ (t u : G) (n : ℕ) :
    conjugateLaps t (n+1) u = conjugateLaps t n u * t * (conjugateLaps t n u)⁻¹ := by
  induction n generalizing u with
  | zero => rfl
  | succ n ih => exact ih (u*t*u⁻¹)

omit [Group.IsNilpotent G] in
theorem laps_in_lower_central (t u : G) (n : ℕ) :
    conjugateLaps t n u * t⁻¹ ∈ (⊤ : Subgroup G).lowerCentralSeries n := by
  induction n with
  | zero => exact mem_top _
  | succ n ih =>
    have step : conjugateLaps t (n+1) u * t⁻¹ = ⁅conjugateLaps t n u * t⁻¹,t⁆ := by
      rw [laps_succ,commutatorElement_def]
      simp [mul_assoc]
    rw [step,Subgroup.lowerCentralSeries_succ]
    exact commutator_mem_commutator ih (mem_top t)

/-- A deck of nilpotency class at most n+1 needs at most n noncommuting
replacements. The group and its generating subgroups may be infinite. -/
theorem class_bound (t u : G) (n : ℕ) (bound : Group.nilpotencyClass G ≤ n+1) :
    Commute t (conjugateLaps t n u) := by
  have h := laps_in_lower_central t u (n+1)
  rw [Subgroup.lowerCentralSeries_eq_bot_iff_nilpotencyClass_le.mpr bound,mem_bot,laps_succ] at h
  exact (commutatorElement_eq_one_iff_commute.mp h).symm

#print axioms class_bound
#print axioms terminates
#print axioms smaller_in_ambient
#print axioms normal_separator
#print axioms smaller_return_group
#print axioms cyclic_quotient
end NilpotentBarbell
