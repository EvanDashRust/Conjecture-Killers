import Std

/-! The finite deficiency arithmetic for deleting a singleton Fano-labeled port
with two regular column neighbors in a minimum two-mate pole. -/
namespace Erdos64.SingletonPort

structure Counts where
  a : Nat
  b : Nat
  c : Nat
  deriving DecidableEq, Repr

def compositions (n : Nat) : List Counts :=
  (List.range (n+1)).flatMap fun x =>
    (List.range (n-x+1)).map fun y => ⟨x,y,n-x-y⟩

theorem covers (v : Counts) (n : Nat) (h : v.a + v.b + v.c = n) :
    v ∈ compositions n := by
  rcases v with ⟨a,b,c⟩
  change a+b+c=n at h
  simp only [compositions,List.mem_flatMap,List.mem_range,List.mem_map]
  exact ⟨a, by omega, b, by omega, by simp; omega⟩

/-- The unrestricted routing has at least two defects. At six bipartite
defects, its class deficits must both be three and it cannot possess an
unused internal mate on each side. -/
def pairSurvives (left right leftMates rightMates fullDefects : Nat) : Bool :=
  decide (2 ≤ fullDefects ∧
    (7 ≤ left+right ∨ (left=3 ∧ right=3 ∧ (leftMates=0 ∨ rightMates=0))))

/-- r counts the two remaining deficient rows, w same-group routes, and e
cross-group deficient columns in order AB, AC, BC. -/
def survives (r w e : Counts) : Bool :=
  let A := r.a+2*w.a+e.a+e.b
  let B := r.b+2*w.b+e.a+e.c
  let C := r.c+2*w.c+e.b+e.c
  decide (A%3=B%3 ∧ B%3=C%3) &&
    pairSurvives (A-e.a) (B-e.a) w.a w.b (r.a+r.b+e.b+e.c) &&
    pairSurvives (A-e.b) (C-e.b) w.a w.c (r.a+r.c+e.a+e.c) &&
    pairSurvives (B-e.c) (C-e.c) w.b w.c (r.b+r.c+e.a+e.b)

def check : Bool :=
  (List.range 4).all fun a =>
    (compositions 2).all fun r =>
      (compositions (5-a)).all fun w =>
        (compositions a).all fun e => !survives r w e

set_option maxRecDepth 100000 in
set_option maxHeartbeats 2000000 in
private theorem checked : check = true := by decide +kernel

theorem impossible (r w e : Counts) (a : Nat) (ha : a≤3)
    (hr : r.a+r.b+r.c=2) (hw : w.a+w.b+w.c=5-a)
    (he : e.a+e.b+e.c=a) : survives r w e=false := by
  have all := checked
  simp only [check,List.all_eq_true,List.mem_range] at all
  have h := all a (by omega) r (covers r 2 hr) w (covers w (5-a) hw) e (covers e a he)
  simpa using h

#print axioms impossible
end Erdos64.SingletonPort
