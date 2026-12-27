import Std

/-!
Period-three prices. The initial nextPower and realize arguments also appear
in PentagonFactor.lean. The geometric reduction supplies the integer constraints.
-/
namespace Erdos64.Periodic

def Power (d : Nat) := ∃ j : Nat, d = 2^j

def Hits (h t : Nat) : Prop :=
  ∃ i j : Nat, i ≤ h-t ∧ j ≤ t ∧ Power (2*h+t+3*i+j)

def Miss (h t : Nat) : Prop := 3 ≤ h ∧ t ≤ h ∧ ¬ Hits h t

theorem nextPower (x : Nat) (pos : 0 < x) :
    ∃ d : Nat, Power d ∧ x ≤ d ∧ d ≤ 2*x := by
  induction x with
  | zero => omega
  | succ x ih =>
    by_cases hx : x = 0
    · exact ⟨1, ⟨0, rfl⟩, by omega, by omega⟩
    obtain ⟨d, ⟨j, hd⟩, _, _⟩ := ih (by omega)
    by_cases eq : d = x
    · exact ⟨2*d, ⟨j+1, by rw [Nat.pow_succ, ← hd, Nat.mul_comm]⟩, by omega, by omega⟩
    exact ⟨d, ⟨j, hd⟩, by omega, by omega⟩

theorem realize {d h t : Nat} (t2 : 2 ≤ t) (fit : t ≤ h)
    (lo : 2*h+t ≤ d) (hi : d ≤ 5*h-t) (p : Power d) : Hits h t := by
  let r := d-(2*h+t)
  by_cases b : r / 3 ≤ h-t
  · refine ⟨r/3, r%3, b, by omega, ?_⟩
    have : 2*h+t+3*(r/3)+r%3 = d := by unfold r; omega
    rw [this]
    exact p
  · refine ⟨h-t, d-(2*h+t+3*(h-t)), by omega, by unfold r at b; omega, ?_⟩
    have : 2*h+t+3*(h-t)+(d-(2*h+t+3*(h-t))) = d := by unfold r at b; omega
    rw [this]
    exact p

theorem residues (n : Nat) : 2^n % 7 = 1 ∨ 2^n % 7 = 2 ∨ 2^n % 7 = 4 := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [Nat.pow_succ]
    omega

theorem sharpPower (x : Nat) (pos : 2 ≤ x) :
    ∃ d : Nat, Power d ∧ x ≤ d ∧ d ≤ 2*x-2 := by
  obtain ⟨d,⟨j,hj⟩,a,b⟩ := nextPower (x-1) (by omega)
  by_cases eq : d = x-1
  · exact ⟨2*d, ⟨j+1, by rw [Nat.pow_succ, ← hj, Nat.mul_comm]⟩, by omega, by omega⟩
  exact ⟨d, ⟨j,hj⟩, by omega, by omega⟩

theorem tightMiss {h t : Nat} (miss : Miss h t) (many : 2 ≤ t)
    (bound : 3*t ≤ h+4) : Power (2*h+t-1) ∧ h+3 ≤ 3*t := by
  rcases miss with ⟨ord,fit,m⟩
  obtain ⟨d,⟨j,hj⟩,a,b⟩ := sharpPower (2*h+t-1) (by omega)
  have dj : d < 2*h+t := by
    apply Classical.byContradiction
    intro hd
    exact m (realize many fit (by omega) (by omega) ⟨j,hj⟩)
  refine ⟨⟨j, by omega⟩, ?_⟩
  apply Classical.byContradiction
  intro he
  exact m (realize (d:=2*d) many fit (by omega) (by omega)
    ⟨j+1, by rw [Nat.pow_succ, ← hj, Nat.mul_comm]⟩)

-- There are h-1 prescribed interior turns and a free pivot.
theorem periodicMiss {h t : Nat} (miss : Miss h t)
    (lower : (h-1)/3 ≤ t) (upper : t ≤ (h+1)/3 + 1) :
    (h = 3 ∧ t = 0) ∨ (h = 5 ∧ t = 1) := by
  have ord := miss.1
  by_cases many : 2 ≤ t
  · obtain ⟨⟨j,hj⟩,sl⟩ := tightMiss miss many (by omega)
    have r := residues j
    omega
  rcases miss with ⟨_,_,m⟩
  by_cases desired : (h = 3 ∧ t = 0) ∨ (h = 5 ∧ t = 1)
  · exact desired
  exfalso
  apply m
  have : (h=3 ∧ t=1) ∨ (h=4 ∧ t=1) ∨ (h=6 ∧ t=1) := by omega
  rcases this with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
  · exact ⟨0,1,by decide,by decide,3,rfl⟩
  · exact ⟨2,1,by decide,by decide,4,rfl⟩
  · exact ⟨1,0,by decide,by decide,4,rfl⟩

theorem laterOrientation {e r f s : Nat} (eLater : r < e) (fLater : s < f)
    (a : e < s) (b : f < r) : False := by omega

theorem fiveCost {p q single double : Nat} (visits : 4*p = single + 2*double)
    (privateSites : 2*p ≤ single) (cap : single + double ≤ q) :
    3*p ≤ q := by omega

theorem count {q b edges p paths : Nat} (seams : 2*edges+b = 5*q)
    (starts : edges ≤ paths + b) (finish : paths ≤ 2*q+p)
    (cores : 3*p ≤ q) : q ≤ 9*b := by omega

theorem noQualifying {q b : Nat} (positive : 0 < q) (loss : q ≤ 9*b)
    (qualifies : 100*b ≤ 5*q) : False := by omega

#print axioms residues
#print axioms sharpPower
#print axioms tightMiss
#print axioms periodicMiss
#print axioms laterOrientation
#print axioms fiveCost
#print axioms count
#print axioms noQualifying

end Erdos64.Periodic
