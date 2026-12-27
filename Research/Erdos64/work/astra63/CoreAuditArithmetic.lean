import Std

/-!
Numerical controls for the Pass 250 review. Inputs such as the cut
identities, disjoint paths, signature equality and the available switches
must come from the separate graph argument.
-/

namespace Erdos64.CoreAudit

set_option maxRecDepth 20000
set_option exponentiation.threshold 10000

/-- Exact endpoint comparisons for s/(100 log₂(2s)) < k. -/
def CutThreshold (k s : Nat) : Prop :=
  2^s < (2*s)^(100*k) ∧ (2*(s+1))^(100*k) < 2^(s+1)

theorem thresholds : CutThreshold 1 1111 ∧ CutThreshold 2 2451 ∧
    CutThreshold 3 3876 ∧ CutThreshold 4 5354 := by
  unfold CutThreshold
  decide

/-- The two crude order caps improve by one using the degree identities. -/
theorem parity_sharpens {s t e f : Nat} (smax : s ≤ 2451) (tmax : t ≤ 3876)
    (d2 : 3*s = 2*e+2) (d3 : 3*t = 2*f+3) : s ≤ 2450 ∧ t ≤ 3875 := by
  omega

/-- The four-shore plus three-shore repair. The caller supplies submodularity
and the absence of subshores of cut at most two in their intersection. -/
theorem union_repair {cap cup : Nat} (submod : cap + cup ≤ 4+3)
    (intersection : 3 ≤ cap) : cup ≤ 4 := by
  omega

theorem two_shore_merge {cap cup : Nat} (submod : cap + cup ≤ 2+2)
    (inter : 2 ≤ cap) (outside : 2 ≤ cup) : cap = 2 ∧ cup = 2 := by
  omega

/-- With two deleted cubic vertices all separator capacity is used up.
Giving the first component one of the two separators must lower a cut. -/
theorem cubic_restoration {a b c d : Nat}
    (first : 3 ≤ a+b) (second : 3 ≤ c+d)
    (sep1 : a+c ≤ 3) (sep2 : b+d ≤ 3) :
    (a+b = 3 ∧ c+d = 3) ∧ (b+c ≤ 2 ∨ a+d ≤ 2) := by
  omega

theorem four_port_restoration {a b : Nat} (first : 4 ≤ a) (second : 4 ≤ b)
    (budget : a+b ≤ 4+3) : False := by
  omega

/-- Integer common-denominator version of the weight absorption inequality. -/
theorem prune_factor {t b e : Nat}
    (h : 4096*t ≤ 4096*(b+8*e)+8*375*t) :
    137*t ≤ 512*(b+8*e) ∧ t ≤ 4*(b+8*e) := by
  omega

/-- The three ordered segment comparisons. The third reverses the detour. -/
theorem three_arms (x y a c d₁ d₂ : Nat) :
    (x+a+1+d₂+y) + (x+d₁+1+c+y) + (x+d₁+d₂+y) =
    (x+d₁+d₂+y) + (x+d₁+d₂+y) + (x+a+c+y) + 2 := by
  omega

/-- q=w is allowed since the initial q-w tail can have zero length. -/
theorem apex_arms (x y t c tail : Nat) :
    (x+1+c+y) + (tail+1+t+y) = (x+t+y) + (tail+c+y) + 2 := by
  omega

/-- Matching signed entries on different copies is sufficient. -/
theorem copies {p q r : Int} {a A b B c C : Nat} (delta : p+q+r = 2)
    (first : (A:Int)-a = p) (second : (B:Int)-b = q) (third : (C:Int)-c = r)
    (fixed : Nat) : fixed+A+B+C = fixed+a+b+c+2 := by
  omega

/-- Offset 2 across two copies of a single difference of one, or one copy
of a single difference of two. -/
theorem singleton {m copies : Nat} (pos : 0 < m) (h : m*copies = 2) :
    (m = 1 ∧ copies = 2) ∨ (m = 2 ∧ copies = 1) := by
  have hpos : 1 ≤ copies := by
    by_cases z : copies = 0
    · simp [z] at h
    · omega
  have le : m ≤ 2 := calc
    m = m * 1 := (Nat.mul_one m).symm
    _ ≤ m*copies := Nat.mul_le_mul_left m hpos
    _ = 2 := h
  rcases (show m = 1 ∨ m = 2 by omega) with a|a <;> subst m <;> omega

theorem signature_card : (2*5354+1)^2 = (114682681 : Nat) := by decide

/-- If both terminal trees have even sums of the three pairwise
distances, at least one base cycle has even length. -/
theorem route_parity (a b c u v w x y z : Nat)
    (hT : (u+v+w)%2 = 0) (hT' : (x+y+z)%2 = 0) :
    (a+b+u+x)%2 = 0 ∨ (b+c+v+y)%2 = 0 ∨ (c+a+w+z)%2 = 0 := by
  omega

/-- Closing two base paths and flipping switches with the same contacts. -/
theorem route_target (p D a b t u : Nat) (hp : p%2 = 0)
    (alo : p/2 ≤ a+30*D) (blo : p/2 ≤ b+30*D)
    (ahi : a+26*D ≤ p/2) (bhi : b+26*D ≤ p/2)
    (ht : t ≤ D) (hu : u ≤ D) (he : (a+b+t+u)%2 = 0) :
    ∃ k : Nat, k ≤ 30*D ∧ a+b+t+u+2*k = p := by
  exact ⟨(p-(a+b+t+u))/2, by omega, by omega⟩

#print axioms thresholds
#print axioms parity_sharpens
#print axioms union_repair
#print axioms two_shore_merge
#print axioms cubic_restoration
#print axioms four_port_restoration
#print axioms prune_factor
#print axioms three_arms
#print axioms apex_arms
#print axioms copies
#print axioms singleton
#print axioms signature_card
#print axioms route_parity
#print axioms route_target

end Erdos64.CoreAudit
