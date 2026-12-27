import Std

/-!
Numerical part of the neutral rescaling in chorded_hexagons.md.
The graph supplies the marked intervals, their privacy and realized prices.
The statements here do not formalize the fan or enumerate the rows.
-/
namespace Erdos64.NeutralScaling

def Power (p : Nat) : Prop := ∃ t : Nat, p = 2^t

theorem doubles {s t : Nat} (hs : Power s) (ht : Power t) (lt : s < t) :
    2*s ≤ t := by
  obtain ⟨a, rfl⟩ := hs
  obtain ⟨b, rfl⟩ := ht
  have h : a+1 ≤ b := by
    by_cases h' : b ≤ a
    · have := Nat.pow_le_pow_right (show 0 < 2 by decide) h'
      omega
    · omega
  have := Nat.pow_le_pow_right (show 0 < 2 by decide) h
  rw [Nat.pow_succ] at this
  omega

theorem twice {s : Nat} (hs : Power s) : Power (2*s) := by
  obtain ⟨a,rfl⟩ := hs
  exact ⟨a+1, by rw [Nat.pow_succ, Nat.mul_comm]⟩

/-- If neither full-menu test suffices, the old H and positive R counts
lie in the finite box. The estimate is twice the slack, without fractions. -/
theorem finite_box {k a : Nat} {sl : Int}
    (estimate : (k : Int) - 30 + 4*(a:Int) ≤ 2*sl)
    (manyH : k ≥ 60 → sl < 7) (manyA : a ≥ 3 → sl < 10) :
    k ≤ 59 ∧ a ≤ 12 := by omega

theorem mixed_joint {k : Nat} {sl : Int} (large : 54 ≤ k)
    (estimate : (k : Int)-6-32 ≤ 2*sl) : 8 ≤ sl := by omega

/-- Exact parameterization of r>0 misses with adjacent powers d,2d. -/
theorem single_window {r l h d : Nat}
    (upper : 6*r+h < 2*d) (lower : d < 3*r+l) :
    3*r < d ∧ ∃ b : Nat, 1 ≤ b ∧ 2*b+h < 2*l ∧ 3*r+l = d+b := by
  exact ⟨by omega, 3*r+l-d, by omega, by omega, by omega⟩

theorem label_error {r c l d : Nat}
    (size : l ≤ 256) (low : 3*r < d) (high : d < 3*r+l)
    (adjust : c ≤ r+1 ∧ r ≤ c+1) :
    d ≤ 3*c+259 ∧ 3*c ≤ d+3 ∧ (d ≤ 512 → 3*c ≤ 515) := by omega

/-- An interior link on the common reference path excludes at most the
younger landing's own neutral turn. -/
theorem link_error {y o r a b : Nat}
    (ay : a ≤ 3*y+259 ∧ 3*y ≤ a+515)
    (bo : b ≤ 3*o+259 ∧ 3*o ≤ b+515)
    (edge : y+r ≤ o ∧ o ≤ y+r+1)
    (order : a ≤ b) :
    b-a ≤ 3*r+800 ∧ 3*r ≤ b-a+800 := by omega

theorem two_large_error {y o r a b : Nat}
    (ay : a ≤ 3*y+259 ∧ 3*y ≤ a+3)
    (bo : b ≤ 3*o+259 ∧ 3*o ≤ b+3)
    (edge : y+r ≤ o ∧ o ≤ y+r+1)
    (order : a ≤ b) :
    b-a ≤ 3*r+270 ∧ 3*r ≤ b-a+270 := by omega

theorem separated_hits {r l a b : Nat} (large : 1024 ≤ a)
    (spread : 4*a ≤ b) (low : b-a ≤ 3*r+270)
    (high : 3*r ≤ b-a+270) (cost : l ≤ 256) :
    1 ≤ r ∧ 3*r+l ≤ b ∧ b ≤ 6*r := by omega

theorem adjacent_labels {a b : Nat} (ha : Power a) (hb : Power b)
    (order : a < b) (nospread : b < 4*a) : b = 2*a := by
  have h := doubles ha hb order
  by_cases d : 2*a < b
  · have := doubles (twice ha) hb d
    omega
  · omega

theorem label_compression {p : Nat} (large : 16 ≤ p) :
    ∃ k d : Nat, (d = 16384 ∨ d = 32768) ∧ 2^p = 4^k*d := by
  let k := (p-14)/2
  have eq : p = 2*k+14 ∨ p = 2*k+15 := by unfold k; omega
  rcases eq with eq|eq
  · refine ⟨k, 16384, Or.inl rfl, ?_⟩
    rw [eq,Nat.pow_add,Nat.pow_mul]
  · refine ⟨k, 32768, Or.inr rfl, ?_⟩
    rw [eq,Nat.pow_add,Nat.pow_mul]

theorem integral_shift (d k : Nat) : ∃ t : Nat, 4^k*d = d+3*t := by
  induction k with
  | zero => exact ⟨0, by simp⟩
  | succ k ih =>
    obtain ⟨t, ht⟩ := ih
    refine ⟨d+4*t, ?_⟩
    rw [Nat.pow_succ, Nat.mul_right_comm, ht]
    omega

/-- Strict order and short gaps are separated even on the compressed scale. -/
theorem farther {a b y o small : Nat} (late : a+8192 ≤ b)
    (lo : b ≤ 3*o+259) (hi : 3*y ≤ a+515) (short : small ≤ 72) :
    y+small+2 < o := by omega

/-- The only two possible positive level increments are equal when
there are two. A selected support need not use both. -/
theorem jump_choices {d u v : Nat} (level : Power d)
    (left : u = 0 ∨ u = d) (right : v = 0 ∨ v = d)
    (nonzero : 0 < u+v) : Power (u+v) := by
  rcases (show u+v=d ∨ u+v=2*d by omega) with eq|eq
  · rw [eq]
    exact level
  · rw [eq]
    exact twice level

theorem scaled_window {n r l h : Nat}
    (large : 8192 ≤ n)
    (lo : n ≤ 3*r+2*800) (hi : 3*r ≤ n+8*800)
    (other : h ≤ 1200) :
    1 ≤ r ∧ n < 2*(3*r+l) ∧ 6*r+h < 4*n := by omega

theorem hit_is_central {n p l u : Nat} (dn : Power n) (dp : Power p)
    (lower : n < 2*l) (upper : u < 4*n)
    (inside : l ≤ p ∧ p ≤ u) : p=n ∨ p=2*n := by
  by_cases small : p < n
  · have := doubles dp dn small
    omega
  by_cases high : 2*n < p
  · have := doubles (twice dn) dp high
    omega
  by_cases eq : p=n
  · exact Or.inl eq
  have := doubles dn dp (by omega)
  omega

/-- Restoring the scale increases the lower endpoint by d and the upper
by 2d. It preserves a hit whenever the new central value is dyadic. -/
theorem lift_hit {n p l u d : Nat} (dn : Power n) (dp : Power p)
    (lower : n < 2*l) (upper : u < 4*n)
    (inside : l ≤ p ∧ p ≤ u) (bigger : Power (n+d)) :
    ∃ q : Nat, Power q ∧ l+d ≤ q ∧ q ≤ u+2*d := by
  rcases hit_is_central dn dp lower upper inside with eq|eq
  · exact ⟨n+d, bigger, by omega, by omega⟩
  · exact ⟨2*(n+d), twice bigger, by omega, by omega⟩

#print axioms finite_box
#print axioms mixed_joint
#print axioms single_window
#print axioms label_error
#print axioms link_error
#print axioms two_large_error
#print axioms separated_hits
#print axioms adjacent_labels
#print axioms label_compression
#print axioms integral_shift
#print axioms farther
#print axioms jump_choices
#print axioms scaled_window
#print axioms hit_is_central
#print axioms lift_hit
end Erdos64.NeutralScaling
