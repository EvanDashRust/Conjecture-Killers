import Mathlib.Combinatorics.SimpleGraph.Paths
import Mathlib.Data.Nat.ModEq

namespace Erdos64.TerminalProgression

open SimpleGraph

/-- An interval contains a dyadic of a prescribed recurring residue when its
upper end accommodates the next appearance of that residue. -/
theorem power_in_interval (m b h lo hi : ℕ) (hb : 2 ≤ b) (hh : 1 ≤ h)
    (hfirst : 2^b ≤ hi) (hspan : 2^h * lo ≤ hi)
    (hperiod : 2^(b+h) ≡ 2^b [MOD m]) :
    ∃ k ≥ 2, lo ≤ 2^k ∧ 2^k ≤ hi ∧ 2^k ≡ 2^b [MOD m] := by
  have appears : ∃ j : ℕ, lo ≤ 2^(b+h*j) := by
    refine ⟨lo, ?_⟩
    have he : lo ≤ b + h*lo := by
      have := Nat.mul_le_mul_right lo hh
      simp only [Nat.one_mul] at this
      omega
    exact le_trans (Nat.lt_two_pow_self (n := lo)).le (Nat.pow_le_pow_right (by decide) he)
  let j := Nat.find appears
  have least : lo ≤ 2^(b+h*j) := Nat.find_spec appears
  have upper : 2^(b+h*j) ≤ hi := by
    cases hj : j with
    | zero => simpa using hfirst
    | succ i =>
      have hprev : i < Nat.find appears := by change i < j; omega
      have small : 2^(b+h*i) < lo := Nat.lt_of_not_ge (Nat.find_min appears hprev)
      rw [Nat.mul_succ, ← Nat.add_assoc, pow_add, Nat.mul_comm]
      exact le_trans (Nat.mul_le_mul_left _ small.le) hspan
  have periodic (i : ℕ) : 2^(b+h*i) ≡ 2^b [MOD m] := by
    induction i with
    | zero => simp [Nat.ModEq]
    | succ i ih =>
      rw [Nat.mul_succ, ← Nat.add_assoc, pow_add]
      exact (ih.mul_right (2^h)).trans (by simpa only [pow_add] using hperiod)
  exact ⟨b+h*j, by omega, least, upper, periodic j⟩

/-- A fixed physical path can be closed by a compatible return. The
congruence and interval refer to the full cycle length, including the path. -/
theorem close_terminal_path {V : Type*} {G : SimpleGraph V} {s t : V}
    (P : G.Walk s t) (hp : P.IsPath) (m b h lo hi : ℕ)
    (hb : 2 ≤ b) (hh : 1 ≤ h) (hfirst : 2^b ≤ hi) (hspan : 2^h * lo ≤ hi)
    (hperiod : 2^(b+h) ≡ 2^b [MOD m])
    (returns : ∀ d, lo ≤ d → d ≤ hi → d ≡ 2^b [MOD m] →
      ∃ Q : G.Walk t s, Q.IsPath ∧ P.support.tail.Disjoint Q.support.tail ∧
        P.length + Q.length = d) :
    ∃ k ≥ 2, ∃ C : G.Walk s s, C.IsCycle ∧ C.length = 2^k := by
  obtain ⟨k, hk, hlow, hhigh, hres⟩ := power_in_interval m b h lo hi hb hh hfirst hspan hperiod
  obtain ⟨Q, hq, hdis, hlen⟩ := returns _ hlow hhigh hres
  have hfour : 4 ≤ 2^k := (Nat.pow_le_pow_right (by decide : 0 < 2) hk : 2^2 ≤ 2^k)
  exact ⟨k, hk, P.append Q, hp.isCycle_append hq hdis (by omega), by simpa using hlen⟩

#print axioms power_in_interval
#print axioms close_terminal_path

end Erdos64.TerminalProgression
