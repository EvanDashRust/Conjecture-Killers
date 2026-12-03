import Std

namespace PackedPrimeCover

abbrev Val := Nat → Bool
def address (i : Nat) (b : Bool) : Nat := 2*i + b.toNat
def atom (i : Nat) (b : Bool) : Nat := 2 ^ address i b
def Holds (v : Val) (c : Nat) : Prop := ∃ i, c.testBit (address i (v i)) = true

theorem weaken {v : Val} {a c : Nat} (h : c &&& a = c) (hc : Holds v c) : Holds v a := by
  obtain ⟨i,t⟩ := hc
  refine ⟨i,?_⟩
  have he := congrArg (fun n : Nat => n.testBit (address i (v i))) h
  simpa [Nat.testBit_and,t] using he

theorem holds_or {v : Val} {a b : Nat} : Holds v (a ||| b) ↔ Holds v a ∨ Holds v b := by
  simp [Holds,Nat.testBit_or,exists_or]

theorem holds_atom {v : Val} {j : Nat} {b : Bool} : Holds v (atom j b) ↔ v j = b := by
  constructor
  · rintro ⟨i,hi⟩
    have ar : address j b = address i (v i) := by
      simpa [atom,Nat.testBit_two_pow] using hi
    have e : j = i := by
      cases b <;> cases h : v i <;> simp [address,h] at ar <;> omega
    subst j
    cases b <;> cases h : v i <;> simp [address,h] at *
  · intro hv
    exact ⟨j,by simp [atom,Nat.testBit_two_pow,hv]⟩

structure Hint where
  clause : Nat
  variableID : Nat
  value : Bool

def check (a target : Nat) : List Hint → Bool
  | [] => target &&& a == target
  | s::hs => (s.clause &&& (a ||| atom s.variableID s.value) == s.clause) &&
      check (a ||| atom s.variableID (!s.value)) target hs

abbrev Parents (v : Val) (target : Nat) (hs : List Hint) : Prop :=
  Holds v target ∧ ∀ s ∈ hs, Holds v s.clause

theorem endParents {v : Val} {target : Nat} (h : Holds v target) : Parents v target [] :=
  ⟨h,by simp⟩

theorem addParent {v : Val} {target : Nat} {hs : List Hint} {s : Hint}
    (h : Holds v s.clause) (rest : Parents v target hs) : Parents v target (s::hs) := by
  refine ⟨rest.1,?_⟩
  intro t ht
  rcases List.mem_cons.mp ht with ht | ht
  · simpa [ht] using h
  · exact rest.2 t ht

theorem rup {v : Val} {a target : Nat} {hs : List Hint} (ok : check a target hs = true)
    (p : Parents v target hs) : Holds v a := by
  induction hs generalizing a with
  | nil => exact weaken (by simpa [check] using ok) p.1
  | cons s hs ih =>
    simp only [check,Bool.and_eq_true,beq_iff_eq] at ok
    have first := holds_or.mp (weaken ok.1 (p.2 s (by simp)))
    rcases first with h | h
    · exact h
    have known := holds_atom.mp h
    have later : Parents v target hs := ⟨p.1,fun x hx => p.2 x (List.mem_cons_of_mem _ hx)⟩
    rcases holds_or.mp (ih ok.2 later) with h | h
    · exact h
    have impossible := holds_atom.mp h
    simp [known] at impossible

#print axioms rup
end PackedPrimeCover
