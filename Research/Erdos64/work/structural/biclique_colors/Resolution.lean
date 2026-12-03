import Std

namespace PrimeCover

abbrev Lit := Nat × Bool
abbrev Clause := List Lit
abbrev Val := Nat → Bool
def Sat (v : Val) (c : Clause) : Prop := ∃ l ∈ c, v l.1 = l.2
def except (x : Lit) (c t : Clause) : Bool := c.all fun l => l == x || t.contains l

theorem member_of_except {x : Lit} {c t : Clause} (h : except x c t = true)
    {l : Lit} (hl : l ∈ c) : l = x ∨ l ∈ t := by
  have h' := List.all_eq_true.mp h l hl
  simpa using h'

structure Step where
  p : Nat
  q : Nat
  k : Nat
  deriving Inhabited

def valid (db : Array Clause) (j : Nat) (a : Step) : Bool :=
  a.p < j && a.q < j &&
    except (a.k,true) db[a.p]! db[j]! && except (a.k,false) db[a.q]! db[j]!

theorem resolve {v : Val} {a : Step} {db : Array Clause} {j : Nat}
    (h : valid db j a = true) (p : Sat v db[a.p]!) (q : Sat v db[a.q]!) :
    Sat v db[j]! := by
  simp only [valid, Bool.and_eq_true, decide_eq_true_eq] at h
  rcases p with ⟨l, hl, vl⟩
  rcases q with ⟨r, hr, vr⟩
  rcases member_of_except h.1.2 hl with hpos | hpos
  · rcases member_of_except h.2 hr with hneg | hneg
    · subst l; subst r
      simp_all
    · exact ⟨r,hneg,vr⟩
  · exact ⟨l,hpos,vl⟩

def checked (db : Array Clause) (n : Nat) (steps : Array Step) : Bool :=
  0 < db.size && n+steps.size == db.size && db[db.size-1]!.isEmpty &&
    (List.range steps.size).all fun i => valid db (i+n) steps[i]!

theorem no_coloring {db : Array Clause} {n : Nat} {steps : Array Step}
    (h : checked db n steps = true) (v : Val)
    (initial : ∀ j < n, Sat v db[j]!) : False := by
  simp only [checked, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq] at h
  have hAll : ∀ j, j < db.size → Sat v db[j]! := by
    intro j
    induction j using Nat.strongRecOn with
    | ind j ih =>
      intro hj
      by_cases old : j < n
      · exact initial j old
      · have hi : j-n < steps.size := by omega
        have hs := List.all_eq_true.mp h.2 (j-n) (List.mem_range.mpr hi)
        have add : j-n+n=j := by omega
        rw [add] at hs
        apply resolve hs
        · have pr := hs
          simp only [valid, Bool.and_eq_true, decide_eq_true_eq] at pr
          exact ih _ pr.1.1.1 (by omega)
        · have pr := hs
          simp only [valid, Bool.and_eq_true, decide_eq_true_eq] at pr
          exact ih _ pr.1.1.2 (by omega)
  have last := hAll (db.size-1) (by omega)
  have empty : db[db.size-1]! = [] := by simpa using h.1.2
  rw [empty] at last
  simp [Sat] at last

#print axioms no_coloring
end PrimeCover
