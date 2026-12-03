import H15Methods

namespace AbelianVoltage.H15

variable {A : Type*} [AddCommGroup A]

def dot (r c : Row) : ℤ :=
  r 0*c 0 + r 1*c 1 + r 2*c 2 + r 3*c 3 + r 4*c 4 + r 5*c 5 + r 6*c 6

theorem factor_all_rows (φ : Row →+ A) (p : Pattern) (a : A)
    (h : ∀ i, φ (unitRow i) = p.weights i • a) (r : Row) :
    φ r = dot r p.weights • a := by
  let expansion := r 0 • unitRow 0 + r 1 • unitRow 1 + r 2 • unitRow 2 +
    r 3 • unitRow 3 + r 4 • unitRow 4 + r 5 • unitRow 5 + r 6 • unitRow 6
  have decompose : expansion = r := by
    funext j
    have cases : j=0 ∨ j=1 ∨ j=2 ∨ j=3 ∨ j=4 ∨ j=5 ∨ j=6 := by omega
    rcases cases with rfl|rfl|rfl|rfl|rfl|rfl|rfl <;>
      simp [expansion, Pi.add_apply, Pi.smul_apply, unitRow]
  calc
    φ r = φ expansion := congrArg φ decompose.symm
    _ = dot r p.weights • a := by simp [expansion, h, dot, mul_smul, add_smul]

/-- Read the ungrounded indicator cochain of one ordinary base edge. -/
def edgeSign (e : Nat × Nat) (u v : Fin 15) : ℤ :=
  (if (u.val,v.val)=e then 1 else 0) - (if (v.val,u.val)=e then 1 else 0)

/-- The gauge potential is the signed count of the selected edge on the
grounding-tree path from 0 to x. -/
def treePath (x : Fin 15) : List (Fin 15) := match x.val with
  | 0 => [0]
  | 1 => [0,9,3,11,2,12,4,10,1]
  | 2 => [0,9,3,11,2]
  | 3 => [0,9,3]
  | 4 => [0,9,3,11,2,12,4]
  | 5 => [0,9,3,7,5]
  | 6 => [0,9,3,7,5,6]
  | 7 => [0,9,3,7]
  | 8 => [0,9,3,11,2,12,4,8]
  | 9 => [0,9]
  | 10 => [0,9,3,11,2,12,4,10]
  | 11 => [0,9,3,11]
  | 12 => [0,9,3,11,2,12]
  | 13 => [0,13]
  | _ => [0,9,3,11,2,12,4,10,1,14]

def pathCount (e : Nat × Nat) : List (Fin 15) → ℤ
  | u::v::xs => edgeSign e u v + pathCount e (v::xs)
  | _ => 0

def potential (e : Nat × Nat) (x : Fin 15) : ℤ := pathCount e (treePath x)

def onEdge (p : Pattern) (u v : Fin 15) : Prop :=
  base.Adj u v → dot (cotreeLabel chord u v) p.weights =
    edgeSign p.edge u v + potential p.edge u - potential p.edge v

instance (p : Pattern) (u v : Fin 15) : Decidable (onEdge p u v) :=
  inferInstanceAs (Decidable (base.Adj u v → _ = _))

end AbelianVoltage.H15
