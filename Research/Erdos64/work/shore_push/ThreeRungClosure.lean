import Mathlib.Combinatorics.SimpleGraph.Paths

namespace Erdos64.ThreeRungClosure

open SimpleGraph

/-- An interval of even increments on actual simple cycles in the host. -/
def Realizes {V : Type*} (G : SimpleGraph V) (base pairs : ℕ) : Prop :=
  ∀ k ≤ pairs, ∃ x : V, ∃ c : G.Walk x x, c.IsCycle ∧ c.length = base + 2 * k

/-- Three rungs sampled at rail sums near zero, `d - 10*w`, and
`2*d - 20*w` contain a physical dyadic whenever their three rectangle
circuits each support the stated number of independent two-edge gains. -/
theorem dyadic_of_three_rungs {V : Type*} {G : SimpleGraph V}
    (h w p q r₀ r₁ r₂ : ℕ) (hh : 2 ≤ h)
    (hp₁ : 2^h ≤ p + 10*w) (hp₂ : p + 10*w ≤ 2^h + 2*w)
    (hq₁ : 2 * 2^h ≤ q + 20*w) (hq₂ : q + 20*w ≤ 2 * 2^h + 2*w)
    (hpq : p ≤ q) (h₀ : r₀ ≤ w) (h₁ : r₁ ≤ w) (h₂ : r₂ ≤ w)
    (c₀₁ : Realizes G (p + r₀ + r₁) (11*w))
    (c₀₂ : Realizes G (q + r₀ + r₂) (11*w))
    (c₁₂ : Realizes G (q - p + r₁ + r₂) (11*w)) :
    ∃ k ≥ 2, ∃ x : V, ∃ c : G.Walk x x, c.IsCycle ∧ c.length = 2^k := by
  have he : 2^h % 2 = 0 := by
    cases h with
    | zero => omega
    | succ h => rw [pow_succ]; omega
  by_cases h01 : (p + r₀ + r₁) % 2 = 0
  · obtain ⟨x, c, hc, hl⟩ := c₀₁ ((2^h - (p + r₀ + r₁)) / 2) (by omega)
    exact ⟨h, hh, x, c, hc, by omega⟩
  by_cases h02 : (q + r₀ + r₂) % 2 = 0
  · obtain ⟨x, c, hc, hl⟩ := c₀₂ ((2 * 2^h - (q + r₀ + r₂)) / 2) (by omega)
    exact ⟨h+1, by omega, x, c, hc, by rw [pow_succ]; omega⟩
  · have h12 : (q-p+r₁+r₂) % 2 = 0 := by omega
    obtain ⟨x, c, hc, hl⟩ := c₁₂ ((2^h - (q-p+r₁+r₂)) / 2) (by omega)
    exact ⟨h, hh, x, c, hc, by omega⟩

#print axioms dyadic_of_three_rungs

end Erdos64.ThreeRungClosure
