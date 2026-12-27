import Std

/-! Arithmetic of alternating turns in hexagons. No enumeration of host graphs. -/
namespace Erdos64.Hexagons

def Power (p : Nat) := ∃ j : Nat, p = 2^j

def Hit (h a b : Nat) : Prop :=
  ∃ i j : Nat, i ≤ a ∧ j ≤ h-a-b ∧ Power (2*h+a+2*b+2*i+4*j)

theorem realize {p h a b : Nat} (aa : a ≥ 1) (fit : a+b ≤ h) (even : a%2=0)
    (lo : 2*h+a+2*b ≤ p) (hi : p ≤ 6*h-a-2*b)
    (pow : Power p) (ep : p%2=0) : Hit h a b := by
  let r := p-(2*h+a+2*b)
  by_cases small : r/4 ≤ h-a-b
  · refine ⟨(r%4)/2, r/4, by omega, small, ?_⟩
    have eq : 2*h+a+2*b+2*((r%4)/2)+4*(r/4)=p := by unfold r; omega
    rw [eq]; exact pow
  · refine ⟨(r-4*(h-a-b))/2,h-a-b,by unfold r; omega,Nat.le_refl _,?_⟩
    have eq : 2*h+a+2*b+2*((r-4*(h-a-b))/2)+4*(h-a-b)=p := by
      unfold r at *; omega
    rw [eq]; exact pow

theorem nextEvenPower (s : Nat) (pos : 2 ≤ s) :
    ∃ d : Nat, Power d ∧ d%2=0 ∧ s ≤ d ∧ d ≤ 2*s := by
  induction s with
  | zero => omega
  | succ k ih =>
    by_cases hk : k < 2
    · exact ⟨2,⟨1,rfl⟩,rfl,by omega,by omega⟩
    obtain ⟨d,⟨j,hj⟩,ed,a,b⟩ := ih (by omega)
    by_cases he : d=k
    · exact ⟨2*d,⟨j+1,by rw [Nat.pow_succ, ←hj, Nat.mul_comm]⟩,
        by omega,by omega,by omega⟩
    exact ⟨d,⟨j,hj⟩,ed,by omega,by omega⟩

theorem smallGap {h a b : Nat} (ord : 3 ≤ h) (aa : 1 ≤ a)
    (fit : a+b ≤ h) (even : a%2=0) (bound : 2*(a+2*b) ≤ h+10)
    (miss : ¬ Hit h a b) :
    (h=3 ∨ h=6 ∨ h=12) ∧ h+4 < 2*(a+2*b) := by
  have block : ∀ p : Nat, Power p → p%2=0 → p < 2*h+a+2*b ∨ 6*h-a-2*b < p := by
    intro p pow ep
    by_cases lo : 2*h+a+2*b ≤ p
    · by_cases hi : p ≤ 6*h-a-2*b
      · exact False.elim (miss (realize aa fit even lo hi pow ep))
      · omega
    · omega
  have u := block 8 ⟨3,rfl⟩ rfl
  have v := block 16 ⟨4,rfl⟩ rfl
  have w := block 32 ⟨5,rfl⟩ rfl
  have x := block 64 ⟨6,rfl⟩ rfl
  have z := block 128 ⟨7,rfl⟩ rfl
  obtain ⟨d,pow,ep,lo,hi⟩ := nextEvenPower (2*h+a+2*b) (by omega)
  have y := block d pow ep
  omega

theorem mixed (a b c : Int)
    (ab : a-b=1 ∨ b-a=1 ∨ a-b=4 ∨ b-a=4 ∨ a-b=10 ∨ b-a=10)
    (ac : a=c ∨ a-c=3 ∨ c-a=3 ∨ a-c=9 ∨ c-a=9)
    (bc : b=c ∨ b-c=3 ∨ c-b=3 ∨ b-c=9 ∨ c-b=9) : False := by omega

theorem twoLevels (a b c d : Int)
    (ab : a-b=1 ∨ b-a=1 ∨ a-b=4 ∨ b-a=4 ∨ a-b=10 ∨ b-a=10)
    (cd : c-d=1 ∨ d-c=1 ∨ c-d=4 ∨ d-c=4 ∨ c-d=10 ∨ d-c=10)
    (ac : a=c ∨ a-c=2 ∨ c-a=2 ∨ a-c=8 ∨ c-a=8)
    (ad : a=d ∨ a-d=2 ∨ d-a=2 ∨ a-d=8 ∨ d-a=8)
    (bc : b=c ∨ b-c=2 ∨ c-b=2 ∨ b-c=8 ∨ c-b=8)
    (bd : b=d ∨ b-d=2 ∨ d-b=2 ∨ b-d=8 ∨ d-b=8) : False := by
  omega

theorem parallelBound {q b u : Nat} (used : 8*u ≤ 6*q)
    (selected : 6*q ≤ 5*q+u+b) : 6*q ≤ 24*b := by omega

#print axioms realize
#print axioms nextEvenPower
#print axioms smallGap
#print axioms mixed
#print axioms twoLevels
#print axioms parallelBound
end Erdos64.Hexagons
