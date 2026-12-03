import ClassTwoTheta

namespace ClassTwoLattice
open ClassTwoTheta

abbrev Vec (d : Nat) := Fin d → ℤ

def vector {d : Nat} (rows : List (List ℤ)) (i : Nat) : Vec d :=
  fun j => ((rows[i]?.getD [])[j.val]?).getD 0

def basis {d : Nat} (j : Fin d) : Vec d := fun i => if i=j then 1 else 0

def combine {d : Nat} (rows : List (List ℤ)) : List (Nat × ℤ) → Vec d
  | [] => 0
  | (i,k)::ns => k • vector rows i + combine rows ns

theorem killed {B : Type*} [AddCommGroup B] {d : Nat} (f : Vec d →+ B)
    (rows : List (List ℤ)) (h : ∀ i : Nat, f (vector rows i)=0)
    (ts : List (Nat × ℤ)) : f (combine rows ts)=0 := by
  induction ts with
  | nil => simp [combine]
  | cons t ts ih =>
    obtain ⟨i,k⟩ := t
    simp [combine,map_zsmul,h,ih]

def geometry (r : Row) : Bool :=
  match r.arms with
  | [p,q,s] =>
      let ps := [p,q,s]
      let disjoint (a b : Arm) :=
        (a.tail.dropLast).all (fun v => !(b.tail.dropLast.contains v)) &&
        (pairs a).all (fun e => !((pairs b).map undirected).contains (undirected e))
      ps.all (fun a => a.head? == p.head? && a.getLast? == p.getLast?) &&
       p.head? != p.getLast? && disjoint p q && disjoint p s && disjoint q s
  | _ => false

end ClassTwoLattice
