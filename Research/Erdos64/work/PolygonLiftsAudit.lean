import Std

/-!
# Lifting a cycle through disjoint polygons

For each polygon, the list records the clockwise distance between its two
attachment vertices. A traversal uses one of the two arcs and one outgoing
edge. Thus the possible contributions are `d+1` and `n-d+1`.
-/

namespace PolygonLifts

def Attains (n : Nat) : List Nat → Nat → Prop
  | [], total => total = 0
  | d :: ds, total =>
    ∃ rest, Attains n ds rest ∧
      (total = rest + (d+1) ∨ total = rest + (n-d+1))

/-- Every permissible placement on every dyadic cycle admits a dyadic lift. -/
def Universal (n : Nat) : Prop :=
  ∀ (k : Nat) (ds : List Nat), 2 ≤ k → ds.length = 2^k →
    (∀ d ∈ ds, 1 ≤ d ∧ d < n) →
    ∃ j : Nat, 2 ≤ j ∧ Attains n ds (2^j)

private theorem triangle_short (ds : List Nat) (valid : ∀ d ∈ ds, 1 ≤ d ∧ d < 3) :
    Attains 3 ds (2 * ds.length) := by
  induction ds with
  | nil => rfl
  | cons d ds ih =>
    have hd := valid d (by simp)
    refine ⟨_, ih (fun x hx => valid x (by simp [hx])), ?_⟩
    simp only [List.length_cons]
    omega

theorem triangles : Universal 3 := by
  intro k ds hk hm valid
  refine ⟨k+1, by omega, ?_⟩
  have h := triangle_short ds valid
  rwa [Nat.pow_succ, ← hm, Nat.mul_comm]

/-- The two counts record adjacent and nonadjacent pairs of pentagon ports. -/
private inductive Pattern : List Nat → Nat → Nat → Prop where
  | nil : Pattern [] 0 0
  | adjacent {d ds a b} : (d = 1 ∨ d = 4) → Pattern ds a b → Pattern (d::ds) (a+1) b
  | diagonal {d ds a b} : (d = 2 ∨ d = 3) → Pattern ds a b → Pattern (d::ds) a (b+1)

private theorem count_pattern (ds : List Nat) (valid : ∀ d ∈ ds, 1 ≤ d ∧ d < 5) :
    ∃ a b, Pattern ds a b ∧ a+b = ds.length := by
  induction ds with
  | nil => exact ⟨0, 0, .nil, rfl⟩
  | cons d ds ih =>
    have hd := valid d (by simp)
    obtain ⟨a, b, pat, hab⟩ := ih (fun x hx => valid x (by simp [hx]))
    by_cases adj : d = 1 ∨ d = 4
    · exact ⟨_, _, .adjacent adj pat, by simp; omega⟩
    · exact ⟨_, _, .diagonal (by omega) pat, by simp; omega⟩

/-- Starting with the long arcs, shorten i adjacent and j diagonal turns. -/
private theorem realize {ds : List Nat} {a b : Nat} (pat : Pattern ds a b)
    (i j : Nat) (hi : i ≤ a) (hj : j ≤ b) :
    Attains 5 ds (5*a + 4*b - 3*i - j) := by
  induction pat generalizing i j with
  | nil => simp_all [Attains]
  | @adjacent d ds a b hd _ ih =>
    by_cases h : i = 0
    · refine ⟨_, ih 0 j (by omega) hj, ?_⟩
      omega
    · refine ⟨_, ih (i-1) j (by omega) hj, ?_⟩
      omega
  | @diagonal d ds a b hd _ ih =>
    by_cases h : j = 0
    · refine ⟨_, ih i 0 hi (by omega), ?_⟩
      omega
    · refine ⟨_, ih i (j-1) hi (by omega), ?_⟩
      omega

private theorem powTwo_mod_three (k : Nat) : 2^k % 3 ≠ 0 := by
  induction k with
  | zero => decide
  | succ k ih => rw [Nat.pow_succ]; omega

theorem pentagons : Universal 5 := by
  intro k ds hk hm valid
  obtain ⟨a, b, pat, hab⟩ := count_pattern ds valid
  rw [hm] at hab
  by_cases noDiagonals : b = 0
  · have shortened := realize pat a 0 (by omega) (by omega)
    refine ⟨k+1, by omega, ?_⟩
    rw [Nat.pow_succ]
    rwa [show 2^k * 2 = 5*a + 4*b - 3*a - 0 by omega]
  · have hmod := powTwo_mod_three k
    have enough : a % 3 ≤ b := by omega
    have shortened := realize pat (a/3) (a%3) (by omega) enough
    refine ⟨k+2, by omega, ?_⟩
    rw [Nat.pow_succ, Nat.pow_succ]
    rwa [show 2^k * 2 * 2 = 5*a + 4*b - 3*(a/3) - a%3 by omega]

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


/-- Exactly triangles and pentagons always allow a dyadic cycle in the
quotient to be lifted by traversing one arc in each replacement polygon. -/
theorem classification {n : Nat} (hn : 3 ≤ n) :
    Universal n ↔ n = 3 ∨ n = 5 := by
  constructor
  · exact necessary hn
  · intro h
    rcases h with rfl | rfl
    · exact triangles
    · exact pentagons

end PolygonLifts

#print axioms PolygonLifts.classification
