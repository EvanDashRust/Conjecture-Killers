import Std

namespace PolygonLifts

def Attains (n : Nat) : List Nat → Nat → Prop
  | [], total => total = 0
  | d :: ds, total => ∃ rest, Attains n ds rest ∧
      (total = rest + (d+1) ∨ total = rest + (n-d+1))

def Universal (n : Nat) : Prop :=
  ∀ (k : Nat) (ds : List Nat), 2 ≤ k → ds.length = 2^k →
    (∀ d ∈ ds, 1 ≤ d ∧ d < n) → ∃ j : Nat, 2 ≤ j ∧ Attains n ds (2^j)

private theorem multiple_four_of_power {j : Nat} (hj : 2 ≤ j) :
    ∃ x : Nat, 2^j = x*4 := by
  refine ⟨2^(j-2), ?_⟩
  have hj' : j - 2 + 2 = j := by omega
  calc
    2^j = 2^(j-2+2) := by rw [hj']
    _ = _ := by rw [Nat.pow_add]

private theorem multiple_sixteen_of_power {j : Nat} (hj : 4 ≤ j) :
    ∃ x : Nat, 2^j = x*16 := by
  refine ⟨2^(j-4), ?_⟩
  have hj' : j - 4 + 4 = j := by omega
  calc
    2^j = 2^(j-4+4) := by rw [hj']
    _ = _ := by rw [Nat.pow_add]

theorem necessary {n : Nat} (hn : 3 ≤ n) (h : Universal n) : n = 3 ∨ n = 5 := by
  by_cases he : n % 2 = 0
  · obtain ⟨j, hj, a⟩ := h 2 [1,1,1,2] (by decide) (by decide) (by
      simp only [List.mem_cons, List.not_mem_nil, or_false]
      intro d hd
      omega)
    obtain ⟨x, hx⟩ := multiple_four_of_power hj
    simp only [Attains] at a
    obtain ⟨a1, ⟨a2, ⟨a3, ⟨a4, rfl, ha4⟩, ha3⟩, ha2⟩, ha1⟩ := a
    omega
  · by_cases hl : n < 7
    · omega
    obtain ⟨j, hj, a⟩ := h 2 [5,5,5,5] (by decide) (by decide) (by
      simp only [List.mem_cons, List.not_mem_nil, or_false]
      intro d hd
      omega)
    simp only [Attains] at a
    obtain ⟨a1, ⟨a2, ⟨a3, ⟨a4, rfl, ha4⟩, ha3⟩, ha2⟩, ha1⟩ := a
    by_cases hs : j < 4
    · have hj' : j = 2 ∨ j = 3 := by omega
      rcases hj' with rfl | rfl <;> simp at ha1 <;> omega
    · obtain ⟨x, hx⟩ := multiple_sixteen_of_power (by omega : 4 ≤ j)
      omega

end PolygonLifts
