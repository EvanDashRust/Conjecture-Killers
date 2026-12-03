import H7AMethods

namespace AbelianVoltage.H7A

variable {A : Type*} [AddCommGroup A]

def dot (r c : Row) : ℤ :=
  r 0*c 0 + r 1*c 1 + r 2*c 2

theorem factor_all_rows (φ : Row →+ A) (p : Pattern) (a : A)
    (h : ∀ i, φ (unitRow i) = p.weights i • a) (r : Row) :
    φ r = dot r p.weights • a := by
  let expansion := r 0 • unitRow 0 + r 1 • unitRow 1 + r 2 • unitRow 2
  have decompose : expansion = r := by
    funext j
    have cases : j=0 ∨ j=1 ∨ j=2 := by omega
    rcases cases with rfl|rfl|rfl <;>
      simp [expansion, Pi.add_apply, Pi.smul_apply, unitRow]
  calc
    φ r = φ expansion := congrArg φ decompose.symm
    _ = dot r p.weights • a := by simp [expansion, h, dot, mul_smul, add_smul]

/-- Read the ungrounded indicator cochain of one ordinary base edge. -/
def edgeSign (e : Nat × Nat) (u v : Fin 7) : ℤ :=
  (if (u.val,v.val)=e then 1 else 0) - (if (v.val,u.val)=e then 1 else 0)

/-- The gauge potential is the signed count of the selected edge on the
grounding-tree path from 0 to x. -/
def treePath (x : Fin 7) : List (Fin 7) := match x.val with
  | 0 => [0]
  | 1 => [0, 5, 1]
  | 2 => [0, 6, 2]
  | 3 => [0, 5, 1, 3]
  | 4 => [0, 6, 2, 4]
  | 5 => [0, 5]
  | _ => [0, 6]

def pathCount (e : Nat × Nat) : List (Fin 7) → ℤ
  | u::v::xs => edgeSign e u v + pathCount e (v::xs)
  | _ => 0

def potential (e : Nat × Nat) (x : Fin 7) : ℤ := pathCount e (treePath x)

def onEdge (p : Pattern) (u v : Fin 7) : Prop :=
  base.Adj u v → dot (cotreeLabel chord u v) p.weights =
    edgeSign p.edge u v + potential p.edge u - potential p.edge v

instance (p : Pattern) (u v : Fin 7) : Decidable (onEdge p u v) :=
  inferInstanceAs (Decidable (base.Adj u v → _ = _))

end AbelianVoltage.H7A
