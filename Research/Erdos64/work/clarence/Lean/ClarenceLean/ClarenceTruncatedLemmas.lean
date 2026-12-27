import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Combinatorics.SimpleGraph.Connectivity.Connected
import Mathlib.Data.Nat.Log
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.ZMod.Units
import Mathlib.GroupTheory.OrderOfElement
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# Modular Lemmas for Truncated Transfer, Stable Expander, and Power Spokes

Self-contained Mathlib-only Lean 4 formalization of the modular inequalities,
graph-theoretic stable modulus lemmas, noncrossing spoke-collision bounds,
dyadic residue periodicity, and exact arithmetic thresholds from:
- `stable_expander.md`
- `nested_power_spokes.md`
- `bounded_spoke.md`
- `truncated_transfer.md`
-/

namespace Clarence

open scoped BigOperators

/-! ## Part 1: Stable-Expander Reservoir & Modulus (`stable_expander.md`) -/

section Pruning

variable {V : Type*} [Fintype V] [DecidableEq V]

/-- Outer vertex boundary of a vertex subset `S` in a finite simple graph `G`. -/
noncomputable def outerBoundary (G : SimpleGraph V) (S : Finset V) : Finset V :=
  by
    classical
    exact Finset.univ.filter (fun v => v ∉ S ∧ ∃ u ∈ S, G.Adj u v)

/-- Subadditivity of the outer vertex boundary over a finite union. -/
theorem pruning_boundary_subadd {ι : Type*} [DecidableEq ι]
    (G : SimpleGraph V) (s : Finset ι) (S : ι → Finset V) :
    (outerBoundary G (s.biUnion S)).card ≤ ∑ i ∈ s, (outerBoundary G (S i)).card := by
  classical
  have hsub : outerBoundary G (s.biUnion S) ⊆ s.biUnion (fun i => outerBoundary G (S i)) := by
    intro v hv
    simp only [outerBoundary, Finset.mem_filter, Finset.mem_univ, true_and,
      Finset.mem_biUnion] at hv ⊢
    rcases hv with ⟨hv_not, u, ⟨i, hi, hu⟩, hadj⟩
    refine ⟨i, hi, ?_, u, hu, hadj⟩
    intro hvs
    exact hv_not ⟨i, hi, hvs⟩
  exact (Finset.card_le_card hsub).trans Finset.card_biUnion_le

/-- Sequential boundary subadditivity accounting for an initial deletion `D`
and previously removed sets `S j` (`j < i`). -/
theorem pruning_seq_boundary_subadd {k : Nat}
    (G : SimpleGraph V) (D : Finset V) (S : Fin k → Finset V) :
    (outerBoundary G (Finset.univ.biUnion S)).card ≤
      D.card +
        ∑ i : Fin k,
          (outerBoundary G (S i) \ (D ∪ (Finset.univ.filter (· < i)).biUnion S)).card := by
  classical
  let prev : Fin k → Finset V := fun i => (Finset.univ.filter (· < i)).biUnion S
  have hsub :
      outerBoundary G (Finset.univ.biUnion S) ⊆
        D ∪ Finset.univ.biUnion (fun i : Fin k => outerBoundary G (S i) \ (D ∪ prev i)) := by
    intro v hv
    simp only [outerBoundary, Finset.mem_filter, Finset.mem_univ, true_and,
      Finset.mem_biUnion] at hv
    rcases hv with ⟨hv_not, u, ⟨i, hi_u⟩, hadj⟩
    by_cases hvD : v ∈ D
    · exact Finset.mem_union_left _ hvD
    · refine Finset.mem_union_right _ ?_
      refine Finset.mem_biUnion.mpr ⟨i, Finset.mem_univ i, ?_⟩
      refine Finset.mem_sdiff.mpr ⟨?_, ?_⟩
      · simp only [outerBoundary, Finset.mem_filter, Finset.mem_univ, true_and]
        exact ⟨fun hvi => hv_not ⟨i, hvi⟩, u, hi_u, hadj⟩
      · intro hmem
        rcases Finset.mem_union.mp hmem with hD' | hprev
        · exact hvD hD'
        · rcases Finset.mem_biUnion.mp hprev with ⟨j, _, hvj⟩
          exact hv_not ⟨j, hvj⟩
  calc
    (outerBoundary G (Finset.univ.biUnion S)).card
        ≤ (D ∪ Finset.univ.biUnion (fun i : Fin k => outerBoundary G (S i) \ (D ∪ prev i))).card :=
          Finset.card_le_card hsub
    _ ≤ D.card +
          (Finset.univ.biUnion (fun i : Fin k => outerBoundary G (S i) \ (D ∪ prev i))).card :=
          Finset.card_union_le _ _
    _ ≤ D.card +
          ∑ i : Fin k, (outerBoundary G (S i) \ (D ∪ prev i)).card :=
          Nat.add_le_add_left Finset.card_biUnion_le _

end Pruning

/-- Integer pruning union bound with rational expansion `ν = num_nu / den_nu`
and boundary ratio `ε = num_eps / den_eps` satisfying `ε < ν`. -/
theorem pruning_union_bound (num_eps den_eps num_nu den_nu b U_sz cut_U : Nat)
    (hcomp : num_nu * U_sz ≤ den_nu * (b + cut_U))
    (hcut : den_eps * cut_U ≤ num_eps * U_sz)
    (hlt : num_eps * den_nu < num_nu * den_eps) :
    (num_nu * den_eps - num_eps * den_nu) * U_sz ≤ den_nu * den_eps * b := by
  have h1 : num_nu * den_eps * U_sz ≤ den_nu * den_eps * b + den_nu * (den_eps * cut_U) := by
    have hmul := Nat.mul_le_mul_left den_eps hcomp
    linarith
  have h2 : den_nu * (den_eps * cut_U) ≤ den_nu * (num_eps * U_sz) :=
    Nat.mul_le_mul_left den_nu hcut
  have h3 : num_nu * den_eps * U_sz ≤ den_nu * den_eps * b + num_eps * den_nu * U_sz := by
    linarith
  have hsub :
      (num_nu * den_eps - num_eps * den_nu) * U_sz + num_eps * den_nu * U_sz =
        num_nu * den_eps * U_sz := by
    rw [← Nat.add_mul, Nat.sub_add_cancel (Nat.le_of_lt hlt)]
  linarith

/-- Specialization of `pruning_union_bound` to `ε = ν / 2`, yielding `ν |U| ≤ 2 b`. -/
theorem pruning_union_bound_half (num_nu den_nu b U_sz cut_U : Nat)
    (hcomp : num_nu * U_sz ≤ den_nu * (b + cut_U))
    (hcut : (2 * den_nu) * cut_U ≤ num_nu * U_sz) :
    num_nu * U_sz ≤ 2 * den_nu * b := by
  have h1 : 2 * (num_nu * U_sz) ≤ 2 * (den_nu * (b + cut_U)) :=
    Nat.mul_le_mul_left 2 hcomp
  linarith

/-- Relative pruning union bound from `stable_expander.md`:
if `ν = p / q`, `ε = a / d_a` (`a ≤ d_a`), `ν |U| ≤ b + cut_U`, and `cut_U ≤ (1 - ε) ν |U|`,
then `ε ν |U| ≤ b` (written without division as `a * p * U_sz ≤ d_a * q * b`). -/
theorem pruning_union_bound_rel (a d_a p q b U_sz cut_U : Nat)
    (ha : a ≤ d_a)
    (hcomp : p * U_sz ≤ q * (b + cut_U))
    (hcut : d_a * q * cut_U ≤ (d_a - a) * p * U_sz) :
    a * p * U_sz ≤ d_a * q * b := by
  have h1 : d_a * (p * U_sz) ≤ d_a * (q * (b + cut_U)) :=
    Nat.mul_le_mul_left d_a hcomp
  have hsplit : (d_a - a) * p * U_sz + a * p * U_sz = d_a * p * U_sz := by
    have : ((d_a - a) + a) * (p * U_sz) = d_a * (p * U_sz) := by
      rw [Nat.sub_add_cancel ha]
    linarith
  linarith

/-- Total size bound from summing a per-step charge inequality over `k` deletion steps. -/
theorem pruning_total_charge_bound {k : Nat} (num den B : Nat) (sz cut : Fin k → Nat)
    (hstep : ∀ i, num * sz i ≤ den * cut i)
    (hB : ∑ i, cut i ≤ B) :
    num * ∑ i, sz i ≤ den * B := by
  calc
    num * ∑ i, sz i = ∑ i, num * sz i := by rw [Finset.mul_sum]
    _ ≤ ∑ i, den * cut i := Finset.sum_le_sum (fun i _ => hstep i)
    _ = den * ∑ i, cut i := by rw [Finset.mul_sum]
    _ ≤ den * B := Nat.mul_le_mul_left den hB

/-- Graph-level sequential pruning bound combining `pruning_seq_boundary_subadd`
with `pruning_union_bound_rel` for pairwise disjoint deleted sets. -/
theorem pruning_seq_union_bound {V : Type*} [Fintype V] [DecidableEq V] {k : Nat}
    (G : SimpleGraph V) (D : Finset V) (S : Fin k → Finset V)
    (a d_a p q : Nat)
    (ha : a ≤ d_a)
    (hdisj : Pairwise (fun i j => Disjoint (S i) (S j)))
    (hexp : p * (Finset.univ.biUnion S).card ≤ q * (outerBoundary G (Finset.univ.biUnion S)).card)
    (hstep : ∀ i : Fin k,
      d_a * q * (outerBoundary G (S i) \ (D ∪ (Finset.univ.filter (· < i)).biUnion S)).card ≤
        (d_a - a) * p * (S i).card) :
    a * p * (Finset.univ.biUnion S).card ≤ d_a * q * D.card := by
  classical
  let cutRem : Fin k → Nat := fun i =>
    (outerBoundary G (S i) \ (D ∪ (Finset.univ.filter (· < i)).biUnion S)).card
  have hbd : (outerBoundary G (Finset.univ.biUnion S)).card ≤ D.card + ∑ i : Fin k, cutRem i :=
    pruning_seq_boundary_subadd G D S
  have hcomp : p * (Finset.univ.biUnion S).card ≤ q * (D.card + ∑ i : Fin k, cutRem i) :=
    hexp.trans (Nat.mul_le_mul_left q hbd)
  have hcard : (Finset.univ.biUnion S).card = ∑ i : Fin k, (S i).card :=
    Finset.card_biUnion (fun i _ j _ hij => hdisj hij)
  have hcut : d_a * q * ∑ i : Fin k, cutRem i ≤ (d_a - a) * p * (Finset.univ.biUnion S).card := by
    rw [hcard]
    calc
      d_a * q * ∑ i : Fin k, cutRem i = ∑ i : Fin k, d_a * q * cutRem i := by
        rw [Finset.mul_sum]
      _ ≤ ∑ i : Fin k, (d_a - a) * p * (S i).card := Finset.sum_le_sum (fun i _ => hstep i)
      _ = (d_a - a) * p * ∑ i : Fin k, (S i).card := by rw [Finset.mul_sum]
  exact pruning_union_bound_rel a d_a p q D.card (Finset.univ.biUnion S).card
    (∑ i : Fin k, cutRem i) ha hcomp hcut

/-- Next-set bound from `stable_expander.md`: a single set `S` with boundary at most
`b + U_sz + (1 - ε) ν |S|` satisfies `ε ν |S| ≤ b + U_sz`. -/
theorem pruning_next_set_bound (a d_a p q b U_sz S_sz cut_S : Nat)
    (ha : a ≤ d_a)
    (hcomp : p * S_sz ≤ q * (b + U_sz + cut_S))
    (hcut : d_a * q * cut_S ≤ (d_a - a) * p * S_sz) :
    a * p * S_sz ≤ d_a * q * (b + U_sz) :=
  pruning_union_bound_rel a d_a p q (b + U_sz) S_sz cut_S ha hcomp hcut

/-- Exponential growth lower bound for doubling sequences. -/
theorem doubling_rounds_bound (H : Nat → Nat) (k B : Nat)
    (h0 : 1 ≤ H 0)
    (hstep : ∀ i, i < k → 2 * H i ≤ H (i + 1))
    (hB : H k ≤ B) :
    2 ^ k ≤ B := by
  have hpow : ∀ m, m ≤ k → 2 ^ m ≤ H m := by
    intro m
    induction m with
    | zero =>
      intro _
      simpa using h0
    | succ m ih =>
      intro hm
      have h1 : 2 ^ m ≤ H m := ih (Nat.le_of_succ_le hm)
      have h2 : 2 * H m ≤ H (m + 1) := hstep m (Nat.lt_of_succ_le hm)
      rw [pow_succ']
      omega
  exact (hpow k le_rfl).trans hB

/-- Logarithmic upper bound on the number of strict doubling rounds up to `B`. -/
theorem doubling_rounds_le_log (H : Nat → Nat) (k B : Nat)
    (h0 : 1 ≤ H 0)
    (hstep : ∀ i, i < k → 2 * H i ≤ H (i + 1))
    (hB : H k ≤ B) :
    k ≤ Nat.log 2 B := by
  have hpow : 2 ^ k ≤ B := doubling_rounds_bound H k B h0 hstep hB
  have hBne : B ≠ 0 := by
    have hpos : 0 < 2 ^ k := Nat.two_pow_pos k
    omega
  exact (Nat.le_log_iff_pow_le (by decide : 1 < 2) hBne).mpr hpow

section StableModulus

variable {V : Type*}

/-- Every closed walk based at a vertex of `T` has length divisible by `H`. -/
def WalkPeriodMod (G : SimpleGraph V) (T : Set V) (H : Nat) : Prop :=
  ∀ u ∈ T, ∀ p : G.Walk u u, H ∣ p.length

/-- Anchor potential modulo `H` computed from a chosen walk from root `t0` to `u ∈ T`. -/
noncomputable def anchorPhi (G : SimpleGraph V) (t0 : V) (H : Nat) {T : Set V} (u : T) : ZMod H :=
  open Classical in
  if h : G.Reachable t0 u.val then (h.some.length : ZMod H) else 0

/-- Twice the anchor potential vanishes modulo `H` (from `p` followed by `p.reverse`). -/
theorem two_mul_phi_eq_zero (G : SimpleGraph V) (T : Set V) (t0 : V) (H : Nat)
    (ht0 : t0 ∈ T)
    (hmod : WalkPeriodMod G T H)
    (hreach : ∀ u ∈ T, G.Reachable t0 u)
    (u : T) :
    2 * anchorPhi G t0 H u = 0 := by
  have hr : G.Reachable t0 u.val := hreach u.val u.property
  let p : G.Walk t0 u.val := hr.some
  have hdvd : H ∣ (p.append p.reverse).length := hmod t0 ht0 (p.append p.reverse)
  have hlen : (p.append p.reverse).length = 2 * p.length := by
    simp [SimpleGraph.Walk.length_append, SimpleGraph.Walk.length_reverse, two_mul]
  rw [hlen] at hdvd
  have hzero : ((2 * p.length : Nat) : ZMod H) = 0 := (ZMod.natCast_eq_zero_iff _ H).mpr hdvd
  simp only [anchorPhi]
  rw [dite_eq_left hr]
  simpa [p, Nat.cast_mul] using hzero

/-- Anchor potential is independent of the chosen walk from `t0` to `u`. -/
theorem anchorPhi_indep_of_walk (G : SimpleGraph V) (T : Set V) (t0 : V) (H : Nat)
    (ht0 : t0 ∈ T)
    (hmod : WalkPeriodMod G T H)
    (hreach : ∀ u ∈ T, G.Reachable t0 u)
    (u : T) (p : G.Walk t0 u.val) :
    (p.length : ZMod H) = anchorPhi G t0 H u := by
  have hr : G.Reachable t0 u.val := ⟨p⟩
  let pu : G.Walk t0 u.val := hr.some
  have hdvd : H ∣ (p.append pu.reverse).length := hmod t0 ht0 (p.append pu.reverse)
  have hlen : (p.append pu.reverse).length = p.length + pu.length := by
    simp [SimpleGraph.Walk.length_append, SimpleGraph.Walk.length_reverse]
  rw [hlen] at hdvd
  have hsum : (p.length : ZMod H) + (pu.length : ZMod H) = 0 := by
    have := (ZMod.natCast_eq_zero_iff _ H).mpr hdvd
    simpa [Nat.cast_add] using this
  have htwo : 2 * anchorPhi G t0 H u = 0 :=
    two_mul_phi_eq_zero G T t0 H ht0 hmod hreach u
  have hphi : anchorPhi G t0 H u = (pu.length : ZMod H) := by
    simp only [anchorPhi]
    exact dite_eq_left hr
  rw [hphi] at htwo ⊢
  calc
    (p.length : ZMod H) = (p.length : ZMod H) + (pu.length : ZMod H) + (pu.length : ZMod H) -
        2 * (pu.length : ZMod H) := by ring
    _ = 0 + (pu.length : ZMod H) - 0 := by rw [hsum, htwo]
    _ = (pu.length : ZMod H) := by ring

/-- The potential at the root anchor `t0` is zero modulo `H`. -/
theorem anchorPhi_root_eq_zero (G : SimpleGraph V) (T : Set V) (t0 : V) (H : Nat)
    (ht0 : t0 ∈ T)
    (hmod : WalkPeriodMod G T H)
    (hreach : ∀ u ∈ T, G.Reachable t0 u) :
    anchorPhi G t0 H ⟨t0, ht0⟩ = 0 := by
  have h := anchorPhi_indep_of_walk G T t0 H ht0 hmod hreach ⟨t0, ht0⟩ SimpleGraph.Walk.nil
  simpa using h.symm

/-- Every walk between anchors `u` and `v` has length congruent to `φ(u) + φ(v)` mod `H`. -/
theorem walk_length_mod_eq_phi_add (G : SimpleGraph V) (T : Set V) (t0 : V) (H : Nat)
    (ht0 : t0 ∈ T)
    (hmod : WalkPeriodMod G T H)
    (hreach : ∀ u ∈ T, G.Reachable t0 u)
    (u v : T) (p : G.Walk u.val v.val) :
    (p.length : ZMod H) = anchorPhi G t0 H u + anchorPhi G t0 H v := by
  let pu : G.Walk t0 u.val := (hreach u.val u.property).some
  have hu : (pu.length : ZMod H) = anchorPhi G t0 H u :=
    anchorPhi_indep_of_walk G T t0 H ht0 hmod hreach u pu
  have hv : ((pu.append p).length : ZMod H) = anchorPhi G t0 H v :=
    anchorPhi_indep_of_walk G T t0 H ht0 hmod hreach v (pu.append p)
  have hadd : anchorPhi G t0 H u + (p.length : ZMod H) = anchorPhi G t0 H v := by
    rw [← hu, ← hv]
    simp [SimpleGraph.Walk.length_append, Nat.cast_add]
  have htwo : 2 * anchorPhi G t0 H u = 0 :=
    two_mul_phi_eq_zero G T t0 H ht0 hmod hreach u
  calc
    (p.length : ZMod H) = anchorPhi G t0 H u + (p.length : ZMod H) + anchorPhi G t0 H u -
        2 * anchorPhi G t0 H u := by ring
    _ = anchorPhi G t0 H v + anchorPhi G t0 H u - 0 := by rw [hadd, htwo]
    _ = anchorPhi G t0 H u + anchorPhi G t0 H v := by ring

/-- Periodicity modulo `H` restricts monotonically to any subgraph `G' ≤ G` and subset `T' ⊆ T`. -/
theorem modulus_divides_subgraph {G G' : SimpleGraph V} {T T' : Set V} {H : Nat}
    (hle : G' ≤ G) (hsub : T' ⊆ T) (hmod : WalkPeriodMod G T H) :
    WalkPeriodMod G' T' H := by
  intro u hu p
  have hmap := hmod u (hsub hu) (p.map (SimpleGraph.Hom.ofLE hle))
  simpa [SimpleGraph.Walk.length_map] using hmap

/-- Any two walks between the same anchors have equal length modulo `H`. -/
theorem odd_part_modulus_step (G : SimpleGraph V) (T : Set V) (H : Nat)
    (hmod : WalkPeriodMod G T H)
    (u v : T) (p1 p2 : G.Walk u.val v.val) :
    (p1.length : ZMod H) = (p2.length : ZMod H) := by
  have hdvd12 : H ∣ (p1.append p2.reverse).length := hmod u.val u.property (p1.append p2.reverse)
  have hdvd22 : H ∣ (p2.append p2.reverse).length := hmod u.val u.property (p2.append p2.reverse)
  have h12 : (p1.length : ZMod H) + (p2.length : ZMod H) = 0 := by
    have := (ZMod.natCast_eq_zero_iff _ H).mpr hdvd12
    simpa [SimpleGraph.Walk.length_append, SimpleGraph.Walk.length_reverse, Nat.cast_add] using this
  have h22 : (p2.length : ZMod H) + (p2.length : ZMod H) = 0 := by
    have := (ZMod.natCast_eq_zero_iff _ H).mpr hdvd22
    simpa [SimpleGraph.Walk.length_append, SimpleGraph.Walk.length_reverse, Nat.cast_add] using this
  calc
    (p1.length : ZMod H) = (p1.length : ZMod H) + (p2.length : ZMod H) - (p2.length : ZMod H) := by
      ring
    _ = (p2.length : ZMod H) + (p2.length : ZMod H) - (p2.length : ZMod H) := by rw [h12, h22]
    _ = (p2.length : ZMod H) := by ring

/-- Any closed walk whose length is not divisible by `H > 0` strictly refines the modulus
by at least a factor of `2` via `gcd`. -/
theorem gcd_period_update (G : SimpleGraph V) (T : Set V) (H : Nat)
    (hH : 0 < H)
    (_hmod : WalkPeriodMod G T H)
    {u : V} (_hu : u ∈ T) (c : G.Walk u u)
    (hndvd : ¬ H ∣ c.length) :
    Nat.gcd H c.length ∣ H ∧ 2 * Nat.gcd H c.length ≤ H := by
  let d := Nat.gcd H c.length
  have hdvd : d ∣ H := Nat.gcd_dvd_left H c.length
  refine ⟨hdvd, ?_⟩
  rcases hdvd with ⟨q, hq⟩
  have hq_ne0 : q ≠ 0 := by
    intro h0
    subst h0
    simp at hq
    omega
  have hq_ne1 : q ≠ 1 := by
    intro h1
    subst h1
    simp at hq
    rw [hq] at hndvd
    exact hndvd (Nat.gcd_dvd_right H c.length)
  have hq_ge2 : 2 ≤ q := by omega
  calc
    2 * d = d * 2 := Nat.mul_comm 2 d
    _ ≤ d * q := Nat.mul_le_mul_left d hq_ge2
    _ = H := hq.symm

/-- Maximal period divisibility under subgraph restriction (`H(G, T) ∣ H(G', T')`). -/
def IsMaxPeriod (G : SimpleGraph V) (T : Set V) (H : Nat) : Prop :=
  WalkPeriodMod G T H ∧ ∀ H', WalkPeriodMod G T H' → H' ∣ H

theorem max_period_divides_subgraph {G G' : SimpleGraph V} {T T' : Set V} {H H' : Nat}
    (hle : G' ≤ G) (hsub : T' ⊆ T)
    (hG : IsMaxPeriod G T H) (hG' : IsMaxPeriod G' T' H') :
    H ∣ H' :=
  hG'.2 H (modulus_divides_subgraph hle hsub hG.1)

end StableModulus

/-! ## Part 2: Nested Power Spokes, Bounded Spoke Routing & Exact Thresholds -/

/-- Small collision gaps `2^u - 2^v` with `1 ≤ v` and `v + 2 ≤ u` (`bounded_spoke.md`). -/
def IsSmallGap (d : Nat) : Prop :=
  ∃ u v : Nat, 1 ≤ v ∧ v + 2 ≤ u ∧ d = 2 ^ u - 2 ^ v

/-- Exceptional small gaps `2^u - 2` (`u ≥ 3`), where `h = d + 1 - 4p` may equal `3`. -/
def IsExcSmallGap (d : Nat) : Prop :=
  ∃ u : Nat, 3 ≤ u ∧ d = 2 ^ u - 2

private lemma small_gap_even {d : Nat} (hd : IsSmallGap d) : 2 ∣ d := by
  rcases hd with ⟨u, v, hv, hvu, rfl⟩
  have h1 : 2 ∣ 2 ^ u := dvd_pow_self 2 (by omega)
  have h2 : 2 ∣ 2 ^ v := dvd_pow_self 2 (by omega)
  exact Nat.dvd_sub h1 h2

private lemma small_gap_ge_six {d : Nat} (hd : IsSmallGap d) : 6 ≤ d := by
  rcases hd with ⟨u, v, hv, hvu, rfl⟩
  have hpow : 2 ^ (v + 2) ≤ 2 ^ u := Nat.pow_le_pow_right (by decide : 1 ≤ 2) hvu
  have hpow_v : 2 ≤ 2 ^ v := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ v := Nat.pow_le_pow_right (by decide : 1 ≤ 2) hv
  rw [pow_add] at hpow
  omega

private lemma small_gap_nonexc_ge_twelve {d : Nat}
    (hd : IsSmallGap d) (hne : ¬ IsExcSmallGap d) : 12 ≤ d := by
  rcases hd with ⟨u, v, hv, hvu, rfl⟩
  by_cases hv1 : v = 1
  · subst hv1
    exact absurd ⟨u, by omega, by simp⟩ hne
  · have hv2 : 2 ≤ v := by omega
    have hpow : 2 ^ (v + 2) ≤ 2 ^ u := Nat.pow_le_pow_right (by decide : 1 ≤ 2) hvu
    have hpow_v : 4 ≤ 2 ^ v := by
      calc 4 = 2 ^ 2 := by norm_num
        _ ≤ 2 ^ v := Nat.pow_le_pow_right (by decide : 1 ≤ 2) hv2
    rw [pow_add] at hpow
    omega

private lemma not_exc_of_four_dvd {d : Nat} (h4 : 4 ∣ d) : ¬ IsExcSmallGap d := by
  rintro ⟨u, hu, rfl⟩
  have h4u : 4 ∣ 2 ^ u := by
    have h : 2 ^ 2 ∣ 2 ^ u := Nat.pow_dvd_pow 2 (by omega)
    simpa using h
  have hge : 8 ≤ 2 ^ u := by
    calc 8 = 2 ^ 3 := by norm_num
      _ ≤ 2 ^ u := Nat.pow_le_pow_right (by decide : 1 ≤ 2) hu
  rcases h4 with ⟨m, hm⟩
  rcases h4u with ⟨n, hn⟩
  omega

private lemma small_gap_diff_analysis {d d' : Nat}
    (hd : IsSmallGap d) (hd' : IsSmallGap d') (hlt : d' < d) :
    6 ≤ d - d' ∨
      (d - d' = 2 ∧ IsExcSmallGap d ∧ ¬ IsExcSmallGap d') ∨
      (d - d' = 4 ∧ ¬ IsExcSmallGap d ∧ ¬ IsExcSmallGap d') := by
  have hev : 2 ∣ d := small_gap_even hd
  have hev' : 2 ∣ d' := small_gap_even hd'
  by_cases h6 : 6 ≤ d - d'
  · exact Or.inl h6
  · have hdiff24 : d - d' = 2 ∨ d - d' = 4 := by omega
    rcases hd with ⟨u, v, hv, hvu, hd_eq⟩
    rcases hd' with ⟨u', v', hv', hv'u', hd'_eq⟩
    -- First show u = u' since different upper powers differ by at least 6.
    have hu_eq : u = u' := by
      by_contra hne
      rcases lt_or_gt_of_ne hne with hlt_u | hgt_u
      · -- u < u' contradicts d' < d
        have hd_lt : d < 2 ^ u := by
          have : 0 < 2 ^ v := Nat.two_pow_pos v
          omega
        have hd'_ge : 3 * 2 ^ (u' - 2) ≤ d' := by
          have hv'_le : 2 ^ v' ≤ 2 ^ (u' - 2) :=
            Nat.pow_le_pow_right (by decide : 1 ≤ 2) (by omega)
          have hu'_split : 2 ^ u' = 4 * 2 ^ (u' - 2) := by
            conv_lhs => rw [show u' = 2 + (u' - 2) by omega, pow_add]
            norm_num
          omega
        have hpow_le : 2 ^ u ≤ 2 ^ (u' - 1) :=
          Nat.pow_le_pow_right (by decide : 1 ≤ 2) (by omega)
        have h2 : 2 ^ (u' - 1) = 2 * 2 ^ (u' - 2) := by
          conv_lhs => rw [show u' - 1 = 1 + (u' - 2) by omega, pow_add]
          norm_num
        omega
      · -- u' < u implies d - d' ≥ 6
        have hd_ge : 3 * 2 ^ (u - 2) ≤ d := by
          have hv_le : 2 ^ v ≤ 2 ^ (u - 2) :=
            Nat.pow_le_pow_right (by decide : 1 ≤ 2) (by omega)
          have hu_split : 2 ^ u = 4 * 2 ^ (u - 2) := by
            conv_lhs => rw [show u = 2 + (u - 2) by omega, pow_add]
            norm_num
          omega
        have hd'_le : d' ≤ 2 ^ (u - 1) - 2 := by
          have hpow_le : 2 ^ u' ≤ 2 ^ (u - 1) :=
            Nat.pow_le_pow_right (by decide : 1 ≤ 2) (by omega)
          have h2v' : 2 ≤ 2 ^ v' := by
            calc 2 = 2 ^ 1 := by norm_num
              _ ≤ 2 ^ v' := Nat.pow_le_pow_right (by decide : 1 ≤ 2) hv'
          omega
        have h2 : 2 ^ (u - 1) = 2 * 2 ^ (u - 2) := by
          conv_lhs => rw [show u - 1 = 1 + (u - 2) by omega, pow_add]
          norm_num
        have hge4 : 4 ≤ 2 ^ (u - 2) := by
          have : 4 ≤ u := by omega
          calc 4 = 2 ^ 2 := by norm_num
            _ ≤ 2 ^ (u - 2) := Nat.pow_le_pow_right (by decide : 1 ≤ 2) (by omega)
        omega
    subst hu_eq
    have hpow_lt : 2 ^ v < 2 ^ v' := by
      have hv_le : 2 ^ v ≤ 2 ^ u := Nat.pow_le_pow_right (by decide : 1 ≤ 2) (by omega)
      have hv'_le : 2 ^ v' ≤ 2 ^ u := Nat.pow_le_pow_right (by decide : 1 ≤ 2) (by omega)
      omega
    have hv_lt : v < v' := (Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp hpow_lt
    have hdiff_pow : d - d' = 2 ^ v' - 2 ^ v := by
      have hv_le : 2 ^ v ≤ 2 ^ u := Nat.pow_le_pow_right (by decide : 1 ≤ 2) (by omega)
      have hv'_le : 2 ^ v' ≤ 2 ^ u := Nat.pow_le_pow_right (by decide : 1 ≤ 2) (by omega)
      omega
    rcases hdiff24 with h2 | h4
    · -- d - d' = 2 forces v = 1, v' = 2
      have hv_eq1 : v = 1 := by
        by_contra hne1
        have h4d : 4 ∣ 2 ^ v' - 2 ^ v := by
          have h1 : 2 ^ 2 ∣ 2 ^ v' := Nat.pow_dvd_pow 2 (by omega)
          have h2' : 2 ^ 2 ∣ 2 ^ v := Nat.pow_dvd_pow 2 (by omega)
          simpa using Nat.dvd_sub h1 h2'
        omega
      subst hv_eq1
      have hv'_eq2 : v' = 2 := by
        have h2v' : 2 ^ v' = 4 := by norm_num at hdiff_pow; omega
        have := (Nat.pow_right_injective (by decide : 2 ≤ 2) : Function.Injective (2 ^ ·))
          (by simpa using h2v' : 2 ^ v' = 2 ^ 2)
        exact this
      subst hv'_eq2
      refine Or.inr (Or.inl ⟨h2, ⟨u, by omega, by simpa using hd_eq⟩, ?_⟩)
      apply not_exc_of_four_dvd
      have h1 : 4 ∣ 2 ^ u := by
        have := Nat.pow_dvd_pow 2 (show 2 ≤ u by omega)
        simpa using this
      rw [hd'_eq]
      exact Nat.dvd_sub h1 (by norm_num)
    · -- d - d' = 4 forces v = 2, v' = 3
      have hv_eq2 : v = 2 := by
        by_contra hne2
        by_cases hv1 : v = 1
        · subst hv1
          have h2v' : 2 ^ v' = 6 := by norm_num at hdiff_pow; omega
          have h4v' : 4 ∣ 2 ^ v' := by
            have := Nat.pow_dvd_pow 2 (show 2 ≤ v' by omega)
            simpa using this
          omega
        · have h8d : 8 ∣ 2 ^ v' - 2 ^ v := by
            have h1 : 2 ^ 3 ∣ 2 ^ v' := Nat.pow_dvd_pow 2 (by omega)
            have h2' : 2 ^ 3 ∣ 2 ^ v := Nat.pow_dvd_pow 2 (by omega)
            simpa using Nat.dvd_sub h1 h2'
          omega
      subst hv_eq2
      have hv'_eq3 : v' = 3 := by
        have h2v' : 2 ^ v' = 8 := by norm_num at hdiff_pow; omega
        have := (Nat.pow_right_injective (by decide : 2 ≤ 2) : Function.Injective (2 ^ ·))
          (by simpa using h2v' : 2 ^ v' = 2 ^ 3)
        exact this
      subst hv'_eq3
      refine Or.inr (Or.inr ⟨h4, ?_, ?_⟩)
      · apply not_exc_of_four_dvd
        have h1 : 4 ∣ 2 ^ u := by
          have := Nat.pow_dvd_pow 2 (show 2 ≤ u by omega)
          simpa using this
        rw [hd_eq]
        exact Nat.dvd_sub h1 (by norm_num)
      · apply not_exc_of_four_dvd
        have h1 : 4 ∣ 2 ^ u := by
          have := Nat.pow_dvd_pow 2 (show 2 ≤ u by omega)
          simpa using this
        rw [hd'_eq]
        exact Nat.dvd_sub h1 (by norm_num)

/-- Recursive tree representing a matched small-gap interval together with
all nested child small-gap intervals and the number `uncovered` of uncovered
strictly interior sites. -/
inductive SmallInterval : Type where
  | node (gap : Nat) (children : List SmallInterval) (uncovered : Nat)

namespace SmallInterval

def gap : SmallInterval → Nat
  | .node g _ _ => g

def children : SmallInterval → List SmallInterval
  | .node _ cs _ => cs

def uncovered : SmallInterval → Nat
  | .node _ _ t => t

def pairs : SmallInterval → Nat
  | .node _ cs _ => 1 + (cs.map pairs).sum

/-- Validity predicate encoding that every interval has a small collision gap
and its strictly interior sites partition into its child intervals plus `uncovered` sites. -/
def Valid : SmallInterval → Prop
  | .node g cs t =>
    IsSmallGap g ∧
    g = 1 + (cs.map (fun c => c.gap + 1)).sum + t ∧
    ∀ c ∈ cs, c.Valid

end SmallInterval

private lemma sum_pairs_bound :
    ∀ cs : List SmallInterval,
      (∀ c ∈ cs, 4 * c.pairs + 3 ≤ c.gap + 1) →
      4 * (cs.map SmallInterval.pairs).sum + 3 * cs.length ≤
        (cs.map (fun c => c.gap + 1)).sum
  | [], _ => by simp
  | c :: cs, h => by
    have hc : 4 * c.pairs + 3 ≤ c.gap + 1 := h c (by simp)
    have hcs := sum_pairs_bound cs (fun x hx => h x (by simp [hx]))
    simp only [List.map_cons, List.sum_cons, List.length_cons]
    omega

/-- Exact `bounded_spoke.md` small-gap induction: for every valid matched small interval
of gap `d` with `p` nested pairs, `d + 1 - 4p ≥ 3`, and `d + 1 - 4p ≥ 5` unless
`d = 2^u - 2`. -/
theorem small_interval_slack_bound (I : SmallInterval) (hV : I.Valid) :
    4 * I.pairs + 3 ≤ I.gap + 1 ∧ (¬ IsExcSmallGap I.gap → 4 * I.pairs + 5 ≤ I.gap + 1) := by
  match I with
  | .node d cs t =>
    simp only [SmallInterval.Valid] at hV
    rcases hV with ⟨hd, hfit, hcsV⟩
    simp only [SmallInterval.gap, SmallInterval.pairs]
    have hih : ∀ c ∈ cs,
        4 * c.pairs + 3 ≤ c.gap + 1 ∧ (¬ IsExcSmallGap c.gap → 4 * c.pairs + 5 ≤ c.gap + 1) := by
      intro c hc
      exact small_interval_slack_bound c (hcsV c hc)
    have hih3 : ∀ c ∈ cs, 4 * c.pairs + 3 ≤ c.gap + 1 := fun c hc => (hih c hc).1
    have hsum := sum_pairs_bound cs hih3
    match cs with
    | [] =>
      simp only [List.map_nil, List.sum_nil] at hfit ⊢
      constructor
      · have := small_gap_ge_six hd; omega
      · intro hexc; have := small_gap_nonexc_ge_twelve hd hexc; omega
    | [c] =>
      have hc := hih c (by simp)
      have hc_val : c.Valid := hcsV c (by simp)
      have hc_sg : IsSmallGap c.gap := by
        cases c with | node _ _ _ => simp only [SmallInterval.Valid] at hc_val; exact hc_val.1
      have hc_eq : d = c.gap + 2 + t := by
        simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil] at hfit
        omega
      have hc_lt : c.gap < d := by omega
      have hdiff := small_gap_diff_analysis hd hc_sg hc_lt
      simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil]
      rcases hdiff with h6 | ⟨h2, _hexc_d, hne_c⟩ | ⟨h4, _hne_d, hne_c⟩
      · have := hc.1; constructor <;> [omega; (intro _; omega)]
      · have hc5 := hc.2 hne_c
        constructor
        · omega
        · intro hne_d; exact absurd _hexc_d hne_d
      · have hc5 := hc.2 hne_c
        constructor <;> [omega; (intro _; omega)]
    | [c1, c2] =>
      have h1 := hih3 c1 (by simp)
      have h2 := hih3 c2 (by simp)
      have hv1 : c1.Valid := hcsV c1 (by simp)
      have hv2 : c2.Valid := hcsV c2 (by simp)
      have hs1 : IsSmallGap c1.gap := by
        cases c1 with | node _ _ _ => simp only [SmallInterval.Valid] at hv1; exact hv1.1
      have hs2 : IsSmallGap c2.gap := by
        cases c2 with | node _ _ _ => simp only [SmallInterval.Valid] at hv2; exact hv2.1
      have ht_odd : t % 2 = 1 := by
        have hev_d := small_gap_even hd
        have hev_1 := small_gap_even hs1
        have hev_2 := small_gap_even hs2
        simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil] at hfit
        omega
      simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil] at hfit ⊢
      constructor <;> [omega; (intro _; omega)]
    | c1 :: c2 :: c3 :: rest =>
      have hlen : 3 ≤ (c1 :: c2 :: c3 :: rest).length := by simp
      simp only [List.map_cons, List.sum_cons] at hfit hsum ⊢
      constructor <;> [omega; (intro _; omega)]
termination_by sizeOf I
decreasing_by
  simp_wf
  have := List.sizeOf_lt_of_mem hc
  omega

/-- A forest of valid disjoint small-gap intervals inside `L` sites contains at most `L / 4` pairs. -/
theorem small_forest_bound (fs : List SmallInterval) (L : Nat)
    (hV : ∀ c ∈ fs, c.Valid)
    (hfit : (fs.map (fun c => c.gap + 1)).sum ≤ L) :
    4 * (fs.map SmallInterval.pairs).sum ≤ L := by
  have h3 : ∀ c ∈ fs, 4 * c.pairs + 3 ≤ c.gap + 1 :=
    fun c hc => (small_interval_slack_bound c (hV c hc)).1
  have hsum := sum_pairs_bound fs h3
  omega

/-- Large-pair chain upper bound from `bounded_spoke.md`: for `r ≥ 2`,
`4 * (r * (r + 1) / 2 - 1) ≤ 5 * 2^(r - 1)`. -/
theorem large_pair_count_bound (r : Nat) (hr : 2 ≤ r) :
    4 * (r * (r + 1) / 2 - 1) ≤ 5 * 2 ^ (r - 1) := by
  by_cases hr2 : r = 2
  · subst hr2; norm_num
  · have hr3 : 3 ≤ r := by omega
    clear hr hr2
    induction r, hr3 using Nat.le_induction with
    | base => norm_num
    | succ k hk ih =>
      have hstep : (k + 1) * (k + 2) / 2 - 1 ≤ 2 * (k * (k + 1) / 2 - 1) := by
        have hev1 : 2 ∣ k * (k + 1) := by
          rcases Nat.even_or_odd k with ⟨m, hm⟩ | ⟨m, hm⟩
          · exact ⟨m * (k + 1), by rw [hm]; ring⟩
          · exact ⟨k * (m + 1), by rw [hm]; ring⟩
        have hev2 : 2 ∣ (k + 1) * (k + 2) := by
          rcases Nat.even_or_odd (k + 1) with ⟨m, hm⟩ | ⟨m, hm⟩
          · exact ⟨m * (k + 2), by rw [hm]; ring⟩
          · exact ⟨(k + 1) * (m + 1), by rw [show k + 2 = (k + 1) + 1 by omega, hm]; ring⟩
        rcases hev1 with ⟨a, ha⟩
        rcases hev2 with ⟨b, hb⟩
        have hdiv1 : k * (k + 1) / 2 = a := by omega
        have hdiv2 : (k + 1) * (k + 2) / 2 = b := by omega
        rw [hdiv1, hdiv2]
        have hpoly : (k + 1) * (k + 2) + 2 ≤ 2 * (k * (k + 1)) := by nlinarith
        have hge2 : 2 ≤ a := by nlinarith
        omega
      have hpow : 2 ^ k = 2 * 2 ^ (k - 1) := by
        conv_lhs => rw [show k = 1 + (k - 1) by omega, pow_add]
        norm_num
      simp only [Nat.add_sub_cancel] at ih ⊢
      calc
        4 * ((k + 1) * (k + 1 + 1) / 2 - 1)
            ≤ 4 * (2 * (k * (k + 1) / 2 - 1)) :=
              Nat.mul_le_mul_left 4 (by simpa [add_assoc] using hstep)
        _ = 2 * (4 * (k * (k + 1) / 2 - 1)) := by ring
        _ ≤ 2 * (5 * 2 ^ (k - 1)) := Nat.mul_le_mul_left 2 ih
        _ = 5 * 2 ^ k := by rw [hpow]; ring

/-- Single large-interval bound from `bounded_spoke.md`: given `q ≥ 1` nested large pairs
and remaining sites filled by small pairs (`4 * (p - q) ≤ d + 1 - 2q`), if `d + 1 ≥ 6q - 1`
then `3 * p ≤ d + 1`. -/
theorem spoke_noncrossing_collision_bound (d p q : Nat)
    (hq : 1 ≤ q)
    (hd : 6 * q - 1 ≤ d + 1)
    (hsmall : 4 * (p - q) ≤ d + 1 - 2 * q) :
    3 * p ≤ d + 1 := by
  omega

/-- Combined large-interval bound using `r = log₂ M` (`M = 2^r`, `r ≥ 2`). -/
theorem large_interval_three_p_le (r d p q : Nat)
    (hr : 2 ≤ r)
    (hq_pos : 1 ≤ q)
    (hq_ub : q ≤ r * (r + 1) / 2 - 1)
    (hd_gap : 5 * 2 ^ (r - 1) + 2 * (q - 1) + 1 ≤ d + 1)
    (hsmall : 4 * (p - q) ≤ d + 1 - 2 * q) :
    3 * p ≤ d + 1 := by
  have h4q : 4 * q ≤ 5 * 2 ^ (r - 1) :=
    (Nat.mul_le_mul_left 4 hq_ub).trans (large_pair_count_bound r hr)
  exact spoke_noncrossing_collision_bound d p q hq_pos (by omega) hsmall

/-- Summed band bound across disjoint top-level intervals in `6M - 1` sites. -/
theorem spoke_sum_bound {ι : Type*} (s : Finset ι) (p d : ι → Nat) (M : Nat)
    (hM : 1 ≤ M)
    (hband : ∀ i ∈ s, 3 * p i ≤ d i + 1)
    (hsum : ∑ i ∈ s, (d i + 1) ≤ 6 * M - 1) :
    ∑ i ∈ s, p i ≤ 2 * M - 1 ∧ ∑ i ∈ s, p i < 2 * M + 1 := by
  have h3 : 3 * ∑ i ∈ s, p i ≤ 6 * M - 1 := by
    calc
      3 * ∑ i ∈ s, p i = ∑ i ∈ s, 3 * p i := by rw [Finset.mul_sum]
      _ ≤ ∑ i ∈ s, (d i + 1) := Finset.sum_le_sum hband
      _ ≤ 6 * M - 1 := hsum
  omega

/-- Large-pair growth bound from `nested_power_spokes.md`:
for `r ≥ 9`, `7 * r * (r + 1) ≤ 2 * 2^r` (i.e. `r(r+1) ≤ 2M/7` for `M = 2^r`). -/
theorem nested_power_spokes_large_count (r : Nat) (hr : 9 ≤ r) :
    7 * r * (r + 1) ≤ 2 * 2 ^ r := by
  induction r, hr using Nat.le_induction with
  | base => norm_num
  | succ k hk ih =>
    have hstep : (k + 1) * (k + 2) ≤ 2 * (k * (k + 1)) := by nlinarith
    calc
      7 * (k + 1) * (k + 1 + 1)
          = 7 * ((k + 1) * (k + 2)) := by ring
      _ ≤ 7 * (2 * (k * (k + 1))) := Nat.mul_le_mul_left 7 hstep
      _ = 2 * (7 * k * (k + 1)) := by ring
      _ ≤ 2 * (2 * 2 ^ k) := Nat.mul_le_mul_left 2 ih
      _ = 2 * 2 ^ (k + 1) := by rw [pow_succ]; ring

/-- Pigeonhole repetition lower bound from `bounded_spoke.md` / `nested_power_spokes.md`:
`12M - 2` entries mapped into `[2, 10M - 2]` produce at least `2M + 1` collisions. -/
theorem spoke_collision_pigeonhole {M : Nat} (hM : 1 ≤ M)
    (f : Fin (12 * M - 2) → Fin (10 * M - 3)) :
    2 * M + 1 ≤ (12 * M - 2) - (Finset.univ.image f).card := by
  have hcard : (Finset.univ.image f).card ≤ 10 * M - 3 := by
    calc
      (Finset.univ.image f).card ≤ (Finset.univ : Finset (Fin (10 * M - 3))).card :=
        Finset.card_le_univ _
      _ = 10 * M - 3 := by simp
  omega

/-- Dyadic residue periodicity (`truncated_transfer.md`, line 74):
factor `H = 2^k * g` with `k = H.factorization 2` (`= multiplicity 2 H`) and odd `g`.
For any `j` with `k ≤ j + 1`, the power `2^(j + 1)` repeats modulo `H` with period
`ord = orderOf (2 : ZMod g)`, satisfying `1 ≤ ord ≤ g ≤ H`. -/
theorem dyadic_residue_period (H j : Nat) (hH : 1 ≤ H)
    (hj : H.factorization 2 ≤ j + 1) :
    let k := H.factorization 2
    let g := H / 2 ^ k
    let a := 2 ^ j
    let ord := orderOf (2 : ZMod g)
    (1 ≤ ord ∧ ord ≤ g ∧ g ≤ H) ∧
      (2 * a ≡ 2 * a * 2 ^ ord [MOD H]) ∧
      (∀ m : Nat, 2 ^ (j + 1) ≡ 2 ^ (j + 1 + m * ord) [MOD H]) := by
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  dsimp only
  set k := H.factorization 2 with hk_def
  set g := H / 2 ^ k with hg_def
  set a := 2 ^ j with ha_def
  set ord := orderOf (2 : ZMod g) with hord_def
  have hkm : k = multiplicity 2 H := (Nat.multiplicity_eq_factorization Nat.prime_two).symm
  have h2k_dvd : 2 ^ k ∣ H := by
    rw [hkm]
    exact pow_multiplicity_dvd 2 H
  have hH_eq : 2 ^ k * g = H := Nat.mul_div_cancel' h2k_dvd
  have hg_pos : 1 ≤ g := by
    cases hg : g with
    | zero =>
      rw [hg, mul_zero] at hH_eq
      omega
    | succ n => omega
  have hg_odd : ¬ 2 ∣ g := by
    intro h2g
    have hsucc_dvd : 2 ^ (k + 1) ∣ H := by
      rw [← hH_eq, pow_succ]
      exact Nat.mul_dvd_mul_left (2 ^ k) h2g
    have hle : k + 1 ≤ multiplicity 2 H :=
      (multiplicity_dvd_iff_le (by omega : H ≠ 0)).mp hsucc_dvd
    omega
  have hcop : Nat.Coprime 2 g := Nat.prime_two.coprime_iff_not_dvd.mpr hg_odd
  have : NeZero g := ⟨by omega⟩
  have hunit : IsUnit (2 : ZMod g) := (ZMod.isUnit_iff_coprime 2 g).mpr hcop
  rcases hunit with ⟨u, hu⟩
  have hord_eq : ord = orderOf u := by
    rw [hord_def, ← hu, orderOf_units]
  have hufin : IsOfFinOrder u := isOfFinOrder_of_finite u
  have hord_pos : 1 ≤ ord := by
    rw [hord_eq]
    exact Nat.succ_le_of_lt (orderOf_pos_iff.mpr hufin)
  have hord_le_g : ord ≤ g := by
    rw [hord_eq]
    have hdvd_card : orderOf u ∣ Fintype.card (ZMod g)ˣ := orderOf_dvd_card
    have hcard_pos : 0 < Fintype.card (ZMod g)ˣ := Fintype.card_pos
    have hle_card : orderOf u ≤ Fintype.card (ZMod g)ˣ := Nat.le_of_dvd hcard_pos hdvd_card
    have hcard_eq : Fintype.card (ZMod g)ˣ = Nat.totient g := ZMod.card_units_eq_totient g
    have htot_le : Nat.totient g ≤ g := Nat.totient_le g
    omega
  have hg_le_H : g ≤ H := by
    rw [← hH_eq]
    have h2k_pos : 1 ≤ 2 ^ k := Nat.one_le_pow k 2 (by decide)
    exact Nat.le_mul_of_pos_left g h2k_pos
  have hpow_zmod : (2 : ZMod g) ^ ord = 1 := by
    rw [hord_eq, ← hu, ← Units.val_pow_eq_pow_val, pow_orderOf_eq_one, Units.val_one]
  have hpow_mod_g : 2 ^ ord ≡ 1 [MOD g] := by
    rw [← ZMod.natCast_eq_natCast_iff]
    simpa [Nat.cast_pow, Nat.cast_one] using hpow_zmod
  have hmult_mod : ∀ m : Nat, 2 ^ (j + 1) ≡ 2 ^ (j + 1 + m * ord) [MOD H] := by
    intro m
    have hm_g : (2 ^ ord) ^ m ≡ 1 [MOD g] := by
      simpa [one_pow] using hpow_mod_g.pow m
    have hmul_H : 2 ^ (j + 1) * (2 ^ ord) ^ m ≡ 2 ^ (j + 1) * 1 [MOD 2 ^ k * g] := by
      have h1 : 2 ^ (j + 1) ≡ 0 [MOD 2 ^ k] := by
        rw [Nat.modEq_zero_iff_dvd]
        exact Nat.pow_dvd_pow 2 hj
      have hmod_2k : 2 ^ (j + 1) * (2 ^ ord) ^ m ≡ 2 ^ (j + 1) * 1 [MOD 2 ^ k] := by
        have ha1 : 2 ^ (j + 1) * (2 ^ ord) ^ m ≡ 0 [MOD 2 ^ k] := by
          rw [Nat.modEq_zero_iff_dvd]
          exact dvd_mul_of_dvd_left (Nat.pow_dvd_pow 2 hj) _
        have ha2 : 2 ^ (j + 1) * 1 ≡ 0 [MOD 2 ^ k] := by simpa using h1
        exact ha1.trans ha2.symm
      have hmod_g : 2 ^ (j + 1) * (2 ^ ord) ^ m ≡ 2 ^ (j + 1) * 1 [MOD g] :=
        Nat.ModEq.mul_left (2 ^ (j + 1)) hm_g
      exact (Nat.modEq_and_modEq_iff_modEq_mul (hcop.pow_left k)).mp ⟨hmod_2k, hmod_g⟩
    rw [hH_eq] at hmul_H
    have heq : 2 ^ (j + 1) * (2 ^ ord) ^ m = 2 ^ (j + 1 + m * ord) := by
      rw [← pow_mul, mul_comm ord m, ← pow_add]
    rw [heq, mul_one] at hmul_H
    exact hmul_H.symm
  refine ⟨⟨hord_pos, hord_le_g, hg_le_H⟩, ?_, hmult_mod⟩
  have h1 := hmult_mod 1
  have hL : 2 * a = 2 ^ (j + 1) := by simp [a, pow_succ']
  rw [hL, ← pow_add]
  simpa [one_mul] using h1

/-! ### Exact Transfer Thresholds (`truncated_transfer.md`) -/

/-- Exact kernel-checked threshold `2^8424 < 16848^600` (via 24th-power reduction). -/
theorem threshold_8424 : 2 ^ 8424 < 16848 ^ 600 := by
  have hbase : 2 ^ 351 < 16848 ^ 25 := by
    rw [show 2 ^ 351 = 2 ^ 175 * 2 ^ 176 by rw [← pow_add]]
    norm_num
  have hpow := Nat.pow_lt_pow_left hbase (by decide : 24 ≠ 0)
  have hL : (2 ^ 351) ^ 24 = 2 ^ 8424 := by rw [← pow_mul]
  have hR : (16848 ^ 25) ^ 24 = 16848 ^ 600 := by rw [← pow_mul]
  rwa [hL, hR] at hpow

/-- Exact kernel-checked threshold `2^8425 > 16850^600` (via 25th-power reduction). -/
theorem threshold_8425 : 2 ^ 8425 > 16850 ^ 600 := by
  have hbase : 16850 ^ 24 < 2 ^ 337 := by
    rw [show 2 ^ 337 = 2 ^ 168 * 2 ^ 169 by rw [← pow_add]]
    norm_num
  have hpow := Nat.pow_lt_pow_left hbase (by decide : 25 ≠ 0)
  have hL : (16850 ^ 24) ^ 25 = 16850 ^ 600 := by rw [← pow_mul]
  have hR : (2 ^ 337) ^ 25 = 2 ^ 8425 := by rw [← pow_mul]
  rwa [hL, hR] at hpow

/-- Exact kernel-checked threshold `2^8427 > 16854^600` (via compact 25th-power bound). -/
theorem threshold_8427 : 2 ^ 8427 > 16854 ^ 600 := by
  have h25 : 100 * 16854 ^ 25 < 203 * 2 ^ 350 := by
    rw [show 2 ^ 350 = 2 ^ 175 * 2 ^ 175 by rw [← pow_add]]
    norm_num
  have h200 := Nat.pow_lt_pow_left h25 (by decide : 8 ≠ 0)
  have hcoeff : 203 ^ 8 < 512 * 100 ^ 8 := by norm_num
  have hstep : 100 ^ 8 * 16854 ^ 200 < 100 ^ 8 * 2 ^ 2809 := by
    have hL : (100 * 16854 ^ 25) ^ 8 = 100 ^ 8 * 16854 ^ 200 := by
      rw [mul_pow, ← pow_mul]
    have hR : (203 * 2 ^ 350) ^ 8 = 203 ^ 8 * 2 ^ 2800 := by
      rw [mul_pow, ← pow_mul]
    have hR2 : 203 ^ 8 * 2 ^ 2800 < 512 * 100 ^ 8 * 2 ^ 2800 :=
      Nat.mul_lt_mul_of_pos_right hcoeff (Nat.two_pow_pos 2800)
    have hR3 : 512 * 100 ^ 8 * 2 ^ 2800 = 100 ^ 8 * 2 ^ 2809 := by
      rw [show (512 : Nat) = 2 ^ 9 by norm_num, mul_comm (2 ^ 9) (100 ^ 8), mul_assoc, ← pow_add]
    rw [hL, hR] at h200
    exact h200.trans (hR2.trans_eq hR3)
  have hbase : 16854 ^ 200 < 2 ^ 2809 := Nat.lt_of_mul_lt_mul_left hstep
  have hpow := Nat.pow_lt_pow_left hbase (by decide : 3 ≠ 0)
  have hL : (16854 ^ 200) ^ 3 = 16854 ^ 600 := by rw [← pow_mul]
  have hR : (2 ^ 2809) ^ 3 = 2 ^ 8427 := by rw [← pow_mul]
  rwa [hL, hR] at hpow

/-- Local comparison order budget `2 * (2808 + 2 + 1) - 1 = 5621`. -/
theorem budget_5621 : 2 * (2808 + 2 + 1) - 1 = 5621 := by norm_num

/-- Power-of-two spoke bound: `6 * 2^r ≤ 2809` forces `2^r ≤ 256`. -/
theorem spoke_M_le_256 : ∀ r : Nat, 6 * 2 ^ r ≤ 2809 → 2 ^ r ≤ 256 := by
  intro r hr
  have hr8 : r ≤ 8 := by
    by_contra hgt
    have h9 : 9 ≤ r := by omega
    have hpow : 512 ≤ 2 ^ r := by
      calc 512 = 2 ^ 9 := by norm_num
        _ ≤ 2 ^ r := Nat.pow_le_pow_right (by decide : 1 ≤ 2) h9
    omega
  calc 2 ^ r ≤ 2 ^ 8 := Nat.pow_le_pow_right (by decide : 1 ≤ 2) hr8
    _ = 256 := by norm_num

/-- Modulus upper bound: `H ∣ 2s` with `1 ≤ s ≤ 2809` forces `H ≤ 5618`. -/
theorem modulus_H_le_5618 : ∀ s H : Nat, 1 ≤ s → s ≤ 2809 → H ∣ 2 * s → H ≤ 5618 := by
  intro s H hs1 hs2 hdvd
  have hle : H ≤ 2 * s := Nat.le_of_dvd (by omega) hdvd
  omega

private lemma logb_pow_lt_logb_pow (x y : ℝ) (hx : 0 < x) (hy : 0 < y) (m n : Nat) :
    (m : ℝ) * Real.logb 2 x < (n : ℝ) * Real.logb 2 y ↔ x ^ m < y ^ n := by
  rw [← Real.logb_pow, ← Real.logb_pow]
  exact Real.logb_lt_logb_iff (by norm_num : (1 : ℝ) < 2) (pow_pos hx m) (pow_pos hy n)

/-- Equivalence relating `f(s) = s / (100 * log₂(2s)) > 6` to `(2s)^600 < 2^s`. -/
theorem f_gt_six_iff (s : Nat) (hs : 1 ≤ s) :
    (6 : ℝ) < (s : ℝ) / (100 * Real.logb 2 (2 * (s : ℝ))) ↔ (2 * s) ^ 600 < 2 ^ s := by
  have h2s_gt1 : (1 : ℝ) < 2 * (s : ℝ) := by
    have : (1 : ℝ) ≤ (s : ℝ) := by exact_mod_cast hs
    linarith
  have hlog_pos : 0 < Real.logb 2 (2 * (s : ℝ)) :=
    Real.logb_pos (by norm_num : (1 : ℝ) < 2) h2s_gt1
  have hden_pos : 0 < 100 * Real.logb 2 (2 * (s : ℝ)) := mul_pos (by norm_num) hlog_pos
  rw [lt_div_iff₀ hden_pos]
  have h2s_pos : (0 : ℝ) < 2 * (s : ℝ) := by linarith
  have hmain := logb_pow_lt_logb_pow (2 * (s : ℝ)) 2 h2s_pos (by norm_num) 600 s
  rw [Real.logb_self_eq_one (by norm_num : (1 : ℝ) < 2), mul_one] at hmain
  have hL : 6 * (100 * Real.logb 2 (2 * (s : ℝ))) = ((600 : Nat) : ℝ) * Real.logb 2 (2 * (s : ℝ)) := by
    norm_num; ring
  rw [hL, hmain]
  have hcastL : (((2 * s) ^ 600 : Nat) : ℝ) = (2 * (s : ℝ)) ^ (600 : Nat) := by
    rw [Nat.cast_pow, Nat.cast_mul, Nat.cast_ofNat]
  have hcastR : ((2 ^ s : Nat) : ℝ) = (2 : ℝ) ^ s := by
    rw [Nat.cast_pow, Nat.cast_ofNat]
  rw [← hcastL, ← hcastR]
  exact Nat.cast_lt

/-- Equivalence relating `f(s) = s / (100 * log₂(2s)) < 6` to `2^s < (2s)^600`. -/
theorem f_lt_six_iff (s : Nat) (hs : 1 ≤ s) :
    (s : ℝ) / (100 * Real.logb 2 (2 * (s : ℝ))) < (6 : ℝ) ↔ 2 ^ s < (2 * s) ^ 600 := by
  have h2s_gt1 : (1 : ℝ) < 2 * (s : ℝ) := by
    have : (1 : ℝ) ≤ (s : ℝ) := by exact_mod_cast hs
    linarith
  have hlog_pos : 0 < Real.logb 2 (2 * (s : ℝ)) :=
    Real.logb_pos (by norm_num : (1 : ℝ) < 2) h2s_gt1
  have hden_pos : 0 < 100 * Real.logb 2 (2 * (s : ℝ)) := mul_pos (by norm_num) hlog_pos
  rw [div_lt_iff₀ hden_pos]
  have h2s_pos : (0 : ℝ) < 2 * (s : ℝ) := by linarith
  have hmain := logb_pow_lt_logb_pow 2 (2 * (s : ℝ)) (by norm_num) h2s_pos s 600
  rw [Real.logb_self_eq_one (by norm_num : (1 : ℝ) < 2), mul_one] at hmain
  have hR : 6 * (100 * Real.logb 2 (2 * (s : ℝ))) = ((600 : Nat) : ℝ) * Real.logb 2 (2 * (s : ℝ)) := by
    norm_num; ring
  rw [hR, hmain]
  have hcastL : ((2 ^ s : Nat) : ℝ) = (2 : ℝ) ^ s := by
    rw [Nat.cast_pow, Nat.cast_ofNat]
  have hcastR : (((2 * s) ^ 600 : Nat) : ℝ) = (2 * (s : ℝ)) ^ (600 : Nat) := by
    rw [Nat.cast_pow, Nat.cast_mul, Nat.cast_ofNat]
  rw [← hcastL, ← hcastR]
  exact Nat.cast_lt

/-- Exact real certification of `f(3 * 2809) > 6` from `threshold_8427`. -/
theorem f_ratio_three_2809 :
    (6 : ℝ) < (3 * 2809 : ℝ) / (100 * Real.logb 2 (2 * (3 * 2809))) := by
  have hnat : (2 * 8427) ^ 600 < 2 ^ 8427 := by
    have : 2 * 8427 = 16854 := by decide
    rw [this]
    exact threshold_8427
  have h := (f_gt_six_iff 8427 (by decide)).mpr hnat
  have heq : (3 * 2809 : ℝ) = (8427 : ℝ) := by norm_num
  rw [heq]
  exact h

/-- Exact real certification of `f(8425) > 6` from `threshold_8425`. -/
theorem f_ratio_8425_gt_six :
    (6 : ℝ) < (8425 : ℝ) / (100 * Real.logb 2 (2 * 8425)) := by
  have hnat : (2 * 8425) ^ 600 < 2 ^ 8425 := by
    have : 2 * 8425 = 16850 := by decide
    rw [this]
    exact threshold_8425
  exact (f_gt_six_iff 8425 (by decide)).mpr hnat

/-- Exact real certification of `f(8424) < 6` from `threshold_8424`. -/
theorem f_ratio_8424_lt_six :
    (8424 : ℝ) / (100 * Real.logb 2 (2 * 8424)) < (6 : ℝ) := by
  have hnat : 2 ^ 8424 < (2 * 8424) ^ 600 := by
    have : 2 * 8424 = 16848 := by decide
    rw [this]
    exact threshold_8424
  exact (f_lt_six_iff 8424 (by decide)).mpr hnat

/-! ## Axiom Verification for All Exported Root Theorems -/

#print axioms pruning_boundary_subadd
#print axioms pruning_seq_boundary_subadd
#print axioms pruning_union_bound
#print axioms pruning_union_bound_half
#print axioms pruning_union_bound_rel
#print axioms pruning_total_charge_bound
#print axioms pruning_seq_union_bound
#print axioms pruning_next_set_bound
#print axioms doubling_rounds_bound
#print axioms doubling_rounds_le_log
#print axioms two_mul_phi_eq_zero
#print axioms anchorPhi_indep_of_walk
#print axioms anchorPhi_root_eq_zero
#print axioms walk_length_mod_eq_phi_add
#print axioms modulus_divides_subgraph
#print axioms odd_part_modulus_step
#print axioms gcd_period_update
#print axioms max_period_divides_subgraph
#print axioms small_interval_slack_bound
#print axioms small_forest_bound
#print axioms large_pair_count_bound
#print axioms spoke_noncrossing_collision_bound
#print axioms large_interval_three_p_le
#print axioms spoke_sum_bound
#print axioms nested_power_spokes_large_count
#print axioms spoke_collision_pigeonhole
#print axioms dyadic_residue_period
#print axioms threshold_8424
#print axioms threshold_8425
#print axioms threshold_8427
#print axioms budget_5621
#print axioms spoke_M_le_256
#print axioms modulus_H_le_5618
#print axioms f_gt_six_iff
#print axioms f_lt_six_iff
#print axioms f_ratio_three_2809
#print axioms f_ratio_8425_gt_six
#print axioms f_ratio_8424_lt_six

end Clarence
