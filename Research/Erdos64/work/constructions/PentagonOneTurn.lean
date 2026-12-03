import Std

namespace PentagonOneTurn

/-- One nonconsecutive pentagon and its adjacent bare vertex contribute
4 or 5 edges. Each additional consecutive pentagon and bare vertex
contribute either 3 or 6. -/
inductive Attains : Nat → Nat → Prop
  | four : Attains 1 4
  | five : Attains 1 5
  | addThree {h n : Nat} : Attains h n → Attains (h+1) (n+3)
  | addSix {h n : Nat} : Attains h n → Attains (h+1) (n+6)

private theorem necessary {h n : Nat} (path : Attains h n) :
    3*h<n ∧ n<6*h ∧ n%3≠0 := by
  induction path with
  | four => decide
  | five => decide
  | addThree old ih => omega
  | addSix old ih => omega

theorem exact_spectrum {h n : Nat} (hh : 1 ≤ h) :
    Attains h n ↔ 3*h<n ∧ n<6*h ∧ n%3≠0 := by
  constructor
  · exact necessary
  · induction h generalizing n with
    | zero => omega
    | succ h ih =>
      intro hit
      by_cases zero : h=0
      · subst h
        have cases : n=4 ∨ n=5 := by omega
        rcases cases with rfl|rfl
        · exact .four
        · exact .five
      · by_cases short : n-3 < 6*h
        · have prior := ih (n:=n-3) (by omega) (by omega)
          have eq : n-3+3=n := by omega
          exact eq ▸ prior.addThree
        · have prior := ih (n:=n-6) (by omega) (by omega)
          have eq : n-6+6=n := by omega
          exact eq ▸ prior.addSix

private theorem divides_three (k : Nat) : 2^k % 3 ≠ 0 := by
  induction k with
  | zero => decide
  | succ k ih => rw [Nat.pow_succ]; omega

private theorem bracket (n : Nat) : ∃ k : Nat, 2^k ≤ n+1 ∧ n+1 < 2^(k+1) := by
  induction n with
  | zero => exact ⟨0, by decide, by decide⟩
  | succ n ih =>
    obtain ⟨k,lo,hi⟩ := ih
    by_cases small : n+2 < 2^(k+1)
    · exact ⟨k, by omega, small⟩
    · have eq : 2^(k+1)=n+2 := by omega
      refine ⟨k+1, by omega, ?_⟩
      rw [Nat.pow_succ, eq]
      omega

theorem one_turn_lifts {h : Nat} (hh : 1 ≤ h) :
    ∃ k : Nat, 2 ≤ k ∧ Attains h (2^k) := by
  obtain ⟨k,lo,hi⟩ := bracket (3*h-1)
  have rest := divides_three k
  have smaller : 2^k < 3*h := by omega
  refine ⟨k+1, ?_, (exact_spectrum hh).mpr ⟨by omega, ?_, divides_three (k+1)⟩⟩
  · by_cases hk : k=0
    · subst k; simp at hi; omega
    · omega
  · rw [Nat.pow_succ]
    omega

#print axioms one_turn_lifts
end PentagonOneTurn
namespace PentagonOneTurn

/-- Two nonconsecutive pentagons contribute 4+4, 4+5 or 5+5,
with unrestricted choices 3 or 6 for each remaining pentagon. -/
inductive AttainsTwo : Nat → Nat → Prop
  | eight : AttainsTwo 2 8
  | nine : AttainsTwo 2 9
  | ten : AttainsTwo 2 10
  | addThree {h n : Nat} : AttainsTwo h n → AttainsTwo (h+1) (n+3)
  | addSix {h n : Nat} : AttainsTwo h n → AttainsTwo (h+1) (n+6)

theorem exact_two_spectrum {h n : Nat} (hh : 2 ≤ h) :
    AttainsTwo h n ↔ 3*h+2 ≤ n ∧ n+2 ≤ 6*h := by
  constructor
  · intro hit
    clear hh
    induction hit with
    | eight => decide
    | nine => decide
    | ten => decide
    | addThree _ ih => omega
    | addSix _ ih => omega
  · induction h generalizing n with
    | zero => omega
    | succ h ih =>
      intro hit
      by_cases initial : h=1
      · subst h
        have cases : n=8 ∨ n=9 ∨ n=10 := by omega
        rcases cases with rfl|rfl|rfl
        · exact .eight
        · exact .nine
        · exact .ten
      · by_cases short : n-3+2 ≤ 6*h
        · have prior := ih (n:=n-3) (by omega) (by omega)
          have eq : n-3+3=n := by omega
          exact eq ▸ prior.addThree
        · have prior := ih (n:=n-6) (by omega) (by omega)
          have eq : n-6+6=n := by omega
          exact eq ▸ prior.addSix

theorem two_turn_lifts_of_no_exception {h : Nat} (hh : 2 ≤ h)
    (he : ∀ k : Nat, 2^k ≠ 3*h+1) :
    ∃ k : Nat, 2 ≤ k ∧ AttainsTwo h (2^k) := by
  obtain ⟨k,lo,hi⟩ := bracket (3*h)
  have rest := divides_three k
  have hs := he k
  have smaller : 2^k ≤ 3*h-1 := by omega
  refine ⟨k+1, ?_, (exact_two_spectrum hh).mpr ⟨by omega, ?_⟩⟩
  · by_cases hk : k=0
    · subst k; simp at hi; omega
    · omega
  · rw [Nat.pow_succ]
    omega

theorem two_turn_lifts_even {h : Nat} (hh : 2 ≤ h) (he : h%2=0) :
    ∃ k : Nat, 2 ≤ k ∧ AttainsTwo h (2^k) := by
  apply two_turn_lifts_of_no_exception hh
  intro k
  cases k with
  | zero => simp; omega
  | succ k => rw [Nat.pow_succ]; omega

#print axioms two_turn_lifts_even
end PentagonOneTurn
