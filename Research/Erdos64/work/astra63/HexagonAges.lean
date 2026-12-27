import Std

/-!
Independent arithmetic for the age-compression and joint-gap tests.
The ordered fan, assigned angles, physical disjointness and terminal
enumeration remain graph and finite-program inputs.
-/
namespace Erdos64.HexagonAges

def Dyadic (n : Nat) := ∃ k : Nat, n = 2^(k+2)

def Hit (h a b : Nat) : Prop := ∃ i j : Nat,
  i ≤ a ∧ j ≤ h-a-b ∧ Dyadic (2*h+a+2*b+2*i+4*j)

theorem nextPower (s : Nat) (hs : 4 ≤ s) :
    ∃ d, Dyadic d ∧ d%2=0 ∧ s ≤ d ∧ d ≤ 2*s-2 := by
  induction s with
  | zero => omega
  | succ n ih =>
    by_cases small : n < 4
    · exact ⟨4, ⟨0, rfl⟩, rfl, by omega, by omega⟩
    obtain ⟨d, ⟨k, hk⟩, even, lo, hi⟩ := ih (by omega)
    by_cases eq : d = n
    · have pw : Dyadic (2*d) := by
        refine ⟨k+1, ?_⟩
        change 2*d = 2^((k+2)+1)
        rw [Nat.pow_succ, ← hk, Nat.mul_comm]
      exact ⟨2*d, pw, by omega, by omega, by omega⟩
    exact ⟨d, ⟨k, hk⟩, even, by omega, by omega⟩

theorem interval {h a b p : Nat} (fit : a+b ≤ h) (pos : 1 ≤ a) (ea : a%2=0)
    (power : Dyadic p) (ep : p%2=0)
    (lo : 2*h+a+2*b ≤ p) (hi : p ≤ 6*h-a-2*b) : Hit h a b := by
  let k := (p-(2*h+a+2*b))/2
  let j := min (k/2) (h-a-b)
  have exactCost : 2*h+a+2*b+2*(k-2*j)+4*j = p := by
    unfold j k
    omega
  refine ⟨k-2*j,j,?_,Nat.min_le_right _ _,?_⟩
  · unfold j k
    omega
  · rw [exactCost]
    exact power

set_option maxHeartbeats 2000000 in
theorem possibilities {h a b : Nat} (size : 3 ≤ h)
    (fit : a+b ≤ h) (pos : 1 ≤ a) (ea : a%2=0)
    (slack : 2*(a+2*b) ≤ h+17) (miss : ¬ Hit h a b) :
    (h ≤ 12 ∨ h = 23 ∨ h = 24) ∧
    (2*(a+2*b) ≤ h+11 → h=3 ∨ h=5 ∨ h=6 ∨ h=12) ∧
    (2*(a+2*b) ≤ h+10 → h=3 ∨ h=6 ∨ h=12) ∧
    (2*(a+2*b) ≤ h+5 → h=3) ∧ h+4 < 2*(a+2*b) := by
  have bound : ∀ p, Dyadic p → p%2=0 → p < 2*h+a+2*b ∨ 6*h-a-2*b < p := by
    intro p hp ep
    by_cases low : 2*h+a+2*b ≤ p
    · by_cases high : p ≤ 6*h-a-2*b
      · exact (miss (interval fit pos ea hp ep low high)).elim
      · omega
    · omega
  have h8 := bound 8 ⟨1, rfl⟩ rfl
  have h16 := bound 16 ⟨2, rfl⟩ rfl
  have h32 := bound 32 ⟨3, rfl⟩ rfl
  have h64 := bound 64 ⟨4, rfl⟩ rfl
  have h128 := bound 128 ⟨5, rfl⟩ rfl
  have h256 := bound 256 ⟨6, rfl⟩ rfl
  obtain ⟨p, hp, he, hl, hu⟩ := nextPower (2*h+a+2*b) (by omega)
  have last := bound p hp he
  omega

theorem lateSingle {h a b k l z : Nat} (size : h=k+l)
    (age : k ≥ 11) (extras : 2 ≤ l ∧ l ≤ 3)
    (oneIncomplete : k ≤ 2*z+1 ∧ 2*z ≤ k+1)
    (charges : z ≤ a ∧ a+2*b ≤ z+2*l)
    (fit : a+b ≤ h) (even : a%2=0) : Hit h a b := by
  by_cases yes : Hit h a b
  · exact yes
  have := possibilities (by omega) fit (by omega) even (by omega) yes
  omega

theorem farPair {h a b k l z : Nat} (size : h=k+l)
    (gap : k ≥ 21) (extras : 2 ≤ l ∧ l ≤ 5)
    (twoIncomplete : k ≤ 2*z+2 ∧ 2*z ≤ k+2)
    (charges : z ≤ a ∧ a+2*b ≤ z+2*l)
    (fit : a+b ≤ h) (even : a%2=0) : Hit h a b := by
  by_cases yes : Hit h a b
  · exact yes
  have := possibilities (by omega) fit (by omega) even (by omega) yes
  omega

theorem ordinarySingle {h a b k z : Nat} (size : h=k+2) (age : k ≥ 2)
    (oneIncomplete : k ≤ 2*z+1 ∧ 2*z ≤ k+1)
    (charges : z ≤ a ∧ a+2*b ≤ z+3)
    (fit : a+b ≤ h) (even : a%2=0) : Hit h a b := by
  by_cases yes : Hit h a b
  · exact yes
  have := possibilities (by omega) fit (by omega) even (by omega) yes
  omega

theorem oldAlternative {h a b k z : Nat} (size : h=k+1) (age : k ≥ 2)
    (oneIncomplete : k ≤ 2*z+1 ∧ 2*z ≤ k+1)
    (charges : z ≤ a ∧ a+2*b ≤ z+2)
    (fit : a+b ≤ h) (even : a%2=0) : Hit h a b := by
  by_cases yes : Hit h a b
  · exact yes
  have := possibilities (by omega) fit (by omega) even (by omega) yes
  omega

theorem jointGaps {h a b g k l z : Nat} (size : h=g+2+l)
    (gap : g=k+1) (arms : l ≤ 2) (old : 2*z ≤ k+2 ∧ z ≤ k)
    (charges : z+1 ≤ a ∧ a+2*b ≤ z+5+l)
    (fit : a+b ≤ h) (even : a%2=0) (miss : ¬ Hit h a b) :
    (l=0 ∧ (g=1 ∨ g=4 ∨ g=10)) ∨
    (l=1 ∧ (g=3 ∨ g=9)) ∨ (l=2 ∧ (g=2 ∨ g=8)) := by
  have := possibilities (by omega) fit (by omega) even (by omega) miss
  omega

def countPrefix (i t : Nat) : Nat := (i-1)/2 + if i%2=0 ∧ t=1 then 1 else 0

theorem compressed {a i j t : Nat} (large : 37 ≤ a) (first : a ≤ i)
    (diam : i ≤ a+21) (early : j ≤ 11) :
    let m := (a-33)/4
    let f := i-4*m
    33 ≤ f ∧ f ≤ 57 ∧ j+22 ≤ f ∧ i%4=f%4 ∧
    countPrefix i t = countPrefix f t + 2*m := by
  dsimp [countPrefix]
  split <;> split <;> omega

theorem oldMod {i j : Int}
    (x : i=j ∨ i-j=3 ∨ j-i=3 ∨ i-j=9 ∨ j-i=9) :
    i%3 = j%3 := by omega

theorem newMod {i j : Int}
    (x : i=j ∨ i-j=2 ∨ j-i=2 ∨ i-j=8 ∨ j-i=8) :
    i%2 = j%2 := by omega

theorem shortBypass {j a b z f : Nat}
    (age : j=5 ∨ j=8 ∨ j=11 ∨ j=14)
    (old : j-1 ≤ 2*z+1 ∧ 2*z ≤ j)
    (counts : f ≤ 1 ∧ a+1=z+f ∧ b+f≤2)
    (even : a%2=0) : Hit (j+1) a b := by
  by_cases yes : Hit (j+1) a b
  · exact yes
  have := possibilities (by omega) (h := j+1) (a := a) (b := b)
    (by omega) (by omega) even (by omega) yes
  omega


theorem evenDigon {x y : Nat} (angle : 1 ≤ x ∧ x ≤ 2 ∧ 1 ≤ y ∧ y ≤ 3)
    (even : (x+y)%2 = 0)
    (miss : ¬ Hit 2 ((if x = 2 then 1 else 0)+(if y = 2 then 1 else 0))
      (if y = 3 then 1 else 0)) : x=1 ∧ y=3 := by
  have one : Hit 2 0 0 := ⟨0, 0, by decide, by decide, 0, rfl⟩
  have two : Hit 2 2 0 := ⟨1, 0, by decide, by decide, 1, rfl⟩
  rcases (show (x=1 ∧ y=1) ∨ (x=2 ∧ y=2) ∨ (x=1 ∧ y=3) by omega) with
      ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ok
  · exact (miss one).elim
  · exact (miss two).elim
  · exact ok

theorem shortAges {j i : Int} (age : j>2) (record : i=2 ∨ i=5)
    (gap : i=j ∨ i-j=3 ∨ j-i=3 ∨ i-j=9 ∨ j-i=9) :
    j=5 ∨ j=8 ∨ j=11 ∨ j=14 := by omega

theorem shortThree : Hit 3 0 1 ∧ Hit 3 2 0 := by
  exact ⟨⟨0, 0, by decide, by decide, 1, rfl⟩, ⟨0, 0, by decide, by decide, 1, rfl⟩⟩

#print axioms evenDigon
#print axioms shortAges
#print axioms shortThree
#print axioms interval
#print axioms possibilities
#print axioms lateSingle
#print axioms farPair
#print axioms ordinarySingle
#print axioms oldAlternative
#print axioms jointGaps
#print axioms compressed
#print axioms oldMod
#print axioms newMod
#print axioms shortBypass
end Erdos64.HexagonAges
